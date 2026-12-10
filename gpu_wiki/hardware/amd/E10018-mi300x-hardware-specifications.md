# E10018 MI300X 的硬件规格与适用条件

MI300X（gfx942、CDNA3）给定 FP64 vector/matrix 81.7/163.4 TFLOP/s，BF16 MFMA 1307.4 TFLOP/s。以 5.3 TB/s 作带宽分母，BF16 脊点约 246.7 FLOP/B。

**按 gfx942 的 BF16 MFMA 和 HBM 带宽如何算脊点？**

<a id="identity"></a>

## 型号、设备与板型

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI300X | LLVM Target | CDNA3 MI300X (gfx942) = gfx942 | Architecture Parameter Comparison Table |

**架构说明与指令支持范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 |
| --- | --- | --- |
| `mi300x` | amd / cdna3 / mi300x | 采用 AMD 的 gfx 目标命名 |
| `generic` | amd / generic | 原记录未给 compute_capability, product, sm_arch |

<a id="execution-limits"></a>

## 每 CU 与工作组的资源预算

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| conflict-free theoretical peak | 128 bytes/cycle | gfx942 / CDNA3 · 架构教程的原声称，依 bank 冲突、地址、读写方向和 wave 情况解释，未展示相应独立测量。 架构分析/待核测法，不能作指令延迟实测 |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI300X | Compute Units | Value = 304 | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units |
| MI300X | Stream Processors | Value = 19,456 | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units |
| MI300X | Peak Clock | Value = 2,100 MHz | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units |
| CDNA3 / gfx942 | Wavefront size | Value = 64 threads | CDNA3 Architecture Key Parameters (gfx942) / Execution Units，64 threads per wave · CDNA3 Architecture Key Parameters (gfx942) / Execution Units，64 threads per wave |
| CDNA3 / gfx942 | SIMD count | CU / Value = 4 | CDNA3 Architecture Key Parameters (gfx942) / Execution Units，4 SIMD units · CDNA3 Architecture Key Parameters (gfx942) / Execution Units，4 SIMD units per CU |
| CDNA3 / gfx942 | Max waves | SIMD / Value = Depends on VGPR usage | CDNA3 Architecture Key Parameters (gfx942) / Execution Units，Occupancy upper limit · CDNA3 Architecture Key Parameters (gfx942) / Execution Units，Occupancy upper limit |
| CDNA3 / gfx942 | 16×16×4 | Input Type = FP32，Output Type = FP32，Execution Cycles per Instruction = 32 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×2 | Input Type = FP32，Output Type = FP32，Execution Cycles per Instruction = 64 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 16×16×16 | Input Type = FP16/BF16，Output Type = FP32，Execution Cycles per Instruction = 16 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×8 | Input Type = FP16/BF16，Output Type = FP32，Execution Cycles per Instruction = 32 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 16×16×32 | Input Type = FP8，Output Type = FP32，Execution Cycles per Instruction = 16 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×16 | Input Type = FP8，Output Type = FP32，Execution Cycles per Instruction = 32 Execution Cycles per Instruction | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 16×16×4 | Input Type = FP32，Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×2 | Input Type = FP32，Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 16×16×16 | Input Type = FP16/BF16，Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×8 | Input Type = FP16/BF16，Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 16×16×32 | Input Type = FP8，Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×16 | Input Type = FP8，Output Type = FP32 | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| MI300X | XCDs | 8 | MI308X vs MI300X Quick Comparison |
| MI300X | CUs | 304 | MI308X vs MI300X Quick Comparison |
| MI300X | Compute Units | CDNA3 MI300X (gfx942) = 304 (38/XCD, 8 XCD) | Architecture Parameter Comparison Table |
| MI300X | Wavefront Size | CDNA3 MI300X (gfx942) = 64 | Architecture Parameter Comparison Table |
| MI300X | Async DMA | CDNA3 MI300X (gfx942) = No | Architecture Parameter Comparison Table |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| sm_count | 304 count | mi300x，arch=cdna3 |
| cuda_cores | 19456 count | mi300x，arch=cdna3 |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. | mi300x，arch=cdna3 |
| summary | Hardware Specification Comparison: CDNA3 vs CDNA4 vs RDNA4 Architecture Parameters | generic，arch=generic |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. | generic，arch=generic |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP64 (Vector) | Peak TFLOPS = 81.7 TFLOPS，With Sparsity = — | AMD Instinct MI300X (gfx942 / CDNA3)，Scientific computing |
| FP64 (Matrix) | Peak TFLOPS = 163.4 TFLOPS，With Sparsity = — | AMD Instinct MI300X (gfx942 / CDNA3)，FP64 matrix multiply |
| FP32 (Vector) | Peak TFLOPS = 163.4 TFLOPS，With Sparsity = — | AMD Instinct MI300X (gfx942 / CDNA3)，General-purpose computation |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| TF32 (Matrix) | Peak TFLOPS = 653.7 TFLOPS，With Sparsity = 1,307.4 TFLOPS | AMD Instinct MI300X (gfx942 / CDNA3)，Training (low-precision matmul) |
| FP16 / BF16 (Matrix) | Peak TFLOPS = 1,307.4 TFLOPS，With Sparsity = 2,614.9 TFLOPS | AMD Instinct MI300X (gfx942 / CDNA3)，Inference / Training |
| FP8 (Matrix) | Peak TFLOPS = 2,614.9 TFLOPS，With Sparsity = 5,229.8 TFLOPS | AMD Instinct MI300X (gfx942 / CDNA3)，Inference |
| INT8 (Matrix) | 稠密 2,614.9 TOPS，带稀疏 5,229.8 TOPS。历史表共用 Peak TFLOPS 列名，本行计 INT8 整数运算。 | AMD Instinct MI300X (gfx942 / CDNA3)，Quantized inference |
| Matrix Cores (MFMA units) | Value = 1,216 | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units |
| BF16 Peak TFLOPS | 1,307.4 | MI308X vs MI300X Quick Comparison |
| MFMA Max K | CDNA3 MI300X (gfx942) = 32 (BF16) | Architecture Parameter Comparison Table |
| BF16 vs FP16 Performance | CDNA3 MI300X (gfx942) = BF16 is faster | Architecture Parameter Comparison Table |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| int8 sparse_2to4 | 5229.8 TOPS | mi300x，arch=cdna3，dtype=int8，历史架构表的矩阵分类，Quantized inference |
| tensor_cores | 1216 count | mi300x，arch=cdna3 |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI300X | VRAM | Value = 192 GB HBM3 | AMD Instinct MI300X (gfx942 / CDNA3) / Memory Specifications |
| MI300X | Memory Bandwidth | Value = 5.3 TB/s | AMD Instinct MI300X (gfx942 / CDNA3) / Memory Specifications |
| CDNA3 / gfx942 | HBM3 (Global Memory) | Size = 192 GB，Bandwidth/Latency = 5.3 TB/s | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Slowest, masked by pipelining |
| CDNA3 / gfx942 | HBM3 (Global Memory) | Bandwidth/Latency = 5.3 TB/s | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy |
| MI300X | HBM Bandwidth | 5.3 TB/s | MI308X vs MI300X Quick Comparison |
| MI300X | VRAM | 192 GB | MI308X vs MI300X Quick Comparison |
| MI300X | VRAM | CDNA3 MI300X (gfx942) = 192 GB HBM3 | Architecture Parameter Comparison Table |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| capacity_gb | 192 GB | mi300x，arch=cdna3 |

