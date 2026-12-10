# 注意力实现 · 哪些计时可用于判断 wrapper、状态布局和变长代价

先固定卡、软件版、输入及计时边界，再改变一个可控因素。以下选择 cuLA 固定提交 6cacc37f 中能形成这些对照的结果；原文独立报告的跨项目速度比分母不作为指令或设备参数。

## Wrapper 与 kernel-only

以下均是 H=64、D=128、BF16、T=1 的 Lightning Attention decode。每个数对单位 µs，前项是 kernel-only，后项是完整 wrapper。例：GB300 的 B=1 从约 11 µs 变为约 15 µs，包装成本在小任务明显；B=256 的两个独立读数可以反向，不能用单次差当作固定 host 开销。只在相同配置比较，重测应以相同 stream、预热及采样边界配对。

| 作者 GPU / 版本 | B → kernel / wrapper（µs） | 出处 |
|---|---|---|
| <a id="wrapper-nvidia-gb200-12-9"></a>NVIDIA GB200, CUDA 12.9 | 1 → 12.9000/17.9000；4 → 12.9000/17.9000；16 → 21.0000/21.8000；64 → 84.3000/84.5000；256 → 313.4000/312.1000 | [两种作者窗口](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L143-L157) |
| <a id="wrapper-nvidia-gb200-13-0"></a>NVIDIA GB200, CUDA 13.0 | 1 → 14.9000/19.4000；4 → 14.7000/19.3000；16 → 20.9000/23.3000；64 → 84.3000/84.6000；256 → 312.3000/313.3000 | [两种作者窗口](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L143-L157) |
| <a id="wrapper-nvidia-gb300-12-9"></a>NVIDIA GB300, CUDA 12.9 | 1 → 11.0000/15.5000；4 → 11.2000/15.6000；16 → 21.8000/21.9000；64 → 96.7000/97.1000；256 → 355.0000/351.5000 | [两种作者窗口](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L143-L157) |

## K-last 与 V-last 的状态布局

一次 decode 的 T=1，下面两份原件固定 K=128、V=128 和各自的 query/value 头数，并在同一个 N 上比较两种状态布局。H20-3e、H=8 的 N=1 时 v-last/k-last 为 32.2/30.9 µs；N=256 则为 2,145.1/1,767.8 µs。这个差值属于同一实现族的布局改动，不能归因给一次特定内存指令。

