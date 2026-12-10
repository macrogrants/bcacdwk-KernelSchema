# Schema Extract 执行协议

正式入口为 [`../extract_yaml.py`](../extract_yaml.py)。命令与运维见 [Supervisor 手册](../README.md)，工作职责见[提取总览](../../EXTRACT_SCHEMA.md)，独立审阅见 [REVIEW](../REVIEW.md)。固定模型指令全部位于 [`prompt/`](../prompt/)；Python 负责动态事实、机械 schema、角色调用、检查、状态与发布。

## 角色与会话

新建 run 默认 `backend=claude`、`model=qwen3.8-max[1m]`，两角色 effort 均为 `max`；显式 Codex 须同时指定模型和两角色 effort。已登记调用、恢复和后台入口均核对原身份，缺字段拒绝，不猜后端或最近会话。

会话 scope 为 `{stage, node, role, operation}`：每阶段与角色新建，P5 按节点分开，`normal`、`adjudicate`、`signoff` 分开，仅同一 scope 可精确 resume 已登记 UUID。每 scope 使用固定的真实空 cwd 与私有 CLI home；每个 attempt 拥有独立 workspace、材料、原稿与完整 stdin，调用前后核验 cwd 为空，上下文不依赖前阶段对话。P6 先审，worker 按需加入。

Supervisor 提交控制请求，Runner 是状态与合入的唯一写者。worker 在本次私有暂存目录内编辑授权候选，最终文件/字段差异仍须过门禁；reviewer 普通调用始终只读，可提出退修或受控裁决补丁。两种后端均禁止内部委派。

## 阶段决定与产物

| 阶段 | worker 的职责 | 独立放行对象 |
| --- | --- | --- |
| P1 | root 的任务元数据、算法 Contract、有据的设备与架构、共有 Feature、Execution 单元及存储名、候选实现栈、Wiki 目录及独立模板库配对 | 全部输出及验收依据、匹配设备的能力、实际计算语言与同候选构建工具及版本证据、Wiki 目录适用条件与来源缺项 |
| P2 | root Source/Dispatch/Version 与目录草案，提交 `{id, instance}` | 机制、具体 root、少量完整代表及记录去处；含 root ≤10 |
| P3 | root 本地 Design 三区、必要 Realization、自身 when/Version | 完整 root 有效全文及当前目录范围 |
| P4 | 目录与 `{id, wait_for}`，落实已定非 root 写作安排 | 完整 root、相关基线与有限未来计划 |
| P5 | 每节点只写自身 YAML | 共享 Contract、实际 raw 来源链、本节点全部使用上下文 |
| P6 | 按 reviewer 明确的非 root 字段修稿或补目录 | 全部最终 YAML、英文索引 `dispatch.yaml`、实际来源及知识去向 |

P2 与 P4 分别绑定真实 reviewer 回执。P4 不增删选定 ID 或更换实例，为每个非 root 恰写一项安排（等待可零项或多项，拒绝自环和循环），并为已选 ID 写有依据的英文索引。阶段检查核对当前实有文件，plan 安排写作顺序，待核事项进交接。

P5 首稿从 starter 建立自身身份与待写区域，已有 raw 原样续写；内容共享来自实际已审同名整区 `from`。root 保留唯一 Contract 与全本地 Design，`when`、`Version`、`Realization` 为本节点内容。单 root 仍经 P4 和 P6，P5 明确标为 `skipped`。

## 提示与材料

`prompts.py` 从冻结 Markdown 装配共同说明、角色、阶段与操作要求，再附本次身份、范围、决定、材料和反馈。`provided_documents` 标记已嵌入全文；实际 stdin 保存在 `attempt/prompt.txt`。固定规则不写入 Python 字符串。

调用材料均用真实绝对路径：`workspace` 为本次候选目录，`source_root` 为固定源码，`rules_root` 与 `executor_root` 为冻结规则和执行器，`materials` 为本次 baseline、回执/交接、候选与检查参数。CLI 私有 home 位于 scope 的 `home/`，临时文件位于 attempt 的 `cli-tmp/`。

