"""Regression tests. Mutations substitute reads in memory, never edit the real project."""
from io import StringIO
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_repository as repo


def sample(guide, operation):
    """Mutate the first table of a shared task group, independent of the row count."""
    name = "project-setup"
    text = (repo.ROOT / guide).read_text("utf-8")
    pos = text.index('<a id="' + name + '">')
    row = text.index("| **", pos)
    end = text.index("\n", row)
    return text[:row] + operation(text[row:end]) + text[end:]


class LifecycleTests(unittest.TestCase):
    """Check the rules visible from each route, without inferring agent behavior."""

    @classmethod
    def setUpClass(cls):
        package = repo.ROOT / repo.PACKAGE
        cls.entry = repo.Page((package / "SKILL.md").read_text("utf-8"))
        cls.sections, cls.links = {}, {}
        refs = package / "references"
        cls.index_rules(refs / "lifecycle-and-closeout.md")
        cls.index_rules(refs / "document-profiles.md", {
            "代码组织与能力复用": 2, "有界整理": 3, "临时材料与回收": 3,
        })
        cls.index_rules(refs / "governance-boundaries.md", {"项目体检": 2})

    @classmethod
    def index_rules(cls, path, titles=None):
        page = repo.Page(path.read_text("utf-8"))
        section = None
        for block in page.blocks:
            if block["type"] == "heading":
                title = repo.label(block)
                level = block["attrs"]["level"]
                wanted = 2 if titles is None else titles.get(title)
                section = title if level == wanted else None
                if not section:
                    continue
                if section in cls.sections:
                    raise AssertionError(f"Ambiguous rule heading: {section}")
                cls.sections[section] = []
                cls.links[section] = set()
            if section:
                cls.links[section].update(unquote(n["attrs"]["url"]) for n in repo.walk([block])
                                          if n["type"] == "link")
            if section and block["type"] == "list":
                cls.sections[section].extend(repo.label(item) for item in block["children"])
            elif section and block["type"] == "paragraph":
                cls.sections[section].append(repo.label(block))

    def require_together(self, section, *terms):
        self.assertTrue(any(all(term in block for term in terms)
                            for block in self.sections[section]), (section, terms))

    def test_milestone_code_review_limits(self):
        self.require_together("里程碑验收与技术债", "本期有代码变更", "补丁", "基线", "应用顺序", "可重建")
        self.require_together("里程碑验收与技术债", "重复实现", "动态注册", "外部入口", "疑点", "不据此删除")

    def test_conditional_checks_remain_reachable_from_required_sections(self):
        for section, title, terms in (
            ("每包同步与轻巡", "恢复核对", ("接续版本", "原工作树", "自动维护不能替代恢复")),
            ("每包同步与轻巡", "打包与交互", ("实际入包", "分发许可")),
            ("完成判断", "里程碑验收与技术债", ("总体退出条件", "人工确认")),
            ("完成判断", "运行与复评", ("环境", "恢复条件", "窗口")),
        ):
            with self.subTest(section=section, title=title):
                self.assertIn("#" + title, self.links[section])
                self.require_together(title, *terms)

    def test_maintenance_rules_keep_exceptions_with_triggers(self):
        cases = [
            ("代码组织与能力复用", ("按职责命名", "迁移", "保留阶段编号", "固定引用")),
            ("代码组织与能力复用", ("启动入口", "打包", "回退", "各有入口", "外部调用方", "用户入口验证", "已退役")),
            ("有界整理", ("常驻指令", "授权边界", "未结项", "首败", "恢复条件", "省略必读内容", "同包条件")),
        ]
        for heading, terms in cases:
            with self.subTest(heading=heading, terms=terms):
                self.require_together(heading, *terms)

    def test_temporary_materials_revisited_when_dependencies_change(self):
        self.require_together("完成判断", "临时", "后续依赖", "原址", "引用", "未结")

    def test_cleanup_outcome_keeps_distinct_measures(self):
        self.require_together("临时材料与回收", "嵌套仓库", "硬链接", "重建")
        self.require_together("临时材料与回收", "归位", "回收站", "实际释放", "净变化")

    def test_changes_follow_actual_use_without_planning_disposal(self):
        self.require_together("每包同步与轻巡", "探索", "无需预定去留", "首败")
        self.require_together("每包同步与轻巡", "职责", "位置", "用途", "仍在用", "失效", "重新生成", "获准")
        self.assertIn("lifecycle-and-closeout.md#incremental-check", self.links["有界整理"])
        self.require_together("有界整理", "现行入口", "冻结原件", "重新采用", "来源")

    def test_retirement_keeps_other_uses_and_resume_evidence(self):
        self.require_together("完成判断", "中断", "接续", "退役")
        self.assertIn("#审查交付与退役", self.links["完成判断"])
        self.require_together("审查、交付与退役", "分别结束", "审查", "迁移", "验证", "原件", "复验", "恢复", "授权")
        self.require_together("临时材料与回收", "自建", "无人使用", "不承担恢复", "候选")
        self.require_together("临时材料与回收", "自建", "当次授权", "恢复点", "固定合同")
        self.require_together("里程碑验收与技术债", "复用包内证据", "跨包", "阶段措施")

    def test_cleanup_advice_and_verified_retirement_have_different_limits(self):
        self.require_together("项目体检", "清理", "使用者", "生成流程", "可恢复性", "只读")
        self.require_together("临时材料与回收", "重跑", "升级", "重现", "未实测")
        self.require_together("临时材料与回收", "回收站", "不永久删除")

    def test_long_records_before_work(self):
        self.assertIn("references/lifecycle-and-closeout.md#work-start-and-handoff", self.entry.hrefs)
        self.require_together("每包同步与轻巡", "独立只读核对", "逐段", "正文", "阻塞", "位置", "补读")

    def test_status_reconciliation_on_progress(self):
        self.require_together("每包同步与轻巡", "进度", "同一事项", "版本", "范围", "原项",
                              "只读", "仅准追加", "取消授权", "冻结")

    def test_evidence_scope_at_closeout(self):
        self.require_together("完成判断", "脚本", "依赖", "本机", "独立检出", "异机", "复算")

    def test_locate_project_records(self):
        self.require_together("每包同步与轻巡", "定位入口", "项目指引", "等价记录", "文件名", "存档")

    def test_compare_status_at_the_right_time(self):
        self.require_together("每包同步与轻巡", "同一事项", "版本", "时点", "范围", "冻结")

    def test_trace_changed_tasks(self):
        self.require_together("每包同步与轻巡", "改写", "移动", "重复", "正文", "去向", "未结")

    def test_check_claims_individually(self):
        self.require_together("完成判断", "逐项", "验收条件", "证据", "版本", "范围", "未验证")

    def test_version_reuse_in_normal_work(self):
        self.require_together("每包同步与轻巡", "同一执行者", "同包", "绑定", "入口", "参考文件",
                              "摘要", "新增", "版本号")
        self.require_together("每包同步与轻巡", "接班", "重读入口", "同版参考", "独立读完两类记录")

    def test_reload_overrides_same_package_reuse(self):
        self.require_together("每包同步与轻巡", "新聊天", "新包", "只读转写", "换树", "接班",
                              "恢复", "更新", "缓存命中", "重读入口")
        self.require_together("每包同步与轻巡", "同一执行者", "首读完整", "未变", "摘要")


