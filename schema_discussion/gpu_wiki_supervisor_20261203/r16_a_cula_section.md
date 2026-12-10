<a id="cula-comparison-denominators"></a>

## 改变环境或 tensor layout 时如何核准 cuLA 对照的分母？

只在给定环境内计算同一任务的 FLA/cuLA 比。T=1 的 Lightning Attention decode 采用 BF16、H=64、D=128。下表保留同一 kernel-only 窗的时间，wrapper 的计时见本页对应原卡段。GB200 的两份数据同时改变了 CUDA、PyTorch 构建和 FLA 版本，单凭差值无法归因于 CUDA。

### GPU: NVIDIA GB200，CUDA: 12.9，PyTorch: 2.9.1+cu129，FLA v0.4.2

| B | FLA ms | cuLA ms | 作者比值 |
| --- | --- | --- | --- |
| <a id="cula-window-benchmark-gb200-143"></a>1 | 0.0645 | 0.0129 | 5.01x |
| <a id="cula-window-benchmark-gb200-144"></a>4 | 0.0661 | 0.0129 | 5.11x |
| <a id="cula-window-benchmark-gb200-145"></a>16 | 0.0664 | 0.0210 | 3.16x |
| <a id="cula-window-benchmark-gb200-146"></a>64 | 0.0997 | 0.0843 | 1.18x |
| <a id="cula-window-benchmark-gb200-147"></a>256 | 0.3489 | 0.3134 | 1.11x |

[同窗原表及计时合同](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L135-L147)

<a id="cula-window-benchmark-gb200-28"></a>

**KDA 固定长度，H=64、D=128、BF16，10 组**：作者给出平均 1.34×，最小 1.21×、最大 1.44×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L28)

<a id="cula-window-benchmark-gb200-54"></a>

**KDA 变长，H=64、D=128、BF16，18 组**：作者给出平均 1.39×，最小 1.37×、最大 1.40×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L54)

<a id="cula-window-benchmark-gb200-127"></a>

**Lightning Attention 均匀、偏斜和随机变长，126 组**：作者给出平均 1.48×，最小 0.93×、最大 3.84×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L127)

### GPU: NVIDIA GB200，CUDA: 13.0，PyTorch: 2.9.1+cu130，FLA v0.5.0

| B | FLA ms | cuLA ms | 作者比值 |
| --- | --- | --- | --- |
| <a id="cula-window-benchmark-gb200-cuda-130-143"></a>1 | 0.0728 | 0.0149 | 4.88x |
| <a id="cula-window-benchmark-gb200-cuda-130-144"></a>4 | 0.0722 | 0.0147 | 4.92x |
| <a id="cula-window-benchmark-gb200-cuda-130-145"></a>16 | 0.0763 | 0.0209 | 3.66x |
| <a id="cula-window-benchmark-gb200-cuda-130-146"></a>64 | 0.0997 | 0.0843 | 1.18x |
| <a id="cula-window-benchmark-gb200-cuda-130-147"></a>256 | 0.3494 | 0.3123 | 1.12x |

[同窗原表及计时合同](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L135-L147)

<a id="cula-window-benchmark-gb200-cuda-130-28"></a>

**KDA 固定长度，H=64、D=128、BF16，10 组**：作者给出平均 1.33×，最小 1.20×、最大 1.39×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L28)

<a id="cula-window-benchmark-gb200-cuda-130-54"></a>

**KDA 变长，H=64、D=128、BF16，18 组**：作者给出平均 1.35×，最小 1.33×、最大 1.37×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L54)

<a id="cula-window-benchmark-gb200-cuda-130-127"></a>

**Lightning Attention 均匀、偏斜和随机变长，126 组**：作者给出平均 1.47×，最小 0.92×、最大 2.16×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L127)

### GPU: NVIDIA GB300，CUDA: 12.9，PyTorch: 2.9.1+cu129，FLA v0.4.2

| B | FLA ms | cuLA ms | 作者比值 |
| --- | --- | --- | --- |
| <a id="cula-window-benchmark-gb300-143"></a>1 | 0.0533 | 0.0110 | 4.83x |
| <a id="cula-window-benchmark-gb300-144"></a>4 | 0.0530 | 0.0112 | 4.73x |
| <a id="cula-window-benchmark-gb300-145"></a>16 | 0.0581 | 0.0218 | 2.67x |
| <a id="cula-window-benchmark-gb300-146"></a>64 | 0.1039 | 0.0967 | 1.07x |
| <a id="cula-window-benchmark-gb300-147"></a>256 | 0.3709 | 0.3550 | 1.05x |

[同窗原表及计时合同](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L135-L147)

<a id="cula-window-benchmark-gb300-28"></a>

**KDA 固定长度，H=64、D=128、BF16，10 组**：作者给出平均 1.45×，最小 1.36×、最大 1.57×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L28)

<a id="cula-window-benchmark-gb300-54"></a>

**KDA 变长，H=64、D=128、BF16，18 组**：作者给出平均 1.32×，最小 1.29×、最大 1.35×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L54)

<a id="cula-window-benchmark-gb300-127"></a>

**Lightning Attention 均匀、偏斜和随机变长，126 组**：作者给出平均 1.45×，最小 0.90×、最大 2.19×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L127)

### GPU: NVIDIA H200，CUDA: 12.9，PyTorch: 2.9.1+cu129，FLA v0.5.0

<a id="cula-window-benchmark-h200-53"></a>

**H200 全融合前向 prefill，作者汇总 28 组**：作者给出平均 1.58×，最小 1.02×、最大 2.51×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L53)

### GPU: NVIDIA GB200，CUDA: 13.0，PyTorch: 2.9.1+cu130，Python: 3.12.3

同为单 token（T=1）、K=V=128、H=8/32/64、HV=128、batch 为 1/4/8/16/32/64/128/256，layout 各自对照该运行的 FLA 实现。

<a id="cula-window-benchmark-kda-decode-gb200-11"></a>

**v-last 状态布局**：作者给出平均 1.11×，最小 1.00×、最大 1.25×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L11)

<a id="cula-window-benchmark-kda-decode-gb200-12"></a>

**k-last 状态布局**：作者给出平均 1.24×，最小 1.14×、最大 1.41×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L12)

### GPU: NVIDIA H20-3e，CUDA: 12.8，PyTorch: 2.9.0+cu128，Python: 3.12.3

同为单 token（T=1）、K=V=128、H=8/32/64、HV=128、batch 为 1/4/8/16/32/64/128/256，layout 各自对照该运行的 FLA 实现。

<a id="cula-window-benchmark-kda-decode-h203e-11"></a>

**v-last 状态布局**：作者给出平均 1.05×，最小 0.90×、最大 1.50×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L11)

<a id="cula-window-benchmark-kda-decode-h203e-12"></a>

**k-last 状态布局**：作者给出平均 1.26×，最小 1.13×、最大 1.56×。[原汇总](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L12)