<a id="on-chip-memory"></a>

## 片上存储

设备、方法及输入：gfx942 / CDNA3 · 架构教程的原声称，依 bank 冲突、地址、读写方向和 wave 情况解释，未展示相应独立测量。 架构分析/待核测法，不能作指令延迟实测。

**实验设置与作者报告**

| 对象或问题 | 数值或结论 |
| --- | --- |
| LDS capacity | 64 KB/CU |
| banks | 32 banks |
| bank width | 4 B |
| bank index | (addr / 4) % 32 index |
| async LDS latency range | ~20–40 cycles |
| LDS allocation granularity | 256 B |
| max LDS/workgroup | 64 KB |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI300X | Total VGPRs per CU | Value = 512 × 4 SIMD = 2048 32-bit VGPRs | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units |
| MI300X | Max VGPRs per Wave | Value = 512 | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units |
| MI300X | LDS per CU | Value = 64 KB | AMD Instinct MI300X (gfx942 / CDNA3) / Compute Units |
| CDNA3 / gfx942 | VGPR | SIMD / Value = 512 (arch), actual depends on occupancy | CDNA3 Architecture Key Parameters (gfx942) / Execution Units，Register spill threshold |
| CDNA3 / gfx942 | SGPR | wave / Value = 108 (max usable) | CDNA3 Architecture Key Parameters (gfx942) / Execution Units，Scalar registers · CDNA3 Architecture Key Parameters (gfx942) / Execution Units，Scalar registers |
| CDNA3 / gfx942 | VGPR (Registers) | Size = 512 × 32-bit / wave，Bandwidth/Latency = Fastest Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Optimal when no spills · CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Optimal when no spills |
| CDNA3 / gfx942 | LDS (Shared Memory) | Size = 64 KB / CU，Bandwidth/Latency = ~High throughput Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Bank conflicts reduce speed · CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Bank conflicts reduce speed |
| CDNA3 / gfx942 | L1 Cache (TCP) | Size = 32 KB / CU，Bandwidth/Latency = Medium Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Vector cache · CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Vector cache |
| CDNA3 / gfx942 | L2 Cache (TCC) | Size = 256 MB (total)，Bandwidth/Latency = Medium Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Shared cache |
| CDNA3 / gfx942 | L2 Cache (TCC) | Bandwidth/Latency = Medium Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy |
| MI300X | LDS | CU / MI300X = 64 KB | MI308X vs MI300X Quick Comparison |
| MI300X | LDS/CU | CDNA3 MI300X (gfx942) = 64 KB | Architecture Parameter Comparison Table |
| MI300X | LDS Bank Count | CDNA3 MI300X (gfx942) = 32 | Architecture Parameter Comparison Table |
| MI300X | LDS Read Bandwidth | CDNA3 MI300X (gfx942) = 128 bytes/clock | Architecture Parameter Comparison Table |
| MI300X | L1 Vector Cache | CDNA3 MI300X (gfx942) = 32 KB | Architecture Parameter Comparison Table |
| MI300X | L2 Cache | CDNA3 MI300X (gfx942) = 32 MB (4/XCD) | Architecture Parameter Comparison Table |
| MI300X | L3 Cache | CDNA3 MI300X (gfx942) = 256 MB | Architecture Parameter Comparison Table |
| MI300X | VGPR File | CDNA3 MI300X (gfx942) = 512 KB | Architecture Parameter Comparison Table |
| MI300X | SGPR File | CDNA3 MI300X (gfx942) = 12.5 KB | Architecture Parameter Comparison Table |