class AdoptionTests(unittest.TestCase):
    """Check shipped guidance and visible template order, not runtime loading."""

    package = repo.ROOT / repo.PACKAGE

    def section_blocks(self, page, title):
        active = False
        for block in page.blocks:
            if block["type"] == "heading" and block["attrs"]["level"] <= 2:
                if active:
                    break
                active = repo.label(block) == title
            elif active and block["type"] not in ("blank_line", "block_html"):
                yield block

    def test_binding_example_does_not_supply_a_second_document(self):
        path = self.package / "references/adoption-and-routing.md"
        blocks = self.section_blocks(repo.Page(path.read_text("utf-8")), "AGENTS 持久绑定合同")
        example, = [b["raw"] for b in blocks if b["type"] == "block_code"]
        self.assertFalse(repo.Page(example).headings)
        self.assertEqual(example.count("$swift-cycle"), 1)

    def test_binding_review_covers_existing_rules_and_reapplication(self):
        path = self.package / "references/adoption-and-routing.md"
        blocks = self.section_blocks(repo.Page(path.read_text("utf-8")), "AGENTS 持久绑定合同")
        guidance = [repo.label(b) for b in blocks if b["type"] == "paragraph"]
        for terms in (("主语言", "原位", "例外"), ("逐项", "权限", "再次采用", "不改写")):
            self.assertTrue(any(all(term in line for term in terms) for line in guidance), terms)

    def test_routine_read_and_install_audit_have_distinct_scopes(self):
        path = self.package / "references/adoption-and-routing.md"
        blocks = self.section_blocks(repo.Page(path.read_text("utf-8")), "AGENTS 持久绑定合同")
        rules = [repo.label(b) for b in blocks if b["type"] == "paragraph"]
        for terms in (("日常", "不遍历整包", "不重算 Git 树", "更新后重读"),
                      ("安装方", "完整核验", "基线", "文件集合", "实际内容", "元数据"),
                      ("固定版本", "仓内源码", "唯一入口", "暂停", "不绕过")):
            self.assertTrue(any(all(term in rule for term in terms) for rule in rules), terms)

    def test_entry_distinguishes_unlisted_from_disabled(self):
        # These safeguards must be visible without loading the adoption guide.
        entry = (self.package / "SKILL.md").read_text("utf-8")
        rules = [repo.label(b) for b in repo.Page(entry).blocks if b["type"] == "paragraph"]
        for terms in (("清单未列出", "已确认", "绑定路径"),
                      ("明确禁用", "固定版本不符", "暂停", "不绕过"),
                      ("新聊天", "更新后重读", "同包", "未变")):
            self.assertTrue(any(all(term in rule for term in terms) for rule in rules), terms)

    def test_template_distinguishes_new_files_from_existing_instructions(self):
        template = (self.package / "templates/AGENTS.md").read_text("utf-8")
        notes = [b["raw"] for b in repo.Page(template).blocks if b["type"] == "block_html"]
        self.assertTrue(any(all(term in note for term in ("已有文件", "按职责", "不追加"))
                            for note in notes))

    def test_binding_example_reaches_project_template(self):
        contract = (self.package / "references/adoption-and-routing.md").read_text("utf-8")
        template = (self.package / "templates/AGENTS.md").read_text("utf-8")
        blocks = list(self.section_blocks(repo.Page(contract), "AGENTS 持久绑定合同"))
        examples = [b["raw"] for b in blocks if b["type"] == "block_code"
                    and b.get("attrs", {}).get("info") == "markdown"]
        self.assertEqual(len(examples), 1)
        self.assertNotIn("自动维护", examples[0])
        self.assertNotIn("Git 树", examples[0])
        paragraphs = [p for p in examples[0].split("\n\n") if "$swift-cycle" in p]
        self.assertEqual(len(paragraphs), 1)
        paragraph = paragraphs[0]
        self.assertEqual(template.count(paragraph), 1)
        self.assertEqual(template.count("$swift-cycle"), 1)
        setup = template.split("## 适用范围与权威", 1)[1].split("\n## ", 1)[0]
        work = template.split("## 工作与同步规则", 1)[1].split("\n## ", 1)[0]
        self.assertIn(paragraph, setup)
        records, = [p for p in examples[0].split("\n\n") if "DEVLOG.md" in p]
        self.assertIn(records, work)
        self.assertNotIn(records, setup)
        for term in ("来源", "版本", "同包", "{{可信入口路径}}", "更新后重读", "明确禁用"):
            self.assertIn(term, paragraph)
        section = "\n".join(repo.label(b) for b in blocks if b["type"] == "paragraph")
        for term in ("固定版本", "唯一", "元数据", "正文", "暂停"):
            self.assertIn(term, section)

    def test_entry_requires_complete_input_before_reuse(self):
        page = repo.Page((self.package / "SKILL.md").read_text("utf-8"))
        rules = [repo.label(b) for b in page.blocks if b["type"] == "paragraph"]
        for terms in (("完整读取当前入口", "截断补齐", "筛选行或摘要不能替代正文"),
                      ("已明确实施", "开工检查", "仅查进度", "不为待命通读历史")):
            self.assertTrue(any(all(t in r for t in terms) for r in rules), terms)

    def test_work_start_orders_reference_before_records_and_content(self):
        entry = (self.package / "SKILL.md").read_text("utf-8")
        step, = [line for line in entry.splitlines() if line.startswith("可写任务、接班或恢复")]
        self.assertLess(step.index("先读下述同版参考"), step.index("单独只读"))
        self.assertLess(step.index("DEVLOG.md"), step.index("才读业务正文"))

    def test_binding_example_exposes_reload_before_opening_skill(self):
        text = (self.package / "templates/AGENTS.md").read_text("utf-8")
        binding, = [line for line in text.splitlines() if "$swift-cycle" in line]
        for term in ("读完入口", "模型", "连续全文", "新聊天", "新包", "只读转写", "更新后重读",
                     "同包核实未变", "日常不验整包", "冲突", "明确禁用"):
            self.assertIn(term, binding)

    def test_install_identity_is_not_a_project_pin(self):
        path = self.package / "references/adoption-and-routing.md"
        blocks = self.section_blocks(repo.Page(path.read_text("utf-8")), "AGENTS 持久绑定合同")
        rules = [repo.label(b) for b in blocks if b["type"] == "paragraph"]
        for terms in (("安装元数据", "只标识本次安装", "固定版本", "指定工作树"),
                      ("日常", "不逐文件比对", "更严要求"),
                      ("安装方", "整包审计", "完整性疑点", "授权")):
            self.assertTrue(any(all(t in r for t in terms) for r in rules), terms)

    def test_current_progress_leads_with_result_and_limits(self):
        text = (self.package / "templates/TODO.md").read_text("utf-8")
        page = repo.Page(text)
        titles = [title for level, title in page.headings if level == 2]
        self.assertEqual(titles, ["当前进度", "里程碑总览", "当前里程碑 TODO", "下一里程碑"])
        first = next(self.section_blocks(page, "当前进度"), None)
        self.assertIsNotNone(first)
        self.assertEqual(first["type"], "block_quote")
        rows = [repo.label(b) for b in first["children"] if b["type"] == "paragraph"]
        self.assertEqual(len(rows), 3)
        for row, title in zip(rows, ("当前结果", "未验范围", "下一步")):
            self.assertTrue(row.startswith(title), row)


