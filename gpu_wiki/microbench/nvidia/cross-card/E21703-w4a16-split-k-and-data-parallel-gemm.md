# E21703 W4A16 融合 GEMM 的 split-K 与 data parallel

<a id="shape-and-device"></a>

## 固定形状后，分 K 有没有收益？

权重以 4 bit 存储，激活 16 bit。论文把反量化与 GEMM 融合，在 Triton 实现中比较两种输出分工。Data parallel（DP）由一个工作块完成一个输出 tile 的整个 K 累加；split-K 将 K 分给不同工作块，在 FP32 局部累加后用原子加合并。小 M 的输出 tile 少，额外并行度能否回收合并开销取决于 N、K。

表 1–6 固定每一行的设备、M、N、K 和实现，N=K 取 512、1,024、2,048、4,096、8,192、16,384。每卡有 M=1 及 16 各六行，下文每对值均按 split-K / DP 的顺序，单位 TFLOP/s，保留论文的显示精度。[分表号、板型和形状的 36 对 TFLOP/s](E21703-paired-tflops.tsv)

<a id="a100-pcie-40gb"></a>

## A100 PCIe 40 GB

表 1 在 M=1、N=512 为 0.01 / 0.07，N=1024 两列均显示 0.04；N=2048 为 0.11 / 0.08。表 4 的 M=16 在六行均以 split-K 较高，N=2048 为 1.9 / 0.6，N=16384 为 2.9 / 2.0。 [A100 PCIe 40 GB 的板型资源](../../../hardware/nvidia/E10030-a100-pcie-40gb-device-and-measurements.md)

<a id="a100-sxm-80gb"></a>

## A100 SXM 80 GB

表 2 的 M=1、N=1024 显示 0.01 / 0.01；N=8192 为 1.03 / 0.66。表 5 的 M=16 在 N=512 为 0.3 / 0.1，N=16384 为 20.0 / 15.3。 [A100 SXM 80 GB 的板型资源](../../../hardware/nvidia/E10003-a100-sxm-80gb-hardware-specifications.md)

<a id="h100-pcie"></a>

## H100 PCIe 80 GB

表 3、6 的 12 行全部显示 split-K 较高。M=1、N=2048 为 1.85 / 0.62，M=16、N=1024 为 1.4 / 0.2，按显示值约 7×。论文 §3.1 将结果归于 PCIe 卡；该文表 9 却把 PCIe 的资源写成 132 SM、HBM3，与 NVIDIA H100 白皮书 V1.04 表 3 的 114 SM、HBM2e 不符。使用厂规计算资源预算，使用论文表 3、6 查询作者的实验。 [H100 PCIe 80 GB 的板型资源](../../../hardware/nvidia/E10005-h100-pcie-hardware-specifications.md)

<a id="split-factor-and-profile"></a>

## 分 K 因子和 A100 单次采样改变了什么？

Hoque 等在《Accelerating a Triton Fused Kernel for W4A16 Quantized Inference with SplitK Work Decomposition》§3、图 9–10 固定 tile、warp 数和流水级数，扫描拆分因子。作者在 A100 80 GB 上选 4，在 H100 上选 8。小 M 时输出 tile 少，沿 K 分组可以增加 CTA。式 1 的格点沿 K 跨过 `block_k×split_k`，每组的循环次数为 `ceil(K/(block_k×split_k))`。例如 K=4096、block_k=64、split_k=4 时每组 16 步，最后对同一输出原子累加。这两个参数是代入例子，原扫描图未逐格列出 tile 值。

论文表 7、8 与同页图 11、12 对应 **A100** 的一次 M=16、N=K=4096 采样；表题未定 40/80 GB 或工具 build。下表按原列同窗抄数，作者写作 shared memory usage 的数值沿用其 KB 标签，表中未给每 CTA 的定义或原 metric 名。

| 观察量 | split-K | DP |
| --- | ---: | ---: |
| 延迟（µs） | 27.90 | 52.93 |
| global memory throughput（GB/s） | 313 | 161 |
| grid 的 CTA 数 | 512 | 128 |
| registers（原表） | 92 | 150 |
| shared memory usage（KB，原表） | 102.40 | 167.94 |
| block limit，寄存器 / shared | 5 / 5 | 3 / 2 |
| achieved occupancy（原显示值） | 27.75 | 7.55 |
| SM utilization（%） | 43.05 | 20.75 |
| active / eligible / issued warps | 4.45 / 0.67 / 0.43 | 1.21 / 0.20 / 0.19 |
| issued IPC active | 1.72 | 0.75 |

grid 增至 4 倍，延迟比 52.93/27.90≈1.90，issued IPC active 的商是 1.72/0.75≈2.29，即增加约 129%。论文正文的「1.3x increase」须先确定是在说增量还是总比。选择 split-K 因子还要计入同一输出上的原子合并竞争。
