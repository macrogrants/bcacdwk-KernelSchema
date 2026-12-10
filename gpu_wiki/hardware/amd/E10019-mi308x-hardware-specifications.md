# E10019 MI308X 的资源配置、精度与屋顶线假设

MI308X 的库内参考配置取 80 CU、4 XCD，BF16 matrix 206 TFLOP/s、FP32 vector 43.0 TFLOP/s 和 5.3 TB/s，BF16 脊点约 38.9 FLOP/B。这些是建模参数；这组资料没有独立的厂商板级峰值证明。

**库内模型的 CU、XCD 与 BF16 脊点各是多少？**

<a id="identity"></a>

## 型号、设备与板型

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI308X | LLVM Target | CDNA3 MI308X (gfx942) = gfx942 | Architecture Parameter Comparison Table |

**架构说明与指令支持范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 |
| --- | --- | --- |
| `mi308x` | amd / cdna3 / mi308x | 采用 AMD 的 gfx 目标命名 |

<a id="execution-limits"></a>

## 每 CU 与工作组的资源预算

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI308X | Memory Type | Value = HBM3 | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications |
| MI308X | XCD Count | Value = 4 | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| MI308X | Compute Units | Value = 80 (20 per XCD) | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| MI308X | Stream Processors | Value = 5,120 | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| MI308X | Peak Clock | Value = 2,100 MHz | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| CDNA3 / gfx942 | 16×16×4 | Execution Cycles = 32 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×2 | Execution Cycles = 64 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 16×16×16 | Execution Cycles = 16 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×8 | Execution Cycles = 32 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 16×16×32 | Execution Cycles = 16 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| CDNA3 / gfx942 | 32×32×16 | Execution Cycles = 32 Execution Cycles | CDNA3 Architecture Key Parameters (gfx942) / MFMA Instruction Specifications |
| MI308X | XCDs | 4 | MI308X vs MI300X Quick Comparison |
| MI308X | CUs | 80 | MI308X vs MI300X Quick Comparison |
| MI308X | Compute Units | CDNA3 MI308X (gfx942) = 80 (20/XCD, 4 XCD) | Architecture Parameter Comparison Table |
| MI308X | Wavefront Size | CDNA3 MI308X (gfx942) = 64 | Architecture Parameter Comparison Table |
| MI308X | Async DMA | CDNA3 MI308X (gfx942) = No | Architecture Parameter Comparison Table |

适用范围：mi308x，arch=cdna3

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| summary | AMD MI308X (gfx942 / CDNA3) Hardware Compute Specifications |
| sm_count | 80 count |
| cuda_cores | 5120 count |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP64 (Vector) | Peak TFLOPS = 21.5 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)，80 CUs × 64 lanes × 2100 MHz |
| FP64 (Matrix) | Peak TFLOPS = 43.0 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)，2× FP64 vector |
| FP32 (Vector) | Peak TFLOPS = 43.0 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)，General-purpose computation |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| fp32 dense | 43 TFLOPS | mi308x，arch=cdna3，dtype=fp32，历史架构表的分类，具体执行路径以对应指令为准 |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP16 / BF16 (Matrix) | Peak TFLOPS = 206 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)，Repository reference peak，verify on deployed MI308X · AMD Instinct MI308X (gfx942 / CDNA3)，Repository reference peak，verify on deployed MI308X |
| FP8 / INT8 (Matrix) | 库内参考按 BF16 的 2 倍估算，FP8 为 412 TFLOPS，按 INT8 整数运算计为 412 TOPS。 | AMD Instinct MI308X (gfx942 / CDNA3)，Based on CDNA3 architecture 2× BF16 ratio · AMD Instinct MI308X (gfx942 / CDNA3)，2× BF16 ratio per CDNA3 architecture |
| TF32 (Matrix) | Peak TFLOPS = 172.0 TFLOPS | AMD Instinct MI308X (gfx942 / CDNA3)，Low-precision matmul training |
| MFMA Units | Value = 320 (4 per CU) | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| BF16 Peak TFLOPS | 206 | MI308X vs MI300X Quick Comparison |
| MFMA Max K | CDNA3 MI308X (gfx942) = 32 (BF16) | Architecture Parameter Comparison Table |
| BF16 vs FP16 Performance | CDNA3 MI308X (gfx942) = BF16 is faster | Architecture Parameter Comparison Table |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| bf16 dense | 206 TFLOPS | mi308x，arch=cdna3，dtype=bf16，历史架构表的矩阵分类 |
| fp8 dense | 412 TFLOPS | mi308x，arch=cdna3，dtype=fp8，历史架构表的矩阵分类 |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI308X | Memory Bandwidth | Value = 5.3 TB/s | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications · AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications |
| MI308X | VRAM | Value = 128 GB HBM3 | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications |
| CDNA3 / gfx942 | HBM3 (Global Memory) | Size = 128 GB | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Slowest, masked by pipelining |
| MI308X | HBM Bandwidth | 5.3 TB/s | MI308X vs MI300X Quick Comparison |
| MI308X | VRAM | 128 GB | MI308X vs MI300X Quick Comparison |
| MI308X | VRAM | CDNA3 MI308X (gfx942) = 128 GB HBM3 | Architecture Parameter Comparison Table |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| capacity_gb | 128 GB | mi308x，arch=cdna3 |

