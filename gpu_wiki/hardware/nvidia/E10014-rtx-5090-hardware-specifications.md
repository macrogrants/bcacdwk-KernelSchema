# E10014 RTX-5090 的硬件规格与适用条件

RTX 5090 的变换模型取 170 SM、2.41 GHz、1.792 TB/s；每 SM 的 shared 局部屋顶取 128 B/clk。这是作者用于计算限制项的一组输入，实际归约还受宽度与片上交换次数影响。

**变换模型怎样从整卡和每 SM 资源给出带宽上限？**

<a id="identity"></a>

## 型号、设备与板型

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| compute capability | 12.0 CC | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| SMs | 170 SM count | RTX 5090 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| clock | 2.41 GHz | RTX 5090 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| GMEM BW | 1.792 TB/s | RTX 5090 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| GMEM B/clk/SM | 4.37 B/clk/SM | RTX 5090 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| max_active_clusters | 170 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=1，该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 作者设备观测值 |
| max_active_clusters | 85 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=2，该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 作者设备观测值 |
| max_active_clusters | 41 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=4，该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 作者设备观测值 |
| max_active_clusters | 19 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=8，该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 作者设备观测值 |
| SM count | 170 SM | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| nominal bandwidth | ~1.8 TB/s | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| cluster size supported | 8 CTA/cluster | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| TMA load/store | supported feature | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| setmaxnreg inc/dec | supported in project feature | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| MmaF16BF16Op | 16×8×16 warp MMA tile | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| TMA multicast | not available (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| WGMMA | uses warp-level MMA (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| stochastic rounding | project tests skip on this target project conditional | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| CLC | project uses standard persistent scheduler project conditional | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |

<a id="memory"></a>

## 显存、带宽与缓存

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| memory capacity | 32 GB GDDR7 | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |

<a id="on-chip-memory"></a>

## 片上存储

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| aggregate SMEM BW | 52.44 TB/s | RTX 5090 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| SMEM / GMEM | 29.26× | RTX 5090 · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| shared memory | 99 KB/block | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |
| TMEM | not available (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。 硬件未支持的泛化陈述须对照官方目标表。 · 第三方设备/功能说明 |

<a id="specifications"></a>

## 规格与适用边界

本页各量按作者给出的 RTX 5090 原设备和功能条件收录。 选 launch 与片上存储预算时先检查字段的分母。

## 相关实验与规格

[RTX 5090 的归约宽度与 shared 上限](../../microbench/nvidia/rtx-5090/E21404-reduction-width-and-shared-memory-ceilings.md)

[RTX 5090 的 D=320/512 与 SDPA 对照](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#rtx-5090)
