# M30 工程维护与历史待办收敛

## 目标与关联

让 Windows PR 检查直接使用支持 Node.js 24 的三个官方 Action。逐项核清原有十项待办，把仍需现场证据的事项集中到一个入口。依据见[路线图](../ROADMAP.md#m30)、[工程规约](../engineering_standard.md#m30)和[交付设计](../../DESIGN.md#key-boundaries)。

## 范围、保留项与授权

范围限本仓工作流与维护文档。允许提交、推送、发起 PR、运行 CI，检查通过并复核后合并。保持技能包、已发布标签和安装副本不变。独立 API 关闭，不取用独立凭据，不触发交接、现场演练或跨项目修改。

## 前置条件与依赖

以 [`91b6f3c` 的原始待办](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md)和[原工作流](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/.github/workflows/checks.yml)为准。[前次 CI](https://github.com/Solismuchengxue/skill_swift_cycle/actions/runs/52470171429) 通过，但有三个组件声明 Node.js 20、被强制改用 24。作业里安装的 Node.js 24 与组件自身运行时分别核对。

## 交付物与文件职责

| 入口 | 职责 |
| --- | --- |
| [PR 工作流](../../tools/README.md#pr-checks) | 固定官方发布提交。保留触发条件、只读权限、检出深度、凭据策略、环境和所有检查。 |
| [项目进度](../../TODO.md) | 给出当前状态和唯一的未结清单。本页记录原项、证据和判断条件。 |
| [维护说明](../../tools/README.md) | 说明更新时如何比对固定提交、运行时与检查结果。 |

## 实施顺序

1. 固定源提交和原始清单，先核对十项待办及正文限制，登记范围与退出条件。
2. 对照官方版本、标签、提交和 `action.yml`，升级三处引用。核对默认行为变化及离线回归。
3. 逐条对照旧记录和现有证据。能证明的部分据实结案，其余保留原条件、责任与复查时机。检查旧链接、栏目和未结项变化。
4. 在同一 PR 核对 Windows 实跑、注解和合并预览。结果更新后再验最终提交，合并后核对主分支与技能子树。

## 验证与退出条件

- **工作流**　保留两个提交的检出深度、禁用凭据持久化和只读仓库权限。依赖安装、空白、结构、Python、Node.js 离线回归和文档增量检查均执行。核对原 Node.js 20 警告消失，另查所有其余告警。
- **进度**　原十项均能回到原文，能区分实测、静态覆盖和未知。没有遗漏、伪销项、重复勾选或失效锚点。改写后回读原四栏并核对待办差异。
- **交付**　整仓、官方格式和包清单检查通过，最终 CI 无失败或跳过，实际合入树与 CI 所验一致。观察项以去向及证据边界验收，真实场景按原条件另验。

<a id="actions"></a>

### 组件与运行时

| 官方组件 | 版本 | 固定提交的运行声明 |
| --- | --- | --- |
| checkout | v4.2.2 → [v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) | [`3d3c42e5aac5`](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/action.yml) |
| setup-python | v5.6.0 → [v7.1.0](https://github.com/actions/setup-python/releases/tag/v7.1.0) | [`6d4fd22b2046`](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/action.yml) |
| setup-node | v4.4.0 → [v7.2.0](https://github.com/actions/setup-node/releases/tag/v7.2.0) | [`8fccf151e3ba`](https://github.com/actions/setup-node/blob/8fccf151e3ba8038c300f83b40c8fd1e94f9c5ce/action.yml) |

三个标签均匹配提交，`runs.using` 均为 `node24`。显式关闭 setup-node 的自动缓存。保留 Windows 2025、Python 3.12.10、Node.js 24.x、两个提交的检出深度和原六个命令步骤。对照原工作流，只允许三处固定引用和这一处缓存设置变化。

<a id="follow-up"></a>

### 十项待办的去向

下表按 M30 验收时的[四组观察](https://github.com/Solismuchengxue/skill_swift_cycle/blob/c18c9ded9ca4d4f1879810801614553104399cde/TODO.md#L327-L334)记录当时的判断，逐行链接原始待办。当前范围见[稳定维护期决定](#maintenance-decision)。

| 原项 | M30 时的去向 | 当时的证据与验证条件 |
| --- | --- | --- |
| [专项审查与转写](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L172) | 开发 | [入口首读](M21_PLAN.md#专项审查与转写时的入口缺段)曾只见 38 行、9 行。补正后仍须分别保留无提示时两种任务的首次工具返回，核对操作前已读完同版入口。 |
| [新读者试用](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L180) | 首次使用 | [双语试填](M21_PLAN.md#首次使用)通过。由首次接触项目的读者从首页独立完成只读任务，记录哪里需要口头提示。 |
| [已有项目采用](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L224) | 项目维护 | [P1-01](M17_PLAN.md#field-binding) 有人工样例。对照已有 AGENTS.md 的项目语言、约束、授权和例外，验证合并去重及再次采用不新增重复。 |
| [长期维护](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L227) | 项目维护 | [四项候选](M17_PLAN.md#field-candidates)逐一查适用范围与反例。区分主动发现与提示后发现，保留历史命名和不同启动场景等例外。 |
| [W9 开发收益](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L272) | 开发 | [首轮](M15_PLAN.md#w9-results)未命中输入增加 0.2%，[次轮](M15_PLAN.md#w9-second)仅两对同等交付，合计增加 1.8%。按[原条件](M15_PLAN.md#验证与退出条件)取至少三对完整同等交付，检验中位数降幅 ≥20%。[短题对照](M29_PLAN.md#native-pairs)不能抵用。 |
| [W9 记录结构](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L273) | 开发 | [首轮](M15_PLAN.md#w9-results)两份精简副本缺 M14 锚点，补齐后两次多出第五栏。[次轮](M15_PLAN.md#w9-second)五次受工具约束。无工具拦截时，核对四栏、两个 M14 锚点及首败记录。完成时应勾选原待办，避免只在末尾追加结论。 |
| [W9 开工顺序](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L275) | 开发 | [三次候选仅一次主动按序](M15_PLAN.md#m15-acceptance)。核对是否先读入口与必要参考，再分别读完 TODO 与 DEVLOG，最后查忽略规则正文和差异。被拦截后补读单列。 |
| [交接异常](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L322) | 交接 | [正常交接](../compatibility.md#handoff-menu)已有记录。实际遇派发未决、归档拒绝或中断时，按[原回执](../../skills/swift-cycle/references/lifecycle-and-closeout.md#handoff)核实，不重复操作。 |
| [Actions 运行时](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L323) | 本期 | [三个组件](#actions)已切换到固定提交。[Windows CI](https://github.com/Solismuchengxue/skill_swift_cycle/actions/runs/52508225496) 验证原警告消失，六个命令步骤全部通过。此项结清。 |
| [用户级桌面点选](https://github.com/Solismuchengxue/skill_swift_cycle/blob/91b6f3cb44413f13574ab65a86c59af1ab679077/TODO.md#L324) | 首次使用 | [双机原生加载](../compatibility.md#codex-user-installation-verification-v2-1-0)已验证。实际点选桌面 `@`，分别核对标签、预填显示、发送后事件、路径和版本。 |

## 风险、恢复与停止条件

出现来源不符、权限扩大、缺测或证据断链，保留首次结果，修复后复验。合并前保留原主分支，提交变化须重新核对 CI。需要撤销时按授权仅回退本期改动，保留未结项和原始证据。

## 当前状态与下一步

<a id="maintenance-decision"></a>

**2026-12-29 · 稳定维护期。** M30 已验收，结清组件运行时一项。其余九项按[维护范围](../engineering_standard.md#stable-maintenance)调整，保留原始结果。取消的验证不计为通过。

- **三项并为两项**　专项审查与只读转写、W9 开工顺序合并为技能加载与开工顺序验证。已有项目采用当时独立保留。复查条件集中在[项目进度](../../TODO.md#跨阶段跟进)。
- **取消五项专项跟踪**　新读者独立试用、用户级桌面点选仍未验证。长期维护四项和 W9 记录结构继续沿用现有规则、程序检查与人工复核，停止单独观察。取消 W9 完整开发未命中缓存输入中位数下降 20% 的目标和配对试验，原样本不足，仍未证明降幅。
- **一项按事件处理**　遇到派发未决、归档拒绝或中断恢复，执行[交接规则](../../skills/swift-cycle/references/lifecycle-and-closeout.md#handoff)。不为取证主动重演异常。

**后续维护。** [入口缺段](M21_PLAN.md#专项审查与转写时的入口缺段)保留两次失败和本地修订后的复验结果。[无损采用](M17_PLAN.md#field-binding)取消专项跟踪，仍按项目原有条件去重，无变化不改写。原九项的处理过程保留在上文。

### M30 验收记录

- **本地**　官方格式、63 份 Markdown 和 28 个技能包文件基线通过。Python 195 项、Node.js 24 与 25 各 77 项通过。对照原工作流，权限扩大、检出过浅、保留凭据、浮动标签、恢复自动缓存、删减步骤、忽略失败、改变触发方式八种变体均能检出。
- **Windows**　[首轮实跑](https://github.com/Solismuchengxue/skill_swift_cycle/actions/runs/52508225496) 检出 `2d816ce33429`，合并预览与候选 `a67015f5cf4a` 的文件树一致。Python 195 项、Node.js 77 项均通过，无跳过。原运行时警告已消失。唯一提示要求复核十处待办改写，已按原行逐项核对。
- **交付核对**　[PR #26](https://github.com/Solismuchengxue/skill_swift_cycle/pull/26) 的[最终 CI](https://github.com/Solismuchengxue/skill_swift_cycle/actions/runs/52508771369) 与[主分支合并提交](https://github.com/Solismuchengxue/skill_swift_cycle/commit/c18c9ded9ca4d4f1879810801614553104399cde)文件树一致。技能子树与 v2.1.0 相同，未发布或更新安装。
