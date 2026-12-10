# 第二轮 FA4 设计收件与可复用资料

## 冷交接

先在仓外新目录仅放 `dispatch.yaml`、`root.yaml`、`packed_persistent.yaml`、`split_kv.yaml`。按 Implement 角色给定 L20D/SM103、CuTe DSL 4.6.1、B=3、Q=[32,32,32]、KV=[512,384,256]，要求完整 forward 和输出合同。在读取首轮报告、案例 README、Wiki 和宿主代码之前记录了以下判断。

- 总 Q=96、K=512，默认 split 门的 W=ceil(512/128)=4，未到 16。C=3×ceil(96/16)=18，在 148 SM 的默认配置下未达四波，采用 root 紧凑静态、双 KV loader，分开计算 rescale。节点的 cpad=ceil((96+2×15)/16)=8 对，三个请求各两项有效工作。第一请求第一个 query 可见 j=0…480。源码选路给出这个代表输入的路径，其余覆盖仍沿交接的 dispatch 处理。
- 16 项 ABI、FP8 HND 页、16/1 heads、D=256、page64、两项尺度、右对齐 causal、BF16 `[96,16,256]` 输出都在共享 Contract 内。要同时检查返回对象与 `out` 为同一对象、原地写回及两个命名输出的 atol=0.06/rtol=0.04；计完整 standalone callable。加载在途完成、双 CTA 累计 MMA、384 threads/CTA、512-column TMEM 是已定实施条件。
- 八个 Wiki 叶全为尖括号 pending；题源和 golden 有固定 locator，四个文件中没有原 Python 文件、CuTe 4.6.1 的实际编译结果或本例测窗。Implement 方法能指示查看 Hardware/Programming、按 DOC2 判断绑定状态、必要时用已有 `--reference`。仅拿到这组文件时没有可打开的 GPU Wiki 实体入口。可先追踪原始 oracle 和已有事件；若某个 API 或测量决定确实受阻，通过交接定位所缺资料。后在原题 commit 验得 `reference.py:114–118` 写回再返回 `out`，给定图用代表样本与原题 30 个 `shapes.json` 输入精确相等 **0** 个。[root](../../schema_template/examples/fa4_prefill/root.yaml) · [dispatch](../../schema_template/examples/fa4_prefill/dispatch.yaml) · [Implement](../../IMPLEMENT_SCHEMA.md) · [原题参考](../../kernel_wiki/aka-four-problems-20261019/fa4_prefill/reference.py)

## 实际作者能拿到什么

在现行 Design `execute` 只拦截最后的模型调用，检查已经组装的写作请求和 manifest；Implement 用原 `initialize/prompt/feedback`，Optimize 用原 `read_feedback`。两端运输控制用支持的 vector_add，feedback 没有 job 或 cases。FA4 单独跑到 `schema_view`，root V8 的有效身份为 `2b20f1c577af9d6a59fa0d4f0eb2da387012ad913cb44f8184f5af4d6bce45ce`。用**仅供分离语言检查的有效 eval 夹具**继续 initialize，收到 `Schema implementation stack cannot be expressed by this Python Model/Triton adapter`。原 FA4 题包也缺此入口要求的 eval.json。未发起写作、GPU、远端或候选评测。[探针](fit02_authoring_probe.py) · [Design 宿主](../../schema_design/tools/runner.py) · [Implement 宿主](../../schema_implement/implement_kernel.py) · [Optimize 宿主](../../schema_optimize/tools/runner.py)

| 明确输入 | Design 写作请求 / manifest | Implement / Optimize 收件 |
| --- | --- | --- |
| 无链接的普通 Task，无 reference | 53 个固定文件、18 个 Schema 近邻、0 个 GPU Wiki 文件。可从既有 Contract 推导选路与 ABI。 | 裸 FA4 的有效视图仍是原 pending。临时把支持栈 Schema 的 Profile 填成真正已提交的 E40002 文件 locator，不加 reference，effective 有 locator，页/表均为 0。 |
| 显式传原始 E10001 卡档 | 438 条记录，其中 385 个显式文件、5,297,874 B，均来自 GPU Wiki。该卡档写的是 B300 SXM6 AC。 | 孤立卡档因页外指向 E20043 被拒。孤立 E40002 因缺同号 TSV 被拒。首轮独立得到 E40002 全页在 Design 同样扩至 385 件。 |
| 只有 E40002 的裸 `repo@commit:path` 文本 | 1 件 141 B，未读取原页。 | 指针文件等字节进入两端，未触发 Git 获取。 |
| 既有普通 `environment.json` | 1 件 1,344 B，含采集时间、缓存性质、L20D/148 SM 与 CuTe 4.6.1。 | 同一 SHA-256 前缀 `00222f8edfcb31e6` 到 Optimize。另以 006 的真实 Triton 语言定位符填当前支持栈的仓外副本，显式提供原 JSON，实收 SHA-256 `c6c0db0d563f16ce…`，与所指历史 commit 的 blob 字节相同；Profile 仍 pending。 |
| 手写一条有范围的说明、一个固定来源，或选段连显式表行 | 分别 1 件 353 B、1 件 4,110 B；后者的各原文、表头、复合键以及最后一个 capture 列实际已在写作请求。 | 两份均先经 `inputs/reference`，按 `feedback.materials` 进入 Optimize manifest；字节摘要分别为 `ee570710faeca20c…`、`c2f24e1090032afa…`。原题与 schema 完整性没有借此获得任何新验证。 |

