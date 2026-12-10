# R1 · 一个 Optimize 接手已有报告后怎样走到下一步

观察起点是 `/home/shaohanyong.shy/KernelSchema`（下文 K）。`gpu_wiki`（W）属于同一 Git checkout，`git -C gpu_wiki rev-parse --show-toplevel` 得 K，HEAD 为 `dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2`。本地 W 有既存的未提交工作，以下行号按观察时工作树。用于复算的 E40002 正文、TSV 和 Python 脚本均与该提交相同。首读轨迹先封存在仓外 `/tmp/fit01-optimize-frC3VQ/first-route.txt`，SHA256 为 `9d9d8f5bacfb4d506b70dce338082588bb6c6db083584e41771dce67212f1331`，之后才读历史 Optimize notes、源码装配和校验器；更早的 Design 审核没有作为输入。仅用本地文件、标准库计算和 CPU 校验。

## 首次路线

| 角色手里的问题 | 实际访问顺序和所得 |
| --- | --- |
| 从哪里接任务 | K 下先看根 `AGENTS.md`、`OPTIMIZE_SCHEMA.md` 及 README 的任务、案例入口。Optimize 方法第 25、29、47 行要求核对目标节点、条件和反馈，再按机制、相对成本、报告去查相应的 `Wiki.*`。第 47 行指类别和模板缺口规则；这一段没有把读者送进 W。第一次选择案例时额外打开了 Template 四题和 Schema Wiki 两份索引，最终用根 README 第 49 行列出的 Workflow vector_add。这两份索引不参与比较，也不是接手这个任务所必读的资料。 |
| 接到什么 | 由发布的 vector_add README→Task、固定 cases、手写 schema/dispatch、真实 006 的说明/链接，查到本机 `.schema_workflow/runs/vector_add-006/v001/implement/result.json` 指向的 `inputs/schema`、`attempts/02/kernel`、`attempts/02/feedback.json`，再沿反馈读原 request/response。看过真实 Optimize 的角色指令，要求只读提供的 snapshot 与当次候选，原仓路径仅作定位上下文。任务要求整次 `Model.forward` eager GPU event，范围含分配、选路和设备调用，无速度阈值。成功运行用的 root V1 + multi_tile V1 是设计输出，手写开发示例是 root V2 + tiled；两套不能混合绑定。 |
| 先看什么 | 按成功反馈的 `schema.files / effective_identity` 和 `kernel.files` 对到代码。root 覆盖 1..1024，包括重叠 513..1024；大分支每 CTA 256。代码 `kernel.py:179–209` 确有一次输出分配、按 n 选择和一个 kernel 提交。反馈中 case 6（N=65536）通过，`cases[6].latency=0.007135999854654074` ms，`statistic=median`，`timing_stats.runs=43`，`stddev_ms=0.00044451607900852325`。环境为 NVIDIA L20D、sm_103、Triton 3.7.1、未锁时钟。另从原始 `response.result.performance.shapes["6"].kernel_events[0]` 拿到 `calls=1, device_time_us=1.5616000000000896`，`sol.pct=null` 并给出缺 roofline.json 的原因。报告的 adapter 没有把 kernel_events 搬进简化的 cases 数组。 |
| 什么问题使我想查 wiki | 七例通过、整次入口时间相近，能否由 case 6 的 7.136 µs 和 1.5616 µs 分出调度开销，从而值得改 warp 数？先查本次计量边界，再谈 Design。任务原文没有 W 路径或 E 号；本例 README 第 9–11 行已经说明两个观察来自不同测量，并解释 100/10 是固定后端的毫秒预算。该说明本身足以阻止按差值归因。006 root 第 37–47 行的 `Wiki.Profile / Microbench / Hardware` 仍为 pending；绑定的 `Programming.Language` 是 Triton 3.7.1 load/store mask 资料，不提供时延分解。真实角色此刻无法从这些字段打开 E40002。 |
| 谁能走到正文 | 我另以**持有完整 checkout 的读者**回到 K 的 README 第 57 行→`gpu_wiki/README.md` 第 25 行 `#by-tool`→L20D / NCU 2025.4.1.0 的 E40002 `#launch`。完整目录另有 `profile/README`→Nsight Compute→nvidia-sm103→2025.4.1.0 README→同一页。正文第 5–9、55–67 行讲同一设备、算子、输入、capture，先加本窗各 launch 的同一项 duration，再取五个窗和的中位；若 launch 重叠，另计时间轴跨度。它能说明何时允许加，并不能把 Bench 两次不同采集配对。 |
| 丢掉哪些岔路 | 检查 W 的硬件、微测、编程索引后，没有把 NVIDIA 索引里 E10010 的 L20、SM103 的 B300 或 CuTe DSL 条目代入 L20D/Triton 3.7.1。打开 profiling 示例用 stdlib 从 TSV 复算。cwd=`K/gpu_wiki/examples/profiling`，`python3 -B ncu_action.py --case nvfp4_fused_moe 7` 输出 133.152 µs，退出 0；换 `--case vector_add 6` 返回 `unlisted operator/case: vector_add 6`，退出 2。交给下一人的结论是维持两分支、报告独立列两种计时，若今后需要拆开费用才要求同一输入同一时间线的依据。这一步没有触发 GPU、改写 YAML 或新增 `REALIZATION.Feedback[]`。 |

