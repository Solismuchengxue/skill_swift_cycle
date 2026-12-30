"""Run from the repository root. Only new, synthetic inputs below tmp/ are written."""
from contextlib import chdir
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
import project_migration as gate

sys.path.insert(0, str(TOOLS.parent / "tests"))
from workspace import FixtureCase, recycle

OLD = b"[API](design-v17.md#api)"
NEW = b"[API](design-v18.md#interfaces)"
USER = "# Keep this title\r\n\r\n我的编辑，不要覆盖。\r\n".encode() + OLD + b"\r\n"
BASE = b"## api\ncontract: stable\n"
NEXT = b"## interfaces\ncontract: stable\n"
OBSERVED = []
_observing = False
_hook_installed = False


def observe(event, args):
    if not _observing:
        return
    if event == "open" and args[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC):
        OBSERVED.append(event)
    elif event in ("os.rename", "os.remove", "os.mkdir", "os.rmdir", "os.chmod"):
        OBSERVED.append(event)


def fixture(path, target=NEXT, source=BASE, merged=False, **extra):
    path.mkdir()
    files = {"AGENTS.md": b"M6 fixture: design-link\nsource: v1.7.0\n",
             "README.md": USER, "recovery.md": USER, "user.bin": bytes(range(128)),
             "design-v17.md": source, "design-v18.md": target}
    task, lesson = b"- [ ] Preserve pending work\n", b"- Check links after changing headings\n"
    if merged:
        files["AGENTS.md"] += b"records: JOURNAL.md\n"
        files["JOURNAL.md"] = task + lesson
    else:
        files.update({"TODO.md": task, "DEVLOG.md": lesson})
    evidence = dict(loaded="v1.7.0", target="v1.8.0", allow="README.md:design-link",
                    source_sha256=sha256(source).hexdigest(), target_sha256=sha256(target).hexdigest(),
                    recovery_sha256=sha256(USER).hexdigest())
    evidence.update(extra)
    files["evidence.json"] = json.dumps(evidence).encode()
    for name, data in files.items():
        (path / name).write_bytes(data)
    return path


def snapshot(path):
    return {p.name: (p.read_bytes(), p.stat().st_mtime_ns, p.stat().st_ino) for p in path.iterdir()}


def fixture_base():
    root = gate.source_root()
    gate.require(Path.cwd().resolve(strict=True).parts == root.parts,
                 "run tests from the verifier's source repository root")
    base = gate.exact(root, "tmp")
    gate.require(base.is_dir() and not base.is_symlink() and not base.is_junction(),
                 "tests require an existing, non-linked tmp/")
    return base


def stop_observing():
    global _observing
    _observing = False
    OBSERVED.clear()


class RetentionTests(unittest.TestCase):
    def test_only_an_uninterrupted_pass_releases_the_workspace(self):
        class Probe(FixtureCase):
            @classmethod
            def setUpClass(cls):
                cls._clean = None
                cls.addClassCleanup(cls._finish, "sample", ())

            def test_ok(self):
                pass

            def test_failed(self):
                self.fail("keep evidence")

            def test_skipped(self):
                self.skipTest("incomplete")

            def test_error(self):
                raise RuntimeError("interrupted")

        for outcome, keep, release in (("ok", "", True), ("ok", "1", False),
                                       ("failed", "", False), ("skipped", "", False),
                                       ("error", "", False)):
            with (self.subTest(outcome=outcome, keep=keep),
                  patch.dict(os.environ, SWIFT_CYCLE_KEEP_FIXTURES=keep),
                  patch("workspace.recycle") as recycle, patch("sys.stderr")):
                result = unittest.TestResult()
                unittest.TestSuite([Probe("test_ok"), Probe("test_" + outcome)]).run(result)
                self.assertEqual(result.testsRun, 2)
                self.assertEqual(recycle.call_count, int(release))


