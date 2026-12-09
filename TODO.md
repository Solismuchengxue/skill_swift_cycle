# 项目进度与 TODO

> 最近更新：2026-12-09

## 当前进度

**整体目标：**维护一个可移植的单项目工程循环 Skill，帮助项目明确需求、推进工作、核对结果和保留经验。

**当前里程碑：**未划分正式里程碑。项目记录规则已完成源码交付、双机实测、v1.6.0 稳定发布与双机安装。

**已达成：**[v1.6.0 稳定版](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.6.0)包含[独立读账](skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)、[问题登记](skills/swift-cycle/references/lifecycle-and-closeout.md#problem-recording-and-deferral)及[项目记录的 Git 默认策略](skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检)，双语 README 的安装命令已同步固定到 v1.6.0。[v1.5.0 交付记录](docs/compatibility.md#release-v1-5-0-and-local-installation-2026-10-28)保留历史依据。

**剩余差距：**用户级安装已通过原生发现，桌面标签点选及回合内加载尚未重测。更新后的回退流程仍缺故障回切证据。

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
- [x] 两台维护机的 v1.6.0 用户级安装均已核对完整包、旧版备份及唯一启用入口，原生发现错误为零。见[安装验收](docs/compatibility.md#codex-user-installation-verification-2026-12-09)。

### 已发现问题

- [x] **文档已修正**　现行回退指引改为旁路验证、保全切换和宿主复核。历史覆盖演练保留。见[更新与回退](docs/compatibility.md#codex-installation-and-rollback)。
- [ ] **待另证**　新版回退流程的隔离故障演练尚未执行。真实回切按实际需要另行授权和验收。

### 阻塞与待确认

- 当前无阻塞。

### 本轮工作完成条件

- [x] 共享 TODO 说明当前阶段、未解决问题与后续方向，且与规范及模板一致。
- [x] Git 默认策略与文档校验通过。
- [x] 同版源码的桌面调用、跨机接续和阶段自动推进有实际回执，且已记录收口的补证步骤。

## 下一里程碑

**里程碑：**尚未确定。

**后续方向：**安排回退验证时先做隔离故障演练。用户级桌面点选按实际需求补证。
