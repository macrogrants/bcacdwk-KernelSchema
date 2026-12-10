# E21701 CUTLASS GEMM 布局、软件版本与卷积方向的比较

<a id="by-card"></a>

## 按卡和基线查一根柱

三版大矩阵 GEMM 比较 CUTLASS 与**同设备、同布局下的 cuBLAS**，100% 表示达到该基线。NT 表示 A 不转置、B 转置，NN、TN、TT 同理。原图没有给出绝对 TFLOP/s 或这些大矩阵的三维尺寸。图上 213 个位置可读，纵轴标定后取整，精度约一个百分点；19 个位置没有柱，表内保留空数值。

[按版本、卡型、运算与布局查 232 个图格](E21701-layout-ratios.tsv) · [五幅发行图的坐标与分母](E21701-release-baselines.tsv)

<a id="a2"></a>

## A2

在 CUTLASS 2.8 / CUDA 11.5 的 SGEMM NT 中约 81–82%。该图还给出了 A2 的四种 TF32 布局。

<a id="a40"></a>

## A40

CUTLASS 3.0 / CUDA 12.0 的 SGEMM NT 约 85%；该分母是 A40 上的 cuBLAS。

<a id="l40"></a>

## L40

相同的 3.0 / CUDA 12.0 图，SGEMM NT 约 86%。L40S 是另一个产品名。FlashInfer 的 SSU 软件模型对 L40/L40S 都取 36.6 FP32 TFLOP/s，只是 SIMT 分母；另有 W8A8-FP8 实现报告约 14% 差异，未列 shape、绝对量或软件版本。

<a id="titan-v"></a>

## Titan V

