# E21001 B200 的指令、功耗与逐精度吞吐

Jarmusch 等报告 B200 的 INT8→INT32 为 3928.5 TOPS，FP8/FP4 的另一组指令窗为 1912.8/3850.1 TFLOPS。表 VII 的 H200 INT8 对照为 3088.4，按同整数口径比约 1.27；FP4/FP6 的 New 无 H200 分母。

**混合 ALU、张量核与不同 dtype 的值如何保持原单位和 New/N/A？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

本页数据均整理自 Aaron Jarmusch 等的论文 `2512.02189v3`（B200 实测，H200 对照仅依原段）。依赖链指令延迟（表 V）、单形状指令工况（表 VI）和整配置精度模式汇总（表 VII）分属不同测窗与分母，不可混用。

<a id="measurement-protocol"></a>

## B200 · 指令与计时

下表汇总论文各节的协议边界、口径冲突与未并入后续四表的观测（设备为 B200，H200 对照仅依原段）：

| 论文章节 | 协议边界或观测结论 | 关键数值 |
| --- | --- | --- |
| III-A Blackwell Architecture | 作者按单设备视图说明 B200 双 die 架构。 | 192 GB |
| VI-A 5th-Generation Tensor Cores | 表 V 报 B200 依赖链 SI-LAT（Hopper 用 `wgmma`，未测管线深度）。表 VI 跨多精度报告吞吐（浮点 TFLOPS / 整数 TOPS）与延迟；FP16 输入切换 FP16→FP32 累加器时吞吐减半，归因属作者解释。 | SI-LAT 11.0–11.4 cycles；表 VI 延迟 11.2–12.6 cycles；FP16 964.8→482.4 TFLOPS（50%）；INT8 3928.5 TOPS；FP8/FP4 1912.8/3850.1 TFLOPS |
| VI-B Extended Precision Support: FP4 and FP6 | 表 VI 的 FP4/FP6 累加列写 FP16，而正文 §VI.B 写 PTX `.f32`，两处冲突保留原状。完整 FP4 算法路径含转换，作者未单独计时解量化，MXFP4/32 与 NVFP4/16 分列。表 VII 的整配置利用率按作者理论峰值归一，与表 VI 指令工况分列，访存/发射归因需另查计数。 | 表 VI：12.6 cycles、2567.2 TFLOPS；表 VII：FP6 5134.4（96.0%）、FP4 7700.2（96.2%）、FP8 3850.6 TFLOPS（96.3%），各精度 96–99% |
| VII-A Experimental Methodology | 整算子采用 10 次热身后 100 次计时，另记分位数和 NVML 10 ms 采样窗。 | 10 ms |
| VII-B Precision Mode / Batch Size | Mistral 缓存与精度影响、模型 perplexity 及 Mixtral 的 P99/median 均属整模型口径，不能充当单指令 load 微测。 | — |
| VII-C 1 FP64 Performance | 作者将 DGEMM FP64 路径与 `tcgen05` 分开，整核吞吐按矩阵口径计。 | B200 36.3 TFLOPS（80.7%，40 TFLOPS 参照）；H200 18.9 TFLOPS（55.6%，34 TFLOPS 参照）；45% |

<a id="matrix-type-and-opcode"></a>

## 各精度的 PTX 与 SASS 对照

原论文只给出作者整理的 PTX/SASS 映射与量纲，未附配套 cubin；图上未给数值处不从图像反推，也不拿其他设备或版本的同名指令补填 cubin 或 `N/A`。下表据 `2512.02189v3`（B200 / H200 逐行对照）：

| Precision | PTX (`tcgen05.mma`) | SASS | `wgmma`（Hopper） |
| --- | --- | --- | --- |
| FP16, BF16 | `kind::f16` | `HMMA` | `HGMMA` |
| FP32, TF32 | `kind::tf32` | `HMMA` | `HGMMA` |
| FP8 | `kind::mxf8` / `f8f6f4` | `QMMA` | `QGMMA` |
| FP6 | `kind::mxf6` | `QMMA` | N/A |
| FP4 | `kind::mxf4` / `mxf4nvf4` | `OMMA` | N/A |
| INT4, INT8 | `kind::i8` | `IMMA` | `IGMMA` |
| FP64 | not supported | — ∗ | `DMMA` |

