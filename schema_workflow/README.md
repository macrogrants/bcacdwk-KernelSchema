# Workflow

`workflow.py` 用当前 Python 和绝对脚本路径，调用独立 Design、Implement、Optimize 的同一 CLI。它负责版本、累计调用和恢复，不读取 Schema 语义，不初始化模型或 Agate。

## 三种起点

```sh
# 1. Task → Design → Implement → Optimize
python3 schema_workflow/workflow.py --task T/task.md --eval-task T/eval --gpu L20D --out R
# 同一起点附带已有环境资料和 Schema 近邻
python3 schema_workflow/workflow.py --task T/task.md --reference T/environment.json --reference S --eval-task T/eval --gpu L20D --out R
# 2. 已有完整 Schema → Implement → Optimize
python3 schema_workflow/workflow.py --task T/task.md --eval-task T/eval --schema S --reference T/environment.json --gpu L20D --out R
# 3. 已有 Schema、完整源码和反馈 → Optimize，再做本次 Implement 验证
python3 schema_workflow/workflow.py --task T/task.md --eval-task T/eval --schema S --kernel K --feedback F --reference T/environment.json --gpu L20D --out R
```

新建运行必须提供 `--task` 和全新 `--out`；`--schema` 可以是目录或其中 YAML，`--kernel` 可以是完整源码目录或自足文件，`--feedback` 可重复。只有文字任务、暂缺 `--eval-task` 或 `--gpu` 时也可先跑 Design，随后由 Implement 具体报告缺项。外部成绩只作起始证据。

**普通参考资料与 Schema 近邻：** 三个新建起点都可重复用 `--reference` 提供自足普通文件或保留相对路径的完整资料目录。仅「Task → Design」起点接受 Schema 近邻，凭目录直属的 `root.yaml` 或 `root.yml` 与唯一 `dispatch.yaml` 识别；传入其中任一文件也会固定整目录。首版 Implement 通过 Design 的 `notes` 接收设计选择与未决项，并单独收到普通参考资料。

**外部起点的普通资料交接：** 外部结果起步时，首轮 Optimize 同时收取命令行 `--reference` 与外部反馈已声明的 `materials`。Optimize 按反馈文件所在位置定位固定包，核对全部相对名、各文件 SHA-256 与文件映射总摘要，保留可按原目录关系读取的副本。此后每个新建 Implement 都接收这些已验证的普通资料（同版修复沿用自身快照）；后续 Optimize 随本次 Implement 反馈取得本版本材料。候选身份、case、job 与时延分别取自实际实现和反馈。

**外部起点的候选诊断交接：** 外部首轮 Optimize 给出 `keep` 或 `repair` 后，新建 Implement 按本次 Optimize 的固定清单，只收取并逐项核对原诊断及附件成员（`request`、`response`、说明和目录成员）。缺失或变更会指出原路径，事后在可选路径新增的文件不会混入。

