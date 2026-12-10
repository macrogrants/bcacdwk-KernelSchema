# 首写、独审与兼容独立终核

普通 Extract P1 的 worker 可以在 root 登记设备、Architecture、具名 Feature、Execution、设备计算语言、工具链和适用 Wiki，单独采用的模板库与其编程资料成对填写。独立 reviewer 的可写文件集合为空。两方均拿到冻结的 P1 指令、DOC2、来源清单、本次可读源码以及 43 项现有目录。两个 Sota 叶只列总库根。P2 起共享硬件 Contract 受阶段权限保护，维护按显式文件和字段放行。[P1 写与审](../../schema_extract/prompt/phases/01_contract.md) · [阶段权限](../../schema_extract/tools/artifacts.py) · [独立运行回执](review_flow_checks.json)

## 固定候选怎样回答四个问题

以 GDN conv MTP 的正常命令 `extract --id gdn_conv_mtp_bf16_state_bf16 --queue` 创建新 run。31 个固定来源文件里有选择清单、同一 arm 的 NCU 记录、内嵌计算体、Golden 和批次导入说明。检查两次 P1 的实际角色输入与受控文件，并重新对照落地字段和来源。

| 字段 | 初写时已有的证据与归属 |
| --- | --- |
| Architecture | catalog 的批次、所选路径、IMPORT 自报批次一致。用户给的硬件标签为 L20D (B300)。冻结 DOC2 把 B300 对到 Blackwell Ultra、SM103、CC 10.3。单独的 sm 编译目标不能确立板型。[批次记录](../../kernel_wiki/IMPORT.json) · [DOC2](../../schema_docs/2.contract.hardware_specification.md) |
| Feature | 冻结 DOC2 给出 tensor load 的 mbarrier 字节记账、group-2 TMEM 分配和释放的参与条件、单 CTA 或同一 cluster 内配对 CTA 的受支持 UMMA。本次从这三项写出有具体作用域的机制。GDN 候选是否使用某条指令，另查该候选计算体与实际路径。[DOC2](../../schema_docs/2.contract.hardware_specification.md) · [GDN 源码](../../kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16/candidate/solution.py) |
| Stack.Language | `solution.py` 第 91 行起是设备端 CUDA C++ kernel，第 2129–2132 行将 `_CUDA_SRC` 传给 `load_inline`。该候选的设备计算语言是 CUDA C++。[候选原件](../../kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16/candidate/solution.py) |
| Stack.Toolchain | 选中 B 臂，作业线路为 `l20d/b/l20d-30`。两份记录的候选树一致，`solution.py` 的选中摘要、测量摘要与当前冻结文件的 SHA-256 三者一致。同一作业 `environment.nvcc` 回显 V13.1.115，`torch_cuda` 的 13.0 属于 PyTorch。可填 nvcc 13.1.115。[选中候选](../../kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16/performance/SELECTION.json) · [作业记录](../../kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/gdn_conv_mtp_bf16_state_bf16/performance/ncu/result.json) |

生产 runner 接受 P1 worker 和 reviewer 的独立回执，验证固定实现与 Golden 分别指向 `candidate/solution.py::Model.forward` 与 `problem/reference.py::Model.forward`，再经 P2 的 worker 和 reviewer 批准 root、fused_single_launch、warp_row_reduction 三个代表。四次检查退出码均为 0，各自使用独立会话。第一个转换只有 root 变化，P2 写者另改 dispatch。测试主动在 P3 起点暂停。GDN 的算法正文沿既有实例，四个受核字段由脚本按上述材料填写。[运行、证据行与文件边界](review_flow_checks.json)

## 可机械通过的误判

另建标量复制 `--source`，scope 明确指定 NVIDIA A100 SXM 80 GB，附仓内完整 A100 卡档与一份 **B300 对照作业**。当前 Python wrapper 调用 nvcc 构建 `current.cu`，对照作业的 nvcc 12.9.99 对应另一个 `comparison.cu` 的摘要。当前文件 SHA-256 以 `24a3585a` 起，对照文件以 `fe506ff7` 起。首次故意填对照版本与 B300 的配对 UMMA，P1 机械检查返回 0。独立 reviewer 的脚本在自己的只读工作区检查当前 YAML，再对照冻结卡档、两份代码和作业身份，返回 revise。第二轮采用 A100 卡档的 SM80、cp.async、warp MMA，栈为 CUDA C++ / nvcc。独审通过后进入 P2。当前候选的历史编译器版本缺件写入结论。A100 专属微测目录缺失时，取现有 NVIDIA 上级目录。[工作窗、四次决定与字段](review_flow_checks.json) · [A100 卡档](../../gpu_wiki/hardware/nvidia/E10003-a100-sxm-80gb-hardware-specifications.md)