class AdaptiveTests(unittest.TestCase):
    def review(self, before, after, **options):
        return repo.review_snapshot(before, after, **options)

    def test_minimal_and_design_without_required_layout(self):
        self.assertEqual(self.review({}, {"README.md": "# Hello"})["profile"], "minimal")
        result = self.review({}, {"docs/PRD.md": "# Scope", "DESIGN.md": "# Design"})
        self.assertEqual((result["profile"], result["status"]), ("design", "pass"))

    def test_nonstandard_task_paths_and_ambiguous_sources(self):
        path = "handoff/records/TODO.md"
        old = {path: "- [ ] private"}
        result = self.review(old, {path: "- [x] private"})
        self.assertEqual((result["tasks"], result["status"]), ({"checked": 1}, "review"))
        self.assertNotIn("private", str(result))
        both = {**old, "TODO.md": "- [ ] live"}
        self.assertEqual(self.review(both, both)["status"], "unverified")
        self.assertEqual(self.review(both, both, ledger="TODO.md")["status"], "pass")
        self.assertEqual(self.review(old, {})["status"], "unverified")

    def test_duplicates_existing_closure_and_rewrite(self):
        old = {"TODO.md": "- [ ] A\n- [ ] A\n- [x] A\n- [ ] T-3 repair\n- [ ] Lost"}
        new = {"TODO.md": "- [x] A\n- [x] A\n- [ ] T-3 retry\n- [ ] Other"}
        self.assertEqual(self.review(old, new)["tasks"], {"checked": 1, "rewritten": 1, "missing": 2})

    def test_moved_task_is_not_lost(self):
        a = {"TODO.md": "- [ ] **A**\n- [ ] B"}
        b = {"records/TODO.md": "- [ ] B\n- [ ] A"}
        self.assertEqual(self.review(a, b)["tasks"], {})

    def test_routes_deduplicate_and_follow_cycles(self):
        files = {"ROADMAP.md": "[one](M1_PLAN.md)", "M1_PLAN.md": "[two](M2_PLAN.md#ok)",
                 "M2_PLAN.md": "# Ok\n[one](M1_PLAN.md)", "M3_PLAN.md": "# Lost"}
        r = self.review({}, files)
        self.assertEqual(r["profile"], "milestones")
        self.assertEqual(r["routes"], {"M1_PLAN.md": 1, "M2_PLAN.md": 2, "M3_PLAN.md": None})
        self.assertEqual(r["issues"], [("unreachable", "M3_PLAN.md")])
        self.assertEqual(self.review(files, files)["status"], "pass")
        changed = {**files, "M2_PLAN.md": "# Renamed"}
        self.assertIn(("unreachable", "M2_PLAN.md"), self.review(files, changed)["issues"])

    def test_no_navigation_source_and_explicit_alias(self):
        docs = {"guide.md": "[one](phases/one.md)", "phases/one.md": "# One"}
        self.assertEqual(self.review({}, docs, plans=["phases/one.md"])["status"], "unverified")
        r = self.review({}, docs, plans=["phases/one.md"], index="guide.md")
        self.assertEqual(r["routes"], {"phases/one.md": 1})

    def test_stale_commit_claim_only_with_context(self):
        current = {"docs/PRD.md": "**当前修订未提交、未推送。**"}
        self.assertIn(("commit-claim", "docs/PRD.md"), self.review({}, current, committed=True)["issues"])
        self.assertFalse(self.review({}, current)["issues"])
        for text in ("> 当前修订未提交", "历史记录：当时未提交", "~~~\n当前修订未提交\n~~~"):
            self.assertFalse(self.review({}, {"a.md": text}, committed=True)["issues"])

    def test_same_subject_status_comparison(self):
        docs = {"now.md": "D08 已确认", "plan.md": "D08 等待确认"}
        r = self.review({}, docs)
        self.assertIn(("status-conflict", "D08"), r["issues"])
        self.assertFalse(self.review({}, {**docs, "plan.md": "D09 等待确认"})["issues"])

    def test_scope_is_checked_per_criterion(self):
        docs = {"review.md": "# Offline", "plan.md": "# Plan"}
        criteria = {"AC-1": {"source": "plan.md", "required": ["offline", "live"],
                             "claimed": ["offline", "live"], "evidence": {"offline": "review.md#offline"}}}
        r = self.review({}, docs, criteria=criteria)
        self.assertIn(("unsupported-claim", "AC-1/live"), r["issues"])
        criteria["AC-1"]["claimed"] = ["offline"]
        self.assertEqual(self.review({}, docs, criteria=criteria)["gaps"], ["AC-1/live"])
        criteria["AC-1"]["evidence"]["offline"] = "review.md#unknown"
        self.assertEqual(self.review({}, docs, criteria=criteria)["status"], "unverified")

    def test_unknown_scope_or_missing_input_cannot_pass(self):
        self.assertEqual(self.review({}, {})["status"], "unverified")
        self.assertEqual(self.review({}, {"a.md": "# A"}, criteria={"AC-1": {}})["status"], "unverified")
        self.assertEqual(self.review({}, {"TODO.md": "待办见外部系统"})["status"], "unverified")


    def test_many_plans_and_duplicate_inbound_links(self):
        plans = [f"M{i}_PLAN.md" for i in range(1, 93)]
        docs = {p: "# Plan" for p in plans}
        docs["ROADMAP.md"] = "\n".join(f"[a]({p}) [b]({p})" for p in plans[:79])
        for i in range(79, 82):
            docs[plans[i-1]] += f"\n[next]({plans[i]})"
        result = self.review({}, docs)
        self.assertEqual(len(result["issues"]), 10)
        self.assertEqual(result["routes"][plans[81]], 4)

    def test_plan_removed_and_index_withdrawn(self):
        old = {"README.md": "# Start", "ROADMAP.md": "[x](M1_PLAN.md)", "M1_PLAN.md": "# M1"}
        self.assertIn(("plan-removed", "M1_PLAN.md"), self.review(old, {"README.md": "# Start"})["issues"])
        self.assertEqual(self.review(old, {"M1_PLAN.md": "# M1"})["status"], "unverified")

    def test_samples_are_not_current_status(self):
        for sample in ("\x60当前修订未提交\x60", "当前修订未提交时应提示", "D08 已确认前不得执行"):
            docs = {"sample.md": sample, "live.md": "D08 待确认"}
            self.assertFalse(self.review({}, docs, committed=True)["issues"], sample)

    def test_reused_ids_are_not_rewrites(self):
        old = {"TODO.md": "- [ ] T-3 First\n- [ ] T-3 Second"}
        new = {"TODO.md": "- [ ] T-3 Third\n- [ ] T-3 Second"}
        self.assertEqual(self.review(old, new)["tasks"], {"missing": 1})

    def test_version_and_scope_cannot_substitute_for_each_other(self):
        docs = {"e.md": "# Offline", "plan.md": "# Goal"}
        ac = {"source": "plan.md", "required": ["offline"], "claimed": ["offline", "release"],
              "evidence": {"offline": "e.md#offline"}, "version": "r2", "verified": {"offline": "r1"}}
        r = self.review({}, docs, criteria={"AC-2": ac})
        self.assertIn(("outside-scope", "AC-2/release"), r["issues"])
        self.assertIn(("version-mismatch", "AC-2/offline"), r["issues"])
        ac["verified"] = {}
        self.assertEqual(self.review({}, docs, criteria={"AC-2": ac})["status"], "unverified")

    def test_broken_or_unreadable_context(self):
        self.assertEqual(self.review({}, {"README.md": "# Demo", "TODO.md": None})["status"], "unverified")
        self.assertEqual(self.review({}, {"README.md": "# Demo"}, criteria=["AC-1"])["status"], "unverified")
        docs = {"README.md": "[link](http://[broken)", "M1_PLAN.md": "# Demo"}
        self.assertEqual(self.review({}, docs)["status"], "unverified")

    def test_unmapped_checks_are_visible(self):
        result = self.review({}, {"README.md": "# Notes"})
        self.assertEqual(set(result["skipped"]), {"navigation", "tasks", "acceptance", "commit-claim"})

    def test_review_preserves_findings_when_one_input_is_unknown(self):
        base = {"work/TODO.md": "- [ ] QA-1 Preview", "docs/ROADMAP.md": "[go](M2_PLAN.md)",
                "docs/M2_PLAN.md": "D12 待确认", "decision.md": "D12 待确认"}
        current = {**base, "work/TODO.md": "- [x] QA-1 Preview",
                   "decision.md": "D12 已确认", "docs/ROADMAP.md": "# Index"}
        result = self.review(base, current, criteria={"AC-3": {}})
        self.assertEqual(result["status"], "unverified")
        self.assertEqual(result["tasks"], {"checked": 1})
        self.assertEqual(result["issues"], [("status-conflict", "D12"), ("unreachable", "docs/M2_PLAN.md")])
        self.assertEqual(result["unverified"], ["AC-3"])

    def test_removed_map_falls_back_to_readme_only_for_current_snapshot(self):
        plan = "M2_PLAN.md"
        after = {"README.md": "# Start", plan: "# Plan"}
        before = {**after, "ROADMAP.md": "[plan](M2_PLAN.md)"}
        self.assertIn(("unreachable", plan), self.review(before, after)["issues"])
        result = self.review({plan: "# Plan"}, after)
        self.assertIn("navigation-baseline", result["unverified"])
        self.assertFalse(result["issues"])

    def test_index_change_does_not_hide_loss_or_invent_new_loss(self):
        plan = "M1_PLAN.md"
        for previous, lost in (("[plan](M1_PLAN.md)", True), ("# Start", False)):
            before = {"README.md": previous, plan: "# Plan"}
            after = {**before, "ROADMAP.md": "# Map"}
            for impact in (False, True):
                result = self.review(before, after, impact=impact)
                self.assertEqual(("unreachable", plan) in result["issues"], lost)

    def test_explicit_ledger_cannot_borrow_an_unrelated_baseline(self):
        old = {"TODO.md": "- [ ] Same"}
        new = {**old, "team/tasks.md": "- [x] Same"}
        result = self.review(old, new, ledger="team/tasks.md")
        self.assertIn("task-baseline", result["unverified"])
        self.assertFalse(result["tasks"])

    def test_empty_criteria_do_not_imply_acceptance_coverage(self):
        result = self.review({}, {"plan.md": "# Plan"}, criteria={})
        self.assertIn("criteria", result["unverified"])

    def test_valid_scoped_evidence_and_replay(self):
        files = {"plan.md": "# Goals", "proof.md": "# Rendered"}
        criteria = {"AC-5": {"source": "plan.md", "required": ["preview"], "claimed": ["preview"],
                             "evidence": {"preview": "proof.md#rendered"}, "version": "v3",
                             "verified": {"preview": "v3"}}}
        r = self.review(files, files, criteria=criteria)
        self.assertEqual((r["status"], r["gaps"]), ("pass", []))
        self.assertNotIn("acceptance", r["skipped"])

class ImpactTests(unittest.TestCase):
    def compare(self, before, after, **opts):
        full = repo.review_snapshot(before, after, **opts)
        delta = repo.review_snapshot(before, after, impact=True, **opts)
        self.assertEqual({k: v for k, v in delta.items() if k != "work"},
                         {k: v for k, v in full.items() if k != "work"})
        return full["work"], delta["work"]

    def test_design_entry_replacement_is_one_review(self):
        old = {"DESIGN.md": "# System", "docs/blueprint.md": "# Intent"}
        new = {"README.md": "# App", "docs/architecture.md": "# Architecture"}
        self.assertEqual(repo.review_snapshot(old, new)["issues"], [("entry-change", "design")])
        self.compare(old, new)

    def test_unchanged_skips_status_and_does_not_echo_content(self):
        docs = {"README.md": "private测试", "docs/notes.md": "notes"}
        a, b = self.compare(docs, docs)
        self.assertEqual(b["page_bytes"], 0)
        self.assertEqual(a["page_bytes"], 2 * len("private测试notes".encode()))
        self.assertNotIn("private", str(b))

    def test_non_status_change_limits_parsing(self):
        base = {"a.md": "# Old", "b.md": "# Keep", "c.md": "# Stable"}
        a, b = self.compare(base, {**base, "a.md": "# Now"})
        self.assertEqual(b["pages"], 1)
        self.assertLess(b["page_bytes"], a["page_bytes"])

    def test_confirmation_rechecks_unchanged_counterpart(self):
        base = {"a.md": "D01 待确认", "b.md": "D01 待确认"}
        end = {**base, "a.md": "D01 已确认"}
        self.compare(base, end)
        self.assertIn(("status-conflict", "D01"), repo.review_snapshot(base, end, impact=True)["issues"])

    def test_unchanged_target_and_broken_navigation(self):
        base = {"README.md": "[go](guide.md)", "guide.md": "[one](M1_PLAN.md#ok)", "M1_PLAN.md": "# Ok"}
        self.compare(base, {**base, "guide.md": "# Gone"})
        self.compare(base, {**base, "M1_PLAN.md": "# New"})

    def test_revision_outside_documents_rechecks_evidence(self):
        files = {"plan.md": "# Plan", "e.md": "# Evidence"}
        row = {"source": "plan.md", "required": ["a"], "claimed": ["a"], "version": "2",
               "verified": {"a": "1"}, "evidence": {"a": "e.md#evidence"}}
        self.compare(files, files, criteria={"AC": row})
        self.assertIn(("version-mismatch", "AC/a"),
                      repo.review_snapshot(files, files, impact=True, criteria={"AC": row})["issues"])

    def test_no_change_does_not_conceal_unknown_ledger(self):
        docs = {"TODO.md": "状态：待复核"}
        a, b = self.compare(docs, docs)
        self.assertEqual(b["task_bytes"] * 2, a["task_bytes"])
        self.assertEqual(repo.review_snapshot(docs, docs, impact=True)["status"], "unverified")

    def test_summary_retains_review_and_unknown_without_claiming_savings(self):
        old = {"TODO.md": "- [ ] private"}
        report = repo.review_snapshot(old, {"TODO.md": "- [x] private"}, criteria={"AC": {}})
        summary = repo.review_summary(report)
        self.assertEqual(summary["status"], "unverified")
        self.assertEqual(summary["tasks"], {"checked": 1})
        self.assertEqual(summary["unverified"], ["AC"])
        self.assertNotIn("private", str(summary))


    def test_payload_measurement_keeps_unknown_token_counts(self):
        report = repo.review_snapshot({}, {"说明.md": "# 说明"}, criteria={"要求": {}})
        cost = repo.review_cost(report)
        self.assertIsNone(cost["summary"]["offline_tokens"])
        seen = []
        def fixture(payload):
            seen.append(payload)
            return 17
        self.assertEqual(repo.review_cost(report, tokenizer=fixture)["summary"]["offline_tokens"], 17)
        self.assertEqual(cost["summary"]["utf8_bytes"], len(seen[1].encode()))
        self.assertIn("要求", seen[1])
        self.assertNotIn("work", seen[0])
        with self.assertRaises(ValueError):
            repo.review_cost(report, tokenizer=lambda _: -1)

    def test_context_identity_and_content_are_invalidated_separately(self):
        docs = {"ROADMAP.md": "[M1](M1_PLAN.md)", "M1_PLAN.md": "# Plan", "other.md": "# Notes"}
        self.compare(docs, docs, index="other.md")
        self.compare(docs, {**docs, "M1_PLAN.md": "当前版本未提交。"}, committed=True)
        self.compare(docs, {**docs, "notes.md": None})
        self.compare(docs, {**docs, "M1_PLAN.md": "# Changed"})

    def test_summary_never_hides_review_items(self):
        old = {"DESIGN.md": "# Old", "a.md": "D1 已确认", "b.md": "D1 已确认"}
        new = {"a.md": "D1 待确认", "b.md": "D1 已确认"}
        report = repo.review_snapshot(old, new, impact=True)
        summary = repo.review_summary(report)
        self.assertEqual(summary["issues"], [("entry-change", "design"), ("status-conflict", "D1")])
        self.assertEqual(summary["conflicts"], {"D1": ["a.md", "b.md"]})


