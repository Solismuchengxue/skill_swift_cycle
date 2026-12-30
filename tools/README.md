# 源码仓库校验

获准定期复查时，由外部调度器在本仓根目录运行下方第一条命令。固定解释器和源码版本，保存退出码、标准输出和标准错误。退出 0 才表示本次结构检查通过；退出 1 时核对标准错误中的具体发现，缺工具、输入无效、失权或漏跑要单独报告。调用者负责保留基线、识别重复问题与通知。维护者按授权登记、修复并复核下一次结果。仓库不附带定时服务。

维护者在仓库根目录运行。`tools/` 存放检查工具，`tests/` 存放对应的回归测试。[技能安装包](../skills/swift-cycle/)和使用它的项目都不需要这些工具。校验不运行示例项目，不访问外部链接，不安装依赖，不改写输入。

## 🧰 运行

使用已有的 Python 3.12 或更高版本、Mistune 3 和 PyYAML 6。已经验证的组合是 Python 3.12.16、Mistune 3.2.1、PyYAML 6.0.1。Git 检出还需要可用的 Git 命令。

```console
python -I -B -X utf8 tools/check_repository.py
python -I -B -X utf8 tests/test_check_repository.py
git diff --check
git diff --cached --check
```

第一条命令可单独核对结构，包括 DESIGN 目录树中的双语手册、正式里程碑计划和维护脚本、Python 与 Node 回归及可安装模块。完整验证须追加 `--quick-validator`，修改校验器时同时运行第二条命令。

