# E10006 H100-SXM 的硬件规格与适用条件

H100 SXM 的历史额定表给 FP32 CUDA Core 67.0 TFLOPS，TF32 Tensor Core dense/sparse 为 494.7/989.4 TFLOPS。该卡的 dense BF16 989.4 TFLOP/s 除以 3.35 TB/s，得到约 295 FLOP/B。

**怎样由 dense BF16 与 HBM 带宽求屋顶线脊点？**

<a id="identity"></a>

## 型号、设备与板型

**架构说明与指令支持范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 |
| --- | --- | --- |
| `hopper` | nvidia / hopper / sm_90 / 9.0 | 原记录未给 product |

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

设备、方法及输入：H100 SXM · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测。

**实验设置与作者报告**

| 对象或问题 | 数值或结论 |
| --- | --- |
| SMs | 132 SM count |
| clock | 1.83 GHz |
| GMEM BW | 3.35 TB/s |
| GMEM B/clk/SM | 13.87 B/clk/SM |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H100-SXM | Streaming Multiprocessors (SMs) | Value = 132 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units |
| H100-SXM | CUDA Cores | Value = 16,896 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units |
| H100-SXM | Tensor Cores (4th gen) | Value = 528 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units |
| H100-SXM | Peak Clock | Value = 1,830 MHz | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units |
| H100-SXM | Registers per SM | Value = 65,536 × 32-bit | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units |
| H100-SXM | Max Registers per Thread | Value = 255 | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units |
| Hopper / SM90 | Warp Size | Value = 32 threads | Hopper Architecture Key Parameters (sm_90) / Execution Units，32 threads per warp (AMD uses 64) |
| Hopper / SM90 | Warp Groups | Value = 4 warps = 1 warp group | Hopper Architecture Key Parameters (sm_90) / Execution Units，wgmma executes at warp group granularity |
| Hopper / SM90 | Max Threads per SM | Value = 2,048 | Hopper Architecture Key Parameters (sm_90) / Execution Units，Maximum concurrent threads |
| Hopper / SM90 | Max Blocks per SM | Value = 32 | Hopper Architecture Key Parameters (sm_90) / Execution Units，Maximum concurrent blocks |
| Hopper / SM90 | Max Warps per SM | Value = 64 | Hopper Architecture Key Parameters (sm_90) / Execution Units，Maximum concurrent warps |
| Hopper / SM90 | Max Registers per Thread | Value = 255 | Hopper Architecture Key Parameters (sm_90) / Execution Units，Register spill threshold |
| Hopper / SM90 | Registers | Size = 255 × 32-bit per thread, 65536 per SM bit, thread，Bandwidth / Latency = Fastest Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy，Optimal when no spill |
| Hopper / SM90 | Default | Shared Memory = 48 KB，L1 Cache = 208 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration |
| Hopper / SM90 | Medium | Shared Memory = 100 KB，L1 Cache = 156 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration |
| Hopper / SM90 | Maximum | Shared Memory = 228 KB，L1 Cache = 28 KB | Hopper Architecture Key Parameters (sm_90) / Shared Memory Configuration |
| Hopper / SM90 | 64×N×16 | Input Type = FP16/BF16，Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)，N=8,16,24,...,256 |
| Hopper / SM90 | 64×N×32 | Input Type = FP8 (e4m3/e5m2)，Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)，N=8,16,24,...,256 |
| Hopper / SM90 | 64×N×8 | Input Type = TF32，Output Type = FP32 | Hopper Architecture Key Parameters (sm_90) / Tensor Core Instruction Specs (sm_90 wgmma)，N=8,16,24,...,256 |

适用范围：hopper，arch=hopper，sm_arch=sm_90，cc=9.0

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| sm_count | 132 count |
| cuda_cores | 16896 count |
| tensor_cores | 528 count |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. |

<a id="compute"></a>

## 计算吞吐与精度

NVIDIA H100 架构白皮书 V1.04 表 1（第 20 页）、表 3（第 39–40 页）的 SXM5 列有 **132 个 SM**，共 8,448 个普通 FP64 核、528 个 Tensor Core。两类 Boost 分别适用于以下路径。