<a id="roofline"></a>

## 运算强度与屋顶线

**读旧比较表时注意单位：** 原比较表中的约 247、39 分别是 MI300X 与 [MI308X](E10019-mi308x-hardware-specifications.md) 的 BF16 脊点（单位 FLOP/byte），旧记录中误标为同卡 BF16 dense 247 / sparse 39 TFLOPS 的两行已作废；同表的 [MI355X](E10020-mi355x-hardware-specifications.md) 另给自身 dense/sparse 脊点。不同执行与存储路径各归原列。

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| BF16 Ridge Point | ~247 | MI308X vs MI300X Quick Comparison |
| BF16 Ridge Point | CDNA3 MI300X (gfx942) = ~247 FLOP/byte | Architecture Parameter Comparison Table |

以原表 5.3 TB/s 作分母，MI300X 的 BF16 MFMA（1,307.4 TFLOP/s）、FP32 vector（163.4）与 FP64 vector（81.7）对应脊点约 246.7、30.8、15.4 FLOP/B。主循环、element-wise 与 epilogue 路径不同时按实际指令与 dtype 分阶段核对；引用 [MI308X](E10019-mi308x-hardware-specifications.md) 沿用其单独证据等级。

<a id="specifications"></a>

## 规格与适用边界

gfx942 的 FP64 vector、matrix 峰值分别为 81.7、163.4 TFLOPS。 同一工作量改用 matrix 指令后，roofline 的计算分母也随之改变。

