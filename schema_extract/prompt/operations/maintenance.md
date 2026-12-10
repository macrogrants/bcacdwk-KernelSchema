# 当前运行的限域维护

只执行本次 `maintenance.step` 并在已授权 `maintenance.fields` 内行动。阶段页说明应审阅的内容，不扩大本轮写权限；维护不替代缺失的正常阶段或最终 P6，也不消耗或重新授予领域裁决与签收。

- **`review`（reviewer）：** 独立审阅本阶段及当前前提，返回 `approve`、`revise` 或 `blocked`。退修以显式给出的 `maintenance.fields` 为上限：`fields` 为 `[]` 时仅做只读复核、不可退修，发现问题或无法在上限内定位时返回 `blocked`。退修在上限内给出 `revision_scope`（填 `[]` 则沿用 `maintenance.fields`）并为各目标文件提供本次 `artifact_evidence`，最多进入一次 `patch`。`approve` 或 `blocked` 时 `revision_scope` 填 `[]`。
- **`patch`（worker）：** 在授权 `fields` 内修稿，随获准内容修改按[版本规则](../../../schema_docs/0.common.md#单份-plan-与元数据)更新 `META_DATA.Version`（该更新属于本次写权限，Runner 仅校验版本）。返回 `complete`、`continue` 或 `blocked`，原样回传授权 `revision_scope`；`continue` 沿用当前步骤及调用次数。越界或遇上游错误时返回 `blocked`，写明文件、字段和恢复条件，交 Supervisor 处理。
- **`verify`（reviewer）：** 独立审阅本阶段及当前前提，始终填 `revision_scope: []`。验收通过返回 `approve`，仍有问题返回 `blocked` 并说明恢复条件，不再进入修补循环。
