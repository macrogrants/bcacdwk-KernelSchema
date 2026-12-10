# NVIDIA GB200 · cuLA 的形状、布局与调用窗口

固定作者环境 NVIDIA GB200、CUDA 12.9、PyTorch 2.9.1+cu129。同一算子的 wrapper 包含宿主/调度成本；标 kernel-only 的行另读，T=1 decode 与整段 prefill 各自配对。保留本实现的输入、绝对计量或误差，跨库名次不能定位瓶颈。

## KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16)

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-17"></a> B=1, T=512 | cuLA (ms) `0.449` | [原行 17](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L17) |
| <a id="case-18"></a> B=1, T=1024 | cuLA (ms) `0.445` | [原行 18](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L18) |
| <a id="case-19"></a> B=1, T=4096 | cuLA (ms) `0.531` | [原行 19](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L19) |
| <a id="case-20"></a> B=1, T=8192 | cuLA (ms) `0.984` | [原行 20](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L20) |
| <a id="case-21"></a> B=1, T=16384 | cuLA (ms) `1.883` | [原行 21](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L21) |
| <a id="case-22"></a> B=2, T=512 | cuLA (ms) `0.460` | [原行 22](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L22) |
| <a id="case-23"></a> B=2, T=1024 | cuLA (ms) `0.452` | [原行 23](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L23) |
| <a id="case-24"></a> B=2, T=4096 | cuLA (ms) `0.990` | [原行 24](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L24) |
| <a id="case-25"></a> B=2, T=8192 | cuLA (ms) `1.899` | [原行 25](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L25) |
| <a id="case-26"></a> B=2, T=16384 | cuLA (ms) `3.766` | [原行 26](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L26) |

## KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16)

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-35"></a> Config=uniform 10seqs T=4096 [409..415] avg=409 | cuLA (ms) `0.573` | [原行 35](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L35) |
| <a id="case-36"></a> Config=random 10seqs T=4096 [24..1201] avg=409 | cuLA (ms) `0.567` | [原行 36](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L36) |
| <a id="case-37"></a> Config=skewed 10seqs T=4096 [227..2053] avg=409 | cuLA (ms) `0.565` | [原行 37](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L37) |
| <a id="case-38"></a> Config=uniform 20seqs T=4096 [204..220] avg=204 | cuLA (ms) `0.622` | [原行 38](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L38) |
| <a id="case-39"></a> Config=random 20seqs T=4096 [5..787] avg=204 | cuLA (ms) `0.606` | [原行 39](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L39) |
| <a id="case-40"></a> Config=skewed 20seqs T=4096 [107..2063] avg=204 | cuLA (ms) `0.586` | [原行 40](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L40) |
| <a id="case-41"></a> Config=uniform 10seqs T=8192 [819..821] avg=819 | cuLA (ms) `1.004` | [原行 41](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L41) |
| <a id="case-42"></a> Config=random 10seqs T=8192 [48..2401] avg=819 | cuLA (ms) `1.024` | [原行 42](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L42) |
| <a id="case-43"></a> Config=skewed 10seqs T=8192 [455..4097] avg=819 | cuLA (ms) `1.028` | [原行 43](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L43) |
| <a id="case-44"></a> Config=uniform 20seqs T=8192 [409..421] avg=409 | cuLA (ms) `1.052` | [原行 44](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L44) |
| <a id="case-45"></a> Config=random 20seqs T=8192 [9..1574] avg=409 | cuLA (ms) `1.056` | [原行 45](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L45) |
| <a id="case-46"></a> Config=skewed 20seqs T=8192 [215..4107] avg=409 | cuLA (ms) `1.061` | [原行 46](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L46) |
| <a id="case-47"></a> Config=uniform 10seqs T=16384 [1638..1642] avg=1638 | cuLA (ms) `1.915` | [原行 47](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L47) |
| <a id="case-48"></a> Config=random 10seqs T=16384 [95..4802] avg=1638 | cuLA (ms) `1.916` | [原行 48](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L48) |
| <a id="case-49"></a> Config=skewed 10seqs T=16384 [910..8194] avg=1638 | cuLA (ms) `1.916` | [原行 49](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L49) |
| <a id="case-50"></a> Config=uniform 20seqs T=16384 [819..823] avg=819 | cuLA (ms) `1.913` | [原行 50](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L50) |
| <a id="case-51"></a> Config=random 20seqs T=16384 [19..3147] avg=819 | cuLA (ms) `1.937` | [原行 51](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L51) |
| <a id="case-52"></a> Config=skewed 20seqs T=16384 [431..8195] avg=819 | cuLA (ms) `1.918` | [原行 52](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L52) |