<a id="on-chip-memory"></a>

## 片上存储

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI308X | Total VGPRs per CU | Value = 512 × 4 SIMD = 2048 32-bit VGPRs | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| MI308X | Max VGPRs per Wave | Value = 512 | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| MI308X | LDS per CU | Value = 64 KB | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| MI308X | L2 Cache | Value = 16 MB (4 MB per XCD) | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| MI308X | L3 Cache (Infinity Cache) | Value = 128 MB | AMD Instinct MI308X (gfx942 / CDNA3) / Compute Units |
| CDNA3 / gfx942 | VGPR | SIMD / Value = 512 (arch) | CDNA3 Architecture Key Parameters (gfx942) / Execution Units，Register spill threshold |
| CDNA3 / gfx942 | L2 Cache (TCC) | Size = 16 MB (total) | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，4 MB per XCD |
| CDNA3 / gfx942 | L3 (Infinity Cache) | Size = 128 MB，Bandwidth/Latency = Medium Bandwidth/Latency | CDNA3 Architecture Key Parameters (gfx942) / Memory Hierarchy，Shared across XCDs |
| CDNA3 / gfx942 | LDS Size per CU | Value = 64 KB | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications |
| CDNA3 / gfx942 | LDS Banks | Value = 32 | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications |
| CDNA3 / gfx942 | LDS Bank Width | Value = 4 bytes | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications |
| CDNA3 / gfx942 | LDS Read Bandwidth | Value = 128 bytes/clock | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications |
| CDNA3 / gfx942 | LDS Write Bandwidth | Value = 64 bytes/clock | CDNA3 Architecture Key Parameters (gfx942) / LDS Specifications |
| MI308X | LDS | CU / MI308X = 64 KB | MI308X vs MI300X Quick Comparison |
| MI308X | LDS/CU | CDNA3 MI308X (gfx942) = 64 KB | Architecture Parameter Comparison Table |
| MI308X | LDS Bank Count | CDNA3 MI308X (gfx942) = 32 | Architecture Parameter Comparison Table |
| MI308X | LDS Read Bandwidth | CDNA3 MI308X (gfx942) = 128 bytes/clock | Architecture Parameter Comparison Table |
| MI308X | L1 Vector Cache | CDNA3 MI308X (gfx942) = 32 KB | Architecture Parameter Comparison Table |
| MI308X | L2 Cache | CDNA3 MI308X (gfx942) = 16 MB (4/XCD) | Architecture Parameter Comparison Table |
| MI308X | L3 Cache | CDNA3 MI308X (gfx942) = 128 MB | Architecture Parameter Comparison Table |
| MI308X | VGPR File | CDNA3 MI308X (gfx942) = 512 KB | Architecture Parameter Comparison Table |
| MI308X | SGPR File | CDNA3 MI308X (gfx942) = 12.5 KB | Architecture Parameter Comparison Table |

<a id="roofline"></a>

## 运算强度与屋顶线

