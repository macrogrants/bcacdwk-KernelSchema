# E10020 MI355X 的硬件规格与适用条件

MI355X（gfx950、CDNA4）的 LDS 资源表给 160 KB 与 64 banks，历史对照的 CDNA3 为 64 KB 与 32 banks。该表的 dense BF16 脊点约 312.5 FLOP/B。LDS bank 与指令宽度共同决定具体访问的冲突。

**gfx950 的 LDS 容量与 bank 数怎样和 CDNA3 对照？**

<a id="identity"></a>

## 型号、设备与板型

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| Architecture | Value = CDNA4 | MI355X (gfx950 / CDNA4) |
| Release | Value = June 2025 | MI355X (gfx950 / CDNA4) |
| LLVM Target | CDNA4 MI355X (gfx950) = gfx950 | Architecture Parameter Comparison Table |

**架构说明与指令支持范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 |
| --- | --- | --- |
| `mi355x` | amd / cdna4 / mi355x | 采用 AMD 的 gfx 目标命名 |

<a id="execution-limits"></a>

## 每 CU 与工作组的资源预算

设备、方法及输入：gfx950 / CDNA4 · 架构教程的原声称，依 bank 冲突、地址、读写方向和 wave 情况解释，未展示相应独立测量。 架构分析/待核测法，不能作指令延迟实测。

**实验设置与作者报告**

| 对象或问题 | 数值或结论 |
| --- | --- |
| conflict-free theoretical peak | 256 bytes/cycle |
| 64-thread wavefront read dispatch | 4 cycles |
| integer atomic units | 32 units |

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| CU Count | Value = 256 (8 XCD × 32 CU/XCD) | MI355X (gfx950 / CDNA4) |
| Stream Processors | Value = 16,384 (64 per CU) | MI355X (gfx950 / CDNA4) |
| Matrix Cores | Value = 1,024 (4 per CU) | MI355X (gfx950 / CDNA4) |
| Peak Frequency | Value = 2.4 GHz | MI355X (gfx950 / CDNA4) |
| Peak Compute (MXFP8) | Value = 5 PFLOPS | MI355X (gfx950 / CDNA4) |
| Peak Compute (MXFP6) | Value = 10.1 PFLOPS | MI355X (gfx950 / CDNA4) |
| Peak Compute (MXFP4) | Value = 10.1 PFLOPS | MI355X (gfx950 / CDNA4) |
| Warp Size | Value = 64 threads | MI355X (gfx950 / CDNA4) |
| Matrix Instruction | Value = MFMA scaled (v_mfma_scale_bf16, FP4/FP6 support) | MI355X (gfx950 / CDNA4) |
| Async Copy | Value = ✅ buffer_load_to_shared (DMA global→shared) | MI355X (gfx950 / CDNA4) |
| In-thread Transpose | Value = ❌ Disabled (compiler limitation for gfx950) | MI355X (gfx950 / CDNA4) |
| kpack | Value = Fixed at 1 | MI355X (gfx950 / CDNA4) |
| Structured Sparsity | Value = 2:4 | MI355X (gfx950 / CDNA4) |
| Compute Units | CDNA4 MI355X (gfx950) = 256 (32/XCD, 8 XCD) | Architecture Parameter Comparison Table |
| Wavefront Size | CDNA4 MI355X (gfx950) = 64 | Architecture Parameter Comparison Table |
| Async DMA | CDNA4 MI355X (gfx950) = Yes | Architecture Parameter Comparison Table |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| summary | AMD GPU Hardware Compute Specification Table (CDNA4) | mi355x，arch=cdna4 |
| fp8 dense | 5000 TFLOPS | mi355x，arch=cdna4，dtype=fp8，历史架构表的分类，具体执行路径以对应指令为准 |
| fp6 dense | 10100.0 TFLOPS | mi355x，arch=cdna4，dtype=fp6，历史架构表的分类，具体执行路径以对应指令为准 |
| MXFP4 | 10.1 PFLOPS | CDNA4 规格表以浮点运算计；同一历史软件条目写成 10100.0 TOPS，量纲标签不一致。 |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. | mi355x，arch=cdna4 |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| Peak Compute (FP32) | Value = 157.3 TFLOPS | MI355X (gfx950 / CDNA4) |
| Peak Compute (FP64) | Value = 78.6 TFLOPS | MI355X (gfx950 / CDNA4) |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| fp32 dense | 157.3 TFLOPS | mi355x，arch=cdna4，dtype=fp32，历史架构表的分类，具体执行路径以对应指令为准 |
| fp64 dense | 78.6 TFLOPS | mi355x，arch=cdna4，dtype=fp64，历史架构表的分类，具体执行路径以对应指令为准 |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| Peak Compute (BF16/FP16 Matrix) | Value = 2.5 PFLOPS dense，5 PFLOPS with structured sparsity | MI355X (gfx950 / CDNA4) |
| Peak Compute (OCP FP8 Matrix) | Value = 5 PFLOPS dense，10.1 PFLOPS with structured sparsity | MI355X (gfx950 / CDNA4) |
| Peak Compute (INT8 Matrix) | Value = 5 POPS dense，10.1 POPS with structured sparsity | MI355X (gfx950 / CDNA4) |
| Peak Compute (FP16 non-Matrix) | Value = 157.3 TFLOPS | MI355X (gfx950 / CDNA4) |
| MFMA Max K | CDNA4 MI355X (gfx950) = 128 (FP8) | Architecture Parameter Comparison Table |
| BF16 vs FP16 Performance | CDNA4 MI355X (gfx950) = BF16 is faster | Architecture Parameter Comparison Table |

