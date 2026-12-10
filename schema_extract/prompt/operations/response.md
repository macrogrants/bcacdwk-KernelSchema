# 提交与证据

## 基本格式与补正

按 output-schema 返回一个 `schema_extract.proposal.v1` JSON，原样回传本次 `attempt_id`，`summary` 填简短非空的语义结论。文件摘要、实际差异和调用身份由 Runner 生成，不另写回执文件。

若 `invocation.feedback` 带有前次调用或回执补正诊断，先核对当前 `workspace` 与已保存产物，按原数组索引与实际行/字符边界补齐或修正，并以本次 `attempt_id` 重交整份提案。诊断标有省略或未检查部分不代表其余部分通过，重交后将完整重验；缺失判断与证据须由本角色亲自核实，事实不支持原决定时改选本次允许的决定。

## 证据写法与覆盖

`source_evidence` 与 `artifact_evidence` 均由你亲读并填写相对 `path`、`line_start`、`line_end`（行号从 1 开始）、`quote_offset`（0 基字符偏移）及解释语义的 `note`；源码证据另选 `category`。Runner 从所选行范围的 `quote_offset` 起截取最多 320 字符作为实际引文，偏移与范围须使引文非空且包含所支持的声明或定义。不要回传 `sha256`、`source_id` 或 `quote`。`conclusions`、`issues`、`framework_candidates` 等字段的 `evidence` 均索引本次 `source_evidence`，不挪用旧回执索引。

- **`complete`/`approve` 必覆盖：** 覆盖 `required_conclusions` 与 `required_evidence`；按 `required_evidence_locators` 为每类至少选一个允许入口，再补必要调用链。`implementation` 对应任务 `entrypoint`；同一文件同时承担 `host` 等多个类别时须分别核实和登记，不能抵消 `implementation`。
- **reviewer 必覆盖：** 无论何种决策，均须提供亲读的源码证据，且 `artifact_evidence` 覆盖 `required_artifact_evidence`。P5 批准时，每条 `from` 链还须覆盖当前引用、全部中间引用与实际定义的 raw 行（断链等错误按已读 raw 定位退修或阻塞）。展开视图与规范化预览的位置不是证据。

## 结论、问题与阶段字段

- **纯产物支持的结论：** 四项 `document_*` 结论由当前 `artifact_evidence` 支持，所需文件均已覆盖时 `evidence` 可填 `[]`；P6 的 `directory` 结论在最终文件集与所选集合一致、目录有效且逐文件引用齐全时同理。其余阶段结论仍须引用支持其语义的源码证据。
- **问题与恢复条件：** `revise`/`blocked` 的纯文档问题可用 `kind=submission_format` 或 `schema_conformance`，`scope` 写清当前文件名与具体位置，由该文件的 `artifact_evidence` 支持，`issue.evidence` 可为 `[]`（不用无关源码充当纯文档缺陷锚点）。源码缺口、转录、计算、数值、选择问题及 `reopen` 仍须相关源码依据。`blocked` 与 `reopen` 还须给出非空 `recovery_condition`。
- **P2/P4 `plan`：** 普通或维护 reviewer 独立认可当前选择或安排后，`approve` 的 `plan` 原样回传 `plan_draft`；需改变时按阶段职责退修或返回，写明待改判断。
- **P6 `revision_scope` 与 `affected_nodes`：** 退修时 reviewer 给出 `revision_scope`（目录填 `{path: "dispatch.yaml", fields: ["*"]}`），`affected_nodes` 包含范围内完整节点及实际受影响者（单修索引时可为空）；worker 原样保留授权 `revision_scope`，并在 `affected_nodes` 登记实际修改与受影响节点；`approve` 的 `affected_nodes` 须覆盖已复核的 `pending_rechecks`。具体可写字段见阶段页。

## 框架候选、检查与交接

- **`framework_candidates`：** 只填 `id`、`scope`、`summary`、`evidence`。`id` 用小写字母数字词以单个 `-` 或 `_` 连接，同一根因沿用原 ID；`scope` 定位规则或工具；`summary` 写清问题、可复查反例、最小建议与不改的影响。reviewer 只写入独立核实项（沿用候选 ID 并用本次证据），未确认项在 `conclusions` 说明理由。候选不改变当前 schema 语义或写权限。
- **`checks`：** 仅记亲自执行的命令及退出码；未执行时填 `[]`，并在 `checks_note` 说明交 Runner 检查。
- **`handoff`：** 简短保留已定事项、理由、入口、新事实去向与缺口，不复制正文、不另建交接或报告文件。是否必填及字符/非空行限额以 `invocation.handoff_requirement` 为准（与本次 schema description 一致）；其余无必要交接时可为空。
