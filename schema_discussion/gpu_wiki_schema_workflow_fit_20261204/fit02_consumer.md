# R2 B · Optimize 和 Implement 实际收到哪些资料

**优先把已有资料送到工作窗。** Task 新建 Workflow 已能将自足普通资料带给 Design 和每一版新建 Implement，再经 `feedback.materials` 给 Optimize。现有 Schema 起步、尤其外部反馈起步有另一个问题。外部 result 自带资料可让第一次 Optimize 判断，也可让随后一次 repair 读取；本轮 Implement 发出的新 `feedback.materials` 却为空，下一次 Optimize 已没有那份正文。角色方法里补一句 Wiki 在哪里，能帮持有 checkout 的人选材，无法覆盖这个缺口。[Workflow 调用](../../schema_workflow/workflow.py) · [本轮离线探针](fit02_consumer_probe.py)

## 从真实角色走到可交接的决定

先读正式 Optimize/Implement 模块与角色 prompt，再从公开 vector_add 入口找到历史反馈；另从已有 MoE 的 dispatch、源码入口和原始 NCU 报告向外找相应 Wiki。实际首读记录封存后才打开两份 R1 报告，SHA256 `e6e277e0bbbeb0929c7cc8be5f520846fd22452cfdbf457fc21e423c9e5dbc1c`。这次经过 E50005 才发现 API 的 `do_finalize` 和 kernel 的 finalize 宽度是两件事。以下保留能改变当下决定的证据。[冻结轨迹](fit02_consumer_firstread.md) · [R1 Optimize](fit01_optimize.md) · [R1 Design](fit01_design.md)

| 接到的材料和问题 | 证据、决定及下游动作 |
| --- | --- |
| Python/PyTorch + Triton 的 vector_add-006，是否改设计 | 从 `v001/implement/result.json` 到 `attempts/02/feedback.json`，再按 `materials[].path` 和逐文件 SHA 找到官方 Triton 3.7.1 资料。历史 Optimize manifest 的 `0031/triton_3_7_1_language.json` 保留 upstream commit `f797708c…` 的 API 原文。false mask 抑制相应地址的 load/store，`other=0.0` 提供无效 lane 的 load 值；随后的加法是否被屏蔽、最终指令和性能要另证。核源码分派及尾块、root/multi_tile 的有效身份，再读固定反馈。7 例真实通过，整个 `Model.forward` 的 GPU eager median 5.120–7.136 µs，case 6 为 43 个样本。环境实际回报 L20D / sm_103 / Triton 3.7.1 / Python 3.12.3；缓存的 environment.json 没给 Python 版本。本次离线交给下游的选择是 `keep,false`，保留两个分支与 Task 的重叠优先级。独立 profiler 的 1.5616 µs 与 7.136 µs 不能分解出 80% host 或 launch 开销。 |
| 旧 vector_add-005，缺绑定能否靠资料补成绩 | `attempts/01/feedback.json` 为 `needs_input`；`cases=[]`、`environment={}`、`request/response/job=null`。有源码但 false-mask 保证尚无正式绑定，给出具体 `Wiki.Programming.Language` 或同实现产物待核。005 不重开；006 是有独立 Design 与正式绑定的新运行。另一个负例 006 attempt 01 的 422 是网关请求校验故障，也不让 Planner 改数学。006 使用旧 `dispatch.md`；下面当前接口的演练另用受跟踪的 `schema_workflow/examples/vector_add/schema/dispatch.yaml`，有效身份及实测各归原任务。 |
| L20D NVFP4 MoE，历史 case 7 能否给目标 root 作证 | 由真实 Schema 的 root `Source`→`kernel_wiki` 该题 README→`performance/ncu/result.json`，在仓库根 README 另进 GPU Wiki 的按工具路径→E40002→同号 TSV。`T=1536,K=8,H=2048` 时 `R*H*2=48 MiB`。原代码 `nvfp4_moe.cu` 第 9340 行起先判 FIN16MB 门槛，再判 fin4，最后 fin8。200 行原表只给 35 个 duration 和窗口，不含 kernel 名。回看报告，五个 capture 的末项都是 `k_finalize16`，中位窗的末项 11.776 µs，五个窗和的中位数 133.152 µs。Schema root 写 fin8，split_k 写 fin4。把原值交作“已测 fin16 的比较起点”，计划在相同输入、路由、开关、实现和比较器上取得 fin8 对照。`changes.finalize_and_launch` 已有宽度参数及上下游，`code_selects` 记录源码，暂不改 Design 或添加 `REALIZATION.Feedback[]`。该提取样题硬件/软件/Wiki 为空，单靠此页无法成为现役 Python/Triton adapter 的完整任务。 |
| 独立的具名 B300 案例及错误卡型对照 | 根 README → `gpu_wiki/README.md` 按工具 → E40001 `#gemm-hot`。在 B300 SXM6 AC / NCU 2025.4.0.0 热报告的 4096³ BF16 / 256×128 行，`(43,549,696+67,417,088)/84,864=1307.584 GB/s`；宽度 256×256 另有读写、84,608 ns 单次与 80.603 µs 另窗 graph 均值。交给 Coder 的是优先比较两个 tile，固定相同 GPU、形状、冷热/采集方式与端到端验收，单独记录字节与分母。H100 PCIe 的 E40008 有 999,552 ns，却缺同一 action 的 DRAM 读写字节；纵使其**导入工具**也是 2025.4.1.0，原采集为 2025.1.1.0、CC 9.0。不能从 B300 或 L20D 插入分子。 |