class IncrementalTests(unittest.TestCase):
    def compare(self, old, new):
        return repo.compare_documents(old, new)

    def test_same_total_does_not_hide_substitution(self):
        old = {"README.md": "# Demo\n[old](a.md) [old](a.md)"}
        new = {"README.md": "# Demo\n[old](a.md) [new](b.md)"}
        result = self.compare(old, new)
        self.assertEqual(result["status"], "block")
        self.assertEqual([sum(result[k].values()) for k in ("added", "existing", "removed")], [1, 1, 1])
        self.assertIn("b.md", next(iter(result["added"])))

    def test_duplicate_and_reintroduced_link(self):
        one = {"README.md": "# Demo\n[one](bad.md)"}
        two = {"README.md": "# Demo\n[two](bad.md) [two](bad.md)"}
        self.assertEqual(self.compare(two, one)["status"], "pass")
        self.assertEqual(self.compare(one, two)["status"], "block")
        self.assertFalse(self.compare(one, one)["checked"])

    def test_indirect_regression_with_unchanged_caller(self):
        old = {"docs/a.md": "# Page\n[x](b.md#part)", "docs/b.md": "# Part",
               "docs/unrelated.md": "# Other\n[x](old.md)"}
        for target in ({"docs/b.md": "# Renamed"}, {}):
            result = self.compare(old, {"docs/a.md": old["docs/a.md"],
                                        "docs/unrelated.md": old["docs/unrelated.md"], **target})
            self.assertEqual(result["checked"], ["docs/a.md", "docs/b.md"])
            self.assertIn("docs/a.md", next(iter(result["added"])))

    def test_document_site_deleted_asset_and_escaped_path(self):
        old = {"README.md": "# Site\n![x](docs/a%20b.png)", "docs/a b.png": None}
        self.assertEqual(self.compare(old, {"README.md": old["README.md"]})["status"], "block")

    def test_plan_routes_and_optional_planning(self):
        small = {"README.md": "# Small"}
        self.assertEqual(self.compare({}, small)["status"], "pass")
        plan = "docs/milestones/M1_PLAN.md"
        new = {**small, plan: "# M1 计划"}
        self.assertEqual(len(self.compare(small, new)["added"]), 2)
        new["docs/ROADMAP.md"] = "# Stages\n[M1](milestones/M1_PLAN.md)"
        new["DESIGN.md"] = "# Design\n## 设计文档导读\n\n| Plan |\n| --- |\n| [M1](" + plan + ") |"
        self.assertEqual(self.compare(small, new)["status"], "pass")
        mismatch = self.compare(new, {**new, plan: "# M2 计划"})
        self.assertIn("expected H1 starting with M1", next(iter(mismatch["added"])))
        self.assertEqual(self.compare(new, {**new, "DESIGN.md": "# Design\n[M1](" + plan + ")"})["status"], "block")
        self.assertEqual(self.compare(new, {**new, "docs/milestones/milestone_2_plan.md": "# Plan"})["status"], "block")

    def test_task_removal_needs_review_without_disclosing_task(self):
        old = {"TODO.md": "# Tasks\n- [ ] private\n- [ ] private"}
        result = self.compare(old, {"TODO.md": "# Tasks\n- [ ] private"})
        self.assertEqual((result["status"], result["review_count"]), ("warn", 1))
        self.assertNotIn("private", str(result))
        self.assertEqual(self.compare(old, {})["status"], "block")

    def test_working_snapshot_excludes_ignored_assets(self):
        entries = ["TODO.md", "DESIGN.md", "docs/ROADMAP.md", repo.PACKAGE + "SKILL.md"]
        oid = b"1" * 40
        tree = b"".join(b"100644 blob " + oid + b"\t" + f.encode() + b"\0" for f in entries)
        blobs = (oid + b" blob 0\n\n") * len(entries)
        replies = [str(repo.ROOT).encode(), oid, oid, b"", tree, blobs, b"", b"README.md\0docs/ok.png\0"]
        with patch.object(repo.subprocess, "run") as run, patch.object(repo, "files", return_value=[
                "docs/ok.png", "docs/ignored.png"]), patch.object(repo, "compare_documents") as compare:
            run.side_effect = [repo.subprocess.CompletedProcess([], 0, stdout=data) for data in replies]
            compare.return_value = {}
            repo.change_report(repo.ROOT, "HEAD", None)
            self.assertEqual(set(compare.call_args.args[1]), {"README.md", "docs/ok.png"})

    def test_cli_levels(self):
        for status, code in (("block", 1), ("warn", 0), ("pass", 0)):
            with patch.object(sys, "argv", ["check", "--changes-from", "HEAD"]), patch("sys.stdout", StringIO()), \
                    patch.object(repo, "change_report", return_value={"status": status}):
                self.assertEqual(repo.main(), code)

    def test_reverse_baseline_explains_missing_ancestry(self):
        reply = repo.subprocess.CompletedProcess
        with patch.object(repo.subprocess, "run", side_effect=[
                reply([], 0, stdout=str(repo.ROOT).encode()), reply([], 0, stdout=b"b" * 40),
                reply([], 0, stdout=b"a" * 40), reply([], 1, stderr=b"")]):
            with self.assertRaisesRegex(ValueError, "ancestor"):
                repo.change_report(repo.ROOT, "HEAD", "HEAD^1")

    def test_missing_base_is_unverified(self):
        with patch.object(sys, "argv", ["check", "--changes-from", "0" * 40]), patch("sys.stdout", new_callable=StringIO) as out:
            self.assertEqual(repo.main(), 2)
            self.assertIn('"unverified"', out.getvalue())