<a id="architecture-comparison"></a>

## 架构资源与支持的指令

**历史规格表**

本表的比较列为 **RDNA4 (gfx1250)**。

| 参数 | 值与单位 |
| --- | --- |
| Compute Units | — |
| Wavefront Size | 32 |
| VRAM | — |
| LDS/CU | 128 KB |
| LDS Bank Count | 32 |
| LDS Read Bandwidth | — |
| L1 Vector Cache | — |
| L2 Cache | — |
| L3 Cache | — |
| VGPR File | — |
| SGPR File | — |
| LLVM Target | gfx1250 |
| MFMA Max K | 16 (FP16, WMMA) |
| FP8 Format | OCP (standard) |
| Async DMA | TDM |
| BF16 Ridge Point | 原列 N/A |
| BF16 vs FP16 Performance | Same |

<a id="lds-bank-groups"></a>

## LDS bank 与每次读取的布局

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| bank count | 32 or 64 banks | AMD LDS，原文家族（库或项目条件），取决于具体架构 |
| bank width | 4 B/bank | AMD LDS，原文家族（库或项目条件），按引用的 AMD LDS 架构 |
| bank selector | floor(addr_bytes / 4) mod 32 bank id | AMD LDS，原文家族（库或项目条件），原文限典型 32-bank GCN |
| ds_write_b128 wave64 phases | 8 phases | AMD LDS，原文家族（库或项目条件），64 lanes，8 lanes 每 phase |
| ds_write_b128 conflict-free group | 8 consecutive lanes lanes/phase | AMD LDS，原文家族（库或项目条件），同 phase 写不同 banks |
| illustrated read map | 4-way bank conflict | AMD LDS，原文家族（库或项目条件），只限原图读模式，无设备实测数 |
| effective bandwidth loss model | up to 75 % | AMD LDS，原文家族（库或项目条件），4-way conflicts 的原文估算，排队/并发/广播影响另核 |
| padding overhead in examples | 12.5–25 % LDS | AMD LDS，原文家族（库或项目条件），原示例额外空间，不是硬件容量 |
| ds_read_b128 groups | 0:3+20:23 lane IDs | AMD LDS，原文 wave64（库或项目条件），原例按 phase 分组，各组内避免同 bank 冲突，适用具体架构再核。 |
| ds_read_b128 groups | 4:7+16:19 lane IDs | AMD LDS，原文 wave64（库或项目条件），原例按 phase 分组，各组内避免同 bank 冲突，适用具体架构再核。 |
| ds_read_b128 groups | 8:11+28:31 lane IDs | AMD LDS，原文 wave64（库或项目条件），原例按 phase 分组，各组内避免同 bank 冲突，适用具体架构再核。 |
| ds_read_b128 groups | 12:15+24:27 lane IDs | AMD LDS，原文 wave64（库或项目条件），原例按 phase 分组，各组内避免同 bank 冲突，适用具体架构再核。 |
| ds_read_b128 groups | 32:35+52:55 lane IDs | AMD LDS，原文 wave64（库或项目条件），原例按 phase 分组，各组内避免同 bank 冲突，适用具体架构再核。 |
| ds_read_b128 groups | 36:39+48:51 lane IDs | AMD LDS，原文 wave64（库或项目条件），原例按 phase 分组，各组内避免同 bank 冲突，适用具体架构再核。 |
| ds_read_b128 groups | 40:43+60:63 lane IDs | AMD LDS，原文 wave64（库或项目条件），原例按 phase 分组，各组内避免同 bank 冲突，适用具体架构再核。 |
| ds_read_b128 groups | 44:47+56:59 lane IDs | AMD LDS，原文 wave64（库或项目条件），原例按 phase 分组，各组内避免同 bank 冲突，适用具体架构再核。 |
| 扫描命中 | ~20-40 cycles | b_tile structure: k_unroll × [(packs0[num_acc_n], packs1[num_acc_n])] / 4.3 A0 Prefetch (Cross-Tile LDS Prefetch)（库或项目条件），b_tile structure: k_unroll × [(packs0[num_acc_n], packs1[num_acc_n])] / 4.3 A0 Prefetch (Cross-Tile LDS Prefetch) |
| LDS, bank conflicts | Symptom=High `s_waitcnt lgkmcnt(0)` stall | FP4 (MXFP4): / 8.4 Bottleneck Identification from ATT Traces（库或项目条件），FP4 (MXFP4): / 8.4 Bottleneck Identification from ATT Traces |
| LDS | CDNA3 (gfx942)=64 KB，CDNA4 (gfx950)=160 KB | before K loads, to maximise latency hiding distance / Register pressure check (architecture-aware)（库或项目条件），before K loads, to maximise latency hiding distance / Register pressure check (architecture-aware) |
| LDS | 64KB，160KB | CDNA3,CDNA4（库或项目条件），CDNA3,CDNA4 |
| LDS | 区分 LDS 指令本身的 bank 冲突与等待其完成的 lgkmcnt/屏障停顿。 独立指令可填写读间距，依赖消费者仍需正确同步。 | FlyDSL 的 AMD 实现 |
| `ds_write` / `ds_read` with high latency | Threshold=>，500 cycles per instance，Example=`L761: stall=960 ds_write2_b32` cycles, b | LDS Optimization / When To Use（库或项目条件），LDS Optimization / When To Use |
| LDS | Signal=Total LDS-related stall >，15% of kernel stall | LDS Optimization / When To Use（库或项目条件），LDS Optimization / When To Use |
| Bank conflict | 不同 lane 在同一服务组访问同 bank 的不同地址会串行。 检查具体读写宽度、bank 映射和 LDS 指令的 lane 分组，并区分广播。 | LDS Architecture on CDNA3 (gfx942) / Hardware Facts（库或项目条件），LDS Architecture on CDNA3 (gfx942) / Hardware Facts |
| LDS | 行填充改变 stride 并占用额外 LDS，XOR swizzle 改变 bank 映射，要让读写双方采用同一地址置换。 | LDS Architecture on CDNA4 (gfx950) / LDS Instruction Model（库或项目条件），LDS Architecture on CDNA4 (gfx950) / LDS Instruction Model |
| LDS | CK 示例以协作加载重用 tile，以元素宽度、tile 数与缓冲级数核 LDS 占用，并与寄存器压力和流水重叠一起判断。 | gfx950 (64 banks): / Swizzle vs Padding Trade-offs（库或项目条件），gfx950 (64 banks): / Swizzle vs Padding Trade-offs |
| LDS | ~20-40 cycle | Optimization Method 3: Increase Write-Read Distance / The Problem（库或项目条件），Optimization Method 3: Increase Write-Read Distance / The Problem |
| MFMA, LDS | ~64 cycles | Optimization Method 3: Increase Write-Read Distance / The Solution（库或项目条件），Optimization Method 3: Increase Write-Read Distance / The Solution |
| gfx1250 / MI450 的 FlyDSL kernel | 该项目把 MI450 列为 wave32、320 KB LDS，列举 FP8/FP4 GEMM、MoE 与异步/TDM 拷贝。 在这份修订，`is_rdna_arch('gfx1250')` 返回 False，`get_warp_size` 返回 64，该目标 kernel 自行固定 `WAVE_SIZE = 32`。 | 项目对照目标 gfx1250，MI300X 本卡为 gfx942/CDNA3。 |
| `gfx1201` (Radeon AI PRO R9700) | Architecture=`gfx1201` (Radeon AI PRO R9700)，LDS per CU=64 KB | Load/store through SmemPtr / 6.3 LDS Capacity（库或项目条件），Load/store through SmemPtr / 6.3 LDS Capacity |
| `gfx1250` (MI450) | Architecture=`gfx1250` (MI450)，LDS per CU=320 KB | Load/store through SmemPtr / 6.3 LDS Capacity（库或项目条件），Load/store through SmemPtr / 6.3 LDS Capacity |
| LDS | 64KB | CDNA,MI300（库或项目条件），CDNA,MI300 |
| LDS | 160KB | CDNA,CDNA4,MI350（库或项目条件），CDNA,CDNA4,MI350 |
| LDS, shared memory | 64 KB | MI300（库或项目条件），MI300 |
| LDS, global memory | 32 KB | 作者 AMD 示例（板型未给），Composable Kernel 的 AMD 示例 |
| LDS | 64KB | 作者 AMD 示例（板型未给），Composable Kernel 的 AMD 示例 |
| 扫描命中 | 64KB | 作者 AMD 示例（板型未给），Composable Kernel 的 AMD 示例 |