正式 `Source` 始终用 `repository_id@ref:relative_path::symbol`。材料清单记录实际路径、固定身份与摘要，不做虚拟路径映射。每次调用只提供所需材料；这些导航与 CLI 工具许可不是操作系统访问控制。

P6 先独立理解最终成果，再按必要 P2/P4/P5 回执和短交接反查新事实去向；过程记录不补足正文。框架问题经 `framework_candidates` 提报、由 reviewer 独立确认，Supervisor 按稳定 ID/根因处理。

## 回执与短交接

模型只返回本次动态 schema 的 `schema_extract.proposal.v1`，含精确 `attempt_id` nonce。Runner 从实际字节生成完整 receipt 的身份、摘要与差异。

- **判断字段**：`decision`、`summary`、`conclusions` 表达本次判断。普通 worker 可返回 `complete`/`continue`/`blocked`，reviewer 可返回 `approve`/`revise`/`blocked`，适用阶段可返回 `reopen`。
- **证据锚点**：`source_evidence` 锚定固定源码，`artifact_evidence` 锚定本次实际审阅或提交的 raw（普通调用取 `workspace`，裁决 `select` 取所选候选 `materials/candidates/<checkpoint>`，不用展开视图或规范化预览）；行范围、`quote_offset` 与证据索引规则见[提交与证据](../prompt/operations/response.md)。
- **证据绑定**：`conclusions`、`issues`、`framework_candidates` 引用本次 `source_evidence`；四项判断可由 `artifact_evidence` 支持，纯文档退修/阻塞用对应 `kind` 与文件锚点，reviewer 仍独立核查实际源码。
- **阶段专用字段**：P1 `comparisons` 绑定验收 `.json` 中具名输出的 `relative_to` 声明（编码见 [P1](../prompt/phases/01_contract.md#第-2-段算法要求)）；P2/P4 reviewer 独立认可后，approve 的 `plan` 保留 `plan_draft`；P6 `revision_scope` 限目录及明确非 root 字段，`affected_nodes` 登记受影响者并在批准时覆盖 `pending_rechecks`。
- **检查与交接**：`checks` 只记亲自执行的命令及退出码，未执行时为空并说明；`handoff` 简短记录已定事项、必要依据、新事实去处与缺项。

**有限 receipt repair。** 普通调用中落入回执补正诊断的提案结构错误、可补正的结论/证据缺项，以及固定文件内的证据坐标错误，可复用同一 scope 进行有限补正：原角色核实重交并完整重验，保留合法草稿与已用调用/修复次数。未归入补正的门禁失败、身份或权限越界、固定字节漂移及产物错误直接拒绝；有效的退修/阻塞决定按原流程处理，工具不代写判断或证据。

## 规范化与检查

候选按同一事务处理：原稿取证 → Template 整体规范化候选 → 文件/字段权限与来源比较 → 受控副本落地 → 严格重读与 checkpoint → 独立 review。

原稿字节、原回执与行号全部保留；validation 关联原稿、corrections、最终摘要与新 checkpoint。格式瑕疵由 Template 统一规范化，纯格式变化不伪造 Version 增长。越权或关联修正不能完整落地时，整体拒绝并返回所属阶段；批准后的 raw 不再隐式规范化。

| 场景 | 机器检查范围 |
| --- | --- |
| P1 | 算法与结构、来源、阶段权限、硬件字段结构、Wiki 目录与硬件占位缺项 |
| P2/P4 | 选择/安排、英文索引的字段与来源、已具正文的基线对象 |
| P3/P5 | 受控完成快照及解析必需来源的严格 Template 检查；记录 checked/excluded |
| P6/发布 | 全部直属节点、`dispatch.yaml`、完整实际图，且节点 ID 集合精确等于 `selected_designs` |
| standalone | 用完整目录 API 检查来源目录全部直属节点、`dispatch.yaml` 与完整实际图，并严格校验导出单文件；不接收运行 `selected_designs` |

`invocation.check_command` 指向本次固定 helper，不接受额外参数；手动运行 Template CLI 时显式使用 `--read-only --skip-hardware`。P1–P5 worker 按规范化预览返回状态，reviewer 与 P6 严格检查当前 raw，输出区分 `raw_passed`、`preview_passed` 与 `pending_corrections`，预览通过与最终 raw 通过分别记录。P1 另用冻结规则校验已填硬件与本次规范宿主仓的 Wiki 目录；`hardware_gaps` 列出硬件占位项，worker 与 reviewer 各自对照固定来源并在 `coverage` 说明具体缺件。

## 并行合入与计划修订

P2 选择、P4 等待与 P5 实际来源分别保存。`wait_for` 只约束本实例在本等待集合下的首次派发准入（同一安排下的续写、复审、退修与恢复沿用已通过的准入，实例或等待集合改变时重核）；实际 `from`、`origins`、共享 Contract 和使用上下文决定内容依赖与修订影响，实际来源批准持续核验。

`source_manifest(node)` 包含 root、自身及同名区域实际引用链。为解析 provider 其他区域而补读的材料记录在解析闭包中，不自动成为该节点的采用来源；跨区环由完整图检查。

合入只采用目标 raw，再对最新 merge 重算实际图。真正采用的来源须在调用时已提供、已审且当前仍适用；相关失效结果退休，无关兄弟完成可以并存。P3/P5 阶段批准核职责投影、实例、generation 与实际来源，不用早期全文 SHA 禁止后续合法写作。

来源完整 SHA 变化时核对当前 identity：仅当机械证明实际定义、Contract 和完整使用上下文均未变时，才在既有 validation 留下等价依据并保留适用性（原批准 identity 不改）；否则保留草稿并独立复审真实使用者。

## 定点返回与一次裁决

普通记录由 P3 交 P4、P5 交 P6 汇集；本节点本地化或换用已审整区沿 P5 全文审阅。已定代表的登记/等待改变回 P4，具体事实表明机制或取舍有误回 P2，共享 Contract 有误回 P1；provider 定义有误回实际定义的 P3/P5，consumer 绑定不适用由 consumer 修正；已有固定源码的误读同样可返回。

返回与恢复保留稳定 issue、证据、已用次数、草稿及未受影响批准，不退还已用次数；真实任务或固定来源改变另建运行。

普通退修达到有界裁决条件时，现有 reviewer 选择 `select`、`patch` 或 `blocked`：

- `select`：只采用本次实际提供且已规范化的候选（版本、来源和必要调整须在交裁决前完成），直接选用后不再改字节，无需新增签收。
- `patch`：唯一匹配 `{path, old, new}`；Runner 应用后走同一规范化、权限与严格检查，再交全新 reviewer 对最终 raw 和本阶段有效全文签收。签收仅支持 `approve`/`blocked`，原 scope 预留一次调用，无新裁决循环；未签收改稿不解锁后续阶段或发布。

## 运行、恢复与维护

**文件系统与进程门禁。** CLI 直接使用当前用户真实文件系统（Extract 不提供宿主文件系统隔离保证）。Claude 按角色裁剪工具清单，worker 的 Edit/Write 精确到授权文件，Bash 仅许可固定 helper；Codex worker 使用原生 `workspace-write` 绑定本次 workspace，reviewer 使用 `read-only`。worker 可用同目录临时文件完成原子编辑，最终采纳要求精确许可集合、普通直属文件且受保护内容不变。

`agent.run(attempt=..., prompt=..., schema=..., cancel_event=...)` 返回真实 backend、退出/终止、原生完成、session、response、usage 和日志。成功同时要求退出码 0、唯一明确成功终结、无调用错误、精确 session 及有效 schema/nonce。Claude 读 `structured_output`，Codex 核原生末条 `agent_message` 与 `output-last-message`；纯文本、截断事件或缺失结果均不放行。

**启动门与终止核验。** 启动门先登记身份再放行，并作为本次调用的 child-subreaper 保持脱离后代归属。CLI 主进程退出单独登记；正常结束或取消均由 Linux `/proc` 进程身份与归属检查确认后代结清，未确认终止保持 fence。显式 `resume` 启动前先复查未确认取消请求的终止确认（含 Runner 与归属后代退出），Runner 启动后再重用同一 parser 与真实 exit 核对在途调用结清；确认中断后退休私有 session，从 checkpoint 和短交接新建，确证未启动则保留前次会话。

**有限维护。** 仅处理未交付的固定 run，依托已有 Supervisor ledger、单写者排空与发布屏障执行。任务显式指定已选 P1–P5 的 `review` 或 `patch` 及 `fields`（`patch` 必填非空且直接修补后独立 `verify`；`review` 填 `[]` 仅只读复核，非空为退修转 `patch` 的范围上限）。多项任务按 `(stage, scope)` 阶段与依赖顺序逐项派发（要求前序阶段及 P5 依赖已持有当前批准），不按数组书写顺序；完整稿先处理，未完成稿继续普通写作。维护不换来源、规则或执行器，不代替正常阶段与 P6。

**执行器修复（`repair-runtime`）。** 命令、状态门禁与授权格式见 [Supervisor 手册](../README.md#恢复与交付)。`prepare` 封存原前沿、代码差异、目标执行器及历史保存稿、权限与批准来源的只读核验，返回 `plan.id`；`apply` 提交前重核前沿与控制依据，以单写者原子追加 `execution_binding`。原输入锁、语义材料、checkpoint、批准来源、失败决定及计数不重写，未完成诊断不形成批准；后续会话按 binding 分开，经普通 `resume` 继续原阶段及 P6 门禁。

## 发布与独立视图

发布前核验冻结身份、全部调用结清、当前 P1–P4 及节点批准、P6、最终 checkpoint 与完整 Template 目录检查（见上表），核对已审原字节、固定来源、唯一共享 Contract 和实际图。

原子交付保留 raw 与 `.extraction/receipt.json`，通过无覆盖重命名落盘，要求目标叶目录尚不存在（已存在空目录不覆盖、记为 `conflict`，符号链接直接拒绝）。存在全局 hold、控制请求或维护屏障时阻止发布和 `export`；目标已有不同内容时记 `conflict` 并保留双方；原子可见后状态提交中断时，`resume`/`export` 按相同完整 manifest 幂等重放。PNG 按需生成，不是发布硬门禁。

`standalone` 使用当前 Template 完整目录校验与导出 API（不接收运行 `selected_designs`），展开实际 Design 和 root Contract，保留该节点元数据、`when`、`Version`、`Realization`。输出置于来源目录外，`.source.json` 分别绑定实际内容来源、完整目录检查清单及 Template 身份；目录或原件漂移均拒绝。

## usage、时间与证据封存

用量按 attempt 去重，原始 provider 口径与环境配置指纹留在 result 和 ledger。`requested`/`reported` model/effort 分列，未知项保留 `null`。失败、取消、恢复和追加调用次数均保留已用账目。

- **Claude**：`model_usage_since_last_result` 是原生本进程已报告增量；`usage` 仅主循环当前 turn，`modelUsage`/`total_cost_usd` 可随 resume 累计。无增量时不把累计 session 值相加成调用总量；cache read/write 分列，不套 Codex 的缓存输入子集公式。
- **Codex**：原生 usage 与可选精确 UUID 的 native counter 观测分列。可证的根会话增量不自动代表全部模型调用，未观察到子会话也不记为零。CLI 报告成本不等于实际账单。
- **时间与预算**：墙钟、CLI、检查处理和等待时间分别记录（等待可与兄弟工作重叠）。累计耗时与累计 token 只作统计，不作提取预算（CLI 与服务端单次输出及上下文容量限制仍有效）；Template 检查结果须在提交前核验。

**证据核验与封存。** 对冻结运行执行 `audit RUN_ID --verify`，按每次调用已绑定的执行器重放原始 proposal，独立核对原生事件、exit、schema/nonce、原稿、原文件集合、摘要、最终 checkpoint 与来源证据。归档只收具体证据文件（Codex 另收末条响应），私有认证与整个 CLI home 不入包，归档仅用于审计、不授予新的恢复或批准权限。对公开目录或单独回执执行 `audit PATH --verify`，核对原索引及全部已检查节点的文件摘要，报告区分正常交付与既有用户授权小修回执，并列出缺失、变动文件及无法回放的原始材料。

## 离线验证与能力回归

```sh
python3 -m unittest discover -s schema_extract/tools/tests -v
```

离线测试使用临时目录、fake CLI 与确定性回执，运行期间从测试进程 PATH 阻断真实 claude/codex 入口，不需要额外 proc 或 sudo 准备；Template 只重跑相关 API 回归。

`review-eval --suite FILE --output NEW_DIRECTORY` 真实调用独立 reviewer，在固定合成标量复制任务（共用评估指令、相邻 `reference.py`/`source.md` 与标量复制 `dispatch.yaml`）下评估已知正确/错误用例的四项判断及缺陷定位；自定义 suite 用于增改该任务用例，不切换评估算子。默认小套件见 [`tests/fixtures/review_eval/suite.json`](tests/fixtures/review_eval/suite.json)，不设 archive 默认；能力回归不参与 run 批准。真实 CLI、真实六阶段与离线机器测试的覆盖分别记录。

### review-eval 用例约定

字段骨架参照 [`suite.json`](tests/fixtures/review_eval/suite.json)，增改用例时遵守以下装配与评分语义：

- **材料装配与 `Source` 覆写：** `base` 与同目录的 `reference.py`、`source.md` 相对 suite 目录读取。展开后的每个 case 写入 `root.yaml`，工具自动生成标量复制 `dispatch.yaml`，并将 `META_DATA.Source` 与 `CONTRACT.Algorithm_requirement.Golden_reference.Source` 覆写为本次冻结快照下的 `reference.py::kernel` 和 `reference.py::reference`（这两处的补丁会被覆盖）。送审前先完成规范化及 `skip-hardware` 结构与来源检查，错误例须为结构合法的语义缺陷。
- **`extends` 与 `patches`：** 省略 `extends` 从 `base` 展开；填写则从同 suite 指定 case 的已展开文档开始，再顺序应用本 case 补丁。仅继承文档，`expected` 由各 case 自填。补丁 `path` 用非空分段数组沿已有父容器定位（字符串作映射键、整数作列表下标，如 `["DESIGN", "Work_schedule", "Thesis"]`），整值替换为 `value`，不做深合并。
- **四项判断标识：** [REVIEW 四项判断](../REVIEW.md#四项判断)依次对应 `document_self_contained`（独立理解）、`document_layering`（分层正确）、`document_consistency`（全文一致）、`document_relevance`（内容必要）。
- **`expected` 命中语义：** 通过例填 `decision: "approve"`、`criteria: []`、`path: ""`，要求 reviewer 返回 `approve` 且无 `issues`。错误例填 `decision: "revise"`，`criteria` 为可接受标识集合，`path` 为单个不带文件名的字段路径字符串（从 `META_DATA`、`CONTRACT`、`DESIGN` 或 `REALIZATION` 起始，如 `"DESIGN.Work_schedule.Thesis"`）；reviewer 返回 `revise`，且任一条位于这四个顶层区内的 `issue` 同时满足 `criterion` 属于 `criteria`、`detail` 非空、`issue.path` 与 `expected.path` 相同或以 `.`/`[` 为边界互为祖先/后代即判通过（不要求检出 `criteria` 全部项，也不逐项验收多处缺陷）。
