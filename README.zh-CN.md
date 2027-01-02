<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/brand/logo_dark.svg">
  <img src="docs/images/brand/logo_light.svg" width="96" height="96" alt="Swift Cycle 螺旋标志">
</picture>

# Swift Cycle（快速螺旋）

Swift Cycle 是给编程助手用的项目管理技能，帮你接着上次的进度干活，弄清哪些改动已经验证、哪些还得再看。

[English](README.md) · [主动技能](#active) · [被动技能](#automatic) · [安装](#quick-start) · [使用手册](docs/MANUAL.zh-CN.md) · [回答示例](#preview) · [路线图](docs/ROADMAP.md)

<a id="为什么需要-swift-cycle"></a>
<a id="loop-engineering"></a>
<a id="ai-skill-能力"></a>
<a id="项目体现的工程能力"></a>
<a id="features"></a>
<a id="capability-map"></a>

## 🧩 功能全景图

![Swift Cycle 2.3 项目循环：接入、设计、实施、验收、文档更新与按需交接，验收未通过时返回实施](docs/images/swift_cycle_capabilities.svg)

[查看大图](docs/images/swift_cycle_capabilities.svg) · 一个 Agent 可以独立完成，按需使用宿主协作。独立 API 默认关闭。

<a id="active"></a>

## 🎯 主动技能 · 聊天命令

**Swift Cycle 2.3** · 在聊天中发送一条命令，按需在后面加对象和限制。v1.9.0 请用[自然语言示例](docs/MANUAL.zh-CN.md#active)。

**只读查询**

- **[`$swift-cycle help`](docs/MANUAL.zh-CN.md#readonly-commands)**　查看命令和权限。加 `handoff` 只解释交接。
- **[`$swift-cycle status`](docs/MANUAL.zh-CN.md#project-setup)**<a id="project-setup"></a>　查看进度、阻塞和下一步。
- **[`$swift-cycle health`](docs/MANUAL.zh-CN.md#health)**<a id="health"></a>　从八个方面体检项目，列出缺口。
- **[`$swift-cycle review`](docs/MANUAL.zh-CN.md#health)**　只读审查文档、实现、架构或固定版本的 PR。
- **[`$swift-cycle upgrade`](docs/MANUAL.zh-CN.md#readonly-commands)**　比较版本影响，不安装。
- **[`$swift-cycle cleanup`](docs/MANUAL.zh-CN.md#documentation)**<a id="documentation"></a>　查明谁还在用、能否恢复，给出整理建议，不移动或删除。
- **[`$swift-cycle accept`](docs/MANUAL.zh-CN.md#delivery)**<a id="delivery"></a>　对照验收证据，不代签或销项。

**默认给草案，明确要求才写入**

- **[`$swift-cycle requirements`](docs/MANUAL.zh-CN.md#requirements)**<a id="requirements"></a>　澄清需求、影响和验收条件。
- **[`$swift-cycle design`](docs/MANUAL.zh-CN.md#design)**<a id="design"></a>　比较设计方案，按需展示界面。
- **[`$swift-cycle plan`](docs/MANUAL.zh-CN.md#planning)**<a id="planning"></a>　拟定里程碑、依赖和实施顺序。
- **[`$swift-cycle docs`](docs/MANUAL.zh-CN.md#documentation)**　检查文档并提出修订建议。
- **[`$swift-cycle lessons`](docs/MANUAL.zh-CN.md#experience)**<a id="experience"></a>　提炼有证据支持的经验。

**可修改项目**

- **[`$swift-cycle init`](docs/MANUAL.zh-CN.md#project-setup)**　补齐必要文档和记录，不绑定。
- **[`$swift-cycle adopt`](docs/MANUAL.zh-CN.md#project-setup)**　将持续采用规则融入项目指引，不初始化。
- **[`$swift-cycle implement`](docs/MANUAL.zh-CN.md#implementation)**<a id="implementation"></a>　选一包、一个里程碑或已确认的总目标，按需分工、验证和返修。

**单独发送的聊天操作**

- **[`$swift-cycle handoff`](docs/MANUAL.zh-CN.md#handoff)**　单独发送，创建接班聊天，确认接收后归档原聊天。

**可选独立 API**

- **[`$swift-cycle api`](docs/MANUAL.zh-CN.md#api-commands)**　查看非敏感设置，开启或关闭请求准备。实际外发须另获准。
- **[`$swift-cycle usage`](docs/MANUAL.zh-CN.md#api-commands)**　只读本地用量、估算费用和未决预留。

<a id="工作方式"></a>
<a id="共享事实与本地执行"></a>
<a id="与任务规模相称的交付方式"></a>
<a id="automatic"></a>

## 🔄 被动技能 · 你不用每次交代

加载 Swift Cycle 后，助手会根据当前任务做相应检查。

**开工**

- **开工检查**　接班、恢复工作或准备修改前，先核对进度和经验记录。
- **临时材料与恢复**　写前检查临时目录，清理前核实恢复条件。
- **绑定与记录保护**　接入时保留原规则，缺档先追查历史。

**分析与设计**

- **专业盲点检查**　即使测试通过，也会留意需求、设计和测试共同忽略的前提。
- **能力复用**　新增功能或重构前，先查已有实现能否直接复用或扩展。
- **方案与视觉表达**　需要取舍时给对照，要试操作时给交互样例。
- **影响分析**　检查调用方、测试和说明。替换功能时，追查哪些流程可能把旧内容带回来。

**开发实施**

- **即时验证**　每完成一小步，优先验证这次改动最容易出错的地方。
- **问题跟踪**　确认缺陷、约定的检查失败或交付受阻时，先登记问题，修复后复验。
- **长期代码命名**　为长期维护的模块和测试按职责命名。
- **启动入口检查**　启动方式变化时核对调用方、打包和回退。

**验收**

- **完成条件核对**　收尾时，对照验收条件核查结果、验证证据和必要的人工确认。
- **外部复查与工具协作**　收到复查请求时核对上次结果，不自行安排巡检。
- **技术债检查**　含代码的里程碑收尾时检查补丁和重复实现。

**持续维护**

- **文档同步**　进度或行为有变化时，只更新受影响的待办、设计和使用说明。
- **经验沉淀**　遇到值得复用的做法，记下适用条件和采用理由。
- **持续推进**　仅在授权目标尚未完成且范围不变时继续。达标即停，嵌套任务交回上层。
- **常驻规则与账本检查**　交接阶段检查失效指令和重复记录。

<a id="治理边界"></a>

这些工作只随任务进行，不在后台运行。只读时只报告，写入和修复限于你授权的范围。

[查看触发条件和权限边界](docs/MANUAL.zh-CN.md#automatic)

<a id="快速开始"></a>
<a id="codex"></a>
<a id="quick-start"></a>

## 🚀 安装和试用

2.3 的基础治理可直接使用。按需[核验证据](skills/swift-cycle/references/verification.md)和 Windows 项目登记后备检查使用 Node.js 24 LTS 或兼容版本，无需 Python 或安装 npm 依赖。

**首次安装到一个 Codex 项目**　从项目根目录运行以下命令，获取默认分支中的技能。已有安装先看[更新与回退](docs/compatibility.md#codex-installation-and-rollback)，只保留一个有效入口。

```sh
npx skills add Solismuchengxue/skill_swift_cycle --skill swift-cycle --agent codex --copy
```

**固定用户级版本**　如果希望在 Windows 上为所有项目固定到 [v2.3.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v2.3.0)，可选下面的 GitHub CLI 命令。两种方式选一种。

```powershell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --dir "$env:USERPROFILE\.agents\skills" --pin v2.3.0
```

<a id="claude-code"></a>
<a id="github-copilot"></a>

[Claude Code、GitHub Copilot 和其他安装方式](docs/MANUAL.zh-CN.md#quick-start)

<a id="first-task"></a>
<a id="first-use"></a>

### 👋 第一次试用

打开一个有进度和工作记录的项目，从技能菜单选中 Swift Cycle，发送下面的请求。这次查询不会归档当前聊天。

> 上次做到哪了？哪些已经验证，哪些还等我决定？只读，先别改文件。

看看助手能否指出结论对应的记录。资料不全时，它应该告诉你缺了什么。

<a id="交付循环示例"></a>
<a id="preview"></a>

**回答示例**　一次[只读接班](docs/MANUAL.zh-CN.md#preview)发现测试漏掉了 2100 年这个反例，因此判断该阶段暂不能结束。

**2.3**　试问“切换路径会怎样影响延迟？演示一下，不改项目。”宿主支持时可在聊天中隔离演示。只想看文字可直接说明。

### 🔄 交接到新聊天

在已保存的本地项目中单独发送这一行，不带反引号。

```text
$swift-cycle handoff
```

也可从技能菜单选择 Swift Cycle，再输入一个空格和 `handoff`。接班方核实接收与授权后仅归档原聊天，保留历史。[使用条件](docs/MANUAL.zh-CN.md#handoff)

**2.3**　同一本地项目可有多个根目录。交接双方必须在主目录工作，并核对全部根目录一致。

### ⚙️ 以后都想用

可以告诉助手“在这个项目的 `AGENTS.md` 里绑定 Swift Cycle，保留已有规则。”

持续采用、初始化项目、自动维护进度和经验记录，可以[分别设置](docs/MANUAL.zh-CN.md#project-setup)。安装后不会自动开启这三项。 [已有项目接入](docs/milestones/M17_PLAN.md#field-binding)时，在原有条款中补缺，保留项目例外。

新聊天、新工作包、只读转写、接班、恢复或更新后，先读完入口。用工具时，确认模型收到从首行到末行的连续原文。接着读所需同版参考。写入、接班或恢复时，再单独读完两类记录。仅同包已完整读取且核实未变时可复用。查进度只取所需证据。[逐包验收](docs/MANUAL.zh-CN.md#implementation)由项目另行设置。

<a id="兼容性与边界"></a>
<a id="help"></a>

[常见问题](docs/MANUAL.zh-CN.md#help) · [兼容性与限制](docs/MANUAL.zh-CN.md#兼容性与边界)

<a id="仓库结构"></a>
<a id="lint"></a>

## 📚 更多资料

<a id="roadmap"></a>

[开发路线](docs/ROADMAP.md) · [当前进度](TODO.md) · [版本与安装验证](docs/compatibility.md#status)

**[稳定维护期](docs/ROADMAP.md#stable-maintenance)**　优先修复缺陷和兼容性问题，暂停主动扩展功能。[Swift Cycle 2.3](TODO.md#稳定维护) 在用途变化时检查旧依赖和生成流程，保留仍需查证或恢复的材料。入口修正及采用专项取消见[维护记录](TODO.md#跨阶段跟进)。

**[Swift Cycle 2.1](docs/ROADMAP.md#cycle-21)**　入口和双语手册按同一套权限分组。2.1.0 版本对照中，入口与两节必读正文合计减少 22.7% 的 UTF-8 字节。[本地对照与限制](docs/milestones/M29_PLAN.md#native-pairs)。

维护者可[核对入口读取](tools/README.md#复核技能入口读取)，按[首次使用要求](skills/swift-cycle/references/zh-CN.md#first-use-review)走查用户任务。历史实验及未验范围见[版本记录](docs/compatibility.md#status)。

维护者可以在本地运行 Skill Lint，检查技能包、链接、模板和双语入口。[PR 工作流](tools/README.md#pr-checks)检查结构、运行回归并与第一父提交做[文档增量对照](tools/README.md#incremental)。官方格式校验留在本机。[M30](docs/milestones/M30_PLAN.md#maintenance-decision) 记录 CI 升级和历史待办的处理结果。

- [使用手册](docs/MANUAL.zh-CN.md) · 查调用示例、预期结果和写入权限
- [GitHub 协作](docs/MANUAL.zh-CN.md#github-collaboration) · 按需启用，支持只在本地工作或关联任务与草稿 PR
- [设计说明](DESIGN.md) · 了解助手怎样使用项目记录
- [Lint 与测试](tools/README.md) · 在本地运行仓库检查

<a id="许可证"></a>

[MIT 许可证](LICENSE)

## ⭐ Star History

[![Star History](https://api.star-history.com/svg?repos=Solismuchengxue/skill_swift_cycle&type=Date)](https://github.com/Solismuchengxue/skill_swift_cycle/stargazers)