<a id="numeric-behavior"></a>

## 数值宽度、舍入与编码

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| combined arch_vgpr + accum_vgpr occupancy budget | 512 entries | gfx942 / CDNA3 · 架构教程的原声称，依 bank 冲突、地址、读写方向和 wave 情况解释，未展示相应独立测量。 架构分析/待核测法，不能作指令延迟实测 |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI300X | FP8 Format | CDNA3 MI300X (gfx942) = FNUZ (non-standard) | Architecture Parameter Comparison Table |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI300X | TDP | Value = 750 W | AMD Instinct MI300X (gfx942 / CDNA3) / Memory Specifications |

<a id="roofline-model"></a>

## 软件模型采用的计算与带宽峰值

适用范围：AMD Instinct MI300X (gfx942, CDNA3)（库或项目条件），工具内置 roofline 假设，对应版本、精度和稀疏条件须核。

表中是该软件模型的峰值参数。浮点按 TFLOPS，INT8 按每秒万亿次整数运算（TOPS）。模型未单列稠密与稀疏两种配置。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| fp64_vector | 81.7 TFLOPS |
| fp64_matrix | 163.4 TFLOPS |
| fp32 | 163.4 TFLOPS |
| tf32 | 653.7 TFLOPS |
| fp16 | 1307.4 TFLOPS |
| bf16 | 1307.4 TFLOPS |
| fp8 | 2614.9 TFLOPS |
| int8 | 2614.9 TOPS |
| memory_bandwidth_tb_s | 5.3 TB/s |
| num_units | 304 CU |
| unit_type | CU |
| description | AMD Instinct MI300X (gfx942, CDNA3) |

