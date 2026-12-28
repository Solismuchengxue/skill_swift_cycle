# 文件证据核验

在跨角色、跨聊天或跨阶段交付、返修、独测、外部判断或正式发布中，需要把多个文件和逐条验收条件固定在一起时使用。优先复用能提供同等证据的项目检查。普通问答和小修不建收据。由负责人在可信工作区根运行，核对[开工与权限](../SKILL.md)。不执行被验文件，不签收。

用 Node.js 24 LTS 或兼容版本执行 `node "<技能目录>/scripts/verify.mjs"` 从标准输入读取单份 UTF-8 JSON（上限 2 MiB，拒绝重复键）。冻结时传 `{"plan":…}`，复查传 `{"plan":…,"receipt":…}`。从宿主传入已有记录。可执行模块见[核验器](../scripts/verify.mjs)。

## 宿主组装示例

```js
import { freezeCandidate, verifyEvidence } from './scripts/verify.mjs'
const plan = {
  inputs: ['说明/原 文.md'], outputs: ['Report.md'], dependencies: [],
  author: 'writer', reviewer: 'checker',
  checks: [{ id: 'timeout', action: '按原例重开，读取秒数', expected: '10' }],
  proofs: ['tmp/readback.txt'], replay: []
}
const frozen = freezeCandidate(process.cwd(), plan)
// 独测者实际取证，宿主核实身份和原始回执。以下变量取自该回执。
const receipt = {
  binding: frozen.binding, blockers: [],
  observations: [{
    id: 'obs1', candidate: frozen.candidate, check: 'timeout',
    caseId: frozen.cases[0].caseId, by: 'checker', at: observedAt,
    observed: secondsRead, path: 'tmp/readback.txt', sha256: proofDigest
  }]
}
const result = verifyEvidence(process.cwd(), plan, receipt)
```

- 根为真实绝对目录。文件名按实际大小写、相对路径和 / 分隔，逐级拒绝链接、重复路径和硬链接。inputs 与 dependencies 无项时显式空数组。outputs 与 checks 必填非空。proofs 只列获准独测证据路径。证据非空，摘要为实际字节 SHA-256 小写十六进制。不同观察不能复用同一摘要。
- `candidate` 固定分组、路径与文件字节，`binding` 另含角色、全部判据、证据路径与返修依据。API 应固定两者，发送前和收回时重算。ESM 冻结无效抛错。不要把含预期值的冻结结果直接交给独测者。宿主从可信记录取原约定和历史，禁止按新结果重填旧收据。
- 身份和条款 ID 用 1–96 个小写 ASCII 字母、数字、点、短横线或下划线，首位字母或数字。默认要求作者与验证者不同。仅当既定条件允许自验时，负责人可在冻结前显式加入 `independent: false`，该结果不能充当独测。每项仅一条观察，原样比较非空字符串。时间带 Z 或时区偏移，小数最多六位。每个数组最多 1024 项。
- 所有未决事项由宿主填入 blockers（如 paused、dispute、unknown-send）。检查前后复核授权、实际身份、候选和工作区独占条件。证据摘要只能核对字节，无法认证执行人、证明观察与正文语义一致、发现未声明的材料或排除恶意并发替换。
- 首败按收据顺序留存。保留原收据和证据原件，返修时由宿主核对旧绑定，逐条追加 `replay: [{ failure: oldObservation, impact: [oldCaseId] }]`，impact 列受影响项的原 caseId，无影响时显式空数组。新证据另用新路径和 ID。材料候选须变化，原例与影响判据须存在且未改，全部必验项在新候选上重验。任何复验早于所列最近首败均阻塞，同刻允许。跨机时钟不可信时列入 blockers。争议由负责人裁定，不得删除反例换取通过。
- `FROZEN` 仅表示已计算，`CHECKED` 仅表示所列形式条件满足，两者 CLI 返回 0。`FAIL` 留存不一致，`MISSING` 表示独缺观察，`BLOCKED` 表示约定、材料、权限或回执存在阻塞，均返回 1。同时查看 failures、errors、conflicts、blockers、missing。坏项与有效失败共存时仍逐条报告。仅在实际可用的当前证据上判断，不代替整体签收。
