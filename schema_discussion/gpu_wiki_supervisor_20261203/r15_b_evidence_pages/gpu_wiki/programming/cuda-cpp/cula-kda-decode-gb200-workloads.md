# NVIDIA GB200 · cuLA 的形状、布局与调用窗口

固定作者环境 NVIDIA GB200、CUDA 13.0、PyTorch 2.9.1+cu130。同一算子的 wrapper 包含宿主/调度成本；标 kernel-only 的行另读，T=1 decode 与整段 prefill 各自配对。保留本实现的输入、绝对计量或误差，跨库名次不能定位瓶颈。

## KDA Decode (H=8, HV=128, K=128, V=128) / Performance

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-24"></a> N=1 | cuLA v-last (ms) `0.0518`；cuLA k-last (ms) `0.0510` | [原行 24](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L24) |
| <a id="case-25"></a> N=4 | cuLA v-last (ms) `0.0586`；cuLA k-last (ms) `0.0544` | [原行 25](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L25) |
| <a id="case-26"></a> N=8 | cuLA v-last (ms) `0.0512`；cuLA k-last (ms) `0.0494` | [原行 26](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L26) |
| <a id="case-27"></a> N=16 | cuLA v-last (ms) `0.0705`；cuLA k-last (ms) `0.0611` | [原行 27](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L27) |
| <a id="case-28"></a> N=32 | cuLA v-last (ms) `0.1360`；cuLA k-last (ms) `0.1191` | [原行 28](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L28) |
| <a id="case-29"></a> N=64 | cuLA v-last (ms) `0.2620`；cuLA k-last (ms) `0.2301` | [原行 29](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L29) |
| <a id="case-30"></a> N=128 | cuLA v-last (ms) `0.5000`；cuLA k-last (ms) `0.4243` | [原行 30](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L30) |
| <a id="case-31"></a> N=256 | cuLA v-last (ms) `0.9759`；cuLA k-last (ms) `0.8331` | [原行 31](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L31) |

## KDA Decode (H=32, HV=128, K=128, V=128) / Performance

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-65"></a> N=1 | cuLA v-last (ms) `0.0522`；cuLA k-last (ms) `0.0502` | [原行 65](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L65) |
| <a id="case-66"></a> N=4 | cuLA v-last (ms) `0.0585`；cuLA k-last (ms) `0.0546` | [原行 66](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L66) |
| <a id="case-67"></a> N=8 | cuLA v-last (ms) `0.0541`；cuLA k-last (ms) `0.0509` | [原行 67](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L67) |
| <a id="case-68"></a> N=16 | cuLA v-last (ms) `0.0736`；cuLA k-last (ms) `0.0646` | [原行 68](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L68) |
| <a id="case-69"></a> N=32 | cuLA v-last (ms) `0.1308`；cuLA k-last (ms) `0.1123` | [原行 69](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L69) |
| <a id="case-70"></a> N=64 | cuLA v-last (ms) `0.2528`；cuLA k-last (ms) `0.2207` | [原行 70](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L70) |
| <a id="case-71"></a> N=128 | cuLA v-last (ms) `0.4669`；cuLA k-last (ms) `0.3911` | [原行 71](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L71) |
| <a id="case-72"></a> N=256 | cuLA v-last (ms) `0.9017`；cuLA k-last (ms) `0.7582` | [原行 72](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L72) |

## KDA Decode (H=64, HV=128, K=128, V=128) / Performance

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-106"></a> N=1 | cuLA v-last (ms) `0.0521`；cuLA k-last (ms) `0.0524` | [原行 106](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L106) |
| <a id="case-107"></a> N=4 | cuLA v-last (ms) `0.0568`；cuLA k-last (ms) `0.0526` | [原行 107](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L107) |
| <a id="case-108"></a> N=8 | cuLA v-last (ms) `0.0469`；cuLA k-last (ms) `0.0457` | [原行 108](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L108) |
| <a id="case-109"></a> N=16 | cuLA v-last (ms) `0.0679`；cuLA k-last (ms) `0.0592` | [原行 109](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L109) |
| <a id="case-110"></a> N=32 | cuLA v-last (ms) `0.1309`；cuLA k-last (ms) `0.1138` | [原行 110](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L110) |
| <a id="case-111"></a> N=64 | cuLA v-last (ms) `0.2401`；cuLA k-last (ms) `0.2011` | [原行 111](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L111) |
| <a id="case-112"></a> N=128 | cuLA v-last (ms) `0.4587`；cuLA k-last (ms) `0.3828` | [原行 112](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L112) |
| <a id="case-113"></a> N=256 | cuLA v-last (ms) `0.8923`；cuLA k-last (ms) `0.7435` | [原行 113](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L113) |

[返回NVIDIA GB200 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
