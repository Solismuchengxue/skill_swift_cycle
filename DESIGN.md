# Swift Cycle 概要设计

> 功能图和命令对应 Swift Cycle 2.3。[项目体检](docs/milestones/M4_PLAN.md)支持只读核对与授权修正。日常修改按影响范围[加载参考](skills/swift-cycle/SKILL.md#按需加载)，简单查询和简短进展无需额外读取交付参考。各版本的验证范围见[兼容记录](docs/compatibility.md#status)。
> 最近更新：2026-12-30
> 需求依据：[已确认工程规约](docs/engineering_standard.md)；项目意图复用[中文用户入口](README.zh-CN.md#features)，英文入口同步表达。

<a id="swift-cycle-design"></a>
<a id="status"></a>
<a id="goals"></a>
<a id="swift-cycle-设计"></a>
<a id="状态"></a>
<a id="目标"></a>

## 设计概要

**设计目标：**用一个可移植的Agent Skill，支撑单项目的采用、需求调整、有限工作包、验证、文档同步和经验沉淀。小任务保持简短，复杂事实才增加独立说明。

**安装包**　入口定义授权和结束点。九份按需参考、十二份可选模板及宿主元数据辅助使用。Node.js 模块仅在需要固定证据、核对 Windows 登记或执行明确批准的独立请求时使用。无后台服务。

**设计范围：**单项目工程循环、意图与确认需求分离、逐包收敛、语言与图示交付、按需工具衔接，以及源码/安装/运行证据边界。不负责组织路由、容量管理、独立验收、Registry 或跨项目运行授权。

<a id="cycle-2"></a>

### 单入口与职责

[2.0 需求](docs/engineering_standard.md#cycle-2)按职责集成。入口只识别任务、范围、只读限制与停止点。按需加载参考。项目 AGENTS、已有验收工具和两类记录继续有效，外部意见无权修改它们。

| 判断 | 谁执行 | 输出与停止条件 |
| --- | --- | --- |
| 做到哪里 | 负责人按单包、里程碑或总目标判定 | 复用计划和 TODO。范围内继续，用户叫停或缺少授权时停止相关动作 |
| 谁能并行 | 宿主根据实际权限派发 | 分开写入范围和验证角色，必要时用 Git 工作树。无法隔离则串行，不能省必需独测 |
| 证据是否仍适用 | 先用项目检查，需要固定对象时调用 Node.js | 对明确输入复算摘要。返回缺项、失败或可复核的结果，负责人判断语义和签收条件 |
| 是否外发 | 负责人确认授权，独立请求由 Node.js 发出 | 接受限定材料与预算。发送前预留，未决阻止重发，回执仅作证据 |
| 如何恢复 | 负责人重核当前工作区和原任务 | 只恢复未完成部分。核对首败、受影响范围与未决请求，不重建任务数据库 |

例如，同一阶段可由两人分别改前端与文档，负责人集成后固定交付物。若上游接口再变，原验证者须重测相关页面。只改 TODO 且它不是交付物或输入时，沿用同版证据。缺设备读数时，代码审查通过仍不满足设备验收。

[v2.2.0 安装核对](docs/compatibility.md#codex-user-installation-verification-v2-2-0)分列备份、版本、发现和实际加载。[v2.1.0](docs/compatibility.md#codex-user-installation-verification-v2-1-0) 保留当时的核对结果。[v2.0.0 双机安装验收](docs/compatibility.md#codex-user-installation-verification-2026-12-29)覆盖固定发布包、旧入口退役、原生发现与真实回合显式加载。[v1.9.0](docs/compatibility.md#codex-user-installation-verification-2026-12-20) 保留历史依据。桌面菜单点选单独跟踪。

<a id="cycle-21"></a>

### 精简后的职责

按[2.1 需求](docs/engineering_standard.md#cycle-21)，入口负责识别权限和开工顺序，开发参考按授权范围选择结束点，生命周期统一逐项验收与记录。体检、专项审查、清理建议和验收共用取证方法，各自限定对象。项目规则决定是否逐包自动验收，当前任务开关单独控制独立请求。

日常包只加载必要规则。跨机恢复、交付复算与里程碑技术债等场景按触发条件选读。沿用现有校验器和回归，避免增加运行时配置或任务状态库。

[v1.8.0 的技能包](docs/compatibility.md#fixed-version-delivery)在隔离 Codex 项目中完成[两轮整包验收](docs/compatibility.md#m5-evidence-review)，每轮 96 个场景。此前的[十个本地场景](docs/compatibility.md#candidate-record-recheck)与[双机用户级安装和显式加载](docs/compatibility.md#codex-user-installation-verification-2026-12-14)对应 [v1.7.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.7.0)，[项目级跨机验收](docs/compatibility.md#cross-host-joint-acceptance-2026-12-09)对应 v1.6.0。各阶段成果见[路线图](docs/ROADMAP.md)。

此前的模板与参考以 25a9c0d 合入 main，本仓库文档自用以 3784966 交付。此基线通过新 Agent 的三个有界场景，发布固定 v1.5.0，并在当轮将本机 Skill 更新到同一固定包。v1.4.0 和 2026-10-19 的本地安装记录留作历史依据。见 [v1.5.0 交付记录](docs/compatibility.md#release-v1-5-0-and-local-installation-2026-10-28)。

## 整体结构与模块职责

<a id="capability-map"></a>

### 功能模块图

![Swift Cycle 2.3 项目循环与返修、交接路径](docs/images/swift_cycle_capabilities.svg)

[中文原图](docs/images/swift_cycle_capabilities.svg) · [English diagram](docs/images/swift_cycle_capabilities_en.svg) · [产品路线图](docs/ROADMAP.md#阶段结果与退出条件)

顺时针看实线，项目从接入、规划设计进入实施和验收。验收未通过时沿橙色箭头返回实施，复验后再更新文档。虚线表示两条可选路径，继续下一轮，或由用户单独发起交接。图标下方是各阶段的动作与检查示例，完整的[主动技能](README.zh-CN.md#active)和[被动检查](README.zh-CN.md#automatic)见首页。交接与持续推进都遵守[开工顺序](skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)。

[仓库校验](tools/README.md)由维护者运行。改动命令、检查名称或版本范围时，同步两份首页和两张原生 SVG，另行目检权限说明、交接条件与窄屏渲染。

- **项目工程管理**是当前能力。接入与接班、需求与设计、实施与验收、文档与经验围绕一个项目展开。执行每个工作包时，维护者核对直接影响并同步相关说明。
- **项目持续治理**面向使用技能的单个项目。[M4](docs/milestones/M4_PLAN.md)在[日常增量检查](skills/swift-cycle/references/lifecycle-and-closeout.md#incremental-check)和[只读体检](skills/swift-cycle/references/governance-boundaries.md#project-health)中共用事实依据。[授权修正](skills/swift-cycle/references/governance-boundaries.md#bounded-alignment)先核对现场与权限，再复验变化及剩余项。[M6](docs/milestones/M6_PLAN.md) 核对项目版本约定、使用接口与实际影响；维护仓的[局部链接检查](tools/README.md#project-link-check)把重复断链变成可重跑门槛。反复出现的缺陷优先沿用该项目已有的工具和测试验证，保留项目例外。
- **GitHub 协作**　[可选流程](skills/swift-cycle/references/lifecycle-and-closeout.md#github-collaboration)复用本地记录。按项目约定选定一份任务正文，TODO 定位进度，PR 关联验证与差异，Milestone 聚合事项。宿主提供远端读写能力，技能不保存凭据、不引入后台同步或第二套账本。
- **任务交接**　[交接专用命令](skills/swift-cycle/references/lifecycle-and-closeout.md#handoff)有纯文本与技能菜单两种写法。两端核对同一回合原始用户消息，菜单目标须匹配宿主独立确认的技能入口。两种写法共用派发记录。按原派发核对同机项目 ID、宿主主目录、实际工作目录和完整根集合。Windows 核验器可补查单根或交叉检查多根，拒绝重复字段、字符串包装、身份冲突与重复目录。它没有聊天操作权限。普通进度恢复不触发交接。对账时分别核实操作回执和当前归档状态，记录缺失不触发重试。
- **技能自身管理**面向 Swift Cycle 源码仓库。[M5 计划](docs/milestones/M5_PLAN.md)区分仓库校验和用户安装包。[仓库工具](tools/README.md)检查栏目、链接、双语任务和模板引用。两份首页各自核对主动和被动列表，每份手册按折叠标题核对表格行数，再逐行比较双语结构。回归测试核对首页被动技能名称与手册的对应关系。按需[比较未结事项](tools/README.md#review-evidence)，改写或减少时核对销项依据。[写入前检查](tools/README.md#before-write)从可信回执生成证据，按工程规约核对新建 TODO 草稿。工具只读，授权写入与读回由调用方负责。[五组对照](docs/compatibility.md#m5-rule-comparison)后，[W5](docs/compatibility.md#m5-rule-decisions) 保留完整技能包，精简本仓的重复核对步骤。[W6 评估](docs/milestones/M5_PLAN.md#w6)用真实事件核对读写顺序、历史恢复和授权，再对照答复与落盘内容。工具留在维护仓库，保留项目的授权边界。

[技能入口](skills/swift-cycle/SKILL.md#目标与边界)提醒模型留意用户与项目共同忽略的前提，必要时联网查证。疑点沿用现有需求确认与问题处理流程，无需专用模板。见[跨领域实测](docs/compatibility.md#m4-domain-acceptance)。

使用技能时，可以主动请求“项目体检”或“全面对齐”。未明确修改范围时先列差异和影响。是否升级技能、发布版本、切换安装或迁移项目分别决定。

[M7](docs/milestones/M7_PLAN.md) 在多类本地隔离项目中检验外部按次触发、同事件重放与故障隔离。M7 未验证调度。技能仍处理单个项目。

[迁移回归](tests/test_project_migration.py)和[只读触发回归](tests/test_readonly_trigger.py)先各自验证执行根，再由[测试助手](tests/workspace.py)管理本次新建目录。保留异常现场，正常收尾时按[样例保留约定](tools/README.md#project-link-check)复核身份与回收结果。两项维护工具不负责回收。下方 UML 只展示当前技能包的实际组成。

[M8](docs/milestones/M8_PLAN.md) 由技能解释单项目请求，复用项目检查。[M9](docs/milestones/M9_PLAN.md) 使用本地限时调度器调用仓库检查器，已验证只读检查与授权写入分离，试点已撤销。

### UML 结构图

![Swift Cycle 2.0 组件结构与外部依赖](docs/images/swift_cycle_architecture.svg)

[2.0 原生 SVG 图源](docs/images/swift_cycle_architecture.svg) · 旧版组件图保留 [Figma 原稿](https://www.figma.com/design/pnJ9uf3FwITsv4ElFYMwTN?node-id=3-2)、[SVG 导出](docs/images/swift_cycle_components.svg)和 [PNG 预览](docs/images/swift_cycle_components.png)。

虚线从使用方指向依赖项。技能入口按需指引宿主运行模块。各模块共用 [strict-json.mjs](skills/swift-cycle/scripts/strict-json.mjs) 严格解析输入。宿主、目标项目和独立 API 服务位于包外。

### 模块职责

| 组成 | 负责什么 | 依赖与实现位置 |
| --- | --- | --- |
| 规范入口 | 明确调用边界、采用检测、最小路由、有限工作包和验证原则 | [SKILL.md](skills/swift-cycle/SKILL.md)，按需链接参考 |
| 条件参考 | 分别维护采用、文档职责、治理、[实施分工与审查](skills/swift-cycle/references/development.md)、同步收口、可选工具及表达细则 | [references/](skills/swift-cycle/references/)；完整规则各有唯一位置 |
| 可选模板 | 十份核心模板与 MANUAL、ADR 两份可选提纲，按[文档职责](skills/swift-cycle/references/document-profiles.md#文档职责与按需选择)选用 | [templates/](skills/swift-cycle/templates/) 提供可改写的 Markdown。双花括号和注释提示要回答的问题，无需模板引擎。见[试填与验证范围](docs/compatibility.md#template-examples-2026-12-15) |
| 宿主元数据 | Codex 显示信息、默认提示词及关闭系统层隐式调用 | [agents/openai.yaml](skills/swift-cycle/agents/openai.yaml) |
| 按需核验 | 分别核对[交付候选](skills/swift-cycle/references/verification.md)和[Windows 登记](skills/swift-cycle/references/lifecycle-and-closeout.md#handoff) | Node.js 原生 ESM，文件摘要和判据分开绑定，共用严格 JSON 解析。登记工具用 `node:sqlite` 仅查既有本地 ID，无法确认就停止相关交接 |
| 独立 API | [检查配置和用量](skills/swift-cycle/references/api.md)，逐请求审核材料、预算和匿名管道凭据 | [请求模块](skills/swift-cycle/scripts/api.mjs)共用配置与预览的限制，调用前复核同版候选。[费用模块](skills/swift-cycle/scripts/api-usage.mjs)在项目外预留额度、核对回执。新请求和历史预留分别验证协议、推理及服务档位，未决拒绝续发 |
| 维护仓库 | 用户入口、概要设计、工程规约、兼容证据和本地行动 | 本页、双语 README、[AGENTS](AGENTS.md)及 docs/；不全量装入 Skill |

新增能力、职责/依赖变化或重构时，先有界检索已有实现、调用者与测试，说明复用/扩展/新建理由；重构用相关回归保留行为。导航只维护受影响能力，不建第二份能力台账。

<a id="system-shape"></a>
<a id="language-strategy"></a>
<a id="系统形态"></a>
<a id="语言策略"></a>

## 核心功能与实现概览

| 功能 | 已确认要求 | 实现方式与入口 |
| --- | --- | --- |
| 持续采用 | 仅在用户明确批准持续采用后建立项目绑定 | 在项目 AGENTS 按职责原位合并，逐项回查约束，重复采用无变化时不改写。单次调用、初始化或一次性接管均不新增绑定或开启自动维护。见[采用与路由](skills/swift-cycle/references/adoption-and-routing.md) |
| 意图与需求分开 | BLUEPRINT 构想不自动成为实施承诺 | 复用完整现有意图来源，确认行为归 PRD 或等价依据；新项目默认 docs/BLUEPRINT.md |
| 初始化与本地记录 | 正式初始化须有效交付根级 TODO/DEVLOG，既有项目按策略维护 | 初始化或自动维护时只补确认从未建立的缺项，保留有效记录，按需原位修复。见[本地记录预检](skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检) |
| 临时材料集中 | 可写任务必须有根级 tmp/；只读不创建 | Git 精确忽略 /tmp/，可控输出仅按工具/子进程重定向；保留已有内容，不改全局环境或授予清理权限 |
| 项目进度与经验 | 当前阶段、未解决问题和适用经验在候选首次读取前可定位 | [开工与接班](skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)先独立读完两类记录，覆盖正文限制。进度变化时[核对同一事项](skills/swift-cycle/references/lifecycle-and-closeout.md#problem-recording-and-deferral)的现行结论与剩余条件 |
| 项目体检与持续治理 | 选择日常或全面检查范围，复核已授权修正及剩余问题 | [技能入口](skills/swift-cycle/SKILL.md#按需加载)选择范围，[治理参考](skills/swift-cycle/references/governance-boundaries.md#project-health)按事实归类。复用现有来源，不新增扫描服务、台账或模板。见 [M4 验收](docs/milestones/M4_PLAN.md#w1-验收基线) |
| 每包收敛 | 结果、验证和说明同时完成 | [按变化同步](skills/swift-cycle/references/lifecycle-and-closeout.md#每包同步与轻巡)，保留首败、复验与延期责任。用途变化沿直接影响查使用者和生成流程，按[退役条件](skills/swift-cycle/references/lifecycle-and-closeout.md#审查交付与退役)判断仍需保留的能力。见[规则回归](tests/test_check_repository.py) |
| 语言与展示 | 会话语言和文件语言分别解析 | 文件优先用户明确要求，再用既有主语言或项目语言，保留精确技术标识。[README](skills/swift-cycle/references/document-profiles.md#readme-展示) 用 Emoji 导航，直达功能、预览和路线。其他模板不继承此风格 |
| 调用速查 | [中文手册](docs/MANUAL.zh-CN.md#active)与[英文手册](docs/MANUAL.md#active)按九类任务展示请求、结果和写入影响 | [被动技能](docs/MANUAL.zh-CN.md#automatic)说明触发条件和权限边界 |
| 图示与工具 | [聊天演示](skills/swift-cycle/references/zh-CN.md#界面与交互)按需复用宿主能力，不替代实测或正式图稿 | 工程文档的新架构图默认原生 SVG，已有 Figma 原稿与导出配套维护。流程、时序及状态图优先 Mermaid，详见[工程图](skills/swift-cycle/references/zh-CN.md#工程图) |

### 工程循环

```mermaid
flowchart LR
    Adopt[明确采用] --> Binding[AGENTS 持久绑定]
    Binding --> Request[普通项目请求]
    Request --> Inspect[检查真实状态]
    Inspect --> Route[识别阶段与最小适用档位]
    Route --> Change[实施并同步]
    Change --> Verify[适度验证]
    Verify --> Close[继续或收口里程碑]
    Close --> Result[结果或明确阻塞]
```

阶段判断只在后台进行，不增加模式菜单、子命令或固定状态 Schema。目标与授权不变时继续普通可逆步骤；新实质授权、目标/架构变化、唯一依据不明、证据冲突或无法安全恢复时停止并请求决定。

复杂阶段才使用 docs/milestones/M{N}_PLAN.md，一阶段一份现行正式计划，TODO 摘要链接；阶段是否完成需另核总体退出条件。可选 Superpowers 衔接保留解析边界，不由辅助器测试推导完整插件兼容。



## 接口与数据概览

本包不提供常驻服务或任务数据库。宿主读取规范目录，按需调用 Node.js 模块。独立请求由可信父进程按[调用约定](skills/swift-cycle/references/api.md)发起。

| 交互 | 输入 → 输出 | 归属与边界 |
| --- | --- | --- |
| 宿主加载 | 明确 Skill 选择/项目绑定 → 规范入口及条件参考 | 预填提示和绑定指引提前说明首次读取顺序。写入范围由用户授权与项目约定决定。Codex 保持 allow_implicit_invocation=false |
| 项目维护 | 用户目标、既有文件与真实状态 → 最小修改、验证和相应说明 | 权限来自当前任务，不来自模板、TODO 或 Skill 本身 |
| 模板采用 | 已确认职责与文件语言 → 真实项目内容 | 不保留教学占位，不复制已有完整等价正文 |
| 安装器 | 固定来源或本地源码 → 独立安装副本及来源元数据 | 元数据属于部署状态，不能写回规范源码 |
| 实施与审查 | 目标或比较对象 → 包、阶段或总体验收，以及剩余缺口 | [执行路径](skills/swift-cycle/references/development.md)复用宿主会话、现有检查和原计划。只在必需角色就绪后执行同版独测 |
| 可选程序 | [核验输入](skills/swift-cycle/references/verification.md) → 有范围的证据结果，或明确批准的材料 → [外部意见和用量](skills/swift-cycle/references/api.md) | Windows 登记仅在宿主漏项时只读。独立通道默认关闭，不接管会话、验收或密钥存储 |
| 证据交付 | 直接观察与相关检查 → 有边界的结论/必要摘要 | 审查快照交付后冻结，各层证据独立。[完成判断](skills/swift-cycle/references/lifecycle-and-closeout.md#完成判断)区分本机可查、独立检出复核与异机恢复 |

规范包与根级 TODO.md 纳入本仓库版本管理。TODO 共享当前进度、问题和后续安排，DEVLOG.md 与 tmp/ 保留在本地。新 Git 项目采用这一默认策略，既有项目沿用已确认的记录和 Git 策略。长期事实写回对应共享正文，换工作树或跨机接班还需核对本地经验和未提交进度。历史缺失时先恢复并独立读回，来源不明时暂停相关工作。

<a id="structure"></a>
<a id="目录结构"></a>

## 代码与目录组织

```text
skill_swift_cycle/
├── .github/workflows/checks.yml       # PR 结构、空白与回归检查
├── AGENTS.md                         # 本仓库执行规则与源码自用绑定
├── DESIGN.md                         # 概要设计、UML 与详细文档导读
├── DEVLOG.md                         # 本地维护经验；忽略
├── LICENSE                           # MIT 许可证
├── README.md                         # 英文用户入口
├── README.zh-CN.md                   # 简体中文用户入口及既有项目意图
├── TODO.md                           # 受版本管理的共享进度、问题与后续
├── docs/
│   ├── compatibility.md              # 分日期、层次的兼容与交付证据
│   ├── engineering_standard.md       # 已确认源码规范与模板栏目依据
│   ├── MANUAL.md                     # 英文使用手册与调用速查
│   ├── MANUAL.zh-CN.md               # 中文使用手册与调用速查
│   ├── ROADMAP.md                    # 里程碑结果、依赖与退出条件
│   ├── images/
│   │   ├── brand/                   # 主标、紧凑图标和单色标志，light 用于浅底，dark 用于深底
│   │   ├── swift_cycle_architecture.svg # 2.0 UML 组件图，原生 SVG
│   │   ├── swift_cycle_components.png # 旧版组件图预览
│   │   ├── swift_cycle_components.svg # Figma 组件图导出
│   │   ├── swift_cycle_capabilities.svg # 中文功能模块图，原生 SVG
│   │   └── swift_cycle_capabilities_en.svg # 英文功能模块图，原生 SVG
│   └── milestones/
│       ├── M1_PLAN.md                # 架构图绘制与工具选型计划
│       ├── M2_PLAN.md                # Codex 原生能力适配计划
│       ├── M3_PLAN.md                # 工程循环轻量化计划
│       ├── M4_PLAN.md                # 项目体检与持续治理计划
│       ├── M5_PLAN.md                # 技能自检与升级计划
│       ├── M6_PLAN.md                # 判断版本影响
│       ├── M7_PLAN.md                # 外部按次检查
│       ├── M8_PLAN.md                # 真实维护任务接入
│       ├── M9_PLAN.md                # 定期检查与问题复查
│       ├── M10_PLAN.md               # 工程质量自动化与首次 PR 演练
│       ├── M11_PLAN.md               # 交接命令与任务连续性
│       ├── M12_PLAN.md               # 持续推进与人工接管
│       ├── M13_PLAN.md               # GitHub 可选协作与授权边界
│       ├── M14_PLAN.md               # 七轮复盘、源码调整与效果验证范围
│       ├── M15_PLAN.md               # 本仓读取范围、行为保护和用量对照
│       ├── M16_PLAN.md               # 增量治理和本仓防退化试点
│       ├── M17_PLAN.md               # 跨项目历史回放和适用条件
│       ├── M18_PLAN.md               # 聊天命令与被动触发边界
│       ├── M19_PLAN.md               # 按需加载与精简绑定
│       ├── M20_PLAN.md               # 技能加载与上下文效率
│       ├── M21_PLAN.md               # 首次使用验收
│       ├── M22_PLAN.md               # 单仓合并、行为保留与退役前置
│       ├── M23_PLAN.md               # 实施范围、停止点与原生协作
│       ├── M24_PLAN.md               # 同版核验、返修与交接后备
│       ├── M25_PLAN.md               # 独立请求与费用边界
│       ├── M26_PLAN.md               # 联合验收、双机切换与恢复
│       ├── M27_PLAN.md               # 统一权限、开工和停止条件
│       ├── M28_PLAN.md               # 基础读取与专项触发
│       ├── M29_PLAN.md               # 程序复用与同题验证
│       └── M30_PLAN.md               # 工作流与历史待办验收
├── skills/
│   └── swift-cycle/                  # 唯一规范安装包
│       ├── SKILL.md                  # 简短共享入口
│       ├── agents/openai.yaml        # Codex 元数据与明确调用策略
│       ├── references/
│       │   ├── adoption-and-routing.md # 采用与后台路由
│       │   ├── api.md                # 请求与费用边界
│       │   ├── development.md        # 实施范围、原生协作与重点审查
│       │   ├── document-profiles.md  # 职责、模板、命名、复用与回收
│       │   ├── governance-boundaries.md # 治理与独立证据
│       │   ├── lifecycle-and-closeout.md # 同步、GitHub 协作、收口与退役
│       │   ├── superpowers-bridge.md # 可选工具衔接
│       │   ├── verification.md       # 候选与复验收据
│       │   └── zh-CN.md             # 表达、图示与用户交付
│       ├── scripts/                  # 按需调用 Node.js 内置模块
│       │   ├── api.mjs               # 受控请求与逐项意见
│       │   ├── api-usage.mjs         # 预留、去重、用量与估算
│       │   ├── strict-json.mjs        # 验证 JSON 并拒绝重复字段
│       │   ├── verify-local-project.mjs # Windows 项目登记后备
│       │   └── verify.mjs             # 候选、判据、观察和返修
│       └── templates/               # 按真实职责采用的十二份模板
│           ├── AGENTS.md / DESIGN.md / DEVLOG.md / README.md / TODO.md
│           └── docs/
│               ├── BLUEPRINT.md / MANUAL.md / PRD.md / ROADMAP.md / SAD.md
│               ├── adr/ADR-NNN.md   # 独立决策候选提纲
│               └── milestones/M1_PLAN.md # 稳定编号实施计划
├── tests/                            # 源码维护工具的回归测试
│   ├── __init__.py                   # 支持从仓库根发现测试
│   ├── test_check_repository.py      # 在内存中验证正反例
│   ├── test_handoff.py               # 交接消息与身份边界
│   ├── test_project_migration.py     # 迁移、恢复和重放回归
│   ├── test_readonly_trigger.py      # 事件权限与失败隔离回归
│   ├── api.test.mjs                   # 离线双协议、异常与跨进程预算
│   ├── handoff.test.mjs               # 登记与命令行隔离测试
│   ├── verify.test.mjs                # 证据与首败反例
│   ├── workspace.py                   # Python 隔离样例的保留与回收
│   └── workspace.mjs                  # 核对并收回本次 Node 测试自建目录
├── tmp/                              # 可写任务临时工作区，Git 忽略
└── tools/                            # 仅供源码维护
    ├── check_repository.py           # 检查源码、包清单、记录差异及草稿
    ├── project_migration.py          # 隔离迁移与单项目链接核对
    ├── readonly_trigger.py           # 按次事件的只读语法检查
    └── README.md                     # 命令、前提和证据边界
```

代码树展示主要实际路径，其中正式编号计划、维护工具、测试及安装脚本完整列出，便于定位复验入口。合并行仅为排版，不改变实体布局。新普通 docs 路径使用小写 snake_case，固定专业文档名和稳定 M 编号计划按规约保留例外；已有完整等价来源不自动改名。

规范入口只链接条件参考；文档职责与格式的唯一规则在 document-profiles，同步时机在 lifecycle-and-closeout，图示操作在 zh-CN。查找能力时沿入口 → 对应参考 → 模板/既有证据定位，不按文件数量扩树。

<a id="document-profiles"></a>
<a id="key-boundaries"></a>
<a id="compatibility-strategy"></a>
<a id="关键边界"></a>
<a id="兼容性策略"></a>

## 交付与运行形态

| 对象 | 当前形态 |
| --- | --- |
| 可安装产物 | `skills/swift-cycle/`，仅安装一个入口。基础治理无需运行脚本，按需程序使用 Node.js 24 LTS 或兼容版本，无 npm 运行依赖 |
| 执行位置 | 支持 Agent Skills 的宿主；具体安装路径和调用方式见兼容说明 |
| 安装副本 | 独立真实目录；固定 Release、本地路径及源码 HEAD 各自保留身份，不由源码编辑自动更新 |
| 外部工具 | 原生 SVG 可直接嵌入。维护 Figma 原稿或协作时核对权限。Superpowers 为可选衔接 |
| 仓库材料 | 双语入口、设计、规约、图示、历史证据和 [Python 校验工具](tools/README.md)留在仓库，不随技能安装 |
| [PR 工作流](tools/README.md#pr-checks) | 只读检出合并预览，按[维护要求](docs/engineering_standard.md#m30)核对第一父提交、结构和离线回归。组件运行时与项目测试版本分别管理 |

### 文档档位

| 档位 | 增加什么 | 使用条件 |
| --- | --- | --- |
| minimal | 项目意图、核心入口与最短有效执行视图 | 小项目与有界修改默认使用 |
| standard | 独立维护的详细架构、ROADMAP 与决策 | 确有长期事实，不由跨会话或多提交触发 |
| runtime_integration | 操作、合同、安全、存储、集成和身份层 | 当前任务真实涉及多个相关层次 |

按实际需要选择文档。本仓库复用既有 README 和工程规约承载意图与需求，[路线图](docs/ROADMAP.md)说明跨阶段依赖。只为已展开的里程碑维护一份编号计划。

### 职责与授权边界

| 事项 | Swift Cycle 负责 | 范围之外 |
| --- | --- | --- |
| 项目循环 | 采用、路由、工作包、实施、同步、验证和经验 | 跨项目统筹、容量、模型分配、外部队列 |
| 项目意图 | 受跟踪 BLUEPRINT 或映射等价来源及重大变化更新 | 代替用户决定、运行态、Registry 或验收 |
| 文档 | 唯一正文、新鲜度、知识沉淀、快照冻结与退役 | 组织注册表、验收台账或第二状态机 |
| 交付层次 | 分别举证源码、产物、运行与消费者状态 | 未获授权的发布、安装、部署或消费者切换 |

治理基线、多提交规划与状态拆分只在实际风险触发时采用，不强制文件或字段。Git 文件模式不证明安装权限；身份检查不能与待测清单共用错误推导值。文档整理不授予资产删除或自动清空 tmp/ 的权限。

<a id="unresolved-items"></a>
<a id="revision-record"></a>
<a id="待定事项"></a>
<a id="修订记录"></a>

## 设计文档导读

| 文档 | 回答什么问题 | 何时阅读 |
| --- | --- | --- |
| [中文入口](README.zh-CN.md) / [英文入口](README.md) | 功能图、主动与被动技能、安装试用、手册和校验入口 | 初次使用，或用户可见行为及阶段成果变化 |
| [仓库执行规则](AGENTS.md) | 当前维护、语言、权限与验证要求 | 修改本仓库前 |
| [工程规约](docs/engineering_standard.md) | 已确认工程要求、十核心模板栏目及图示条件 | 变更 Skill 或模板 |
| [M8 实际接入](docs/milestones/M8_PLAN.md) / [M9 定期复查](docs/milestones/M9_PLAN.md) | 真实维护是否省事，怎样验证定期触发和修后复查 | 评估候选与试点范围 |
| [M10 工程质量自动化](docs/milestones/M10_PLAN.md) | 如何拆分工具与测试、区分仓库和项目检查 | 查看工具与测试路径对照、回归基线和验收条件 |
| [M11 任务交接与连续性](docs/milestones/M11_PLAN.md) | 如何把交接完整并入技能 | 核对命令边界、唯一接班及异常恢复 |
| [M12 目标驱动持续迭代](docs/milestones/M12_PLAN.md) | 何时继续、暂停或交回用户 | 核对首败、复验和恢复证据 |
| [M13 GitHub 协作式开发](docs/milestones/M13_PLAN.md) | 任务正文在哪里，当前可以交付到哪一步 | 核对授权、提交、审查和实际合并状态 |
| [M14 真实项目验证](docs/milestones/M14_PLAN.md) | 状态变化时能否从原待办查到已验版本与剩余条件 | [11 项规约调整与 4 项示例](docs/milestones/M14_PLAN.md#current-candidates)含[菜单交接](docs/compatibility.md#handoff-menu)，真实收益按同项目历史另评 |
| [M15 轻量化与上下文治理](docs/milestones/M15_PLAN.md) | 哪些检查可复用，如何判断当前进度 | [绑定合同](skills/swift-cycle/references/adoption-and-routing.md#agents-持久绑定合同)限定来源，[开工规则](skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)限定复用条件，[进度模板](skills/swift-cycle/templates/TODO.md)把结果、未验范围和下一步放在首段 |
| [M16 工程治理自动化与质量防退化](docs/milestones/M16_PLAN.md) | 哪些文档问题由本次变更引入 | [校验器](tools/check_repository.py)比较提交与候选，复用链接解析、计划导读和待办提取。[隔离测试](tests/test_check_repository.py)核对分级与反例。仅维护工具依赖 Git，使用项目无需接入 |
| [M17 自适应工程治理与自动化检查](docs/milestones/M17_PLAN.md) | 哪些判断可以跨项目复用 | [日常核对](skills/swift-cycle/references/lifecycle-and-closeout.md#每包同步与轻巡)按实际入口追踪状态与待办，[验收](skills/swift-cycle/references/lifecycle-and-closeout.md#完成判断)逐项核证，涉及[材料归位](skills/swift-cycle/references/document-profiles.md#临时材料与回收)时核实原件和引用。[隔离复核](tools/README.md#snapshot-review)和[按需复核](tools/README.md#impact-review)只用于本仓试验。[长期维护](docs/milestones/M17_PLAN.md#field-candidates)沿用代码组织、阶段整理与完成判断 |
| [M18 命令化与能力体系重构](docs/milestones/M18_PLAN.md) | 如何区分主动调用、自然语言任务与被动触发 | [五条只读命令](skills/swift-cycle/SKILL.md#readonly-commands)与[十条任务命令](skills/swift-cycle/SKILL.md#task-commands)共用[条件触发规则](skills/swift-cycle/SKILL.md#passive)，按[调用约定](docs/milestones/M18_PLAN.md#commands)区分查询与执行，保留交接专用条件。 |
| [M19 按需加载与精简绑定](docs/milestones/M19_PLAN.md) | 项目何时需要验包 | 安装方在更新时完整核验。项目按[绑定来源](skills/swift-cycle/references/adoption-and-routing.md#agents-持久绑定合同)读取，更新后重读，冲突时暂停。本仓直接使用工作树源码。 |
| [M20 技能加载与上下文效率](docs/milestones/M20_PLAN.md) | 何时重新加载 | [开工顺序](skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)区分待命查询、同包续做和新授权。以模型可见的连续原文核对完整性，缓存或摘要只辅助核对版本。 |
| [M21 首次使用验收](docs/milestones/M21_PLAN.md) | 新用户能否完成任务 | [上手规约](skills/swift-cycle/references/zh-CN.md#first-use-review)决定何时走查，复用 [Markdown 解析器](tools/check_repository.py)筛查路径、测试命令和文件名链接。技能不依赖本仓工具。 [入口正文比对](tools/README.md#复核技能入口读取)只检查指定的返回片段，不检索聊天。 |
| [M22 合并范围与职责](docs/milestones/M22_PLAN.md) | 旧功能如何接续 | [单入口与职责](#cycle-2)及旧消费者的切换前提，保留有独立价值的行为样例。 |
| [M23 开发推进与协作](docs/milestones/M23_PLAN.md) | 谁做、何时返回 | 核对三种推进范围、独测、权限和审查对象 |
| [M24 证据与交接](docs/milestones/M24_PLAN.md) | 怎样核对版本和原例 | 对照原始失败、路径、独测身份及交接登记 |
| [M25 独立 API](docs/milestones/M25_PLAN.md) | 何时可外发 | 两种协议共享授权，超时、拒答和异常恢复 |
| [M26 集成与退役](docs/milestones/M26_PLAN.md) | 发布和切换达到哪一层 | 按源码、实际协作、安装、发现及恢复分别核对 |
| [M27 统一规则](docs/milestones/M27_PLAN.md) | 同一命令能否写入、何时停 | 变动权限、推进范围或验收判断时 |
| [M28 按需阅读](docs/milestones/M28_PLAN.md) | 哪些正文必须读取 | 核对初次读取和专项触发时 |
| [M29 综合回归](docs/milestones/M29_PLAN.md) | 如何验证兼容与实际用量 | 复用程序规则、比较候选或判断结果时 |
| [M30 工程维护](docs/milestones/M30_PLAN.md) | 工作流保留了哪些检查，历史待办如何处理 | 更新 PR 依赖或核对[稳定维护范围](docs/engineering_standard.md#stable-maintenance)时 |
| [M6 版本影响](docs/milestones/M6_PLAN.md) / [M7 按次检查](docs/milestones/M7_PLAN.md) | 何时迁移，如何隔离权限与失败 | 复用维护仓检查 |
| [路线图](docs/ROADMAP.md) / [M5 技能自检与升级](docs/milestones/M5_PLAN.md) | 哪些规则可以自动检查，如何对照验证升级候选 | 复用[三份基线](docs/compatibility.md#m5-w1-baselines)、复核各包依赖和 M6 进入条件 |
| [M4 项目体检与持续治理](docs/milestones/M4_PLAN.md) | 八个检查维度、实测结果和可复用样例 | 复查 M4 或选择回归场景 |
| [M1 绘图选型](docs/milestones/M1_PLAN.md) / [M2 宿主适配](docs/milestones/M2_PLAN.md) / [M3 工程循环轻量化](docs/milestones/M3_PLAN.md) | 已完成阶段的取舍、验证范围和限制 | 复用基线或检查行为是否退化 |
| [文档职责](skills/swift-cycle/references/document-profiles.md) | 文档选择、命名、初始化、复用与回收 | 创建/整理文档或结构变化 |
| [持续收敛](skills/swift-cycle/references/lifecycle-and-closeout.md) | 新需求、每包同步和阶段退出 | 项目推进或整理记录 |
| [兼容与交付证据](docs/compatibility.md) | 哪个来源、日期及层次真正验证过 | 安装、交付或核对支持声明 |
| [可选工具衔接](skills/swift-cycle/references/superpowers-bridge.md) | 编号计划和辅助器边界 | 项目实际选择 Superpowers 时 |

当前必要概要由本页承载，无需为自用新增空 SAD 或 ADR。[W2](docs/compatibility.md#m5-repository-checks) 已将能稳定复现的结构问题交给工具。实际 Agent、宿主与长期行为仍需分别验证。图示源稿和导出本次已经交付，其他宿主、完整辅助流程等仍按兼容记录分别标明未验证。

### 既有修订记录

以下保留原记录形成时的结论；“未提交/未发布/未安装”等仅指对应历史时点，当前状态以本页开头和兼容记录为准。

<details>
<summary>展开既有修订记录</summary>

| 日期 | 变更 |
| --- | --- |
| 2026-10-28 | 按用户要求退役本地旧 Superpowers 工作目录及已跟踪的历史 README 设计记录；当前检查只使用可用工具与必要 tmp 工作。此前参考修订和可移植包保持，不重建替代历史树，不更新安装副本。 |
| 2026-10-28 | 通过内容分组、同步矩阵、简明术语和明确图示条件改善六份参考的可读性；保留文件名、文档档位章节/表格、初始化/tmp/回收保护及全部模板。未暂存、Git 交付或安装。 |
| 2026-10-28 | 退役文档首页与 ADR 索引模板，移除活动模板路由，将必要导航和 ADR 采用/命名指引归入 document-profiles.md。十份核心模板和独立 ADR 决策提纲保留，不新增替代索引模板，不更新安装副本。 |
| 2026-10-28 | 可写任务强制使用根级 tmp/，同步采用/绑定与模板指引，临时路径重定向限于工具/进程范围。保留只读、记录、跟踪、回收和安装边界。 |
| 2026-10-28 | 在条件表、Skill/参考指引、模板、双语入口和源规约之间同步当前文档标识与职责描述；澄清 DESIGN/SAD/MANUAL 导航，增加提纲直接比对和表序回归。未更新安装副本或 Git 交付。 |
| 2026-10-28 | 退役两份可选审查/收口模板及其活动链接/路由；保留按需证据、快照冻结和授权边界，不新增替代模板。历史记录、其他模板和安装分别保持。 |
| 2026-10-28 | 恢复 docs/BLUEPRINT.md 为项目蓝图默认路径和模板标题，同步活动命名/引用与表序；此前 VISION 命名记录作为历史保留。Packet 模板当时仅检查，仍可选且未改动。 |
| 2026-10-28 | 批准源码命名：docs/VISION.md、PRD.md、SAD.md、ROADMAP.md、可选 MANUAL.md，以及稳定 M1_PLAN.md 式计划；保留独立 ADR，退役独立 evaluation 模板/创建路由。此前源码工作保持，未迁移消费者、安装或 Git 交付。 |
| 2026-10-28 | 仅源码合并为六章 document-profiles.md；保留初始化、命名、复用/重构和回收规则，退役原文档组织参考并修复路由/锚点。模板与安装未变。 |
| 2026-10-28 | 仅源码更新批准的七节 DESIGN 概要模板，新建/获准重构时必需 UML 结构图；同步规则/检查，保留此前模板，未安装或 Git 交付。 |
| 2026-10-28 | 仅源码配套更新 TODO 进度/里程碑模板与 DEVLOG 紧凑条目，可选按里程碑分组；同步事件驱动维护规则及检查。既有初始化门槛保留，未安装或 Git 交付。 |
| 2026-10-28 | 仅源码更新批准的 README 展示模板：Emoji 标题、显式导航、表格/示例、条件性资产及末尾 Star History；同步模板规则与本地检查。未更新安装副本或发布，TODO 重设计仍是单独提议。 |
| 2026-10-18 | 仅源码实施批准的增量：有效根级 TODO/DEVLOG 作为初始化完成门槛，保留已有记录，明确非 Git 与非初始化路由，有界复用/依赖/能力导航和保留行为的重构检查。验证层次分别跟踪，未安装或发布。 |
| 2026-10-13 | 实施批准的 r29 职责和十份核心模板；分离已确认需求与愿景，引入逐包收敛、Figma 架构条件和窄范围可选辅助集成。D60 部门负责人本地源码验收通过；发布与安装各有独立交付证据，真实采用仍未验证。 |
| 2026-08-31 | 澄清普通内容语言解析，以及按语义选图、审查和不预设拓扑的边界。 |
| 2026-08-31 | 增加可移植项目蓝图基线，新项目默认`docs/blueprint.md`，已有项目复用依据，明确意图生命周期边界，并统一 docs 路径小写 snake_case 命名。 |
| 2026-08-31 | 根据获准参考的项目实践增加可移植 TODO、DEVLOG、DESIGN 模板契约，限定当前工作历史、采用面向证据的维护条目，明确本地记录边界。 |
| 2026-08-31 | 增加按条件采用的文档信息架构：简明 DESIGN 入口、可选文档首页、按职责分组、Diátaxis 索引元数据和有界文档整理工作。 |
| 2026-08-31 | 切换为精简的简体中文规范入口，通过一次明确采用持久绑定项目，后台路由，自动收口里程碑文档，并按档位核对。 |
| 2026-08-30 | 增加项目内部场景路由、渐进文档档位、语言解析、新鲜度与 Packet 生命周期、适度验证和可复用经验边界。 |

</details>
