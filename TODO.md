# 项目进度与 TODO

> 最近更新：2026-12-14

## 当前进度

**整体目标：**让单个项目从需求确认、设计和实施走到可复查的验收，在保留工程经验的同时减少重复维护。

**当前位置：**[M3 工程循环轻量化](docs/milestones/M3_PLAN.md)已完成。[v1.7.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.7.0) 汇集 M1–M3 成果。交付审查提出的三项问题已修正，同版技能包通过[十个场景复验](docs/compatibility.md#candidate-record-recheck)，发布后完成[双机用户级安装、原生发现和回合加载核对](docs/compatibility.md#codex-user-installation-verification-2026-12-14)。

**此前交付：**[v1.6.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.6.0)已交付[独立读账](skills/swift-cycle/references/lifecycle-and-closeout.md#work-start-and-handoff)、[问题登记](skills/swift-cycle/references/lifecycle-and-closeout.md#problem-recording-and-deferral)和[记录跟踪策略](skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检)。已完成项目级[双机联验](docs/compatibility.md#cross-host-joint-acceptance-2026-12-09)及用户级[安装与原生发现核对](docs/compatibility.md#codex-user-installation-verification-2026-12-09)。联验中的阶段编号属于合成项目。

**剩余差距：**在桌面菜单实际点选用户级技能，核对该回合绑定的路径及加载结果。

## 里程碑总览

完整依赖与退出条件见[路线图](docs/ROADMAP.md)。

| 里程碑 | 预期结果 | 状态 | 完成依据或剩余差距 |
| --- | --- | --- | --- |
| M1 | 架构图绘制与工具选型 | 已完成 | [绘图选型](docs/milestones/M1_PLAN.md)确定新架构图默认采用原生 SVG，保留既有图源 |
| M2 | Codex 原生能力适配 | 已完成 | [已确认必须保留的检查](docs/milestones/M2_PLAN.md#当前状态与下一步) |
| M3 | 工程循环轻量化 | 已完成 | [候选评估](docs/milestones/M3_PLAN.md#当前状态与下一步)分别记录 W6 与审查后候选的结果 |

## 当前里程碑 TODO

### 交付事项

- [x] **按需汇报（未发布）**　[源码指引](skills/swift-cycle/SKILL.md#图示验证与交付)已区分简单答复和复杂交付。七个场景完成静态对照，读账、问题登记、验收和授权要求保留。未实测模型表现。
- [x] **新版候选复验**　用同一份 20 文件技能包完成十次独立执行，核对读账顺序、写入范围与验收结果。

- [x] **README 展示**　[模板](skills/swift-cycle/templates/README.md)已补界面预览与开发路线。双语入口、三个阶段导航、宽窄屏跳转与原图查看均已复核。
- [x] W1 固定四种授权和三次接班样本，区分记录核对、参考读取及文档写入。
- [x] W2 在本仓库按真实里程碑整理维护经验，保留原记录与证据。
- [x] W3 四次接班核对缺档停止、失败登记、返修复验和新需求补读。
- [x] W4 核对探索与正式失败的区别、问题回流、延期责任和按变化同步。
- [x] W5 落实新架构图默认原生 SVG，核对 UML 语义、渲染与已有图源保留。
- [x] W6 固定 20 文件候选，核对十次独立执行和图稿，完成[交付评估](docs/milestones/M3_PLAN.md#当前状态与下一步)。

### 已发现问题

- [x] **校验同步**　首轮两项规约检查未通过，补回缺项和等价账本保护后原 13 项全过。M3 统计行改用任务名区分工作包，八章和 W1–W6 顺序复核通过。
- [x] **M3 读取量口径**　[W6 复算](docs/milestones/M3_PLAN.md#当前状态与下一步)已包含路径、折行与锚点。登记和返修分别减少 9.1% 和 10.6%。原始回执保留。
- [x] **工作树接续**　[自动维护](skills/swift-cycle/references/document-profiles.md#本地记录与初始化预检)不能覆盖历史。已验证缺档时暂停、恢复后重新独立读账，从未建立的记录仍可按授权补建。
- [x] **初始化授权**　[仅初始化](skills/swift-cycle/references/adoption-and-routing.md#两层显式性)交付有效双记录，未新增绑定或开启自动维护。仅持续采用时沿用既有合并账本。

- [x] **W3 回执复核**　已区分命令与文件修改事件，原始回执复核通过。
- [x] **M3 进度同步**　已清除旧阶段重复标题并补齐 M2 计划直达链接。四章结构、导航和原有待排期事项复核通过。
- [x] M2 已处理的读账顺序、入口核对、接续版本与等待恢复问题，保留在 [M2 实施计划](docs/milestones/M2_PLAN.md)及其关联实测记录中。

- [x] **工作树指引**　已补充[托管工作树复制和指引优先级](docs/compatibility.md#codex-m2-boundaries)，接班先核对实际生效的指引及记录入口。本次核对官方说明和本地文档，未新增桌面建树实测。
- [x] **验收状态**　路线图、M3 计划与双语入口已按实际验证范围同步，移除已取消的演练待办。
- [x] **用户级回合加载**　两台主机均通过显式技能路径完成 GPT‑6.3 Astra 只读回合，技能引用、正文检验和安装清单一致。
- [ ] **用户级桌面点选补证**　通过桌面 `@` 菜单实际点选，保留标签及发送后的回合证据，核对入口和版本。单独记录预填提示的显示情况。

隔离故障回退演练已取消，未执行。保留[更新与回退指引](docs/compatibility.md#codex-installation-and-rollback)及已核对的旧包。

### 阻塞与待确认

M2 未验证桌面自动预填、自动唤醒和跨回合恢复。v1.7.0 的本地复验不覆盖这些行为。

### 本轮工作完成条件

- [x] 同类接班任务减少无关读取，必要检查、问题责任与最终验收均保留。
- [x] 验证绘图选型实施效果，完成 v1.7.0 候选评估。

## 下一里程碑

尚未安排 M4。