Task 的 Markdown 链接、CLI 文件名、Contract locator 有三个不同结果。复制原 E40002 和 TSV 到隔离目录，Task 里可点的 `[measurement](E40002-…md#launch)` 实收整页 **6,797 B** 和 TSV，然后报缺包外的 `ncu_action.py`。Design 和 Workflow 的真正 CLI 给 `--reference '实页.md#launch'` 都在参数阶段退出 2。DOC2 的 Profile 使用 `KernelSchema@dd4836f7c2b2cbf8d8acac29bbccc5dff78292f2:gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md` 则在本仓结构及 Git 路径检查中通过；加 `#launch` 失败。锚点适合人在可浏览原件中导航。冻结后一个叶子仍是一个正式来源，额外题解与原表可作普通资料，不应从收到附件推断已绑定某个 pending。Workflow 的已有 Schema 起点加 `--reference` 实际退出 2；已有 Schema 的独立 Implement 首建可接该资料，resume 用原快照。[DOC2](../../schema_docs/2.contract.hardware_specification.md#引用格式) · [CLI 分流](../../schema_workflow/workflow.py) · [首轮 Design](fit01_design.md) · [首轮 Optimize](fit01_optimize.md)

## 怎样选择资料，以及它会改变哪一个决定

**先取能影响当前对象的最小来源。** FA4 的 `root.MAIN.LOAD_QK` 在 kc 的 done 要等 pair 事务字节；`Released` 又要等 MMA 的 QK 已归还，才可覆盖槽位。E70003 的 `async-copy` 段能校准从 global 到 shared 的 expected-bytes 与 shared 到 global 的 bulk completion；真正参与的两个 member、槽位索引和归还边来自 root。该段不授予更换 loader 的设计权限，也未解决 4.6.1 精确 API 或实机编译。E70008 的 prefill 段可以核对 HND 与因果位置，其“返回输出 tensor”不足以写出 alias 和副作用，须回合同/oracle。架构有 CC 10.3 也不能将 E10001 的 B300 每块 232,448 B opt-in 填为 L20D 已测资源。清晰任务可无 Wiki 编写；若某个新方案依赖尚无来源的能力，只留该决定待补。把源页绑定进每份 Schema 或抄整表不会解决这些具体缺口。[E70003](../../gpu_wiki/programming/cute-dsl/E70003-async-copy-and-pipeline-completion.md#async-copy) · [E70008](../../gpu_wiki/programming/cute-dsl/E70008-paged-attention-forward-and-backward.md#fa4-prefill) · [E10001](../../gpu_wiki/hardware/nvidia/E10001-b300-hardware-specifications.md#identity)

**手写小资料适合一次判断。** 353 B 对照只写事务方向、完成条件、对应 FA4 root、未验证范围和固定来源；自足 TXT 用现有接口就能穿过三个模块。普通环境 JSON 与已绑定的 Triton 文档是仓内现成样本。手摘的弱点是少一句设备/版本、遗失表头或多次转述容易扩大结论。单给来源指针也不能让隔离作者核对原文。[普通资料示例](../../schema_workflow/examples/vector_add/README.md) · [原始语言摘录](../../schema_workflow/examples/vector_add/triton_3_7_1_language.json)

**重复查询可在宿主侧选定段和数据，仍交普通 reference。** 仓外试件读取固定 commit 的 E70008、E70003 各 19–23 行及 E40002 3–9 行，记录 E 文件 locator、原文件/选段 SHA-256、页内 id、行区间、原文。另显式带入 E40002 TSV 表头和唯一 `fmha_fp8/0` 行，保存整表来源与 SHA；选择前正文中该 TSV 链接决定数据依赖，`ncu_action.py` 此次只是另一个可复算入口，登记原位置及用途即可。若要求运行该脚本，则它连同其按 `__file__` 寻找的完整表和相对目录构成运行依赖；Optimize 的逐文件编号快照只保证可读字节。其他平台、相关 E 页、README 返回链接均只供另查。试件用一个 JSON 存原引用文本及原目标→随附资料/仅导航的对照，复制后无需拿临时 cwd 解释相对链接。另一种小目录可直接保留选定全文表与同版的自足介绍，适合仍须选择其他行时；无需增加 TSV 选择 DSL。E70003/E70008/E10001 工作树整页此刻与 HEAD 不同，试件直接读取 commit blob，前两者各 19–23 行另核恰好相同。本试件的 4,110 B 也展示了选段边界：E70008 的通用适用条件另在前言第 5 行，E70003 的适用条件亦在前言；当某一结论依赖这些行，应把它们作为额外的明确选段。原页有放在标题前的 anchor，也有正文内的 detail anchor；不能假定每个 id 总拥有一个完整二级标题。未提交材料可按快照摘要注明来源，不冒写 commit。[E40002 正文](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch) · [原始 TSV](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv) · [复算脚本](../../gpu_wiki/examples/profiling/ncu_action.py)

收到的实际行是表头第 1 行、数据第 22 行，含换行的原行 SHA-256 为 `80a958ef8aa19adc9ddf25f315712db9856e17db7877f0e4daf5ea6965dd9881`。五个 capture 各一 launch，窗和依次为 22,016 / 20,672 / 20,832 / 20,864 / 20,736 ns，中位窗 2。它是 L20D、NCU 2025.4.1.0、`fmha_fp8` 的单请求 2048/2048、12/12 heads、D64/page16、返回 LSE，按 GPU launch duration 计。它能教人按窗聚合。FA4 root B=3 需要含 wrapper 的完整 forward，两个指标的对象、输出和测窗均不同。选段/原表可重复用于 Design 核计量假设及 Optimize 解读既有反馈，不能作为本节点的候选成绩。[原表](../../gpu_wiki/profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-times.tsv) · [FA4 30 个历史输入](../../kernel_wiki/aka-four-problems-20261019/fa4_prefill/shapes.json)

## 现成能力与最小入口调整

1. 从角色入口接单的人，最缺一条**按当前问题走到实体资料，再选给隔离作者**的说明。完整 checkout 的 Design §1、Implement 对应段可用一个 [GPU Wiki 入口](../../gpu_wiki/README.md)，配“展开到卡/栈/报告的一段；核卡和版本；若下游要读，让宿主传自足资料”。`Run.preparation` 固定方法文件但不递归其 Markdown 链接；Design/Optimize 原生进程 cwd 为各自 out，读 input、候选目录限写；Implement cwd 为 run，Read/Glob/Grep 可读其指定材料。因此单改文档链接不能让零参考的自动作者读到原 Wiki。作者 prompt 适合用一句话教读 manifest 的实际快照、回填哪一判断或指出哪项缺口。若要求零 reference 作者也能自助选择，要给它真实可读的受限入口或宿主响应显式选择；只给目录名/外仓路径做不到。选择与必要性分开，正常零资料任务可继续。[Design 准备及启动](../../schema_design/tools/runner.py) · [Implement 原生工具与 cwd](../../schema_implement/tools/coder.py) · [Optimize prompt](../../schema_optimize/prompt/optimize.md)
2. 从 CLI 初始化的人，最缺**现有普通资料参数的可复制用法**。工作流 Task 起点和独立 Implement 首建均可传同一自足文件；Optimize 按 `materials[].path` 读。单次可手写；重复生产时可加离线选材说明或独立小 helper，按明确选段、指定表/代码、版本读取，不改三个 runner 的通用链接闭包、不新增 Schema 字段、不需要模型权限变更。现成 `schema_extract.tools.inputs.SourceTree.read` 能只读指定 commit blob；`schema_extract.tools.reading.read_evidence` 已支持 SHA、含端点行区间、偏移，但只回至多 320 字符的 quote，且其原始 `path` JSON 直接当 Implement 单份资料时被判缺目标。适合产生短句收据，整段、附表或代码需另收。Design 的 `git_provenance` 验的是传入的整文件，临时产物 `not_in_repository` 不会替摘录验原 commit。Kernel Wiki `catalog.py list/show` 查算子、Extract `--id/--source` 绑定提取任务的输入角色，Template `--show-effective` 展开 Schema，均没有给隔离作者按 E 锚点取内容的接口。现有 `ncu_action.py --case` 已能按复合键复算，没必要另写计时程序。[Extract 读源](../../schema_extract/tools/inputs.py) · [限长摘录](../../schema_extract/tools/reading.py) · [算子目录](../../kernel_wiki/tools/catalog.py) · [Workflow 路由](../../schema_workflow/README.md)

从本次工作树仓根可重跑材料、作用域和标识断言。

```sh
/opt/venv/python3.13.12/bin/python3 -B schema_discussion/gpu_wiki_schema_workflow_fit_20261204/fit02_authoring_probe.py "$PWD"
python3 -B gpu_wiki/examples/profiling/ncu_action.py --case fmha_fp8 0
```

第一条在 /tmp 建快照，执行到本地接口收件。请求文本、传输等字节和固定样本的离线算术均有实查，模型是否会在真实任务中选对资料及目标实现正确性仍需各自的验收。
