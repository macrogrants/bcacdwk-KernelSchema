# Implement

只读 Coder 依据固定的完整 Schema 返回完整源码，提供覆盖任务所需域和分支的 Python `Model` 入口。宿主通过正式 Agate SDK 执行全案例评测，并在同一设计的累计调用余量内安排代码修复与全案例重验。

```sh
python3 schema_implement/implement_kernel.py --task T/task.md --eval-task T/eval --schema S --gpu L20D --out R
python3 schema_implement/implement_kernel.py --task T/task.md --eval-task T/eval --schema S --reference T/language.json --gpu L20D --out R
python3 schema_implement/implement_kernel.py --resume R
python3 schema_implement/implement_kernel.py --resume R --feedback F
python3 schema_implement/implement_kernel.py --resume R --recover-rejected-request
```

## 输入与补充资料

`--schema` 可传目录、`dispatch.yaml` 或其中任一实际节点；宿主签收整目录原字节，Coder 读取固定索引、模板、raw 节点和有效视图，节点有效身份取 `root`、自身及实际 `from` 链。`--kernel` 可传完整源码目录或自足 Python 文件；`--feedback` 可重复，用于传入 Design 说明、Optimize 结论或候选修复诊断。新建 `--out` 须全新，与输入目录及保护/产品目录互不包含或覆盖。`--resume` 沿用原输入、模型、目录和累计上限；已 `complete` 且无新反馈时直接返回原结果，已因 `needs_input`、`evaluation_failed` 或 `input_changed` 结束的运行，追加 `--feedback` 亦不重开修复。

