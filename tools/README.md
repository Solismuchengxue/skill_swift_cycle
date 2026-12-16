# 源码仓库校验

维护者在仓库根目录运行。[技能安装包](../skills/swift-cycle/)和使用它的项目都不需要这些工具。校验不运行示例项目，不访问外部链接，不安装依赖，不改写输入。

## 🧰 运行

使用已有的 Python 3.12 或更高版本、Mistune 3 和 PyYAML 6。已经验证的组合是 Python 3.12.16、Mistune 3.2.1、PyYAML 6.0.1。Git 检出还需要可用的 Git 命令。

```console
python -I -B -X utf8 tools/check_repository.py
python -I -B -X utf8 tools/test_check_repository.py
git diff --check
git diff --cached --check
```

第一条命令可单独核对结构。完整验证须追加 `--quick-validator`，修改校验器时同时运行第二条命令。

- `--quick-validator` 指定本机可信的官方 `quick_validate.py` 路径。完整包检查需要此项，省略时明确显示未运行。
- `--root` 指定另一份完整的 Swift Cycle 源码目录。副本没有 `.git` 时会明确标出 Git 检查不适用。

保护候选分两步。先在可信起点加 `--print-manifest`，单独输出包内相对路径与 SHA-256 的 JSON 对象，保存到包外。再用 `--baseline` 指定这份清单核对候选。摘要按原始字节计算，换行转换也会报告差异。不要在候选变化后重新生成对照依据来消除差异。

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

下列命令各自只处理一份草稿，不运行整仓校验，也不会写入项目。输入使用 UTF-8。

```console
python -I -B -X utf8 tools/check_repository.py --prepare-evidence tmp/receipt.json tmp/result.md
python -I -B -X utf8 tools/check_repository.py --new-todo tmp/TODO.draft.md
```

- **运行证据**　将 `--show-receipt` 输出的首行 JSON 单独保存。说明只写判断与用途，可以提到字段名。工具从回执生成 `run_id`、`exit` 和四个摘要。说明里给这些字段赋值（如 `exit=0`）或手抄完整哈希会被拒绝。工具核对字段缺失、重复和摘要差异，支持记录失败。摘要吻合仍需另核来源及程序原件。
- **新建 TODO**　只对采用[标准栏目](../docs/engineering_standard.md#4-固定模板)的新中文草稿使用。检查一个一级标题、四个二级栏目的顺序、正文和模板占位。表头和空行不能充当正文。没有里程碑就删表写明现状。内容是否准确、谁有权补建仍需另核。已确认的等价记录保留原结构。
- **接入范围**　写入方只在检查成功后采用核过的内容，再从磁盘读回。安装技能不会自动调用这些命令。见[隔离实测](../docs/compatibility.md#m5-prewrite)。

## 🔎 能查什么

- **本地链接**　检查 Markdown、表格及 HTML 中的路径、大小写、图片、片段和重复显式锚点。只为通用 README 模板的已知 URL 槽位留例外。外网可达性和页面效果需另验。
- **规约表**　对照[文档分工](../docs/engineering_standard.md#3-文档分工与引用)和[职责表、条件表](../skills/swift-cycle/references/document-profiles.md)。先按层级、同层按文件名排序。两表都要有 `tmp/`，条件表允许只列适用项。检查职责行链接的模板是否匹配，例如 PRD 误链到已存在的 SAD 也报错。图片地址不能充当跳转。
- **模板栏目**　核对单个 H1 和标题层级。从[工程规约](../docs/engineering_standard.md#4-固定模板)取十份核心模板的 H2 顺序，同步核对本仓库的 TODO、DESIGN、路线图和正式计划。代码和教学注释中的标题不计入正文。已有项目的等价来源仍按实际职责判断。
- **双语速查**　按组和行核对示例数量、读写范围、版本标记和引用，检查自动执行、预览和开发路线导航。译文含义和相同属性的任务错配仍需人工复核。
- **入口和版本**　核对 YAML 类型、显式调用策略、入口少于 500 行、六份参考从入口可达、统一规约六章两表。保护精确文件名及内容用 `--baseline`。
- **记录跟踪**　检查根级 TODO 已跟踪且不忽略，DEVLOG、METHODOLOGY、tmp 已忽略且未跟踪。恢复历史与实际读写另验。

`check_repository.py` 退出码为 `0` 表示所运行的结构检查通过，`1` 表示检查发现问题，`2` 表示工具缺失或命令用法有误，`3` 表示指定输入文件或目录不存在。复验时保留原例。依赖暂缺可按上述范围逐项对照磁盘文件、[核准栏目](../docs/engineering_standard.md#4-固定模板)、`git ls-files` 和 `git check-ignore --no-index`，注明未运行的检查。自动测试只在内存里替换输入。

## 🧪 行为要另验

文件路径正确仍可能写错职责。把提醒改成同义句、放进注释或追加相反指令，结构也可能合法。需要[行为对照](../docs/milestones/M5_PLAN.md#w4)判断效果。可写或接班样例要先确认适用的记录入口，以工具实际返回的记录内容、候选首次读取、失败登记和读回事件断定顺序，再核对前后文件和写入范围。缺少原始事件时只报告能确认的部分。

[核算读取量](../docs/compatibility.md#m5-rule-decisions)时按同题分开记入口、首次选读和重复读取。写入后的读回、补读未返回的部分及版本变化后的重查，不能当作可省的重读。
