# 一次裁决

本次 reviewer 只读文件，只能返回 `approve` 或 `blocked`，不另开裁决循环。按 `adjudication.action` 分三种处理：

- **`select`（配 `approve`）：** 只能选 `invocation.candidates` 列明且亲自完整读取的规范候选。候选的版本、只读来源和规范化已在调用前就绪，选中后不再改字节、不追加签收；P2/P4 的 `plan` 须与所选规范候选一致。`artifact_evidence` 须取所选候选目录 `materials/candidates/<checkpoint>` 内的文件名与实际行号，不能借 `invocation.workspace` 的引文证明另一份候选。
- **`patch`（配 `approve`）：** 基于当前 `base_checkpoint`（`invocation.workspace`），用本阶段授权内的 `{path, old, new}` 做唯一匹配替换（`old` 非空）；`artifact_evidence` 取 `invocation.workspace`。Runner 应用补丁后执行同一整体规范化、权限与严格检查，再由全新 reviewer 做一次独立 `signoff`（P2/P4 的最终 `plan` 一并交签收），只有签收通过才形成最终批准。
- **`blocked`（配 `blocked`）：** 关键事实不足或需越权修改时返回，`artifact_evidence` 取 `invocation.workspace`。
