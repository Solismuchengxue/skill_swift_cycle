# Swift Cycle 仓库执行规则

<a id="repository-purpose"></a>

## 适用范围与权威

本仓维护单项目工程治理技能。意图见[中文首页](README.zh-CN.md)，要求见[工程规约](docs/engineering_standard.md)。复用原文，不另建 BLUEPRINT、PRD 或重复计划。

<a id="source-and-deployment-boundaries"></a>

## 环境与执行入口

规范检出 `F:\60_Infrastructure_and_Operations\02_Skills\skill_swift_cycle`，默认分支 `main`。在根目录[校验](tools/README.md)。换树或接班核对项目根到工作目录的指引（含同层 AGENTS.override.md）、分支和本地记录，同提交也查忽略文件是否带入。

## 工作与同步规则

### Swift Cycle

- 持续采用仓内源码，不以安装副本代替。问答用已知信息，查进度看当前记录与直接证据。显式调用、维护或专项审查读技能入口，按需读参考。只读核查不写入、不运行项目程序。
- 写入、接班或恢复按序执行，不混读、不并行。核对授权、规范和路径，读完[技能入口](skills/swift-cycle/SKILL.md) → 单独只读根级 `TODO.md` 与 `DEVLOG.md` 全文 → 通过后才查正文、差异及返回忽略规则或链接状态的工具。缺档查历史，恢复、补建或修复后独立重读。复用限[同包条件](skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)。
- Git 跟踪 TODO.md，DEVLOG.md、METHODOLOGY.md 和 tmp/ 留本地。写前确认根级 tmp/ 可用且 /tmp/ 忽略生效。可控临时文件放其中，不擅清理。仅用工具或子进程设置减少 C 盘写入，不改全局环境或缓存。只读不创建。不得重建或搬迁 .superpowers/、docs/superpowers/ 及其内容。
- 编辑前读规范入口及 README.md、DESIGN.md、兼容性说明相关段落。链接先查来源与目标锚点，证据不足再扩读。保留用户修改，逐项追溯请求。同步受影响说明、设计及原待办。首败先登记读回再返修。问题归入 TODO 当前里程碑栏，保留四个二级标题。DEVLOG 简记有效经验。

<a id="change-rules"></a>
<a id="naming"></a>
<a id="language-synchronization"></a>

### 编辑约定

- 只改必要的共享核心，入口用指令式、少于 500 行。无已验证兼容需求不加脚本、依赖、生成资产或厂商副本。minimal 可独立使用，知识与状态分离，不强制固定状态或专属流程。
- 项目、仓库、根目录名保留大小写，词间用下划线。技能标识、包目录及调用名用 `swift-cycle`。文件例外见[命名规则](docs/engineering_standard.md#22-目录与命名)，未经授权不迁移。新项目共享意图仅用受跟踪的 docs/BLUEPRINT.md，已有等价来源只映射。审查快照按日期或里程碑冻结。
- 安装、调用、功能或布局变化同步英文 README.md 和中文 README.zh-CN.md。中文术语或文档职责变化同步[中文参考](skills/swift-cycle/references/zh-CN.md)。模板按文件语言填，不复制语言树或整份规范。

<a id="project-governance"></a>
<a id="publishing"></a>

## 授权与停止边界

本仓保留一名 L1 负责人。仅当用户、部门负责人或当前项目规则明确要求时，才设立独立审查者。技能不承担跨项目调度、创建审查者、容量管理、组织验收、外部注册或跨项目运行授权。源码修改不授权变更安装、链接、来源元数据或删除。推送、发布、改变可见性、添加许可、部署、运行、凭据和费用均核实实际授权。

<a id="validation"></a>

## 验证要求

直接按标题读[11. 本包交付检查](docs/engineering_standard.md#11-本包交付检查)和[本仓专项检查](docs/engineering_standard.md#scope-checks)各自正文，再取相关小节并集。范围不明先补查，不省必验项。

获准验证时运行 `tools/check_repository.py --quick-validator <官方 quick_validate.py 路径>`，改校验器重跑回归。审查最终差异及未跟踪文件，执行 `git diff --check` 与 `git diff --cached --check`。发布前另跑 `gh skill publish --dry-run`。

失败定位原例并原样复验。缺工具不自动安装，按规约核对现状并注明未验。宿主声明对照第一方资料。源码、模拟、实际加载、用户操作与发布分别报告，人工核对不抵必验结果。
