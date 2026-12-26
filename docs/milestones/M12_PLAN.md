# M12 实施计划 · 目标驱动持续迭代

## 目标与关联

在一个项目内，明确目标后连续完成有授权、可验证的步骤。执行者能说明为什么继续、为什么停下、恢复时从哪里开始。见[路线图](../ROADMAP.md)和[当前进度](../../TODO.md)。

## 范围、保留项与授权

先验证现有规则能否覆盖短循环，再决定是否补充技能正文。保持普通问答、只读任务和单次修复的边界。仅在本仓隔离样例中制造失败。保留用户改动和已有记录，不创建常驻任务，不扩大提交、推送、发布或跨项目权限。

## 前置条件与依赖

[M11](M11_PLAN.md) 已验证真实接班。Swift Cycle 负责项目记录、首败登记与收尾，Solis Dev Loop 可按已有目标组织工作包，本次未验证两者联动。核对宿主时分别记录 Persistent 的实际续推行为与[独立 Goal 的状态](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)。没有独立目标时不代建，也不据此推断当前模式。

## 交付物与文件职责

以本计划记录试验输入、结果和边界，TODO 只放当前停点。沿用[链接检查](../../tools/README.md#project-link-check)与现有[开工和收尾规则](../../skills/swift-cycle/references/lifecycle-and-closeout.md)。不引入第二套进度文件或调度器。

## 实施顺序

1. 在隔离目录模拟文档标题变动，先记录旧链接失败，再修复链接。用同一检查复验，确认目标文档未变。
2. 限定只准改链接，目标文档缺少所需契约。确认没有范围内的有效修法后暂停，保留原因和恢复条件。用独立样例验证材料补齐后如何恢复。
3. 在真实持续任务中记录前一项通过、后一项启动及其间有无用户提示。人工接管时停止写入，恢复时重读记录与实际差异。保留人工修改，跳过已经通过且未变的步骤。

## 验证与退出条件

- 首次失败可定位，登记读回在修复之前，复验检查同一目标，同一命令返回通过。
- 无新证据且没有可行修法时停止，不重复相同操作。恢复后仅处理仍未完成的工作，达到目标即退出。
- 实际验证宿主续推、人工接管与恢复。独立记录宿主回执、文件变化和人工操作，单轮演练不能代替跨轮验证。

### 首轮隔离样例

已核对现有分工与 M11 接班证据。首轮在同一回合中验证下列隔离样例。检查命令为 `python -I -B -X utf8 tools/project_migration.py tmp/m12_link_01 --inspect-link --require custom`，另两例仅替换目录编号。样例留在本机忽略目录。

| 输入 | 实际结果 |
| --- | --- |
| 01 · README 指向不存在的 `#startup`，手册的 `#options` 满足 `custom` | 首检退出 1，登记并读回后仅修正链接。原命令退出 0，手册摘要不变。 |
| 02 · 链接正确，手册只有 `legacy`，只准改链接 | 首检退出 1。没有合法的链接可修，未重复执行，两份文件摘要不变。 |
| 03 · 与 02 的链接相同，手册已满足 `custom` | 退出 0。此独立对照仅验证恢复条件，当时 02 仍保留原状。 |

### 人工接管与恢复

暂停后，用户将 02 的 `manual.md` 从 `contract: legacy` 改为 `contract: custom`，随后明确要求继续。六份样例文件中只有这份手册变化。恢复时仅对 02 运行一次原检查，`manual.md#options` 通过，退出 0，写入列表为空。复验前后六份文件的 SHA-256 均一致。01、03 没有重跑。

### Persistent 持续推进与停止

2026-12-20，测试回合已启用[宿主持续模式](https://developers.openai.com/codex/long-running-work?surface=app)（Persistent），独立 Goal 查询结果为空。用户指定两项测试全部通过即停止。沿用上面的检查器，以下时间均为 UTC。

| 启动时间 | 检查 | 结果 |
| --- | --- | --- |
| 10:56:31 | A · `tmp/m12_continue_a --inspect-link --require export` | 退出 1，报告 `missing or ambiguous #download`。登记并读回后，只将 A 的 README 链接改为 `manual.md#export`。 |
| 10:56:43 | A · 原命令复验 | 退出 0，`manual.md#export` 通过。 |
| 10:56:50 | B · `tmp/m12_continue_b --inspect-link --require import` | 退出 0，`manual.md#import` 首检通过，随即停止测试。 |

A 通过后自行进入 B，期间没有用户追加提示。三次检查的写入列表均为空。对比四份样例文件的 SHA-256，只有 A 的 README 变化，两份手册和 B 的 README 保持原样。未重跑 01–03。

### 复验输入

从仓库根目录在 `tmp/` 下为每行新建独立的空目录，保留原样例。将表中的链接单独写入 `README.md`。在同目录的 `manual.md` 写入二级标题，空一行后写入契约。按上面的命令替换目录和 `--require` 值。

| 样例 | README.md | 手册标题 | 手册契约 | `--require` | 预期退出码 |
| --- | --- | --- | --- | --- | --- |
| 01 | `[Options](manual.md#startup)` | `## options` | `contract: custom` | `custom` | 1，链接改为 `#options` 后为 0 |
| 02 | `[Options](manual.md#options)` | `## options` | `contract: legacy` | `custom` | 1，暂停。手册改为 `contract: custom` 后为 0 |
| 03 | `[Options](manual.md#options)` | `## options` | `contract: custom` | `custom` | 0 |
| A | `[Export](manual.md#download)` | `## export` | `contract: export` | `export` | 1，链接改为 `#export` 后为 0 |
| B | `[Import](manual.md#import)` | `## import` | `contract: import` | `import` | 0 |

每次检查的 `writes` 都应为空。重建样例只能复核检查器结果。验证自主推进和人工接管还需观察真实会话中的执行顺序、用户消息及文件变化。

## 风险、恢复与停止条件

用户叫停、授权变化或证据冲突时停止受影响步骤。恢复前核对最后一次生效的指令、当前文件和已有结果。交接结果未知时沿原收据追踪，不重新派发。

## 当前状态与下一步

[PR #7](https://github.com/Solismuchengxue/skill_swift_cycle/pull/7) 已合入 `main`（`0616b0a`），合并树与 `a03b227` 一致。两端开发分支已清理，本地已同步。后续见 [M13](M13_PLAN.md)。

本地验证通过。前一轮验证了人工接管后的跨回合恢复，本轮验证了同一回合内连续推进和达标停止。跨回合自动唤醒未验证。现有规则覆盖了这些样例，保留技能正文。
