# E10008 H20 的硬件规格与适用条件

H20 的参考配置给 78 SM、约 39.6 FP32 TFLOP/s、148 BF16 Tensor TFLOP/s。用该配置约 4 TB/s 的带宽，BF16 脊点约 37 FLOP/B；这些值来自该版选型资料。

**这组 H20 配置的 BF16 计算与带宽在哪个强度交界？**

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

**历史规格表**

本表的比较列为 **H20**。

| 参数 | 值与单位 |
| --- | --- |
| Streaming Multiprocessors (SMs) | Value = 78 |
| CUDA Cores | Value = 9,984 |
| Tensor Cores (4th gen) | Value = 312 |
| Registers per SM | Value = 65,536 × 32-bit |
| Max Registers per Thread | Value = 255 |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H20 | FP32 (CUDA Core) | Peak TFLOPS = ~39.6 TFLOPS | NVIDIA H20 (sm_90, Hopper)，78 SMs |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP16 / BF16 (Tensor Core) | Peak TFLOPS = ~148 TFLOPS | NVIDIA H20 (sm_90, Hopper)，78 SMs |
| FP8 (Tensor Core) | Peak TFLOPS = ~296 TFLOPS | NVIDIA H20 (sm_90, Hopper)，78 SMs |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| VRAM | Value = 96 GB HBM3 | NVIDIA H20 (sm_90, Hopper) / Memory Specifications |
| Memory Bandwidth | Value = 4.0 TB/s | NVIDIA H20 (sm_90, Hopper) / Memory Specifications |

<a id="on-chip-memory"></a>

## 片上存储

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H20 | Shared Memory per SM | Value = Up to 228 KB (configurable) | NVIDIA H20 (sm_90, Hopper) / Compute Units |

<a id="roofline"></a>

## 运算强度与屋顶线

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| H20 | Precision = FP16/BF16，Ridge Point (FLOPs/Byte) = 148.0 / 4.0 ≈ 37 | Roofline Analysis Aid / Identify Bottleneck |
| H20 | Precision = FP8，Ridge Point (FLOPs/Byte) = 296.0 / 4.0 ≈ 74 | Roofline Analysis Aid / Identify Bottleneck |

<a id="specifications"></a>

## 规格与适用边界

下列信息来自固定的选型或历史卡档，保留 H20 对应的原列、软件修订和带宽口径。

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H20 | TDP | Value = 400 W | NVIDIA H20 (sm_90, Hopper) / Memory Specifications |

<a id="roofline-model"></a>

## 软件模型采用的计算与带宽峰值

适用范围：NVIDIA H20 (sm_90, Hopper)（库或项目条件），工具内置 roofline 假设，对应版本、精度和稀疏条件须核。

表中是该软件模型的峰值参数。浮点按 TFLOPS，INT8 按每秒万亿次整数运算（TOPS）。模型未单列稠密与稀疏两种配置。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| fp16 | 148.0 TFLOPS |
| bf16 | 148.0 TFLOPS |
| fp8 | 296.0 TFLOPS |
| int8 | 296.0 TOPS |
| fp32_cuda | 39.6 TFLOPS |
| memory_bandwidth_tb_s | 4.0 TB/s |
| num_units | 78 SM |
| unit_type | SM |
| description | NVIDIA H20 (sm_90, Hopper) |

[H20 的 FFPA self、decode 前后向](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h20)
