# E21201 H200 逐精度张量吞吐

同一精度表的 H200 对照在 FP6/FP4 写为 N/A，B200 一列的 New 表示新增支持。这两行没有速度比。INT8 对照 3088.4 与 B200 的 3928.5 TOPS 可按整数运算口径得约 1.27。

**比较 H200 与 B200 同形状时哪些 dtype 无数据或分母缺失？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

本页收录 Aaron Jarmusch 等 `2512.02189v3` 中的 **H200（Hopper）** 对照数据，包括表 V 的 `wgmma` 依赖链完成周期与表 VII 的逐精度吞吐；两张表分别对应指令延迟与整配置吞吐口径，B200 侧数据见[B200 指令与精度](../b200/E21001-instruction-latency-and-dtype-throughput.md)。

<a id="matrix-dependency-latency"></a>

## wgmma 依赖链完成周期

据 `2512.02189v3` 表 V（Hopper / H200 对照，`wgmma`，FP16，Warp-group 作用域）。数值为作者测得的依赖链 SI-LAT，不表示硬件管线深度（同表的 Blackwell/B200 侧使用 TMEM 累加及 FP4/FP6 测法，不适用于 Hopper）。

| Tile Shape | Scope | SI-LAT (cycles) |
| --- | --- | ---: |
| `m64n64k16` | Warp-group | 32.0 |
| `m64n128k16` | Warp-group | 64.0 |
| `m64n256k16` | Warp-group | 128.0 |

<a id="dtype-throughput"></a>

## H200 与 B200 同负载的逐精度吞吐

Aaron Jarmusch 等的表 VII 并列同负载下的 B200 与 H200，其中 `% Peak` 以 B200 理论峰值为分母。FP6、FP4 在 H200 栏均为 `N/A`，速度栏的 `New` 表示 B200 新增精度，这两行没有加速比。

表 VII 标题统写 TFLOPS：浮点行沿用该单位；B200 的 INT8 数值 3928.5 与表 VI 的 INT8→INT32 行一致，正文明确写作 **3928.5 TOPS**。H200 的 3088.4 为表 VII 同一 INT8 行的对照值，原格未另标整数单位；按同一整数吞吐口径换算，3928.5 / 3088.4 ≈ 1.27。

| 精度 | H200 吞吐 | 作者的 B200/H200 速度栏 |
| --- | --- | --- |
| FP64 | 34.0 TFLOPS | 1.32× |
| FP32 | 378.4 TFLOPS | 1.27× |
| TF32 | 756.9 TFLOPS | 1.27× |
| BF16 | 1513.5 TFLOPS | 1.27× |
| FP16 | 1515.2 TFLOPS | 1.27× |
| FP8 | 3026.9 TFLOPS | 1.27× |
| FP6 | N/A | New |
| FP4 | N/A | New |
| INT8 | 3088.4（INT8 同行对照，单位见上） | 1.27× |

## 相关实验与规格

[H200 的硬件规格与适用条件](../../../hardware/nvidia/E10007-h200-hardware-specifications.md)

实验与规格表据 Aaron Jarmusch 等的论文改编，按设备、精度与计时窗重新编排。[论文与原表](https://arxiv.org/html/2512.02189v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