<a id="software-target-presets-architecture"></a>

## 软件目标预设的 architecture

Composable Kernel 1.2.0 将 gfx942 归入 CDNA3、gfx9，取每 CU 64 KB LDS 和 64 threads/wave。gfx950 则为 CDNA4、160 KB，仍取 64 threads/wave。

| 同版 target tag | 具名字段和原值 | 适用代码与修订 |
| --- | --- | --- |
| gfx908 | architecture = cdna name，family = cdna1 name，lds_capacity_kb = 64 KB，target_family = gfx9 tag，warp_size = 64 threads/warp | Composable Kernel dispatcher。 CK dispatcher 1.2.0 编译模型，映射 AMD Instinct MI100，属于软件选型约束，实卡需另证。 |
| gfx90a | architecture = cdna name，family = cdna2 name，lds_capacity_kb = 64 KB，target_family = gfx9 tag，warp_size = 64 threads/warp | Composable Kernel dispatcher。 CK dispatcher 1.2.0 编译模型，映射 AMD Instinct MI200 series，属于软件选型约束，实卡需另证。 |
| gfx942 | architecture = cdna name，family = cdna3 name，lds_capacity_kb = 64 KB，target_family = gfx9 tag，warp_size = 64 threads/warp | Composable Kernel dispatcher。 CK dispatcher 1.2.0 编译模型，映射 AMD Instinct MI300 series，属于软件选型约束，实卡需另证。 |
| gfx950 | architecture = cdna name，family = cdna4 name，lds_capacity_kb = 160 KB，target_family = gfx9 tag，warp_size = 64 threads/warp | Composable Kernel dispatcher。 CK dispatcher 1.2.0 编译模型，映射 AMD Instinct MI350 series，属于软件选型约束，实卡需另证。 |
| gfx1100 | architecture = rdna name，family = rdna3 name，lds_capacity_kb = 64 KB，target_family = gfx11 tag，warp_size = 32 threads/warp | Composable Kernel dispatcher。 CK dispatcher 1.2.0 编译模型，映射 AMD Radeon RX 7900 series (RDNA3)，属于软件选型约束，实卡需另证。 |
| gfx1200、gfx1201 | architecture = rdna name，family = rdna4 name，lds_capacity_kb = 64 KB，target_family = gfx12 tag，warp_size = 32 threads/warp | Composable Kernel dispatcher。 CK dispatcher 1.2.0 编译模型，映射 AMD Radeon RX 9000 series (RDNA4)，属于软件选型约束，实卡需另证。 |

