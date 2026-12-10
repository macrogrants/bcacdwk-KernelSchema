# R1-B · 编程、诊断与案例选题

下列路径是 R2、R3、R4 的建议落点。AKA 路径均固定在 `atrex-kernel-agent@bf5557ac04f6ff9988901d511cf25e1cbe61a1bc`。目标库链接除最后一项的人工迁移件外，均按 `KernelSchema@ef24b7f7b793cc5954e1bc14d65620f6ee82119d` 定位。厂商外链供后轮按版本核对，本轮只核读本地证据。语言、独立采用的模板、虚拟 ISA 和机器 ISA 各按适用条件绑定一个入口。[DOC 2 的字段与版本约定][doc2]

## R2 · 编程

### L20D 上的 Triton 3.7.1 尾块

- **会改变的决定**　`N=1024` 在重叠域，Task 指定 root，一 CTA 处理 1024 个元素。`N=1025` 选 tiled，5 个 256 元素 tile，末块的全局索引为 1024..1279。只有 1024 有效。两路 `tl.load` 和输出 `tl.store` 各带 `offsets < N`。对指针张量，false 元素不读、不写对应地址，load 可用 `other=0` 给出替代值。
- **固定来源与计划落点**　`wiki/programming/triton/3.7.1/masked-tail.md`，Language 可成文。分支来自 [Task][task] 和 [手写 dispatch][vdispatch]。语言保证来自 [3.7.1 语言 JSON][triton] 的 `language_facts` 与 `applicability_and_limits`，上游 `triton-lang/triton@f797708c0626e5f9840ca5b0a98790e2c7cb09ad:python/triton/language/core.py` 的 `load`、`store`。
- **不能推出什么**　mask 只管对应访存，不能据此跳过加法或套用到 `make_block_ptr`（后者用 `boundary_check`）。2026-11-22 缓存报告 L20D、`sm_103` 和 Triton 3.7.1。它没有候选的编译、正确性或性能结果，七个验收长度也没有缩小合法域 1..65536。[环境 JSON][env] · [固定用例][shapes]

### CuTe Python DSL 4.6.1 的受保护向量读

- **会改变的决定**　QSA 读取连续四个 int32 索引时，调用者先核对基址 16 B 对齐、内层步长为 1，固定输入的行距 2052 个 int32 也保持对齐。`QSAPreprocessUnion._load_quad` 只在 quad 和行均有效时构造视图并调用 `cute.autovec_copy`，否则保留四个 −1。Coder 可据此判断在哪里放保护、何时能声明 `assumed_align=16`。
- **固定来源与计划落点**　`wiki/programming/cute-dsl/4.6.1/guarded-copy.md`，Language 可写该实例。`operator.py::_c/run` 用 `from_dlpack` 传布局和对齐，`cute.compile` 编译入口，预处理的 `@cute.jit __call__` 发射 `@cute.kernel`。2026-10-21 作业 `dv_17b5efef6a3b` 留有源码哈希与包版本，比 requirements 中的版本下限更具体。[调用端][qop] · [预处理实现][qpre] · [同次 profile.json][qprofile]
- **不能推出什么**　这个对齐声明不会校正错位指针，该实例也不能保证任意切片可向量读或必发一条 128-bit 机器指令。要写通用 API 保证，按 NVIDIA 发行物 `nvidia-cutlass-dsl==4.6.1` 核对 `cutlass.cute.runtime.from_dlpack` 和 `cutlass.cute.autovec_copy` 的同版定义，补发行物哈希或对应源码提交。AKA 的 4.x 摘要仅作线索。[固定版发行物元数据定位][dslpkg] · AKA `gpu-wiki/kernel_wiki/records/doc/nvidia/generic/cutedsl/any/nvidia.generic.cutedsl.ref-docs.cutedsl-programming-model.json`

### CUDA C++ 独立采用 CuTe 模板时的布局选择

