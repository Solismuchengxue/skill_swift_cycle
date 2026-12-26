# 项目进度与 TODO

## 当前进度

> **[M14 真实项目验证](docs/milestones/M14_PLAN.md) · 交付验收通过**　七轮复盘后停止主动观察。追加交接修复后[共 15 项](docs/milestones/M14_PLAN.md#current-candidates)，P1 有 10 项，P2 有 5 项。
>
> **已验范围**　[六组情境](docs/milestones/M14_PLAN.md#candidate-validation)覆盖 15 项。结构、官方格式和 112 项回归通过。已核对远端提交、[两台维护机的安装与首台的两种交接实测](docs/compatibility.md#handoff-menu)。实际维护收益未验证。

**整体目标**　让单个项目从需求确认、设计和实施走到可复查的验收，在保留工程经验的同时减少重复维护。

**当前交付**　M14 源码及检查结果见 [PR #10](https://github.com/Solismuchengxue/skill_swift_cycle/pull/10)。两台维护机均使用 `0eea64f` 的技能包。[公开版 v1.9.0](docs/compatibility.md#codex-user-installation-verification-2026-12-20) 不含交接。

## 里程碑总览

完整依赖与退出条件见[路线图](docs/ROADMAP.md)。

<details>
<summary>M1–M13 的交付结果与验收范围</summary>

| 里程碑与状态 | 预期结果与当前进展 |
| --- | --- |
| [M1 架构图绘制与工具选型](docs/milestones/M1_PLAN.md)<br>已完成 | [绘图选型](docs/milestones/M1_PLAN.md)确定新架构图默认采用原生 SVG，保留既有图源 |
| [M2 Codex 原生能力适配](docs/milestones/M2_PLAN.md)<br>已完成 | [已确认必须保留的检查](docs/milestones/M2_PLAN.md#当前状态与下一步) |
| [M3 工程循环轻量化](docs/milestones/M3_PLAN.md)<br>已完成 | [候选评估](docs/milestones/M3_PLAN.md#当前状态与下一步)分别记录 W6 与审查后候选的结果 |
| [M4 项目体检与持续治理](docs/milestones/M4_PLAN.md)<br>已完成 · v1.8.0 | [九个工作包](docs/milestones/M4_PLAN.md#当前状态与下一步)均已验收，覆盖体检、增量检查、授权修正与专业判断提醒 |
| [M5 技能自检与升级](docs/milestones/M5_PLAN.md)<br>已完成 · v1.8.0 | [五组对照](docs/compatibility.md#m5-rule-comparison)后保留完整技能，补强[仓库校验](tools/README.md)。原五项复验通过，完整包两轮各通过 96 个场景 |
| [M6 项目版本跟进](docs/milestones/M6_PLAN.md)<br>隔离验收通过 | 按项目影响决定迁移，复用工程检查。需要 M5 的适用范围和差异证据 |
| [M7 自动化与规模化验证](docs/milestones/M7_PLAN.md)<br>按次隔离验收通过 | 验证外部只读触发及多类项目回归。需要可重复的单项目检查和恢复流程 |
| [M8 能力产品化与实际接入](docs/milestones/M8_PLAN.md) · 本仓试点通过 | 验证真实用户调用、修正和复查的收益 |
| [M9 持续治理与自动化闭环](docs/milestones/M9_PLAN.md) · 限时试点通过 | 限时外部调度已撤销，未验证长期运行 |
| [M10 工程质量自动化](docs/milestones/M10_PLAN.md) · 已完成 | 工具与测试分离、README 入口、Lint 和持续集成，试走首个 Issue → PR |
| [M11 任务交接与连续性](docs/milestones/M11_PLAN.md) · 已合入 main | 完整并入交接命令，验证唯一接班和来源归档 |
| [M12 目标驱动持续迭代](docs/milestones/M12_PLAN.md) · 已合入 main | 已验证持续推进、暂停、人工接管和恢复 |
| [M13 GitHub 协作式开发](docs/milestones/M13_PLAN.md) · 已合入 main | 保持本地可用，协作时明确任务出处、交付权限和复核依据 |

</details>

## 当前里程碑 TODO

### 交付事项

- [x] 结束三项目主动观察，保留各轮证据。用户决定先迭代，后续有需要再查项目历史。
- [x] 首批调整 10 项规约、补充 4 项示例，追加第 15 项交接修复后共 11 项规约、4 项示例。覆盖原待办、过期指引和接手入口。
- [x] 复核[目录职责](docs/milestones/M14_PLAN.md#directory-scope)与[资源分发](docs/milestones/M14_PLAN.md#assets-scope)、[文档交接](docs/milestones/M14_PLAN.md#document-alignment)、[界面表达](docs/milestones/M14_PLAN.md#adaptive-visuals)与真实操作边界，运行仓库检查。
- [x] 推送源码 `0eea64f`，在一台维护机核验 21 个文件、安装来源、原生发现和真实回合加载。
- [x] **纯文本与菜单交接实测**　两组各创建一个接班，确认接收后仅归档对应测试来源，再独立读取项目记录。带反引号的消息未派发，菜单链接中的重复分隔符未阻止交接。实测结束后按另行授权归档两个测试接班，保留原失败聊天。
- [x] **第二台维护机**　已核对新旧包各 21 个文件、恢复点和两次原生发现。仅首台实测了聊天交接。

### 里程碑完成条件

按 [M14 退出条件](docs/milestones/M14_PLAN.md#验证与退出条件)分别判断源码交付和真实效果。同项目的遗漏、重复操作和维护成本尚缺完整对照，保留未验证。

### 已发现问题

- [x] **M14 验收**　已移除计划末尾过期的继续观察要求。15 项均能从六组情境定位到相应规约或示例。保留历史对照条件，未推算维护收益。

- [x] **M14 P1 · 15**　旧版将技能链接漏判，未派发也未归档。修复前两项新增检查失败。两端已统一核对原始消息，原样本离线比对和首轮 20 项交接专项通过。另加原始回合核验，21 项专项通过。保留原聊天。[菜单实测范围](docs/compatibility.md#handoff-menu)另计。

- [x] **命令复制**　双语首页原先把命令嵌在段落中，新增独立行检查首次失败。改版后两份首页和两份手册均可单独复制命令。四处渲染检查及带反引号的反例通过。

- [x] **M14 首次复验**　全量回归首次退出码为 1。原命令复现时运行 98 项，只读触发组创建硬链接被拒绝（WinError 5）。在支持硬链接的本机环境用原命令复验，109 项通过。候选 01 的链接已由职责总览改到目录示例，14 项均已核对目标章节。
- [x] **M14 版本说明**　双语手册原来仍用观察阶段表述，现已核对中英文入口，明确区分本地源码、实际加载和效果验证。

- [x] **本仓文档自查**　[现行候选](docs/milestones/M14_PLAN.md#current-candidates)已集中，退出条件改为本阶段的真实任务对照。已核对维护记录分组、[安装与源码边界](docs/compatibility.md#status)和旧待办保留情况。[分类调整依据](docs/milestones/M14_PLAN.md#docs-review)

### 跨阶段跟进

- [ ] 实际使用中遇到派发未决、归档拒绝或中断恢复时，沿原收据核验并记录，不重复派发或归档。
- [ ] 工程维护跟进：GitHub 提示三个 Actions 组件声明 Node.js 20、实际使用 24。评估升级并复验，不影响本次已通过的回归。
- [ ] **用户级桌面点选补证**　通过桌面 `@` 菜单实际点选，保留标签及发送后的回合证据，核对入口和版本。单独记录预填提示的显示情况。

### 阻塞与待确认

消息和加载回执无法还原桌面点选过程或预填显示。异常恢复另核。隔离故障回退演练已取消，未执行。保留[更新与回退指引](docs/compatibility.md#codex-installation-and-rollback)及已核对的旧包。

## 下一里程碑

后续里程碑尚未确定。根据 [M14](docs/milestones/M14_PLAN.md) 的实际结果再调整[路线图](docs/ROADMAP.md#依赖与推进顺序)。