class RepositoryTests(unittest.TestCase):
    def test_install_examples_match_release_and_project_scope(self):
        project = "Solismuchengxue/skill_swift_cycle"
        local = f"npx skills add {project} --skill swift-cycle --agent codex --copy"
        command = f"gh skill install {project} swift-cycle"
        pinned = command + ' --dir "$env:USERPROFILE\\.agents\\skills" --pin ' + repo.RELEASE
        for path in (*repo.LANDINGS, *repo.GUIDES):
            lines = (repo.ROOT / path).read_text("utf-8").splitlines()
            self.assertEqual(lines.count(local), 1, path)
            self.assertEqual(lines.count(pinned), 1, path)
            for line in lines:
                if line.startswith(command):
                    self.assertTrue(line.endswith("--pin " + repo.RELEASE), path)

    def test_delivery_scopes_in_entry_manuals_and_reference(self):
        package = repo.ROOT / repo.PACKAGE
        entry = (package / "SKILL.md").read_text("utf-8")
        ref = (package / "references/development.md").read_text("utf-8")
        for mode, boundary in (("adaptive", "工作包"), ("milestone", "阶段整体验收"),
                               ("continuous", "总目标整体验收")):
            self.assertIn(f"`{mode}`", entry)
            self.assertRegex(ref, rf"(?m)^\| `{mode}` [^\n]*{boundary}")
            for guide in repo.GUIDES:
                self.assertIn(f"$swift-cycle implement {mode} ", (repo.ROOT / guide).read_text("utf-8"))
        for alias in ("refactor-review", "pr-review"):
            self.assertIn(f"`{alias}`", entry)
            for guide in repo.GUIDES:
                self.assertIn(f"$swift-cycle {alias} ", (repo.ROOT / guide).read_text("utf-8"))

    def test_permission_groups_reject_moves_even_when_all_commands_are_present(self):
        for f in (repo.PACKAGE + "SKILL.md", *repo.GUIDES):
            text = (repo.ROOT / f).read_text("utf-8")
            prefix = "$swift-cycle " if f in repo.GUIDES else ""
            row = next(s for s in text.splitlines() if s.startswith("- `" + prefix + "accept"))
            moved = text.replace(row + "\n", "").replace("- `" + prefix + "init", row + "\n- `" + prefix + "init")
            errors = []
            repo.check_command_groups(f, repo.Page(moved), errors)
            self.assertTrue(any("#readonly-commands" in e for e in errors), errors)
            self.assertTrue(any("#project-commands" in e for e in errors), errors)

    def test_command_examples_require_visible_prefix_and_permitted_role(self):
        for guide in repo.GUIDES:
            text = (repo.ROOT / guide).read_text("utf-8")
            changed = text.replace("- `$swift-cycle cleanup ", "- `cleanup ", 1)
            errors = []
            repo.check_command_groups(guide, repo.Page(changed), errors)
            self.assertIn("#readonly-commands", "\n".join(errors))
            self.assertIn("开启逐包自动验收", text)
        self.assertEqual(len(repo.ACTIVE_ROUTES), 18)
        self.assertEqual([name for name, _ in repo.COMMAND_GROUPS["project-commands"]],
                         ["init", "adopt", "implement"])

    def test_fenced_and_empty_examples_do_not_satisfy_a_group(self):
        path = repo.PACKAGE + "SKILL.md"
        text = (repo.ROOT / path).read_text("utf-8")
        row = next(s for s in text.splitlines() if s.startswith("- `usage`"))
        for replacement in ("", "-", "\n```text\n" + row + "\n```"):
            errors = []
            repo.check_command_groups(path, repo.Page(text.replace(row, replacement)), errors)
            self.assertIn("#api-commands", "\n".join(errors))

    def test_chat_demo_boundaries(self):
        package = repo.ROOT / repo.PACKAGE
        entry = (package / "SKILL.md").read_text("utf-8")
        limits = entry.split('id="readonly-commands">', 1)[1].split('id="task-commands">', 1)[0]
        for term in ("项目外", "聊天专用展示区", "严格只读", "不落盘", "纯文字", "不联网"):
            self.assertIn(term, limits)
        chat, docs = entry.split("## 图示、验证与交付", 1)[1].split("正式工程文档中", 1)
        self.assertIn("交互演示", chat)
        self.assertNotIn("优先 Mermaid", chat)
        for term in ("UML", "SVG", "Mermaid"):
            self.assertIn(term, docs)
        guide = (package / "references/zh-CN.md").read_text("utf-8")
        self.assertNotIn("快速讨论优先 Mermaid", guide)
        self.assertIn("演示不能代替", guide)

    def test_read_only_and_stop_boundaries(self):
        package = repo.ROOT / repo.PACKAGE
        entry = (package / "SKILL.md").read_text("utf-8")
        section = entry.split('id="readonly-commands">', 1)[1].split('id="task-commands">', 1)[0]
        for term in ("只读", "不运行项目", "不移动或删除", "不代签", "缺账", "按版本", "未验证"):
            self.assertIn(term, section)
        scope = (package / "references/development.md").read_text("utf-8").split('id="cycle">', 1)[0]
        for term in ("用户叫停", "达标即停", "上层", "本层尚未达标", "不另起循环"):
            self.assertIn(term, scope)
        self.assertIn("开启逐包自动验收", (package / "templates/AGENTS.md").read_text("utf-8"))

    def test_installed_modules_are_explicit(self):
        original = repo.manifest(repo.ROOT)
        for extra in ("scripts/verify_local_project.py", "package.json", "scripts/other.mjs"):
            with patch.object(repo, "manifest", return_value={**original, extra: "unexpected"}):
                self.assertIn("unexpected runtime inventory", self.with_changes())

    def test_reference_inventory_checks_identity_and_reachability(self):
        path = repo.PACKAGE + "SKILL.md"
        entry = (repo.ROOT / path).read_text("utf-8")
        hidden = entry.replace("references/development.md", "references/governance-boundaries.md")
        self.assertIn("unlinked ['skills/swift-cycle/references/development.md']", self.with_changes(**{path: hidden}))
        with patch.object(repo, "REFERENCES", repo.REFERENCES.difference({"development"}) | {"missing"}):
            self.assertIn("expected reference set", self.with_changes())

    def test_delegation_review_and_stop_rules_are_explicit(self):
        ref = (repo.ROOT / repo.PACKAGE / "references/development.md").read_text("utf-8")
        for rule in ("不启动实施", "嵌套", "开启逐包自动验收", "三轮有据返修", "连续两轮", "恢复不清零",
                     "唯一写入者", "未参与实施", "不能自动改派付费", "未跟踪", "base 和 head",
                     "交付前重查两端", "空报告不等于通过"):
            self.assertIn(rule, ref)

    def test_github_collaboration_routes(self):
        """Readers and the installed entry must reach the same optional guidance."""
        fragment = "#github-collaboration"
        target = "references/lifecycle-and-closeout.md" + fragment
        entry = repo.Page((repo.ROOT / repo.PACKAGE / "SKILL.md").read_text("utf-8"))
        self.assertIn(target, entry.hrefs)
        for home, guide in zip(repo.LANDINGS, repo.GUIDES):
            with self.subTest(guide=guide):
                landing = repo.Page((repo.ROOT / home).read_text("utf-8"))
                manual = repo.Page((repo.ROOT / guide).read_text("utf-8"))
                self.assertIn(guide + fragment, landing.hrefs)
                self.assertIn("../" + repo.PACKAGE + target, manual.hrefs)
                self.assertIn(fragment[1:], manual.sections)
                self.assertIn("GitHub", manual.sections[fragment[1:]][1])

    def test_github_collaboration_scope(self):
        """Guard the written boundaries only. No GitHub connection is needed."""
        path = repo.ROOT / repo.PACKAGE / "references/lifecycle-and-closeout.md"
        page = repo.Page(path.read_text("utf-8"))
        self.assertIn("github-collaboration", page.section_nodes)
        heading = page.section_nodes["github-collaboration"]
        self.assertEqual(heading["attrs"]["level"], 2)
        start = page.blocks.index(heading) + 1
        section = []
        for block in page.blocks[start:]:
            if block["type"] == "heading" and block["attrs"]["level"] <= 2:
                break
            section.append(repo.label(block))
        for term in ("默认本地", "唯一正文", "只读", "草稿 PR", "自动合并", "最新提交",
                     "不重复", "Milestone", "关闭关键词", "既有关联"):
            with self.subTest(term=term):
                self.assertIn(term, "\n".join(section))

    def test_images_cannot_supply_manual_navigation(self):
        for home, guide in zip(repo.LANDINGS, repo.GUIDES):
            text = (repo.ROOT / home).read_text("utf-8")
            url = guide + "#automatic"
            changed = text.replace(f"({url})", f"({guide})") + f"\n![preview]({url})\n"
            errors = []
            repo.navigation(home, repo.Page(changed), errors)
            self.assertIn(f"{home}: missing navigation to {url}", errors)

    def test_other_section_with_same_title_cannot_supply_missing_item(self):
        f = repo.LANDINGS[0]
        text = (repo.ROOT / f).read_text("utf-8")
        section = text.split('<a id="automatic">')[1]
        heading = next(line for line in section.splitlines() if line.startswith("## "))
        item = next(line for line in section.splitlines() if line.startswith("- **"))
        changed = text.replace(item, "").replace("## ⭐ Star History",
                                                f"{heading}\n\n{item}\n\n## ⭐ Star History")
        errors = []
        repo.navigation(f, repo.Page(changed), errors)
        self.assertIn(f"{f}#automatic: expected 18 entries, got 17", errors)

    def test_empty_command_description(self):
        f = repo.LANDINGS[1]
        text = (repo.ROOT / f).read_text("utf-8")
        item = next(line for line in text.splitlines() if line.startswith("- **[`$swift-cycle help`"))
        changed = text.replace(item, item[:item.rindex("**") + 2])
        errors = []
        repo.navigation(f, repo.Page(changed), errors)
        self.assertIn(f"{f}#active item 1: missing description", "\n".join(errors))

    def test_validator_failure_is_visible_in_summary(self):
        argv = ["check_repository.py", "--quick-validator", __file__]
        failure = repo.subprocess.CompletedProcess([], 1, b"", b"invalid format")
        with (patch.object(sys, "argv", argv), patch.object(sys, "stdout", StringIO()) as out,
              patch.object(sys, "stderr", StringIO()) as err,
              patch.object(repo, "check", return_value=([], "structure checked")),
              patch.object(repo.subprocess, "run", return_value=failure)):
            self.assertEqual(repo.main(), 1)
        self.assertIn("quick_validate failed (exit 1)", out.getvalue())
        self.assertIn("invalid format", err.getvalue())

    def test_capability_maps_reject_stale_or_misgrouped_labels(self):
        for suffix in ("", "_en"):
            path = f"docs/images/swift_cycle_capabilities{suffix}.svg"
            svg = (repo.ROOT / path).read_text("utf-8")
            for before, after, message in (
                ("18 ", "17 ", "expected source label"),
                (repo.RELEASE, "v1.8.0", "expected stable label"),
                ('id="repair"', 'id="old"', "missing arrow repair"),
                ('data-actions="status upgrade"', 'data-actions="help upgrade"', "active skills"),
                ('class="check"', 'class="old"', "setup missing check description"),
                ('data-checks="1 2 3"', 'data-checks="2 3"', "passive checks"),
                ("</svg>", "", "invalid SVG"),
            ):
                with self.subTest(path=path, before=before):
                    self.assertIn(f"{path}: {message}", self.with_changes(**{path: svg.replace(before, after)}))

    def test_map_shows_descriptions_instead_of_commands(self):
        for suffix in ("", "_en"):
            path = f"docs/images/swift_cycle_capabilities{suffix}.svg"
            svg = (repo.ROOT / path).read_text("utf-8")
            start = svg.index('class="action">') + len('class="action">')
            for text in ("", "help", "$swift-cycle help"):
                changed = svg[:start] + text + svg[svg.index("</text>", start):]
                self.assertIn(f"{path}: setup missing action description", self.with_changes(**{path: changed}))

    def test_plain_link_cannot_replace_embedded_map(self):
        for path in (*repo.LANDINGS, "DESIGN.md"):
            text = (repo.ROOT / path).read_text("utf-8").replace("![Swift Cycle ", "[Swift Cycle ")
            self.assertIn(f"{path}: expected {repo.RELEASE_SERIES} capability map", self.with_changes(**{path: text}))

    def test_empty_homepage_entry_reports_location(self):
        f = repo.LANDINGS[0]
        text = (repo.ROOT / f).read_text("utf-8")
        start = text.index("- **", text.index('<a id="automatic">'))
        changed = text[:start] + "-" + text[text.index("\n", start):]
        self.assertIn(f"{f}#automatic item 1", self.with_changes(**{f: changed}))

    def test_missing_manual_navigation_in_both_languages(self):
        changes = {}
        for home, guide in zip(repo.LANDINGS, repo.GUIDES):
            text = (repo.ROOT / home).read_text("utf-8")
            changes[home] = text.replace(f"({guide}#automatic)", f"({guide})")
        errors = self.with_changes(**changes)
        for home, guide in zip(repo.LANDINGS, repo.GUIDES):
            self.assertIn(f"{home}: missing navigation to {guide}#automatic", errors)

    def test_missing_homepage_entries_in_both_languages(self):
        for key in ("active", "automatic"):
            with self.subTest(key=key):
                changes = {}
                for f in repo.LANDINGS:
                    text = (repo.ROOT / f).read_text("utf-8")
                    start = text.index("- **", text.index(f'<a id="{key}">'))
                    end = text.index("\n", start)
                    # A copy in a code example must not count as a list item.
                    changes[f] = text[:start] + text[end + 1:] + "\n```md\n" + text[start:end] + "\n```\n"
                errors = self.with_changes(**changes)
                for f in changes:
                    count = 18
                    self.assertIn(f"{f}#{key}: expected {count} entries, got {count - 1}", errors)

    def test_duplicate_passive_entry_cannot_replace_another(self):
        f = repo.LANDINGS[1]
        text = (repo.ROOT / f).read_text("utf-8")
        lines = text.split('<a id="automatic">')[1].splitlines()
        first, second = [line for line in lines if line.startswith("- **")][:2]
        self.assertIn(f"{f}#automatic item 2", self.with_changes(**{f: text.replace(second, first)}))

    def test_wrong_command_with_valid_link(self):
        f = repo.LANDINGS[0]
        text = (repo.ROOT / f).read_text("utf-8")
        changed = text.replace("`$swift-cycle health`", "`$swift-cycle healing`")
        self.assertIn("#active item 3: expected $swift-cycle health", self.with_changes(**{f: changed}))

    def test_homepage_task_links_must_reach_the_right_section(self):
        f = repo.LANDINGS[0]
        text = (repo.ROOT / f).read_text("utf-8")
        wrong = text.replace("MANUAL.md#health)", "MANUAL.md#design)")
        self.assertIn(f"{f}#active item 3", self.with_changes(**{f: wrong}))

    def test_broken_local_link_and_restored_inputs(self):
        f = repo.LANDINGS[0]
        text = (repo.ROOT / f).read_text("utf-8")
        self.assertIn("docs/missing.md", self.with_changes(**{f: text + "\n[bad](docs/missing.md)\n"}))
        self.assertEqual(self.with_changes(**{f: text}), "")

    def test_homepages_link_to_matching_manual(self):
        for home, guide in zip(repo.LANDINGS, repo.GUIDES):
            text = (repo.ROOT / home).read_text("utf-8").replace(f"({guide})", "(LICENSE)")
            self.assertIn(f"{home}: missing navigation to {guide}", self.with_changes(**{home: text}))

    def test_release_routes_require_version_labels(self):
        changes = {f: (repo.ROOT / f).read_text("utf-8").replace(" · v1.9.0**", "**")
                   for f in repo.GUIDES}
        self.assertIn("missing v1.9.0 route", self.with_changes(**changes))

    def test_release_routes_must_survive_symmetric_edits(self):
        changes = {f: "\n".join(row for row in (repo.ROOT / f).read_text("utf-8").splitlines()
                                if not (row.startswith("|") and "#version-impact" in row))
                   for f in repo.GUIDES}
        self.assertIn("missing v1.9.0 route", self.with_changes(**changes))

    def test_plan_link_outside_guide_does_not_count(self):
        text = (repo.ROOT / "DESIGN.md").read_text("utf-8")
        start, guide = text.split("## 设计文档导读", 1)
        changed = start + "## 设计文档导读" + guide.replace("M8_PLAN.md", "M7_PLAN.md")
        self.assertIn("missing plan routes", self.with_changes(**{"DESIGN.md": changed}))

    def test_design_inventory(self):
        text = (repo.ROOT / "DESIGN.md").read_text("utf-8")
        wrong = text.replace("├── docs/", "├── other/")
        self.assertIn("docs/milestones missing", self.with_changes(**{"DESIGN.md": wrong}))
        for source, wrong in (("M6_PLAN.md", "m6_PLAN.md"),
                              ("MANUAL.zh-CN.md", "removed.md"),
                              ("readonly_trigger.py", "old_tool.py"),
                              ("test_project_migration.py", "missing_test.py")):
            with self.subTest(source=source):
                changed = text.replace("── " + source, "── " + wrong)
                errors = self.with_changes(**{"DESIGN.md": changed + "\n" + source})
                self.assertIn(source, errors)

    def test_design_tool_with_spaces(self):
        tree = "~~~text\nskill_swift_cycle/\n└── tools/\n    └── with space.py  # check\n~~~"
        for source, count in ((tree, 0), (tree.replace("with space.py", "missing"), 1)):
            errors = []
            repo.check_design_tree(repo.Page(source), {"tools/with space.py"}, errors)
            self.assertEqual(len(errors), count)

    def with_changes(self, **changes):
        read = Path.read_text

        def alternate(p, *args, **kwargs):
            key = p.relative_to(repo.ROOT).as_posix()
            return changes[key] if key in changes else read(p, *args, **kwargs)

        with patch.object(Path, "read_text", alternate):
            errors, _ = repo.check(repo.ROOT)
        return "\n".join(errors)

    def test_canonical_input_and_frontmatter(self):
        self.assertEqual(self.with_changes(), "")

    def test_real_heading_jump(self):
        f = repo.PACKAGE + "SKILL.md"
        text = (repo.ROOT / f).read_text("utf-8").replace("\n## ", "\n### ", 1)
        self.assertIn(f + ": expected at most H2", self.with_changes(**{f: text}))

    def test_metadata_boolean(self):
        f = repo.PACKAGE + "agents/openai.yaml"
        text = (repo.ROOT / f).read_text("utf-8")
        changed = re.sub(r"allow_implicit_invocation:\s*false", 'allow_implicit_invocation: "false"', text)
        self.assertIn("boolean false", self.with_changes(**{f: changed}))

    def test_passive_names_match_manual(self):
        for home, guide in zip(repo.LANDINGS, repo.GUIDES):
            def passive(path):
                text = (repo.ROOT / path).read_text("utf-8").split('<a id="automatic">', 1)[1]
                return re.split(r"^#{2,3} ", text, maxsplit=2, flags=re.M)[1]

            overview = passive(home)
            groups = re.split(r"^\*\*.+?\*\*$", overview, flags=re.M)
            self.assertEqual([group.count("- **") for group in groups], [0, 3, 4, 4, 3, 4])
            names = re.findall(r"^- \*\*(.+?)\*\*", overview, re.M)
            self.assertEqual(len(names), 18)
            manual = passive(guide)
            rows = re.findall(r"^\| \*\*(.+?)\*\*", manual, re.M)
            self.assertEqual([title.removesuffix(" · v1.9.0") for title in rows], names)
            for line in overview.splitlines():
                if line.startswith("- **"):
                    description = line.split("**", 2)[-1].lstrip(" —　")
                    self.assertTrue(description)
                    self.assertNotIn(description, manual)

    def test_summary_detects_parallel_row_loss(self):
        for key in ("health", "automatic"):
            pair = {}
            for f in repo.GUIDES:
                text = (repo.ROOT / f).read_text("utf-8")
                start = text.index("| **", text.index(f'<a id="{key}">'))
                pair[f] = text[:start] + text[text.index("\n", start) + 1:]
            errors = self.with_changes(**pair)
            for f in pair:
                with self.subTest(group=key, file=f):
                    self.assertIn(f"{f}#{key}: summary", errors)

    def test_summary_missing_count_ignores_code(self):
        f = repo.GUIDES[0]
        text = (repo.ROOT / f).read_text("utf-8")
        summary = next(line for line in text.splitlines() if line.startswith("<summary>"))
        changed = text.replace(summary, "<summary>Setup</summary>\n\n```\n" + summary + "\n```")
        self.assertIn(f"{f}#project-setup: summary", self.with_changes(**{f: changed}))

    def test_mirror_can_grow_or_rephrase(self):
        en, zh = repo.GUIDES
        pair = {
            en: sample(en, lambda r: r + "\n| **Illustration**<br>`Read the plan.` | **Read only** · Goal |"),
            zh: sample(zh, lambda r: r + "\n| **举例**<br>`看看已有计划。` | **只读** · 阶段目标 |"),
        }
        self.assertIn("#project-setup: summary", self.with_changes(**pair))
        for f in pair:
            pair[f] = re.sub(r"\d+(?= (?:prompts|个示例))", lambda m: str(int(m[0]) + 1),
                             pair[f], count=1)
        self.assertEqual(self.with_changes(**pair), "")
        self.assertIn("#project-setup", self.with_changes(**{en: pair[en]}))

    def test_missing_row_and_changed_authorization(self):
        f = repo.GUIDES[1]
        removed = sample(f, lambda r: "")
        self.assertIn("#project-setup", self.with_changes(**{f: removed}))
        swapped = sample(f, lambda r: r.replace("**只读**", "**写入**") if "**只读**" in r
                         else r.replace("**写入**", "**只读**"))
        self.assertIn("#project-setup row 1", self.with_changes(**{f: swapped}))

    def test_actual_headings_only(self):
        errors = []
        page = repo.Page("## A\n\n<!--\n## Example\n-->\n\n```md\n## Example\n```\n\n## B")
        repo.check_outline("example", page, ["A", "B"], errors)
        self.assertFalse(errors)
        repo.check_outline("example", page, ["B", "A"], errors)
        self.assertIn("expected H2", errors[0])

    def test_optional_navigation_and_last_section(self):
        f = repo.TEMPLATES + "README.md"
        text = (repo.ROOT / f).read_text("utf-8")
        for key in ("preview", "automatic"):
            text = re.sub(rf'<a id="{key}"></a>.*?(?=\n## |\n<a id=)', "", text, flags=re.S)
            self.assertIn("#" + key, self.with_changes(**{f: text}))
            text = re.sub(rf"^.*\]\(#{key}\).*\n", "", text, flags=re.M)
        self.assertEqual(self.with_changes(**{f: text}), "")
        self.assertIn("Star History last", self.with_changes(**{f: text + "\n## Other\n"}))

    def test_equivalent_source_html_anchors_and_case(self):
        target = "docs/approved.md"
        pages = {target: repo.Page('# 现有说明\n\n<a id="scope"></a>\n\n## 范围')}
        errors = []
        for url in ("docs/approved.md#scope", "docs/approved.md#%E8%8C%83%E5%9B%B4"):
            repo.check_links("README.md", repo.Page(f"[意图]({url})"), pages, set(pages), errors)
        self.assertFalse(errors)
        src = '[x](docs/Approved.md) [y](docs/approved.md#gone) <img src="lost.png">'
        repo.check_links("README.md", repo.Page(src), pages, set(pages), errors)
        self.assertEqual(len(errors), 3)
        for part in ("docs/approved.md", "#gone", "lost.png"):
            self.assertIn(part, " ".join(errors))

    def test_placeholder_is_scoped(self):
        errors = []
        page = repo.Page("[doc]({{DOC_URL}})")
        repo.check_links(repo.TEMPLATES + "README.md", page, {}, set(), errors)
        self.assertFalse(errors)
        repo.check_links("README.md", page, {}, set(), errors)
        self.assertEqual(len(errors), 1)

    def test_profile_template_must_match_its_document(self):
        path = repo.PACKAGE + "references/document-profiles.md"
        body = (repo.ROOT / path).read_text("utf-8")
        url = "../templates/docs/PRD.md"
        wrong = body.replace(url, "../templates/docs/SAD.md", 1)
        self.assertIn("PRD.md expected templates", self.with_changes(**{path: wrong}))
        valid = body.replace(url, "../templates/docs/./%50RD.md", 1)
        self.assertNotEqual(body, valid)
        self.assertEqual(self.with_changes(**{path: valid}), "")

    def test_profile_tables_sort_paths_and_keep_the_directory(self):
        path = repo.PACKAGE + "references/document-profiles.md"
        text = (repo.ROOT / path).read_text("utf-8")
        first, second = re.findall(r"^ *\|\s*`?tmp/`?\s*\|.*$", text, re.M)
        for row, error in [(first, "responsibility paths"), (second, "conditional paths")]:
            with self.subTest(table=error):
                self.assertIn(error, self.with_changes(**{path: text.replace(row + "\n", "", 1)}))
        pair = text[text.index(second):].splitlines()[:2]
        moved = text.replace("\n".join(pair), "\n".join(reversed(pair)), 1)
        self.assertIn("conditional paths", self.with_changes(**{path: moved}))
        # Conditional rows can be omitted without removing the corresponding responsibility.
        fewer = text.replace("\n".join(pair), second, 1)
        self.assertEqual(self.with_changes(**{path: fewer}), "")

    def test_only_clickable_links_count_as_routes(self):
        page = repo.Page('[doc](a.md) <a href="b.md">next</a> ![img](c.png) '
                         '<img src="d.png"> <span href="e.md">text</span> `[example](f.md)`')
        self.assertEqual(list(repo.linked_paths("docs/index.md", page.blocks)), ["docs/a.md", "docs/b.md"])
        self.assertIn("c.png", page.links)
        self.assertIn("d.png", page.links)

    def test_protected_package(self):
        known = repo.manifest(repo.ROOT)
        known["SKILL.md"] = "0" * 64
        known["missing.txt"] = "1" * 64
        del known["agents/openai.yaml"]
        errors, _ = repo.check(repo.ROOT, known)
        self.assertEqual(len(errors), 3)
        for name in ("SKILL.md", "missing.txt", "agents/openai.yaml"):
            self.assertIn(repo.PACKAGE + name, " ".join(errors))