图例标作 TitanV。2.8 / 11.5 的 SGEMM NT 约 92–93%，2.2 / 11.0 约 97–98%。TF32 两图都没有 Titan V 柱。Tesla V100 另有[独立的厂规和 GEMM 实验](../../../hardware/nvidia/E10025-tesla-v100-hardware-specifications.md#mixed-gemm)。

<a id="rtx-2080-ti"></a>

## GeForce RTX 2080 Ti

2.8 / 11.5 的 SGEMM NT 约 96%，2.2 / 11.0 约 100%；TF32 两图均未画该卡的柱。两个百分比各以当时同机 cuBLAS 为参照。[同卡的两条 stream 计时](../../../hardware/nvidia/E10027-geforce-rtx-2080-ti-device-and-measurements.md#stream-overlap)

<a id="a100-release"></a>

## A100（板型未注明）

SGEMM NT 在 CUTLASS 2.2 / 11.0、2.8 / 11.5、3.0 / 12.0 依次约 97%、94%、98%。

CUTLASS 2.9 / CUDA 11.6 的 ResNet-50 卷积图采用 FP16×FP16、FP32 累加、FP16 输出，按层 2–20 给出 fprop、dgrad、wgrad，各方向分别以同层同方向的 cuDNN 为 100%。图中第 7 层约 100%、135%、105%；几何均值约 89–90%、93–94%、104%。几何均值处线框较粗。

<a id="h100-release"></a>

## H100（板型未注明）

3.0 / CUDA 12.0 的 SGEMM NT 约为本机 cuBLAS 的 92%。此图的 H100 图例未给板型、显存容量或功率。

<a id="h100-sxm5-700w"></a>

## H100 SXM5 700 W 的跨版本加速

固定 M=5632、N=3072，比值的分母换成**旧版 CUTLASS 与旧 CUDA 的组合**。库和工具链一起改变。

| 组合及参考 | 输入或输出、布局 | 从图可读的变化 |
| --- | --- | --- |
| 3.1 / CUDA 12.1 对 3.0 / 12.0 | F16←F16，β=1，NN | K=512 约 1.72×；K=8192 约 1.45× |
| 3.5.1 / 12.5u1 对 3.1 / 12.1 | F32←TF32，NT | K=8192 约 +45%，K=512 约 +20% |
| 3.5.1 / 12.5u1 对 3.2 / 12.2 | TN，K=8192，E4M3×E4M3 | F32 Fast 约 +11%，F32 约 +29%（即约 1.29×） |

3.1 图中深色为 K=512、浅色为 K=8192；3.5.1 非 FP8 图中深色为 K=8192、浅色为 K=512。附表按 K 存值。个别柱到 2.0× 或 +80% 的显示上缘，精确高度未知。附表五图共 152 个位置，149 个可定量描述（含图示上沿），另 3 个在相对基线处未分辨出增量。

<a id="sm100-at-power"></a>

## SM100 的功率条件峰值

CUTLASS 3.8 / CUDA 12.8，M×N×K=16384×17920×16384，输入随机整数均匀取自 [−4,4]。以图上的 theoretical peak @ power 为分母，NVFP4、MXFP4、MXFP8、S8、F8、F16、BF16、TF32 依次约为 89%、92%、98%、93%、91%、97%、94%、96%。原图标 SM100，未标产品型号和功率瓦数。

[五幅发行图的坐标与分母](E21701-release-baselines.tsv)

<a id="h800-sxm-gemm"></a>

## H800 SXM 的 FP16 与 FP8 GEMM 随 K 怎样变化？

Tile-AI 的两份独立实测固定 M=N=8192，分别用默认调优空间改变 K。两个环境均标 **NVIDIA H800 SXM、driver 560.35.05**，FP16 记录的运行提交为 `17bd0a6c`，FP8 为 `6b1faf71`。每条数据都是各自报告的单次矩阵乘工作量与延迟，未提供设备 UUID、具体 SXM 代际、所选 tile 或多次运行的离散度。同库的固定版本 `46f3d1c9` 中，FP16 程序的输入/输出为 FP16，FP8 程序在 CUDA 路径的输入/输出为 E4M3FN，两者均以 FP32 累加。历史两个运行提交的精确构建与参数缺原件。[Tile-AI 的 FP16 记录](https://github.com/tile-ai/tilelang/blob/46f3d1c92471d5abe6eaaa36e075ad78d98bd42f/benchmark/matmul/README.md) · [FP8 记录](https://github.com/tile-ai/tilelang/blob/46f3d1c92471d5abe6eaaa36e075ad78d98bd42f/benchmark/matmul_fp8/README.md)

两份原表把时间标为 **s**，README 的公式用 10⁻¹²；照此计算会小 1000 倍。下表的“原时间”保留其数字和标注，“按 ms”列把同一数字解释为毫秒，按 `2×8192×8192×K / (时间数字×10⁹)` 复算 TFLOP/s。14 个复算值取整均等于作者印出的吞吐。固定版本的两个计时程序也用 `2MNK / latency × 10⁻⁹`。[FP16 计量程序](https://github.com/tile-ai/tilelang/blob/46f3d1c92471d5abe6eaaa36e075ad78d98bd42f/benchmark/matmul/benchmark_matmul.py#L250-L264) · [FP8 计量程序](https://github.com/tile-ai/tilelang/blob/46f3d1c92471d5abe6eaaa36e075ad78d98bd42f/benchmark/matmul_fp8/benchmark_matmul.py#L238-L247)

| K | FP16 原时间（表标 s） | FP16 原报 TFLOP/s | FP16 按 ms 复算 TFLOP/s | FP8 原时间（表标 s） | FP8 原报 TFLOP/s | FP8 按 ms 复算 TFLOP/s |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 256 | 0.089056 | 386 | 385.82 | 0.060352 | 569 | 569.32 |
| 512 | 0.132064 | 520 | 520.35 | 0.080096 | 858 | 857.96 |
| 1024 | 0.218816 | 628 | 628.10 | 0.121696 | 1129 | 1129.36 |
| 2048 | 0.390112 | 705 | 704.61 | 0.204672 | 1343 | 1343.02 |
| 4096 | 0.746752 | 736 | 736.20 | 0.374816 | 1467 | 1466.74 |
| 8192 | 1.449888 | 758 | 758.34 | 0.729664 | 1507 | 1506.87 |
| 16384 | 2.871168 | 766 | 765.90 | 1.427264 | 1541 | 1540.73 |

例如 FP16 的 K=256 共 34,359,738,368 FLOP，按原字面 0.089056 s 为 0.38582 TFLOP/s，按 0.089056 ms 为 385.82 TFLOP/s，原表印 386。同一 K 的 FP8 原报 569，K=16384 为 1,541 TFLOP/s，各为自己的调优窗口。[同标 H800 SXM、同驱动的六个 chunk-scan 工况](../../../hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md#h800-sxm-chunk-scan)