| 执行路径 | 单卡峰值（TFLOP/s） | 原表 Boost |
| --- | --- | --- |
| 普通 FP64 | 33.5 | 1,980 MHz |
| FP64 Tensor Core，FP64 输入与累加 | 66.9 | 1,980 MHz |
| 普通 FP32 | 66.9 | 1,980 MHz |
| FP8/FP16/BF16/TF32 Tensor Core | 见下方 dense 和结构稀疏列 | 1,830 MHz |

132×64×2×1.980≈33.45 TFLOP/s 是普通 FP64 的 FMA 核算。早版 V1.0 预估普通 FP64 / FP64 Tensor 为 30 / 60 TFLOP/s。V1.04 表 3 带宽行仍注 “Not Finalized for H100”，SXM5 给 3,352 GB/s、80 GB HBM3、5,120 bit；700 W 为板 TDP。旧软件字段名及值见[工具的 roofline 参数](E10006-h100-sxm-hardware-specifications.md#roofline-model)。[PCIe 板型的两种 FP64 与 Boost](E10005-h100-pcie-hardware-specifications.md#hopper-peak-domains)

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP32 (Tensor Core / TF32) | Peak TFLOPS = 494.7 TFLOPS，With Sparsity = 989.4 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)，TF32 matrix multiply |
| FP16 / BF16 (Tensor Core) | Peak TFLOPS = 989.4 TFLOPS，With Sparsity = 1,978.9 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)，Training / Inference |
| FP8 (Tensor Core) | Peak TFLOPS = 1,978.9 TFLOPS，With Sparsity = 3,957.8 TFLOPS | NVIDIA H100 SXM (sm_90, Hopper)，Inference |
| INT8 (Tensor Core) | 稠密 1,978.9 TOPS，带稀疏 3,957.8 TOPS。两列均计 INT8 整数运算。 | NVIDIA H100 SXM (sm_90, Hopper)，Quantized inference |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H100-SXM | VRAM | Value = 80 GB HBM3 | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications |
| H100-SXM | Memory Bandwidth | Value = 3.35 TB/s | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications |
| Hopper / SM90 | HBM3/HBM3e | Size = 80–141 GB，Bandwidth / Latency = 3.35–4.8 TB/s | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy，Slowest, hidden via pipelining |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| capacity_gb | 80 GB | hopper，arch=hopper，sm_arch=sm_90，cc=9.0 |

<a id="on-chip-memory"></a>

## 片上存储

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| aggregate SMEM BW | 30.92 TB/s | H100 SXM · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| SMEM / GMEM | 9.23× | H100 SXM · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H100-SXM | Shared Memory per SM | Value = Up to 228 KB (configurable) | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units |
| H100-SXM | L2 Cache | Value = 50 MB | NVIDIA H100 SXM (sm_90, Hopper) / Compute Units |
| Hopper / SM90 | Shared Memory | Size = Up to 228 KB per SM (configurable)，Bandwidth / Latency = ~High throughput Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy，Bank conflicts reduce speed |
| Hopper / SM90 | L1 Cache | Size = Shared with Shared Memory，Bandwidth / Latency = Medium Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy，Automatically managed |
| Hopper / SM90 | L2 Cache | Size = 50 MB (H100)，Bandwidth / Latency = Medium Bandwidth / Latency | Hopper Architecture Key Parameters (sm_90) / Memory Hierarchy，Shared across all SMs |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| shared_memory_kb_per_sm | 228 KB/SM | hopper，arch=hopper，sm_arch=sm_90，cc=9.0 |

<a id="roofline"></a>

## 运算强度与屋顶线

**历史规格表**

本表的比较列为 **H100-SXM**。

| 参数 | 值与单位 |
| --- | --- |
| H100 SXM | Precision = FP16/BF16，Ridge Point (FLOPs/Byte) = 989.4 / 3.35 ≈ 295 |
| H100 SXM | Precision = FP8，Ridge Point (FLOPs/Byte) = 1978.9 / 3.35 ≈ 591 |
| H100 SXM | Precision = FP32，Ridge Point (FLOPs/Byte) = 67.0 / 3.35 ≈ 20 |

<a id="specifications"></a>

## 规格与适用边界

旧 SXM 规格将 FP32 CUDA Core 列作 67.0 TFLOPS、TF32 matrix 列作 494.7/989.4 TFLOPS（dense/sparse）、dense BF16 列作 989.4 TFLOP/s（脊点约 295 FLOP/B）；计算利用率时先核对执行单元与稀疏列。SM 内 256 KB 合并 L1/shared 与最高 228 KB 可配 shared 属于不同层级。

