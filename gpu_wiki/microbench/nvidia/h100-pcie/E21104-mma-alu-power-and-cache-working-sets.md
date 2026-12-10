# E21104 H100 PCIe 的 MMA、ALU、功耗与工作集

GH100 PCIe 在 Jarmusch 等的指针链实验中，工作集大于 55 MB 时约 658.7 cycles。矩阵完成、ALU 混发和 NVML 功耗各有独立输入；功耗按 W，指令表按实际定义的 cycles 与 ILP。

**在同一篇论文的 H100 PCIe 实验中如何按精度和协议读取结果？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

本页整理自 Aaron Jarmusch 等的论文 `2507.10789v2`，对象为 **H100 PCIe（GH100，80 GB HBM2e）**。MMA 完成周期、混合 ALU 链、NVML 功耗与各层指针链/持续读写带宽分属独立实验与分母，阅读时须保留各自的 ILP、工作集和单位。

<a id="measurement-protocol"></a>

## H100-PCIe · 指令与计时

若比较 GH100 与 GB203 的整次矩阵调用，请按形状查阅[FP8 Dense GEMM 表 VII 与 RTX 5080 图注的单位冲突](../rtx-5080/E21403-alu-tensor-power-and-cache-working-sets.md#dense-fp8-gemm)。

| 对象或问题 | 数值 | 条件与来源 |
| --- | --- | --- |
| MMA completion | 1.65625 cycles | H100 PCIe / GH100 · ILP=1，1 warp · 图 5，作者报告的 completion cycles/instruction |

<a id="mixed-alu-chains"></a>

## 混合 INT32 mad 与 FP32 fma 的 true / completion 周期

据 `2507.10789v2` 表 III（GH100），比较 INT32 `mad`、FP32 `fma`、两者混合流及独立的 FP64。每组报告串行依赖链的 `true latency` 与可重叠独立指令的 `completion latency`（单位均为 cycles/instruction；第 IV 节开头定义两类周期，第 IV.A 节说明 `clock64` 开销）。每种负载执行 1024 次取均值（论文对 GB203 排除了偏高的首轮；GB203 名称见设备表 I），且未给出 Mixed 1/2 的精确指令顺序与比例。

| 指令流 | true latency (cycles/inst) | completion latency (cycles/inst) |
| --- | ---: | ---: |
| Pure INT32 | 4 | 16.69 |
| Pure FP32 | 4 | 7.86 |
| Mixed 1 | 31.62 | 16 |
| Mixed 2 | 43.54 | 20 |
| Pure FP64 | 8.04 | 13 |

<a id="power-by-dtype"></a>

## 各低精度格式的负载功耗

据 `2507.10789v2` §V.C / 表 VI（H100 PCIe / GH100，Hopper 栏）：

| 数据格式 | H100 PCIe / GH100 功耗 |
| --- | --- |
| FP4 e2m1 | n/a |
| FP6 e2m3 | n/a |
| FP6 e3m2 | n/a |
| FP8 e4m3 | 55.823 W |
| FP8 e5m2 | 55.786 W |

<a id="working-set-protocol"></a>

## H100-PCIe · 访存工况

以下均为 H100 PCIe / GH100 在 `2507.10789v2` 中的指针链依赖时延与持续读写观测：

| 访存项目 | 数值 | 条件与来源 |
| --- | --- | --- |
| L1 pointer chase | 30–40 cycles | Fig.6 的 L1 区段（依赖/完成时延） |
| L2 pointer chase | 273 cycles | 常规命中约数（依赖/完成时延） |
| L2 pointer chase | 508 cycles | 31–45 MB 区间约数（依赖/完成时延） |
| global pointer chase | 658.7 cycles | Fig.6，工作集大于 55 MB（依赖/完成时延） |
| sustained read | 15.8 TB/s | Fig.10，持续传输，流量层级未单列 |
| sustained write | 2.2 TB/s | Fig.10，持续传输 |

## 相关实验与规格

[H100-PCIe 的硬件规格与适用条件](../../../hardware/nvidia/E10005-h100-pcie-hardware-specifications.md)

实验与规格表据 Aaron Jarmusch 等的论文改编，按设备、精度与计时窗重新编排。[论文与原表](https://arxiv.org/html/2507.10789v2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
