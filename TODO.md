# 项目进度与 TODO

> 最近更新：2026-12-09

## 当前进度

**整体目标：**维护一个可移植的单项目工程循环 Skill，帮助项目明确需求、推进工作、核对结果和保留经验。

**当前里程碑：**未划分正式里程碑。项目记录规则已完成源码交付、双机实测和 v1.6.0 稳定发布。

**已达成：**[v1.6.0 稳定版](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.6.0)包含[独立读账](skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)、[问题登记](skills/swift-cycle/references/lifecycle-and-closeout.md#problem-recording-and-deferral)及[项目记录的 Git 默认策略](skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检)，双语 README 的安装命令已同步固定到 v1.6.0。[v1.5.0 交付记录](docs/compatibility.md#release-v1-5-0-and-local-installation-2026-10-28)保留历史依据。

**剩余差距：**桌面实测覆盖显式选择项目级技能的隔离样本。v1.6.0 的常用安装和安装后的宿主加载待授权验证。

## 里程碑总览

未划分正式里程碑，当前按以下事项推进。

## 当前里程碑 TODO

### 交付事项

- [x] 开工或接班时独立核对两类记录，再读取候选、实施或运行验收。离线样本已检查读取顺序和记录缺口。
- [x] 将根级 TODO 整理为共享进度记录，并同步新 Git 项目的 TODO、DEVLOG 和 tmp/ 默认策略。
- [x] 在本仓库和隔离 Git 样例中，确认 TODO 可纳入版本管理，DEVLOG 和 tmp/ 仍被忽略。
- [x] 与 Solis Dev Loop 对齐开工读账时点、问题登记和延期责任。固定两边源码后完成模式 3 接班、独测失败返修、共享 TODO 与接续三个离线场景。
- [x] 两端在 Codex 桌面回合显式选中并实际读取同一套项目级技能。
- [x] 在第二台主机按源侧停点接续，保留已通过阶段和首败证据，先记账再返修。
- [x] 接收端以模式 3 自动从 M2 推进到 M3，两阶段通过后经授权补齐源侧原生回执，读回接收端 Goal 已完成。见[双机验收](docs/compatibility.md#cross-host-joint-acceptance-2026-12-09)。
- [x] 核对 v1.6.0 稳定 Release、远端标签和全部 20 个 Skill 文件的 Git 树身份。

### 已发现问题

- [ ] **待排期**　现行回退说明仍含覆盖安装命令，可能遗留旧包文件。处理时统一为可核对完整文件清单的回退流程。见[回退说明](docs/compatibility.md#current-codex-installation-entry-2026-10-17)。

### 阻塞与待确认

- 常用安装待授权。切换前应核对现有安装并验证备份，在干净目标核对完整包，切换后独立核验宿主加载。

### 本轮工作完成条件

- [x] 共享 TODO 说明当前阶段、未解决问题与后续方向，且与规范及模板一致。
- [x] Git 默认策略与文档校验通过。
- [x] 同版源码的桌面调用、跨机接续和阶段自动推进有实际回执，且已记录收口的补证步骤。

## 下一里程碑

**里程碑：**尚未确定。

**后续方向：**获准后验证固定版的安装与回退准备，再开展切换和宿主验收。覆盖安装残留的流程修订继续单独排期。