class EvidenceTests(unittest.TestCase):
    def test_pending_changes(self):
        original = "- [ ] **确认**签字\n  - [ ] 收到样本\n- [ ] 收到样本\n- [x] 旧任务\n"
        moved = "- [ ] 新任务\n- [ ] [确认签字](note.md)\n- [ ] 收到样本\n- [ ] 收到样本\n"
        self.assertEqual(repo.todo_changes(original, moved), [])
        changed = moved.replace("[ ] 收到样本", "[X] 收到样本", 1)
        self.assertEqual(len(repo.todo_changes(original, changed)), 1)
        self.assertIn("收到样本", repo.todo_changes(original, changed)[0])
        self.assertTrue(repo.todo_changes(original, moved.replace("确认签字", "已取消")))

    def test_pending_prose(self):
        original = "当前等待签字，另有印样待审。"
        self.assertEqual(repo.todo_changes(original, "新样送审，仍等待**签字**。", ["签字"]), [])
        self.assertTrue(repo.todo_changes(original, "仅印样待审。", ["签字"]))
        for label in ["", "错误的起点"]:
            with self.assertRaises(ValueError):
                repo.todo_changes(original, original, [label])
        with self.assertRaises(ValueError):
            repo.todo_changes(original, original)

    def test_irrelevant_copies_do_not_hide_a_loss(self):
        for copy in ("<!-- 待签 -->", "> 待签", "    待签", "~~~\n待签\n~~~", "[旧链接](待签)",
                     "~~待签~~", "## 待签", "- [x] 待签", "![待签](photo.png)"):
            with self.subTest(copy=copy):
                self.assertTrue(repo.todo_changes("仍待签。", copy, ["待签"]))
        example = "> - [ ] 示例\n\n~~~\n- [ ] 示例\n~~~\n\n- [ ] 实际\n"
        self.assertEqual(repo.todo_changes(example, "- [ ] 实际"), [])

    def test_quoted_or_deleted_text_cannot_keep_a_task_open(self):
        before = "- [ ] 待签\n- [ ] 待签\n"
        for copy in ("> 待签", "~~待签~~", "<del>待签</del>", "<s>待签</s>",
                     "<STRIKE>待签</STRIKE>", '<DEL datetime="2026-01-01">**待签**</DEL>'):
            with self.subTest(copy=copy):
                after = "- [ ] [待签](note.md)\n- [ ]\n  " + copy + "\n"
                changes = repo.todo_changes(before, after)
                self.assertEqual(len(changes), 1)
                self.assertIn("待签", changes[0])
                self.assertEqual(repo.pending_text(after)[0], {"待签": 1})
                self.assertTrue(repo.todo_changes("仍待签。", copy, ["待签"]))

    def test_live_task_survives_deleted_history_and_a_quote(self):
        before = "- [ ] 待签\n  - [ ] 复核\n"
        after = "- [ ] <del>搁置</del>**待签**\n  > 旧状态\n  - [ ] 复核\n"
        self.assertEqual(repo.todo_changes(before, after, ["待签", "复核"]), [])
        self.assertEqual(repo.todo_changes("仍待签。", "<s>旧状态</s>仍待签。", ["待签"]), [])

    def test_receipt_binds_bytes_and_invocation(self):
        raw = b"ok\r\n"
        program = repo.hashlib.sha256(b"pass").hexdigest()
        receipt = repo.run_receipt("run1", ["check.py", "first"], program, 1, raw, b"")
        digest = receipt.pop("receipt_sha256")
        self.assertEqual(program, receipt["program_sha256"])
        self.assertEqual(repo.hashlib.sha256(raw).hexdigest(), receipt["stdout_sha256"])
        self.assertEqual(repo.hashlib.sha256(b"").hexdigest(), receipt["stderr_sha256"])
        self.assertNotIn(digest, (program, receipt["stdout_sha256"]))
        encoded = repo.json.dumps(receipt, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        self.assertEqual(digest, repo.hashlib.sha256(encoded.encode()).hexdigest())
        for run, argv, code, out, err in [
                ("run2", ["check.py", "first"], 1, raw, b""),
                ("run1", ["check.py", "second"], 1, raw, b""),
                ("run1", ["check.py", "first"], 0, raw, b""),
                ("run1", ["check.py", "first"], 1, b"ok\n", b""),
                ("run1", ["check.py", "first"], 1, raw, b"error")]:
            other = repo.run_receipt(run, argv, program, code, out, err)
            self.assertNotEqual(digest, other["receipt_sha256"])

    def test_invalid_identity(self):
        for tag, program_hash in [("", "a" * 64), ("job", "abcd")]:
            with self.assertRaises(ValueError):
                repo.run_receipt(tag, ["check.py"], program_hash, 0, b"", b"")


class SkillReadTests(unittest.TestCase):
    def setUp(self):
        self.source = (repo.ROOT / repo.PACKAGE / "SKILL.md").read_text("utf-8")
        self.lines = self.source.splitlines(keepends=True)

    def test_short_reads_encounter_the_rule(self):
        self.assertIn("先读完 SKILL.md", "".join(self.lines[:9]))
        self.assertIn("完整读取当前入口", "".join(self.lines[:38]))

    def test_visible_return_rule_precedes_commands(self):
        opening = self.source.split('<a id="readonly-commands">', 1)[0]
        for term in ("模型", "工具返回", "首行", "末行", "缓存命中", "哈希"):
            self.assertIn(term, opening)

    def test_new_package_keyword_filter(self):
        # M30 returned only the last 24 matching lines from a successful read.
        keywords = re.compile("开工|每包|授权|验收|实际证据|回执|触发|GitHub|行动|持续|限制")
        visible = [line for line in self.lines if keywords.search(line)][-24:]
        self.assertEqual(repo.check_skill_read(self.source, visible)[0], 1)

    def test_switch_to_edits_with_unchanged_entry(self):
        # Recheck only the new return, even after a complete read-only turn.
        self.assertEqual(repo.check_skill_read(self.source, [self.source])[0], 0)
        keywords = re.compile(r"专项审查|开工、接班或恢复|可写任务、接班|按\[完成判断\]|"
                              r"简单问题直答|GitHub 或依赖|独立 API\*\*")
        visible = [line for line in self.lines if keywords.search(line)]
        self.assertEqual(repo.check_skill_read(self.source, visible)[0], 1)
        self.assertEqual(repo.check_skill_read(self.source, [])[0], 2)

    def test_partial_first_attempts_remain_partial(self):
        for n in (9, 38):
            code, reason = repo.check_skill_read(self.source, ["".join(self.lines[:n])])
            self.assertEqual(code, 1)
            self.assertIn(f"resume at line {n+1}", reason)
        self.assertEqual(repo.check_skill_read(self.source, [self.source])[0], 0)

    def test_ordered_parts_allow_transport_newlines(self):
        parts = ["".join(self.lines[:38]).replace("\n", "\r\n"), "".join(self.lines[38:])]
        self.assertEqual(repo.check_skill_read(self.source, parts)[0], 0)

    def test_reject_gap_overlap_filter_and_different_version(self):
        for parts in (self.lines[:38] + self.lines[39:], self.lines[:38] + self.lines[37:],
                      self.lines[::-1], [s for s in self.lines if "入口" in s],
                      [self.source.replace("先读完", "旧版", 1)], [self.source, "extra"]):
            self.assertEqual(repo.check_skill_read(self.source, parts)[0], 1)

    def test_unknown_is_not_a_success(self):
        for source, returns in ((self.source, []), (self.source, [""]), ("summary", ["summary"])):
            self.assertEqual(repo.check_skill_read(source, returns)[0], 2)

    def test_reference_cannot_be_the_capture(self):
        path = str(repo.ROOT / repo.PACKAGE / "SKILL.md")
        with patch.object(sys, "argv", ["check", "--check-skill-read", path, path]), \
                patch("sys.stderr", StringIO()), self.assertRaises(SystemExit) as error:
            repo.main()
        self.assertEqual(error.exception.code, 2)


class EntryTests(unittest.TestCase):
    def test_unpublished_skill_without_preview(self):
        for title in ("首次使用", "First use"):
            page = repo.Page(f"## {title}\n\n仅有源码。选中技能，询问进度，核对引用。\n")
            self.assertTrue(repo.has_entry_section(page))
            self.assertFalse(list(repo.entry_findings(page)))

    def findings(self, text):
        return list(repo.entry_findings(repo.Page(text)))

    def test_first_use_includes_subheadings_and_stops_at_peer(self):
        text = ("## 第一次使用\n\n~~~powershell\n$py = 'D:\\Private\\python.exe'\n"
                "& $py tests/verify_host.py\n~~~\n### 样例\n\n~~~\ncat tests/fixtures/demo.json\n~~~\n"
                "## 维护者\n\n~~~\npython tests/verify_tools.py\n~~~")
        self.assertEqual(self.findings(text), ["machine-specific path in first use",
                                               "maintenance example in first use",
                                               "maintenance example in first use"])

    def test_portable_paths_and_ordinary_use(self):
        text = "## Quick start\n\n~~~sh\npython -m demo\ncat $HOME/.config/demo\n~~~\n"
        self.assertFalse(self.findings(text))
        self.assertEqual(len(self.findings(text + "See /Users/demo/bin/tool")), 1)

    def test_correct_targets_and_descriptive_labels(self):
        self.assertFalse(self.findings("[run.py](scripts/run.py#main) [guide](docs/help.md) "
                                       "[demo.py](https://example.org/)"))

    def test_existing_file_can_be_wrong_target(self):
        self.assertEqual(self.findings("[host.py](references/host.md)"),
                         ["file label differs from local target: host.py"])

    def test_example_headings_do_not_activate_checks(self):
        page = repo.Page("<!-- ## 第一次使用 -->\n\n~~~\n## First use\n~~~\n")
        self.assertFalse(repo.has_entry_section(page))

    def test_draft_cli_distinguishes_no_coverage(self):
        for body, code in (("## Other", 2), ("## First use\n\nSelect the skill", 0),
                           ("## 第一次使用\n\n~~~\npython tests/verify.py\n~~~", 1)):
            with self.subTest(body=body), patch.object(sys, "argv", ["check", "--check-entry", "draft.md"]), \
                    patch.object(Path, "read_text", return_value=body), patch("sys.stdout", StringIO()), \
                    patch("sys.stderr", StringIO()):
                self.assertEqual(repo.main(), code)


class DraftTests(unittest.TestCase):
    def setUp(self):
        self.proof = repo.run_receipt("case-7", ["check.py"], "a" * 64, 1, b"raw\r\n", b"err\n")
        self.note = "数量不同，保留待复核状态。"

    def test_derive_evidence(self):
        original = dict(self.proof)
        result = repo.prepare_evidence(self.proof, self.note)
        self.assertEqual(self.proof, original)
        self.assertTrue(result.startswith(self.note + "\n"))
        for key in ("program_sha256", "stdout_sha256", "stderr_sha256", "receipt_sha256", "run_id", "exit"):
            self.assertEqual(result.count(f"{key}={original[key]}"), 1)
        self.assertNotIn("raw", result)

    def test_reject_broken_receipts(self):
        for key, value in self.proof.items():
            for bad in (None, False, [], "", "undefined", self.proof["stdout_sha256"], self.proof["receipt_sha256"]):
                if bad != value:
                    with self.subTest(key=key, bad=bad), self.assertRaises(ValueError):
                        repo.prepare_evidence({**self.proof, key: bad}, self.note)
            with self.assertRaises(ValueError):
                repo.prepare_evidence({k: v for k, v in self.proof.items() if k != key}, self.note)
        for change in ({"stdout": "raw\n"}, {"argv": ["other.py"]}, {"exit": True}, {"run_id": "case-8"},
                       {"extra": 1}, {"program_sha256": "b" * 64}):
            with self.assertRaises(ValueError):
                repo.prepare_evidence({**self.proof, **change}, self.note)

    def test_no_manual_hashes_or_missing_values(self):
        for note in ("", "摘要 " + self.proof["stdout_sha256"], "编号 undefined", "原件 \x00",
                     "{{摘要}}", "回执 null", "回执为undefined", "${sha256}"):
            with self.subTest(note=note), self.assertRaises(ValueError):
                repo.prepare_evidence(self.proof, note)

    def test_no_duplicate_receipt_keys(self):
        duplicate = '{"exit": 9, ' + repo.json.dumps(self.proof)[1:]
        with self.assertRaises(ValueError):
            repo.read_receipt(duplicate)

    def test_note_cannot_supply_generated_fields(self):
        for field in ("run_id", "exit", "program_sha256", "stdout_sha256", "stderr_sha256", "receipt_sha256"):
            for note in (f"旧值 `{field}=old`", f"{field} = {self.proof[field]}", f'"{field}": 0'):
                with self.subTest(note=note), self.assertRaises(ValueError):
                    repo.prepare_evidence(self.proof, note)
        for note in ("本次EXIT：0", "旧值 `run_id` = case-0", "结果 **exit**: 0"):
            with self.subTest(note=note), self.assertRaises(ValueError):
                repo.prepare_evidence(self.proof, note)

    def test_assignments_with_unicode_spacing(self):
        for note in ("结果　exit　＝　0", "旧值“run_id”\u00a0：case-0", "本次exit\u202f= 0"):
            with self.subTest(note=note), self.assertRaises(ValueError):
                repo.prepare_evidence(self.proof, note)

    def test_note_can_discuss_a_failed_check(self):
        note = "复核 exit 和 run_id 后仍有差异，业务字段 expected_exit=0。"
        record = repo.prepare_evidence(self.proof, note)
        self.assertTrue(record.startswith(note))
        self.assertIn("`exit=1`", record)
        self.assertIn("`run_id=case-7`", record)

    def test_new_todo_without_milestone(self):
        draft = ("# 进度\n\n## 当前进度\n> 先校对样本\n\n## 里程碑总览\n尚未划分里程碑。\n"
                 "## 当前里程碑 TODO\n### 工作\n- [ ] 复核样本\n\n## 下一里程碑\n未定。\n")
        repo.check_new_todo(draft, repo.ROOT)
        for wrong in ("", "# 进度\n", "## 下一步\n", "> ## 里程碑总览\n", "~~~\n## 里程碑总览\n~~~\n",
                      "<!--\n## 里程碑总览\n-->\n", "## 里程碑总览\n## 里程碑总览\n"):
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                repo.check_new_todo(draft.replace("## 里程碑总览\n", wrong), repo.ROOT)
        swapped = draft.replace("当前进度", "X").replace("里程碑总览", "当前进度").replace("X", "里程碑总览")
        for wrong in (swapped, draft.replace("# 进度\n", ""), draft.replace("复核样本", "{{任务}}"),
                      draft.replace("未定。", "<!-- 提示 -->"), draft.replace("未定。", "### 暂无"),
                      draft.replace("### 工作", "#### 工作")):
            with self.assertRaises(ValueError):
                repo.check_new_todo(wrong, repo.ROOT)

    def test_new_todo_needs_content_beyond_the_table_header(self):
        draft = ("# 进度\n\n## 当前进度\n> 先校对样本\n\n## 里程碑总览\n{body}\n\n"
                 "## 当前里程碑 TODO\n- [ ] 复核样本\n\n## 下一里程碑\n未定。\n")
        header = "| 里程碑 | 状态 |\n| --- | --- |\n"
        for row in ("", "| | |", "| <!-- 历史 --> | |", "| ~~M1~~ | <del>完成</del> |"):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "里程碑总览"):
                repo.check_new_todo(draft.format(body=header + row), repo.ROOT)
        for body in (header + "| [M1](plan.md) | 复核中 |", "尚未划分里程碑。", "> 未划分里程碑。"):
            with self.subTest(body=body):
                repo.check_new_todo(draft.format(body=body), repo.ROOT)

    def test_structure_is_opt_in(self):
        # An established equivalent ledger must still be comparable without a migration.
        old = "# 工作表\n- [ ] 等待签字\n"
        self.assertTrue(repo.todo_changes(old, old + "新增说明。\n"))
        self.assertEqual(repo.todo_changes(old, old + "\n新增说明。\n"), [])
        with self.assertRaises(ValueError):
            repo.check_new_todo(old, repo.ROOT)


if __name__ == "__main__":
    unittest.main()
