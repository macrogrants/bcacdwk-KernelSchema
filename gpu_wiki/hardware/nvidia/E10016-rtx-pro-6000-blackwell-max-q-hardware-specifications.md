# E10016 RTX-PRO-6000-Blackwell-Max-Q 的硬件规格与适用条件

RTX PRO 6000 Blackwell Max-Q 的工作站参考给 GDDR7 1.792 TB/s，FP32、BF16、FP8、FP4 约 109.7、438.9、877.9、1755.7 TFLOP/s。时钟、功率与峰值均按 Max-Q 版匹配。

**Max-Q 版的带宽及精度峰值怎样选？**

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

**历史规格表**

本表的比较列为 **RTX-PRO-6000-Blackwell-Max-Q**。

| 参数 | 值与单位 |
| --- | --- |
| GPCs | Value = 12 |
| TPCs | Value = 94 |
| SMs | Value = 188 |
| CUDA Cores | Value = 24,064 |
| Tensor Cores (5th gen) | Value = 752 |
| RT Cores (4th gen) | Value = 188 |
| Texture Units | Value = 752 |
| ROPs | Value = 192 |
| GPU Boost Clock | Value = 2,280 MHz |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP64 (CUDA Core) | Peak TFLOPS / TOPS = 1.71 TFLOPS，With Sparsity = — | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)，Program correctness / compatibility (officially 1/64 of FP32) |
| FP32 (CUDA Core) | Peak TFLOPS / TOPS = 109.7 TFLOPS，With Sparsity = — | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)，General-purpose compute, element-wise, reduction |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| TF32 (Tensor Core) | Peak TFLOPS / TOPS = 219.5 TFLOPS，With Sparsity = 438.9 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)，Training / inference matrix multiply |
| FP16 / BF16 (Tensor Core) | Peak TFLOPS / TOPS = 438.9 TFLOPS，With Sparsity = 877.9 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)，Training / inference |
| INT8 (Tensor Core) | Peak TFLOPS / TOPS = 877.9 TOPS，With Sparsity = 1,755.7 TOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)，Quantized inference |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

本表的比较列为 **RTX-PRO-6000-Blackwell-Max-Q**。

| 参数 | 值与单位 |
| --- | --- |
| VRAM | Value = 96 GB GDDR7 ECC |
| Memory Interface | Value = 512-bit |
| Memory Data Rate | Value = 28 Gbps |
| Memory Bandwidth | Value = 1.792 TB/s |

<a id="on-chip-memory"></a>

## 片上存储

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| L2 Cache | Value = 128 MB | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications |
| Register File per SM | Value = 256 KB | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units |
| L1 Data Cache | Shared Memory per SM / Value = 128 KB physical pool | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Compute Units |

<a id="interconnect"></a>

## 互联与传输方向

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-6000-Blackwell-Max-Q | PCIe | Value = Gen 5 | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications |

<a id="specifications"></a>

## 规格与适用边界

预算仅适用 Max-Q 版，功耗、时钟与峰值按同版运行条件匹配。同代 SM120 其他工作站卡另见 [E10017 RTX PRO 6000 Workstation](E10017-rtx-pro-6000-blackwell-workstation-hardware-specifications.md) 与 [E10015 RTX PRO 5000](E10015-rtx-pro-5000-blackwell-hardware-specifications.md)。

<a id="numeric-behavior"></a>

## 数值宽度、舍入与编码

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP8 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 877.9 TFLOPS，With Sparsity = 1,755.7 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)，Inference / low-precision training |
| FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 1,755.7 TOPS，With Sparsity = 3,511.4 TOPS | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120)，NVFP4 / MXFP4 quantized inference |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-6000-Blackwell-Max-Q | TGP | Value = 300 W | NVIDIA RTX PRO 6000 Blackwell Max-Q Workstation Edition (GB202 / sm_120) / Memory Specifications |