mi355x，arch=cdna4

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| bf16 dense | 2500.0 TFLOPS | dtype=bf16，历史架构表的矩阵分类 |
| bf16 sparse_2to4 | 5000 TFLOPS | dtype=bf16，历史架构表的矩阵分类 |
| fp8 dense | 5000 TFLOPS | dtype=fp8，历史架构表的矩阵分类 |
| fp8 sparse_2to4 | 10100.0 TFLOPS | dtype=fp8，历史架构表的矩阵分类 |
| int8 dense | 5000 TOPS | dtype=int8，历史架构表的矩阵分类 |
| int8 sparse_2to4 | 10100.0 TOPS | dtype=int8，历史架构表的矩阵分类 |
| FP16，非矩阵路径 | 157.3 TFLOPS | 同一规格表将它标为 FP16 non-Matrix。BF16/FP16 Matrix 的 dense 峰值另为 2.5 PFLOPS。 |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| HBM Capacity | Value = 288 GB HBM3e | MI355X (gfx950 / CDNA4) |
| HBM Bandwidth | Value = 8 TB/s | MI355X (gfx950 / CDNA4) |
| VRAM | CDNA4 MI355X (gfx950) = 288 GB HBM3e | Architecture Parameter Comparison Table |

<a id="on-chip-memory"></a>

## 片上存储

设备、方法及输入：gfx950 / CDNA4 · 架构教程的原声称，依 bank 冲突、地址、读写方向和 wave 情况解释，未展示相应独立测量。 架构分析/待核测法，不能作指令延迟实测。

**实验设置与作者报告**

| 对象或问题 | 数值或结论 |
| --- | --- |
| LDS capacity | 160 KB/CU |
| banks | 64 banks |
| bank width | 4 B |
| bank depth | 640 DWords/bank |
| bank index | (addr / 4) % 64 index |
| LDS operation range | ~2–64 cycles |
| LDS allocation granularity & alignment | 1280 B |
| concurrent LDS operations | 32 operations |
| max LDS/workgroup | 160 KB |

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| LDS Capacity/CU | Value = 160 KB | MI355X (gfx950 / CDNA4) |
| LDS/CU | CDNA4 MI355X (gfx950) = 160 KB | Architecture Parameter Comparison Table |
| LDS Bank Count | CDNA4 MI355X (gfx950) = 64 | Architecture Parameter Comparison Table |
| LDS Read Bandwidth | CDNA4 MI355X (gfx950) = 256 bytes/clock | Architecture Parameter Comparison Table |
| L1 Vector Cache | CDNA4 MI355X (gfx950) = 32 KB | Architecture Parameter Comparison Table |
| L2 Cache | CDNA4 MI355X (gfx950) = 32 MB (4/XCD) | Architecture Parameter Comparison Table |
| L3 Cache | CDNA4 MI355X (gfx950) = 256 MB | Architecture Parameter Comparison Table |
| VGPR File | CDNA4 MI355X (gfx950) = 512 KB | Architecture Parameter Comparison Table |
| SGPR File | CDNA4 MI355X (gfx950) = 12.5 KB | Architecture Parameter Comparison Table |

<a id="roofline"></a>

## 运算强度与屋顶线

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| Ridge Point (BF16) | Value = ~312.5 FLOPs/Byte dense，~625 with structured sparsity FLOPs, Byte | MI355X (gfx950 / CDNA4) |
| MI355X | BF16/FP16 Dense Matrix = 312.5，BF16/FP16 Sparse Matrix = 625，FP8 Dense Matrix = 625，FP32 = 19.7 | Ridge Points Calculation |
| BF16 Ridge Point | CDNA4 MI355X (gfx950) = ~312.5 dense / ~625 sparse | Architecture Parameter Comparison Table |

<a id="specifications"></a>

## 规格与适用边界

在 CDNA4 上选 MFMA 时，要分别核输入/累加精度、CU 数和本卡显存带宽。 对照表保留作者为 MI355X 指定的列。

<a id="lds-bank-groups"></a>

## LDS bank 与每次读取的布局

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| LDS | gfx950 的相应 LDS→VGPR 转置式读可用于 MFMA，元素格式与对齐受具体指令限制。 | CDNA,CDNA4（库或项目条件），CDNA,CDNA4 |