- **会改变的决定**　给 C++ Tensor 绑定已知内存布局时，先计算逻辑坐标到元素偏移的映射。例如 shape 为 (4,2)，坐标 (2,1) 在 stride (1,4) 下偏移 6，在 (2,1) 下偏移 5。这会改变 `make_layout` 和 `make_tensor` 的参数，也决定后续线程切片从哪里取值。
- **固定来源与计划落点**　`wiki/programming/cuda-cpp/cutlass-4.2.1/layout.md`，Template 选题。DOC 2 已给出 CUTLASS **4.2.1** 的资料提交 `NVIDIA/cutlass@f3fde58372d33e9a5650ba7b80fc48b3b49d40c8`。R2 核对该版 CuTe Layout 的 Shape/Stride 定义与 `include/cute/layout.hpp`。快照中可读的行列映射例在 AKA `gpu-wiki/kernel_wiki/records/doc/nvidia/generic/cutedsl/any/nvidia.generic.cutedsl.ref-docs.cutlass-cute-fundamentals.json` 的 `payload.implementation`。[版本绑定][doc2] · [固定版 Layout 章][cpplayout] · [同提交头文件][cppheader]
- **不能推出什么**　L20D 缓存列出的 Python DSL 4.6.1 不能给 C++ 头文件定版。AKA 的 `reference-projects/cutlass` 仅有 gitlink `e8ecfad75b44d1ad56264f5001d877e9e47fe080`。若要声称 L20D 上可实例化某个 Copy Atom，仍缺实际 include 修订、编译选项、目标和该实例的构建产物。vector_add 的任务栈只选了 Triton 做 GPU 运算。

### 尾块代码是否需要下沉到指令层

| 计划落点与状态 | 会改变的决定 | 固定来源与待补证据 | 不能推出什么 |
| --- | --- | --- | --- |
| R2 · `wiki/programming/ptx/`，Virtual_ISA 版本待定 | 若要解释某条谓词控制的读写，先读这次生成的 PTX 的 `.version`、`.target` 和相关 `ld/st`。 | 匹配 PTX ISA 9.0 时用 [CUDA 13.0.0 PTX ISA][ptx] 的 Predicated Execution、Data Movement and Conversion Instructions。示例[缓存][env]分别列 CUDA 13.0、ptxas 13.1.115，缺该候选的 PTX。 | 语言 mask 没有指定 PTX 拼写。缓存中的版本不足以选定该构建的 PTX ISA。 |
| R2 · `wiki/programming/sass/`，Machine_ISA 观察待补 | 要确定最终访存宽度及谓词，须对同一目标的 cubin 定位具体 kernel，再看相应 SASS。 | 工具定位为 [CUDA Binary Utilities 13.1.1][binutils] 的 cuobjdump（`--dump-sass`）及 nvdisasm 章。待补同次源与 cubin 哈希、SM 目标、实际工具版本和反汇编。 | Triton 尾块、CuTe DSL 的向量 copy 和 C++ 布局例均未在这些来源中绑定相应 SASS。PTX 手册也不能证明某次物理访存事务数。 |

### 可独立成文的设备经验

