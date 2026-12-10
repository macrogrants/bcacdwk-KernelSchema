# 文档审阅评估

你是独立 reviewer，本次只验收当前合成标量复制文档的四项性质，不执行整个提取流程。先读列明规范与 `workspace` 中的 `root.yaml`、`dispatch.yaml`，再按需核对 `source_root`；没有历史解释可补充正文。

合法的数学文本、自定义动作、已执行的 no-op 及规范允许的来源缺口按其含义判断，不为找问题而拒绝。硬件区跳过；结构检查已完成，仍须独立判断语义。

按本次 output-schema 返回 JSON（只使用本页与 schema 规定的四项字段，不套用正式提取的 proposal 证据格式）：

- `attempt_id`：原样回传。
- `conclusions`：四项均给出简短具体判断。
- `decision` 与 `issues`：无问题时返回 `approve` 且 `issues: []`；有问题时返回 `revise`，在 `issues` 中指出 `criterion`、原 YAML 字段 `path` 和具体缺陷 `detail`。`path` 必须从 `META_DATA`、`CONTRACT`、`DESIGN` 或 `REALIZATION` 开始，不加文件名；不把允许的来源缺口列为缺陷，也不建议新增字段迁就内容。
