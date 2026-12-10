# E21403 RTX 5080 的 ALU、精度功耗与缓存工作集

RTX 5080/GB203 的精度功耗实验中，五个输入格为 16.753、39.383、46.723、46.661、46.806 W。FP4 的约 16.75 W 是功耗；指针链工作集大于 71 MB 的约 876.7 cycles 是独立时延观测。

**SM120 上的混合 ALU 和矩阵精度与缓存测法各有哪些条件？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

本页整理自 Aaron Jarmusch 等的论文 `2507.10789v2`，主设备为 **RTX 5080（GB203 / SM120）**，部分章节保留同论文的 **H100 PCIe（GH100）** 对照。指令完成周期、混合 ALU 链、FP8 Dense GEMM、NVML 功耗与缓存指针链各自使用独立测窗与分母。

<a id="measurement-protocol"></a>

## RTX-5080 · 指令与计时

| 对象或问题 | 数值或协议 | 设备、方法与来源 |
| --- | --- | --- |
| FP64 dependent instructions ×2（§IV-C） | 37.5 cycles | RTX 5080 / GB203 · 仅执行两条相依 FP64 指令的片段，与表 III 的 1024 条链分开 |
| MMA completion（图 5） | 1.21094 cycles | RTX 5080 / GB203 · ILP=1，1 warp，作者报告的 completion cycles/instruction（同图 H100 PCIe 为 1.65625 cycles；6 ILP、32 warp 吞吐另计） |
| Dense GEMM 协议（§VII-A） | 32 MB workspace、每形状 100 次均值、功耗用 `nvidia-smi` | RTX 5080 / H100 PCIe（逐卡结果见下节） |

<a id="dense-fp8-gemm"></a>

## cuBLASLt 的 FP8 Dense GEMM：图 11 时长与表 VII 吞吐

8192³ 的 RTX 5080 耗时 **4.710 ms**，这个点只写在图 11 图注。按论文公式，`2 × 8192³ / (0.004710 s × 10¹²) = 233.44 TFLOP/s`。表 VII 却印 **0.233 TFLOP/s**，相差约 1000 倍。其他形状缺同样精度的图注时长，以下保留表 VII 原印数和单位。

| M × N × K | H100 PCIe / GH100（原表 TFLOP/s） | RTX 5080 / GB203（原表 TFLOP/s） |
| --- | ---: | ---: |
| 8192 × 8192 × 8192 | 0.887 | 0.233 |
| 2048 × 2048 × 2048 | 0.554 | 0.191 |
| 2048 × 2048 × 4096 | 0.674 | 0.192 |
| 2048 × 4096 × 8192 | 0.759 | 0.217 |
| 1024 × 1024 × 1024 | 0.239 | 0.134 |

这里 D-GEMM 表示 Dense GEMM。cuBLASLt 计算 D=AᵀB+C，A/B 为 FP8 E4M3，C 为 BF16，D 存 FP8，workspace 32 MB，各形状计 100 次均值。以上是整次矩阵运算；单 warp 的 MMA 完成周期有各自的操作数与窗口。[图 11、表 VII 与算式](https://arxiv.org/html/2507.10789v2#S7.SS1)

<a id="mixed-alu-chains"></a>

## 混合 INT32 mad 与 FP32 fma 的 true / completion 周期

据 `2507.10789v2` 表 III（RTX 5080 / GB203），比较 INT32 `mad`、FP32 `fma`、两者混合流及独立的 FP64。每组报告串行依赖链的 `true latency` 与可重叠独立指令的 `completion latency`（单位均为 cycles/instruction；第 IV 节开头定义两类周期，第 IV.A 节说明 `clock64` 开销）。每种负载执行 1024 次取均值，GB203 偏高的首轮被作者排除（GB203 名称见设备表 I）；论文未给出 Mixed 1/2 的精确指令顺序与比例。

| 指令流 | true latency (cycles/inst) | completion latency (cycles/inst) |
| --- | ---: | ---: |
| Pure INT32 | 4 | 16.97 |
| Pure FP32 | 4 | 7.97 |
| Mixed 1 | 15.96 | 14 |
| Mixed 2 | 26.28 | 18 |
| Pure FP64 | 63.57 | 11 |

<a id="low-precision-matrix-operands"></a>

## 低精度矩阵指令与格式对照

据 `2507.10789v2`（RTX 5080 / H100 PCIe 逐行对照）：

| Format | D-Types | PTX Instruction |
| --- | --- | --- |
| `e2m1` | FP4 | `.m16n8k32.row.col.f32.e2m1.e2m1.f32` |
| `e3m2` | FP6 | `.m16n8k32.row.col.f32.e3m2.e3m2.f32` |
| `e2m3` | FP6 | `.m16n8k32.row.col.f32.e2m3.e2m3.f32` |
| `e4m3` | FP8 | `.m16n8k32.row.col.f32.e4m3.e4m3.f32` |
| `e5m2` | FP8 | `.m16n8k32.row.col.f32.e5m2.e5m2.f32` |

<a id="power-by-dtype"></a>

## 各低精度格式的负载功耗

Jarmusch 等表 VI 的两列为功耗（单位 W）：§V.C 正文将 GB203 的 FP4 16.753 释为约 16.75 W，FP6/FP8 释为约 39/46 W，同表 GH100 的两个 FP8 格为 55.823 与 55.786 W（约 55 W）。下表列出 RTX 5080 / GB203（Blackwell 栏）五项读数：

| 数据格式 | RTX 5080 / GB203 功耗 |
| --- | ---: |
| FP4 e2m1 | 16.753 W |
| FP6 e2m3 | 39.383 W |
| FP6 e3m2 | 46.723 W |
| FP8 e4m3 | 46.661 W |
| FP8 e5m2 | 46.806 W |

<a id="working-set-protocol"></a>

## RTX-5080 · 访存工况

据 `2507.10789v2` §VI（作者在 §VI-A 用 128/256 KB 与 30/60 MB 量级标识三个工作集区间）：

| 访存项目或层级 | RTX 5080 / GB203 | 同论文 H100 PCIe / GH100 对照与说明 |
| --- | --- | --- |
| 合并 L1/SMEM（§VI-B） | 128 KB/SM（动态申请约 99 KB/SM，静态默认 48 KB/SM） | 256 KB/SM（动态申请约 227 KB/SM，静态默认 48 KB/SM） |
| L1 pointer chase（Fig.6） | 30–40 cycles | 30–40 cycles（L1 区段依赖/完成时延） |
| L2 pointer chase（§VI-C） | 358 cycles（常规命中约数） | 常规命中约 273 cycles；31–45 MB 报约 508 cycles（文中另涉 50/65 MB；分区机理属作者解释） |
| global pointer chase（Fig.6） | 876.7 cycles（工作集 > 71 MB） | 658.7 cycles（工作集 > 55 MB） |
| sustained read（Fig.10） | 8.2 TB/s | 15.8 TB/s（持续传输，作者未单列实际流量层级） |
| sustained write（Fig.10） | 1.6 TB/s | 2.2 TB/s（持续传输） |

## 相关实验与规格

[RTX-5080 的硬件规格与适用条件](../../../hardware/nvidia/E10013-rtx-5080-hardware-specifications.md)

实验与规格表据 Aaron Jarmusch 等的论文改编，按设备、精度与计时窗重新编排。[论文与原表](https://arxiv.org/html/2507.10789v2) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
