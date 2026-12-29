# Swift Cycle 产品路线图

<a id="stable-maintenance"></a>

> **Swift Cycle 已进入[稳定维护期](engineering_standard.md#stable-maintenance)**　以实际缺陷和兼容性问题为主，暂停主动扩展功能。[v2.2.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v2.2.0) 修正入口读取，按用途变化复核依赖与生成流程。两台 Windows 主机已完成[备份、更新和显式加载复验](compatibility.md#codex-user-installation-verification-v2-2-0)。[维护记录](../TODO.md#跨阶段跟进)保留入口复验与取消采用专项的依据。交接异常发生时按原规则处理。当前未安排新里程碑。

<a id="m30"></a>

> **[M30 工程维护与历史待办收敛](milestones/M30_PLAN.md) 已验收**　三项 GitHub Actions 升级通过 Windows 检查。结清组件升级，余下九项的[后续处理](milestones/M30_PLAN.md#maintenance-decision)保留原始证据。M30 未改动当时的安装包。

<a id="cycle-21"></a>

> **[Swift Cycle v2.1.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v2.1.0)**　[M27](milestones/M27_PLAN.md) 统一权限、推进和验收，[M28](milestones/M28_PLAN.md) 降低日常读取量，[M29](milestones/M29_PLAN.md) 复用程序规则并对照实际回合。已按[确认需求](engineering_standard.md#cycle-21)验收并发布。两台 Windows 主机均已完成[备份、更新和显式加载复验](compatibility.md#codex-user-installation-verification-v2-1-0)，待办见[项目进度](../TODO.md)。独立 API 关闭。

<a id="cycle-2"></a>

> **[Swift Cycle v2.0.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v2.0.0)**　已发布并完成[双机安装和显式加载](compatibility.md#codex-user-installation-verification-2026-12-29)。按[确认需求](engineering_standard.md#cycle-2)合并治理、开发与审查。独立 API 默认关闭，两种协议做了离线验证。[M26 验收](milestones/M26_PLAN.md#当前状态与下一步) · [进度与未决项](../TODO.md)

> **前序基线**　[M21 首次使用验收](milestones/M21_PLAN.md)核对用户从首页完成首个任务的路径。[M20 技能加载与上下文效率](milestones/M20_PLAN.md)已随 PR #19 合入 `main`，双机安装通过，实际项目收益待验证。[M19 按需加载与精简绑定](milestones/M19_PLAN.md)本仓源码及本机候选隔离聊天抽验通过。[M18 命令化与能力体系重构](milestones/M18_PLAN.md)已通过 W4 源码和隔离聊天抽验，本机候选的纯文本与原生菜单帮助查询均通过。[M17 自适应工程治理与自动化检查](milestones/M17_PLAN.md) · [本仓整体验收](milestones/M17_PLAN.md#acceptance)通过，[已有项目采用](milestones/M17_PLAN.md#field-binding)仅有部分证据。[M15 原整体验收](milestones/M15_PLAN.md#m15-acceptance)未通过，后续[自主开工](milestones/M15_PLAN.md#当前状态与下一步)通过一例。[当前进度](../TODO.md) · [功能模块图](../DESIGN.md#capability-map)

[v1.9.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.9.0) 提供升级影响评估和外部复查指引。[M6](milestones/M6_PLAN.md) 和 [M7](milestones/M7_PLAN.md) 在隔离项目中验证维护工具。M8、M9 本仓试点通过，定时器已撤销。

## 当前方向与蓝图关联

Swift Cycle 帮助维护者从需求确认走到交付验证，让下一次接手有据可查。沿用[项目意图](../README.zh-CN.md#features)和[已确认工程规约](engineering_standard.md)。以 [v1.6.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.6.0) 为起点的前三个阶段，已确定绘图方案、核对宿主接续并精简日常工程循环。相关证据见[候选评估](milestones/M3_PLAN.md#当前状态与下一步)与[十个场景复验](compatibility.md#candidate-record-recheck)。

M4 让维护者既能在日常工作中检查本次变更的影响，也能主动检查整个项目。两种检查共用判断依据，修正前先明确可写范围。即使项目材料相互一致，也提醒模型留意可能共同忽略的前提，必要时联网查证。这组[行为实测](compatibility.md#m4-domain-acceptance)提供了回归样例，尚不能判断每条提示的独立价值。

**v1.8.0 交付**　[M5](milestones/M5_PLAN.md) 完成[整包复验](compatibility.md#m5-evidence-review)和[写入前专项复验](compatibility.md#m5-prewrite)。仓库工具由维护者按需运行。已有项目可保留现用版本，后续按[实际影响](milestones/M5_PLAN.md#w6)评估是否迁移。

**v1.9.0 验证**　[M8](milestones/M8_PLAN.md) 用真实维护任务验证技能入口，[M9](milestones/M9_PLAN.md) 验证外部定时检查与问题回流。外部调度不随技能安装。

## 阶段结果与退出条件

| 里程碑与状态 | 阶段成果与退出条件 |
| --- | --- |
| [M1 架构图绘制与工具选型](milestones/M1_PLAN.md)<br>已完成 | 用相同架构事实和编辑任务比较三种图源，实际渲染并经用户确认。[新图默认使用原生 SVG](milestones/M1_PLAN.md#w5-选型决策)，保留 Mermaid 与 Figma 的适用条件。 |
| [M2 Codex 原生能力适配](milestones/M2_PLAN.md)<br>已完成 | 按宿主核对工作树接续与 Persistent 完成依据。复验正常接续、记录缺失、权限不足和不同停止条件，分清调用、采用、初始化与自动维护。 |
| [M3 工程循环轻量化](milestones/M3_PLAN.md)<br>已完成 | 复用 M2 接班和授权场景，按需加载参考、区分探索与正式失败、落实 M1 选型。回归覆盖读账、延期、图示与验收，形成候选评估。 |
| [M4 项目体检与持续治理](milestones/M4_PLAN.md)<br>已完成 · v1.8.0 | 沿用 v1.7.0 回归场景。[前五包](compatibility.md#m4-local-acceptance)验证只读体检、日常增量检查和授权修正，覆盖缺档与修后重放。[追加验证](compatibility.md#m4-domain-acceptance)覆盖共同错误、合理例外和未决取舍。 |
| [M5 技能自检与升级](milestones/M5_PLAN.md)<br>已完成 · v1.8.0 | **验证过程**　固定[三份基线](compatibility.md#m5-w1-baselines)，完成[仓库校验](../tools/README.md)、[原生能力核对](compatibility.md#m5-native-scope)、[五组同题对照](compatibility.md#m5-rule-comparison)和[规则取舍](milestones/M5_PLAN.md#w5)。[W6](milestones/M5_PLAN.md#w6) 两轮各通过 96 个场景。对首次写入和新建 TODO 的观察已另行复验。<br>**成果**　对照官方指南，判断哪些规则应保留、精简或交给工具，给出升级建议。<br>**通过依据**　已知错误可检出。真实 Agent 分组对照和同版回归支持取舍，授权与历史保护无退化。能说明何时保留现版。 |
| [M6 项目版本跟进](milestones/M6_PLAN.md)<br>隔离验收通过 | **前提**　沿用 M5 已明确的[适用版本、项目影响与验证方法](milestones/M5_PLAN.md#w6)。<br>**成果**　单个项目能按自身约定判断是否迁移，将可复现的经验转成项目检查。<br>**通过依据**　无影响时零改动。有影响时能说明改动、授权和恢复方法，获准迁移后通过原有检查和针对性复验。 |
| [M7 自动化与规模化验证](milestones/M7_PLAN.md)<br>按次隔离验收通过 | **前提**　M6 可重复的单项目检查与恢复流程。<br>**成果**　在不同类型的隔离项目中验证外部触发、重复回归与效果评估。<br>**通过依据**　能区分未触发、受阻和完成。只读无写入，重放不重复修改，一个项目失败不影响其他项目的权限与结论。 |
| [M8 能力产品化与实际接入](milestones/M8_PLAN.md)<br>本仓试点通过 | 在真实项目通过自然语言完成影响判断、授权修正与复查。以实际减少的步骤或发现的遗漏和独立复验为依据。 |
| [M9 持续治理与自动化闭环](milestones/M9_PLAN.md)<br>本仓限时试点通过 | 用同一候选验证外部定期触发、只读检查与结果对比、人工登记和修后自动复查。核对实际收益及试点撤销。 |
| [M10 工程质量自动化](milestones/M10_PLAN.md)<br>已完成 | 工具按功能命名，测试独立维护。README 区分主动与被动能力。完成仓库 Lint、项目检查选型、真实 CI 和首次 Issue → PR 演练，用实际维护结果评估效果。 |
| [M11 任务交接与连续性](milestones/M11_PLAN.md)<br>源码已验收 | 将 Agent Handoff 完整并入 Swift Cycle，以 `$swift-cycle handoff` 作为唯一交接命令，不保留旧入口、别名或独立技能依赖。验证同目录唯一接班、确认后归档、失败保留原聊天及不支持宿主时提供交接稿。 |
| [M12 目标驱动持续迭代](milestones/M12_PLAN.md)<br>已合入 main | 在 Codex Persistent 模式下，首检失败后登记、返修、复验，随后自行执行下一项，达标停止。另测无可行修法时暂停，用户接管并要求继续后只复验受阻项。 |
| [M13 GitHub 协作式开发](milestones/M13_PLAN.md)<br>已合入 main | 本地任务无须 GitHub。按需关联 Issue、PR 和 Milestone，保留唯一任务正文，按当前提交复核，交付止于获准步骤。 |
| [M14 真实项目验证](milestones/M14_PLAN.md)<br>交付验收通过 | 七轮复盘后追加菜单交接修复，共调整 11 项规约，补充 4 项示例。[两台维护机均已更新](compatibility.md#handoff-menu)，第一台完成两种交接实测。按[退出条件](milestones/M14_PLAN.md#验证与退出条件)评估实际收益仍缺同项目维护成本对照。 |
| [M15 轻量化与上下文治理](milestones/M15_PLAN.md)<br>自主开工通过一例 | [原整体验收](milestones/M15_PLAN.md#m15-acceptance)未通过。保留读取与记录保护，取消完整开发的固定降幅目标。 |
| [M16 工程治理自动化与质量防退化](milestones/M16_PLAN.md)<br>本仓试点通过 | 按已审提交检查增量，新增问题不能被旧问题减少抵消。按[退出条件](milestones/M16_PLAN.md#验证与退出条件)核对误报、漏报和未验输入。 |
| [M17 自适应工程治理与自动化检查](milestones/M17_PLAN.md)<br>[已有项目采用](milestones/M17_PLAN.md#field-binding)保留规则，停止专项跟踪 | [8 组提交回放](milestones/M17_PLAN.md#样本与结果)后，用[五项 P1 样例](milestones/M17_PLAN.md#p1)核对适用条件，再做[独立盲测与 P2 对照](milestones/M17_PLAN.md#p2)。[四项判断](milestones/M17_PLAN.md#adaptation)进入技能，工具保持可选。 |
| [M18 命令化与能力体系重构](milestones/M18_PLAN.md)<br>W4 本机抽验通过 | [主动命令](milestones/M18_PLAN.md#commands)逐项验证调用和写入边界，[被动技能](milestones/M18_PLAN.md#passive)覆盖触发与不触发场景，保留自然语言任务与交接保护。 |
| [M19 按需加载与精简绑定](milestones/M19_PLAN.md) | 安装方验包，项目按需读取。以本仓源码、绑定试填和异常场景复验为准。 |
| [M20 技能加载与上下文效率](milestones/M20_PLAN.md) | 以历史记录和离线反例核对入口完整性、任务切换、版本来源与读取范围。 |
| [M21 首次使用验收](milestones/M21_PLAN.md) | [入口缺段与复验](milestones/M21_PLAN.md#专项审查与转写时的入口缺段)保留转写和新包的两次失败。修订后两次本地读取均与同版原文相符。 |
| [M22 合并范围与职责](milestones/M22_PLAN.md)<br>范围已核对 | 四个旧入口逐一明确保留、替代、取消和退役条件，锁定历史与使用方风险。 |
| [M23 开发推进与协作](milestones/M23_PLAN.md)<br>规则与实测通过 | 三种实施范围在正确边界返回，重点审查固定对象。可独立任务交给宿主，缺人、禁派与缺证不得误签。 |
| [M24 证据与交接](milestones/M24_PLAN.md)<br>本机与离线回归通过 | 在无 Python 的安装包中验证同版、首败与返修，原交接正反例保持有效。 |
| [M25 独立 API](milestones/M25_PLAN.md)<br>离线验收通过 | 两种协议共享授权与限额，关闭零请求，超时重启不重发。离线与真实账户证据分开。 |
| [M26 集成与退役](milestones/M26_PLAN.md)<br>已发布并完成切换 | [双机验收](compatibility.md#codex-user-installation-verification-2026-12-29)确认单一入口和显式加载。后续完成剩余绑定迁移与旧技能退役，保留恢复点。 |
| [M27 功能归类与规则统一](milestones/M27_PLAN.md)<br>已发布 | 同一请求的权限、开工顺序、验收判据与停止点一致。 |
| [M28 入口与按需阅读精简](milestones/M28_PLAN.md)<br>已发布 | 常用包基础必读正文减少 22.7%，专项检查按条件可达。 |
| [M29 程序复用与综合回归](milestones/M29_PLAN.md)<br>已发布 | 旧接口和离线账目互读通过。[同题验证](milestones/M29_PLAN.md#native-pairs)区分判断、输入、缓存与输出。 |
| [M30 工程维护与历史待办收敛](milestones/M30_PLAN.md)<br>验收通过 | [组件运行时](engineering_standard.md#m30)警告消失，原有检查保留。[十项去向](milestones/M30_PLAN.md#follow-up)可追溯。 |

## 依赖与推进顺序

```mermaid
flowchart TB
    subgraph base["工程治理"]
        direction LR
        A["M1–M9<br/>工程循环与迁移"] --> B["M10–M14<br/>协作与项目验证"] --> C["M15–M21<br/>上下文与首次使用"]
    end
    subgraph delivery["合并与维护"]
        direction LR
        D["M22–M26<br/>整合与退役"] --> E["M27–M29<br/>规则统一与精简"] --> F["M30<br/>工作流与待办"]
    end
    base --> delivery
```

- **M3 → M4**　沿用接班、首败登记与按变化同步的验证。M3 两类接班任务的参考读取量下降，未观察到文档总写入次数下降。M4 单独核对了无变化接班和修正后重放，这两例均无写入。
- **M4 → M5**　复用[固定请求](milestones/M4_PLAN.md#w1-验收基线)和[实际失败与恢复场景](milestones/M4_PLAN.md#当前状态与下一步)。[五组对照](milestones/M5_PLAN.md#w4)已用于[规则取舍](compatibility.md#m5-rule-decisions)。[W6 首轮](compatibility.md#m5-regression)覆盖 47 个既有场景和 12 个首次留出场景。[复验](compatibility.md#m5-retest)将这 59 个场景全部转入回归，另用 16 个新场景。随后复用这 75 个场景，另取 21 个新项目。写入前检查另测原题与新样例，不计入整包成绩。已用样例以后只作回归。
- **M5 → M6**　按单个项目已确认的来源和实际使用的能力判断影响。仓库工具或示例变化无需改项目。体检、接班、进度同步、增量检查和模板接口有实际差异时，对照既有基线，区分兼容增强与不兼容变化。缺少版本、历史或授权时暂停受影响部分。复用项目已有测试，为重复缺陷补反例，DEVLOG 保留原因和复验入口。
- **M6 → M7**　单项目检查和恢复可复验后，在隔离项目中验证外部按次事件、重放及失败隔离。
- **M7 → M8**　把版本判断带回真实维护任务，检查用户能否从速查找到入口、定位需要调整的依赖并保留兼容内容。工具样例通过不能证明用户已接入。
- **M8 → M9**　用已验证的仓库检查器做限时试点。外部定时器负责启动，维护者登记、修正并核对下一次结果。技能不驻留，试点结束后撤销许可。
- **M9 → M10**　用导读遗漏与外部检查试点确定能自动判断的部分。先在本仓手动走一次 Issue → PR，再评估自动化。
- **M10 → M11 → M12**　先让检查结果在换聊天后能定位和复验，再让宿主持续推进。定期巡检由外部任务按授权触发，不新增常驻服务或固定多角色编排。
- **M12 → M13 → M14**　任务恢复可靠后再接入可选的远端状态。默认手动交付，自动提审和自动合并分别授权。按隔离需要选用 Worktree。
- **M14 → M15**　保留交接和状态追溯要求。用本仓可比任务检验读取成本，已授权项目的反馈用于识别实际使用问题。
- **M15 → M16**　复用已交付的记录保护与文档检查能力。M16 独立验证工具判断，不能据此关闭 M15 的真实使用缺口。
- **M16 → M17**　先回放真实历史。试点成功不代表使用项目必须采用本仓工具。
- **M17 → M18**　复用已确认的任务规则，区分用户直接调用的命令与任务中的条件检查。
- **M18 → M19**　保持显式调用，把安装验收与日常使用分开。
- **M19 → M20**　区分日常确认与整包审计，明确新任务重读和同包复用条件。
- **M20 → M21**　只在用户入口或使用条件变化时补查首次任务，不给普通问答增加检查。
- **M22 → M26**　先定职责再验证范围与停止条件。用同一候选核验规则约束独测和外部意见，最后对照旧使用场景。M15、M17、M21 保留的现场观察不随版本号关闭。
- **M27 → M29**　先统一行为，再缩短高频路径，最后冻结同一候选做程序回归和宿主对照。各项证据见阶段计划，当前位置见[进度](../TODO.md)。
- **M29 → M30**　保留已发布技能包，改进仓库 CI。逐项核对历史待办，记录当时的证据和限制。

## 风险、待决事项与调整触发

- [第七轮复盘](milestones/M14_PLAN.md#round-seven)发现原待办与当前进度可能冲突。[源码复验](milestones/M14_PLAN.md#candidate-validation)覆盖交接、恢复、界面、阶段和版本判断。未验证样本项目是否采用新版本及维护收益。
- 多项目面板留作后续研究，先评估 GitHub Projects。Swift Cycle 只提供单项目进度，不维护跨项目状态库。

- 工具能验证结构时，仍须另查实际行为。缺少有效对照、必要证据或恢复条件时，保留原有规则和现用版本。阶段验收不自动授权发布、安装或迁移。
- 已有等价文档、特殊目录或跟踪策略时，先确认职责是否满足。发现架构或业务目标冲突时保留现场，由项目负责人决定取舍。
- 宿主行为、官方指南或模型能力变化时，复核来源、日期和适用环境。证据不足标明未验证，保留[历史联验](compatibility.md#cross-host-joint-acceptance-2026-12-09)的原始范围。M7 只验显式按次触发。M9 在本仓完成限时调度并撤销，长期启用需另行确认。
- 必验项失败时由授权写入者登记并读回，再返修复验。延期保留影响和恢复条件，接收阶段确认后更新原条目。桌面点选与自动预填仍未验证，范围见[安装核对](compatibility.md#codex-user-installation-verification-v2-1-0)。
- 需求或依赖实质变化时调整未完成阶段，保留已完成阶段当时的范围与证据。既有 Figma 原稿继续保留，新增架构图沿用 [M1 绘图决策](milestones/M1_PLAN.md#w5-选型决策)。