首建可重复 `--reference`，提供语言说明、环境记录或从 GPU Wiki 摘录的原文与表行（准备方法见[从 GPU Wiki 准备普通资料](../schema_design/README.md#从-gpu-wiki-准备普通资料)）；它与 `--feedback` 分开快照，`--resume` 不接受新增或替换 `--reference`。资料须为自足普通文件，或保留本地相对链接结构的完整目录：初始化检查 JSON 路径字段、Markdown 链接及可解析的本地引用，Markdown 中有效的 `/KernelSchema/<仓内目录>` 保留作 Wiki 导航；本地依赖缺失、使用绝对路径或越出本次资料范围时返回 `needs_input`（不自动联网或抓取任意 Wiki）。顶层带 Schema/kernel 摘要绑定的 JSON 属候选证据，须通过 `--feedback` 传入。Coder 按 Task 与固定 Schema 实现，保留 Contract 中已写好的 Wiki 目录并核对随附原文的版本、来源和适用范围；缺失必要依据仍记入 `gaps`。

## 运行配置与评测环境

默认模型 `qwen3.8-max[1m]`、effort `max`、最多 6 次 Coder 调用，每次 Coder 调用和每次远端等待各限 3600 秒；首建可用 `--model` / `--effort` / `--max-calls` / `--timeout-s` 覆盖（超时须为正有限值），`--resume` 继续沿用原运行配置。每次调用启动前即计数，坏返回和超时也消耗次数。进度输出到 stderr，初始化后的 stdout 仅输出一行绝对 `result.json` 路径；退出码 `0/1/2` 对应 `complete / incomplete / interrupted`。参数错误不创建运行目录；目录锁冲突或恢复开关被拒时仅向 stderr 报错并以退出码 `2` 退出，不输出 `result.json` 路径。

Coder 仅开放 native `claude` 的 `Read` / `Glob` / `Grep` 查阅全部 raw/effective 设计、DOC、固定判据和完整源码，不能写文件或提交 GPU。宿主接收完整 `files`、入口与落实说明，不采用 patch 或 shell 指令。保持当前 `HOME`、CLI 登录来源与 `CLAUDE_CONFIG_DIR`；关闭 hooks/settings 后，仅将已有 `settings.json.env` 的连接字段补到 CLI 环境，不将凭据写进产物。

运行需要 Python>=3.11、PyYAML、jsonschema；评测额外需要官方 `atrex-gateway-client`，本模块以发行版 **0.14.37** 核对和测试（发行渠道见[官方安装文档](https://atrex-gateway.alibaba-inc.com/docs/skill)）。不在宿主安装 torch、Triton、Bench 或 Ray。Agate 使用现有 `AGATE_AK` / `AGATE_SK` 或 `~/.atrex/config.json`；`KS_AGATE_CONFIG` 可指定已有配置，`AGATE_URL` / `AGATE_PROFILE` 沿官方配置解析，不输出认证字段。

固定 eval 目录包含 `reference.py` 的 `Model(**init_kwargs).forward(**inputs)`、`input.py` 的 `_make_inputs(**input_kwargs)`、非空 `shapes.json`、所需 `metadata.json` / `roofline.json` 与 `eval.json`。`eval.json` 使用 SDK 字段名：`operator,languages,requirements,harness,atrex_bench_version,mode,options,runner_overrides,deps_mode,lock_clocks`；须显式固定 `options` 中的 `atol / rtol / num_correctness_cases / bench_iters / timeout_s`，不借 SDK 默认值放宽原判据。当前适配器不能表达的额外比较器文件或原生构建返回 `needs_input`。完整例子见 [vector_add](../schema_workflow/examples/vector_add/README.md)。

`eval.json` 的 `harness` 接受 `atrex` 或 `atrex_bench`；SDK 请求中将 `atrex` 映射为服务枚举 `atrex_bench`，固定 `eval.json` 保持原字节。服务校验失败保留字段位置、错误类型和经裁剪/脱敏的消息，不保存原始 payload、失败 input、上下文或认证信息。

## 产物与反馈

产物只有 `inputs/`、`state.json`、`result.json` 与 `attempts/NN/`。源码与终态反馈固定后不再覆盖，修复进入新 attempt。`result.json` 仅含 `status,stop_reason,calls_used,schema,kernel,feedback`，路径相对 `result.json`。反馈在一处汇总入口、源码和 Schema 的逐文件 SHA-256、整体摘要、有效来源身份、落实说明、逐 case 判定/时延/单位/统计、实际环境及 request/response/job；所有反馈路径相对反馈文件。整体摘要为按键排序、紧凑 ASCII JSON 的 `{relative_path: file_sha256}` 映射的 SHA-256。

反馈的 `materials` 仅记录固定 `--reference` 补充资料的快照路径、原位置、逐文件 SHA-256 与整体摘要，供后续 Optimize 读取同份正文并追溯来源（不含历史修复反馈）。该清单只证明资料已固定，不代表模型已阅读或已用于本次实测。

## 提交与恢复

自足单文件按源码发送；真实多文件依赖打包，以官方 `prepare_uploads` / `upload_file` 和 `{archive,entry_point}` 提交。动作、固定请求和稳定幂等键先落盘。已知 job 仅查询该 ID；丢失提交回包沿官方幂等语义重发同一请求/键。短时 404、断连、未结清 cleanup、取消受理均不新建 job，默认不取消。SDK 0.14.37 没有旧上传签名 URL 刷新接口；上传进程丢失且原上传未确认完成时，明确保留 reservation 和 `interrupted`，不另造 reservation，也不把失败送交 Coder。

**恢复被拒请求（`--resume R --recover-rejected-request`）：** 仅用于下列已持久记录的 `rejected / 422 / request_validation_failed` 请求拒绝；恢复启动后，若出现未决提交或已有 job，改用普通 `--resume R`，沿已保存的请求 key 或 job ID 继续。该开关不能追加 `--feedback`；运行已 `complete` 时直接返回原结果。

- **资格条件：** 须为完整内联候选（无 `oss_files`）、`gaps` 为空，无 job、上传 reservation 或未决动作，全部固定证据与绑定一致。目前只允许重建请求的 wire body 出现 `harness: atrex → atrex_bench` 一项差异；body 不变或有其他字段变化均拒绝。
- **留档与预算：** 在原目录新建 attempt，复制原 `kernel` 与 `notes` 并复用固定 Schema、eval 与 references，为修正请求分配新幂等键；原 attempt 全部保留。不调用 Coder，不增加也不清零累计次数。`state.request_recoveries` 和新 attempt 的 `recovery.json` 记录原拒绝、原 key、原请求摘要及来源 attempt；旧拒绝反馈不混入新成功反馈的 Optimize 绑定。

## 验收与测试

只有所有固定 case 均有比较器实测通过和有效中位时延，且没有已知必需设计、覆盖或代码缺口时，才判为 `complete`。样本通过不构成全动态域证明。真实基础设施失败按 `evaluation_failed` 收口；编译、数值或代码落实失败才允许同设计修复。不另建静态证明器、reviewer、排名或性能搜索。

CPU 回归：`python3 -m pytest schema_implement/tools/tests -q`。Template 与所有输入只读；仅新候选源码由宿主写入。