| 对象与计划落点 | 会改变的决定 | 固定来源 | 不能推出什么 |
| --- | --- | --- | --- |
| RTX PRO 5000 / 4000 Blackwell，`sm_120`。R2 · `wiki/programming/cuda-cpp/13.x/sm120-pdl.md`，可迁交接粒度 | RMSNorm 与 NVFP4 输入量化后的 whole-A PDL 等整块 A 和 scale 就绪才放行 C1。若目标是提前消费一行，设计须有逐行或逐块的就绪发布，并让 C1 在读取该数据前等待。 | AKA `gpu-wiki/kernel_wiki/records/doc/nvidia/blackwell-geforce/cuda/any/nvidia.blackwell-geforce.cuda.ref-docs.sm120-rmsnorm-mlp-pdl-fusion-report.json` 的 `payload.sections`（Whole-A、Row-Chunk、C1 Wait-Cache）。CUDA 机制另查 [13.0.0 Programming Guide 的 Programmatic Dependent Launch and Synchronization][pdl]。 | 原件为实验报告摘要，原 Markdown 已迁走，仅注明本地 CUDA 13。逐块重叠是否发生、能否加速，缺同条件时间线、正确性和配对计时。 |
| AMD MI300X / CDNA3 `gfx942`，Gluon causal attention。R2 · `wiki/programming/gluon/` 的 PID 重排反例，发行版待补 | 采用 SE 负载均衡前先查 tile 是否一一覆盖。卡中 `NUM_SE=8` 时偶数余数原样、奇数取 `7-s`，输入 0 和 7 都映成 0，整组漏掉奇数 tile。此实现应排除。 | AKA `gpu-wiki/kernel_wiki/records/technique-card/amd/cdna3/gluon/any/amd.mi300x.gluon.kernel-opt.se_level_zigzag.solution-zigzag-remap.json` 的 `payload.implementation.snippet`，反例可直接按式核算。 | 卡内注释的排列与公式冲突。缺经核实的置换、非整组尾部覆盖和配对测量，不能迁为一条已验证的优化或宣称加速。 |

## R3 · Profile

| 计划落点与状态 | 会改变的决定 | 固定的具体来源 | 不能推出什么 |
| --- | --- | --- | --- |
| `wiki/profile/nsight-compute-2025.4.1/README.md` · 一 CTA/SM 的原因，可直接读报告 | L20D 的 FP8 grouped GEMM 形状 0（M/N/K=3584/4096/7168，8 组），5 次 `umma_gemm<0>` 的 `launch__occupancy_limit_shared_mem` 和 `launch__occupancy_limit_registers` 都为 1 block。每 CTA 动态共享内存 232448 B，加 driver 1024 B 达 233472 B。若要驻留两个 CTA，只压缩共享内存仍会撞上寄存器上限。 | 2026-10-29，NCU **2025.4.1.0 build 37053803**、目标 10.3a。[形状 0][gshapes] 对应 [0.csv][ncsv] 的逐次值与单位。[result.json][nresult] 的 `environment`、`protocol`、`shapes["0"]` 记录两次预热、锁 2032 MHz、每形状五次采集及中位 kernel sum。字段释义核对 [Nsight Compute 2025.4 Profiling Guide][ncu] 的 Occupancy / Metrics Guide。 | 报告给出该构建的理论驻留上限。实际活跃 warp、主要 stall 和延迟收益仍需同一 kernel 的活动度、停顿指标与等条件改版对照。该批次无配对基线。 |
| 同一 Profile 入口 · 从 AKA 辅助 Agent 剥离的 SOL 读法，可迁方法 | 看到 `memory_sol_pct` 高，先查最忙的内存子系统。按同一 kernel 和采集范围对照 `dram_throughput_pct`（%）、DRAM 读写字节、L2/L1TEX 流量或吞吐，再决定先减少显存流量还是检查片上访问。 | AKA `src/aka/resources/skills/gpu-measurement/SKILL.md`，从 `memory_sol_pct` 到 `1 / SOL` 一段。转为工具指标时核对 [2025.4 Profiling Guide][ncu] 的 Memory Workload Analysis 和该构建的 metric 名、单位。 | 这是判因方法，前行 CSV 没有这组 SOL/流量观测。高 SOL 单值不能定位 DRAM，倒数也不能作为算法加速上限。 |

## R4 · 已有实现与设计