从 Task 起步时，Design 宿主向 Planner 提供当前 checkout 的 Wiki 目录清单；需要交付的原文和表行按[从 GPU Wiki 准备普通资料](../schema_design/README.md#从-gpu-wiki-准备普通资料)准备并以 `--reference` 传入，资料边界、相对链接核验与候选绑定见[Implement 资料边界](../schema_implement/README.md#输入与补充资料)。

`--reference` 相对路径按启动 Workflow 时的 cwd 解析，原路径及摘要纳入固定输入；各阶段保留自己的快照及来源。`--resume` 沿用原参考资料，不能另传 `--reference`，原文件或目录内容改变时拒绝继续。端到端带环境与语言资料的完整命令见 [vector_add 示例](examples/vector_add/README.md)；其中的[环境记录](examples/vector_add/environment.json)为服务缓存（记录采集时间与已报告软硬件版本，非候选实测或未来分配保证），候选运行环境和成绩仍以本次 Implement 反馈为准。

默认模型 `qwen3.8-max[1m]`、effort `max`，`--model` / `--effort` 统一传到三个入口。`--max-versions` 默认 3（含初始版），`--max-calls-per-schema` 默认 6；Design 最多 3 次，每版 Optimize 合计最多 2 次（第三起点首次 Optimize 限 1 次，预留另 1 次读取本次实测）。`--timeout-s` 默认 3600 秒，首建可用正有限值覆盖，交各阶段 CLI 限制单次写作与评测等待；`--resume` 继续使用原运行配置，不改变固定 `eval.options.timeout_s`。

## 交付与有限收尾

stdout 仅输出一行绝对 `result.json` 路径，进度去 stderr；退出码 `0/1/2` 对应 `complete / incomplete / interrupted`。参数错误不创建运行目录；目录锁冲突或恢复开关被拒时仅向 stderr 报错并以退出码 `2` 退出，不输出 `result.json` 路径。`result.json` 包含 `status, stop_reason, last_usable, latest_attempt`，路径均相对 `result.json` 所在目录。

- 每版只有一个 Implement 目录；`repair` 带原反馈 resume，同版 Coder 次数不清零。
- 只有有效的 `revise` 才登记下一版，沿用最近完整源码作 seed，重新全案例评测。
- **`complete / done`：** 须本版本本次 Implement 成功，且 Optimize 读取本次正确性/计时反馈后给出 `keep`（外部起点首轮 `keep` 须先经本次 Implement 验证；真实失败后的 `keep` 保留失败）。
- **`complete / limit`：** 须当前版本 Implement 已成功、`last_usable` 有效、无未解决的 `required_fix`、无真实失败或未结清运行，且本次运行已有读取过成功反馈的有效 Optimize 决定（`verified_decision`），覆盖两类收尾：
  - 达到版本上限而未实施的可选 `revise` 提案——交付 `last_usable` 指向的已验证配对；
  - 同版 Optimize 2 次额度已用尽后的重验成功收尾（此时最终重验结果不再进入 Optimize）。

`last_usable` 直接指向当前已验证配对的固定 Implement Schema、完整 kernel 与终态 feedback。出现 `required_fix` 或 `design_gap` 时会清空该配对，须待后续完整重验成功重建；可选新提案实施失败时可保留旧配对，但总体仍为 `incomplete`。

若 Implement 在初始化阶段因输入 Schema 未通过 Template 校验而报 `design_gap`，Optimize 自身的输入检查也会拒收（`needs_input`），须先由任务方修复或替换原 Schema。

## 恢复与产物

```sh
# 普通恢复（续跑未决动作，或校验后复用已结清终态）
python3 schema_workflow/workflow.py --resume R
# 仅在修正适配器后，恢复当前版本 Implement 已明确拒绝且未建 job 的请求
python3 schema_workflow/workflow.py --resume R --recover-rejected-request
```

```text
R/
  state.json
  result.json
  design/
  v001/implement/
  v001/optimize/01/
  v001/optimize/02/
  v002/...
```

Workflow 持目录锁，动作前和结果后原子记录。普通 `--resume R` 固定原参数，核对原输入、已交付不可变文件，以及当前 `last_usable.feedback` 直接声明的 Implement 材料根与文件映射；核对通过后，若运行已是 `complete` 或 `incomplete` 且无待决动作，直接复用原结果。Implement 中断只在原目录恢复，原 job 的查询与候选核对由 Implement 负责。已创建却没有可信终态的 Design/Optimize 不重放，结果具体指向需定位的子运行和进程，不用新子目录把未知调用当作零次。

`--recover-rejected-request` 仅重新安排当前版本的原 Implement 目录（严格 422、无 job、完整内联候选与差异检查见[Implement 恢复规则](../schema_implement/README.md#提交与恢复)）：Design 不重做，模型预算与原调用次数不变，新反馈成功后照常进入 Optimize。存在未决动作时拒绝该开关，改用普通 `--resume R` 查询原请求或 job；一次恢复启动后若中断，后续普通 `--resume R` 不再传递该开关；已 `complete` 时直接复用原结果。

源码依赖和安装见[根 README](../README.md#独立-design--implement--optimize--workflow)，固定任务见 [vector_add](examples/vector_add/README.md)。CPU 测试：

```sh
python3 -m pytest schema_workflow/tools/tests -q
```
