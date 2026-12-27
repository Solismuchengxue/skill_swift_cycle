import importlib.util
from contextlib import closing
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path


SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills/swift-cycle/scripts/verify_local_project.py"
)
PROJECT = "fixture-one"
ROOT = r"F:\Work\Handoff"


class HandoffSourceTests(unittest.TestCase):
    """Static contract checks, separate from live chat receipts."""

    def test_explicit_command_and_package_independence(self):
        package = SCRIPT.parents[1]
        entry = (package / "SKILL.md").read_text("utf-8")
        self.assertIn("$swift-cycle handoff", entry)
        self.assertIn("references/lifecycle-and-closeout.md#handoff", entry)
        self.assertLess(entry.index("#handoff"), entry.index("#work-start-and-handoff"))
        for path in package.rglob("*"):
            if path.suffix in (".md", ".yaml", ".py"):
                self.assertNotIn("agent-handoff", path.read_text("utf-8").lower(), str(path))

    def test_handoff_message_forms(self):
        """Replay the two documented forms, without dispatching a chat."""
        ref = SCRIPT.parents[1] / "references/lifecycle-and-closeout.md"
        source = ref.read_text("utf-8").split('id="handoff">')[1].split("### 来源执行")[0]
        forms = [line.split("`")[1] for line in source.splitlines()
                 if line.startswith(("- **纯文本**", "- **技能菜单**"))]
        self.assertEqual(forms, ["$swift-cycle handoff", "[$swift-cycle](<入口>) handoff"])
        # The host can serialize a doubled separator inside a Windows path.
        entry = r"C:\Users\Example\.agents\skills\swift-cycle\SKILL.md"
        menu = r"[$swift-cycle](C:\Users\Example\\.agents\skills\swift-cycle\SKILL.md) handoff"
        expected = forms[1].replace("<入口>", entry)

        def matches(text):
            # Model the documented Windows comparison with a known trusted entry.
            message = text.strip()
            if message == forms[0]:
                return True
            prefix, suffix = forms[1].split("<入口>")
            if not (message.startswith(prefix) and message.endswith(suffix)):
                return False
            path = message[len(prefix):-len(suffix)].replace("/", "\\")
            if not path.startswith("C:\\") or path.endswith("\\"):
                return False
            return "\\".join(part for part in path.split("\\") if part) == entry

        for text in (" $swift-cycle handoff\n", menu + "\n", expected, expected.replace("\\", "/")):
            self.assertTrue(matches(text), text)
        for text in (menu.replace("Example", "Other"), menu.replace("$swift-cycle", "$other"),
                     forms[1].replace("<入口>", "https://example.org/swift-cycle/SKILL.md"),
                     forms[1].replace("<入口>", "swift-cycle/SKILL.md"),
                     forms[1].replace("<入口>", entry + "?v=1"),
                     menu.replace("SKILL.md", "../SKILL.md"), menu.replace("SKILL.md", "SKILL.md#x"),
                     menu + " now", "> " + menu, "`" + menu + "`", menu + "\n" + menu,
                     "`$swift-cycle handoff`  \n",
                     "$swift-cycle  handoff", "$swift-cycle handoff now", "handoff"):
            self.assertFalse(matches(text), text)

        for command in ("help handoff", "status", "health", "review handoff", "upgrade v1.9.0",
                        "init", "adopt", "requirements", "design", "plan", "docs", "lessons",
                        "implement", "cleanup", "accept", "handoff $swift-cycle status"):
            for form in (forms[0], menu):
                self.assertFalse(matches(form.removesuffix("handoff") + command), command)

    def assert_command_examples(self, anchor, expected):
        def section(path):
            return path.read_text("utf-8").split(f'id="{anchor}">', 1)[1].split('<a id=', 1)[0]

        entry = section(SCRIPT.parents[1] / "SKILL.md")
        names = [line.split("`")[1] for line in entry.splitlines() if line.startswith("- `")]
        self.assertEqual(names, expected)
        for manual in ("MANUAL.md", "MANUAL.zh-CN.md"):
            with self.subTest(manual=manual):
                examples = section(SCRIPT.parents[3] / "docs" / manual)
                self.assertEqual([line.split("`")[1].split()[1] for line in examples.splitlines()
                                  if line.startswith("- `$swift-cycle ")], names)
                if "help" in names:
                    self.assertIn("$swift-cycle help handoff", examples)

    def test_readonly_commands_match_both_manuals(self):
        self.assert_command_examples("readonly-commands", ["help", "status", "health", "review", "upgrade"])

    def test_task_commands_match_both_manuals(self):
        self.assert_command_examples("task-commands", [
            "init", "adopt", "requirements", "design", "plan", "docs", "lessons",
            "implement", "cleanup", "accept",
        ])

    def test_menu_verification_at_both_ends(self):
        package = SCRIPT.parents[1]
        entry = (package / "SKILL.md").read_text("utf-8").split("#handoff)")[0]
        self.assertIn("技能菜单", entry)
        ref = (package / "references/lifecycle-and-closeout.md").read_text("utf-8")
        source = ref.split('id="handoff">')[1].split("### 来源执行")[0]
        guards = self.successor_payload().split("set_thread_archived")[0]
        for guard in (source, guards):
            for term in ("原始消息", "技能菜单", "独立核实", "工具转发", "交接到新聊天"):
                with self.subTest(term=term):
                    self.assertIn(term, guard)
        self.assertIn("重复分隔符", source)
        self.assertIn("无需菜单信息", source)
        self.assertIn("仅菜单形式", guards)
        self.assertIn("不归档", guards)
        self.assertIn("不读取链接目标", source)
        self.assertIn("同一次派发", ref.split("### 中断后对账")[1].split("### 接班载荷")[0])

    def test_native_turn_is_required_for_both_message_forms(self):
        ref = (SCRIPT.parents[1] / "references/lifecycle-and-closeout.md").read_text("utf-8")
        source = ref.split('id="handoff">', 1)[1].split("### 来源执行", 1)[0]
        receiver = self.successor_payload().split("set_thread_archived", 1)[0]
        for side, rules in (("source", source), ("receiver", receiver)):
            with self.subTest(side=side):
                self.assertIn("消息或回合标识", rules)
                self.assertIn("初始提示", rules)
                self.assertIn("工具转发", rules)
                self.assertIn("用户直", rules)
        self.assertIn("遇截断先补读", source)
        self.assertIn("无法补全消息", receiver)
        self.assertNotIn("create_thread", receiver)

    def test_receipt_and_archive_contract(self):
        ref = SCRIPT.parents[1] / "references/lifecycle-and-closeout.md"
        route = ref.read_text("utf-8").split('<a id="handoff">')[1].split("\n## ", 2)[1]
        source, payload = route.split("### 接班载荷")
        for term in ("工具转发", "来源不明", "禁止再建", "clientThreadId", "不重试",
                     "target.environment.type=local", "verify_local_project.py", "标题"):
            self.assertIn(term, source)
        self.assertNotIn("$swift-cycle handoff", payload)
        self.assertLess(payload.index("原生派发来源"), payload.index("set_thread_archived"))
        self.assertLess(payload.index("archived=true"), payload.index("归档确认后"))
        for term in ("threadId", "hostId", "projectId", "cwd", "不是自己", "不换目标"):
            self.assertIn(term, payload)

    @staticmethod
    def successor_payload():
        ref = SCRIPT.parents[1] / "references/lifecycle-and-closeout.md"
        section = ref.read_text("utf-8").split("### 接班载荷", 1)[1]
        return section.split("```text", 1)[1].split("```", 1)[0]

    def test_interrupted_handoff_contract_travels_with_successor(self):
        payload = self.successor_payload()
        for term in ("原派发", "不重复归档", "归档列表", "未找到", "拒绝", "未决"):
            with self.subTest(term=term):
                self.assertIn(term, payload)
        self.assertLess(payload.index("不重复归档"), payload.index("set_thread_archived"))

    def test_pending_dispatch_stays_with_original_successor(self):
        ref = SCRIPT.parents[1] / "references/lifecycle-and-closeout.md"
        recovery = ref.read_text("utf-8").split("### 中断后对账", 1)[1].split("### 接班载荷", 1)[0]
        self.assertIn("重复命令沿用同一派发", recovery)
        self.assertIn("不替它归档", recovery)
        self.assertIn("禁止补发", recovery)

    def test_archive_refusal_and_incomplete_history_stop_retries(self):
        guards = self.successor_payload().split("set_thread_archived", 1)[0]
        self.assertIn("记录不全不能当作未调用", guards)
        self.assertIn("明确拒绝则停止", guards)
        self.assertIn("即使后来列表变化也不重试或推进业务", guards)
        self.assertIn("精确来源 ID 已归档且证据一致", guards)
        self.assertIn("原调用结果仍标未决", guards)
        self.assertIn("证据矛盾时暂停", guards)

    def test_bilingual_command_examples(self):
        root = SCRIPT.parents[3]
        for suffix in (".md", ".zh-CN.md"):
            guide = "docs/MANUAL" + suffix
            home = (root / ("README" + suffix)).read_text("utf-8")
            self.assertIn(guide + "#handoff", home)
            self.assertIn("\n$swift-cycle handoff\n", home)
            manual = (root / guide).read_text("utf-8")
            self.assertIn("\n$swift-cycle handoff\n", manual)
            menu = "技能菜单" if suffix == ".zh-CN.md" else "skill menu"
            self.assertIn(menu, home)
            self.assertIn(menu, manual.split('<a id="handoff">')[1].split("<a id=")[0])