历史原稿可对照这个判断。006 的 `v001/optimize/01/result.json:7` 是 keep；同一目录的 notes 第一行把两种数直接解释成 “~80% allocation/dispatch/launch overhead”。发布执行记录说明这是推断，不能作为直接分项。保留决定和舍弃这个归因可以同时成立。006 原始目录受根 .gitignore 忽略，本机能读，普通新 clone 应从已跟踪的执行记录第 270–286 行取已公开范围。现行 checker 在 006 原始 schema 返回 `the current task index must be dispatch.yaml; remove the old or duplicate index`，退出 1；它使用旧 `dispatch.md`。不应拿手写新例的摘要冒充原成功反馈，也不应要求所有读者先迁移这份历史运行。[正式任务](../../schema_workflow/examples/vector_add/task.md) · [示例与计量说明](../../schema_workflow/examples/vector_add/README.md) · [Optimize 指令](../../schema_optimize/prompt/optimize.md) · [发布执行记录](../standalone_modules_20261122/EXECUTION.md)

## 同一数据能精确对到哪种设计

沿 E40002 第 15–17 行取 `nvfp4_fused_moe / case 7`。表的复合键是 `operator,case`；第 189 行附完整 `input_kwargs`、`launches_per_capture`、`capture_0_launch_ns` 至 `capture_4_launch_ns`、`capture_sums_ns`、`median_us`，适合脚本直接读。循 Schema Wiki 的 NVFP4 MoE dispatch，再沿 Kernel Wiki 该题 README 第 8–13 行找到源码、shape_cases、performance/ncu/result.json 和 7.csv。核对结果如下。

