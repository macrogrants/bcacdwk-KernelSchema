# 拷贝 · 按在途数据量与 stage 数查三轮结果

GPU 为 NVIDIA B300 SXM6 AC。按相同方法、stage 与在途 KiB/SM 比较。useful_bytes 按逻辑 payload 计，kernel_time_ms 是包住整个 kernel 的 CUDA event，二者在单样本内相除得到 GB/s。 每轮有 30 个样本。各量先分别取当轮中位，再平均三轮；同一次计算在作者显示列和重算列的舍入差异保留。[Moral 固定数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) [返回主题](memory.md#ldgsts-tma) · [Wiki 入口](../../../README.md)

## 拷贝 · 按在途数据量与 stage 数查三轮结果 · 各方法的载荷、时长和逻辑带宽

| 实验配置 | 物理量 | 三轮中位的平均 | 第 1 / 2 / 3 轮中位（同单位） | 原作者列或复算 |
| --- | --- | --- | --- | --- |
| <a id="ldgsts-2-16-useful-bytes"></a>ldgsts · 2 stages，16 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-2-16-kernel-time-ms"></a>ldgsts · 2 stages，16 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 5.518458667 ms | 5.519584000 / 5.516672000 / 5.519120000 | 按发布原样本重算 |
| <a id="ldgsts-2-16-effective-gbps"></a>ldgsts · 2 stages，16 KiB/SM | 整核逻辑带宽 · effective_gbps | 3121.525209333 GB/s | 3120.888589500 / 3122.536095000 / 3121.150943500 | mean_gbps = 3121.525209；原汇总 3121.5252093333334；第1轮 3120.8885895000003 · `analysis/memory_paths.csv:2` |
| <a id="tma-2-16-useful-bytes"></a>tma · 2 stages，16 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-2-16-kernel-time-ms"></a>tma · 2 stages，16 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 5.679712000 ms | 5.678416000 / 5.681360000 / 5.679360000 | 按发布原样本重算 |
| <a id="tma-2-16-effective-gbps"></a>tma · 2 stages，16 KiB/SM | 整核逻辑带宽 · effective_gbps | 3032.901522667 GB/s | 3033.593614500 / 3032.021648000 / 3033.089305500 | mean_gbps = 3032.901523；原汇总 3032.9015226666666 · `analysis/memory_paths.csv:3` |
| <a id="ldgsts-2-32-useful-bytes"></a>ldgsts · 2 stages，32 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-2-32-kernel-time-ms"></a>ldgsts · 2 stages，32 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 3.339573333 ms | 3.339776000 / 3.339024000 / 3.339920000 | 按发布原样本重算 |
| <a id="ldgsts-2-32-effective-gbps"></a>ldgsts · 2 stages，32 KiB/SM | 整核逻辑带宽 · effective_gbps | 5158.146048500 GB/s | 5157.833046000 / 5158.994462500 / 5157.610637000 | mean_gbps = 5158.146048 · `analysis/memory_paths.csv:4` |
| <a id="tma-2-32-useful-bytes"></a>tma · 2 stages，32 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-2-32-kernel-time-ms"></a>tma · 2 stages，32 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 3.416677333 ms | 3.416240000 / 3.417344000 / 3.416448000 | 按发布原样本重算 |
| <a id="tma-2-32-effective-gbps"></a>tma · 2 stages，32 KiB/SM | 整核逻辑带宽 · effective_gbps | 5041.742477833 GB/s | 5042.387894000 / 5040.758747000 / 5042.080792500 | mean_gbps = 5041.742478；原汇总 5041.742477833333；第1轮 5042.3878939999995 · `analysis/memory_paths.csv:5` |
| <a id="ldgsts-2-64-useful-bytes"></a>ldgsts · 2 stages，64 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-2-64-kernel-time-ms"></a>ldgsts · 2 stages，64 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 2.478133333 ms | 2.479136000 / 2.478752000 / 2.476512000 | 按发布原样本重算 |
| <a id="ldgsts-2-64-effective-gbps"></a>ldgsts · 2 stages，64 KiB/SM | 整核逻辑带宽 · effective_gbps | 6951.204125333 GB/s | 6948.391132500 / 6949.467812000 / 6955.753431500 | mean_gbps = 6951.204125；原汇总 6951.204125333333；第3轮 6955.753431499999 · `analysis/memory_paths.csv:6` |
| <a id="tma-2-64-useful-bytes"></a>tma · 2 stages，64 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-2-64-kernel-time-ms"></a>tma · 2 stages，64 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 2.477061333 ms | 2.476576000 / 2.476944000 / 2.477664000 | 按发布原样本重算 |
| <a id="tma-2-64-effective-gbps"></a>tma · 2 stages，64 KiB/SM | 整核逻辑带宽 · effective_gbps | 6954.211047000 GB/s | 6955.573646000 / 6954.540250000 / 6952.519245000 | mean_gbps = 6954.211047；第3轮 6952.5192449999995 · `analysis/memory_paths.csv:7` |
| <a id="ldgsts-4-16-useful-bytes"></a>ldgsts · 4 stages，16 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-4-16-kernel-time-ms"></a>ldgsts · 4 stages，16 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 5.341301333 ms | 5.341648000 / 5.342080000 / 5.340176000 | 按发布原样本重算 |
| <a id="ldgsts-4-16-effective-gbps"></a>ldgsts · 4 stages，16 KiB/SM | 整核逻辑带宽 · effective_gbps | 3225.058137167 GB/s | 3224.848767500 / 3224.588030000 / 3225.737614000 | mean_gbps = 3225.058137；原汇总 3225.0581371666667；第3轮 3225.7376139999997 · `analysis/memory_paths.csv:8` |
| <a id="tma-4-16-useful-bytes"></a>tma · 4 stages，16 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-4-16-kernel-time-ms"></a>tma · 4 stages，16 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 7.196437333 ms | 7.199728000 / 7.200048000 / 7.189536000 | 按发布原样本重算 |
| <a id="tma-4-16-effective-gbps"></a>tma · 4 stages，16 KiB/SM | 整核逻辑带宽 · effective_gbps | 2393.686404833 GB/s | 2392.591289500 / 2392.484888000 / 2395.983037000 | mean_gbps = 2393.686405；原汇总 2393.686404833333 · `analysis/memory_paths.csv:9` |
| <a id="ldgsts-4-32-useful-bytes"></a>ldgsts · 4 stages，32 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-4-32-kernel-time-ms"></a>ldgsts · 4 stages，32 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 3.363061333 ms | 3.363616000 / 3.362032000 / 3.363536000 | 按发布原样本重算 |
| <a id="ldgsts-4-32-effective-gbps"></a>ldgsts · 4 stages，32 KiB/SM | 整核逻辑带宽 · effective_gbps | 5122.121143333 GB/s | 5121.276208500 / 5123.689175500 / 5121.398046000 | mean_gbps = 5122.121143；原汇总 5122.121143333333；第1轮 5121.2762084999995 · `analysis/memory_paths.csv:10` |
| <a id="tma-4-32-useful-bytes"></a>tma · 4 stages，32 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-4-32-kernel-time-ms"></a>tma · 4 stages，32 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 3.688410667 ms | 3.689552000 / 3.686016000 / 3.689664000 | 按发布原样本重算 |
| <a id="tma-4-32-effective-gbps"></a>tma · 4 stages，32 KiB/SM | 整核逻辑带宽 · effective_gbps | 4670.307043833 GB/s | 4668.861359500 / 4673.340203000 / 4668.719569000 | mean_gbps = 4670.307044；原汇总 4670.307043833333；第1轮 4668.861359500001；第3轮 4668.719569000001 · `analysis/memory_paths.csv:11` |
| <a id="ldgsts-4-64-useful-bytes"></a>ldgsts · 4 stages，64 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-4-64-kernel-time-ms"></a>ldgsts · 4 stages，64 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 2.452432000 ms | 2.452368000 / 2.454016000 / 2.450912000 | 按发布原样本重算 |
| <a id="ldgsts-4-64-effective-gbps"></a>ldgsts · 4 stages，64 KiB/SM | 整核逻辑带宽 · effective_gbps | 7024.052537667 GB/s | 7024.233942500 / 7019.516882000 / 7028.406788500 | mean_gbps = 7024.052538；原汇总 7024.0525376666665 · `analysis/memory_paths.csv:12` |
| <a id="tma-4-64-useful-bytes"></a>tma · 4 stages，64 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-4-64-kernel-time-ms"></a>tma · 4 stages，64 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 2.474640000 ms | 2.477376000 / 2.473104000 / 2.473440000 | 按发布原样本重算 |
| <a id="tma-4-64-effective-gbps"></a>tma · 4 stages，64 KiB/SM | 整核逻辑带宽 · effective_gbps | 6961.019533000 GB/s | 6953.327488500 / 6965.338509000 / 6964.392601500 | mean_gbps = 6961.019533；第2轮 6965.338508999999 · `analysis/memory_paths.csv:13` |
| <a id="ldgsts-8-16-useful-bytes"></a>ldgsts · 8 stages，16 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-8-16-kernel-time-ms"></a>ldgsts · 8 stages，16 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 8.608672000 ms | 8.614528000 / 8.599248000 / 8.612240000 | 按发布原样本重算 |
| <a id="ldgsts-8-16-effective-gbps"></a>ldgsts · 8 stages，16 KiB/SM | 整核逻辑带宽 · effective_gbps | 2001.007483667 GB/s | 1999.645967500 / 2003.199195000 / 2000.177288500 | mean_gbps = 2001.007484；原汇总 2001.0074836666668；第2轮 2003.1991950000001 · `analysis/memory_paths.csv:14` |
| <a id="tma-8-16-useful-bytes"></a>tma · 8 stages，16 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-8-16-kernel-time-ms"></a>tma · 8 stages，16 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 14.333706667 ms | 14.338144000 / 14.337808000 / 14.325168000 | 按发布原样本重算 |
| <a id="tma-8-16-effective-gbps"></a>tma · 8 stages，16 KiB/SM | 整核逻辑带宽 · effective_gbps | 1201.783304333 GB/s | 1201.411156500 / 1201.439325500 / 1202.499431000 | mean_gbps = 1201.783304；原汇总 1201.7833043333333 · `analysis/memory_paths.csv:15` |
| <a id="ldgsts-8-32-useful-bytes"></a>ldgsts · 8 stages，32 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-8-32-kernel-time-ms"></a>ldgsts · 8 stages，32 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 4.687306667 ms | 4.688016000 / 4.687568000 / 4.686336000 | 按发布原样本重算 |
| <a id="ldgsts-8-32-effective-gbps"></a>ldgsts · 8 stages，32 KiB/SM | 整核逻辑带宽 · effective_gbps | 3675.033072333 GB/s | 3674.476768500 / 3674.828123000 / 3675.794325500 | mean_gbps = 3675.033072；原汇总 3675.0330723333336；第2轮 3674.8281230000002 · `analysis/memory_paths.csv:16` |
| <a id="tma-8-32-useful-bytes"></a>tma · 8 stages，32 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-8-32-kernel-time-ms"></a>tma · 8 stages，32 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 7.177269333 ms | 7.177760000 / 7.177136000 / 7.176912000 | 按发布原样本重算 |
| <a id="tma-8-32-effective-gbps"></a>tma · 8 stages，32 KiB/SM | 整核逻辑带宽 · effective_gbps | 2400.078086500 GB/s | 2399.914013500 / 2400.122648500 / 2400.197597500 | mean_gbps = 2400.078086；原汇总 2400.0780864999997；第2轮 2400.1226484999997；第3轮 2400.1975974999996 · `analysis/memory_paths.csv:17` |
| <a id="ldgsts-8-64-useful-bytes"></a>ldgsts · 8 stages，64 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="ldgsts-8-64-kernel-time-ms"></a>ldgsts · 8 stages，64 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 2.571504000 ms | 2.571408000 / 2.571472000 / 2.571632000 | 按发布原样本重算 |
| <a id="ldgsts-8-64-effective-gbps"></a>ldgsts · 8 stages，64 KiB/SM | 整核逻辑带宽 · effective_gbps | 6698.806072833 GB/s | 6699.056046500 / 6698.889318500 / 6698.472853500 | mean_gbps = 6698.806073；原汇总 6698.806072833333；第3轮 6698.4728534999995 · `analysis/memory_paths.csv:18` |
| <a id="tma-8-64-useful-bytes"></a>tma · 8 stages，64 KiB/SM | 整核逻辑载荷 · useful_bytes | 17226006528.000000000 B | 17226006528.000000000 / 17226006528.000000000 / 17226006528.000000000 | 按发布原样本重算 |
| <a id="tma-8-64-kernel-time-ms"></a>tma · 8 stages，64 KiB/SM | 整核 CUDA event 时间 · kernel_time_ms | 3.587952000 ms | 3.587728000 / 3.588288000 / 3.587840000 | 按发布原样本重算 |
| <a id="tma-8-64-effective-gbps"></a>tma · 8 stages，64 KiB/SM | 整核逻辑带宽 · effective_gbps | 4801.069504000 GB/s | 4801.369278000 / 4800.619916500 / 4801.219317500 | mean_gbps = 4801.069504 · `analysis/memory_paths.csv:19` |

## 与主测量相关的离散度和对照 · 三轮的离散度和独立比值

| 配置 | 三个 campaign 中位的样本标准差 | 独立的计数或组间比值 | 分析表原行 |
| --- | --- | --- | --- |
| <a id="v-4136e3a43bf9"></a>ldgsts-2-16 | 0.8852258348200697 GB/s | 另一 counter campaign 的 DRAM/有用字节 = 1.000040 | `analysis/memory_paths.csv:2` |
| <a id="v-b30d48be70ec"></a>tma-2-16 | 0.802630963551572 GB/s | 另一 counter campaign 的 DRAM/有用字节 = 1.000032 | `analysis/memory_paths.csv:3` |
| <a id="v-1ba2c37455f1"></a>ldgsts-2-32 | 0.7431158572977081 GB/s | 此配置未列 | `analysis/memory_paths.csv:4` |
| <a id="v-fe39faf7009f"></a>tma-2-32 | 0.8656630968011608 GB/s | 此配置未列 | `analysis/memory_paths.csv:5` |
| <a id="v-c0a830146154"></a>ldgsts-2-64 | 3.976424227239985 GB/s | 此配置未列 | `analysis/memory_paths.csv:6` |
| <a id="v-9acd915ddb0b"></a>tma-2-64 | 1.5535837050534524 GB/s | 此配置未列 | `analysis/memory_paths.csv:7` |
| <a id="v-b0315b63481e"></a>ldgsts-4-16 | 0.6027126896406638 GB/s | 此配置未列 | `analysis/memory_paths.csv:8` |
| <a id="v-a61d894b19b8"></a>tma-4-16 | 1.989653186242874 GB/s | 此配置未列 | `analysis/memory_paths.csv:9` |
| <a id="v-022d67bb4dee"></a>ldgsts-4-32 | 1.3593214303016619 GB/s | 另一 counter campaign 的 DRAM/有用字节 = 1.000004 | `analysis/memory_paths.csv:10` |
| <a id="v-79ddb501f016"></a>tma-4-32 | 2.627749423788386 GB/s | 另一 counter campaign 的 DRAM/有用字节 = 1.000005 | `analysis/memory_paths.csv:11` |
| <a id="v-ac06a7571595"></a>ldgsts-4-64 | 4.447728654027279 GB/s | 此配置未列 | `analysis/memory_paths.csv:12` |
| <a id="v-3f48a433c840"></a>tma-4-64 | 6.6782742300776725 GB/s | 此配置未列 | `analysis/memory_paths.csv:13` |
| <a id="v-d5e0dc8b5d91"></a>ldgsts-8-16 | 1.9165788342139083 GB/s | 此配置未列 | `analysis/memory_paths.csv:14` |
| <a id="v-ea27841c4967"></a>tma-8-16 | 0.6203437959499012 GB/s | 此配置未列 | `analysis/memory_paths.csv:15` |
| <a id="v-d9a715dd19f5"></a>ldgsts-8-32 | 0.6822699494975987 GB/s | 此配置未列 | `analysis/memory_paths.csv:16` |
| <a id="v-1bf64f6117a5"></a>tma-8-32 | 0.14694999199378417 GB/s | 此配置未列 | `analysis/memory_paths.csv:17` |
| <a id="v-6d0bd3a4f137"></a>ldgsts-8-64 | 0.30037626333725453 GB/s | 另一 counter campaign 的 DRAM/有用字节 = 1.000025 | `analysis/memory_paths.csv:18` |
| <a id="v-f7f5a8be44b3"></a>tma-8-64 | 0.39650816890374524 GB/s | 另一 counter campaign 的 DRAM/有用字节 = 1.000056 | `analysis/memory_paths.csv:19` |