class VerifyLocalProjectTests(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location("verify_local_project", SCRIPT)
        self.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)
        temporary = tempfile.TemporaryDirectory(dir=SCRIPT.parents[3] / "tmp")
        self.addCleanup(temporary.cleanup)
        self.database = Path(temporary.name) / "desktop.sqlite"
        with closing(sqlite3.connect(self.database, isolation_level=None)) as connection:
            connection.execute("CREATE TABLE settings (scope, key, value)")

    def register(self, roots, *, key=PROJECT, identifier=PROJECT):
        with closing(sqlite3.connect(self.database, isolation_level=None)) as connection:
            connection.execute(
                "INSERT INTO settings VALUES (?, ?, ?)",
                (
                    "desktop", "local-projects",
                    json.dumps({key: {"id": identifier, "rootPaths": roots}}),
                ),
            )

    def test_verified_registered_project_does_not_need_git_metadata(self):
        self.register([ROOT])
        self.assertEqual(
            self.module.verify_project(self.database, PROJECT, r"\\?\f:\WORK\Handoff" + "/"),
            {"projectId": PROJECT, "hostId": "local", "path": ROOT},
        )

    def test_rejects_source_directory_nested_below_project(self):
        self.register([ROOT])
        with self.assertRaisesRegex(ValueError, "does not match"):
            self.module.verify_project(self.database, PROJECT, ROOT + r"\child")

    def test_same_directory_cannot_substitute_for_source_project_id(self):
        self.register([ROOT], key="other-project", identifier="other-project")
        with self.assertRaisesRegex(ValueError, "unique"):
            self.module.verify_project(self.database, PROJECT, ROOT)

        self.register([r"F:\Other"])
        with self.assertRaisesRegex(ValueError, "does not match"):
            self.module.verify_project(self.database, PROJECT, ROOT)

    def test_rejects_drive_relative_path_even_when_registration_matches(self):
        relative = r"F:Work\Handoff"
        self.register([relative])
        with self.assertRaisesRegex(ValueError, "absolute Windows path"):
            self.module.verify_project(self.database, PROJECT, relative)

    def test_rejects_multi_root_project_even_if_one_root_matches(self):
        self.register([ROOT, r"F:\Other"])
        with self.assertRaisesRegex(ValueError, "one root"):
            self.module.verify_project(self.database, PROJECT, ROOT)

    def test_rejects_missing_or_ambiguous_project_identity(self):
        with self.assertRaisesRegex(ValueError, "unique"):
            self.module.verify_project(self.database, PROJECT, ROOT)
        self.register([ROOT])
        self.register([ROOT])
        with self.assertRaisesRegex(ValueError, "unique"):
            self.module.verify_project(self.database, PROJECT, ROOT)

    def test_rejects_registered_key_with_mismatched_embedded_identity(self):
        self.register([ROOT], identifier="different-project")
        with self.assertRaisesRegex(ValueError, "identity"):
            self.module.verify_project(self.database, PROJECT, ROOT)

    def test_does_not_create_missing_database(self):
        path = self.database.parent / "missing.sqlite"
        with self.assertRaises(sqlite3.Error):
            self.module.verify_project(path, PROJECT, ROOT)
        self.assertFalse(path.exists())


    def test_invalid_windows_paths(self):
        for path in ("", r"F:Work", r"\Work", r"\\.\C:\Work", ROOT + r"\..\Handoff"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                self.module.canonical_windows_path(path)

    def test_unc_registration(self):
        self.register([r"\\server\share\project"])
        self.assertEqual(self.module.verify_project(
            self.database, PROJECT, r"\\?\UNC\SERVER\share\project")["projectId"], PROJECT)

    def test_rejects_conflicting_or_wrapped_registration(self):
        record = {"id": PROJECT, "rootPaths": [ROOT]}
        duplicate = '{"id":"other",' + json.dumps(record)[1:]
        cases = {
            "duplicate identity": '{"fixture-one":' + duplicate + '}',
            "encoded string": json.dumps({PROJECT: json.dumps(record)}),
            "other host": json.dumps({PROJECT: dict(record, hostId="remote")}),
            "other kind": json.dumps({PROJECT: dict(record, projectKind="remote")}),
        }
        for name, value in cases.items():
            with closing(sqlite3.connect(self.database, isolation_level=None)) as db:
                db.execute("DELETE FROM settings")
                db.execute("INSERT INTO settings VALUES ('desktop','local-projects',?)",
                           (value,))
            with self.subTest(case=name), self.assertRaises(ValueError):
                self.module.verify_project(self.database, PROJECT, ROOT)

    def test_invalid_registration_shape(self):
        for data in ("{}", "null", '{"id":"fixture-one","rootPaths":[false]}'):
            with closing(sqlite3.connect(self.database, isolation_level=None)) as db:
                db.execute("DELETE FROM settings")
                db.execute("INSERT INTO settings VALUES ('desktop','local-projects',?)",
                           (json.dumps({PROJECT: json.loads(data)}),))
            with self.subTest(data=data), self.assertRaises(ValueError):
                self.module.verify_project(self.database, PROJECT, ROOT)


if __name__ == "__main__":
    unittest.main()
