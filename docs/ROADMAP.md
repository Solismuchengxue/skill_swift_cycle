# Swift Cycle 产品路线图

> 2026-12-14 · M1–M3 已完成。[v1.7.0](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.7.0) 的技能包通过[十个场景复验](compatibility.md#candidate-record-recheck)。详见[候选评估](milestones/M3_PLAN.md#当前状态与下一步)与[当前事项](../TODO.md)。

## 当前方向与蓝图关联

Swift Cycle 帮助单个项目从需求确认走到交付验证，并保留后续维护所需的经验。沿用[项目意图与能力边界](../README.zh-CN.md#features)和[已确认工程规约](engineering_standard.md)，以 [v1.6.0 稳定版](https://github.com/Solismuchengxue/skill_swift_cycle/releases/tag/v1.6.0) 为基线。

面向 Codex 与 GPT‑6.3 Astra，先评估绘图工具的选择空间，再验证不同工作环境下的接续和授权，最后精简重复指令与记录。每一步都要保留需求依据、可复查的验收结果和问题责任。下一里程碑尚未确定。

## 阶段结果与退出条件

| 里程碑 | 预期结果 | 退出条件 | 状态 |
| --- | --- | --- | --- |
| [M1 架构图绘制与工具选型](milestones/M1_PLAN.md) | [确定新架构图默认使用原生 SVG](milestones/M1_PLAN.md#w5-选型决策)，明确 Mermaid 与 Figma 的适用条件 | 完成实际渲染和相同模块调整的对照，有证据说明取舍，用户确认绘制规范决策 | 已完成 |
| [M2 Codex 原生能力适配](milestones/M2_PLAN.md) | 明确工作树中 TODO、DEVLOG 的接续方式，区分 Persistent 模式与其他宿主的完成依据，厘清调用、采用、初始化和自动维护的授权 | 正常接续、记录缺失、权限不足及不同停止条件均有验证。跨机恢复、首败登记和阶段退出规则保留，静态检查与原生运行证据分列 | 已完成 |
| [M3 工程循环轻量化](milestones/M3_PLAN.md) | 区分 DEVLOG 有效经验与历史记录，减少重复加载和无效同步，区分内部探索与正式工程问题，落实 M1 绘图选型 | 对照同类任务确认重复维护减少，回归验证覆盖读账、授权、问题回流、延期责任、图示和验收，形成候选版本评估 | 已完成 |

## 依赖与推进顺序

```mermaid
flowchart LR
    A["v1.6.0<br/>稳定基线"] --> B["M1<br/>架构图绘制与选型"]
    B --> C["M2<br/>Codex 原生能力适配"]
    C --> D["M3<br/>工程循环轻量化"]
    D --> E["整体验证<br/>v1.7.0 交付"]
    style A fill:#dcfce7,stroke:#16a34a,color:#166534
    style B fill:#dcfce7,stroke:#16a34a,color:#166534
    style C fill:#dcfce7,stroke:#16a34a,color:#166534
    style D fill:#dcfce7,stroke:#16a34a,color:#166534
    style E fill:#dcfce7,stroke:#16a34a,color:#166534
```

M1 确定绘图选型，M2 验证接班和验收边界。M3 保留这些检查并落实绘图规则。两类接班任务的参考读取量下降，未观察到文档总写入次数下降。

## 风险、待决事项与调整触发

- 新架构图默认采用原生 SVG，已有 Figma 原稿按原约定维护。必要工具或授权缺失时，保留已有证据并标明未完成。
- 宿主行为或模型能力变化时，按实际环境复核受影响的场景。保留[历史联验](compatibility.md#cross-host-joint-acceptance-2026-12-09)的原始范围，避免将旧回执推广到新模式。
- 必验项失败时先登记，再返修和复验。可延期事项保留影响和恢复条件，确认接收阶段后更新原条目。用户级桌面点选补证、隔离故障回退演练在 [TODO](../TODO.md) 独立待排期。
