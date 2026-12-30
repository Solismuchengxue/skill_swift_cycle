"""Exercise one-shot triggers using disposable, non-executing Python and JS inputs."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch


TOOLS = Path(__file__).resolve().parents[1] / "tools"
TOOL = TOOLS / "readonly_trigger.py"
sys.path.insert(0, str(TOOLS))
import readonly_trigger as gate

sys.path.insert(0, str(TOOLS.parent / "tests"))
from workspace import FixtureCase

PY = {"stack": "python", "read_only": True}
JS = {"stack": "node", "read_only": True}
PASS = ("complete", "pass")
FAIL = ("complete", "fail")
BLOCKED = ("blocked", None)
SKIP = ("not_triggered", None)


def snapshot(root):
    return {p.relative_to(root): (p.stat().st_mtime_ns, p.stat().st_mode,
                                  hashlib.sha256(p.read_bytes()).digest() if p.is_file() else None)
            for p in [root, *root.rglob("*")]}


class BoundaryTests(unittest.TestCase):
    def test_wrong_filename_in_real_tools_directory(self):
        with patch.object(gate, "__file__", str(TOOLS / "check_repository.py")):
            self.assertIsNone(gate.checkout_root())

    def test_detached_copy_cannot_use_ancestor_marker(self):
        with patch.object(gate, "__file__", __file__):
            self.assertIsNone(gate.checkout_root())

    def test_wrong_tmp_spelling_before_policy(self):
        with patch.object(gate.os, "scandir", side_effect=AssertionError("unexpected lookup")):
            with self.assertRaises(ValueError):
                gate.fixture_file(Path.cwd() / "TMP" / "case" / "policy.json", 100)


class TriggerTests(FixtureCase):
    @classmethod
    def setUpClass(cls):
        root = gate.checkout_root()
        if root is None or root.parts != Path.cwd().resolve().parts:
            raise RuntimeError("run tests from the tool's repository root")
        tmp = root / "tmp"
        if tmp.is_symlink() or tmp.is_junction() or not tmp.is_dir() or tmp.resolve() != tmp:
            raise RuntimeError("tests require an existing, non-linked tmp/ directory")
        cls.root = cls.workspace(tmp, "trigger_") / "run"
        cls.root.mkdir()
        cls.sources = {
            "py": (PY, "raise SystemExit(73)\n# 合成输入\n"),
            "js": (JS, 'export const text = "测试"; throw new Error(text);\n'),
            "badpy": (PY, "def f(:\n"),
            "badjs": (JS, "export const invalid = ;"),
            "blank": (PY, b"  \n"),
            "bytes": (JS, b"\xff"),
            "large": (PY, b"#" * (256 * 1024 + 1)),
        }
        policy = {name: entry for name, (entry, _) in cls.sources.items()}
        policy.update({"denied": dict(PY, read_only=False), "number": dict(JS, read_only=1),
                       "extra": dict(PY, command="anything"), "unsupported": dict(PY, stack="exec"),
                       "missing": JS, "linked": PY, "nested": PY})
        nested = cls.root / "projects" / "nested"
        (nested / ".git").mkdir(parents=True)
        (nested / "main.py").write_text("x = 1", encoding="utf-8")
        (cls.root / "policy.json").write_text(json.dumps(policy), encoding="utf-8")
        for name, (entry, source) in cls.sources.items():
            base = cls.root / "projects" / name
            base.mkdir(parents=True)
            file = "main.py" if entry == PY else "index.mjs"
            (base / file).write_bytes(source.encode() if isinstance(source, str) else source)
        linked = cls.root / "projects" / "linked"
        linked.mkdir()
        cls.linked = cls.root.parent / "linked_policy"
        cls.linked.mkdir()
        (cls.linked / "policy.json").write_text(json.dumps(policy), encoding="utf-8")
        (linked / "main.py").hardlink_to(cls.linked / "policy.json")
        cls.nested = cls.root.parent / "child" / "tools" / TOOL.name
        cls.nested.parent.mkdir(parents=True)
        cls.nested.write_bytes(TOOL.read_bytes())
        cls.nested_test = cls.nested.parents[1] / "tests" / Path(__file__).name
        cls.nested_test.parent.mkdir()
        cls.nested_test.write_bytes(Path(__file__).read_bytes())
        cls.nested_test.with_name("workspace.py").write_bytes(Path(__file__).with_name("workspace.py").read_bytes())
        (cls.root.parent / "tmp").mkdir()
        policy_path = cls.root / "policy.json"
        policy = json.loads(policy_path.read_text("utf-8"))
        policy.update({"label": PY, "entrycase": JS})
        policy_path.write_text(json.dumps(policy), encoding="utf-8")
        for directory, filename, text in (("Label", "main.py", "x = 1"),
                                          ("entrycase", "INDEX.mjs", "export const x = 1;")):
            target = cls.root / "projects" / directory
            target.mkdir()
            (target / filename).write_text(text, encoding="utf-8")
        cls.before = snapshot(cls.root.parent)

    def tearDown(self):
        self.assertEqual(self.before, snapshot(self.root.parent))

    def invoke(self, event, code, *, root=None, cwd=None, tool=TOOL, **env):
        payload = event if isinstance(event, bytes) else json.dumps(event).encode()
        proc = subprocess.run([sys.executable, "-I", "-B", str(tool), "--fixtures", str(root or self.root)],
                              input=payload, capture_output=True, timeout=15, cwd=cwd,
                              env={**os.environ, **env})
        self.assertEqual(proc.returncode, code, (proc.stdout, proc.stderr))
        self.assertEqual(proc.stderr, b"")
        return proc.stdout

    def check(self, expected, code=0, event="regression", **options):
        data = self.invoke({"event": event, "projects": list(expected)}, code, **options)
        rows = json.loads(data)["results"]
        self.assertEqual([(r["project"], (r["status"], r["verdict"])) for r in rows],
                         list(expected.items()))
        for row in rows:
            if row["status"] == "complete":
                src = self.sources[row["project"]][1].encode()
                self.assertEqual(row["source_sha256"], hashlib.sha256(src).hexdigest())
            else:
                self.assertNotIn("source_sha256", row)
        return data

    def test_success_and_byte_identical_replay(self):
        pair = {"py": PASS, "js": PASS}
        self.assertEqual(self.check(pair), self.check(pair, NODE_OPTIONS="--invalid-option"))

    def test_invalid_program_cannot_poison_neighbor(self):
        for name, neighbor in [("badpy", "js"), ("badjs", "py")]:
            with self.subTest(failure=name):
                first = self.check({name: FAIL, neighbor: PASS}, 1)
                reverse = self.check({neighbor: PASS, name: FAIL}, 1)
                self.assertEqual(json.loads(first)["results"], json.loads(reverse)["results"][::-1])

    def test_blocked_and_failed_remain_distinct(self):
        self.check({"denied": BLOCKED, "badjs": FAIL, "number": BLOCKED, "py": PASS}, 2)
        self.check({"missing": BLOCKED, "extra": BLOCKED, "unsupported": BLOCKED,
                    "unknown": BLOCKED, "js": PASS}, 2)

    def test_bad_input_file_does_not_expand_scope(self):
        self.check({"blank": BLOCKED, "bytes": BLOCKED, "large": BLOCKED,
                    "linked": BLOCKED, "js": PASS}, 2)

    def test_exact_policy_path_spelling(self):
        first = self.check({"label": BLOCKED, "entrycase": BLOCKED, "js": PASS, "py": PASS}, 2)
        reverse = self.check({"py": PASS, "js": PASS, "entrycase": BLOCKED, "label": BLOCKED}, 2)
        self.assertEqual(json.loads(first)["results"], json.loads(reverse)["results"][::-1])
        self.assertEqual(first, self.check({"label": BLOCKED, "entrycase": BLOCKED, "js": PASS, "py": PASS}, 2))

    def test_ignore_before_consulting_policy(self):
        self.check({"py": SKIP, "unknown": SKIP}, event="docs", root=self.root / "absent")

    def test_no_runtime_is_not_a_syntax_failure(self):
        self.check({"js": BLOCKED, "py": PASS}, 2, PATH="")

    def test_reject_linked_policy_and_wrong_root(self):
        self.check({"nested": BLOCKED, "py": PASS}, 2)
        for root in (self.linked, Path.cwd(), self.root / "projects" / "..", self.root / "absent"):
            with self.subTest(root=root):
                self.check({"py": BLOCKED, "js": BLOCKED}, 2, root=root)

    def test_child_tool_cannot_read_parent_fixtures(self):
        self.check({"py": BLOCKED, "js": BLOCKED}, 2, tool=self.nested, cwd=Path.cwd())

    def test_wrong_caller_stops_before_fixture_creation(self):
        proc = subprocess.run([sys.executable, "-I", "-B", str(self.nested_test),
                               "TriggerTests.test_success_and_byte_identical_replay"],
                              cwd=self.root.parent, capture_output=True, timeout=10)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn(b"run tests from the tool's repository root", proc.stderr)
        self.assertEqual(list((self.root.parent / "tmp").iterdir()), [])

    def test_reject_ambiguous_or_excessive_event(self):
        event = {"event": "regression", "projects": ["py"]}
        for bad in (b"{}", b"\xff", b" " * 65537, b'{"event":"x","event":"y","projects":["py"]}',
                    dict(event, command="extra"), dict(event, projects=["../js"]),
                    dict(event, projects=["js", "js"]), dict(event, projects=["PY"]),
                    dict(event, projects=[f"p{i}" for i in range(33)]), dict(event, projects=[])):
            with self.subTest(case=str(bad)[:60]):
                received = json.loads(self.invoke(bad, 2))
                self.assertEqual(received["results"], [])
                self.assertTrue(received["error"])


if __name__ == "__main__":
    unittest.main()