从仓库根运行全部回归测试时，先满足[隔离样例要求](#project-link-check)，确认 Node.js 与硬链接可用。推荐显式指定测试目录，也可省略 `-s tests` 从根目录发现。两种方式都应包含仓库校验、交接、项目迁移和只读触发四组用例。核对用例数和退出码，零用例不算通过。Node [测试助手](../tests/workspace.mjs)只回收本次自建目录，先核对路径和文件身份，再检查原路径确已消失。两个 Python 隔离组共用[样例收尾检查](../tests/workspace.py)。

```console
python -I -B -X utf8 -m unittest discover -s tests -v
node --test --test-reporter=tap tests/handoff.test.mjs tests/verify.test.mjs tests/api.test.mjs
```

<a id="pr-checks"></a>

工作流 `.github/workflows/checks.yml` 在 PR 上比较合并结果与目标分支，检查空白错误和仓库结构，再运行四组 Python 回归、Node.js 24 LTS 离线回归和文档增量对照。任一组缺失、用例跳过或失败都会报错。使用标准 Windows 托管环境，只读访问仓库。官方技能格式校验与本地基线对照另跑。测试需能在本仓 `tmp/` 创建硬链接和目录联接。交接回归只使用临时登记库与源码断言，不创建或归档聊天，不等同于宿主实测。

维护三个 Action 时，比对官方稳定标签与完整提交，读取相同提交的 `action.yml` 核实组件运行时和默认参数。保持检出深度为 2、禁止持久化凭据，按原方式运行测试。文档检查器不索引 `.github/`，另核对工作流差异、PR 实际检出的合并预览、步骤、测试数量和注解。变更未结事项时按[原始待办复核](#review-evidence)，保留需要人工判断的提示。

检查其他项目时，先从项目指引、依赖配置和测试说明列出已有命令及来源，核实权限和依赖后再执行。只读盘点时保留已有进度记录，不运行可能写入的命令。缺工具或未获授权时标明未运行。测试通过后仍需按影响核对文档链接。

- `--quick-validator` 指定本机可信的官方 `quick_validate.py` 路径。完整包检查需要此项，省略时明确显示未运行。
- `--root` 指定另一份完整的 Swift Cycle 源码目录。副本没有 `.git` 时会明确标出 Git 检查不适用。

保护候选分两步。先在可信起点加 `--print-manifest`，单独输出包内相对路径与 SHA-256 的 JSON 对象，保存到包外。再用 `--baseline` 指定这份清单核对候选。摘要按原始字节计算，换行转换也会报告差异。不要在候选变化后重新生成对照依据来消除差异。

<a id="incremental"></a>
## 本仓文档增量对照

在仓库根目录选择可信起点。第一条检查当前工作区，第二条按 PR 工作流的方式回放合并提交。

```powershell
python -I -B -X utf8 tools/check_repository.py --changes-from HEAD
python -I -B -X utf8 tools/check_repository.py --changes-from 'HEAD^1' --to HEAD
```

可用提交 ID 替换起点和终点。起点须为终点或其祖先。工作区包含未忽略的新文件，提交前检查它们是否已纳入交付。指定 `--to` 时只读 Git 对象，不检出历史代码。

索引根目录及 docs、skills、tools、tests 中的 Markdown，排除本地日志和方法记录。其他文件只看路径增删。报告列出变更路径和复查范围，包括直接引用、里程碑计划编号及设计导读和路线图入口。它不测代码行为或外网可达性。

| JSON 状态 | 退出码 | 维护者动作 |
| --- | --- | --- |
| `pass` | 0 | 查看受影响范围内的遗留和消除项，继续全量检查 |
| `warn` | 0 | 用 `--todo-before` 复核未结项减少的原因，如销项、改写或遗漏 |
| `block` | 1 | 修复新增错误，按原基线复查。另一处修复不能抵消新增错误 |
| `unverified` | 2 | 核对提交、历史深度、Git 版本和文件状态，恢复输入后重跑 |

相同诊断按出现次数比较。即使增量允许保留旧问题，原全量检查仍可拦截。PR 取合并结果的第一父提交作基线，前序检查失败时此步骤可能未运行。 成功运行后在日志中附加摘要。未结待办减少时另发工作流警告，不输出任务正文。

<a id="snapshot-review"></a>
## 隔离样例复核

在仓库根目录运行 `python -I -B -X utf8 tests/test_check_repository.py AdaptiveTests`。这是本仓的开发试验，不扫描工作区、不启动使用项目。原全量和增量命令不调用此入口。

[review_snapshot](check_repository.py) 接收变更前后两份内存字典，键为仓库相对路径，值为 Markdown 正文。传入范围须可比，排除无关存档。缺少基线时不可用空字典冒充，空字典仅表示已知的空起点。

| 输入 | 判读方式 |
| --- | --- |
| `ledger` | 默认找唯一 TODO.md，可指定两版都使用的路径。指定路径缺旧版时标明缺基线，不借用其他 TODO。按任务文字和次数扣除已有勾选。唯一编号支持改写提示，无编号的改写可能显示为消失 |
| `index`、`plans` | 两版分别优先找唯一 ROADMAP.md，缺少时尝试 README.md。默认识别 M 加正整数的计划名，可指定入口和目标路径列表。只沿已提供页面内的有效相对链接查最短距离。已有计划缺旧入口时标未验证，不推断新增断路 |
| `committed=True` | 仅用于已核实的提交快照。识别变更页起句中的“当前修订未提交”等表述。同编号的“已确认”和“待确认”冲突单独提示 |
| `criteria` | 由审查者按事项提供计划页 source、要求 required、声称通过 claimed、按范围映射的 evidence（页面路径加锚点）。有版本约束时附 version 和逐范围 verified。省略时跳过，显式空清单标未验证。仅校对引用、范围和版本标签 |

`routes` 中空距离表示未找到路径。仅新增或从可达变成不可达时提醒。重复引用不重复计数。`tasks` 只返回数量，`checked` 不能证明已验收。`issues` 和 `gaps` 需人工复核，`unverified` 列出证据不足的项，`skipped` 列出未启用的检查。`pass` 仅表示所查范围无新增提示。不要据此自动销项、发布或阻断合并。

<a id="impact-review"></a>
### 按变更复核与开销对照

`python -I -B -X utf8 tests/test_check_repository.py AdaptiveTests ImpactTests` 同时运行两组样例。使用同一组完整内存快照调用以下接口。可选参数、版本与验收范围须保持相同。

```python
full = review_snapshot(before, after, committed=True)
delta = review_snapshot(before, after, committed=True, impact=True)
assert {k: v for k, v in full.items() if k != "work"} == {
    k: v for k, v in delta.items() if k != "work"
}
summary = review_summary(delta)
cost = review_cost(delta)
```

- 仅在两版均为已核验的提交时使用上述提交标记。输入范围变化会制造虚假的入口移除提示。设计入口减少时只提醒一次，需核对是否有等价替代。
- 默认完整解析。按需模式先查变化页，出现确认状态时扩查其他页。导航仍检查引用链，验收仍按本次参数核对，正文相同的待办仍检查格式。同次复核内只复用路径和内容都相同的页面，不跨请求缓存。
- `work` 分开统计页面解析次数、页面和任务解析器接收的 UTF-8 字节。两类解析可能重叠。仍需提供完整输入，不将解析量当作磁盘读取量。
- 摘要保留问题、范围缺口和未验证项，省略路径距离表。排查路线时查看完整报告。`review_cost` 按紧凑 JSON 分别计算报告与摘要字节，不含工作统计。可传入可信本地分词计数函数 `tokenizer`；未提供时 `offline_tokens` 为 `None`。离线计数不能代表模型实际用量、缓存或费用。

<a id="review-evidence"></a>

## 🧾 复查进度与运行证据

**未结事项**　把改动前的 TODO 单独保存，再用下面的命令对照。路径和文字换成实际值。

```console
python -I -B -X utf8 tools/check_repository.py --todo-before tmp/TODO.before.md --keep-open "等待签字"
```

- 按可见文字和出现次数对照未勾选任务。排序和普通强调变化不影响匹配。正文中的待办用可重复的 `--keep-open` 指定，选能识别该事项的原文。旧稿无勾选项时至少指定一处。
- 减少、改写或勾选均返回 `1`，逐项核对原意、完成依据或取消授权。紧接列表的说明可能仍是上一项的续行，独立段落用空行隔开。没有提示也要核对同名任务和原意。代码块、引用块、注释、已完成项和删除线文字都不能替代原待办，复选项内的引用也一样。

**校验回执**　在 `--quick-validator` 后指定可信脚本路径，再加 `--show-receipt`。首行 JSON 仅表示这次官方脚本运行，后续摘要和总退出码才表示整轮仓库检查。标准流可能含本地信息，分享前先核对。

- `program_sha256` 对应脚本文件，`stdout_sha256`、`stderr_sha256` 分别对应两条输出流的原始字节，保留换行。包文件身份仍看 `--baseline`。
- `receipt_sha256` 对应除该字段外的整份 JSON，包括运行标识、逻辑参数和退出码。复算时按键排序，以紧凑 JSON、原样 Unicode、UTF-8 编码且不加末尾换行。保留独立的原件，分开核对首次写入与最终读回。

<a id="before-write"></a>

## 📝 写入前检查

### 复核技能入口读取

审查加载问题时，先确认当时生效的入口版本、执行者、回合和开工顺序。工具有多层返回时，核对最终交给模型的正文。内层标准输出和缓存状态只用于定位原因。从获准记录取同一次读取的实际返回正文，去掉传输包装，按原顺序每段单独保留 UTF-8 文本。保留空行，不补缺行。仅在行号连续无缺时去掉工具加的行号。不要把筛选结果、旧回合、事后补读或重新复制的源码当成首次返回。

```console
python -I -B -X utf8 tools/check_repository.py --check-skill-read tmp/reference/SKILL.md tmp/part1.txt tmp/part2.txt
```

参考文件须来自同一版本和入口，安装版含宿主元数据。可传一段或多段，按整行分段。退出 0 表示正文一致，1 表示缺段或不一致，2 表示缺正文或参数有误。只比较提供的文件，不检索聊天。输入报错、无法分离正文或来源不明均留未验。不能据此证明自动注入、理解或执行顺序。日常使用不要求落盘或运行此检查。

### 筛查首次使用说明

用 `python -I -B -X utf8 tools/check_repository.py --check-entry README.md` 筛查单份可信草稿。只解析指定文件，不跟随链接。识别“第一次使用”“安装和试用”“Quick start”等标题及子节，提示代码中的测试脚本、样例输入和正文或代码里的机器路径。全文比对常见脚本、文档和配置文件的纯文件名链接与本地目标。测试类产品或有意别名需人工判断。本仓两份首页也在整仓校验中执行这些检查。

退出 1 表示有待核信号，2 表示输入异常或未识别首次使用标题。退出 0 仍需[按用户任务核验](../skills/swift-cycle/references/zh-CN.md#first-use-review)。不覆盖 HTML、任意标题、所有命令或版本真伪。使用项目无需安装本仓工具。

下列命令各自只处理一份草稿，不运行整仓校验，也不会写入项目。输入使用 UTF-8。

```console
python -I -B -X utf8 tools/check_repository.py --prepare-evidence tmp/receipt.json tmp/result.md
python -I -B -X utf8 tools/check_repository.py --new-todo tmp/TODO.draft.md
```

- **运行证据**　将 `--show-receipt` 输出的首行 JSON 单独保存。说明只写判断与用途，可以提到字段名。工具从回执生成 `run_id`、`exit` 和四个摘要。说明里给这些字段赋值（如 `exit=0`）或手抄完整哈希会被拒绝。工具核对字段缺失、重复和摘要差异，支持记录失败。摘要吻合仍需另核来源及程序原件。
- **新建 TODO**　只对采用[标准栏目](../docs/engineering_standard.md#4-固定模板)的新中文草稿使用。检查一个一级标题、四个二级栏目的顺序、正文和模板占位。表头和空行不能充当正文。没有里程碑就删表写明现状。内容是否准确、谁有权补建仍需另核。已确认的等价记录保留原结构。
- **接入范围**　写入方只在检查成功后采用核过的内容，再从磁盘读回。安装技能不会自动调用这些命令。见[隔离实测](../docs/compatibility.md#m5-prewrite)。

## 🔎 能查什么

完整检查在仓库根目录运行，将占位路径换成本机可信的官方脚本路径。

```console
python -I -B -X utf8 tools/check_repository.py --quick-validator "<path/to/quick_validate.py>"
```

摘要中的 `quick_validate passed`、`failed` 或 `not run` 只说明官方格式检查结果。总退出码还取决于仓库检查。

- **本地链接**　检查 Markdown、表格及 HTML 中的路径、大小写、图片、片段和重复显式锚点。只为通用 README 模板的已知 URL 槽位留例外。外网可达性和页面效果需另验。
- **规约表**　对照[文档分工](../docs/engineering_standard.md#3-文档分工与引用)和[职责表、条件表](../skills/swift-cycle/references/document-profiles.md)。先按层级、同层按文件名排序。两表都要有 `tmp/`，条件表允许只列适用项。检查职责行链接的模板是否匹配，例如 PRD 误链到已存在的 SAD 也报错。图片地址不能充当跳转。
- **模板栏目**　核对单个 H1 和标题层级。从[工程规约](../docs/engineering_standard.md#4-固定模板)取十份核心模板的 H2 顺序，同步核对本仓库的 TODO、DESIGN、路线图和正式计划。代码和教学注释中的标题不计入正文。已有项目的等价来源仍按实际职责判断。
- **双语首页**　每份 README 独立检查主动、被动两个二级标题下的无序列表，分别需 18 条命令和 18 项被动技能，标题加粗且不重复，说明至少含一个文字或数字。同名的其他章节不参与计数。主动项按只读、草案、项目操作、单独交接和独立 API 分组，标题须匹配完整命令并顺序链接到本语言手册。入口与手册按同一权限分组核对命令示例，交接单独验原始消息。另查两组导航和工具入口，图片地址不能替代链接。回归另核双语首页、手册的项目安装命令和用户级固定版本，防止首个任务误用旧包。
- **功能图**　核对双语首页和 DESIGN 的嵌图、版本、模块和箭头。SVG 分组用 `data-actions` 对应主动技能，`data-checks` 按首页被动检查从 1 编号，组标题列出对应名称。另查可见标签是否为空或直接显示命令，图义与实际走线仍需目检。
- **双语速查**　在[英文手册](../docs/MANUAL.md)和[中文手册](../docs/MANUAL.zh-CN.md)中按组和行核对示例数量、读写范围、版本标记和引用，检查自动执行、预览和开发路线导航。每组折叠标题声明的数量须与本表行数一致。增减示例时同步更新两种语言的标题和表格。回归测试另核对双语首页五组共 18 项被动检查与手册同序，检查是否照搬整行说明。译文含义、同属性任务错配和两版连同计数一起删减的合理性仍需人工复核。
- **入口和版本**　核对 YAML 类型、显式调用策略、入口少于 500 行、现行参考清单与入口链接一致、统一规约六章两表。保护精确文件名及内容用 `--baseline`。
- **记录跟踪**　检查根级 TODO 已跟踪且不忽略，DEVLOG、METHODOLOGY、tmp 已忽略且未跟踪。恢复历史与实际读写另验。

`check_repository.py` 退出码为 `0` 表示所运行的结构检查通过，`1` 表示检查发现问题，`2` 表示工具缺失或命令用法有误，`3` 表示指定输入文件或目录不存在。复验时保留原例。依赖暂缺可按上述范围逐项对照磁盘文件、[核准栏目](../docs/engineering_standard.md#4-固定模板)、`git ls-files` 和 `git check-ignore --no-index`，注明未运行的检查。`tests/test_check_repository.py` 只在内存里替换输入，迁移与只读触发测试会在 `tmp/` 下创建隔离样例。

### 🛠️ 定位和复验

| 报错片段 | 如何处理 |
| --- | --- |
| `expected exact path` | 打开发生错误的文件，按提示核对相对路径和文件名大小写。 |
| `DESIGN.md: docs missing` | 核对真实文件及目录树中的层级与文件名，正文提及不能替代目录项。 |
| `README.md#automatic: expected 18 entries, got 17` | 对照[工程规约](../docs/engineering_standard.md)和技能正文补回遗漏的条目，同时检查另一种语言。 |
| `README.md#active item 3` | 核对第 3 项的加粗标题和链接，项目体检应指向本语言手册的 `#health`。 |

修复后使用相同命令复验，确认原错误消失且退出码为 0。检查不判断译文质量、实际页面排版或技能运行行为。

## 🧪 行为要另验

文件路径正确仍可能写错职责。把提醒改成同义句、放进注释或追加相反指令，结构也可能合法。需要[行为对照](../docs/milestones/M5_PLAN.md#w4)判断效果。可写或接班样例要先确认适用的记录入口，以工具实际返回的记录内容、候选首次读取、失败登记和读回事件断定顺序，再核对前后文件和写入范围。缺少原始事件时只报告能确认的部分。

[核算读取量](../docs/compatibility.md#m5-rule-decisions)时按同题分开记入口、首次选读和重复读取。写入后的读回、补读未返回的部分及版本变化后的重查，不能当作可省的重读。

<a id="project-link-check"></a>

## 🔗 M6 复用一条项目检查

**M6、M7 共用前提**　使用 Python 3.12 或更新版本。从源码根运行原名工具，先准备可写、未跟踪且未重定向的根级 `tmp/`。只使用本仓创建的独立样例，逐层按实际大小写指定路径，不穿过嵌套仓库或 `AGENTS.override.md`。单次检查不要求安装技能。

两组测试只管理自己在本轮创建的目录。开始前确认本机回收站可用，且无人同时使用这些新样例。已有环境提供 `Send2Trash` 时，正常通过后复查目录身份、链接与边界，送入系统回收站并核实原址消失。缺少该可选工具、失败、跳过或中断时保留现场，不自动安装或永久删除。路径被替换或回收未完成须核实后再处理。已有目录及下文手工样例不参与。

要保留成功样例供演示、复验或外部引用，在本次测试进程设置非空 `SWIFT_CYCLE_KEEP_FIXTURES=1`。迁移测试会额外输出 `example` 的相对路径。

对两种命令，0 表示本次没有检查失败或受阻，仍需读具体状态。1 表示检查失败或迁移后已恢复，2 表示受阻或参数无效。M6 另有 3 表示恢复失败，须先核实现场。测试程序本身按测试框架报告成败。

先比较项目**实际引用**和目标版本中**实际使用的接口**，不要按版本号或未引用的模板批量迁移。下面的本地检查把反复出现的“文档移动后仍指向旧片段”变成可复跑的门槛。

1. 在 `tmp/link_example/` 准备隔离副本：`README.md` 中把需验收的链接单独放一行，如 `[Options](manual.md#startup)`。同目录的 `manual.md` 已把该节改为 `## options`，且节内有唯一一行 `contract: custom`。
2. 从源码仓库根运行以下同一命令。旧片段实际不存在，返回 1、报告缺失片段，不写入；在隔离副本把链接改成 `manual.md#options`，再次运行返回 0。维护者可换自己的单个同目录文件名、片段和预期契约，旧例不需要合成授权或证据元数据。

```console
python -I -B -X utf8 tools/project_migration.py tmp/link_example --inspect-link --require custom
python -I -B -X utf8 tests/test_project_migration.py
```

检查器只认一个独占行的本地 Markdown 链接、同目录简单文件名、小写 ASCII 片段及精确二级标题；含围栏或 HTML 等复杂文档不适用，不是通用 Markdown 渲染器。完整文档内部链接仍由本页上方维护工具检查。迁移的 `--apply` 仅是固定隔离样例合约，另外核对恢复点和写入授权；不要用于真实消费者或安装。完整边界见 [M6 计划](../docs/milestones/M6_PLAN.md)。

<a id="project-version-impact"></a>

### 按真实版本差异判断是否迁移

1. **找起点。** 从目标项目自己的 AGENTS、安装或当次加载回执，确认它实际加载的提交／完整包摘要、用到的工作流和已有检查。仅看到标签、文件夹或旧日志不作版本证据。
2. **只比有关差异。** 在有这两个本地对象的源码仓，用 Git 只读命令列出技能包及维护工具的变化；再读跟本项目有关的文件，不复制模板，不据名单改项目。下例是已复查的旧固定源码与 v1.8.0 发布提交；把参数换成项目实际加载版本和拟采用提交。缺对象或缺回执就记未核实，不按名称猜。

```console
git rev-parse ae679f4 a7b9dc2
git diff --name-status ae679f4 a7b9dc2 -- skills/swift-cycle tools/
git diff ae679f4 a7b9dc2 -- skills/swift-cycle/SKILL.md skills/swift-cycle/references/lifecycle-and-closeout.md
```

| 实际使用场景 | 已核实差异与判断 |
| --- | --- |
| 已使用与 v1.8.0 相同的完整包 | 源码交付提交 `4d785c5` 与发布提交 `a7b9dc2` 的技能子树相同。名称变了但生效包内容相同，且外部约定未变，就保留现状。 |
| 只碰到维护仓校验工具的变化 | 新的未结待办核对、回执生成和新中文 TODO 检查在维护仓工具里。如果项目没有显式调用这些入口，不自动迁移或引入工具。 |
| 项目实际用读写接班、授权审查或证据引用 | 旧固定源码也要求独立读账；新入口把回执纳入读账后处理，并要求核对摘要所对应的当前对象。用项目既有接班任务做“先读双账、缺档停、旧摘要不冒充当前”的前后对照，已满足则零改；有不兼容才另列最小授权和恢复点。 |
| 项目只借用一个模板或保留等价正文 | 只验证实际依赖的栏目、跳转、解析程序或接口。仍能用就保留原结构；有冲突、加载来源未知、无权限或无恢复点就停止受影响部分。 |

[上面的链接检查](#project-link-check)只复现一类接口错误，不证明 Swift Cycle 某个真实版本移动过这个演示文件，也不能替代实际加载和授权证据。[M5/W6 的适用范围](../docs/milestones/M5_PLAN.md#w6)记录完整原则。


<a id="one-shot-readonly-check"></a>

## 🧪 M7 外部按次只读检查

先满足[共用前提](#project-link-check)。JavaScript 检查需要 PATH 中可用、位于仓库外的 Node.js，运行 `node --version` 确认。完整测试还需文件系统和当前执行权限支持创建硬链接。若在构造样例时遇到拒绝访问，记录环境受阻和实际运行数，不将未执行的检查计为产品失败或通过。单次事件无需主动创建硬链接。

从源码仓库根运行维护工具，不从目标项目启动。运行包只接受标准输入里的一份事件 JSON，只有 `regression` 触发。外围系统未来可按授权定期发送同样事件，但本工具不注册、保存或调度任何任务。

隔离夹具放在 `tmp/one_shot/`：受信位置的 `policy.json` 由维护者定义，分别把项目名映射到 `{"stack":"python","read_only":true}` 或 `{"stack":"node","read_only":true}`。样例源文件分别放在 `projects/<名称>/main.py`、`projects/<名称>/index.mjs`，事件只引用项目名，不提供路径或命令。示例 `event.json` 的内容是 `{"event":"regression","projects":["py","js"]}`。

```powershell
Get-Content -Raw -LiteralPath 'tmp/event.json' |
    python -I -B -X utf8 tools/readonly_trigger.py --fixtures tmp/one_shot
python -I -B -X utf8 tests/test_readonly_trigger.py
```

- `not_triggered` 不打开项目；`blocked` 是权限、输入或执行条件不足，不能当通过；`complete` 再由 `verdict` 区分通过或语法失败。任一项目受阻时总退出 2，无受阻但有检查失败时总退出 1，否则为 0。逐项目结论仍保留。
- Python 编译源码但不执行，Node 用 `--check`，不加载应用、安装依赖或把输出写进隔离消费者。只支持当前这两个固定检查类型；M7 未验证应用运行、定时触发或长期维护成本。M9 的限时试点另用仓库检查器。见 [M7 计划](../docs/milestones/M7_PLAN.md)。
