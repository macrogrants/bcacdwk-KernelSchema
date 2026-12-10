# NVIDIA H200 · cuLA 的形状、布局与调用窗口

固定作者环境 NVIDIA H200、CUDA 12.9、PyTorch 2.9.1+cu129。同一算子的 wrapper 包含宿主/调度成本；标 kernel-only 的行另读，T=1 decode 与整段 prefill 各自配对。保留本实现的输入、绝对计量或误差，跨库名次不能定位瓶颈。

## KDA Fused Forward (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16)

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-19"></a> B=1, T=512 | cuLA Fused (ms) `0.224` | [原行 19](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L19) |
| <a id="case-20"></a> B=1, T=1024 | cuLA Fused (ms) `0.248` | [原行 20](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L20) |
| <a id="case-21"></a> B=1, T=4096 | cuLA Fused (ms) `0.896` | [原行 21](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L21) |
| <a id="case-22"></a> B=1, T=8192 | cuLA Fused (ms) `1.754` | [原行 22](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L22) |
| <a id="case-23"></a> B=1, T=16384 | cuLA Fused (ms) `3.492` | [原行 23](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L23) |
| <a id="case-24"></a> B=2, T=512 | cuLA Fused (ms) `0.226` | [原行 24](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L24) |
| <a id="case-25"></a> B=2, T=1024 | cuLA Fused (ms) `0.315` | [原行 25](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L25) |
| <a id="case-26"></a> B=2, T=4096 | cuLA Fused (ms) `1.170` | [原行 26](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L26) |
| <a id="case-27"></a> B=2, T=8192 | cuLA Fused (ms) `2.283` | [原行 27](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L27) |
| <a id="case-28"></a> B=2, T=16384 | cuLA Fused (ms) `4.408` | [原行 28](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L28) |

## KDA Fused Forward (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16)

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-34"></a> Config=uniform 10seqs T=4096 [409..415] avg=409 | cuLA Fused (ms) `0.707` | [原行 34](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L34) |
| <a id="case-35"></a> Config=random 10seqs T=4096 [24..1201] avg=409 | cuLA Fused (ms) `0.669` | [原行 35](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L35) |
| <a id="case-36"></a> Config=skewed 10seqs T=4096 [227..2053] avg=409 | cuLA Fused (ms) `0.681` | [原行 36](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L36) |
| <a id="case-37"></a> Config=uniform 20seqs T=4096 [204..220] avg=204 | cuLA Fused (ms) `0.932` | [原行 37](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L37) |
| <a id="case-38"></a> Config=random 20seqs T=4096 [5..787] avg=204 | cuLA Fused (ms) `0.748` | [原行 38](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L38) |
| <a id="case-39"></a> Config=skewed 20seqs T=4096 [107..2063] avg=204 | cuLA Fused (ms) `0.732` | [原行 39](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L39) |
| <a id="case-40"></a> Config=uniform 10seqs T=8192 [819..821] avg=819 | cuLA Fused (ms) `1.174` | [原行 40](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L40) |
| <a id="case-41"></a> Config=random 10seqs T=8192 [48..2401] avg=819 | cuLA Fused (ms) `1.217` | [原行 41](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L41) |
| <a id="case-42"></a> Config=skewed 10seqs T=8192 [455..4097] avg=819 | cuLA Fused (ms) `1.225` | [原行 42](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L42) |
| <a id="case-43"></a> Config=uniform 20seqs T=8192 [409..421] avg=409 | cuLA Fused (ms) `1.406` | [原行 43](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L43) |
| <a id="case-44"></a> Config=random 20seqs T=8192 [9..1574] avg=409 | cuLA Fused (ms) `1.290` | [原行 44](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L44) |
| <a id="case-45"></a> Config=skewed 20seqs T=8192 [215..4107] avg=409 | cuLA Fused (ms) `1.300` | [原行 45](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L45) |
| <a id="case-46"></a> Config=uniform 10seqs T=16384 [1638..1642] avg=1638 | cuLA Fused (ms) `2.162` | [原行 46](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L46) |
| <a id="case-47"></a> Config=random 10seqs T=16384 [95..4802] avg=1638 | cuLA Fused (ms) `2.279` | [原行 47](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L47) |
| <a id="case-48"></a> Config=skewed 10seqs T=16384 [910..8194] avg=1638 | cuLA Fused (ms) `2.354` | [原行 48](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L48) |
| <a id="case-49"></a> Config=uniform 20seqs T=16384 [819..823] avg=819 | cuLA Fused (ms) `2.320` | [原行 49](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L49) |
| <a id="case-50"></a> Config=random 20seqs T=16384 [19..3147] avg=819 | cuLA Fused (ms) `2.293` | [原行 50](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L50) |
| <a id="case-51"></a> Config=skewed 20seqs T=16384 [431..8195] avg=819 | cuLA Fused (ms) `2.371` | [原行 51](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L51) |

[返回NVIDIA H200 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
