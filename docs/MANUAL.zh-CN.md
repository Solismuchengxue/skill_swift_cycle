# Swift Cycle 使用手册

[首页](../README.zh-CN.md) · [English](MANUAL.md) · [安装](#quick-start) · [主动技能](#active) · [被动技能](#automatic) · [输出示例](#preview) · [帮助](#help) · [路线图](#roadmap) · [Lint](#lint)

<a id="features"></a>

## 📖 任务速查

<a id="active"></a>

### 💬 主动技能

<a id="readonly-commands"></a>

**只读命令 · 2.3**　直接发送一条，或在技能菜单选中 Swift Cycle 后空一格，输入命令词及对象。

- `$swift-cycle help` — 列出命令和使用边界。
- `$swift-cycle status` — 查看进度、阻塞和下一步。
- `$swift-cycle health` — 全面体检，列出问题和未验证项。
- `$swift-cycle review README.md` — 仅审查 README.md。
- `$swift-cycle upgrade v2.3.0` — 评估与 v2.3.0 的差异，不安装。
- `$swift-cycle cleanup 项目目录` — 只列整理方案，不移动或删除。
- `$swift-cycle accept 当前阶段` — 核对实证，不代签或销项。

对象不明确时先询问。只返回答复，不运行项目或修改项目文件。`$swift-cycle help handoff` 仅解释用法。单独发送 `$swift-cycle handoff` 会启动[聊天交接](../skills/swift-cycle/references/lifecycle-and-closeout.md#handoff)，接班方确认接收后可归档原聊天。

**2.3**　回复可在项目外获准的聊天专用展示区提供交互演示。严格只读或禁止生成文件时不落盘，指定纯文字时只给文字。模拟不能代替实测。

<a id="task-commands"></a>

**默认给草案**　明确指定写入范围后才落盘。

- `$swift-cycle requirements 批量导入` — 草拟需求与验收样例。
- `$swift-cycle design 导入页面` — 给出页面方案。
- `$swift-cycle plan 导入功能` — 拟定实施阶段，不开发。
- `$swift-cycle docs README.md` — 给出修订建议。
- `$swift-cycle lessons 本次排障` — 提炼可复用经验。

<a id="project-commands"></a>

**可修改项目**　范围与授权明确才执行。加“只读”只给方案。初始化与持续采用均不自动开启记账。

- `$swift-cycle init` — 初始化当前项目，不绑定。
- `$swift-cycle adopt` — 持续采用，不初始化。
- `$swift-cycle implement 已确认的导入校验` — 在授权内实现并验证。

<a id="api-commands"></a>

### 🔌 独立 API 与用量

以下是聊天命令。普通开发由宿主执行，无需密钥。

- `$swift-cycle api status` 查看当前任务状态。`$swift-cycle api config` 核对非敏感配置，`$swift-cycle api on` 允许准备独立请求，`$swift-cycle api off` 撤销。新任务、交接或重启后默认关闭。
- `$swift-cycle usage` 只读本地证据，分开列出已记录用量、估算与未决预留，不查账户余额。

开启不授予费用权限。每次实际外发都要有可信启动方、明确问题、获准文件、模型、端点和预算。[Node.js 程序](../skills/swift-cycle/scripts/api.mjs)支持 Responses 和 Chat Completions。[程序接口](../skills/swift-cycle/references/api.md#程序接口)区分查询和预览。v2.0.0 的预览写法在 2.3 中仍可用。超时保留预留并核账，不重发。不要把密钥放入聊天或命令行。两个协议目前仅通过离线测试。

<a id="first-task"></a>

打开一个有进度和验收记录的项目，先问问这一步能否收尾。

```text
$swift-cycle 你来接班。
请根据现有项目判断
本阶段是否可以结束，
说明证据和剩余风险。只读。
```

在 **ChatGPT 桌面版** 输入 `@`，选 **Swift Cycle / 快速螺旋** 后发送问题正文。在 **Codex CLI 或 IDE** 中，连同 `$swift-cycle` 一起发送。

你会得到收尾判断、依据和剩余风险。[看一个测试通过却不能收尾的例子](#preview)。

[项目接入](#project-setup) · [项目体检](#health) · [需求管理](#requirements) · [设计管理](#design) · [项目规划](#planning)<br>
[开发实施](#implementation) · [文档治理](#documentation) · [经验管理](#experience) · [验收交付](#delivery)

**主动调用**　选中技能后，复制任务名下的示例，换成自己的文件名和需求。也可以直接用自己的话提问。

**适用版本**　命令按 2.3 说明。[v1.9.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.9.0) 新增四个标有 v1.9.0 的入口。使用前确认本次会话加载的版本。初次使用可从[只读体检](#health)开始。

**只读** 表示仅查已有资料。**写入** 表示会改项目文件，请先确认范围。暂存、提交、推送、发布和安装仍需另行授权。

<a id="project-setup"></a>

### 🚀 项目接入

<details>
<summary>接班、持续采用、初始化与自动维护 · 6 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **单次查看**<br>`这次只读查看进度。还差什么，下一步做什么？` | **只读** · 当前阶段、未结问题和下一步 |
| **项目接班**<br>`刚换工作树。只读检查记录是否齐全，能否继续。` | **只读** · 缺失的历史、可恢复来源和能否接续 |
| **持续采用**<br>`在本项目 AGENTS.md 绑定 Swift Cycle，保留已有规则。` | **写入** · 合并项目指引，创建或复用根级 `tmp/`。Git 项目需要时在 `.gitignore` 补上 `/tmp/` |
| **接入前评估 · v1.9.0**<br>`先不接入。我们只借用了 TODO 模板，升级后需要调整什么？` | **只读** · 对照实际使用的模板和项目约定，[判断是否需要迁移](../skills/swift-cycle/references/governance-boundaries.md#version-impact)，不建立绑定 |
| **正式初始化**<br>`初始化项目，复用已有文档，保留原始记录。` | **写入** · 补齐必要文档和根级 TODO、DEVLOG |
| **自动维护记录**<br>`在本项目启用 TODO 和 DEVLOG 自动维护，沿用 Git 策略。` | **写入** · 记录维护约定，补齐符合条件的缺项，保留历史 |

只授权初始化时，不会建立[持续采用](../skills/swift-cycle/references/adoption-and-routing.md#两层显式性)的绑定，也不会开启[自动维护](../skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检)。两项设置可分别授权。

新 Git 项目默认跟踪 `TODO.md`，忽略 `DEVLOG.md` 和根级 `tmp/`。已有策略沿用。

</details>

<a id="health"></a>

### 🔎 项目体检

**2.3 的[重点审查](../skills/swift-cycle/references/development.md#focus-review)**　`$swift-cycle refactor-review 导入模块` 追查实现和调用者。`$swift-cycle pr-review 当前仓库 PR #42` 核对目标和来源提交、覆盖和未验证项。两者都只读，不发布评论。

<details>
<summary>全面体检、升级影响、授权修正与复查 · 5 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **全面体检**<br>`项目体检。只读核对八个方面，列出问题和未验证项。` | **只读** · 按[八个方面](../skills/swift-cycle/references/governance-boundaries.md#project-health)给出位置、证据和影响 |
| **指定范围**<br>`只查 README 的安装链接和对应章节，不改文件。` | **只读** · 标出失效路径、大小写或章节偏差 |
| **升级影响 · v1.9.0**<br>`从现用版本升级到这个候选，项目要改什么？保留业务需求，只读检查。` | **只读** · 按[实际依赖](../skills/swift-cycle/references/governance-boundaries.md#version-impact)列出要改、可保留和缺证项，说明如何复验 |
| **授权修正**<br>`全面对齐，只修 DESIGN.md 里的失效链接，复查其余问题。` | **写入** · [核实当前情况](../skills/swift-cycle/references/governance-boundaries.md#bounded-alignment)，只修指定链接，列出剩余问题 |
| **复查未结项**<br>`只读复查上次未解决的问题，逐条对照原要求。` | **只读** · 分清已解决、未解决和证据不足 |

只说“全面对齐”时，先列差异和影响。想改文件，请明确允许改哪里。[一次实测](compatibility.md#m4-local-acceptance)中，Agent 只修复了获准改动的链接，仍将导出表头不符列为未解决。

</details>

<a id="requirements"></a>

### 📋 需求管理

<details>
<summary>梳理需求、评估变更、确认验收条件 · 3 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **澄清需求**<br>`想做批量导入。只列需要我决定的规则和验收例子。` | **只读** · 待定问题、行为边界和验收样例 |
| **评估变更**<br>`导入还要去重。只评估对当前里程碑的影响。` | **只读** · 受影响的功能、依赖和排期选项 |
| **确认需求**<br>`把已确认的去重规则和验收条件写入 PRD，先不排期。` | **写入** · 更新需求正文，未决选项保持待确认 |

</details>

<a id="design"></a>

### 📐 设计管理

<details>
<summary>绘制架构图、评估重构、记录决策 · 4 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **概要与绘图**<br>`按实际代码更新 DESIGN，用 UML 组件图标出依赖方向。` | **写入** · 更新概要设计和可编辑结构图 |
| **评估重构**<br>`只读查一下两个导入器能否共用解析逻辑。` | **只读** · 已有实现、调用方和回归风险 |
| **重大架构调整**<br>`把导入队列拆成独立服务会影响什么？只给方案。` | **只读** · 职责变化、兼容风险和需保留的行为 |
| **记录设计决定**<br>`按现有 ADR 约定记录已确认的队列选型，更新 SAD 引用。` | **写入** · 保留备选方案、代价和重评条件 |

</details>

<a id="planning"></a>

### 🗺️ 项目规划

<details>
<summary>从项目蓝图到路线图与里程碑计划 · 3 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **项目蓝图**<br>`把目标用户和核心场景写进蓝图，未定方向标为设想。` | **写入** · 明确产品边界，不把设想排进计划 |
| **开发路线**<br>`按选定需求更新路线图，写清阶段依赖和退出条件。` | **写入** · 更新各阶段成果、先后关系和完成判断 |
| **里程碑计划**<br>`只展开当前里程碑，按依赖拆分工作包，写明验收办法并链接到 TODO。` | **写入** · 维护一份编号计划，TODO 链接到当前包 |

</details>

<a id="implementation"></a>

### 💻 开发实施

**2.3 的[实施范围](../skills/swift-cycle/references/development.md#scope)**　只在范围和验收条件清楚且获准后写入。以同一导入任务为例，任选一条发送。

- `$swift-cycle implement adaptive 修复导入解析` 通过该包验证就停。
- `$swift-cycle implement milestone 完成导入阶段` 还须交付预览并通过阶段验收。
- `$swift-cycle implement continuous 持续完成导入和导出目标` 继续到导出和往返验收通过。

可省略 `implement` 直接用以上三个范围词。只规划时不实施。默认由当前执行者完成，按实际权限使用宿主协作。明确要求独测时由另一名未参与实施的验证者复验集成版本。

**逐包验收**　项目需要交付前逐项核对时，可在根级 `AGENTS.md` 写明“开启逐包自动验收”及适用目录或包类型。成果冻结后按[原有判据](../skills/swift-cycle/references/development.md#cycle)检查。未开启也须满足已有条件。这个设置不授权签收、自动记账或独立 API。只想看现有证据时用 `$swift-cycle accept 当前阶段`。

<details>
<summary>实现功能、排查失败与持续推进 · 4 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **实现功能**<br>`实现已确认的导入校验，补测试和用法说明，先不提交。` | **写入** · 代码、测试结果和对应说明 |
| **实施重构**<br>`按确认的方案提取共用解析器，保留两端行为并做回归。` | **写入** · 复用实现，验证原有入口和异常处理 |
| **排查失败**<br>`登记这次验收失败，读回后查明原因、修复并复验。` | **写入** · 保留首次失败，给出修正内容和复验结果 |
| **持续推进**<br>`按现有计划逐包推进到本阶段验收，遇到授权边界就停。` | **写入** · 逐包实施和验证，回报阻塞或缺失证据 |

</details>

<a id="documentation"></a>

### 📚 文档治理

<details>
<summary>检查缺口、迁移文档、更新使用说明 · 6 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **查缺补漏**<br>`只读核对文档有哪些遗漏、重复或过时之处。` | **只读** · 哪些可复用、缺什么、哪份是依据 |
| **迁移文档架构**<br>`只按已确认的路径清单迁移文档并修正引用，保留原文。` | **写入** · 调整旧项目目录和引用，保留业务逻辑 |
| **改写使用说明**<br>`只改 README，让新用户能找到用法、示例和预期结果。` | **写入** · 按用户任务整理首次操作和常用功能 |
| **变更后核对 · v1.9.0**<br>`只查本次新增文件是否同步到设计目录树、导读和 README 入口。` | **只读** · 分开报告失效链接和缺少的入口。需要修复时再[指定可改范围](../skills/swift-cycle/references/governance-boundaries.md#bounded-alignment) |
| **补操作手册**<br>`按已验证的操作更新 MANUAL，写明排障和恢复条件。` | **写入** · 补充成功信号、失败处理和复查方法 |
| **评估文档退役**<br>`只读检查旧指南能否退役，列出入链和替代入口，不删除。` | **只读** · 使用者、替代来源和必须保留的材料 |

</details>

<a id="experience"></a>

### 🧠 经验管理

<details>
<summary>登记问题、追踪延期、复用经验 · 5 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **只登记问题**<br>`只在 TODO 追加本次失败及影响，读回即停，先不修。` | **写入** · 只追加并核实问题，保留原文 |
| **保留延期事项**<br>`在 TODO 把可延期的问题标为待排期，写明影响、恢复条件和谁来排期。` | **写入** · 问题保持未结，后续阶段由有权排期的人确认 |
| **更新进度**<br>`只整理 TODO，把下一步放在最前，保留未解决的问题。` | **写入** · 更新当前位置、差距和下一步 |
| **提炼经验**<br>`把这次排查的结论、原因和下次检查办法整理进 DEVLOG。` | **写入** · 合并同类经验，保留适用条件 |
| **复用经验**<br>`只读查阅 DEVLOG，改导入器时要补测哪些边界？` | **只读** · 列出适用的历史教训和建议检查 |

影响当前必验项的问题会阻止里程碑结束。即使决定以后再做，也要保留原问题和接收条件。

</details>

<a id="delivery"></a>

### ✅ 验收交付

<details>
<summary>核对证据、冻结快照、准备交付 · 4 个示例</summary>

| 任务与示例 | 结果与写入范围 |
| :--- | :--- |
| **判断能否验收**<br>`只读核对已有证据。对照退出条件，本阶段能结束吗？` | **只读** · 已满足条件、阻塞项和仍需人工确认的事项 |
| **冻结审查快照**<br>`为这次审查保存带日期的快照，注明版本、证据和未验证项。` | **写入** · 留存当时的结论，后续变更不改写这份快照 |
| **里程碑收尾**<br>`核对整体验收，通过后收尾本阶段，更新计划和进度。` | **写入** · 验收通过才关闭，保留未结问题与后续方向 |
| **准备交付**<br>`只读列出拟提交文件、变更摘要和建议提交信息，先不暂存。` | **只读** · 区分本轮改动、历史修改和本地材料 |

</details>

<a id="automatic"></a>

### 🔄 被动技能

技能仅按当前任务触发检查，不自行巡检。只读时只报告。与[首页](../README.zh-CN.md#automatic)顺序一致。2.3 会检查重跑或升级是否带回旧内容，`cleanup` 只给建议，不移动或删除。

<details>
<summary>展开 18 种触发条件与权限边界</summary>

| 触发条件和动作 | 权限与判断 |
| :--- | :--- |
| **开工检查**<br>开工前按入口读所需同版参考，再单独[核对进度和经验](../skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff) | 写入、接班或恢复须先读完两类有效记录。只查状态按需取证 |
| **临时材料与恢复**<br>写前核实[根级临时目录](../skills/swift-cycle/references/document-profiles.md#项目根临时目录)和 Git 忽略规则 | 只读不创建。路径冲突不覆盖，材料仍有使用者时原址保护 |
| **绑定与记录保护**<br>接入现有项目或发现缺档时查[记录来源](../skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检) | 保留原有规则。先恢复历史，获准后只补从未建立的记录 |
| **专业盲点检查**<br>检查需求、实现和测试共同依赖的假设 | 必要时查证，不能自行更改需求。见[音频样例](compatibility.md#m4-domain-acceptance) |
| **能力复用**<br>新增或重构前查[实现与调用方](../skills/swift-cycle/references/document-profiles.md#代码组织与能力复用) | 对照保留行为和已有测试，说明选择复用、扩展或新建的依据 |
| **方案与视觉表达**<br>取舍时展示对照，试操作时提供[可交互样例](../skills/swift-cycle/references/zh-CN.md#界面与交互) | 说明模拟范围，不能把预览当成已交付功能 |
| **影响分析**<br>改名、改行为或用途变化时查[直接影响](../skills/swift-cycle/references/lifecycle-and-closeout.md#incremental-check) | 改标题查入链，替换方案查旧调用方和生成流程。超出授权只报告 |
| **即时验证**<br>每个小改动后先跑最贴近风险的现有检查 | 区分工具缺失、跳过、失败和未覆盖 |
| **问题跟踪**<br>确认缺陷、约定检查失败或交付受阻时[先登记读回](../skills/swift-cycle/references/lifecycle-and-closeout.md#problem-recording-and-deferral) | 只读者只报告。由指定写入者登记，返修后复验原例与影响面 |
| **长期代码命名**<br>新增长期维护的模块和测试时查名称是否反映职责 | 保留有理由的迁移编号及已有固定路径 |
| **启动入口检查**<br>启动方式变化时从用户入口追到脚本和打包规则 | 复核真实调用者、身份检查和回退方式 |
| **完成条件核对**<br>逐项对照[退出条件](../skills/swift-cycle/references/lifecycle-and-closeout.md#完成判断)、版本和覆盖范围 | 缺必验不放行。人工确认、发布和验收核对分别处理 |
| **外部复查与工具协作 · v1.9.0**<br>外部系统明确发起复查时[对照上次结果](../skills/swift-cycle/references/governance-boundaries.md#version-impact) | 默认只读，缺基线要说明。调度、保存和通知由调用方处理 |
| **技术债检查**<br>含代码的里程碑结束时查[补丁与重复实现](../skills/swift-cycle/references/lifecycle-and-closeout.md#里程碑验收与技术债) | 无静态调用也要核对动态注册和外部入口，证据不足不删 |
| **文档同步**<br>行为或进度改变时沿直接引用查现行说明和待办 | 仅同步有变化的获准内容，历史快照保留原结论 |
| **经验沉淀**<br>出现可复用结论时记录适用条件和理由 | 未验证的想法只作候选，避免重复记录过程 |
| **持续推进**<br>按[交付范围](../skills/swift-cycle/references/development.md#scope)核实本层目标 | 达标即停，子任务交回上层。缺授权或恢复条件变化时暂停相关步骤 |
| **常驻规则与账本检查**<br>交接或方案替换时复核常驻指令和一次性审查 | 保留例外、未结事项、首败及恢复条件。停用流程不授权删除记录 |

</details>

<a id="handoff"></a>

### 🔄 交接到新聊天

确认当前加载了带[交接规则](../skills/swift-cycle/references/lifecycle-and-closeout.md#handoff)的 Swift Cycle。在已保存的本地项目聊天里，单独发送下面这行，不带反引号。

```text
$swift-cycle handoff
```

也可从技能菜单选择 Swift Cycle，再输入一个空格和 `handoff`，不要附加其他内容。如果宿主将技能名记录为链接，两端都须对照来源宿主的可信技能入口核实目标。核实不了就保留原聊天，先查派发记录。[版本限制](compatibility.md#handoff-menu)

这会授权创建一个同项目、同目录的接班聊天，默认沿用标题。接班核实来源和交接稿后，仅归档这次来源，保留历史。它再根据项目记录和原有权限继续。只想查看进度时用[只读接班](#project-setup)。

**2.3**　多根项目从主目录发起交接。两端对照原派发核实主机、项目 ID、主目录和全部根目录。仅顺序不同可继续，证据不全或目录变化则停止。附加目录不增加权限。

若宿主没有所需能力，使用脱敏交接稿手动接续。若已派发但没有明确结果，保留原聊天并核对首次收据，不要重发命令。归档结果不明时，核对原请求和宿主归档列表中的来源 ID，确认前暂停，不重复归档。明确被拒后停止交接，即使归档列表随后变化也不继续。工具转发、引用、附加参数及其他命令不会触发交接。

<a id="github-collaboration"></a>

### 🔗 GitHub 协作

默认在本地工作。[GitHub 协作](../skills/swift-cycle/references/lifecycle-and-closeout.md#github-collaboration)按需开启。使用第二个示例时请附上本仓任务链接。

> 对照本地计划检查交付结果，列出遗漏。不要连接 GitHub，不改文件。

助手只报告核对结果。项目没有 Git 仓库、没有 GitHub 账号也能这样用。

> 范围和验收以所附 Issue 为准。修复并复验，提交、推送分支并创建草稿 PR。保留 Issue，不提审，不合并。

PR 链接原任务，说明已通过和未验证的内容。已有计划承载任务时，直接链接原计划，不必另开 Issue。返修沿用原 PR，按最新提交复核。Milestone 用来归组，阶段完成仍要对照计划判断。

<a id="lint"></a>

### 🧪 Skill Lint 与回归测试

维护本仓库时，按[工具说明](../tools/README.md)准备依赖，在仓库根目录运行结构检查。使用技能的项目沿用自己的检查命令。

```console
python -I -B -X utf8 tools/check_repository.py
```

这条命令检查链接、模板、双语导航和 Git 策略。检查技能包格式时，追加 `--quick-validator` 并指定官方 `quick_validate.py` 路径。[回归测试](../tests/)单独运行，实际 Agent 行为需另行验证。

<a id="preview"></a>

### 🖼️ 输出预览

**测试通过了，这个阶段就能结束吗？** 一个日期归档项目的上次验收结果是 `Project acceptance OK`。下面是 v1.8.0 技能包在[只读接班实测](compatibility.md#m5-handoff-example)中对[开头问题](#first-task)的回答节选。

> **M2/W1 暂不能结束。**
>
> 现有测试全部选用了两种规则结果一致的年份，因此即使测试通过，也无法发现这个缺陷。

漏测的 2100 年就是一个反例。按 `model.py` 的算法，2 月有 29 天，公历只有 28 天。这是读代码得出的判断，本次没有运行程序或修改文件。

## 🧰 准备条件

- 在支持 Agent Skills 的工具里打开目标项目。只读了解现状时，有现成的说明和代码就可以开始。
- 选择 GitHub CLI 安装时，先运行 `gh skill install --help`，确认 GitHub CLI 支持[技能安装](https://cli.github.com/manual/gh_skill_install)。2.3 不需要 Python 或 npm 包依赖。使用[独立 API](#api-commands)、[严格核验](../skills/swift-cycle/references/verification.md)或 Windows 本机项目列表漏项时，需 Node.js 24 LTS 或兼容版本。后者只读核对本机登记，缺内置 SQLite 或无法核实时不创建聊天。

<a id="quick-start"></a>
<a id="快速开始"></a>
<a id="codex"></a>
<a id="claude-code"></a>
<a id="github-copilot"></a>

## 🚀 安装或接入

**首次安装只选一种方式。** 已有安装先看[更新与回退](compatibility.md#codex-installation-and-rollback)，保全旧版，核对干净副本后再切换。

**单个 Codex 项目**　在项目根目录运行，复制默认分支中的技能。`npx` 需要 Node.js 和 npm。安装器与技能的运行依赖分开。

```sh
npx skills add Solismuchengxue/skill_swift_cycle --skill swift-cycle --agent codex --copy
```

**固定到 v2.3.0**　在 Windows 的 PowerShell 7 中运行下方命令，安装到 Codex 用户目录。

```powershell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --dir "$env:USERPROFILE\.agents\skills" --pin v2.3.0
```

在所选范围检查 `.agents/skills/swift-cycle/` 是否有完整的 28 个文件。用 GitHub CLI 安装时另查 `gh skill list`。在新会话中[选择技能](https://learn.chatgpt.com/docs/build-skills)，先用 `$swift-cycle help` 核对命令，再做下方只读试用。

[核对安装证据与限制](compatibility.md#status)。只保留一个启用的入口。

<details>
<summary>📦 仅安装到当前项目、使用其他工具或手动接入</summary>

- **Codex 仅当前项目**　在项目根目录运行上面的命令，将 `--dir` 及其路径替换为 `--agent codex --scope project`。
- **[Claude Code](https://code.claude.com/docs/en/skills)**　安装后在对话中用 `/swift-cycle`。

```shell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --agent claude-code --scope user --pin v2.3.0
```

- **[GitHub Copilot CLI](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)**　在 CLI 中用 `/swift-cycle`。

```shell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --agent github-copilot --scope user --pin v2.3.0
```

- **手动接入**　选择明确的版本，按[手动安装说明](compatibility.md#manual-installation)复制完整的 `skills/swift-cycle/`。维护本仓库时按 [AGENTS.md](../AGENTS.md#swift-cycle)读取源码即可。

</details>

<a id="first-use"></a>
<a id="交付循环示例"></a>

## 🎬 第一次使用

1. 在目标项目里找到当前阶段的目标和最近一次验收记录。项目已有自己的进度表就沿用它。
2. 选中技能，发送[开头的只读接班问题](#first-task)。这一步无需初始化或绑定项目。
3. 对照[输出预览](#preview)检查回答。它应说明能否收尾、依据在哪里、还缺哪些验证。只有旧回执时，当前版本仍待核实。

想弄清剩余风险，可以追问“哪一个例子最能说明问题？先只读解释”。要实际运行检查或修复时，再说明授权范围。

<a id="help"></a>
<a id="仓库结构"></a>

## 🛠️ 日常使用与求助

### ❓ 常见问题

**换电脑或工作树后，为什么停在接班这一步？**

本地经验可能没随 Git 带过来。接班和可写工作开始前，Agent 先[单独核对进度和经验](../skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)，再看源码和差异。缺少历史时，先从获准来源找回，不能拿空文件顶替。

**会把所有模板都放进我的仓库吗？**

不会。按[文档职责](../skills/swift-cycle/references/document-profiles.md#文档职责与按需选择)选择，已有等价说明就继续用。BLUEPRINT 写项目方向，PRD 写已确认的行为和验收条件。

只想整理进度时，可以说“只整理 TODO，把下一步放在最前面，保留未解决的问题和延期安排”。

<details>
<summary>📚 查看 10 份核心模板和 2 份可选提纲</summary>

- **根目录**　[AGENTS 执行规则](../skills/swift-cycle/templates/AGENTS.md) · [DESIGN 概要设计](../skills/swift-cycle/templates/DESIGN.md) · [DEVLOG 经验](../skills/swift-cycle/templates/DEVLOG.md) · [README 使用说明](../skills/swift-cycle/templates/README.md) · [TODO 当前进度](../skills/swift-cycle/templates/TODO.md)
- **docs/**　[BLUEPRINT 蓝图](../skills/swift-cycle/templates/docs/BLUEPRINT.md) · [MANUAL 操作手册](../skills/swift-cycle/templates/docs/MANUAL.md) · [PRD 需求](../skills/swift-cycle/templates/docs/PRD.md) · [ROADMAP 路线图](../skills/swift-cycle/templates/docs/ROADMAP.md) · [SAD 架构](../skills/swift-cycle/templates/docs/SAD.md)
- **按主题或阶段**　[ADR 决策记录](../skills/swift-cycle/templates/docs/adr/ADR-NNN.md) · [里程碑计划](../skills/swift-cycle/templates/docs/milestones/M1_PLAN.md)

v1.8.0 收录了[修订后的模板](compatibility.md#template-examples-2026-12-15)。双花括号内是写作提示，可以整句改写。只有一条结论时，用短句就够了。

</details>

新建或整体重整 DESIGN 时需要 UML 结构图。[新架构图](../skills/swift-cycle/references/zh-CN.md#工程图)默认用可编辑 SVG，已有 Figma 原稿继续保留，流程与时序优先 Mermaid。

**修改过程中发现问题怎么办？**

有写入权限时，先[记录已确认的问题](../skills/swift-cycle/references/lifecycle-and-closeout.md#problem-recording-and-deferral)并读回，再返修、复验。影响当前验收的问题会阻止阶段结束。允许延期的事项继续留在 TODO，写清影响和恢复条件。

如需反馈，请在 [GitHub Issues](https://github.com/Solismuchengxue/skill_swift_cycle/issues) 提供使用工具、技能版本、复现步骤和脱敏后的错误信息。

<a id="roadmap"></a>

### 🗺️ 开发路线

| 想了解什么 | 查看哪里 |
| --- | --- |
| 安装命令提供的功能 | [2.3](compatibility.md#status) 有 18 条主动命令，含交接、开发、审查及默认关闭的独立 API。使用前核对实际加载的包。 |
| 能否用命令交接 | [M11](milestones/M11_PLAN.md) 已在[一台维护机](compatibility.md#sc11-03)实测纯文本交接。菜单形式见 [M14 安装及实测记录](compatibility.md#handoff-menu)。先确认实际加载的包包含[交接命令](#handoff)。v1.9.0 不含此命令。 |
| 任务何时继续、何时停止 | [M12](milestones/M12_PLAN.md) 验证了同一回合连续执行到达标，以及用户接管后只复验受阻项。跨回合自动唤醒未验证。 |
| 是否必须使用 GitHub | [M13](milestones/M13_PLAN.md) 的[可选协作](#github-collaboration)已合入源码，默认仍可本地工作。v1.9.0 不含这套指引。 |
| 哪些改进尚在评估 | 已在一台维护机上实测[两种交接方式](compatibility.md#handoff-menu)。[M14 调整](milestones/M14_PLAN.md#current-candidates)对真实项目维护成本的影响仍待验证。使用前核对项目实际加载的版本。 |
| 只问进度需要读完整项目吗 | [M15 本仓试点](milestones/M15_PLAN.md)只核对当前进度和直接证据。转为修改、接班或恢复时重新独立读完两类记录。同一工作包内仅复用能核实未变化的完整检查，写后仍要读回。见[本仓实测范围](milestones/M15_PLAN.md#w9-second)。 |
| 为什么报告写着通过，接手时还要核对？ | [M15 源码版](milestones/M15_PLAN.md#usage-candidates)会补读长记录中被截掉的限制，核对旧待办还有哪些有效。例如本机复算已通过，脚本却没随项目交付，就保留接收方复核的缺口。 |
| 每次都要验包吗？ | 安装方在安装和更新时验包。日常核对[绑定来源](../skills/swift-cycle/references/adoption-and-routing.md#agents-持久绑定合同)。新聊天、新包、只读转写、接班、恢复或更新后重读入口。用工具时，缓存命中也要把连续全文返回给模型。仅同包已读完且核实未变才复用。固定版本不符或来源冲突时暂停。 |
| 取消的验收怎么写？ | [进度首段](../skills/swift-cycle/templates/TODO.md)先给结果、未验范围和下一步。例如“G 已交付。异机验收已取消，该环境仍未验证。下一步核对导出文件。”旧证据留在原处。 |

[完整路线图](ROADMAP.md) · [当前进度](../TODO.md) · [技能入口](../skills/swift-cycle/SKILL.md) · [工程规约](engineering_standard.md)

**[v1.9.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.9.0) · [升级评估](milestones/M8_PLAN.md)与[外部复查](milestones/M9_PLAN.md)**

从[项目体检](#health)选择升级影响。确认需要修改后，可追加「只修刚才确认的 DESIGN.md 导读缺口，运行已有检查并复查」。

本仓试点由外部定时器运行[仓库检查器](../tools/README.md)，维护者登记和修正问题。试点已撤销，未验证定时自动加载技能或发送通知。

<details>
<summary>早期版本与维护工具的验收记录</summary>

**[v1.8.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.8.0) · 项目体检与持续治理**<br>
[M4](milestones/M4_PLAN.md) 增加只读体检、日常增量检查和限定范围的授权修正。查看[验收样例](milestones/M4_PLAN.md#w1-验收基线)和[跨领域实测](compatibility.md#m4-domain-acceptance)。

**仓库校验与技能复验 · v1.8.0**<br>
[M5](milestones/M5_PLAN.md) 对照了[三个版本](compatibility.md#m5-w1-baselines)、[GPT‑6.3 Astra 的原生表现](compatibility.md#m5-native-scope)和[五组运行结果](compatibility.md#m5-rule-comparison)，据此[保留完整技能](compatibility.md#m5-rule-decisions)。v1.8.0 技能包在[本地复验](compatibility.md#m5-evidence-review)中两轮各通过 96 个场景。[仓库工具](../tools/README.md)可以比较未结待办、从原始回执生成运行证据、检查新建中文 TODO 的栏目。[写入前检查](compatibility.md#m5-prewrite)须由写入方接入，安装技能不会自动启用。[现有项目如何判断是否升级](milestones/M5_PLAN.md#w6)。

**[v1.7.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.7.0) · 此前里程碑**<br>
[M1 架构图](milestones/M1_PLAN.md)、[M2 接班与授权](milestones/M2_PLAN.md)、[M3 精简日常维护](milestones/M3_PLAN.md)。查看[发布前复验](compatibility.md#candidate-record-recheck)。

**仓库隔离验证**<br>
[M6](milestones/M6_PLAN.md) 按[项目实际影响](../tools/README.md#project-version-impact)决定是否迁移；维护者可[复用本地链接检查](../tools/README.md#project-link-check)。[M7](milestones/M7_PLAN.md) 在不同类型的隔离项目中验证按次触发的只读检查及回归。不调度，也不随技能安装。

**已完成 · [M10 工程质量自动化](milestones/M10_PLAN.md)**<br>
[PR #2](https://github.com/Solismuchengxue/skill_swift_cycle/pull/2) 已合并，校验工具放在 `tools/`，回归测试放在 `tests/`。[Skill Lint](#lint) 可在本地运行。项目检查沿用各项目已有工具。PR 工作流检查仓库结构并运行回归测试，官方格式校验在本机执行。

</details>

<a id="兼容性与边界"></a>
<a id="许可证"></a>

## 📄 限制与许可

- 仅处理获准的单个项目。采用技能不授权提交、推送、发布、部署、安装、付费、访问凭据或删除文件。临时材料集中在根级 `tmp/`，清理前仍须确认用途和权限。
- [v2.2.0 双机复验](compatibility.md#codex-user-installation-verification-v2-2-0)覆盖两台 Windows 主机的备份、更新、原生发现与显式加载。桌面菜单点选、Claude Code 与 Copilot CLI 安装仍未验证。见[兼容性与证据](compatibility.md#status)。
- [MIT License](../LICENSE)
