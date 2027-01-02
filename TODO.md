# 项目进度与 TODO

## 当前进度

> **稳定维护 · 常规待办为零**　v2.3.0 包含多根目录交接和聊天演示规则。发布状态与安装核验见[版本记录](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v2.3.0)。未实发交接或归档。独立 API 关闭。

[Swift Cycle v2.2.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v2.2.0) 已发布。[PR #28](https://github.com/Solismuchengxue/skill_swift_cycle/pull/28) 通过 [Windows CI](https://github.com/Solismuchengxue/skill_swift_cycle/actions/runs/52575750969)，合入 `0e4aee8`。两台 Windows 主机均已[备份、更新并复验](docs/compatibility.md#codex-user-installation-verification-v2-2-0)。[桌面操作与回退](#阻塞与待确认)另列。[交接异常](#跨阶段跟进)按事件处理。

**适用范围**　维护单项目从需求到验收的工程循环。遇到实际问题再查任务切换、命令权限、用量和临时材料去向，保留使用项目现场。真实验收错配案例仍缺，静默刷新、压缩后恢复、系统性执行效果与 Token 收益未验证。

## 里程碑总览

[路线图](docs/ROADMAP.md#阶段结果与退出条件)列明阶段依赖与退出条件。下表直达各阶段原件，验收结论限当时版本。

| 计划 | 阶段结果与范围 |
| --- | --- |
| [M1 绘图](docs/milestones/M1_PLAN.md) · [M2 宿主](docs/milestones/M2_PLAN.md) · [M3 轻量化](docs/milestones/M3_PLAN.md) | 新架构图优先原生 SVG，保留既有图源。验证接续和授权，原候选与复验分别计量。 |
| [M4 体检](docs/milestones/M4_PLAN.md) · [M5 升级](docs/milestones/M5_PLAN.md) | v1.8.0 完成九包体检、五组对照和[两轮各 96 例整包验证](docs/compatibility.md#m5-evidence-review)。 |
| [M6 迁移](docs/milestones/M6_PLAN.md) · [M7 触发](docs/milestones/M7_PLAN.md) · [M8 接入](docs/milestones/M8_PLAN.md) · [M9 调度](docs/milestones/M9_PLAN.md) | 迁移与按次触发通过隔离验收。本仓试用通过，限时调度已撤销，长期运行未验。[v1.9.0](docs/compatibility.md#codex-user-installation-verification-2026-12-20) 不含交接。 |
| [M10 工程质量](docs/milestones/M10_PLAN.md) · [M11 交接](docs/milestones/M11_PLAN.md) · [M12 持续推进](docs/milestones/M12_PLAN.md) · [M13 协作](docs/milestones/M13_PLAN.md) | 已合入测试与 CI、唯一接班、目标暂停和恢复、GitHub 授权与交付复核。 |
| [M14 项目复盘](docs/milestones/M14_PLAN.md) · [M15 上下文](docs/milestones/M15_PLAN.md) | M14 已交付，净收益未验。M15 [原整体验收未通过](docs/milestones/M15_PLAN.md#m15-acceptance)，后续自主开工仅通过一例。 |
| [M16 增量](docs/milestones/M16_PLAN.md) · [M17 适配](docs/milestones/M17_PLAN.md) · [M18 命令](docs/milestones/M18_PLAN.md) | 本仓增量与隔离验证通过，保留全量检查。采用仅部分验证。命令、自然语言与权限边界通过本机抽验。 |
| [M19 按需加载](docs/milestones/M19_PLAN.md) · [M20 任务切换](docs/milestones/M20_PLAN.md) · [M21 首次使用](docs/milestones/M21_PLAN.md) | 本机抽验和双语试填通过，真实用量收益未验。新读者独立试用已取消。入口缺段见[跨阶段跟进](#跨阶段跟进)。 |
| [M22 职责](docs/milestones/M22_PLAN.md) · [M23 推进](docs/milestones/M23_PLAN.md) · [M24 证据](docs/milestones/M24_PLAN.md) · [M25 API](docs/milestones/M25_PLAN.md) · [M26 集成](docs/milestones/M26_PLAN.md) | [v2.0.0 双机交付](docs/compatibility.md#codex-user-installation-verification-2026-12-29)。宿主协作，按需 Node.js 核验。四项旧技能退役后补完原排除项目的绑定。保留账目与恢复点，双协议只验离线，未实付。 |
| [M27 权限](docs/milestones/M27_PLAN.md) · [M28 入口](docs/milestones/M28_PLAN.md) · [M29 复用](docs/milestones/M29_PLAN.md) | [v2.1.0 双机交付](docs/compatibility.md#codex-user-installation-verification-v2-1-0)。保留旧用法、离线账目互读与[同题对照限制](docs/milestones/M29_PLAN.md#native-pairs)。 |
| [M30 维护](docs/milestones/M30_PLAN.md) | [PR #26](https://github.com/Solismuchengxue/skill_swift_cycle/pull/26) 消除组件运行时警告。十项去向和九项[后续决定](docs/milestones/M30_PLAN.md#maintenance-decision)已核对。 |

## 当前里程碑 TODO

### 稳定维护

- [x] **聊天演示**　区分项目只读与严格禁写，按需选择表达形式，保留正式工程图与验收要求。用双机实际项目复核。 已核对[回复边界](skills/swift-cycle/SKILL.md#readonly-commands)、双机全局规则及两个历史案例。Python 206 项、Node.js 81 项和官方格式检查通过。未验客户端点选或自动触发率。

- [x] **多根目录交接**　[项目核验](skills/swift-cycle/references/lifecycle-and-closeout.md#项目核验)比对同一主机、项目 ID、主目录、双方实际工作目录和完整根集合。原始授权、派发和归档对账保留。[双机只读复验](docs/compatibility.md#status)、Python 205 项、Node.js 81 项和官方格式检查通过。

- [x] **临时材料复核**　原有 212 个证据路径均可达。M15 的 58 处现场重建后，七个原始离线脚本通过。另复算 20 处历史副本和 338 份索引，封存清单无新增缺失。计入恢复材料后，`tmp/` 逻辑量从 396.26 降至 260.56 MiB，未测磁盘释放量。

- [x] **样例保留**　两组 Python 测试原来每次都留目录。[调整收尾](tools/README.md#project-link-check)后连续两轮各 203 项通过，补反例后两组直跑 28、14 项通过。异常、指定留样或缺少回收工具时保留。
- [x] **存量复核**　951 个 Node 样例、112 个 Python 样例和 22 个截图用浏览器目录已送入回收站。逐个比对原位置、标识与内容，保留两次 Node 首败、日志引用、近期样例和七对异常现场。原有 198 个本地证据路径均可达。
- [x] **记录与文档**　保留四栏、30 份计划、首败、未验和取消条件。维护记录保留全部原始链接目标，完整读账规则不变。路线图指向 v2.2.0 复验，规约校正 2.1 发布状态，兼容性说明前置现行范围与回退。
- [x] **治理首检**　补查本地维护记录时只识别静态 id，误报 M5 W6 的 `#case-V19`。两页按片段选取数据，补查四个路由和对应记录均唯一，原例通过。历史网页未改。
- [x] **历史分支**　十对分支均有同提交的已合并 PR，移除后两端主线、15 个标签和历史提交完整。M11 储藏与 `ed49361` 同树，另存并验证恢复包后移除。
- [x] **治理复验**　扫描后再核目录身份，替换和回收残留反例均通过。两种 Python 发现方式各 204 项，Node.js 24.24.0、25.2.1 各 77 项，均未新增样例目录。整仓、受影响文档、官方格式和恢复点复核通过，技能包与 v2.2.0 一致。
- [x] **v2.2.0**　[发布清单](docs/compatibility.md#fixed-version-delivery)与 28 文件安装核对通过。两台主机各两次唯一启用、显式加载、离线核验通过。两机八个项目的既有案例仅作回放。入口与两节必读正文为 22,815 字节（UTF-8、LF），不据此推算 Token。
- [x] **核验目录首检**　Node.js 25.2.1 的 `config is a snapshot` 通过却遗留目录，空目录也复现。[等待回收并检查原址](tests/workspace.mjs)后两例通过，Node.js 24.22.1 和 25.2.1 各 77 项无新增，两次首败现场保留。

### 已发现问题

- [x] **多根交接回归首检**　Node.js 25.2.1 全组 80/81，沙箱拒绝第 72 项创建硬链接（EPERM）。交接专项单跑 24 项通过，主机原命令复验 81 项通过。

- [x] **双根项目停在派发前**　旧规则与 Windows 后备都要求唯一根。候选支持维护目录和运行目录并列，宿主主目录不能由根序推定。未重放原命令，未创建接班。

- [x] **收敛首检**　清单缺括号、核验副本误展开正则，分别修正后解析通过。演练路径补齐 `tmp/` 后复核 166 个 Git 目录，单存 13 份索引差异。
- [x] **回放首检**　首次对照混用两版指引。按轮次取原件后，发现 Git 检查刷新六份索引，暂存内容相同。双样本复现后仅对子进程关闭自动刷新，七项原检查和重建前后字节核对通过。
- [x] **回收复核**　回收站清理前已核实上轮 1,085 项和本轮前 65 项，索引拒读只补核未重发。另有自建缓存样本未取得回执。另测原生中止与跨进程读回通过。M15 与 npm 副本有独立恢复依据，编译缓存可再生成。

[整理前的逐项记录](https://github.com/Solismuchengxue/skill_swift_cycle/blob/4df0675a4aca55aac9e48fad435adf1435233324/TODO.md#L82-L338)固定了 M14–M30 的 143 项完成记录、首败与补验。以下保留仍影响判断的条件。

- **M14 环境与交接**　[首次复验](docs/milestones/M14_PLAN.md#candidate-validation)退出 1，复现时运行 98 项，创建硬链接报 WinError 5。在支持硬链接的环境原命令通过 109 项。技能菜单链接曾漏判，补充用户直发核验后通过 112 项。[两种交接](docs/compatibility.md#handoff-menu)仅在首台实测。
- **M15 开工与用量**　[W9](docs/milestones/M15_PLAN.md#w9-second) 中日志覆盖、进度读取失败和未读入口分别保留。受阻、拦截或未交付不能算节省。后续取消副本结构与销项专项观察及完整开发未命中缓存输入中位数下降 20% 的目标，原整体验收结论不变。
- **M16–M21 复核**　增量未验、导航漏报、旧版同名证据、缺档与零写入分别判断。M18 缺 DEVLOG 时首次漏核已有回执，修正后原例通过。M20 首次在正文后补读参考，前移后复验通过。M21 初版与入口补正分别通过 192、198 项，实际缺段另列。
- **M22–M26 迁移**　登记库路径、设备名及反证覆盖均按原例复验。安装器元数据、正文与 Git 换行分验，公开源首次多 153 字节，隔离关闭换行转换后 28 文件相同。[M26 当时的排除范围](docs/milestones/M26_PLAN.md#当前状态与下一步)保留。
- **M27–M30 维护**　命令分组曾漏读行内锚点，链接比较需解码，截图按实际正文宽度核实。回合消息只取末条导致早期文字缺失，另测不补原证据。跨机对照用 Git 原始对象，归档换行差异分列。文档索引不含工作流，CI 单独核对。

### 跨阶段跟进

- [x] **入口复验首检**　新增模板断言插到循环体之前，专项测试在导入时因缩进错误中止，未执行用例。修正缩进后原命令运行 34 项，旧版 3 项未通过，涉及模型可见全文、绑定示例和缓存命中时重读。两种历史筛选均被检出。修订后同组 34 项通过。

**2026-12-29 · 真实任务回查**

| 场景 | 已有证据 | 结论与剩余缺口 |
| --- | --- | --- |
| [首次专项审查](docs/milestones/M21_PLAN.md#专项审查与转写时的入口缺段) | v2.1.0 源码 118 行和安装入口 123 行均在操作前完整返回 | 所核两例通过 |
| [完整开发开工](docs/milestones/M15_PLAN.md#当前状态与下一步) | 首次只见摘录，自主补齐入口后读完必要参考，再依次读完两份记录 | 通过一例。[工具拦截后补做](docs/milestones/M15_PLAN.md#w9-second)另计 |
| [只读转写与新开工作包](docs/milestones/M21_PLAN.md#专项审查与转写时的入口缺段) | v2.0.0 转写曾完整重读。v2.1.0 两次只返回选段与摘要 | 两次失败保留。另一次咨询与转写均在操作前自主重读 118 行，转写时内容未变 |
| [已有项目采用](docs/milestones/M17_PLAN.md#field-binding) | 旧版首次采用有保留原约束的实例，也有语言不一致的反例 | 仍缺按现行合同整合、等价去重及再次采用时无变化不改写的连续证据。已取消专项 |

本仓负责人仅在已获授权的真实任务中取证，按场景保留未验范围，不额外启动试验或修改其他项目。

- [x] **技能加载与开工顺序验证**　没有额外提醒时，分别核实首次专项审查、从只读转为写入时是否在操作前读完同版入口，保留首次工具返回。完整开发另核对[开工顺序](skills/swift-cycle/SKILL.md#passive)。先读入口和必要参考，再单独读完 TODO 与 DEVLOG，最后查业务正文、忽略规则正文和差异。受拦截后补读须单列。

**[修正与复验](docs/milestones/M21_PLAN.md#专项审查与转写时的入口缺段)**　底层均读到 118 行。新包按关键词筛选，只读转写因缓存一致跳过全文。修正入口和绑定示例后，两次实际返回均与本版 118 行逐行一致。两份缺段记录和同为 118 行的旧版全文均被检出。整仓检查、199 项 Python 和 77 项 Node.js 离线回归通过。定向复验与上表真实任务分列。

**已有项目无损采用验证 · 已取消专项**　按用户决定不再单独收集样本，连续实证仍缺。获准采用时对照首次采用前后的 AGENTS.md，按[绑定合同](skills/swift-cycle/references/adoption-and-routing.md#agents-持久绑定合同)核对语言、执行路径、约束、权限和例外。仅在适用对象、条件与权限相同时去重。再次采用时确认不新增重复，无变化不改写。

- [x] **回查记录校正**　首稿改写两条待办并漏列负责人和取证范围。已恢复原条件，单列回查结果，按原稿复验通过。

**交接异常按事件处理**　派发未决、归档被拒或中断恢复时，按[原有规则](skills/swift-cycle/references/lifecycle-and-closeout.md#handoff)核实原始消息、原调用与回执，记录结果。未决不重试，明确拒绝即停，不重复派发或归档。

### 阻塞与待确认

[桌面菜单点选和预填显示](docs/compatibility.md#codex-user-installation-verification-v2-2-0)未验证，消息和加载回执不足以确认界面行为。异常恢复另核。隔离故障回退演练已取消，未执行。保留[更新与回退指引](docs/compatibility.md#codex-installation-and-rollback)及已核对的旧包。

## 下一里程碑

当前未安排新里程碑。出现实际缺陷、兼容性变化或明确新需求时，再按影响评估范围。