这次对照也界定了验收能力。字段结构、Wiki 可解析性、绑定入口、版本增量、写权限和来源引文可以由程序核实。某条证据究竟描述当前卡、选中编译作业或比较对象，仍需 reviewer 作语义判断。报告里的 approve / revise 是脚本提交并由正式流程受理的决定。真实模型自主写作、数值正确性和新 GPU 测量均未在此次核验中执行。[独审要求](../../schema_extract/REVIEW.md) · [回执](review_flow_checks.json)

## Sota 总根与真实选材

用正式 Design 入口开两个调用窗。44 个 kernel catalog 条目仍可被查找，宿主从 schema_wiki 实际发现 18 个设计。选择窗读取 GDN conv MTP 的题目说明并选作 KDA 的邻例。首写随后收到 GDN 的 raw 与展开设计，其中明确写 nvcc 13.1.115，也收到 KDA 自身 12 个候选文件、固定 reference 与本题验收记录摘录。KDA 的 loader 调用 nvcc，验收记录把 CuTe DSL 明确标作 FlashInfer 对照，自身历史记录未给可归属版本。脚本回放现有 KDA YAML 经宿主和独立目录 API 校验，结果为 CUDA C++ / nvcc，两 Sota 总根与不同的固定源码入口均保留。[选材与首写记录](review_flow_checks.json) · [KDA 构建](../../kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/kda_raw_prefill_state_bf16/candidate/runtime.py) · [验收对照](../../kernel_wiki/aka-cuda-operators-20261030/operators/linear_attention/kda_raw_prefill_state_bf16/performance/ACCEPTANCE.json)

独立运行实际能读什么，取决于固定输入。Extract 的 `--id` 固定所选题整包、catalog 与匹配的批次说明，普通 `--source` 可随 scope 提交卡档与对应作业。DOC2 载有上述 B300 机制摘要。目录菜单没有把全库板卡原文发给角色。Design 选材固定被选 Schema 与说明，详细内核、卡档、构建证据由 Task 或普通附件提供。单凭目录名或邻例不能确认当前选择。[Extract 输入](../../schema_extract/README.md) · [Design 首写权限](../../schema_design/prompt/design.md)

## 修正与回归

- 抽测定位到具名表的权限差异。修前新代允许申请字面字段 `Execution.cta.cluster`，仅改该平面键却被拒。作者修正后，对 Execution 和 Feature 分别独立复跑。各表内同时放 `cta` 与 `cta.cluster`，只改后者时，完整字段授权均放行，仅授权 `cta` 均拒绝。同次技术手册的 P1 阶段表亦已补齐设备、栈与审阅归属。[维护权限](../../schema_extract/tools/maintenance.py) · [技术手册](../../schema_extract/tools/README.md) · [正反例](review_flow_checks.json)
- 从 Git 提交 `8449967cfccdfaff38993e7434d4f5291a0bb480` 只读取出旧 Template 实物，放在临时位置，用现执行器检查保留旧 Wiki 空项的 P1。退出码为 0，尝试新增 Device 时，旧代仅允许更改 Execution 的检查拒绝该修改。另用自建 catalog 验证同批导入记录才入清单，异批、缺件与无关 JSON 类型均不阻断。复跑的可移植 Python 标量用例中，未知设备、卡档、执行层级与编译器均可保留具体缺件后完成 P1。[旧规则与独立 catalog 结果](review_flow_checks.json) · [非 GPU 提取测试](../../schema_extract/tools/tests/test_prompt_materials.py)
- 独立 CPU 回归通过 Template 与 Design 全部 198 项及 429 个子测。定稿后 Extract 初写事务、输入和工作窗三个模块共 42 项及 60 个子测通过，涵盖有独立模板库、无设备的 CuTe 编译目标、旧代权限、P2 改共享区拒绝及单字段维护。[复测命令与结果摘要](review_flow_checks.json)
