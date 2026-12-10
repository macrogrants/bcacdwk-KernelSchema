# RTX-5090 硬件与适用口径

本页各量按作者给出的 RTX 5090 原设备和功能条件收录。选 launch 与片上存储预算时先检查字段的分母。 [Wiki 入口](../../README.md)

<a id="execution-limits"></a>

### 执行资源与启动上限

<details>
<summary>固定实验或项目说明</summary>

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-ab443d40aaa4"></a>SMs | 170 SM count | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L51) |
| <a id="v-39922c7a9750"></a>clock | 2.41 GHz | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L51) |
| <a id="v-fa5d5c4f1284"></a>GMEM BW | 1.792 TB/s | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L51) |
| <a id="v-0ff5e9a4fc75"></a>GMEM B/clk/SM | 4.37 B/clk/SM | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L51) |
| <a id="v-145e5b6b3bf1"></a>max_active_clusters | 170 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=1；该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 同文 L3,58–65；保留 · 作者设备观测值 | [sm120_cluster_benchmark.md L62](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md?plain=1#L62) |
| <a id="v-058ec9adea4c"></a>max_active_clusters | 85 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=2；该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 同文 L3,58–65；保留 · 作者设备观测值 | [sm120_cluster_benchmark.md L63](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md?plain=1#L63) |
| <a id="v-42d7fe3cffd6"></a>max_active_clusters | 41 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=4；该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 同文 L3,58–65；保留 · 作者设备观测值 | [sm120_cluster_benchmark.md L64](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md?plain=1#L64) |
| <a id="v-fa7d45fe7169"></a>max_active_clusters | 19 clusters | GeForce RTX 5090 / SM 12.0 · cluster_size=8；该文记录 170 SM、99 KB SMEM/block，配置见同文。 · 同文 L3,58–65；保留 · 作者设备观测值 | [sm120_cluster_benchmark.md L65](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md?plain=1#L65) |
| <a id="v-6dc7732c00de"></a>SM count | 170 SM | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L4](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L4) |
| <a id="v-482e998f9c36"></a>nominal bandwidth | ~1.8 TB/s | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L4](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L4) |
| <a id="v-9f331e210dfb"></a>cluster size supported | 8 CTA/cluster | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L15](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L15) |
| <a id="v-b5c5563ea0ac"></a>TMA load/store | supported feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L11](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L11) |
| <a id="v-4742e20f4f52"></a>setmaxnreg inc/dec | supported in project feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L20](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L20) |
| <a id="v-834354728022"></a>MmaF16BF16Op | 16×8×16 warp MMA tile | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L24](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L24) |
| <a id="v-245ffea51c39"></a>TMA multicast | not available (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L30](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L30) |
| <a id="v-22c4c762ff6c"></a>WGMMA | uses warp-level MMA (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L46](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L46) |
| <a id="v-458c63561159"></a>stochastic rounding | project tests skip on this target project conditional | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L51) |
| <a id="v-5bc272796acd"></a>CLC | project uses standard persistent scheduler project conditional | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L55](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L55) |

</details>

<a id="identity"></a>

### 芯片与实例身份

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-4187f063eb2c"></a>compute capability | 12.0 CC | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L6](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L6) |

<a id="memory"></a>

### 显存与带宽

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-85df34d7d6c8"></a>memory capacity | 32 GB GDDR7 | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L4](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L4) |

<a id="on-chip-memory"></a>

### 片上存储

**固定实验或项目说明**

| 原操作、字段或问题 | 数值、原单位或判断 | 原卡、方法及输入 | 原件 |
| --- | --- | --- | --- |
| <a id="v-09bf75aa011e"></a>aggregate SMEM BW | 52.44 TB/s | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L51) |
| <a id="v-abd00c537000"></a>SMEM / GMEM | 29.26x × | RTX 5090 · 作者 roofline 模型；decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · L26–53；保留 · 模型输入或推算；非本表实测 | [hadamard_roofline_analysis.md L51](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L51) |
| <a id="v-67260f226915"></a>shared memory | 99 KB/block | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L5](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L5) |
| <a id="v-a07fce51da2a"></a>TMEM | not available (author report) feature | RTX 5090 / SM120 · 项目测试/技术注记。硬件未支持的泛化陈述须对照官方目标表。 · same doc; corroborating cluster rows benchmarks/sm120_cluster_benchmark.md:58–65；保留 · 第三方设备/功能说明 | [sm120_hardware.md L39](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L39) |

<a id="quack-hadamard-roof"></a>

## Hadamard 屋顶随最后一次 shared 交换怎样变化？

