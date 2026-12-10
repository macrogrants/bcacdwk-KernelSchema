# E10013 RTX-5080 的硬件规格与适用条件

Jarmusch 等所测 RTX 5080 是 GB203、16 GB GDDR7。作者把 FP32/INT32 记作统一执行单元，每 SM 另有两个 FP64 单元。采用功耗和缓存结果时，按该消费板的具体输入读取。

**GB203 上有哪些执行单元和显存可用于解释微测？**

<a id="identity"></a>

## 型号、设备与板型

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| Architecture | Blackwell | GB203 |

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

GB203

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 |
| --- | --- |
| GPU Name | RTX GeForce 5080 |
| INT32 per SM | Unified INT32/FP32 Unit |
| tensor cores | 5th gen (supports FP4 and FP6) |
| Transformer Engine | 2nd gen |
| Supported Datatypes | FP4, FP6, FP8, INT8, FP16, BF16, TF32, FP64 |

<a id="compute"></a>

## 计算吞吐与精度

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| FP32 per SM | Unified INT32/FP32 Unit | GB203 |
| FP64 per SM | 2 | GB203 |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| MMA Instructions | mma, wmma, tcgen05 | GB203 |

<a id="memory"></a>

## 显存、带宽与缓存

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| Global Memory (GB) | 16 (GDDR7) GB | GB203 |

<a id="on-chip-memory"></a>

## 片上存储

**阅读论文表的两个边界（保留原标签，不自行补值）：**
- **L2 表头与分区：** Jarmusch 等表 II 将 GH100（50，两分区）与 GB203（65，一分区）并列为独立列，原表头印作 `MB/SM`，但正文按设备级容量讨论（两条指针链在 >55 MB、>71 MB 各得约 658.7、876.7 cycles），不可直接再乘 SM 数。L0 i-cache 与寄存器亦分列。
- **表内与正文冲突：** 同文表 IV 将 GB203 列为支持 `tcgen05`，但图注又称 `sm_120a` 尚不支持。另有独立 B200 论文的表 VI 将 FP4/FP6 的 C/D 写作 FP16、正文 §VI.B 写 `.f32` 输出与 FP32 accumulation（见 [E10002 数值编码](E10002-b200-hardware-specifications.md#numeric-behavior)）。两文各自冲突保留署名，不互推结论；正式数值精度须核同一构建的 descriptor、SASS 与实际输出。

适用范围：GB203，Jarmusch 等，GB203

**论文设备表或支持矩阵**

| 属性或实验项 | 值与单位 |
| --- | --- |
| L0 i-cache | unified |
| Register File Size (KB/SM) | 256 KB/SM |
| L1 cache Size (KB/SM) | 128 (unified) KB/SM |
| Shared Memory Size (KB/SM) | (unified) KB/SM（GB203，该格仅写 unified，容量未列） |
| L2 Cache (Size MB/SM) | 65 (1 partition) MB/SM（GB203，作者表头作 MB/SM，数字的归一分母未另证） |

<a id="specifications"></a>

## 规格与适用边界

Aaron Jarmusch 等将 RTX GeForce 5080 标为 GB203，将 FP32 与 INT32 记作统一单元，另列每 SM 两个 FP64 执行单元。上文论文设备表引自 arXiv 2507.10789v2（CC BY 4.0）。

## 相关实验与规格

[H100 PCIe / RTX 5080 的 FP8 Dense GEMM：按调用时长重算与表 VII 原值](../../microbench/nvidia/rtx-5080/E21403-alu-tensor-power-and-cache-working-sets.md#dense-fp8-gemm)。

[RTX 5080 的 ALU、精度功耗与缓存工作集](../../microbench/nvidia/rtx-5080/E21403-alu-tensor-power-and-cache-working-sets.md)

实验与规格表据 Aaron Jarmusch 等的论文改编，按设备、精度与计时窗重新编排。[论文与原表](https://arxiv.org/html/2507.10789v2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