## Lightning Attention / Prefill (H=64, D=128, bf16)

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-69"></a> B=1, T=1024 | cuLA (ms) `0.071` | [原行 69](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L69) |
| <a id="case-70"></a> B=1, T=4096 | cuLA (ms) `0.157` | [原行 70](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L70) |
| <a id="case-71"></a> B=1, T=8192 | cuLA (ms) `0.293` | [原行 71](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L71) |
| <a id="case-72"></a> B=1, T=16384 | cuLA (ms) `0.563` | [原行 72](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L72) |
| <a id="case-73"></a> B=2, T=1024 | cuLA (ms) `0.062` | [原行 73](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L73) |
| <a id="case-74"></a> B=2, T=4096 | cuLA (ms) `0.176` | [原行 74](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L74) |
| <a id="case-75"></a> B=2, T=8192 | cuLA (ms) `0.328` | [原行 75](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L75) |
| <a id="case-76"></a> B=2, T=16384 | cuLA (ms) `0.632` | [原行 76](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L76) |

## Lightning Attention / Variable-Length (H=64, D=128, bf16)

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-84"></a> N (seqs)=5, T=1020 | cuLA (ms) `0.085` | [原行 84](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L84) |
| <a id="case-85"></a> N (seqs)=5, T=2045 | cuLA (ms) `0.112` | [原行 85](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L85) |
| <a id="case-86"></a> N (seqs)=5, T=4095 | cuLA (ms) `0.164` | [原行 86](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L86) |
| <a id="case-87"></a> N (seqs)=5, T=8190 | cuLA (ms) `0.265` | [原行 87](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L87) |
| <a id="case-88"></a> N (seqs)=5, T=16380 | cuLA (ms) `0.465` | [原行 88](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L88) |
| <a id="case-89"></a> N (seqs)=5, T=32765 | cuLA (ms) `0.860` | [原行 89](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L89) |
| <a id="case-90"></a> N (seqs)=8, T=1024 | cuLA (ms) `0.085` | [原行 90](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L90) |
| <a id="case-91"></a> N (seqs)=8, T=2048 | cuLA (ms) `0.113` | [原行 91](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L91) |
| <a id="case-92"></a> N (seqs)=8, T=4096 | cuLA (ms) `0.158` | [原行 92](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L92) |
| <a id="case-93"></a> N (seqs)=8, T=8192 | cuLA (ms) `0.243` | [原行 93](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L93) |
| <a id="case-94"></a> N (seqs)=8, T=16384 | cuLA (ms) `0.412` | [原行 94](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L94) |
| <a id="case-95"></a> N (seqs)=8, T=32768 | cuLA (ms) `0.759` | [原行 95](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L95) |
| <a id="case-96"></a> N (seqs)=10, T=1020 | cuLA (ms) `0.106` | [原行 96](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L96) |
| <a id="case-97"></a> N (seqs)=10, T=2040 | cuLA (ms) `0.135` | [原行 97](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L97) |
| <a id="case-98"></a> N (seqs)=10, T=4090 | cuLA (ms) `0.182` | [原行 98](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L98) |
| <a id="case-99"></a> N (seqs)=10, T=8190 | cuLA (ms) `0.267` | [原行 99](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L99) |
| <a id="case-100"></a> N (seqs)=10, T=16380 | cuLA (ms) `0.441` | [原行 100](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L100) |
| <a id="case-101"></a> N (seqs)=10, T=32760 | cuLA (ms) `0.791` | [原行 101](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L101) |
| <a id="case-102"></a> N (seqs)=12, T=1020 | cuLA (ms) `0.119` | [原行 102](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L102) |
| <a id="case-103"></a> N (seqs)=12, T=2040 | cuLA (ms) `0.146` | [原行 103](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L103) |
| <a id="case-104"></a> N (seqs)=12, T=4092 | cuLA (ms) `0.192` | [原行 104](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L104) |
| <a id="case-105"></a> N (seqs)=12, T=8184 | cuLA (ms) `0.278` | [原行 105](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L105) |
| <a id="case-106"></a> N (seqs)=12, T=16380 | cuLA (ms) `0.456` | [原行 106](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L106) |
| <a id="case-107"></a> N (seqs)=12, T=32760 | cuLA (ms) `0.796` | [原行 107](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L107) |
| <a id="case-108"></a> N (seqs)=16, T=1024 | cuLA (ms) `0.124` | [原行 108](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L108) |
| <a id="case-109"></a> N (seqs)=16, T=2048 | cuLA (ms) `0.151` | [原行 109](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L109) |
| <a id="case-110"></a> N (seqs)=16, T=4096 | cuLA (ms) `0.189` | [原行 110](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L110) |
| <a id="case-111"></a> N (seqs)=16, T=8192 | cuLA (ms) `0.270` | [原行 111](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L111) |
| <a id="case-112"></a> N (seqs)=16, T=16384 | cuLA (ms) `0.426` | [原行 112](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L112) |
| <a id="case-113"></a> N (seqs)=16, T=32768 | cuLA (ms) `0.743` | [原行 113](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L113) |
| <a id="case-114"></a> N (seqs)=20, T=1020 | cuLA (ms) `0.164` | [原行 114](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L114) |
| <a id="case-115"></a> N (seqs)=20, T=2040 | cuLA (ms) `0.193` | [原行 115](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L115) |
| <a id="case-116"></a> N (seqs)=20, T=4080 | cuLA (ms) `0.236` | [原行 116](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L116) |
| <a id="case-117"></a> N (seqs)=20, T=8180 | cuLA (ms) `0.320` | [原行 117](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L117) |
| <a id="case-118"></a> N (seqs)=20, T=16380 | cuLA (ms) `0.483` | [原行 118](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L118) |
| <a id="case-119"></a> N (seqs)=20, T=32760 | cuLA (ms) `0.806` | [原行 119](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L119) |
| <a id="case-120"></a> N (seqs)=25, T=1000 | cuLA (ms) `0.194` | [原行 120](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L120) |
| <a id="case-121"></a> N (seqs)=25, T=2025 | cuLA (ms) `0.223` | [原行 121](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L121) |
| <a id="case-122"></a> N (seqs)=25, T=4075 | cuLA (ms) `0.262` | [原行 122](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L122) |
| <a id="case-123"></a> N (seqs)=25, T=8175 | cuLA (ms) `0.350` | [原行 123](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L123) |
| <a id="case-124"></a> N (seqs)=25, T=16375 | cuLA (ms) `0.522` | [原行 124](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L124) |
| <a id="case-125"></a> N (seqs)=25, T=32750 | cuLA (ms) `0.836` | [原行 125](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L125) |