<a id="software-target-presets-family"></a>

## 软件目标预设的 family

gfx942 与 gfx950 分属 CDNA3、CDNA4。[同一版本中各 target 的完整参数](#software-target-presets-architecture)

<a id="software-target-presets-lds-capacity-kb"></a>

## 软件目标预设的 lds_capacity_kb

gfx942 与 gfx950 的 LDS 预算分别为 64、160 KB/CU。[同一版本中各 target 的完整参数](#software-target-presets-architecture)

<a id="software-target-presets-target-family"></a>

## 软件目标预设的 target_family

gfx942、gfx950 均走 gfx9 目标族；gfx1100、gfx1200 分属 gfx11、gfx12。[同一版本中各 target 的完整参数](#software-target-presets-architecture)

<a id="software-target-presets-warp-size"></a>

## 软件目标预设的 warp_size

gfx9 表中的 wave 宽为 64，gfx1100、gfx1200、gfx1201 的预设为 32。[同一版本中各 target 的完整参数](#software-target-presets-architecture)

<a id="software-device-assumptions"></a>

## 库使用的容量与编译目标

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| LDS | 64KB | MI300,MI300A,MI300X,gfx942（库或项目条件），MI300,MI300A,MI300X,gfx942 |
| LDS | 64KB | MI300,MI300C,MI300X,gfx950（库或项目条件），MI300,MI300C,MI300X,gfx950 |

## 相关实验与规格

[MI300X 的 dispatch、ATT 与计数器采集](../../microbench/amd/mi300x/E21501-rocprof-dispatch-att-and-counter-windows.md) · [MI300X 的 MFMA 分片、tile 与屋顶线](../../microbench/amd/mi300x/E21502-matrix-fragments-and-tile-roofline.md)
