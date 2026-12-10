# E10005 H100-PCIe 的硬件规格与适用条件

Jarmusch 等所测 GH100 PCIe 配 80 GB HBM2e，资源表每 SM 给出 128 个 FP32、64 个 FP64 单元。选同一板型的 SASS、工作集和时钟再代入性能模型。

**这块 GH100 的 HBM 与每 SM 的 FP32、FP64 资源是多少？**

<a id="identity"></a>

## 型号、设备与板型

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| Architecture | Hopper | GH100 |

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

GH100

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 |
| --- | --- |
| GPU Name | H100 PCIe |
| INT32 per SM | 64 |
| tensor cores | 4th gen |
| Transformer Engine | 1st gen |
| Supported Datatypes | FP8, INT8, FP16, BF16, TF32, FP64 |

<a id="compute"></a>

## 计算吞吐与精度

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| FP32 per SM | 128 | GH100 |
| FP64 per SM | 64 | GH100 |

<a id="hopper-peak-domains"></a>

## PCIe 板的两种 FP64 与 Boost

NVIDIA H100 架构白皮书 V1.04 表 1（第 20 页）、表 3（第 39–40 页）列 H100 PCIe Gen 5：114 SM、7,296 个普通 FP64 核、456 个 Tensor Core。板级 350 W，80 GB HBM2e、5,120 bit、50 MB L2（每卡）；2,039 GB/s 的带宽行仍注 “Not Finalized for H100”。

| 执行路径 | dense TFLOP/s | 结构稀疏有效 TFLOP/s | 原表 Boost（MHz） |
| --- | --- | --- | --- |
| 普通 FP64 | 25.6 | — | 1,755 |
| FP64 Tensor，FP64 累加 | 51.2 | — | 1,755 |
| 普通 FP32 | 51.2 | — | 1,755 |
| TF32 Tensor | 378 | 756 | 1,620 |
| FP16 或 BF16 Tensor，FP32 累加 | 756 | 1,513 | 1,620 |
| FP8 Tensor，FP16 或 FP32 累加 | 1,513 | 3,026 | 1,620 |

114×64×2×1.755≈25.61 TFLOP/s，核对普通 FP64。V1.0 预估普通 FP64 / Tensor FP64 为 24 / 48 TFLOP/s。W4A16 论文 §3.1 记录了该板型的实验，但表 9 将 132 SM、HBM3 写在 H100 PCIe 下。实测形状与厂规分开查。[H100 PCIe 的 12 对 W4A16 输出](../../microbench/nvidia/cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#h100-pcie) · [SXM5 的 FP64 与 Boost](E10006-h100-sxm-hardware-specifications.md#compute)

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| MMA Instructions | mma, wmma, wgmma | GH100 |

<a id="memory"></a>

## 显存、带宽与缓存

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| Global Memory (GB) | 80 (HBM2e) GB | GH100 |

<a id="on-chip-memory"></a>

## 片上存储

适用范围：GH100，Jarmusch 等，GH100

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 |
| --- | --- |
| L0 i-cache | separate partition |
| Register File Size (KB/SM) | 256 KB/SM |
| L1 cache Size (KB/SM) | 256 (unified) KB/SM |
| Shared Memory Size (KB/SM) | 228 (unified) KB/SM |
| L2 Cache (Size MB/SM) | 作者行写 50 (2 partitions)，表头作 MB/SM。NVIDIA 白皮书表 3 给出每卡 50 MB，设备预算取整卡值 |

<a id="specifications"></a>

## 规格与适用边界

Aaron Jarmusch 等的 GH100 PCIe 实例表列每 SM 128 个 FP32、64 个 FP64 执行单元；读带宽或功耗对照时选同文 GH100 一列。上文论文设备表引自 arXiv 2507.10789v2（CC BY 4.0）。

<a id="physical-resource-totals"></a>

## PCIe 的寄存器文件与显存流量用哪个时钟？

NVIDIA H100 架构白皮书 V1.04 表 3 给出 57 TPC、114 SM，每 SM 256 KB 寄存器，全卡 29,184 KB；每 SM 可配 shared 至 228 KB。每 SM 的 128 个 FP32、64 个 INT32 单元分别合计 14,592、7,296 个。每卡 456 个纹理单元。普通 FP16 和 BF16 各 102.4 TFLOP/s，普通 INT32 为 25.6 TOPS；INT8 Tensor 为 1,513 TOPS、满足稀疏条件为 3,026 TOPS。

HBM 接口宽 5,120 bit，DDR 时钟 1,593 MHz，1.593×2×5120/8≈2,039 GB/s。表中该字段保留初步值标记。它和普通 FP64 的 1,755 MHz Boost 描述不同部件。[SXM5 的同表字段](E10006-h100-sxm-hardware-specifications.md#physical-resource-totals)

## 相关实验与规格

[H100 PCIe / RTX 5080 的 FP8 Dense GEMM：按调用时长重算与表 VII 原值](../../microbench/nvidia/rtx-5080/E21403-alu-tensor-power-and-cache-working-sets.md#dense-fp8-gemm) · [H100 PCIe 的 MMA、ALU、功耗与工作集](../../microbench/nvidia/h100-pcie/E21104-mma-alu-power-and-cache-working-sets.md)

实验与规格表据 Aaron Jarmusch 等的论文改编，按设备、精度与计时窗重新编排。[论文与原表](https://arxiv.org/html/2507.10789v2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