| 作者 GPU / CUDA | H / HV / K / V | N → v-last / k-last（µs） | 原出处 |
|---|---|---|---|
| <a id="layout-nvidia-gb200-13-0-32"></a>NVIDIA GB200, CUDA 13.0 | 32 / 128 / 128 / 128 | 1 → 52.2000/50.2000；4 → 58.5000/54.6000；8 → 54.1000/50.9000；16 → 73.6000/64.6000；32 → 130.8000/112.3000；64 → 252.8000/220.7000；128 → 466.9000/391.1000；256 → 901.7000/758.2000 | [原布局对照](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L65-L72) |
| <a id="layout-nvidia-gb200-13-0-64"></a>NVIDIA GB200, CUDA 13.0 | 64 / 128 / 128 / 128 | 1 → 52.1000/52.4000；4 → 56.8000/52.6000；8 → 46.9000/45.7000；16 → 67.9000/59.2000；32 → 130.9000/113.8000；64 → 240.1000/201.1000；128 → 458.7000/382.8000；256 → 892.3000/743.5000 | [原布局对照](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L106-L113) |
| <a id="layout-nvidia-gb200-13-0-8"></a>NVIDIA GB200, CUDA 13.0 | 8 / 128 / 128 / 128 | 1 → 51.8000/51.0000；4 → 58.6000/54.4000；8 → 51.2000/49.4000；16 → 70.5000/61.1000；32 → 136.0000/119.1000；64 → 262.0000/230.1000；128 → 500.0000/424.3000；256 → 975.9000/833.1000 | [原布局对照](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_GB200.md#L24-L31) |
| <a id="layout-nvidia-h20-3e-12-8-32"></a>NVIDIA H20-3e, CUDA 12.8 | 32 / 128 / 128 / 128 | 1 → 32.6000/31.2000；4 → 39.4000/33.4000；8 → 76.2000/62.8000；16 → 135.0000/109.6000；32 → 287.0000/217.2000；64 → 522.8000/412.4000；128 → 1022.1000/813.3000；256 → 2009.9000/1771.5000 | [原布局对照](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L65-L72) |
| <a id="layout-nvidia-h20-3e-12-8-64"></a>NVIDIA H20-3e, CUDA 12.8 | 64 / 128 / 128 / 128 | 1 → 32.7000/31.5000；4 → 39.2000/33.2000；8 → 72.7000/59.1000；16 → 144.9000/111.9000；32 → 259.1000/203.6000；64 → 502.3000/404.8000；128 → 990.7000/805.6000；256 → 1973.7000/1804.7000 | [原布局对照](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L106-L113) |
| <a id="layout-nvidia-h20-3e-12-8-8"></a>NVIDIA H20-3e, CUDA 12.8 | 8 / 128 / 128 / 128 | 1 → 32.2000/30.9000；4 → 38.9000/33.3000；8 → 73.4000/59.5000；16 → 138.7000/110.4000；32 → 286.4000/225.9000；64 → 525.0000/425.5000；128 → 1156.0000/863.2000；256 → 2145.1000/1767.8000 | [原布局对照](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_KDA_DECODE_H203E.md#L24-L31) |

## 固定序列长度和变长请求如何选参

同一 B 只改 T；同样的请求数与总 token 数只改长度分布。表中为 cuLA 原生实现的换算 µs，没有把另一种前端的排名当成硬件结论。某个变长分布用时间更长时，下一步在相同划分下检查末波与每组 tile 数。

| 作者 GPU / CUDA | 算子和测窗 | 固定条件 | T 或分布 → µs | 来源 |
|---|---|---|---|---|
| <a id="sweep-d4a29446f0"></a>NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=1 | 512 → 449.000；1024 → 445.000；4096 → 531.000；8192 → 984.000；16384 → 1883.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L17-L21) |
| <a id="sweep-5b76b13e16"></a>NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=2 | 512 → 460.000；1024 → 452.000；4096 → 990.000；8192 → 1899.000；16384 → 3766.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L22-L26) |
| <a id="sweep-d3a1775f34"></a>NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=4096 | uniform [409..415] avg=409 → 573.000；random [24..1201] avg=409 → 567.000；skewed [227..2053] avg=409 → 565.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L35-L37) |
| <a id="sweep-c2c6c2e5ff"></a>NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=4096 | uniform [204..220] avg=204 → 622.000；random [5..787] avg=204 → 606.000；skewed [107..2063] avg=204 → 586.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L38-L40) |
| <a id="sweep-86a60bc6f6"></a>NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=8192 | uniform [819..821] avg=819 → 1004.000；random [48..2401] avg=819 → 1024.000；skewed [455..4097] avg=819 → 1028.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L41-L43) |
| <a id="sweep-40d85041f1"></a>NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=8192 | uniform [409..421] avg=409 → 1052.000；random [9..1574] avg=409 → 1056.000；skewed [215..4107] avg=409 → 1061.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L44-L46) |
| <a id="sweep-b97f2b3b94"></a>NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=16384 | uniform [1638..1642] avg=1638 → 1915.000；random [95..4802] avg=1638 → 1916.000；skewed [910..8194] avg=1638 → 1916.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L47-L49) |
| <a id="sweep-edf7d1ddd8"></a>NVIDIA GB200 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=16384 | uniform [819..823] avg=819 → 1913.000；random [19..3147] avg=819 → 1937.000；skewed [431..8195] avg=819 → 1918.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L50-L52) |
| <a id="sweep-aaede51dda"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=1 | 1024 → 71.000；4096 → 157.000；8192 → 293.000；16384 → 563.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L69-L72) |
| <a id="sweep-233c1c3012"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=2 | 1024 → 62.000；4096 → 176.000；8192 → 328.000；16384 → 632.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L73-L76) |
| <a id="sweep-afea82b819"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=5 | 1020 → 85.000；2045 → 112.000；4095 → 164.000；8190 → 265.000；16380 → 465.000；32765 → 860.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L84-L89) |
| <a id="sweep-ffb5145ac6"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=8 | 1024 → 85.000；2048 → 113.000；4096 → 158.000；8192 → 243.000；16384 → 412.000；32768 → 759.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L90-L95) |
| <a id="sweep-cd25b864dd"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=10 | 1020 → 106.000；2040 → 135.000；4090 → 182.000；8190 → 267.000；16380 → 441.000；32760 → 791.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L96-L101) |
| <a id="sweep-4e92914892"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=12 | 1020 → 119.000；2040 → 146.000；4092 → 192.000；8184 → 278.000；16380 → 456.000；32760 → 796.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L102-L107) |
| <a id="sweep-56a1f28a21"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=16 | 1024 → 124.000；2048 → 151.000；4096 → 189.000；8192 → 270.000；16384 → 426.000；32768 → 743.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L108-L113) |
| <a id="sweep-4b30a1f76f"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=20 | 1020 → 164.000；2040 → 193.000；4080 → 236.000；8180 → 320.000；16380 → 483.000；32760 → 806.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L114-L119) |
| <a id="sweep-c3a229b207"></a>NVIDIA GB200 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=25 | 1000 → 194.000；2025 → 223.000；4075 → 262.000；8175 → 350.000；16375 → 522.000；32750 → 836.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200.md#L120-L125) |
| <a id="sweep-48b4214a35"></a>NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=1 | 512 → 604.000；1024 → 571.000；4096 → 564.000；8192 → 1026.000；16384 → 1965.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L17-L21) |
| <a id="sweep-22e68968b9"></a>NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=2 | 512 → 555.000；1024 → 562.000；4096 → 1034.000；8192 → 1978.000；16384 → 3877.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L22-L26) |
| <a id="sweep-997c74fc41"></a>NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=4096 | uniform [409..415] avg=409 → 600.000；random [24..1201] avg=409 → 587.000；skewed [227..2053] avg=409 → 590.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L35-L37) |
| <a id="sweep-cb93098199"></a>NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=4096 | uniform [204..220] avg=204 → 649.000；random [5..787] avg=204 → 634.000；skewed [107..2063] avg=204 → 608.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L38-L40) |
| <a id="sweep-05d43a1632"></a>NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=8192 | uniform [819..821] avg=819 → 1045.000；random [48..2401] avg=819 → 1070.000；skewed [455..4097] avg=819 → 1068.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L41-L43) |
| <a id="sweep-2662a327fe"></a>NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=8192 | uniform [409..421] avg=409 → 1095.000；random [9..1574] avg=409 → 1097.000；skewed [215..4107] avg=409 → 1101.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L44-L46) |
| <a id="sweep-0633887e59"></a>NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=16384 | uniform [1638..1642] avg=1638 → 1988.000；random [95..4802] avg=1638 → 1990.000；skewed [910..8194] avg=1638 → 2000.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L47-L49) |
| <a id="sweep-3044b57f60"></a>NVIDIA GB200 / 13.0 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=16384 | uniform [819..823] avg=819 → 1998.000；random [19..3147] avg=819 → 2023.000；skewed [431..8195] avg=819 → 2001.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L50-L52) |
| <a id="sweep-376e604371"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=1 | 1024 → 73.000；4096 → 157.000；8192 → 292.000；16384 → 563.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L69-L72) |
| <a id="sweep-f1dcbd30d5"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=2 | 1024 → 68.000；4096 → 176.000；8192 → 327.000；16384 → 632.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L73-L76) |
| <a id="sweep-81d4e0a84c"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=5 | 1020 → 95.000；2045 → 112.000；4095 → 164.000；8190 → 266.000；16380 → 464.000；32765 → 860.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L84-L89) |
| <a id="sweep-44a005b017"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=8 | 1024 → 96.000；2048 → 111.000；4096 → 157.000；8192 → 241.000；16384 → 412.000；32768 → 757.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L90-L95) |
| <a id="sweep-6764b48e73"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=10 | 1020 → 105.000；2040 → 133.000；4090 → 180.000；8190 → 266.000；16380 → 440.000；32760 → 789.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L96-L101) |
| <a id="sweep-e40be8689c"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=12 | 1020 → 118.000；2040 → 142.000；4092 → 189.000；8184 → 280.000；16380 → 454.000；32760 → 795.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L102-L107) |
| <a id="sweep-d1645ed14b"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=16 | 1024 → 121.000；2048 → 149.000；4096 → 188.000；8192 → 267.000；16384 → 424.000；32768 → 742.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L108-L113) |
| <a id="sweep-e64e880965"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=20 | 1020 → 162.000；2040 → 191.000；4080 → 235.000；8180 → 319.000；16380 → 481.000；32760 → 804.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L114-L119) |
| <a id="sweep-a1b3cb6db4"></a>NVIDIA GB200 / 13.0 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=25 | 1000 → 193.000；2025 → 223.000；4075 → 260.000；8175 → 349.000；16375 → 520.000；32750 → 834.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB200_CUDA_130.md#L120-L125) |
| <a id="sweep-703b92b66c"></a>NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=1 | 512 → 300.000；1024 → 294.000；4096 → 556.000；8192 → 1027.000；16384 → 1969.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L17-L21) |
| <a id="sweep-102e29ffab"></a>NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Fixed-Length (H=64, D=128, bf16) | B=2 | 512 → 294.000；1024 → 312.000；4096 → 1030.000；8192 → 1975.000；16384 → 3870.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L22-L26) |
| <a id="sweep-e2c2933215"></a>NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=4096 | uniform [409..415] avg=409 → 593.000；random [24..1201] avg=409 → 587.000；skewed [227..2053] avg=409 → 583.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L35-L37) |
| <a id="sweep-72c31492e0"></a>NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=4096 | uniform [204..220] avg=204 → 652.000；random [5..787] avg=204 → 632.000；skewed [107..2063] avg=204 → 617.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L38-L40) |
| <a id="sweep-5508cd80fb"></a>NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=8192 | uniform [819..821] avg=819 → 1046.000；random [48..2401] avg=819 → 1061.000；skewed [455..4097] avg=819 → 1068.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L41-L43) |
| <a id="sweep-d9ce07cb2b"></a>NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=8192 | uniform [409..421] avg=409 → 1110.000；random [9..1574] avg=409 → 1101.000；skewed [215..4107] avg=409 → 1099.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L44-L46) |
| <a id="sweep-cbc91f653e"></a>NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=10，总 T=16384 | uniform [1638..1642] avg=1638 → 1989.000；random [95..4802] avg=1638 → 1998.000；skewed [910..8194] avg=1638 → 1995.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L47-L49) |
| <a id="sweep-b145da5f56"></a>NVIDIA GB300 / 12.9 | KDA (Kimi Delta Attention) / Variable-Length (H=64, D=128, bf16) | 请求=20，总 T=16384 | uniform [819..823] avg=819 → 2007.000；random [19..3147] avg=819 → 2029.000；skewed [431..8195] avg=819 → 2006.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L50-L52) |
| <a id="sweep-64c1e8ad23"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=1 | 1024 → 51.000；4096 → 156.000；8192 → 293.000；16384 → 568.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L69-L72) |
| <a id="sweep-3b28382efc"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Prefill (H=64, D=128, bf16) | B=2 | 1024 → 58.000；4096 → 173.000；8192 → 327.000；16384 → 636.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L73-L76) |
| <a id="sweep-e1301e9b09"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=5 | 1020 → 73.000；2045 → 102.000；4095 → 152.000；8190 → 252.000；16380 → 454.000；32765 → 855.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L84-L89) |
| <a id="sweep-2a1348a650"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=8 | 1024 → 73.000；2048 → 98.000；4096 → 143.000；8192 → 229.000；16384 → 403.000；32768 → 755.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L90-L95) |
| <a id="sweep-459ac1cef5"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=10 | 1020 → 91.000；2040 → 119.000；4090 → 164.000；8190 → 249.000；16380 → 423.000；32760 → 772.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L96-L101) |
| <a id="sweep-f9a271a74f"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=12 | 1020 → 104.000；2040 → 127.000；4092 → 176.000；8184 → 259.000；16380 → 434.000；32760 → 779.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L102-L107) |
| <a id="sweep-49cad5108b"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=16 | 1024 → 103.000；2048 → 133.000；4096 → 170.000；8192 → 247.000；16384 → 408.000；32768 → 732.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L108-L113) |
| <a id="sweep-5f9ef8d5b2"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=20 | 1020 → 140.000；2040 → 169.000；4080 → 214.000；8180 → 295.000；16380 → 455.000；32760 → 787.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L114-L119) |
| <a id="sweep-fe7c88a599"></a>NVIDIA GB300 / 12.9 | Lightning Attention / Variable-Length (H=64, D=128, bf16) | 请求=25 | 1000 → 166.000；2025 → 196.000；4075 → 234.000；8175 → 322.000；16375 → 490.000；32750 → 813.000 | [原工况](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_GB300.md#L120-L125) |

[返回注意力实现 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

<a id="b200-fp4-tuning"></a>

### B200 样例中开启 autotune，三个 FP4 后端是否都变快？

FlashInfer 0.6.2 在 NVIDIA_B200 上的两条命令只切换 autotune。两者 M/N/K=512/1024/7168，NVFP4、128×4 SF layout、BF16 输出，A、B 的 uint8 末维均为 3584。CSV 中位数从 ms 换成 µs 后，cuDNN 为 9.152→9.1355，CUTLASS 为 10.176→9.936，TRT-LLM 为 11.840→14.048。这个形状的最后一项增加约 18.65%。样例 stdout 的三位小数会让前两条 cuDNN 时间都显示 0.009 ms，须用同行 CSV 计算。原 std 描述各自样本波动，细小的中位数差还需要独立重复；TB/s 是 benchmark 算量，DRAM 硬件计数另取同次报告。[同形状及两次真实运行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L143-L166) · [完整精度的六行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.csv#L20-L25)。

<!-- end b200-fp4-tuning -->

<a id="b200-prefill-length"></a>

### 同标称 1024 的 paged 与 ragged prefill，可以用同一个有效长度吗？

B200 的 Llama paged 例为 B=1、Q/KV heads=64/8、D=128、BF16 causal、page size=16。随机实际长度为 103，KV 有 7 个有效页索引。fa2、cuDNN、trtllm-gen 各得 11.616、20.448、10.416 µs；fa3 被版本对 CC 10.0 的检查跳过。ragged 的 DeepSeek 例是 B=16、Q/KV heads=128/128、QK/VO 维度=192/128，平均实际长度 327，fa2/CUTLASS/cuDNN 得 507.7125/515.7455/291.505 µs。它们的工作量不同。原命令允许 refcheck 的结果不匹配后继续运行；先核具体样本的输出，再用这些窗口比较后端。该版还把旧名 trtllm-gen-native 重定向到 trtllm-native。[paged 的 shape、索引和警告](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L3-L27) · [ragged 的请求条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L29-L51)。

<!-- end b200-prefill-length -->

<a id="b200-rejected"></a>

### 运行命令后没有 PERF，是零时长还是参数被拒绝？

B200 样例有三次输入合同错误。一个 MoE 路径给了 FP32 routing_logits，而后端要求 BF16；两次 RoPE 的 cos_sin_cache 需要 FP32，其中一次使用 interleave，输入 Q/K 用 BF16，另一组用 FP16。修复应针对报错的那一项；只有新运行确实给出 PERF 才能比较时长。[MoE 类型错误](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L224-L238) · [两份 RoPE 错误](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L1116-L1140)。

<!-- end b200-rejected -->

<a id="laptop-stages"></a>

### 同一份 attention 的第二个 stage 会改变哪一种 split 的时间？

RTX 3080 Laptop 的这些作者命令均热身 1 次、计 10 次。普通 split-Q 和让 Q/K/V 共用 shared 的 split-Q，在 D=64 下改变 stage 后的方向可以不同。D=512 的标题写 H=48，实际命令和打印配置都为 H=8，表里取后两者。要检验误差需从 reference 比对全张量。

| 实际配置 | 实现 | 一级 ms | 二级 ms | 原证 |
|---|---|---|---|---|
| B=1, H=8, N=8192, D=64 | mma(split-q+stage1/2) | 3.462291 | 3.658915 | [同窗](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L145-L146) |
| B=1, H=8, N=8192, D=64 | mma(split-q+share-qkv+stage1/2) | 2.551699 | 2.532172 | [同窗](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L147-L148) |
| B=1, H=48, N=8192, D=64 | mma(split-q+stage1/2) | 23.505139 | 24.225831 | [同窗](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L162-L163) |
| B=1, H=48, N=8192, D=64 | mma(split-q+share-qkv+stage1/2) | 17.338157 | 17.652464 | [同窗](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L164-L165) |
| B=1, H=8, N=8192, D=512 | mma(split-q+tiling-qk+stage1/2) | 48.775554 | 47.503424 | [同窗](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/flash-attn/README.md#L175-L176) |

<!-- end laptop-stages -->

<a id="wrong-transpose"></a>

### 实现打印了时长，如何先排除数值错误？

LeetCUDA 转置示例的 16 个 out_original 时间行都打印 validate False：它们保留的是原矩阵，不能当成验证通过的转置。非方阵可用 A[i,j]=i×N+j 检查 B[j,i]，同时核输出尺寸与所有哨兵。在另一份 GELU 例，S=2048、K=4096 的首个 FP16 输出，标量/x2 与 torch 是 −0.08197021，而 x8 及 pack 是 −0.08251953。作者只展示部分元素；若只据时间选实现会漏掉这个差异。[转置的负对照](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/mat-transpose/README.md#L40-L53) · [GELU 的实际输出](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/gelu/README.md#L23-L37)。

<!-- end wrong-transpose -->

<a id="h200-fused-kda"></a>

### H200 的 KDA fused forward 对短序列和长序列收益相同吗？

cuLA 作者 H200、BF16、H=64、D=128 这份表给出相同输入下 FLA 参考和 fused 候选的毫秒数。固定 B=1 时，T=512 为 0.556/0.224，T=16384 为 3.576/3.492。变长时序列总长相同，分布仍会改变候选时长；每个工况保留最短和最长请求。比较仅适用于此作者的实现和时窗。

| 实际输入 | 工作量 → 参考 / fused (ms) | 固定原表 |
|---|---|---|
| 固定 B=1 | T=512 → 0.556/0.224；T=1024 → 0.581/0.248；T=4096 → 0.936/0.896；T=8192 → 1.810/1.754；T=16384 → 3.576/3.492 | [原表](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L19-L23) |
| 固定 B=2 | T=512 → 0.567/0.226；T=1024 → 0.585/0.315；T=4096 → 1.815/1.170；T=8192 → 3.576/2.283；T=16384 → 7.115/4.408 | [原表](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L24-L28) |
| 变长 10 请求，总 T=4096，平均 409 | uniform [409..415] → 1.019/0.707；random [24..1201] → 1.013/0.669；skewed [227..2053] → 1.010/0.681 | [原表](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L34-L36) |
| 变长 20 请求，总 T=4096，平均 204 | uniform [204..220] → 1.098/0.932；random [5..787] → 1.074/0.748；skewed [107..2063] → 1.048/0.732 | [原表](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L37-L39) |
| 变长 10 请求，总 T=8192，平均 819 | uniform [819..821] → 1.851/1.174；random [48..2401] → 1.890/1.217；skewed [455..4097] → 1.905/1.225 | [原表](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L40-L42) |
| 变长 20 请求，总 T=8192，平均 409 | uniform [409..421] → 1.960/1.406；random [9..1574] → 1.953/1.290；skewed [215..4107] → 1.957/1.300 | [原表](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L43-L45) |
| 变长 10 请求，总 T=16384，平均 1638 | uniform [1638..1642] → 3.642/2.162；random [95..4802] → 3.609/2.279；skewed [910..8194] → 3.625/2.354 | [原表](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L46-L48) |
| 变长 20 请求，总 T=16384，平均 819 | uniform [819..823] → 3.644/2.320；random [19..3147] → 3.681/2.293；skewed [431..8195] → 3.634/2.371 | [原表](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/BENCHMARK_H200.md#L49-L51) |

<!-- end h200-fused-kda -->

<a id="b200-graph-fallback"></a>

### 请求了 graph 或给了旧后端名，这份 B200 样例实际走了哪条路？

NVFP4 量化在 BF16、M=1024、K=4096、global_scale=1 下，128×4、8×4、128×4+PDL 的中位分别为 7.9835、8.000、8.031 µs。启用 shuffle 得 3708.8235 µs：CSV 的 no_cuda_graph 仍为 False，但 stdout 明示这条路径禁用 graph。该差值同时含路径和计时方式变化，不能当成 shuffle 的单指令开销。M=2048、K=8192 的 128×4 另得 13.8085 µs。[每次命令、shape 与实际回退](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L722-L785)。

同一套件的 paged decode 是 B=16、平均有效 KV 长度 501，五个后端 fa2/fa2_tc/cuDNN/trtllm-gen/trtllm-native 的中位数分别为 50.480/21.8245/15.152/13.504/13.488 µs。旧别名在运行中提示将改名。MLA 的 Q 则拆为 512 个 NoPE 与 64 个 RoPE 分量，page size=32。fa3 因 CC 10.0 被跳过，只得到 native 与 fa2 的 24.3205/39.1525 µs。两种 wrapper 的参数和可用后端要分别核。[两个 decode 的参数、告警与有效后端](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/samples/sample_testlist_output.txt#L52-L100)。

<!-- end b200-graph-fallback -->