<a id="matrix-dependency-latency"></a>

## 矩阵操作依赖链的完成周期

据 `2512.02189v3` 表 V（Blackwell / B200，`tcgen05.mma`，FP16，TMEM 累加）。数值为作者测得的依赖链 SI-LAT，不表示硬件管线深度；原方法另固定 FP4/FP6 测法。

| Tile Shape | Scope | SI-LAT (cycles) |
| --- | --- | --- |
| `m64n64k16` | Warp | 11.0 |
| `m128n128k16` | Warp | 11.3 |
| `m256n256k16` | Warp | 11.4 |

<a id="matrix-shape-and-accumulation"></a>

## 矩阵形状、累加与输出类型

据 `2512.02189v3` 表 VI（B200，统一形状 `m64n8k16`）。延迟单位为 cycles，吞吐为浮点 TFLOPS 或整数 TOPS。注意：FP4 与 FP6 两行在原表 Accum 列标为 FP16，但 §VI.B 正文写 PTX `.f32`，此处保留表列原值。

| Input (A/B) | Accum (C/D) | Latency (cycles) | Throughput |
| --- | --- | ---: | --- |
| FP16 | FP16 | 11.2 | 964.8 TFLOPS |
| FP16 | FP32 | 11.5 | 482.4 TFLOPS |
| BF16 | FP32 | 11.4 | 481.6 TFLOPS |
| FP8 | FP16 | 11.8 | 1925.3 TFLOPS |
| FP8 | FP32 | 12.1 | 1912.8 TFLOPS |
| FP6 | FP16 | 12.3 | 2567.2 TFLOPS |
| FP4 | FP16 | 12.6 | 3850.1 TFLOPS |
| INT8 | INT32 | 11.9 | 3928.5 TOPS |

<a id="dtype-throughput"></a>

## B200 与 H200 同负载的逐精度吞吐

Aaron Jarmusch 等的表 VII 并列同负载下的 B200 与 H200，其中 `% Peak` 以 B200 理论峰值为分母。FP6、FP4 在 H200 栏均为 `N/A`，速度栏的 `New` 表示 B200 新增精度，这两行没有加速比。

表 VII 标题统写 TFLOPS：浮点行沿用该单位；B200 的 INT8 数值 3928.5 与表 VI 的 INT8→INT32 行一致，正文明确写作 **3928.5 TOPS**。H200 的 3088.4 为表 VII 同一 INT8 行的对照值，原格未另标整数单位；按同一整数吞吐口径换算，3928.5 / 3088.4 ≈ 1.27。

表 VI 给出 `m64n8k16` 下的延迟与单形状吞吐；下表（表 VII）的 FP4、FP6 等数值来自整配置精度模式汇总。

| 精度 | B200 吞吐 | B200 / 理论峰值 | H200 吞吐 | 作者的 B200/H200 速度栏 |
| --- | --- | --- | --- | --- |
| FP64 | 44.8 TFLOPS | 99.6% | 34.0 TFLOPS | 1.32× |
| FP32 | 482.0 TFLOPS | 96.4% | 378.4 TFLOPS | 1.27× |
| TF32 | 964.5 TFLOPS | 96.5% | 756.9 TFLOPS | 1.27× |
| BF16 | 1926.4 TFLOPS | 96.3% | 1513.5 TFLOPS | 1.27× |
| FP16 | 1929.6 TFLOPS | 96.5% | 1515.2 TFLOPS | 1.27× |
| FP8 | 3850.6 TFLOPS | 96.3% | 3026.9 TFLOPS | 1.27× |
| FP6 | 5134.4 TFLOPS | 96.0% | N/A | New |
| FP4 | 7700.2 TFLOPS | 96.2% | N/A | New |
| INT8 | 3928.5 TOPS | 98.2% | 3088.4（INT8 同行对照，单位见上） | 1.27× |

## 相关实验与规格

[B200 的硬件规格与适用条件](../../../hardware/nvidia/E10002-b200-hardware-specifications.md)

实验与规格表据 Aaron Jarmusch 等的论文改编，按设备、精度与计时窗重新编排。[论文与原表](https://arxiv.org/html/2512.02189v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