作者对 N=2ᴸ 的每行计 N×L 个加减，BF16 输入输出共搬 4N B。假定 SM-local 屋顶 128 B/clk/SM。每个 staged shared 交换要 8N B；8K/16K 的尾部直接写回使 S=2，32K 下 S=3。旧 shuffle-heavy 路径需 48N B，每个点的预测取 GMEM、SM-local 等上界的最小值。 该模型对 RTX 5090 取 170 SM、2.41 GHz、GMEM 1.792 TB/s，即 4.37 B/clk/SM；全设备 SMEM 估计 52.44 TB/s，SMEM/GMEM=29.26x。staged-SMEM 在 N=8K、16K、32K 的预测依次为 14.2 GMEM / 15.3 GMEM / 16.4 GMEM op/clk/SM；标签指出限制该点的资源。旧 shuffle-heavy 在 N=8K、16K、32K 的预测依次为 14.2 GMEM / 15.3 GMEM / 16.4 GMEM op/clk/SM；标签指出限制该点的资源。同顺序预测速度比为 1.00x / 1.00x / 1.00x。这些是模型结果，真实时间还受驻留、依赖和末段可行性影响。 [作者原件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/hadamard_roofline_analysis.md?plain=1#L42-L266) · [原项目许可](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/LICENSE#L1-L4)

<a id="quack-sm120-limits"></a>

## QuACK 的 RTX 5090 reduction 何时受 shared memory 限制？

作者的 SM120 实例列 170 SM、32 GB GDDR7、约 1.8 TB/s；每 block 99 KB shared。cluster 尺寸 1/2/4/8 对应作者查询的 max_active_clusters 170/85/41/19。该库的 warp MMA 用 32 线程和 16×8×16 的 MmaF16BF16Op，经 ldmatrix 从 SMEM 读入寄存器。原表中，1 张量归约的 FP32 最大 N 为 131072、BF16 标为 unlimited（只限此实现的表项）；两张量归约为 65536/131072；双张量、双 stage 的 RMSNorm backward 为 32768/65536。先按每 CTA 动态 shared 验证目标路径，再调整 FP32 的 cluster 阈值。 [作者原件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/sm120_hardware.md?plain=1#L3-L68) · [原项目许可](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/LICENSE#L1-L4)

<a id="quack-cluster-bench"></a>

## RTX 5090 的归约在什么宽度会达到 shared 上限？

M=4096。固定提交用 triton.testing.do_bench 计时 QuACK reduction，换算的是算法有用 GB/s。以 b 表示每个 dtype 的字节数，softmax 前向/反向分别计 2MNb / 3MNb；RMSNorm 前向、加残差前向、反向分别计 2MNb+4N、4MNb+4N、3MNb+4N；交叉熵前、反向分别计 MNb+12M 和 2MNb+16M。SMEM 表示即使 cluster_n=8 也超出 99 KB/block 的原条件。

| dtype、N | RMSNorm 前向 / 含残差 / 反向 (GB/s) | softmax 前向 / 反向 (GB/s) | 交叉熵 前向 / 反向 (GB/s) |
| --- | --- | --- | --- |
| BF16 4096 | 1477 / 1480 / 1292 | 1552 / 1473 | 1289 / 1485 |
| BF16 8192 | 1531 / 1512 / 1441 | 1527 / 1542 | 1402 / 1482 |
| BF16 16384 | 1539 / 1480 / 1474 | 1504 / 1555 | 1453 / 1495 |
| BF16 32768 | 1520 / 1521 / 1370 | 1523 / 1568 | 1517 / 1466 |
| BF16 65536 | 1521 / 1524 / 1387 | 1528 / 1572 | 1579 / 1487 |
| BF16 131072 | 1524 / 1528 / SMEM | 1531 / 1577 | 1617 / 1497 |
| FP32 4096 | 1488 / 1500 / 1324 | 1481 / 1526 | 1373 / 1471 |
| FP32 8192 | 1522 / 1521 / 1436 | 1500 / 1554 | 1463 / 1501 |
| FP32 16384 | 1521 / 1524 / 1396 | 1513 / 1567 | 1517 / 1517 |
| FP32 32768 | 1523 / 1523 / 1468 | 1523 / 1572 | 1575 / 1515 |
| FP32 65536 | 1525 / 1526 / SMEM | 1525 / 1575 | 1610 / 1504 |
| FP32 131072 | 1530 / SMEM / SMEM | 1530 / SMEM | 1642 / 1512 |

FP32 的调度阈值按 (N,cluster_n) 配对。作者的 32K、64K 等写法按原表保留。

| 算子 | 默认阈值 | SM12x 阈值 | shared 用途 |
| --- | --- | --- | --- |
| CE / Softmax fwd | (32K,1) (64K,2) (128K,4) (256K,8) | (16K,1) (32K,2) (64K,4) (128K,8) | 1 SMEM tensor |
| Softmax bwd | (16K,1) (32K,2) (64K,4) (128K,8) | (8K,1) (16K,2) (32K,4) (64K,8) | 2 SMEM tensors |
| RMSNorm fwd | (32K,1) (64K,2) (128K,4) (256K,8) | (8K,1) (16K,2) (32K,4) (64K,8) | conservative for residual |
| RMSNorm bwd | (8K,1) (16K,2) (32K,4) (64K,8) | (1K,1) (8K,2) (16K,4) (32K,8) | 2 tensors x 2 stages |

cluster size 为 1/2/4/8 时 max_active_clusters 分别 170/85/41/19。本实现的 FP32/BF16 最大 N，CE、softmax 和 RMSNorm 前向为 131072/all；softmax 反向与带残差 RMSNorm 前向为 65536/131072；RMSNorm 反向为 32768/65536。all 指原表列的测试范围。 [作者原件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/sm120_cluster_benchmark.md?plain=1#L3-L78) · [原项目许可](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/LICENSE#L1-L4)
