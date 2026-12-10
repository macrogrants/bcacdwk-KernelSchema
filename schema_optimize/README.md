# 独立 Optimize

读取完整 Task、Schema、kernel 和真实反馈，决定保持设计、修复代码落实或产生新设计。方法见 [OPTIMIZE_SCHEMA.md](../OPTIMIZE_SCHEMA.md)，直接只读使用 [Template](../schema_template/README.md)。

```sh
python3 schema_optimize/optimize_schema.py --task path/to/task.md --schema path/to/schema --kernel path/to/kernel --feedback path/to/feedback.json --out path/to/new-optimize
```

默认 Claude CLI + `qwen3.8-max[1m]` + effort `max`；可覆盖 `--model / --effort`，`--max-calls` 默认 2，`--timeout-s` 默认 3600 秒（正有限值覆盖）。按[根 README](../README.md#独立-design--implement--optimize--workflow)以 `pip install .` 统一安装项目依赖需 Python 3.11+（PyYAML 6、jsonschema 4）与已配置 Claude CLI；自行安装 PyYAML 6 和 jsonschema 4 后直接从源码运行需 Python 3.10+。可用绝对脚本路径从其他 cwd 运行；help/import 不读认证或启动模型。连接沿用现有配置/登录，禁用 hooks/MCP/插件，不落盘凭据。

## 输入与手工交接

- **`--schema`**：接完整目录、`dispatch.yaml` 或任一实际节点 YAML，须能完整读入并通过 Template 校验（核对原索引、全部 raw/effective 节点及共享使用者）。
- **`--kernel`**：须含完整 wrapper/dispatcher/helper/构建源码，单文件须自足；仅在原 Schema 有效、且真实无源码 Implement `design_gap` 附有具体诊断时允许省略（因输入 Schema 未通过 Template 校验触发的 `design_gap` 须先由任务方修复或替换原 Schema）。
- **`--feedback`**：可重复；传入 `result.json` 时沿原位置追读并固定其源码、说明、反馈与原 request/response，已声明的源码/Schema 摘要须匹配。

**参考资料核收。** 可重复用 `--reference` 提供自足文件或完整资料目录（已有语言或环境记录可直接传入，或按[从 GPU Wiki 准备普通资料](../schema_design/README.md#从-gpu-wiki-准备普通资料)摘录）。宿主同时核收当前反馈的 `materials`，按反馈文件所在位置定位固定包并逐项比对相对名、SHA-256 和文件映射总摘要，所有已验参考包根写入 `input/manifest.json` 的 `bindings.references[].snapshot`。

**手工交接新建 Implement。** 常规传参：从 `input/manifest.json` 取各 `bindings.references[].snapshot` 作为 `--reference`，以本次 Optimize 的 `result.json` 作为 `--feedback`（`revise` 通过时以新 `schema/` 作为 `--schema`）。若为外部结果首轮 `keep` / `repair` 手递，须同时传入本次 Optimize 的 `result.json` 与同一个原反馈，供接收者按 `bindings.feedback_closures` 与 `files` 摘要核对本次实际收到的诊断及附件。后续 Optimize 直接读取新 Implement 的结果和材料。

## 决策、规范读取与收稿

| 决定 | Schema | required_fix |
| --- | --- | --- |
| keep | 引用未改输入快照 | `false`；不代表旧或失败 kernel 通过本次评测 |
| repair | 引用未改输入快照，notes 给具体代码修复 | 恒为 `true` |
| revise | 完整有效新稿，实质改变有效 `DESIGN`、`REALIZATION` 或节点适用域（仅改索引、键序或 Version 不算） | 必须明确；仅具体必需问题为 `true` |

Task、完整 root `CONTRACT` 解析值、kernel、oracle 和原反馈不变。Planner 每次决定或修稿须按任务查阅相关 DOC 1–6 与 Template；宿主每次调用校验至少一条本次 DOC 1–6 正文读取凭证——成功 `Read` 或 `Grep(output_mode="content", -n=true)` 返回的带路径非空编号正文命中（文件列表、计数、无匹配和错误不计，且只记录命中路径与行数，不保存整段工具返回）。

Planner 只读输入，通过仅限本次候选文件的 `Write/Edit` 逐层保存修订，最终 JSON 只返回文件名与决定；宿主收稿并在规范化前后核对 root `CONTRACT` 解析值，严格重读校验。原始候选（不被规范化覆盖）、真实读取和诊断保留；无新候选内容或最终决定的失败不自动重复相同调用，已有部分稿时复制到新候选目录继续。旧成绩不变成本次测量。

## 输出、缺项与拒收结果

`--out` 必须是全新目录，不覆盖输入或保护资料。产物仅含 `input/`、`drafts/NN.json`、`drafts/NN/`、新稿 `schema/`、`notes.md`、`result.json`；结果含 `status, stop_reason, calls_used, schema, notes, decision, required_fix`（路径相对结果文件）。

缺少关键事实或无可靠决定时，Planner 填 `missing[]` 并提交 `decision=null`、`required_fix=null`；修订稿若为非法稿、发生 Contract 漂移或无实质变化则被拒收。两类退出均返回 `incomplete / decision=null`，不以 `keep` 隐藏失败：只要本次运行已有带说明的响应确认 `required_fix=true`（包括必需修订被拒收后、后续再报缺项或用尽调用额度），宿主就保留 `required_fix=true`（下游 Workflow 据此清空旧配对）；没有已确认的必需修复结论时，`required_fix` 保持 `null`，不推导为 `false`。

初始化并落盘结果后，stdout 仅一行绝对 `result.json` 路径，`0/1/2` 对应 `complete / incomplete / interrupted`（见[根 README 通用调用约定](../README.md#独立-design--implement--optimize--workflow)）。有限调用无 resume，不设独立 Reviewer 或性能验收。

CPU 检查：`python3 -m unittest discover -s schema_optimize/tools/tests -p 'test_*.py'`。