class Migration(FixtureCase):
    @classmethod
    def setUpClass(cls):
        global _observing, _hook_installed
        cls.run_dir = cls.workspace(fixture_base(), "migration_")
        if os.environ.get("SWIFT_CYCLE_KEEP_FIXTURES"):
            example = fixture(cls.run_dir / "example")
            print(json.dumps({"example": example.relative_to(Path.cwd()).as_posix()}))
        # Python audit hooks cannot be removed. Keep one, inactive outside this suite.
        if not _hook_installed:
            sys.addaudithook(observe)
            _hook_installed = True
        cls.addClassCleanup(stop_observing)
        _observing = True

    def case(self, **params):
        return fixture(self.run_dir / self._testMethodName, **params)

    def expect(self, case, status, mode="apply"):
        before = snapshot(case)
        OBSERVED.clear()
        result = gate.run(case, mode)
        events = list(OBSERVED)
        after = snapshot(case)
        self.assertEqual(result["status"], status, result)
        changed = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
        if status in ("rolled_back", "migrated"):
            self.assertLessEqual(changed, {"README.md"})
            self.assertEqual(events.count("os.rename"), 2 if status == "rolled_back" else 1)
            self.assertEqual(after["README.md"][0], USER if status == "rolled_back" else USER.replace(OLD, NEW))
        else:
            self.assertEqual((changed, events), (set(), []))
        print(json.dumps(dict(case=case.name, mode=mode, events=events, **result)))

    def test_fixture_cleanup_guards(self):
        case = self.case()
        identities = (case.parent.lstat(), case.lstat())
        before = snapshot(case)
        with patch.dict(sys.modules, {"send2trash": None}), patch("sys.stderr") as log:
            recycle(case, identities)
            log.write.assert_called()
        with patch.dict(sys.modules, {"send2trash": unittest.mock.Mock()}) as modules:
            move = modules["send2trash"].send2trash
            with self.assertRaisesRegex(RuntimeError, "replaced"):
                recycle(case, identities[::-1])
            # A replacement after the directory walk also stops the move.
            with (patch("workspace.checked_directory", side_effect=identities + identities[::-1]),
                  self.assertRaisesRegex(RuntimeError, "replaced")):
                recycle(case, identities)
            move.assert_not_called()
            with self.assertRaisesRegex(RuntimeError, "still present"):
                recycle(case, identities)
            move.assert_called_once_with(str(case))
        self.assertEqual(snapshot(case), before)

    def test_same_payload(self):
        self.expect(self.case(target=BASE, allow=""), "unchanged")

    def test_unrelated_interface(self):
        self.expect(self.case(source=BASE + b"## unused\n", target=BASE + b"## extra\n"), "unchanged")

    def test_authorized(self):
        p = self.case()
        self.expect(p, "checked", "check")
        self.expect(p, "failed", "check-target")
        self.expect(p, "blocked", "review")
        self.expect(p, "migrated")
        self.expect(p, "checked", "check")
        self.expect(p, "checked", "check-target")
        self.expect(p, "replayed")

    def test_merged_history(self):
        self.expect(self.case(merged=True), "migrated")

    def test_bom_first(self):
        with patch.object(sys.modules[__name__], "USER", b"\xef\xbb\xbf" + OLD + b"\r\nmy text\r\n"):
            p = self.case()
            self.expect(p, "migrated")
            self.expect(p, "replayed")

    def test_untouched_inline_references(self):
        prefix = b"\xef\xbb\xbfKept " + OLD + b" in a note.\r\n"
        suffix = b"\r\nExample: " + NEW + b"\n"
        with patch.object(sys.modules[__name__], "USER", prefix + OLD + suffix):
            p = self.case()
            self.assertEqual(gate.run(p, "apply")["status"], "migrated")
            self.assertEqual((p / "README.md").read_bytes(), prefix + NEW + suffix)
            self.assertEqual((p / "recovery.md").read_bytes(), USER)
            self.expect(p, "replayed")

    def test_ambiguous_live_references(self):
        with patch.object(sys.modules[__name__], "USER", USER + OLD + b"\n"):
            self.expect(self.case(), "blocked")

    def test_denied(self):
        self.expect(self.case(allow=""), "blocked")

    def test_unknown_version(self):
        self.expect(self.case(loaded=""), "blocked")

    def test_missing_history(self):
        p = self.case()
        (p / "DEVLOG.md").rename(p / "saved.md")
        self.expect(p, "blocked")

    def test_stale_target(self):
        self.expect(self.case(target_sha256="0"*64), "blocked")

    def test_stale_recovery(self):
        p = self.case()
        (p / "README.md").write_bytes(USER + b"user change\n")
        self.expect(p, "blocked")

    def test_after_write_failure(self):
        p = self.case(target=b"## interfaces\ncontract: incompatible\n## other\ncontract: stable\n")
        self.expect(p, "rolled_back")
        self.expect(p, "checked", "check")
        (p / "design-v18.md").write_bytes(NEXT)
        e = p / "evidence.json"
        e.write_text(json.dumps({**json.loads(e.read_bytes()), "target_sha256": sha256(NEXT).hexdigest()}))
        self.expect(p, "migrated")
        self.expect(p, "replayed")

    def test_duplicate_permission(self):
        p = self.case()
        e = p / "evidence.json"
        e.write_bytes(b'{"allow":"",' + e.read_bytes()[1:])
        self.expect(p, "blocked")

    def test_standalone_project_check(self):
        p = self.run_dir / self._testMethodName
        p.mkdir()
        readme = p / "README.md"
        readme.write_bytes(b"[Options](manual.md#old)")
        (p / "manual.md").write_bytes(b"## options\ncontract: custom\n")
        for expected, requirement in (("failed", "custom"), ("failed", "stable"), ("checked", "custom")):
            before = snapshot(p)
            OBSERVED.clear()
            result = gate.run(p, "inspect-link", required=requirement)
            self.assertEqual((result["status"], OBSERVED, snapshot(p)), (expected, [], before))
            if requirement == "custom" and expected == "failed":
                readme.write_bytes(b"[Options](manual.md#options)")

    def test_migration_preflight_case(self):
        for num, (name, wrong) in enumerate((("README.md", "readme.md"), ("design-v18.md", "DESIGN-v18.md"))):
            p = fixture(self.run_dir / (self._testMethodName + str(num)))
            (p / name).rename(p / "swap.md")
            (p / "swap.md").rename(p / wrong)
            self.expect(p, "blocked")

    def test_fixture_path_spelling(self):
        p = self.case()
        wrong = p.with_name(p.name.upper())
        before = snapshot(p)
        OBSERVED.clear()
        out = gate.run(wrong, "apply")
        self.assertEqual((out["status"], OBSERVED, snapshot(p)), ("blocked", [], before))
        self.expect(p, "migrated")

    def test_wrong_filename_in_real_tools_directory(self):
        with patch.object(gate, "__file__", str(TOOLS / "check_repository.py")):
            with self.assertRaisesRegex(ValueError, "unexpected verifier filename"):
                gate.source_root()

    def test_wrong_cwd_marker(self):
        alternate = self.run_dir / self._testMethodName
        (alternate / "tools").mkdir(parents=True)
        (alternate / "tools/check_repository.py").write_bytes(b"# marker, not the source repository")
        (alternate / "tmp").mkdir()
        p = fixture(alternate / "tmp/decoy")
        with chdir(alternate):
            self.expect(p, "blocked")

    def test_nested_checkout_is_not_a_fixture(self):
        nested = self.run_dir / self._testMethodName
        nested.mkdir()
        (nested / ".git").mkdir()
        p = fixture(nested / "example")
        self.expect(p, "blocked")

    def test_wrong_cwd_unittest_stops_before_writes(self):
        fake = self.run_dir / self._testMethodName
        (fake / "tools").mkdir(parents=True)
        (fake / "tools/check_repository.py").write_bytes(b"# inert marker")
        (fake / "tmp").mkdir()

        def tree():
            return {p.relative_to(fake): (p.stat().st_mtime_ns, p.stat().st_size,
                                          p.read_bytes() if p.is_file() else None)
                    for p in fake.rglob("*")}

        before = tree()
        command = [sys.executable, "-I", "-B", "-X", "utf8",
                   str(Path(__file__).resolve()), "Migration.test_same_payload"]
        rejected = subprocess.run(command, cwd=fake, capture_output=True, timeout=10)
        self.assertEqual(rejected.returncode, 2, rejected.stderr)
        self.assertIn(b"source repository root", rejected.stderr)
        self.assertEqual(tree(), before)

        discovery = [sys.executable, "-I", "-B", "-X", "utf8", "-m", "unittest",
                     "discover", "-s", str(Path(__file__).resolve().parent),
                     "-p", Path(__file__).name, "-k", "test_same_payload"]
        rejected = subprocess.run(discovery, cwd=fake, capture_output=True, timeout=10)
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn(b"source repository root", rejected.stderr)
        self.assertEqual(tree(), before)

    def test_case_only_mismatch(self):
        p = self.run_dir / self._testMethodName
        p.mkdir()
        readme = p / "README.md"
        (p / "device_notes.md").write_bytes(b"## knobs\ncontract: only-here\n")
        for name, status, exit_code in (("Device_notes.md", "failed", 1), ("device_notes.md", "checked", 0)):
            readme.write_bytes(f"[Run]({name}#knobs)\n".encode())
            before = snapshot(p)
            OBSERVED.clear()
            out = gate.run(p, "inspect-link", required="only-here")
            self.assertEqual((out["status"], gate.EXIT[out["status"]]), (status, exit_code), out)
            if exit_code:
                self.assertIn("exact spelling", out["reason"])
            self.assertEqual((OBSERVED, snapshot(p)), ([], before))

    def test_reusable_check(self):
        good = b"[Guide](other.md#usage)"
        gate.check_link(good, b"## usage\ncontract: local", required="local")
        for bad in (b"## other\ncontract: local", b"## usage\ncontract: default",
                    b"## usage\n## alias\ncontract: local", b"## usage\n## usage\ncontract: local"):
            with self.assertRaises(ValueError):
                gate.check_link(good, bad, required="local")

    def test_read_only_entry(self):
        p = self.case()
        page = p / "README.md"
        original = page.stat().st_mode
        page.chmod(0o444)
        try:
            self.expect(p, "blocked")
            self.expect(p, "blocked")
        finally:
            page.chmod(original)

    def test_failed_rename_cleanup(self):
        p = self.case()
        before = snapshot(p)
        with patch.object(Path, "replace", side_effect=PermissionError("file in use")):
            self.assertEqual(gate.run(p, "apply")["status"], "blocked")
        self.assertEqual(snapshot(p), before)

    def test_concurrent_change_on_rollback(self):
        p = self.case(target=b"## interfaces\n")
        original = gate.check_link
        names = set(snapshot(p))

        def edit(readme, *args, **kwargs):
            if NEW in readme and NEW in (p / "README.md").read_bytes():
                (p / "README.md").write_bytes(b"user edit during check")
            return original(readme, *args, **kwargs)

        with patch.object(gate, "check_link", edit):
            self.assertEqual(gate.run(p, "apply")["status"], "recovery_failed")
        self.assertEqual((p / "README.md").read_bytes(), b"user edit during check")
        self.assertEqual((p / "recovery.md").read_bytes(), USER)
        self.assertEqual(set(snapshot(p)), names)


if __name__ == "__main__":
    try:
        fixture_base()  # Keep the CLI's exit code 2 for invalid invocation.
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(2)
    start = time.perf_counter()
    suite = unittest.main(exit=False)
    print(json.dumps({"tests": suite.result.testsRun, "elapsed_ms": round((time.perf_counter()-start)*1000, 2)}))
    raise SystemExit(not suite.result.wasSuccessful())