[真实 vector_add 示例及计时说明](../../schema_workflow/examples/vector_add/README.md) · [受跟踪的 005/006 执行记录](../standalone_modules_20261122/EXECUTION.md) · [历史原反馈（本 checkout 的忽略目录）](../../.schema_workflow/runs/vector_add-006/v001/implement/attempts/02/feedback.json) · [MoE 原报告](../../kernel_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/performance/ncu/result.json) · [本题调度](../../schema_wiki/aka-cuda-operators-20261030/operators/moe/nvfp4_fused_moe/dispatch.yaml) · [B300 原表](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#gemm-hot) · [H100 缺项](../../gpu_wiki/profile/nsight-compute/nvidia-sm90/2025.1.1.0/E40008-h100-pcie-traffic-and-stall-metrics.md)

## 3 个问题，1 个文件足以交给 writer

夹具要复算 B300 该 action 的 GB/s、L20D 该输入的五窗中位 µs，并从原报告核实所测 finalize 的具体入口。第 3 问要的是实际执行的函数，技术栈或默认开关不算答案。这批历史资料在夹具里只用来演练选材和判别适用性，vector_add 的 case 数与时延不会从中生成。

| 输入给现有通道 | 尺寸、实际可达性 | 其字节能复核的内容 |
| --- | --- | --- |
| 指针 JSON，只有 E40001 正式提交 locator 和 SHA | 1 文件，248 B；Implement 能固定。原文件未随指针打开 | 0/3。可在 checkout 找原件；在只给快照的工作窗没有数值正文。 |
| 单独的原 E40001/E40002 Markdown | 各 7,213 / 6,797 B；Implement 单文件 `snapshot_reference` 均报 `needs_input`，存在范围外 Markdown 链接。反方向，Design `Inputs.closure(E40001)` 实收 385 件、5,297,874 B | 单页线下阅读对各自方法有帮助，但这种**同一个参数**并不能按小单页贯穿两端。 |
| 原 E40002 TSV | 自足 1 文件，61,594 B，200 个 `(operator,case)`，其中 case 7 的 35 个 duration 可逐项核 | 1/3。缺 B300 原行及执行函数名，设备、工具版本和采集口径也宜同正文及原报告一并核对。 |
| 整个当前 `gpu_wiki/` | 385 文件、5,297,874 B，Implement 整目录接受。按文件内容不分大小写搜 B300 为 140 件、4096 为 117 件、`nvfp4_fused_moe` 为 4 件、`finalize` 为 8 件、`k_finalize16` 为 0 件 | 2/3。能复算两种量，缺实际函数名。单独的 `kernel_wiki` 原报告能补齐。 |
| 从两个 Wiki 页、TSV 与原报告窄取内容 | 2 文件，5,480 B，`scope.json` + 原 TSV 的原始表头及一条原行；也可把同一表头与行放入 JSON，一文件 5,518 B | 3/3。在 Implement 保留目录，Optimize 平铺后仍能得到 `1307.584`、`133.152` 和五个 `k_finalize16`。无需运行 Wiki 脚本。 |
| 既有正式 Triton 语言资料 | 1 文件 13,664 B。本题需要 mask 时直接复用正式资料；与 2 文件证据包合计 3 文件、19,144 B | 独立回答 mask 的版本/原文/适用指针类型，不参加三道性能题评分。与例子的 environment.json 可重复 `--reference` 传入。 |

切片以 `KernelSchema@dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2:<path>`、原文件 SHA、段落行号或 TSV 复合键 / JSON selector 记录四个来源。每个原件与该提交的 `git show` 字节相等才摘取。表连单位、冷热、设备、NCU 版本和原分母一起保留，派生文件单独计算 SHA。当前工作树另有未提交 Wiki 修改；未把目录整体标成该 commit 可重现。`snapshot_reference` 返回的目录摘要绑定本次收取的文件映射；上游文档的提交身份还得另外核对。[切片构造和复算](fit02_consumer_probe.py) · [E40002 原表](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv) · [Triton 3.7.1 的已有自足资料](../../schema_workflow/examples/vector_add/triton_3_7_1_language.json)

**实际发送给 Optimize writer 前的 UTF-8 文本量。** 非远端调用截在 `opt.Run.call`，同一当前 Schema、Task、两分支源码和同一静态诊断。0 reference 的输入 manifest 30 条，prompt 353,323 B；单文件切片 + 原 Triton JSON 为 32 条、373,803 B；全 Wiki + 原 Triton JSON 为 416 条、5,859,100 B。后两者包含同一份语言资料，选择少量原始材料使本夹具的请求正文约小 15.7 倍，还能核实原报告中的函数名。二文件切片加语言的 prompt 为 373,889 B。数字是该 run 路径下 host 组装的字节，含方法、完整 effective schemas 等，只用于比较材料选择，不能折算成模型点击率、答对率或 GPU 速度。Design 在默认目录真实发现 18 个候选 Schema 近邻；显式提供的 3 个材料由 `explicit_reference_files` 单独固定。`SELECT_SCHEMA.references` 的上限 3 约束的是 Schema 近邻，不约束 Wiki 行的选择。[Design 选择与写作装配](../../schema_design/tools/runner.py) · [Optimize 内联正文](../../schema_optimize/tools/runner.py)

## 主机生产接口怎样联通，怎样丢材料

| 首建入口 / 变化 | 运行探针所得 |
| --- | --- |
| Workflow，Task → Design | 首个计划真实落盘的子 argv 含两次 `--reference`（普通包和现有 Schema 目录）。`schema_reference_directory` 按直接 `root.y*ml` 与唯一 `dispatch.yaml` 分两类。Design notes 下一步走 `--feedback`，普通包走首次 Implement 的 `--reference`，Schema 近邻只到 Design。新设计版本重新给普通 `--reference`，同版 repair resume 用原资料；旧 state 缺 `material_references` 时，代码回退按 `config.get('reference',[])` 分类。 |
| Workflow，Task + 已有 Schema → Implement | 首个子 argv 给 Implement，零 reference 如常工作；若同时传 `--reference`，creator parser 在创建 out 前退出 2。**独立 Implement 首建同一输入能传此 flag**，resume 会拒新 reference。 |
| Workflow，Task + Schema + kernel + 外部 feedback → Optimize | 首个子 argv 是 Optimize，最多 1 次调用，输入 `--schema --kernel --feedback`。带 `--reference` 同样被 Workflow parser 拒绝。独立 Optimize parser 有 repeatable `--feedback`，没有 `--reference`，直接加 flag 也退出 2。Optimize 从 Implement result 展开 `materials[].path`，已有材料随反馈可用于此轮。额外普通资料混写成“候选反馈”模糊来源，孤立的外部成绩或 Wiki 不能代替完整真实反馈。 |
| 外部 result 自带资料 → Optimize repair → 新建 Implement → 再 Optimize | 第一次 Optimize 看到切片正文，给 `repair,true`。`Workflow.consume` 在外部起点把此前反馈和 Optimize result 一起以 `--feedback` 传给 Implement。本轮 `freeze_feedback` 确实把先前的 `scope.json` 固定到 `inputs/feedback/`（1 份）；`reference_paths=[]`。用真实 `imp.feedback` 生成本轮反馈后，`materials=[]`，新的 Optimize `preparation()` + `read_feedback()` 未收 `scope.json`（0 份）。两轮均无候选实测。外部起点如 `revise`，`version(..., [opt_result])` 传到新 Implement 的只有新 result、schema 与原 seed 等，旧 feedback 不在该版列表；本探针核了组参，未伪造可用修订并跑评测。 |
| Task 本身在固定前已有相对本地资料链接 | 在 `/tmp` 另建 Task，正文明确链接 `references/scope.json` 和 `references/case7.tsv`，并保全依赖。真实 `imp.initialize` 在 `inputs/task_materials` 收到原文；真实 `opt.Run.preparation` 再由 Task 闭包内联原文，未依赖 `feedback.materials`。适合可在创建时准备的 Task。已锁定的旧 Task 或旧 Run 没有这个入口时，改写原件会破坏其身份。 |

`imp.prompt` 明列 `Fixed supplementary references` 的绝对目录、`Task external bindings`、`External repair feedback`，`state.json` 记录 origin、每文件和整体哈希；没有 Git E-ID registry。`opt.Run.preparation` 给当前 `input/manifest.json`，`opt.execute` 内联完整输入、有效 Schema 与 `from`。在本例 `scope.json` 实存 `input/materials/0029/scope.json`，其相对表名在同目录找不到；按 manifest 的 `source` 找到同一**原目录**下的 `case7.tsv`，随后读 `input/materials/0028/case7.tsv`，SHA 与 `feedback.materials[].files` 相同。Optimize 的 source 是 Implement 固定的 `inputs/reference/000/…`，内层原上游的 locator 要从材料或 retained origin 查。该工作窗能 Read/Grep 两个文件，不能 Bash 运行脚本；首轮若传了按 `__file__` 查库的脚本，人在原工作树能运行不等于 Optimize 在扁平布局可运行。[Workflow 参数、消费和恢复](../../schema_workflow/workflow.py) · [Implement 快照、补充资料与反馈](../../schema_implement/implement_kernel.py) · [Optimize 的收取和 prompt](../../schema_optimize/tools/runner.py) · [两端角色提示](../../schema_implement/prompt/implement.md) · [Optimize 提示](../../schema_optimize/prompt/optimize.md)

**单独复核外部材料绑定的两个失败案例。** 保持 Schema、kernel、result 和 feedback 原字节，把上次 Implement 的临时 `inputs/reference/000` 移走，再单独试一次只在 `scope.json` 追加一个空格。两次都调用真实 `opt.read_feedback` 和 `feedback_evidence`，前者未报告该目录缺失，后者未报告新快照哈希与 feedback 所声明材料哈希不一致。原因是 `Inputs.closure` 对普通 JSON 的 `path` 带“存在就追”语义，`feedback_evidence` 验的是顶层 `schema/kernel.files/sha256/effective_identity`，未比 `materials[].files`。Implement 拥有原 state 的 `coder.check_manifest` 在两个对照都检出问题。这个结果限于单独/外部移交的材料收取；Workflow 创建时显式登记的源资料本身另受 `check_inputs()` 保护。读取者可按现有文件清单复核，不能拿丢失的 E40002 读数颁发结果。[Optimize 本地引用与反馈绑定](../../schema_optimize/tools/runner.py) · [Implement 校验固定文件](../../schema_implement/tools/coder.py)

## 三种作者字段与交接约束

| 应写在哪里 | 可表达的内容及边界 |
| --- | --- |
| Design | 写作回复只有 `files[],notes,missing[]`，选近邻另有 `references[{id,purpose}],notes`。root `CONTRACT.Hardware_specification` 已有 Device/Architecture、Stack、`Wiki.Hardware / Programming / Microbench / Sota / Profile`；每叶一个 `repository@ref:path`，`Hardware` 要具体设备文件。有独立绑定资料才让有权限的 Design 录入，`<...@pending:...>` 是缺口。E 编号、页锚、表行、上下游 SHA 可写普通资料或交接 notes。Schema 近邻 id 是被发现的目录标识，和 E 号没有自动对应。 |
| Optimize | 回复为 `files[],notes,missing[],decision,required_fix`。`keep,false` / `repair,true` 保持整份 Schema，`revise` 需有效 DESIGN、必要 REALIZATION 或节点适用域真正变化，并返回包括 dispatch 的全套 raw。Task、CONTRACT 不可改；无可信决定填 `missing[]`、decision/required_fix 为 null。真实 MoE 的参数与组合已能记在 dispatch 的 `changes`，无需把每种测量建新节点。`result.json` 只给 `status,stop_reason,calls_used,schema,notes,decision,required_fix`，未列原反馈和 supplements。 |
| Implement | 模型回复 `files[{path,content}],entry_point,notes,gaps[{kind,detail}]`；`needs_input/design_gap/implementation_failed` 已区分材料、设计与落实。host 的 `result.json` 为 `status,stop_reason,calls_used,schema,kernel,feedback`；attempt feedback 中 `materials` 只描述固定 references，和 `cases/environment/request/response/job` 分开。`REALIZATION.Feedback[].Item/Choice/Evidence` 只支持有真实实验依据的 `Prefer` 替代。上述 Wiki 外部观察或便携资料不授权 Coder 改 Schema，也不向空 cases 写数。 |

[DOC2 引用与占位](../../schema_docs/2.contract.hardware_specification.md#引用格式) · [DOC6 有证据的替代反馈](../../schema_docs/6.realization.md#有证据的替代反馈) · [Design 回复](../../schema_design/tools/runner.py) · [Optimize 决定](../../OPTIMIZE_SCHEMA.md) · [Implement REPLY_SCHEMA](../../schema_implement/tools/coder.py)

## 下一轮可按什么优先级验证

1. **先改接手位置的一句话与例子。** 在现有 Design/Optimize 按问题查 Wiki 的段落、Implement 核对绑定的段落和 Workflow 示例，让有 checkout 的准备者从“设备 + 栈或报告版 + 要判别的对象”进入 `gpu_wiki/README`。示例用已存在 `--reference` 的组合，展示一个完整自足文件，或一条原表行和带本地相对链接的说明。模型只得到快照时给 `manifest` 查找示例及“缺同窗分子/不同版/不同节点”动作。接手者不需要预读整库，公开 Schema 不需要 E ID 或更多公共字段。
2. **若要支持固定 Task 的已有 Schema 起点，接口需覆盖整个链。** 先复用 Workflow 已有 `reference/material_references` 分类、输入哈希、Implement 首建 `--reference`、逐新版本转发。已有 Schema 只接普通资料，Schema 近邻仍只服务新 Design。外部起点第一步就是 Optimize，若要求这次也能读另给的普通资料，需要独立 Optimize 的可选材料入参或等价的单独只读通道；把它只转给 Implement 会漏首轮。优先复用普通资料边界检查、`Inputs.file/closure` 与现存 manifest，将普通材料与候选诊断保持可区分。无资料、无 `materials` 的旧反馈、已有 `needs_input` 和 resume 固定输入仍按原协议运行。若仅改善新 Task 起点，文档和小包已足够，新增 flag 不是该范围的前置条件。
3. **若要宣称外部资料可按原件复核，先测声明的绑定。** 针对 `materials[]` 已声明的路径/文件/整体哈希做有针对性的核对，用已有映射摘要算法或等价已有逻辑。不要把任意普通 JSON 的所有 `path` 一概变成必须存在。旧反馈未声明时按原逻辑，给已有结果可读性和源料确实缺失设计不同断言。单独的 caller 验证优先于新增自动 Wiki 爬取、强制索引和全量内联。

**下一轮可直接复用的端到端 CPU fixture。** 当前受跟踪 vector_add Task/Schema/eval + 现有 Triton 3.7.1 文档 + 窄切片。人为构造一个仅用于离线检查的完整安全掩码源码，令 `N<=512` 才走 1024-tile，在 `N=513` 静态即可证实与 Task 的 overlap 选择冲突。经 `imp.initialize/prompt/coder.materialize/feedback/result`、独立 `opt.main/execute/read_feedback` 到 writer 回调，在平铺 manifest 两侧重算三个历史答案（其中一个取原报告函数名）；回调按该静态缺陷返回 `repair,true`、`files=[]`。正例保持原 Schema 哈希，实际 case、device、job 为空；负例去掉原结果携带目录、替换内容、把 `--reference` 放到旧入口、用 fin16 冒充 fin8、给 H100 缺项塞 B300 分子，均有明确预期。历史 006 是另外的 `keep` 对照。原业务代码、现存运行、用户 Schema 都未修改。这里验证的是材料收取、实际 prompt 及确定性回调，未调用模型、远端或 GPU。[CPU 程序](fit02_consumer_probe.py) · [原仓已有 Workflow 往返测试](../../schema_workflow/tools/tests/test_workflow.py)

从仓根复核，所有新运行均在 `TemporaryDirectory`。本机 `/opt/venv/python3.13.12/bin/python3` 有 PyYAML 和 jsonschema。另以现有 pytest 环境跑了 11 个 Workflow 组参、版本与 resume CPU 用例，11 passed，29 deselected；这些原仓用例的模型/业务子 CLI 替身与上面直接调用实际材料收取的探针互补。

```sh
/opt/venv/python3.13.12/bin/python3 -B schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit02_consumer_probe.py
PYTHONDONTWRITEBYTECODE=1 /tmp/aka-r4-validation-venv/bin/python -B -m pytest -q -p no:cacheprovider schema_workflow/tools/tests/test_workflow.py -k 'reference_requires_the_design_start or references_reach_design_and_only_materials_reach_implement or repair_resumes_one_directory_and_accumulates_calls or external_repair_first_build_and_reserved_optimize or fixed_materials_reach_each_new_version_without_readding_on_repair or revise_new_version_retests_and_uses_latest_source or resume_cannot_replace_references'
```
