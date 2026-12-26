# M13 实施计划 · GitHub 协作式开发

## 目标与关联

让同一个任务无论在本地还是 GitHub 都能找到唯一的范围和验收条件。接手者能判断哪个提交已检查、哪些动作尚未获准。见[路线图](../ROADMAP.md)和[当前进度](../../TODO.md)。

## 范围、保留项与授权

沿用现有单项目记录。默认本地工作，按需选用 Issue、PR 和 Milestone。保留原有工作区和未结事项，不新增强制模板、命令、安装依赖或常驻任务。本次可提交、推送和创建草稿 PR，不合并，不新建远端 Issue 或里程碑，不更新安装或发布版本。

## 前置条件与依赖

复用 [M10 的第一次协作](M10_PLAN.md#首次-issue--pr-演练)、[M11 的中断恢复](M11_PLAN.md)和 [M12 的停止条件](M12_PLAN.md)。本次以此计划为任务正文，TODO 记录当前停点，PR 链接此处并保留差异和检查结果。

GitHub 行为以[议题关联与关闭](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)、[草稿 PR](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)、[审查](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)和[里程碑](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones)的官方说明为准。自动关闭关键词只在 PR 目标为默认分支时生效，最终状态仍需读回。

## 交付物与文件职责

[技能入口](../../skills/swift-cycle/SKILL.md)按需加载[协作规则](../../skills/swift-cycle/references/lifecycle-and-closeout.md#github-collaboration)。[中文手册](../MANUAL.zh-CN.md#github-collaboration)和[英文手册](../MANUAL.md#github-collaboration)给出可直接使用的请求。[仓库回归](../../tests/test_check_repository.py)保护双语入口与规则位置。

## 实施顺序

1. 核对 M10 的任务正文、两轮返修、合并和关闭记录。区分提交、审查意见、检查通过与实际验收。
2. 补充按需指引，明确唯一正文、分步授权和失败后的恢复。用本地、仅查阅、返修和异常场景复核。
3. 隔离复验拟交付文件，检查未结事项和官方格式。推送后核对草稿 PR 的来源、目标和检查对应的提交。

## 验证与退出条件

- 本地任务在没有 GitHub、远端或登录凭据时仍可独立推进。只读核对不写记录或改变远端。
- 有 Issue 和无 Issue 时均能定位唯一正文。状态冲突或结果不明时保留证据，不重复派发或写入。
- 返修后依据新提交复核。仅在获准时才推送、提审或合并。区分 Issue 关闭、里程碑验收和本地主分支同步。
- 入口、结构、链接、格式及回归通过。交付止于本次草稿 PR，远端状态以 PR 的最新回执为准。

## 风险、恢复与停止条件

误选同名仓库、基线变化或权限不明时暂停相关操作。超时后查询原分支和 PR，先核实写入是否生效。保留本地改动，禁止为获得干净状态而覆盖或丢弃文件。

## 当前状态与下一步

[Issue #1](https://github.com/Solismuchengxue/skill_swift_cycle/issues/1) 保存 M10/W2 范围和验收条件。[PR #2](https://github.com/Solismuchengxue/skill_swift_cycle/pull/2) 的三个提交中，`2d91ae9` 和 `133f34c` 是两次返修。审查记录为评论。合并提交为 `9f37614`，Issue 随后关闭，[M10 里程碑](https://github.com/Solismuchengxue/skill_swift_cycle/milestone/1) 在后续工作完成后才关闭。这三个状态分别核验。

| 情况 | 核对结果与证据范围 |
| --- | --- |
| 只读核对本地计划 | 用四份隔离文档核对安装和回退说明，发现只写了安装步骤。核对过程未调用 Git 或 GitHub，四份文件摘要不变。 |
| 返修后的审查 | PR #2 的评论分别关联 `1091139`、`2d91ae9`、`133f34c`。最终评论对应最后一次返修，未把前次评论沿用为批准。 |
| 任务冲突或写入超时 | 逐条对照规则。计划与 Issue 验收条件冲突时先核实正文。创建结果不明时查原仓库和分支，保留未知，不重复创建。未在远端注入故障。 |
| 只授权草稿 | 逐条对照规则。按原任务链接交付，不改 Issue 和里程碑。即使检查通过，也停在草稿。 |

本地示例是按源码执行的核对，未验证安装后的自动加载。新增回归只检查可点击入口与书面约束。远端交付记录如下。

[PR #8](https://github.com/Solismuchengxue/skill_swift_cycle/pull/8) 初次以草稿交付，以本计划为唯一任务正文，目标为 `main`，未关联待关闭的 Issue，未启用自动合并。已核实首轮提交 `fa5e55d` 与远端一致，13 份文件。本地与 [GitHub Actions](https://github.com/Solismuchengxue/skill_swift_cycle/actions/runs/50618706207) 各通过 109 项，官方技能格式与未结待办对照在本地通过。

终审版本 `c801b0b` 在本地和 [Actions 试合并检查](https://github.com/Solismuchengxue/skill_swift_cycle/actions/runs/50619012811) 各通过 109 项。另获合并授权后，PR #8 合入 `main`（`99cf327`），合并内容与终审版本一致。本地已同步，两端开发分支已清理。未更新安装或发布版本。后续见 [M14 方案](M14_PLAN.md)。