## Lightning Attention / Decode (H=64, D=128, bf16, T=1) / Kernel-Only

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-143"></a> B=1 | cuLA (ms) `0.0129` | [原行 143](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L143) |
| <a id="case-144"></a> B=4 | cuLA (ms) `0.0129` | [原行 144](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L144) |
| <a id="case-145"></a> B=16 | cuLA (ms) `0.0210` | [原行 145](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L145) |
| <a id="case-146"></a> B=64 | cuLA (ms) `0.0843` | [原行 146](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L146) |
| <a id="case-147"></a> B=256 | cuLA (ms) `0.3134` | [原行 147](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L147) |

## Lightning Attention / Decode (H=64, D=128, bf16, T=1) / Wrapper (Full Call Path)

| 输入或布局 | 原窗内 cuLA 的读数 | 具体位置 |
|---|---|---|
| <a id="case-153"></a> B=1 | cuLA (ms) `0.0179` | [原行 153](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L153) |
| <a id="case-154"></a> B=4 | cuLA (ms) `0.0179` | [原行 154](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L154) |
| <a id="case-155"></a> B=16 | cuLA (ms) `0.0218` | [原行 155](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L155) |
| <a id="case-156"></a> B=64 | cuLA (ms) `0.0845` | [原行 156](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L156) |
| <a id="case-157"></a> B=256 | cuLA (ms) `0.3121` | [原行 157](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L157) |

[返回NVIDIA GB200 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