同代 Hopper 型号不共用峰值与带宽：[H200](E10007-h200-hardware-specifications.md) 换用 HBM3e 带宽，不能沿用 H100 SXM 带宽；[H20](E10008-h20-hardware-specifications.md) 的 148 BF16 / 约 39.6 FP32 TFLOP/s 与约 37 FLOP/B 为材料参考值，缺公开型号原表时保留限制。

<a id="library-capacity"></a>

## 库按计算能力选用的容量

适用范围：CC 90（库或项目条件），CUTLASS 或内嵌库选型表，相应版本的可用量。 逐行是否扣除 driver 预留以源码注释为准。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| SharedMemPerCC | 227 KB as documented |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H100-SXM | TDP | Value = 700 W | NVIDIA H100 SXM (sm_90, Hopper) / Memory Specifications |

<a id="roofline-model"></a>

## 软件模型采用的计算与带宽峰值

适用范围：NVIDIA H100 SXM (sm_90, Hopper)（库或项目条件），工具内置 roofline 假设，对应版本、精度和稀疏条件须核。

表中是该软件模型的峰值参数。浮点按 TFLOPS，INT8 按每秒万亿次整数运算（TOPS）。模型未单列稠密与稀疏两种配置。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| fp64_tensor | 33.5 TFLOPS，旧工具按此字段归类；V1.04 的 FP64 Tensor 峰值为 66.9 TFLOP/s |
| fp32_cuda | 67.0 TFLOPS |
| tf32 | 494.7 TFLOPS |
| fp16 | 989.4 TFLOPS |
| bf16 | 989.4 TFLOPS |
| fp8 | 1978.9 TFLOPS |
| int8 | 1978.9 TOPS |
| memory_bandwidth_tb_s | 3.35 TB/s |
| num_units | 132 SM |
| unit_type | SM |
| description | NVIDIA H100 SXM (sm_90, Hopper) |

<a id="quack-hadamard-roof"></a>

## Hadamard 屋顶随最后一次 shared 交换怎样变化？

作者对 `N=2ᴸ` 每行计 `N×L` 次加减，BF16 输入输出共搬 `4N B`，假定 SM-local 屋顶 128 B/clk/SM。每次 staged shared 交换需 `8N B`（8K/16K 尾部直接写回使 `S=2`，32K 下 `S=3`），旧 shuffle-heavy 路径需 `48N B`；各点预测取 GMEM 与 SM-local 等上界的最小值（括号标签为限制资源）。

模型对 H100 SXM 取 132 SM、1.83 GHz、GMEM 3.35 TB/s（13.87 B/clk/SM），全设备 SMEM 估计 30.92 TB/s（`SMEM/GMEM = 9.23x`）：

- **staged-SMEM（N=8K / 16K / 32K）：** `45.1 (GMEM)` / `48.5 (GMEM)` / `52.0 (GMEM)` op/clk/SM；
- **旧 shuffle-heavy（N=8K / 16K / 32K）：** `34.7 (SM-local)` / `37.3 (SM-local)` / `40.0 (SM-local)` op/clk/SM；
- **预测速度比：** `1.30x` / `1.30x` / `1.30x`。

以上为模型推算，实际耗时还受驻留、依赖与末段可行性影响。

[H100 SXM5 700 W 的跨版本 GEMM 实验](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h100-sxm5-700w)

<a id="physical-resource-totals"></a>

## SXM5 的寄存器文件与显存流量用哪个时钟？

NVIDIA H100 架构白皮书 V1.04 表 3 给出 66 TPC、132 SM，每 SM 256 KB 寄存器，全卡 33,792 KB；每 SM 可配 shared 至 228 KB。每 SM 的 128 个 FP32、64 个 INT32 单元分别合计 16,896、8,448 个。每卡 528 个纹理单元。普通 FP16 和 BF16 各 133.8 TFLOP/s，普通 INT32 为 33.5 TOPS；普通 FP64 峰值也显示 33.5，单位为 TFLOP/s。

HBM 接口宽 5,120 bit，DDR 时钟 2,619 MHz，2.619×2×5120/8≈3,352 GB/s。表中该字段保留初步值标记。它和普通 FP64 的 1,980 MHz Boost 描述不同部件。[PCIe 的同表字段](E10005-h100-pcie-hardware-specifications.md#physical-resource-totals)
