# NVIDIA H20-3e · cuLA 的形状、布局与调用窗口

固定作者环境 NVIDIA H20-3e、CUDA 12.8、PyTorch 2.9.0+cu128。同一算子的 wrapper 包含宿主/调度成本；标 kernel-only 的行另读，T=1 decode 与整段 prefill 各自配对。保留本实现的输入、绝对计量或误差，跨库名次不能定位瓶颈。

## KDA Decode (H=8, HV=128, K=128, V=128) / Performance

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-24"></a> N=1 | cuLA v-last (ms) `0.0322`；cuLA k-last (ms) `0.0309` | [原行 24](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L24) |
| <a id="case-25"></a> N=4 | cuLA v-last (ms) `0.0389`；cuLA k-last (ms) `0.0333` | [原行 25](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L25) |
| <a id="case-26"></a> N=8 | cuLA v-last (ms) `0.0734`；cuLA k-last (ms) `0.0595` | [原行 26](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L26) |
| <a id="case-27"></a> N=16 | cuLA v-last (ms) `0.1387`；cuLA k-last (ms) `0.1104` | [原行 27](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L27) |
| <a id="case-28"></a> N=32 | cuLA v-last (ms) `0.2864`；cuLA k-last (ms) `0.2259` | [原行 28](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L28) |
| <a id="case-29"></a> N=64 | cuLA v-last (ms) `0.5250`；cuLA k-last (ms) `0.4255` | [原行 29](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L29) |
| <a id="case-30"></a> N=128 | cuLA v-last (ms) `1.1560`；cuLA k-last (ms) `0.8632` | [原行 30](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L30) |
| <a id="case-31"></a> N=256 | cuLA v-last (ms) `2.1451`；cuLA k-last (ms) `1.7678` | [原行 31](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L31) |

## KDA Decode (H=32, HV=128, K=128, V=128) / Performance

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-65"></a> N=1 | cuLA v-last (ms) `0.0326`；cuLA k-last (ms) `0.0312` | [原行 65](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L65) |
| <a id="case-66"></a> N=4 | cuLA v-last (ms) `0.0394`；cuLA k-last (ms) `0.0334` | [原行 66](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L66) |
| <a id="case-67"></a> N=8 | cuLA v-last (ms) `0.0762`；cuLA k-last (ms) `0.0628` | [原行 67](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L67) |
| <a id="case-68"></a> N=16 | cuLA v-last (ms) `0.1350`；cuLA k-last (ms) `0.1096` | [原行 68](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L68) |
| <a id="case-69"></a> N=32 | cuLA v-last (ms) `0.2870`；cuLA k-last (ms) `0.2172` | [原行 69](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L69) |
| <a id="case-70"></a> N=64 | cuLA v-last (ms) `0.5228`；cuLA k-last (ms) `0.4124` | [原行 70](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L70) |
| <a id="case-71"></a> N=128 | cuLA v-last (ms) `1.0221`；cuLA k-last (ms) `0.8133` | [原行 71](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L71) |
| <a id="case-72"></a> N=256 | cuLA v-last (ms) `2.0099`；cuLA k-last (ms) `1.7715` | [原行 72](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L72) |

## KDA Decode (H=64, HV=128, K=128, V=128) / Performance

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-106"></a> N=1 | cuLA v-last (ms) `0.0327`；cuLA k-last (ms) `0.0315` | [原行 106](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L106) |
| <a id="case-107"></a> N=4 | cuLA v-last (ms) `0.0392`；cuLA k-last (ms) `0.0332` | [原行 107](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L107) |
| <a id="case-108"></a> N=8 | cuLA v-last (ms) `0.0727`；cuLA k-last (ms) `0.0591` | [原行 108](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L108) |
| <a id="case-109"></a> N=16 | cuLA v-last (ms) `0.1449`；cuLA k-last (ms) `0.1119` | [原行 109](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L109) |
| <a id="case-110"></a> N=32 | cuLA v-last (ms) `0.2591`；cuLA k-last (ms) `0.2036` | [原行 110](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L110) |
| <a id="case-111"></a> N=64 | cuLA v-last (ms) `0.5023`；cuLA k-last (ms) `0.4048` | [原行 111](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L111) |
| <a id="case-112"></a> N=128 | cuLA v-last (ms) `0.9907`；cuLA k-last (ms) `0.8056` | [原行 112](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L112) |
| <a id="case-113"></a> N=256 | cuLA v-last (ms) `1.9737`；cuLA k-last (ms) `1.8047` | [原行 113](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L113) |

[返回NVIDIA H20-3e 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