- wiki 的 case 7 参数字典与题包完全相等，T=1536、H=2048、I=768、E=128、top-k 8、balanced、masked routes。原报告记录 L20D、NCU 2025.4.1.0、target 10.3a、cache-control all、逐窗前 2032 MHz。原报告的 11 个候选源码 SHA256 和 7 个题包 SHA256 均与本 checkout 实物相符。case 7 的 35 个 launch 原值逐窗、同顺序换成 ns 与 TSV 35/35 相同，窗和 133.664、132.512、133.152、131.648、133.504 µs；中位窗为 capture 2。该窗两次 GEMM 为 60.672、44.064 µs，末项为 `k_finalize16` 11.776 µs。[数据和公式](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#measurement) · [原报告，第 1250–1439 行](../../kernel_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/performance/ncu/result.json)
- 目标 schema root V5 的 `when` 和 dispatch 第 4 行写 large prep、wide、**fin8**、PDL；dispatch 第 36–49 行已有 `changes.finalize_and_launch`，第 82–85 行记录源码选择。按该 case 的容量 R=T×8=12288，R×H×2=48 MiB，超过 40 MiB 的 fin16 门槛，原报告函数名亦为 fin16。这些数可以用来选“先核准被测 finalize 及其测窗，再考虑同条件宽度比较”，不能当 fin8 成绩或写入 root 的替代反馈。若下一轮拿到同一输入、代码、开关的 fin8 对照且正确性同口径，才有分辨力。提取 schema `root.yaml:145–167` 的 Device、Stack、Wiki 为 null；运行 `check_yaml.py .../root.yaml --read-only --skip-hardware` 是 3 design YAML 结构通过，显式跳过硬件。它不是当前独立 Implement 可直接接收的完整固定 Contract，正式 adapter 自身亦校验所选 Python Model/Triton 栈。[root](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/root.yaml) · [选路与已有选项](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/dispatch.yaml) · [原题入口](../../kernel_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/README.md)

## 角色、快照和报告往返

以现行 `schema_optimize.tools.runner.Run.preparation()` 单独装配正式 vector_add Task，仅写仓外，不调用 writer。得到 21 条原文件记录，包括 Task + 5 个 eval 链接文件、DOC0–6、Optimize 方法与 prompt、模板 README/starter/dispatch、可选 QSA 三文件。没有 K 根 README、W、AGENTS、skill；组装出的 prompt 搜 `gpu_wiki` 为假。原 006 Optimize 的输入 manifest 共有 35 原文件，W 命中 0，Triton 语言文件命中 1。现有任务收纳入口仍会收显式传入的资料。这里证明的是默认可达性，不是证明某个词不能出现于其他用户给的 Task。根 AGENTS 规定协作方式，未给 W 的 launcher 或 skill。角色指令见 Optimize prompt 第 3–7、20 行；Optimize `runner.py:336–358,526` 原生会话 cwd=out、加读 input、Write/Edit 限候选 YAML、禁 Bash/Skill/web；Implement `coder.py:405–417` cwd=run、只读工具、禁 Bash/Skill/web。两端都没有默认给 checkout 整树。人在 checkout 自行跑示例的结果不能登记成 writer 工具动作。[Optimize host](../../schema_optimize/tools/runner.py) · [Implement host](../../schema_implement/tools/coder.py) · [Implement 指令](../../schema_implement/prompt/implement.md)

| 阶段和已有入口 | 实际输入/后果 |
| --- | --- |
| Task 起点的 Workflow | `workflow.py:131,243–249,255–269` 把普通 `--reference` 交 Design 和首次 Implement，Schema 近邻仅给 Design。Optimize 消费 Implement feedback/result 而无同名 flag。已有 schema 的 Workflow 起点不能附 `--reference`；独立 Implement 新建时可显式提供，resume 不换。 |
| 首建 Implement | `implement_kernel.py:185–196,209–222` 快照给定资料；`coder.snapshot_reference` 检 JSON 路径、Markdown 本地链接与实际收录范围。拿 E40002 单 MD 做 supplement 返回 needs_input，首先欠同级 TSV；拿整个采集版本目录也返回 needs_input，仍欠 `../../../../examples/profiling/ncu_action.py` 等跨层链接。拿全部 W 在此次快照通过，385 文件；取原 TSV 单份也通过。只拿脚本也通过文件收集，但在这个孤立目录实际执行 `--case ...` 退出 2（根据 `__file__` 反向定位的 TSV 不在）。链接校验没有解析 Python 的任意文件依赖。 |
| 受控传递正例 | 仓外三文件目录含手写 README（L20D/NCU 条件、五窗方法、已核对 E 正文的 commit locator、两条相对链接）、原 `examples/profiling/ncu_action.py`、原 `profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv`。用真实 `snapshot_reference` 保留拓扑，宿主从所得快照复算 133.152 µs。再调用不联网的原 `implement_kernel.feedback` 和 `optimize.runner.read_feedback` 做资料传输夹具，得到 `feedback.materials[0].path/origin/files/sha256`；三个文件字节都进 Optimize manifest，脚本/TSV SHA256 分别为 `1b0b62256df1…/6f6969b87f5a…`。夹具的 cases、job 为空，无实测结果。 |
| Optimize 真正能用的内容 | `Inputs.closure` 对 `feedback.materials[].path` 实际追读，按原文件解析相对引用，记录成 `input/materials/0002/README.md`、`0003/<TSV>`、`0004/ncu_action.py`。模型按 manifest 找相应快照，用 Read/定行 Grep 查表。原相对目录此处不保留；即使由宿主试跑 0004 的脚本也退出 2。只给 `repository@ref:path` 的文本不会触发闭包下载或 checkout 读取；`runner.py:256–265` 还会剥 `#`、跳过含 `@` 和 URL 的目标。完整来源身份和可读资料是两个分别核对的事实。 |
| 决定及无报告 | 当前规则允许无值得改变之处 `keep,false`；实施缺陷 `repair,true`；有实质设计变化才 `revise`。已验证 Implement + keep 的 Workflow 在 `workflow.py:405–410` 直接收尾；外部初始反馈 + keep 才转实施，repair/revise 按预算交新的 Implement，再从其实际反馈判断。006 attempt 01 的同一 kernel 曾收到 gateway 422，feedback 第 190–193 行 `job=null, diagnosis.kind=evaluation_failed`，七行的 passed 均为 false、latency 缺失。此类无任务性能数的反馈不能靠 Wiki 代填或据此建议改算法；当前 host 将纯评价失败收束，只有具具体诊断的真实 design_gap 才可无 kernel 进独立 Optimize。 |

[Workflow 的三个起点](../../schema_workflow/README.md) · [实现材料协议](../../schema_implement/README.md) · [反馈生成](../../schema_implement/implement_kernel.py) · [测量/缺项解释](../../schema_implement/tools/agate.py) · [Workflow 状态转移](../../schema_workflow/workflow.py) · [既有 CPU 传递测试](../../schema_workflow/tools/tests/test_workflow.py)

## locator 和可执行交接各验证了什么

DOC2 第 61–72、113–121、127–137、155–157 行规定每个资料叶子一个 `repository@ref:path`；冻结用 commit，Hardware 需具体设备文件，Profile/Microbench 等可以指文件或目录；一个入口内组织多材料；尖括号表示尚未正式绑定。这里只在手写 vector_add 的仓外副本和内存文档测试，原 Contract 未改。对下表各变体执行 `schema.validate_documents`，再用源示例所在 K 的原路径作为 `schema.validate_local_repositories` 上下文（与 Optimize 接受新稿的做法相同）。否则在没有 .git 的 /tmp 单跑 CLI 会跳过本仓定位。`r` 表示上文完整的 40 位 HEAD；`p` 表示本仓路径 `gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md`。

| 仓外试填/查询 | 结果 |
| --- | --- |
| Profile = `KernelSchema@r:p`；同版目录 `KernelSchema@r:gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/` | 二者通过结构及本地 Git 对象检查。单页的规范化拼法用正式 CLI `check_yaml.py /tmp/.../root.yaml --read-only` 复验，3 YAML、0 would change，退出 0。该输入是定位格式试验，不能授权 Optimize 将 006 的 pending 改成 bound。 |
| Profile = Markdown `[说明](p#launch)` / `KernelSchema@r:p#launch` | 前者 `expected repository@ref:path`；后者在已知本仓、可用 commit 上按字面文件名查找，报 `repository path is absent ...`。页内 `<a id="launch">` 确实存在。人类交接可给该 Markdown 深链，公共字段保存可解析文件路径。 |
| Profile = `KernelSchema@r:p::made-up`；`gpu_wiki@r:profile/bad.md`；`KernelSchema@unknown-unresolved-rev:gpu_wiki/bad.md` | 均未触发错误。符号不作通用语义核验；后两者由于不匹配输入所在仓/本地无法解析 ref 被跳过。故人工另验 `git show <commit>:<path>`、实际 E 号/锚和行所述条件，不能将绿色结构检查当作资料已绑定可读。 |
| Hardware = `KernelSchema@r:gpu_wiki/hardware/nvidia/`；改成具名 L20 E10010 文件 | 目录报 `Wiki.Hardware must identify a device file, not a directory`。L20 文件能通过机械检查，仍然不能填在 L20D 上。这也解释了为现有案例保留缺口的必要性。 |

[DOC2 语法和角色责任](../../schema_docs/2.contract.hardware_specification.md#引用格式) · [定位符与本仓 Git 检查实现](../../schema_template/tools/rules/values.py) · [Template 交付规则](../../schema_template/README.md#5-交付)

可交给实现者的 Optimize writer 输出示意，针对 006 报告作当下离线判断。它没有重开这份历史运行。`files=[]` 不要求返还修改的 YAML。

```json
{
  "files": [],
  "missing": [],
  "decision": "keep",
  "required_fix": false,
  "notes": "006 attempt 02: root V1 7d955536… and multi_tile V1 74100bd6…; all seven fixed cases passed. Case 6 whole Model.forward median 0.007136 ms (43 samples); its separate one-call profiler event is 1.5616 us. Leave both timing scopes explicit. Neither a host residual nor a DRAM bottleneck follows. Keep the fixed designs. For any later same-design comparison, repeat on the same L20D, branch, masks, full cases and eager metric; identify actual source hashes, comparison and timing dispersion. A later paired attribution would need an instrumented same-scope timeline."
}
```

仓外以生产 `runner.OPTIMIZE_SCHEMA` 和 `Draft202012Validator.validate` 对以上五字段通过。notes 引用的 raw/effective 及测量来自 006，host 的实际 result 另有 status、stop_reason 等包装字段。独立跑现有 `OptimizeTests.test_relative_feedback_closure_keeps_original_measurement_bytes` 和 `test_no_kernel_only_accepts_real_design_gap_result`，2/2 通过。校验使用已有 `/opt/venv/python3.13.12/bin/python3 -B` 的 PyYAML 6.0.3 / jsonschema 4.26.0；默认 python3 没有 PyYAML。未跑真实产品模型、GPU、runner 或任何外部请求。[Optimize 决定协议](../../OPTIMIZE_SCHEMA.md) · [测试](../../schema_optimize/tools/tests/test_optimize.py)

## 可小修之处与 R2 问题

1. 完整 checkout 的 Optimize 第 47 行或 W 问题导引能否给一个直接动作，让看到报告的人从“这个数是整次 forward 还是本次 launch”走到一个与设备、工具版本和测窗一致的 E/表行？用上述 vector_add 无匹配及 MoE 有匹配作双向验证；保留原案例诚实的 pending 和归因边界。
2. 从更贴近独立 writer 的视角，最少给哪些字节可读到同一结论？已证实小型自足补充材料能从 Implement 传进 Optimize。可比对“只有指针”“原页被切断”“只给小表及来源、范围说明”三种；只要可选页面或简单的本地准备说明足以交接，就无需打开任意 checkout、扩展公共 Schema 或把整库强塞进 prompt。
3. 同一份 MoE 报告已有 35/35 同原值、具名 kernel 和源码哈希；陌生 Agent 能否从公开的 `dispatch→原报告→W` 或反向自然找到 `fin16` 这个适用边界，并将下一轮聚焦到同一选路的对照？优先考察有任务动词的交接说明，验证正例时不授予虚构性能结论，缺结果仍可保留已有设计。