- **Sota.Kernel · QSA Prefill FIT v3** → `wiki/sota/kernel/qsa-prefill-fit-v3.md`。**会改变的决定**　在 BF16 分页稀疏 GQA 中，预处理先合并一块 query 行的有效 KV 选择，保留逐行成员位。主核共享读取并按位恢复各行的 softmax 域。比较完整算子必须计入预处理与主核两个 launch。**固定来源与状态**　原选定实现 `fc30f74`，沿 [Model.forward][qentry] → [run][qop] → [QSAPreprocessUnion][qpre] / [QSAForward][qmain] 可读。2026-10-21 的 L20D eager 配对复验 `dv_17b5efef6a3b`，4/4 个固定形状、16/16 例通过，atol=3.2e−5、rtol=0.02。**不能推出什么**　结果只覆盖原题拟合索引分布；主机每次推进的 ticket 基数在 Graph replay 下需另行适配。整条路径的配对结果不能拆成预处理单项的收益。[原版说明][qreadme] · [复验范围][qprofile] · [正确性][qvalidate] · [逐次 launch][qlaunch]
- **Sota.Schema · FP8 scaled grouped GEMM** → `wiki/sota/schema/fp8-scaled-grouped-gemm.md`。**会改变的决定**　Blackwell 的 root（128×128）与 wide（128×256）适用域重叠。N 可被 256 整除只打开宽块的第一道门，还要检查非空组、K 块数和工作量。形状 0 的 N=4096 仍在 CSV 中走 engine 0。engine 2 的整块写回属于 wide 的局部变体，直接启动失败会回 engine 1。**固定来源与状态**　算子索引 [dispatch.yaml][sdispatch] 登记 [root v6][sroot]、[wide v3][swide]，与 [sched_policy 源码][sel] 及[形状 0 报告][ncsv] 可交叉核对。**不能推出什么**　[current.json][scurrent]（SHA-256 前缀 `98dc209a07803d32`）绑定人工迁移字节，离线检查通过，`skip_hardware=true`、`runner_p6_receipt=false`，独立审阅待绑定。既有采样与该索引均不保证全域正确或 wide 总是更快。

[doc2]: ../../../../schema_docs/2.contract.hardware_specification.md
[task]: ../../../../schema_workflow/examples/vector_add/task.md
[vdispatch]: ../../../../schema_workflow/examples/vector_add/schema/dispatch.yaml
[env]: ../../../../schema_workflow/examples/vector_add/environment.json
[triton]: ../../../../schema_workflow/examples/vector_add/triton_3_7_1_language.json
[shapes]: ../../../../schema_workflow/examples/vector_add/eval/shapes.json
[dslpkg]: https://pypi.org/pypi/nvidia-cutlass-dsl/4.6.1/json
[cpplayout]: https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/media/docs/cpp/cute/01_layout.md
[cppheader]: https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp
[ptx]: https://docs.nvidia.com/cuda/archive/13.0.0/parallel-thread-execution/index.html
[binutils]: https://docs.nvidia.com/cuda/archive/13.1.1/cuda-binary-utilities/index.html
[pdl]: https://docs.nvidia.com/cuda/archive/13.0.0/cuda-c-programming-guide/index.html#programmatic-dependent-launch-and-synchronization
[ncu]: https://docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html
[qreadme]: ../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/README.md
[qentry]: ../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/solution.py
[qop]: ../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/operator.py
[qpre]: ../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/qsa_preprocess.py
[qmain]: ../../../../kernel_wiki/aka-four-problems-20261019/qsa_prefill/aka_solution/qwen38_core_qsa_cutedsl/qsa_kernel.py
[qprofile]: ../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/results/qsa_prefill/profile.json
[qvalidate]: ../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/results/qsa_prefill/validate.json
[qlaunch]: ../../../../kernel_wiki/aka-four-problems-20261019/validation-20261021/results/qsa_prefill/kernel_launches.csv
[nresult]: ../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/result.json
[gshapes]: ../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/problem/shape_cases.json
[ncsv]: ../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/performance/ncu/0.csv
[sdispatch]: ../../../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/dispatch.yaml
[sroot]: ../../../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/root.yaml
[swide]: ../../../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/wide.yaml
[sel]: ../../../../kernel_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/candidate/fp8gg_umma.cu
[scurrent]: ../../../../schema_wiki/aka-cuda-operators-20261030/operators/gemm/grouped/fp8_scaled_grouped_gemm/.extraction/current.json
