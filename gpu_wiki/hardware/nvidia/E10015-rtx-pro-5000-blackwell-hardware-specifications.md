# E10015 RTX-PRO-5000-Blackwell 的硬件规格与适用条件

RTX PRO 5000 Blackwell 的工作站参考给 GDDR7 1.344 TB/s，FP32、BF16、FP8、FP4 约 65、258、516、1032 TFLOP/s。用稀疏或相邻精度外推的项沿用推导等级。

**工作站资料如何区分容量选项、位宽和各精度峰值？**

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| Repository-实测 D2D memcpy ceiling | Value = 1.032-1.099 TB/s (from existing sm_120 optimization records) | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications |
| Streaming Multiprocessors (SMs) | Value = 110 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| CUDA Cores | Value = 14,080 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| Tensor Cores (5th gen) | Value = 440 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| RT Cores (4th gen) | Value = 110 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| CUDA Cores | SM / Value = 128 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| Tensor Cores | SM / Value = 4 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| RT Cores | SM / Value = 1 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| RT Core Performance | Value = 196 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| Tensor Core Instruction Route | SM120 / SM120a (RTX PRO 5000) = mma.sync / warp-level MMA | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell |
| TMA | SM120 / SM120a (RTX PRO 5000) = Supported | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell |
| cp.async | SM120 / SM120a (RTX PRO 5000) = Supported | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP64 (CUDA Core) | Peak TFLOPS / TOPS = 1.02 TFLOPS，With Sparsity = — | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)，Program correctness / compatibility (derived as 1/64 of official FP32) |
| FP32 (CUDA Core) | Peak TFLOPS / TOPS = 65.0 TFLOPS，With Sparsity = — | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)，General-purpose computation, element-wise, reduction |
| FP32 Single-Precision Performance | Value = 65.0 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| TF32 (Tensor Core) | Peak TFLOPS / TOPS = 129.0 TFLOPS，With Sparsity = 258.0 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)，Training / inference matrix multiply |
| FP16 / BF16 (Tensor Core) | Peak TFLOPS / TOPS = 258.0 TFLOPS，With Sparsity = 516.0 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)，Training / inference |
| INT8 (Tensor Core) | Peak TFLOPS / TOPS = 516.0 TOPS，With Sparsity = 1,032.0 TOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)，Quantized inference |
| FP4 / FP6 | SM120 / SM120a (RTX PRO 5000) = Supported | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell |

<a id="memory"></a>

## 显存、带宽与缓存

工作站参考分别列容量 48 或 72 GB（GDDR7 ECC）、总线宽 512 bit、带宽 1,344 GB/s。512 bit 是这份历史表的列值，原记录没有识别某台现有 OEM 板卡。

**历史规格表**

本表的比较列为 **RTX-PRO-5000-Blackwell**。

| 参数 | 值与单位 |
| --- | --- |
| VRAM | Value = 48 GB or 72 GB GDDR7 ECC |
| Memory Interface | Value = 512-bit |
| Memory Bandwidth | Value = 1.344 TB/s (datasheet: 1,344 GB/s) |

<a id="on-chip-memory"></a>

## 片上存储

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| Register File per SM | Value = 256 KB | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| L1 Data Cache | Shared Memory per SM / Value = 128 KB physical pool | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| Available Dynamic Shared Memory Limit | Value = 99 KB / block (from existing sm_120 kernel design and measurement records) | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Compute Units |
| TMEM | SM120 / SM120a (RTX PRO 5000) = Not supported | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell |

<a id="interconnect"></a>

## 互联与传输方向

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-5000-Blackwell | PCIe | Value = Gen 5.0 x16 | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications |

<a id="roofline"></a>

## 运算强度与屋顶线

**历史规格表**

本表的比较列为 **RTX-PRO-5000-Blackwell**。

| 参数 | 值与单位 |
| --- | --- |
| RTX PRO 5000 | Precision = FP16/BF16 Tensor，Ridge Point (FLOPs/Byte) = 258.0 / 1.344 ≈ 192 |
| RTX PRO 5000 | Precision = FP8 Tensor，Ridge Point (FLOPs/Byte) = 516.0 / 1.344 ≈ 384 |
| RTX PRO 5000 | Precision = FP4 Tensor，Ridge Point (FLOPs/Byte) = 1032.0 / 1.344 ≈ 768 |
| RTX PRO 5000 | Precision = FP32 CUDA，Ridge Point (FLOPs/Byte) = 65.0 / 1.344 ≈ 48 |

<a id="specifications"></a>

## 规格与适用边界

本页采用 RTX PRO 5000 Blackwell 原列（FP32/BF16/FP8/FP4 参考为 65/258/516/1,032 TFLOP/s，GDDR7 带宽 1.344 TB/s；由稀疏或更窄类型折算的数字保留推导身份）。同代 SM120 工作站卡不共用 SKU 峰值，也不可把 SM100 的 TMEM/UMMA 套用到 SM120：

- [E10016 RTX PRO 6000 Max-Q](E10016-rtx-pro-6000-blackwell-max-q-hardware-specifications.md)：109.7 / 438.9 / 877.9 / 1,755.7 TFLOP/s，1.792 TB/s；
- [E10017 RTX PRO 6000 Workstation](E10017-rtx-pro-6000-blackwell-workstation-hardware-specifications.md)：126.0 / 503.8 / 1,007.6 / 2,015.2 TFLOP/s，1.792 TB/s。

<a id="numeric-behavior"></a>

## 数值宽度、舍入与编码

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP8 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 516.0 TFLOPS，With Sparsity = 1,032.0 TFLOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)，Inference / low-precision training |
| FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 1,032.0 TOPS，With Sparsity = 2,064.0 TOPS | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a)，NVFP4 / MXFP4 quantized inference |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-5000-Blackwell | TGP | Value = 300 W | NVIDIA RTX PRO 5000 Blackwell (GB202 / sm_120a) / Memory Specifications |