对 16 B 对齐的 `ds_read_b128`，lane 0 和 12 在同一服务相，lane 0 和 4 在不同相。两个地址纵使映到相同 bank，也要按具体指令的相分组来判断。[MI355X 四相及字节 0/256 的反例](../../microbench/amd/mi355x/E21504-lds-swizzle-and-attention-dispatch.md#ds-read-b128-phases)

<a id="numeric-behavior"></a>

## 数值宽度、舍入与编码

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| combined arch_vgpr + accum_vgpr occupancy budget | 512 entries | gfx950 / CDNA4 · 架构教程的原声称，依 bank 冲突、地址、读写方向和 wave 情况解释，未展示相应独立测量。 架构分析/待核测法，不能作指令延迟实测 |

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| Supported Formats | Value = FP64, FP32, FP16, BF16, FP8 (E4M3/E5M2), FP6, FP4 (E2M1) | MI355X (gfx950 / CDNA4) |
| FP8 Format | CDNA4 MI355X (gfx950) = OCP (standard) | Architecture Parameter Comparison Table |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| MI355X | Power Consumption | Value = 1400W max | MI355X (gfx950 / CDNA4) |

<a id="roofline-model"></a>

## 软件模型采用的计算与带宽峰值

适用范围：AMD Instinct MI355X (gfx950, CDNA4, HBM3e)（库或项目条件），工具内置 roofline 假设，对应版本、精度和稀疏条件须核。

表中是该软件模型的峰值参数。浮点按 TFLOPS，INT8 按每秒万亿次整数运算（TOPS）。模型未单列稠密与稀疏两种配置。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| fp64 | 78.6 TFLOPS |
| fp32 | 157.3 TFLOPS |
| fp16 | 5033.2 TFLOPS |
| bf16 | 5033.2 TFLOPS |
| fp8 | 10066.4 TFLOPS |
| int8 | 10066.4 TOPS |
| fp6 | 20132.6 TFLOPS |
| fp4 | 20132.6 TFLOPS |
| memory_bandwidth_tb_s | 8.0 TB/s |
| num_units | 256 CU |
| unit_type | CU |
| description | AMD Instinct MI355X (gfx950, CDNA4, HBM3e) |

<a id="software-device-assumptions"></a>

## 库使用的容量与编译目标

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| LDS | 64KB，160KB | gfx942,gfx950（库或项目条件），gfx942,gfx950 |
| LDS | gfx942 (CDNA3)=64 KB，gfx950 (CDNA4)=160 KB | LDS Architecture on CDNA4 (gfx950) / Key Differences from gfx942（库或项目条件），LDS Architecture on CDNA4 (gfx950) / Key Differences from gfx942 |
| MFMA | gfx950 (CDNA4)=`DS_READ_B64_TR_B16/B8/B4`, `DS_READ_B96_TR_B6` B | LDS Architecture on CDNA4 (gfx950) / Key Differences from gfx942（库或项目条件），LDS Architecture on CDNA4 (gfx950) / Key Differences from gfx942 |
| LDS | 64 KB，160 KB | gfx942,gfx950（库或项目条件），gfx942,gfx950 |
| LDS | Padding=gfx942: 64 KB, gfx950: 160 KB | gfx942,gfx950（库或项目条件），gfx942,gfx950 |
| LDS | 160 KB | gfx950（库或项目条件），gfx950 |
| OPUS 的 gfx950 准入 | 这版 OPUS 使用 gfx950 的 MFMA-32x32x16、`ds_read_b64_tr` 和 160 KiB LDS 预算，文档将该路径限定在 gfx950（MI350 系列）。 | 固定项目实现条件，具体对象的 LDS/WG 另按其资源记录。 |
| LDS | 160 KiB | gfx950（库或项目条件），gfx950 |

<a id="compiler-target"></a>

## 哪些 gfx950 条件属于硬件，哪些属于编译器？

LDS 容量与 bank 数按该卡硬件资源表核对：CDNA4 为 160 KB / 64 banks，对照 CDNA3（[E10018 MI300X](E10018-mi300x-hardware-specifications.md)）为 64 KB / 32 banks；峰值 dense 与稀疏各随条件，dense BF16 脊点约 312.5 FLOP/B。`in-thread transpose` 禁用与 `kpack=1` 属于历史 Triton/Gluon lowering 限制，`DotOperandLayout` 与 `gl.amd.cdna4.mfma` 示例属于该前端，不能据此断言芯片硬件本身缺乏转置能力。

[同卡 HCA decode 的 4 / 8 wave 计时](../../microbench/amd/mi355x/E21504-lds-swizzle-and-attention-dispatch.md#hca-compression-decode)

## 相关实验与规格

[MI355X 的 LDS swizzle 与 attention 采集](../../microbench/amd/mi355x/E21504-lds-swizzle-and-attention-dispatch.md)