MI308X 的 206 BF16、412 FP8 是软件参考 TFLOP/s，5.3 TB/s 是带宽。 原技术表的备注未提供可用于本卡的 2:4 稀疏峰值。

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP16/BF16 | Peak TFLOPS = 206 TFLOPS，Bandwidth = 5.3 TB/s，Ridge Point (FLOPs/Byte) = 206 / 5.3 ≈ 38.9 | Roofline Analysis Aid / Roofline Ridge Points |
| FP8 | Peak TFLOPS = 412 TFLOPS，Bandwidth = 5.3 TB/s，Ridge Point (FLOPs/Byte) = 412 / 5.3 ≈ 77.7 | Roofline Analysis Aid / Roofline Ridge Points |
| FP32 | Peak TFLOPS = 43.0 TFLOPS，Bandwidth = 5.3 TB/s，Ridge Point (FLOPs/Byte) = 43.0 / 5.3 ≈ 8.1 | Roofline Analysis Aid / Roofline Ridge Points |
| BF16 Ridge Point | ~39 | MI308X vs MI300X Quick Comparison |
| BF16 Ridge Point | CDNA3 MI308X (gfx942) = ~39<sup>†</sup> | Architecture Parameter Comparison Table |

软件参考对 MI308X 给出的 80 CU / 4 XCD、206 BF16 matrix TFLOP/s、43.0 FP32 vector TFLOP/s、5.3 TB/s 均为库内建模参考（`206 ÷ 5.3 ≈ 38.9 FLOP/B`），只有在设备、时钟、dtype 与同条件带宽核齐后才可作板级分界。

<a id="specifications"></a>

## 规格与适用边界

- **区分两套软件输入：** 上方历史参考表取 BF16 `206` / FP8 `412` TFLOP/s，下方 [软件 roofline 模型](#roofline-model) 内置 BF16 `232.0` / FP8 `465.0` TFLOP/s；均属软件参考口径，且原技术表未给可用于本卡的 2:4 稀疏峰值。
- **不与同 ISA 型号混用：** [MI300X](E10018-mi300x-hardware-specifications.md) 同属 gfx942 但规模不同；gfx942 的 FP8（FNUZ）与 [MI355X / gfx950](E10020-mi355x-hardware-specifications.md) 的 OCP FP8 编码亦须按具体指令与软件类型区分。

<a id="comparison"></a>

## 跨架构规格对照

**历史规格表**

本表的比较列为 **MI308X vs MI300X Quick Comparison**。

| 参数 | 值与单位 |
| --- | --- |
| XCDs | Ratio = 0.5× |
| CUs | Ratio = 0.26× |
| BF16 Peak TFLOPS | Ratio = 0.16× |
| HBM Bandwidth | Ratio = 1.0× |
| VRAM | Ratio = 0.67× |
| BF16 Ridge Point | Ratio = 0.16× |
| LDS | CU / Ratio = 1.0× |

<a id="numeric-behavior"></a>

## 数值宽度、舍入与编码

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI308X | FP8 Format | CDNA3 MI308X (gfx942) = FNUZ (non-standard) | Architecture Parameter Comparison Table |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI308X | TDP | Value = 500 W | AMD Instinct MI308X (gfx942 / CDNA3) / Memory Specifications |

<a id="roofline-model"></a>

## 软件模型采用的计算与带宽峰值

适用范围：AMD Instinct MI308X (gfx942, CDNA3)（库或项目条件），工具内置 roofline 假设，对应版本、精度和稀疏条件须核。

表中是该软件模型的峰值参数。浮点按 TFLOPS，INT8 按每秒万亿次整数运算（TOPS）。模型未单列稠密与稀疏两种配置。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| fp16 | 232.0 TFLOPS |
| bf16 | 232.0 TFLOPS |
| fp8 | 465.0 TFLOPS |
| int8 | 465.0 TOPS |
| memory_bandwidth_tb_s | 5.3 TB/s |
| num_units | 80 CU |
| unit_type | CU |
| description | AMD Instinct MI308X (gfx942, CDNA3) |

<a id="comparative-precision"></a>

## 怎样读跨代对照中的 MI308X 脚注？

统一 ISA 不能让设备规模、LDS 和峰值互换。 MI308X 栏的约 39 FLOP/B 来自库内估计，横向表中 MI300X、MI355X 与 RDNA4 的值继续沿各自型号。

## 相关实验与规格

[MI308X 的 dispatch、attention 与 CU 计量](../../microbench/amd/mi308x/E21503-dispatch-attention-and-occupancy-measurements.md)
