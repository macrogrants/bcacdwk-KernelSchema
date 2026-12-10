# E10002 B200 的硬件规格与适用条件

B200 的一份 Blackwell 规格表把 FP8 Tensor dense 和 2:4 分别记为 4,500 和 9,000 TFLOPS，把 FP4 对应的两列记为 9,000 和 18,000 TOPS。引用浮点吞吐时保留来源的单位，比较运行时间还须指定稀疏模式、输入类型和实际频率。

**引用 FP8 或 FP4 峰值时该取哪一列？**

<a id="identity"></a>

## 型号、设备与板型

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B200 | Compute Capability | B200 (GB200 / sm_100) = 10.0 (sm_100) | B300 vs B200 Key Differences |
| B200 | Form Factor | Value = SXM6 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications |
| Blackwell / SM100 | Compute Capability | Value = 10.0 (sm_100) | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，Blackwell data center lineup |

**架构说明与指令支持范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 |
| --- | --- | --- |
| `2sm-cooperative` | nvidia / blackwell / sm_100 | feature=2sm-cooperative，availability=sm_arch=[sm_100] · 原记录未给 product |
| `clc` | nvidia / blackwell / sm_100 | feature=clc，availability=sm_arch=[sm_100] · 原记录未给 product |
| `cuda-memory-hierarchy` | nvidia / blackwell / sm_100 | feature=cuda-memory-hierarchy，availability=sm_arch=[sm_100] · 原记录未给 product |
| `gpu-architecture-resource-model` | nvidia / blackwell / sm_100 | feature=gpu-architecture-resource-model，availability=sm_arch=[sm_100] · 原记录未给 product |
| `mbarrier` | nvidia / blackwell / sm_100 | feature=mbarrier，availability=sm_arch=[sm_100] · 原记录未给 product |
| `nvfp4` | nvidia / blackwell / sm_100 | feature=nvfp4，availability=sm_arch=[sm_100] · 原记录未给 product |
| `pdl-gdc` | nvidia / blackwell / sm_100 | feature=pdl-gdc，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tcgen05-mma` | nvidia / blackwell / sm_100 | feature=tcgen05-mma，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tma` | nvidia / blackwell / sm_100 | feature=tma，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tmem` | nvidia / blackwell / sm_100 | feature=tmem，availability=sm_arch=[sm_100] · 原记录未给 product |
| `clusterlaunchcontrol-try-cancel` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=clusterlaunchcontrol.try_cancel，availability=sm_arch=[sm_100] · 原记录未给 product |
| `cp-async` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=cp.async，availability=sm_arch=[sm_100] · 原记录未给 product |
| `cvt-rn` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=cvt.rn，availability=sm_arch=[sm_100] · 原记录未给 product |
| `ld-global` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=ld.global，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tcgen05-alloc` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=tcgen05.alloc，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tcgen05-cp` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=tcgen05.cp，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tcgen05-dealloc` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=tcgen05.dealloc，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tcgen05-fence-after-thread-sync` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=tcgen05.fence::after_thread_sync，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tcgen05-ld` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=tcgen05.ld，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tcgen05-mma` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=tcgen05.mma，availability=sm_arch=[sm_100] · 原记录未给 product |
| `tcgen05-st` | nvidia / blackwell / sm_100 | isa=ptx，mnemonic=tcgen05.st，availability=sm_arch=[sm_100] · 原记录未给 product |
| `b200` | nvidia / blackwell / b200 / sm_100 / 10.0 | — |

历史标题误写为 GB202，内文又把 GB200 与 dual-die B200 混列；因此文中 148 SM、18,944 个 FP32/INT32 核、256 KB 统一缓存、228 KB 可配置 shared、178/180 GB HBM3E、7,680-bit、4,000 MHz、126 MB L2 与 64 KB constant 仅保留其历史记录身份，不能凭该文定型 178/180 GB 容量或 SKU 显示口径。单 die 3.84 TB/s 与两 die 7.68 TB/s 估算亦须明确方向、有效数据率与实际系统；取参时回具名原设备或原厂同栏。

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

设备、方法及输入：B200 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测。

**实验设置与作者报告**

| 对象或问题 | 数值或结论 |
| --- | --- |
| SMs | 148 SM count |
| clock | 1.85 GHz |
| GMEM BW | 8.0 TB/s |
| GMEM B/clk/SM | 29.22 B/clk/SM |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B200 | TMA | SM100 (B200 Blackwell) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| B200 | Graphics Processing Clusters (GPCs) | Value = 8 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | Streaming Multiprocessors (SMs) | Value = 148 (dual-die, 74 SMs per die，each die has 80 physical SMs, 74 enabled for yield optimization) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | CUDA Cores | Value = 18,944 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | Tensor Cores (5th gen) | Value = 592 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | RT Cores (4th gen) | Value = 148 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | Texture Units | Value = 592 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | GPU Boost Clock | Value = 2,100 MHz | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | Base Clock | Value = 1,200 MHz | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | CUDA Cores per SM | Value = 128 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | Tensor Cores per SM | Value = 4 (5th gen) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | RT Cores per SM | Value = 1 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| Blackwell / SM100 | Warp size | Value = 32 threads | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，32 threads per warp |
| Blackwell / SM100 | CUDA Cores per SM | Value = 128 | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，Basis for FP32/INT32/element-wise throughput |
| Blackwell / SM100 | Tensor Cores per SM | Value = 4 (5th gen) | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，Basis for FP16/BF16/TF32/FP8/FP4 matrix throughput |
| Blackwell / SM100 | RT Cores per SM | Value = 1 (4th gen) | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，Ray tracing acceleration |
| Blackwell / SM100 | Max Registers per Thread | Value = 255 | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，Register spill threshold |
| Blackwell / SM100 | Warp Schedulers per SM | Value = 4 | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，Supports concurrent warp execution |
| B200 | Tensor Core Instruction Route | SM100 (B200 Data Center) = tcgen05.mma / UMMA | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell |
| B200 | TMA (Tensor Memory Accelerator) | SM100 (B200 Data Center) = Supported | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell |
| B200 | cp.async | SM100 (B200 Data Center) = Supported | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell |
| B200 | Memory Type | SM100 (B200 Data Center) = HBM3e (8.0 TB/s) | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell |
| Blackwell / SM100 | Registers | Size = 256 KB / SM, up to 255 regs/thread，Bandwidth/Latency = Fastest Bandwidth/Latency | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy，High register pressure rapidly reduces occupancy |
| Blackwell / SM100 | Attention | FA / SM100 Path = Dedicated SM100 UMMA fast path | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips，Leverage TMEM for persistent accumulators |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| what | 同一 TPC 内双 SM 协同 MMA，作者给出 m256×n256×k16 的示例形状。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| why_it_matters | Defines a capability of blackwell that a kernel must target explicitly，the constraints below are hardware-imposed, not tuning choices. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| what | 用受限的存储层级及访问行为选择优化方向。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| what | CTA、寄存器、SMEM 与调度资源需分别核算。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| constraints.0 | If the kernel is GEMM-like and targets SM100, first ask whether a tcgen05/TMEM path exists in CUTLASS, CuTe DSL, Triton 3.6+, or a tracked PR. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| constraints.1 | If the kernel is memory-bound, architecture differences mostly change the bandwidth/L2/occupancy tradeoff，coalescing and vectorized loads remain first checks. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| constraints.2 | If the kernel is tail-limited, SM100 CLC may be the right primitive，on SM90/SM120 use persistent scheduling or tile splitting. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| constraints.3 | If porting from Hopper to Blackwell, do not just enlarge tiles. Re-check accumulator location, shared-memory usage, TMA overlap, and resident blocks. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| what | SM100 系列矩阵运算可使用 tcgen05.mma，CUTLASS 中有 UMMA 抽象。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| why_it_matters | Key differences from `wgmma`: | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 从描述符指定的操作数执行 MMA，累加目标在 TMEM，含两个 CTA group 形式。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| summary | NVIDIA B200 GPU Hardware Compute Specification Table | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| gpcs | 8 count | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| sm_count | 148 count | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| cuda_cores | 18944 count | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| tensor_cores | 592 count | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| rt_cores | 148 count | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| texture_units | 592 count | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| cuda_cores_per_sm | 128 /SM | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| tensor_cores_per_sm | 4 /SM | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| rt_cores_per_sm | 1 /SM | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| Overview | SM100 文档以双 SM 分摊 MMA 描述 CTA group::2。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| How It Works | 两个 CTA 在 cluster 中协作以增大 M tile，两边的 TMEM 生命周期与完成协议需一致。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| PTX | 原 PTX 为示意，两个 CTA 的实际指令发行及操作数合同按 –。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Requirements | cluster 与 CTA 配对须满足原目标的 launch 与布局条件，任务实例 10.3a 按另一个目标核。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Advantages | 示例 m256×n256×k16 把累加结果分给两 SM，减轻单 SM 的列预算。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Overheads / Costs | 为此增加双边协议、片上通信与不能任意混用 group 的限制。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| When to Use — decide by *net* cost | 当单 SM 可放下且受同步限制时，双 SM 不必然加速，比较负载和总窗。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Overview | 持久 kernel 尝试接管尚未派发的工作以缓和尾波。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Static Scheduling vs CLC | 静态块分配遇到每 tile 时长不齐时可能留下空 SM，动态分派有自身成本。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| How CLC Works | 成功取消后才可按返回的工作索引执行，失败要保留结束分支。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| try_cancel API | try_cancel 请求和结果查询是异步协议，代码须经相应 PTX、目标和 barrier 复核。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| CUTLASS Integration | CUTLASS 的调度器、共享响应缓冲区及 pipeline 需要互相配合。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| CLC with 2-SM Cooperative Mode | 双 CTA 必须对接管的工作 tile 和退出决定保持一致。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| L2 Cache Swizzling with CLC | tile 遍历顺序影响 L2 局部性，着眼于实际邻接 tile 的访问和 hit/miss。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Comparison: CLC vs Software Persistent Scheduling | 硬件取消与全局原子工作队列的接口不同，作者的“零开销、最优”没有独立测法。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP32 CUDA | B200 (GB200 / sm_100) = 75 TFLOPS | B300 vs B200 Key Differences |
| FP64 CUDA | B200 (GB200 / sm_100) = 37 TFLOPS | B300 vs B200 Key Differences |
| FP64 CUDA throughput | SM100 (B200 Blackwell) = 37 TFLOPS | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| FP32 CUDA throughput | SM100 (B200 Blackwell) = 75 TFLOPS | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| FP64 (CUDA Core) | Peak TFLOPS / TOPS = 37.0 TFLOPS，With 2:4 Sparsity = — | NVIDIA B200 Data Center GPU (GB200 / sm_100)，Scientific computing, double-precision HPC |
| FP32 (CUDA Core) | Peak TFLOPS / TOPS = 75.0 TFLOPS，With 2:4 Sparsity = — | NVIDIA B200 Data Center GPU (GB200 / sm_100)，Official HGX B200 total (600 TFLOPS / 8 GPUs) |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B200 | FP4 Peak (dense) | B200 (GB200 / sm_100) = 9,000 TFLOPS (9 PFLOPS) TFLOPS, PFLOPS | B300 vs B200 Key Differences |
| B200 | FP4 Peak (sparse) | B200 (GB200 / sm_100) = 18,000 TFLOPS (18 PFLOPS) TFLOPS, PFLOPS | B300 vs B200 Key Differences |
| B200 | FP16/BF16 Tensor | B200 (GB200 / sm_100) = 2,250 TFLOPS | B300 vs B200 Key Differences |
| B200 | FP8 Tensor | B200 (GB200 / sm_100) = 4,500 TFLOPS | B300 vs B200 Key Differences |
| B200 | INT8 Tensor | B200 (GB200 / sm_100) = 4,500 TOPS | B300 vs B200 Key Differences |
| B200 | FP4 Tensor throughput | SM100 (B200 Blackwell) = 9 PFLOPS dense / 18 PFLOPS sparse | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| B200 | tcgen05.mma | UMMA / SM100 (B200 Blackwell) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| B200 | TF32 (Tensor Core) | Peak TFLOPS / TOPS = 1,100.0 TFLOPS，With 2:4 Sparsity = 2,200.0 TFLOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)，Training / inference matrix multiply |
| B200 | FP16 / BF16 (Tensor Core) | Peak TFLOPS / TOPS = 2,250.0 TFLOPS，With 2:4 Sparsity = 4,500.0 TFLOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)，Training / inference |
| B200 | INT8 (Tensor Core) | Peak TFLOPS / TOPS = 4,500.0 TOPS，With 2:4 Sparsity = 9,000.0 TOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)，Quantized inference |
| B200 | FP4 / FP6 | SM100 (B200 Data Center) = Supported | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell |
| Blackwell / SM100 | FP16 | BF16 GEMM / SM100 Path = tcgen05.mma (UMMA) | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips，Warp-group level MMA with TMEM accumulators |
| Blackwell / SM100 | TF32 GEMM | SM100 Path = tcgen05.mma (UMMA) | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips，TF32 path with FP32 accumulate |
| Blackwell / SM100 | FP8 GEMM | SM100 Path = Block-scaled UMMA | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips，Handle scale factors and mixed-input types |
| Blackwell / SM100 | FP4 GEMM | SM100 Path = NVFP4 / MXFP4 block-scaled UMMA | Blackwell Data Center Architecture Key Parameters (sm_100) / Tensor Core / MMA Programming Tips，e2m1 packed data with e4m3/e8m0 scale factors |

SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标）

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| Overview | 真实 PTX 的 SS 与 TS 分别支持不同 A 来源。 累加目标在 TMEM。 |
| Instruction Variants | SM100 各 dtype 的例形状不是 SM103 指令支持清单。 限定 i8，f8f6f4 基本型与明示 block-scale 型分开。 |
| MMA Shapes: 1-SM vs 2-SM | 单/双 SM 扩大 M 的候选 tile 受具体 kind、group 和 tile 约束。 |
| Single-Thread Issuance Model | elected thread 发出 MMA 不代表 alloc/dealloc 等集体操作也由一个线程完成。 |
| PTX Examples | 原 PTX 小段供寻找同源实现， 与同目标 cubin 用于复核实际形状及编码。 |
| Critical Fences | 阶段完成、scope fence 和线程同步分别满足可见性与顺序要求。 |
| Comparison with wgmma | wgmma 使用 warpgroup，迁移时重新安排寄存器累加、TMEM staging 和发行者。 |
| SMEM Layout Requirements | SMEM descriptor、swizzle、stride 和基址需同时满足所选 MMA/数据类型。 不能概括为所有形状一律 128 B。 |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B200 | VRAM | B200 (GB200 / sm_100) = 180 GB HBM3e | B300 vs B200 Key Differences |
| B200 | Memory capacity | SM100 (B200 Blackwell) = 180 GB | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| B200 | VRAM | Value = 180 GB HBM3e (DGX B200: 1,440 GB total / 8 GPUs) GB, B | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications |
| B200 | Memory Bandwidth | Value = 8.0 TB/s | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications |
| B200 | Shared Memory Capacity | Value = Up to 228 KB per SM，227 KB addressable per block | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| Blackwell / SM100 | Shared Memory Capacity | Value = Up to 228 KB per SM | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，A block can address up to 227 KB after CUDA's 1 KB reservation |
| Blackwell / SM100 | HBM3e | Size = 180 GB，Bandwidth/Latency = 8.0 TB/s | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy，Extremely high bandwidth，still a bottleneck for pure streaming kernels |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| capacity_gb | 180 GB | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| shared_memory_kb_per_sm | 228 KB/SM | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| Overview | tensor map 让硬件按布局执行异步 tile 搬运。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Key Properties | 原表的“256 B/元素”“所有 tcgen05 需 128B swizzle”和任意 FP32↔BF16/FP16 转换缺少 CUDA API 依据，编码 TMA tensor map 时需给出元素类型、各维尺寸、全局 byte stride、box 与 swizzle，内层跨度还须符合所选 swizzle 的字节宽度。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| TMA Descriptor | host 编码 tensor map，把 rank、base、byte strides、box 和 interleave/swizzle 一并核。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Asynchronous Copy Operations | load 与 store 的完成机制不同，不能互换 arrival 和 bulk group 等待。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| mbarrier Synchronization | 为正确的 barrier 阶段登记字节并等待。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| TMA Multicast | multicast 要求同 cluster 确定收件者、rank mask 和各自完成条件，输入 tile 被共享不蕴含固定 DRAM 节省倍数。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Blackwell-Specific Enhancements | Blackwell 的 cluster/CTA-group 变体按支持表、rank 与 operand 检查。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Performance Considerations | 作者建议 3–5 stages 是策略假设，随 SMEM、延迟和并发变化，128B/swizzle 或固定节省倍数无通用保证。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| CuTe-DSL Example | CuTe DSL 的 producer 预置当前 stage 的事务字节，再发出 TMA load。consumer 等同一槽位的 phase 到齐后读 shared。[CuTe DSL 的搬运完成条件](../../programming/cute-dsl/E70003-async-copy-and-pipeline-completion.md#async-copy) | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |

<a id="on-chip-memory"></a>

## 片上存储

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| aggregate SMEM BW | 35.05 TB/s | B200 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| SMEM / GMEM | 4.38× | B200 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B200 | TMEM | SM100 (B200 Blackwell) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| B200 | L2 Cache | Value = 126 MB | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications |
| B200 | Register File per SM | Value = 256 KB | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | Unified L1 | Texture / Shared Memory Pool / Value = 256 KB per SM | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | Total Register File | Value = 37,888 KB | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| B200 | Total Unified L1 | Texture / Shared Memory Pool / Value = 37,888 KB (148 × 256 KB) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Compute Units |
| Blackwell / SM100 | Register File per SM | Value = 256 KB | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，Core constraint for register pressure and occupancy |
| Blackwell / SM100 | Unified L1 | Texture / Shared Memory Pool / Value = 256 KB per SM | Blackwell Data Center Architecture Key Parameters (sm_100) / Execution Units，Same maximum combined capacity as Hopper |
| B200 | TMEM (Tensor Memory) | SM100 (B200 Data Center) = Supported | Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell |
| Blackwell / SM100 | Shared Memory | Size = Up to 228 KB per SM (256 KB combined pool)，Bandwidth/Latency = High throughput Bandwidth/Latency | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy，Bank conflicts impact performance |
| Blackwell / SM100 | L1/TEX Cache | Size = Shares physical SRAM with Shared Memory，Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy，Automatic caching of global loads |
| Blackwell / SM100 | L2 Cache | Size = 126 MB，Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell Data Center Architecture Key Parameters (sm_100) / Memory Hierarchy，Very large L2 benefits working set locality |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| what | 硬件异步搬运 global/shared 间数据，记录给出多维与 multicast 参数。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| why_it_matters | TMA offloads data movement from CUDA cores entirely -- a single thread issues the transfer, and the TMA hardware engine handles the multi-dimensional copy, address calculation, out-of-bounds clamping, and format conversion. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| parameters.transfer_direction | GMEM→SMEM load，SMEM→GMEM store | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| parameters.dimensionality | 1D to 5D tensor copies | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| parameters.max_transfer_size | 历史记录给出 256 B/元素、128×256 tile，未提供足以将其作为通用上限的 tensor map 类型与形状。元素宽度取编码 dtype，拷贝范围取 box。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| parameters.swizzle_modes | 列出的 swizzle 为 None、32 B、64 B、128 B。tcgen05 的描述符取决于 MMA 布局与 dtype，多个 swizzle 有[逐元素验证](../../microbench/nvidia/b300/tensor/E20041-fp4-matrix-operand-layout-and-scale.md#published-layout-checks)。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| parameters.format_conversion | 历史记录列出 FP32↔BF16、FP32↔FP16，现有材料没有给出可实现任意此类转换的 CUDA tensor map 编码。按实际 encoding 的元素类型解读传输。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| parameters.multicast | Single GMEM tile → multiple CTAs in a cluster | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| parameters.synchronization | GMEM→SMEM 的完成字节记入 mbarrier，SMEM→GMEM 的发起方提交并等待 bulk group。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| parameters.thread_requirement | Single thread issues the operation | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| what | SM100 分析文记载每 SM 256KB TMEM，可放 tcgen05.mma 累加器，部署规格另证。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| why_it_matters | Defines a capability of blackwell that a kernel must target explicitly，the constraints below are hardware-imposed, not tuning choices. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 条目涵盖异步 tensor copy 和 cluster multicast，从 GMEM 读入时，mask 按 cluster rank 选各 CTA 的 SMEM，完成字节计入相应 mbarrier。反向 SMEM→GMEM store 用 bulk group 提交并等待。[PTX 的地址方向与完成协议](../../programming/ptx/E80003-async-bulk-copy-and-address-spaces.md#async) · [B300 上的 rank mask 与接收对照](../../microbench/nvidia/b300/memory/E20021-tensor-memory-accelerator-bulk-and-prefetch.md#cp-async-bulk-tensor-operands-and-participants) | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 区分 cache hint、一次性流式读取和向量读，hint 的硬件效果需要测量。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 分配 TMEM columns。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 将 SMEM 侧数据转往 TMEM。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 释放已分配 TMEM。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 从 TMEM 读入寄存器。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 将寄存器数据写入 TMEM。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| l2_cache_mb | 126 MB | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| register_file_kb_per_sm | 256 KB/SM | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| register_file_kb_total | 37888 KB | b200，arch=blackwell，sm_arch=sm_100，cc=10.0 |
| What To Inspect | 把单位有效元素所需 sectors、shared bank conflicts、长 scoreboard 与 async wait 分开查，分别尝试布局或预取改动。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Minimal Debug Snippet | 代码片段用于比较资源分配，编译产物、目标和输入另核。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Overview | TMEM 是独立的累加及 operand 地址空间，生命周期和 shared memory 分开。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Architecture Layout | 原模型 128 行×512 列×4 byte=256 KiB/SM，每列 512 B，lane 对应仍取决于实际数据布局。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Allocation and Deallocation Lifecycle | 资源申请以列为单位，合法 nCols 与释放确认查。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Data Movement Operations | tcgen05.ld/st 对寄存器与 TMEM 搬运，cp 等指令的源空间和可发表语法按各自 PTX。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Double-Buffering with TMEM | 双缓冲容量例：128×128 FP32 占 128 列，128×256 占 256 列，两份占满 512，余量为零。 128×192 的 192 个数据列不等于可按 192 调用 alloc， 要求合法分配粒度。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| TMEM in the CUTLASS Abstraction | CUTLASS 中对象布局与 TMEM 地址的生命周期相配合，占位代码移交 历史 查固定源。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Common Pitfalls | 过量分配须看 API/真实返回，不能把作者“静默损坏或崩溃”当确定硬件行为。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |

<a id="interconnect"></a>

## 互联与传输方向

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| PCIe | B200 (GB200 / sm_100) = Gen 5 | B300 vs B200 Key Differences |
| PCIe generation | SM100 (B200 Blackwell) = Gen 5 | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| NVLink 5 | Value = 18 links × 100 GB/s = 1.8 TB/s (bidirectional) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications |
| PCIe | Value = Gen 5.0 | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications |

<a id="roofline"></a>

## 运算强度与屋顶线

**历史规格表**

| 参数 | 值与单位 |
| --- | --- |
| B200 | Precision = FP16/BF16 Tensor，Ridge Point (FLOPs/Byte) = 2,250 / 8.0 ≈ 281 |
| B200 | Precision = FP8 Tensor，Ridge Point (FLOPs/Byte) = 4,500 / 8.0 ≈ 563 |
| B200 | Precision = FP4 Tensor，Ridge Point (FLOPs/Byte) = 9,000 / 8.0 ≈ 1,125 |
| B200 | Precision = FP32 CUDA，Ridge Point (FLOPs/Byte) = 75.0 / 8.0 ≈ 9.4 |
| B200 | Precision = TF32 Tensor，Ridge Point (FLOPs/Byte) = 1,100 / 8.0 ≈ 138 |

<a id="specifications"></a>

## 规格与适用边界

读旧 B200 峰值表时留意原列的单位。 FP8 Tensor dense / 2:4 两列为 4,500 / 9,000 TFLOPS，同表 FP4 两列写作 9,000 / 18,000 TOPS。 架构对照页另以 PFLOPS 记 FP4，引用时保留各自来源。

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP8 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 4,500.0 TFLOPS，With 2:4 Sparsity = 9,000.0 TFLOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)，Inference / low-precision training |
| FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 9,000.0 TOPS，With 2:4 Sparsity = 18,000.0 TOPS | NVIDIA B200 Data Center GPU (GB200 / sm_100)，NVFP4 / MXFP4 quantized inference |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| what | E2M1 元素结合块 scale，编码与累加精度需分别记录。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| why_it_matters | Defines a capability of blackwell that a kernel must target explicitly，the constraints below are hardware-imposed, not tuning choices. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 示例为两个打包 FP4 元素的转换，需依官方指令类型核验。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| Overview | FP4 payload、block scale 和累加 dtype 单列。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Format Details | E2M1 表示值含符号，有限非负值 0、0.5、1、1.5、2、3、4、6，有符号零与 block scale 需分别处理。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| tcgen05 Variants for FP4 | 原表把两类 block-scale 路径同列“4× Hopper”，缺操作数、被除数和测量窗，不作通用加速。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| PTX for FP4 Conversion | 打包转换需按实际 PTX 目标核 lane 与低/高 nibble，示意语法本身不证 lowering。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| NVFP4 vs MXFP4 | 此资料列 NVFP4 16 元素 E4M3 scale、MXFP4 32 元素 UE8M0 scale。 两种尺度精度不同，误差仍随量化输入。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |

<a id="architecture-comparison"></a>

## 架构资源与支持的指令

**历史规格表**

本表的比较列为 **SM120 (RTX PRO / GeForce)**。

| 参数 | 值与单位 |
| --- | --- |
| Tensor Core Instruction Route | mma.sync / warp-level MMA |
| TMEM (Tensor Memory) | Not supported |
| TMA (Tensor Memory Accelerator) | Supported |
| cp.async | Supported |
| FP4 / FP6 | Supported |
| Memory Type | GDDR7 (1.3-1.8 TB/s) |

适用范围：SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标）

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| Architecture Comparison | Hopper WGMMA、数据中心 Blackwell 的 tcgen05/TMEM 以及 SM120 的寄存器 fragment 是比较对象，同代架构名不足以共享资源假设。 |
| Decision Rules | 从主瓶颈选路径：改变 operand/accumulator 位置时一并重新核 SMEM、寄存器和驻留。 |
| Profiling Questions | 报告应区分流量、执行和尾效应，例子不能作为实际 kernel 限制。 |

<a id="comparison"></a>

## 跨架构规格对照

**历史规格表**

本表的比较列为 **Blackwell Data Center Architecture Key Parameters (sm_100) / Key Differences from SM120 Client Blackwell**。

| 参数 | 值与单位 |
| --- | --- |
| Tensor Core Instruction Route | Optimization Implication = SM100 uses UMMA fast path, not portable to SM120 |
| TMEM (Tensor Memory) | Optimization Implication = SM100 accumulators can reside in TMEM |
| TMA (Tensor Memory Accelerator) | Optimization Implication = Bulk global-to-shared memory transfers |
| cp.async | Optimization Implication = Multi-stage G2S pipelines |
| FP4 / FP6 | Optimization Implication = Both support NVFP4 block-scaled MMA |
| Memory Type | Optimization Implication = SM100 significantly higher bandwidth ceiling |

<a id="library-capacity"></a>

## 库按计算能力选用的容量

适用范围：CC 100（库或项目条件），CUTLASS 或内嵌库选型表，相应版本的可用量。 逐行是否扣除 driver 预留以源码注释为准。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| SharedMemPerCC | 227 KB as documented |

<a id="numeric-behavior"></a>

## 数值宽度、舍入与编码

FP4/FP6 的表 VI 累加栏写 FP16，正文 §VI.B 写 .f32 输出与 FP32 accumulation。 该原件保留两种记载，核实需同一构建的 descriptor、SASS 与实际输入输出。

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| TDP | B200 (GB200 / sm_100) = 1,000 W | B300 vs B200 Key Differences |
| Cooling | B200 (GB200 / sm_100) = Air/Liquid | B300 vs B200 Key Differences |
| TDP | Value = 1,000 W (max 1,200 W) | NVIDIA B200 Data Center GPU (GB200 / sm_100) / Memory Specifications |

<a id="synchronization"></a>

## 线程组与同步

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| what | 持久 CTA 借助 CLC 动态取得工作。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| why_it_matters | With CLC, persistent CTAs dynamically request work from a hardware queue, enabling: | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| what | 共享内存中的 64-bit mbarrier 可对接异步生产者/消费者。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| why_it_matters | Defines a capability of blackwell that a kernel must target explicitly，the constraints below are hardware-imposed, not tuning choices. | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| what | 依赖 kernel 可依赖主 kernel 发出的信号实现部分重叠。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 持久 kernel 的下一 tile 获取，try_cancel 自身的取消成功状态应依官方 PTX 细节核实。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| semantics | 在既有线程同步后建立 tcgen05 所需顺序，精确 scope 需查官方 PTX。 | blackwell，arch=blackwell，sm_arch=sm_100，cc=None |
| Overview | 共享内存中的 64-bit barrier 可把异步事务与线程到达关联起来。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Key Operations | 区分 init、arrive/expect_tx、try_wait。 参与者、事务字节和对象范围决定阶段能否完成。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Phase/Parity Semantics | 多阶段复用时跟踪 parity，避免将旧阶段的完成认作新 tile 到达。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| TMA Integration | TMA load 将预期事务量挂在匹配阶段，消费者按该 barrier 等待。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Pitfalls | 初始化可见性、目标地址空间和 cluster/CTA 范围需核，不能只靠同名屏障。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Overview | 程序化依赖 launch 可让后一 kernel 的独立准备部分与前一 kernel 尾部重叠。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| How It Works | 生产者发出触发与消费者等待前驱数据是两件事，读依赖数据须完成相应等待。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Blackwell Default Behavior | 原稿对 Blackwell 默认行为的叙述依 CUTLASS/launch 属性和版本，不能写成所有应用自动开启。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| When It Matters | 存在足够独立指令、资源和重叠窗口时才有获益空间。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Overview | SM100 归纳表服务语义检索，目标编译由实际工具判定。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| tcgen05 Instructions | 通过 alloc、MMA、ld/st、dealloc 理解生命周期，cp 的原稿示意不作为可装配的精确 form。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| NVFP4 Conversion Instructions | FP4 打包转换的 rounding/satfinite 与源/目标类型必须同完整 form 读取。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Cache Control for Memory-Bound Kernels | cache hint 表示请求或策略，不能从助记符推出实测流量和周期。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| Cluster Launch Control | 取消请求、成功状态和工作编号是不同阶段。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |
| TMA (Tensor Memory Accelerator) | 张量搬运按维度、方向、scope、事务 barrier 选匹配 form。 | SM100 / Blackwell（SM100，B300 另核工具版本和 10.3 目标） |

<a id="clock-and-peak"></a>

## 从技术笔记的时钟和 MAC 数能复算哪一层峰值？

按 18,944 核、1.97 GHz、每核每周期 1 次 FP32 FMA 计算，`18,944 × 1.97×10⁹ × 2 = 74.63936 TFLOP/s`。该笔记按 148 SM、4 SMSP/SM 及每 SMSP 的 MAC/cycle 估算 FP16/BF16、FP8、FP4 分别约 4.8、9.55、19.1 PFLOP/s；复算须声明 FMA=2 FLOP 及稀疏模式。原式未标明 sparse/dense 与操作数形式，不能用作另一 GPU 实测的峰值分母。

<a id="system-and-board"></a>

## B200 规格表中哪些数字来自系统总数？

读原表时按板级对应 FP32 75、FP64 37、BF16 2,250、FP8 4,500、dense FP4 9,000 TFLOP/s 及 8.0 TB/s。八卡系统总数须先除 8，稀疏与 dense 保留各自条件；各精度脊点分别除以带宽，tensor mainloop 与 SIMT epilogue 各取对应上限。具体指令、时钟与卡档以具名证据行为准。

<a id="fp4-payload"></a>

## FP4 值、块缩放和传输字节各是什么？

E2M1 有限非负值为 0、0.5、1、1.5、2、3、4、6。原例中 NVFP4 每 16 个 payload 共用 E4M3 scale，MXFP4 每 32 个共用 UE8M0；使用时须核字节内两 nibble 次序、scale 布局与累加类型，量化误差与实际流量按输入和对齐单独检验。

## 相关实验与规格

- **指令、吞吐与 GEMM：** [B200 的指令、功耗与逐精度吞吐](../../microbench/nvidia/b200/E21001-instruction-latency-and-dtype-throughput.md) · [固定 4096³ FP16 的整核计时](../../microbench/nvidia/b200/E21008-fp16-gemm-tile-and-consumer-timings.md#full-problem) · [B200 双 CTA 的驻留与 TMEM 预算](../../microbench/nvidia/b200/E21007-cluster-residency-and-tensor-memory-budget.md)
- **FlashInfer 与 attention：** [B200 上 FlashInfer 的 FP8 GEMM 与专家路由计时](../../microbench/nvidia/b200/E21003-flashinfer-fp8-gemm-and-moe-windows.md) · [B200 上 FlashInfer 的归一化、量化与 KV 写回](../../microbench/nvidia/b200/E21004-flashinfer-normalization-quantization-and-kv-writes.md) · [B200 上 FlashInfer 的采样原语与词表规模](../../microbench/nvidia/b200/E21005-flashinfer-sampling-primitives-and-vocabulary.md) · [B200 attention 的 MFU、时钟与矩阵工作量](../../microbench/nvidia/b200/E21006-attention-clock-corrected-mfu-and-matrix-work.md)
- **解压与压缩存储：** [B200 的硬件解压与分层工作集](../../microbench/nvidia/b200/E21002-decompression-chunks-and-memory-working-sets.md)（含 [nvCOMP chunk 深度与串行基线](../../microbench/nvidia/b200/E21002-decompression-chunks-and-memory-working-sets.md#decompression-inflight-chunks) · [同卡 SpMV 的软件压缩估算](../../microbench/nvidia/b200/E21002-decompression-chunks-and-memory-working-sets.md#compressed-spmv)）
