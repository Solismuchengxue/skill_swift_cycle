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

![Swift Cycle M20 项目循环：接入、设计、实施、验收、文档更新与按需交接，验收未通过时返回实施](docs/images/swift_cycle_capabilities.svg)

[查看大图](docs/images/swift_cycle_capabilities.svg) · 图示对应 `main` 的 M20 源码。公开稳定版 v1.9.0 使用自然语言。

<a id="active"></a>

## 🎯 主动技能 · 聊天命令

**当前源码** · 在聊天中发送一条命令，按需在后面加对象和限制。v1.9.0 请用[自然语言示例](docs/MANUAL.zh-CN.md#active)。

**只读查询**

- **[`$swift-cycle help`](docs/MANUAL.zh-CN.md#readonly-commands)**　查看命令和权限。加 `handoff` 只解释交接。
- **[`$swift-cycle status`](docs/MANUAL.zh-CN.md#project-setup)**<a id="project-setup"></a>　查看进度、阻塞和下一步。
- **[`$swift-cycle health`](docs/MANUAL.zh-CN.md#health)**<a id="health"></a>　从八个方面体检项目，列出缺口。
- **[`$swift-cycle review`](docs/MANUAL.zh-CN.md#health)**　审查指定对象，例如 `README.md`。
- **[`$swift-cycle upgrade`](docs/MANUAL.zh-CN.md#readonly-commands)**　比较版本影响，不安装。
- **[`$swift-cycle cleanup`](docs/MANUAL.zh-CN.md#documentation)**<a id="documentation"></a>　列出整理建议，不移动或删除文件。
- **[`$swift-cycle accept`](docs/MANUAL.zh-CN.md#delivery)**<a id="delivery"></a>　对照验收证据，不代签或销项。

**默认给草案，明确要求才写入**

- **[`$swift-cycle requirements`](docs/MANUAL.zh-CN.md#requirements)**<a id="requirements"></a>　澄清需求、影响和验收条件。
- **[`$swift-cycle design`](docs/MANUAL.zh-CN.md#design)**<a id="design"></a>　比较设计方案，按需展示界面。
- **[`$swift-cycle plan`](docs/MANUAL.zh-CN.md#planning)**<a id="planning"></a>　拟定里程碑、依赖和实施顺序。
- **[`$swift-cycle docs`](docs/MANUAL.zh-CN.md#documentation)**　检查文档并提出修订建议。
- **[`$swift-cycle lessons`](docs/MANUAL.zh-CN.md#experience)**<a id="experience"></a>　提炼有证据支持的经验。

**可修改项目或聊天**

- **[`$swift-cycle init`](docs/MANUAL.zh-CN.md#project-setup)**　补齐必要文档和记录，不绑定。
- **[`$swift-cycle adopt`](docs/MANUAL.zh-CN.md#project-setup)**　将持续采用规则融入项目指引，不初始化。
- **[`$swift-cycle implement`](docs/MANUAL.zh-CN.md#implementation)**<a id="implementation"></a>　按已确认的范围实施、验证和返修。
- **[`$swift-cycle handoff`](docs/MANUAL.zh-CN.md#handoff)**　单独发送，创建接班聊天，确认接收后归档原聊天。

<a id="工作方式"></a>
<a id="共享事实与本地执行"></a>
<a id="与任务规模相称的交付方式"></a>
<a id="automatic"></a>

## 🔄 被动技能 · 你不用每次交代

加载 Swift Cycle 后，助手会根据当前任务做相应检查。

- **开工检查**　接班、恢复工作或准备修改前，先核对进度和经验记录。
- **专业盲点检查**　即使测试通过，也会留意需求、设计和测试共同忽略的前提。
- **能力复用**　新增功能或重构前，先查已有实现能否直接复用或扩展。
- **影响分析**　改动一处时，检查哪些调用方、测试和说明会受影响。
- **即时验证**　每完成一小步，优先验证这次改动最容易出错的地方。
- **问题跟踪**　确认缺陷、约定的检查失败或交付受阻时，先登记问题，修复后复验。
- **文档同步**　进度或行为有变化时，只更新受影响的待办、设计和使用说明。
- **经验沉淀**　遇到值得复用的做法，记下适用条件和采用理由。
- **持续推进**　目标、范围和授权不变时，继续下一项，遇到需要你取舍的变化再停下来确认。
- **完成条件核对**　收尾时，对照验收条件核查结果、验证证据和必要的人工确认。

**专项检查**

- **临时材料与恢复**　写前检查临时目录，清理前核实恢复条件。
- **绑定与记录保护**　接入时保留原规则，缺档先追查历史。
- **方案与视觉表达**　需要取舍时给对照，要试操作时给交互样例。
- **外部复查与工具协作**　收到复查请求时核对上次结果，不自行安排巡检。
- **长期代码命名**　为长期维护的模块和测试按职责命名。
- **技术债检查**　含代码的里程碑收尾时检查补丁和重复实现。
- **启动入口检查**　启动方式变化时核对调用方、打包和回退。
- **常驻规则与账本检查**　交接阶段检查失效指令和重复记录。

<a id="治理边界"></a>

这些工作只随任务进行，不在后台运行。只读时只报告，写入和修复限于你授权的范围。

[查看触发条件和权限边界](docs/MANUAL.zh-CN.md#automatic)

<a id="快速开始"></a>
<a id="codex"></a>
<a id="quick-start"></a>

## 🚀 安装和试用

在 Windows 上首次安装 v1.9.0，使用 PowerShell 7 和支持 `gh skill install` 的 GitHub CLI。已有安装请先看[更新与回退](docs/compatibility.md#codex-installation-and-rollback)。

```powershell
gh skill install Solismuchengxue/skill_swift_cycle swift-cycle --dir "$env:USERPROFILE\.agents\skills" --pin v1.9.0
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

### 🔄 交接到新聊天（源码版）

在已保存的本地项目中单独发送这一行，不带反引号。

```text
$swift-cycle handoff
```

安装 M14 源码版后，也可从技能菜单选择 Swift Cycle，再输入一个空格和 `handoff`。接班核实接收后仅归档原聊天，保留历史。[使用条件](docs/MANUAL.zh-CN.md#handoff) · v1.9.0 尚未提供。

### ⚙️ 以后都想用

可以告诉助手“在这个项目的 `AGENTS.md` 里绑定 Swift Cycle，保留已有规则。”

持续采用、初始化项目、自动维护进度和经验记录，可以[分别设置](docs/MANUAL.zh-CN.md#project-setup)。安装后不会自动开启这三项。 [已有项目接入](docs/milestones/M17_PLAN.md#field-binding)时，在原有条款中补缺，保留项目例外。

[M20 加载规则](docs/milestones/M20_PLAN.md)沿用 [M19](docs/milestones/M19_PLAN.md) 的安装验包分工。查进度按需取证。新聊天、新任务、只读转写或更新后，维护前重读完整入口，只读所需参考。

[M21 源码改动](docs/milestones/M21_PLAN.md)在接入、使用入口或版本可用性变化时走查首次任务。维护者测试通过仍需核对新用户能否按说明操作。

维护或专项审查时，先读完入口再查所需参考。若输出被截断，补齐缺段。维护者可[核对实际返回的正文](tools/README.md#复核技能入口读取)。

<a id="兼容性与边界"></a>
<a id="help"></a>

[常见问题](docs/MANUAL.zh-CN.md#help) · [兼容性与限制](docs/MANUAL.zh-CN.md#兼容性与边界)

<a id="仓库结构"></a>
<a id="lint"></a>

## 📚 更多资料

<a id="roadmap"></a>

[开发路线](docs/ROADMAP.md) · [当前进度](TODO.md) · [版本与安装验证](docs/compatibility.md#status)

[M14 源码版](docs/milestones/M14_PLAN.md#current-candidates)在状态变化时回查原待办，按需要提供界面预览或可试用的原型。这些调整尚未发布，v1.9.0 不含本轮改动。

[M15 试点](docs/milestones/M15_PLAN.md)把当前结果、未验范围和下一步放在进度开头。修改、接班或恢复前仍须完整读取两类记录。[五项源码调整](docs/milestones/M15_PLAN.md#usage-candidates)尚未纳入[用量对照](docs/milestones/M15_PLAN.md#w9-second)。

[M17 源码调整](docs/milestones/M17_PLAN.md#adaptation)沿用项目约定的记录入口，追踪改写后的待办，按版本和范围逐项核对验收结论。后续工作依赖临时文件时，收尾前[核对保管位置与引用](docs/milestones/M17_PLAN.md#field-materials)。[长期维护检查](docs/milestones/M17_PLAN.md#field-candidates)涵盖命名、启动路径、遗留代码和过期指令。快照工具仍可选。

维护者可以在本地运行 Skill Lint，检查技能包、链接、模板和双语入口。PR 工作流运行结构检查、回归测试和[文档增量对照](tools/README.md#incremental)，官方格式校验留在本机。

- [使用手册](docs/MANUAL.zh-CN.md) · 查调用示例、预期结果和写入权限
- [GitHub 协作](docs/MANUAL.zh-CN.md#github-collaboration) · 源码版可选，支持只在本地工作或关联任务与草稿 PR
- [设计说明](DESIGN.md) · 了解助手怎样使用项目记录
- [Lint 与测试](tools/README.md) · 在本地运行仓库检查

<a id="许可证"></a>

[MIT 许可证](LICENSE)

## ⭐ Star History

[![Star History](https://api.star-history.com/svg?repos=Solismuchengxue/skill_swift_cycle&type=Date)](https://github.com/Solismuchengxue/skill_swift_cycle/stargazers)
