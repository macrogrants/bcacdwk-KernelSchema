# RTX-5090 硬件与适用口径

本页各量按作者给出的 RTX 5090 原设备和功能条件收录。选 launch 与片上存储预算时先检查字段的分母。 [Wiki 入口](../../README.md)


<a id="execution-limits"></a>

### 执行资源与启动上限



<details>
<summary>固定实验或项目说明（18 组）</summary>

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-ab443d40aaa4"></a>SMs | 170 SM count | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L51) |
| <a id="v-39922c7a9750"></a>clock | 2.41 GHz GHz | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L51) |
| <a id="v-fa5d5c4f1284"></a>GMEM BW | 1.792 TB/s TB/s | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L51) |
| <a id="v-0ff5e9a4fc75"></a>GMEM B/clk/SM | 4.37 B/clk/SM | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L51) |
| <a id="v-145e5b6b3bf1"></a>max_active_clusters | 170 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=1；该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 同文 L3,58–65；保留 · 作者设备观测值 | [sm120_cluster_benchmark.md L62](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md#L62) |
| <a id="v-058ec9adea4c"></a>max_active_clusters | 85 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=2；该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 同文 L3,58–65；保留 · 作者设备观测值 | [sm120_cluster_benchmark.md L63](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md#L63) |
| <a id="v-42d7fe3cffd6"></a>max_active_clusters | 41 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=4；该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 同文 L3,58–65；保留 · 作者设备观测值 | [sm120_cluster_benchmark.md L64](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md#L64) |
| <a id="v-fa7d45fe7169"></a>max_active_clusters | 19 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=8；该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 同文 L3,58–65；保留 · 作者设备观测值 | [sm120_cluster_benchmark.md L65](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md#L65) |
| <a id="v-6dc7732c00de"></a>SM count | 170 SM | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L4](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L4) |
| <a id="v-482e998f9c36"></a>nominal bandwidth | ~1.8 TB/s | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L4](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L4) |
| <a id="v-9f331e210dfb"></a>cluster size supported | 8 CTA/cluster | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L15](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L15) |
| <a id="v-b5c5563ea0ac"></a>TMA load/store | supported feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L11](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L11) |
| <a id="v-4742e20f4f52"></a>setmaxnreg inc/dec | supported in project feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L20](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L20) |
| <a id="v-834354728022"></a>MmaF16BF16Op | 16×8×16 warp MMA tile | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L24](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L24) |
| <a id="v-245ffea51c39"></a>TMA multicast | not available (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L30](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L30) |
| <a id="v-22c4c762ff6c"></a>WGMMA | uses warp-level MMA (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L46](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L46) |
| <a id="v-458c63561159"></a>stochastic rounding | project tests skip on this target project conditional | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L51) |
| <a id="v-5bc272796acd"></a>CLC | project uses standard persistent scheduler project conditional | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L55](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L55) |

</details>



<a id="identity"></a>

### 芯片与实例身份



**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-4187f063eb2c"></a>compute capability | 12.0 CC | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L6](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L6) |



<a id="memory"></a>

### 显存与带宽



**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-85df34d7d6c8"></a>memory capacity | 32 GB GDDR7 | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L4](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L4) |



<a id="on-chip-memory"></a>

### 片上存储



**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-09bf75aa011e"></a>aggregate SMEM BW | 52.44 TB/s TB/s | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L51) |
| <a id="v-abd00c537000"></a>SMEM / GMEM | 29.26x × | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md#L51) |
| <a id="v-67260f226915"></a>shared memory | 99 KB/block | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L5](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L5) |
| <a id="v-a07fce51da2a"></a>TMEM | not available (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L39](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md#L39) |
