# Schema Extract：Supervisor 手册

Schema Extract 将固定源码和任务材料整理为少量完整设计、英文 `dispatch.yaml` 和交付凭据。唯一入口是 [extract_yaml.py](extract_yaml.py)。六阶段职责见[提取总览](../EXTRACT_SCHEMA.md)，审阅方法见 [REVIEW](REVIEW.md)，执行协议见 [tools/README](tools/README.md)。

默认阶段后端为 Claude Code（模型 `qwen3.8-max[1m]`，worker/reviewer effort 均为 `max`）。Codex 是显式可选后端，须同时指定模型和两种角色的 effort。Supervisor 的 Codex queue 提醒另行配置。

## 开始一次试用

运行环境需要 Linux、Python 3.11+、PyYAML、jsonschema、Git 和已配置认证的 CLI。调用以当前用户身份直接使用真实文件系统；各角色的工具与目录权限见[运行、恢复与维护](tools/README.md#运行恢复与维护)。

从仓库根目录运行：

```sh
python3 schema_extract/extract_yaml.py extract --source /path/to/source.json --output /path/to/delivery --background
python3 schema_extract/extract_yaml.py status RUN_UUID
```

- **启动模式**：单任务默认前台执行；`--background` 登记并启动冻结 Runner，`--queue` 只冻结并排队，两者互斥。
- **输出目录**：新任务的输出叶目录须尚不存在，仅可预先创建父目录。
- **交付与签收**：`ready` 仅表示当前 P6 终审通过，`published: true` 才表示已发布到登记的输出目录。打开 `dispatch.yaml` 查已发布的 `root.yaml` 和其他选定节点，签收凭据为 `.extraction/receipt.json`。

提取只表达固定实现及其设计边界，不运行 GPU 或修复 kernel。P1 从固定材料登记设备、架构、共有能力与候选实际栈并按 DOC2 填写 Wiki，reviewer 独立核对来源与缺口。

## 输入与输出

输入支持三种形式：[算子索引](../kernel_wiki/CATALOG.md)中的 catalog ID、本地 catalog 算子目录，或来源描述 JSON：

```json
{
  "format": "schema_extract.source.v2",
  "id": "increment",
  "repository": "/path/to/kernel-repository",
  "directory": "operators/increment",
  "entrypoint": "kernel.py::kernel",
  "host": "kernel.py::kernel",
  "io": ["io.md"],
  "input": "input.py::make_inputs",
  "reference": "reference.py::reference",
  "acceptance": ["acceptance.md"],
  "scope": ["scope.md"]
}
```

角色路径相对 `directory`，`repository` 相对描述文件（省略为 `.`），`host` 省略时采用 `entrypoint`；来源目录中的 `schema-inputs.json` 也可用。未指定 `revision` 时冻结本地实际字节；指定时读取解析后的 Git commit。`--source 'git:<ref>:<directory>' --bindings FILE` 使用 `--repo` 指定的仓库。

已有设备约定、卡档或构建/环境记录可放入所选目录，并在 `scope` 数组列出。catalog 输入冻结所选题整包及同批导入记录；角色读取本次 `source_root` 与冻结的 DOC2，目录清单只供导航。新建时固定实际来源，恢复与维护继续沿用原快照。

`acceptance` 可同时绑定 JSON 记录、比较器代码和 Markdown 说明。P1 对 `.json` 中具名输出的 `tolerance.relative_to` 声明做机械绑定核验（编码与显式保留见 [P1](prompt/phases/01_contract.md#第-2-段算法要求)）；比较器代码与 Markdown 说明由 worker 和独立 reviewer 按固定来源证据核实比较语义。

一个 run 冻结以下三项身份（常规恢复与限域维护均沿用）：

| 身份 | 固定内容 |
| --- | --- |
| source/config | 源码字节、入口与角色绑定、任务、输出和调用次数 |
| rules | schema_docs、starter、Template、完整 prompt 树及其引用 |
| executor | 实际 Python 执行器、能力和后端配置 |

快照含逐文件摘要与整体身份；脏本地源码以快照内独立 Git 引用定位，原仓库不变。任务、算子来源或语义规则改变时须另建 run；仅修复 Extract 工具自身故障时，可按下方 `repair-runtime` 登记新执行器并保留原进度、输入锁与历史证据续接。annotated 源码只作已登记的阅读辅助，事实回查固定实现。

默认状态目录为 `.schema_extract/v2`（可用 `--state-root` 独立指定）：`snapshots/` 存输入快照，`runs/RUN_UUID/` 存状态、attempt、原稿、规范化记录与 checkpoint，`supervisor.json` 存控制请求。正式输出位置见 [Schema Wiki](../schema_wiki/README.md)。

## 命令与参数

```sh
python3 schema_extract/extract_yaml.py extract --id bf16_gemm --output /path/to/delivery --queue
python3 schema_extract/extract_yaml.py extract --ids bf16_gemm mxfp8_gemm --output-root /path/to/deliveries --background
python3 schema_extract/extract_yaml.py inspect --run RUN_UUID --json
```

`--ids` 需要 `--output-root` 以及 `--background` 或 `--queue`。`--repo` 默认当前目录；从仓库外启动时用入口绝对路径，并显式指定 `--repo` / `--state-root`。各命令完整选项见 `--help`。

| 参数 | 新建 run 的默认值 |
| --- | --- |
| `--backend`、`--agent-binary` | `claude`；可用 CLI 绝对路径 |
| `--model` | `qwen3.8-max[1m]` |
| `--worker-effort`、`--reviewer-effort` | `max` |
| `--revision-limit` | 每阶段或 P5 节点 5 次实质退修 |
| `--max-calls` | 每阶段或节点 32 次，最少 4 次 |

Claude 后端（含 `review-eval`）默认请求单响应上限 128000 tokens（不设固定 thinking budget）；单次输出与上下文容量仍受 CLI 和服务端实际限制，超限或调用错误按真实失败处理。

显式 Codex 示例：

```sh
python3 schema_extract/extract_yaml.py extract --source /path/to/source.json --output /path/to/delivery --backend codex --model YOUR_MODEL --worker-effort high --reviewer-effort high
```

**调用预算。** 调用次数覆盖续写、退修与失败，并预留一次裁决和签收；恢复、返回与重复 issue 不退还已用次数，追加须由 Supervisor 显式指定。Extract 不对单次调用、阶段、整算子或检查设时间上限，累计耗时与累计 token 只作统计。

## 角色与会话

- **Supervisor**：决定来源、输出、调用次数、恢复及具体维护请求。
- **Runner**：唯一写运行状态、checkpoint、合入与发布的组件，正式采纳前核验授权文件集合、字段权限、文件类型与固定来源。
- **worker**：在本次私有目录中编辑授权产物（CLI 权限与差异核验不保证宿主文件系统隔离）。
- **reviewer**：始终只读审阅。

每 scope 使用固定的真实空 cwd 与私有 CLI home；候选、材料与原稿保存在各自 attempt 目录。每阶段（含 P1、P2）、角色与操作均建独立新会话，P5 另按节点分开；只有同一 scope 内的续写或退修可精确 resume 已登记 UUID，新调用始终获得完整动态材料。P6 先启动新 reviewer，有明确限域修改时才启动 worker。所有阶段调用禁止内部委派。

P2 提交 `{id, instance}` 选择，P4 提交 `{id, wait_for}` 写作安排，P5 按实际 raw `from` 采用已审来源。单 root 仍经 P4、明确跳过 P5，并经 P6 终审。

## 状态阅读

**接班先查什么。** 接手停住或运行中的 run 时，先看 `reason`、各节点原因及 `active_attempts / unconfirmed_attempts / unsettled_attempts`。停止状态与调用结清分开核对；终止未确认时保持 fence，不得在同一范围启动新调用。

- **查看入口**：快速只读观察用 `inspect --run RUN_UUID --json`；查阶段、角色、checkpoint 与停止原因用 `status RUN_UUID`，核对权威状态或已应用维护详情用 `status RUN_UUID --full`；`monitor scan` 另保存一条短观察。这些读取不自动恢复任务，运行时长和日志沉默也不触发终止。
- **缓存与采样状态**：`observation.cache.status`（`current` / `stale` / `missing` / `invalid`）描述 `summary` 缓存状态；回退直读 `state` 时，`observation.status`（`current` / `changed` / `unknown`）单独描述该次采样状态，返回值保留 `state_revision`、采样时间及含 ctime 的文件标记。`deep_verified: false` 表示未经深度校验，读取不修改缓存或状态。
- **控制结果对账**：发出控制命令后保留原 request/launch ID，用 `inspect --run RUN_UUID --json` 的 `requests` 和 `launch`（提醒 clock 用 `monitor status`）核对提交与投递；提交或投递状态未明时先按原 ID 对账，暂不重放：
  - `committed: true`：已有持久请求或预约；后续 `delivery`、launch 与运行结果仍须另查。
  - `committed: false`：确认未提交。
  - `committed: null`：提交状态未知。

## 恢复与交付

下表命令接在 `python3 schema_extract/extract_yaml.py` 后：

| 操作 | 命令与边界 |
| --- | --- |
| 调用边界暂停 | `pause RUN_UUID`，已启动调用自然结算 |
| 取消在途调用 | `cancel RUN_UUID`，直接 KILL 已核准归属的进程（不等待刷盘），返回 `pending` 或 `confirmed` |
| 恢复当前冻结运行 | `resume RUN_UUID` |
| 恢复单个普通失败范围 | `resume RUN_UUID --scope P5:NODE_ID` |
| 明确增加调用次数 | `resume RUN_UUID --add-calls N` |
| 全局暂停与释放 | `pause --all` 返回 hold；`resume --all --hold ID` 只释放该 hold |
| 交付到另一新目录 | `export RUN_UUID --output /path/to/new/delivery`（目标叶目录须尚不存在） |

**显式恢复顺序。** `resume RUN_UUID` 分两步放行：启动前复查未确认取消已终止（含 Runner 与归属后代退出）方允许启动；Runner 启动后再核对已登记在途调用的进程终止、真实 exit、原生结果、schema、nonce 与精确会话，结清后才在同一范围启动新调用。

确认中断的调用退休原私有会话，保留 checkpoint 和短交接以新建会话；确证本次未启动时可保留前次有效会话。范围恢复（`--scope`）绑定实际失败 attempt、当前实例和实际来源，健康兄弟继续运行；`--scope` 不接受 `--add-calls`。

**Extract 工具修复（`repair-runtime`）。** 仅用于修复 `schema_extract` 自身 Python 故障，目标 run 须满足：当前格式、未交付、未达 `ready`、调用与账目已结清、无活动控制/恢复/维护屏障（`pause/cancel/hold` 保持优先）。按 `prepare → apply → resume` 执行：

1. **预检并冻结目标**：`repair-runtime prepare RUN --executor-tree TREE --issue-id ID --reason TEXT`。`TREE` 从原冻结 rules 复制完整材料，只加入已审的 `schema_extract` Python 修复（source、任务、Template、prompt 与语义规则保持原字节）。预检核验原进度、历史权限与批准来源，返回 `plan.id`。
2. **登记新执行器**：`repair-runtime apply RUN --plan PLAN_ID --authorization FILE`（仅登记新执行器，不产生批准或自动 `resume`）。授权文件填入 `plan_id`（即 `prepare` 返回的 `plan.id`）、`decision: continue_with_audit_marker`、`authority: user_instruction`、`scope: extract_tools_only`、真实指令 `summary`（可引用同一会话已有的持续指令）和 `audit_points`（每项填真实 `stage/attempt_id/detail`；尚未登记调用的停点用 `attempt_id: null`、当前 `stage`，并在 `detail` 写明未启动调用）。
3. **续接原停点**：执行普通 `resume RUN`。合法草稿、有效批准、原调用账目、未完成诊断、失败状态与待审责任保持不变；新调用按新执行器身份追溯，后续仍须通过原阶段与 P6 门禁。

原工具问题、沿用进度与审计点写入交付 `.extraction/receipt.json` 的 `continuation_audit`（状态 `pending_user_decision`）；该标记不表示疑点已修复或独立审计已完成，由用户决定是否追加检查或重跑。

**限域维护（`maintain`，仅限未交付 run）。**

```sh
python3 schema_extract/extract_yaml.py maintain RUN_UUID --issue-id copy-definition --tasks /path/to/tasks.json
```

```json
[{"stage":"P3","node":"root","action":"patch","fields":[{"path":"root.yaml","fields":["DESIGN.Math_reshape"]}],"reason":"修正已定位的计算定义"}]
```

每项任务包含 `stage/node/action/fields/reason`，仅限当前已选 P1–P5（`dispatch.yaml` 用 `{"path":"dispatch.yaml","fields":["*"]}`），`fields` 须显式给出：

- `action: "patch"`：`fields` 必填非空文件/字段，直接由 worker 修补，完成后交独立 reviewer `verify`。
- `action: "review"` 且 `fields: []`：仅做只读复核，发现问题直接返回 `blocked`。
- `action: "review"` 且 `fields` 非空：先由 reviewer 复核；若退修，该列表为允许 `patch` 的范围上限（最多一轮 `patch → verify`）。

请求登记后立即阻止新派发与发布，由同一 Runner 等在途调用结清后再执行。多项任务按阶段与依赖顺序（`P1 → P5`、同阶段按 scope，且前序阶段及 P5 依赖持有当前批准）逐项派发，不依赖 JSON 数组书写顺序。完整稿优先在维护队列中处理，未完成稿回普通阶段继续写作；维护结束后仍须完成剩余正常阶段与新的 P6。

**发布与接手 `ready` 但 `published: false`。** P6 通过达 `ready` 且无控制或维护屏障时，Runner 自动核验当前批准、来源、完整目录与最终 checkpoint 并原子发布（`published: true`，保留已审字节）。接手 `ready`（或因控制暂停在发布前）但 `published: false` 的 run 时，先用 `inspect --run RUN_UUID --json` 核对 `publication`、`control`、`global_hold` 与 `maintenance_request`（权威状态及已应用 `maintenance` 详情查 `status RUN_UUID --full`），按以下分支逐项解除并重新核对：

- **全局 hold**（`global_hold` 非空或 `publication.status=held`）：用 `resume --all --hold ID` 释放该 hold。
- **维护屏障**（存在未清 `maintenance_request` 或进行中的 `maintenance`）：待维护排空并重走正常阶段与新 P6 后，方可发布或 `export`。
- **暂停、取消或发布状态提交中断**（本 run 有 pause/cancel 控制请求、`publication.status=controlled`，或目录已原子可见但状态提交前中断）：无其余屏障时执行 `resume RUN_UUID` 重放发布；目标已有相同完整结果时核验一致后幂等记为 `published`。
- **目标目录冲突**（`publication.status=conflict`，含目标已存在空目录或不同内容）：保留双方内容，改用 `export RUN_UUID --output /path/to/new/delivery` 交付到未存在的新叶目录（非已有空目录或符号链接），以 `exports[].status=published` 和新目标 `.extraction/receipt.json` 为签收凭据。

## 单文件阅读视图

```sh
python3 schema_extract/extract_yaml.py standalone /path/to/task/node.yaml --output /path/to/views/node
python3 schema_template/check_yaml.py /path/to/views/node/node.yaml --standalone --read-only --skip-hardware
```

工具先用当前 Template 完整检查 raw 目录，再展开该节点的有效 Design 与 root Contract，保留自身元数据、`when`、`Version` 和 `Realization`，并严格检查导出文件。视图写在 raw 目录之外，`.source.json` 同时记录实际内容来源与完整目录检查身份；相同结果可复用，冲突拒绝，视图不产生阶段批准。

## 审计与用量

```sh
python3 schema_extract/extract_yaml.py audit RUN_UUID
python3 schema_extract/extract_yaml.py audit RUN_UUID --attempt ATTEMPT_UUID --verify --archive /path/to/evidence.tar.gz
```

默认读取已登记账目；`--verify` 复核选定调用、原始事件、原稿、规范化后的 checkpoint、来源和证据。`--archive` 只归档具体证据文件（不收整个私有 CLI home）；归档目标须在 runtime 目录外且父目录已存在，冲突或未结清范围不封存。

`requested` model/effort 是调用要求，`reported` 只取原生报告，缺项保持未知。Claude 的本次调用增量、主循环 `usage`、累计 session `modelUsage`/费用分别展示，累计值不相加成调用总量，缓存读/写分列；Codex 的原生计数及可得的精确会话观测单列。账目按 attempt 去重，失败与恢复不重置；CLI 费用报告不是账单，未知项不填零。详见[用量协议](tools/README.md#usage时间与证据封存)。

## Reviewer 能力回归

```sh
python3 schema_extract/extract_yaml.py review-eval --suite schema_extract/tools/tests/fixtures/review_eval/suite.json --output /path/to/new/evaluation
```

`review-eval` 针对固定合成标量复制任务，对已知正确/错误文档用例各启动独立只读 reviewer，检查四项判断及缺陷定位（显式 `--suite` 可增改该任务用例，不切换为其他算子评估；约定见[能力回归协议](tools/README.md#review-eval-用例约定)）。它会真实调用模型，不参与 run 批准；`--suite` 和新输出目录必须显式指定。

## 同线程持久提醒

仅在需要 Supervisor 提醒且已明确授权投递时使用：

```sh
python3 schema_extract/extract_yaml.py monitor start --thread THREAD_UUID --run RUN_UUID
python3 schema_extract/extract_yaml.py monitor status
python3 schema_extract/extract_yaml.py monitor stop
```

- **投递与完成**：提醒经独立的 `codex queue --resume` 投递；收到后按[提醒正文](prompt/operations/wakeup.md)执行绑定线程的 `monitor ack` 与 `monitor scan`，以 `clock.committed` 或 `reused` 确认本轮完成。等待锁或中断未返回不等于未提交，用同一提醒 ID 与 `monitor status` 对账续接。
- **采样时效与代际**：`superseded_run_ids` 标出已被更新观察超越的旧采样（旧 rows 标为 `historical` 并保留，当前 anomalies 取较新观察）；人读时间统一用北京时间（UTC+8）。`stop` 只停用提醒（保留的到期记录不再计时），不取消已启动提取。显式 stop/start 创建新代际并先做初始扫描再排 due；同 enabled 代际的 daemon 恢复保留提醒 ID、ack、claim 与原 due。
- **职责边界**：monitor 只负责观察和提醒，恢复由 Supervisor 决定（Runner 自身的普通有限重试独立运行）；日志沉默或状态未变不授权终止。`pause/cancel/hold` 保持优先，提醒补送有固定上限；投递未结清时不重发，clock 继续观察，但 `queue` 挂住时不能保证同通道唤醒。

框架候选由 `candidates RUN_UUID` 汇总，reviewer 确认项按稳定 ID 交 [issues](issues/README.md) 处理。离线测试与能力回归见[执行协议](tools/README.md#离线验证与能力回归)。
