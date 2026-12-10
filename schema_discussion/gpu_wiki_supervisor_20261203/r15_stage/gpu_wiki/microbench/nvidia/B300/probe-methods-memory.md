# 读访存探针的条件

按所需操作选择字段。对应的表给原条件、单位、测量或模型身份及固定版本出典。 [返回主题](memory.md#atomics) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## atomics的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-b16f6f0b0ebd"></a>data/idioms/atomics.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 atomic.jsonl, memory.md, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/atomics.md` `2` |
| <a id="v-4680940b31e7"></a>data/idioms/atomics.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/atomics.md` `3` |
| <a id="v-9b5b31382cff"></a>data/idioms/atomics.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/atomics.md` `4` |
| <a id="v-4854bc8da258"></a>data/idioms/atomics.md | 区分有返回、无返回、打包类型、内存层、作用域和地址争用。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, ptxas 13.2.51, ncu 2026.1, compute_103a]；[32/64, 2, 10.3, 148 SM, 126.5MB, 13.2, 13.2, 2026.1] | `get p:data/idioms/atomics.md` `8` |
| <a id="v-2802547f0bbc"></a>data/idioms/atomics.md | 整 MoE scatter 约 5%、GEMM 约 73% 均引自外部资料，非此探针分段实测。；[~5%, ~73%] | `get p:data/idioms/atomics.md` `54` |
| <a id="v-20d1695dbb0a"></a>data/idioms/atomics.md | 所试 B300 没有给出弱序违例的可重复观测，不能推导通用顺序保证。 | `get p:data/idioms/atomics.md` `55` |
| <a id="v-a1972eb1ff32"></a>data/idioms/atomics.md | cluster 作用域汇编可对应 STRONG.GPU，但此项目没用真实 cluster 验证语义。 | `get p:data/idioms/atomics.md` `56` |
| <a id="v-71da36cc5372"></a>data/idioms/atomics.md | 只有单卡，缺 NVLink 多卡 multicast reduce 实验。 | `get p:data/idioms/atomics.md` `57` |
| <a id="v-db0058cc8e2b"></a>data/idioms/atomics.md | 成对 F16/BF16 原子形式要求 noftz，无法构成同指令的 FTZ 对照。 | `get p:data/idioms/atomics.md` `58` |
| <a id="v-d0783f476647"></a>data/idioms/atomics.md | 13.x 内工具链稳定性已在 M014 核对。；[13.] | `get p:data/idioms/atomics.md` `59` |
| <a id="v-e8631a7a8797"></a>data/idioms/atomics.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/atomics.md` `63` |

## 缓存驻留与驱逐的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-e0b3b200cd06"></a>data/idioms/cache_control.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 cache_control.jsonl, memory.md, global_ld.jsonl, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/cache_control.md` `2` |
| <a id="v-94e5f3703b5d"></a>data/idioms/cache_control.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/cache_control.md` `3` |
| <a id="v-33711bb8d520"></a>data/idioms/cache_control.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/cache_control.md` `4` |
| <a id="v-800266be03f4"></a>data/idioms/cache_control.md | 跟踪缓存策略构造、预取、驱逐和驻留的层级及作用域。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, ncu 2026.1]；[126 MB, 79 MB, 128 MB, 13.2, 2026.1] | `get p:data/idioms/cache_control.md` `8` |
| <a id="v-5bc8fe12e504"></a>data/idioms/cache_control.md | sm_103a 跨主要工具版本未在本族完成，已有 sm_100a 对照不能外推，且需区分 12.9 与更早版本。；[sm_103a, sm_100a]；[12., ≥12.9, 13., 12.9/13.0/13.1] | `get p:data/idioms/cache_control.md` `48` |
| <a id="v-e43e1a482cf7"></a>data/idioms/cache_control.md | 512 跳的链热身后在 L2，不能用来定纯 DRAM miss 的单 load 延迟。；[512] | `get p:data/idioms/cache_control.md` `49` |
| <a id="v-c3ecd6036447"></a>data/idioms/cache_control.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/cache_control.md` `53` |

## cp async bulk tensor的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-bbbdd556be5f"></a>data/idioms/cp_async_bulk_tensor.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 tma_bulk.jsonl, tma_prefetch.jsonl, memory.md, cluster_bulk.jsonl, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/cp_async_bulk_tensor.md` `2` |
| <a id="v-a4e68fecd885"></a>data/idioms/cp_async_bulk_tensor.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/cp_async_bulk_tensor.md` `3` |
| <a id="v-1ee72b8eb08c"></a>data/idioms/cp_async_bulk_tensor.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/cp_async_bulk_tensor.md` `4` |
| <a id="v-3c91ec76d007"></a>data/idioms/cp_async_bulk_tensor.md | 覆盖 TensorMap、tile/box、swizzle、事务完成、带宽和预取距离。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2]；[13.2, 580.105] | `get p:data/idioms/cp_async_bulk_tensor.md` `8` |
| <a id="v-d57a2d4aa3ee"></a>data/idioms/cp_async_bulk_tensor.md | 普通 STS 写到异步 MMA 的发布要求仍按 PTX；本机最紧窗口加删额外 fence 均 12/12 正确。；[CUDA 13.2]；[13.2, 12/12] | `get p:data/idioms/cp_async_bulk_tensor.md` `67` |
| <a id="v-3e55384fb1ff"></a>data/idioms/cp_async_bulk_tensor.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/cp_async_bulk_tensor.md` `71` |

## cp async legacy的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-4d442488fc33"></a>data/idioms/cp_async_legacy.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 cp_async.jsonl, memory.md, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/cp_async_legacy.md` `2` |
| <a id="v-f786370173c8"></a>data/idioms/cp_async_legacy.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/cp_async_legacy.md` `3` |
| <a id="v-2ee186213ddd"></a>data/idioms/cp_async_legacy.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/cp_async_legacy.md` `4` |
| <a id="v-743b9edd2d32"></a>data/idioms/cp_async_legacy.md | 按 copy 大小、补零、提交组、等待组和 L1 旁路解释传统 cp.async。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, ncu 2026.1, compute_103a]；[10.3, 148 SM, 126.5MB, 227KB, 13.2, 2026.1] | `get p:data/idioms/cp_async_legacy.md` `8` |
| <a id="v-19e2a5a6f66e"></a>data/idioms/cp_async_legacy.md | 原页此处自报本族范围内无另列缺项。 | `get p:data/idioms/cp_async_legacy.md` `47` |
| <a id="v-d731489f89b7"></a>data/idioms/cp_async_legacy.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/cp_async_legacy.md` `51` |

## SMEM 到 TMEM 的搬运的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-1d37c49dea85"></a>data/idioms/tcgen05_cp.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 tcgen05_cp.jsonl, memory.md, cross_ref.md 对应 cells。；[12, 18.5] | `get p:data/idioms/tcgen05_cp.md` `2` |
| <a id="v-efadc9670ec3"></a>data/idioms/tcgen05_cp.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_cp.md` `4` |
| <a id="v-3a1750254f00"></a>data/idioms/tcgen05_cp.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_cp.md` `5` |
| <a id="v-d317ece40a62"></a>data/idioms/tcgen05_cp.md | SMEM→TMEM 的数据布局、copy 形状、广播、完成、发起及带宽。 来源中的参数与具名操作见同一行的条件字段。；[NVIDIA B300, sm_103a, CUDA 13.2, nvcc V13.2.51, compute_103a]；[10.3, 148 SM, 13.2, 1/42/77/2024/555, 512 columns, 128, 4, 32] | `get p:data/idioms/tcgen05_cp.md` `10` |
| <a id="v-6b1b7c2e580f"></a>data/idioms/tcgen05_cp.md | copy 形态与 WS collector 消费的配对需按 WS 布局复核；普通 TS 主路线已验证。 | `get p:data/idioms/tcgen05_cp.md` `76` |
| <a id="v-6f6ad80d7fcd"></a>data/idioms/tcgen05_cp.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_cp.md` `80` |

## tcgen05 ld的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-88f680b95767"></a>data/idioms/tcgen05_ld.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 tcgen05_ldst.jsonl, memory.md, cross_ref.md 对应 cells。；[12, 38., 101] | `get p:data/idioms/tcgen05_ld.md` `2` |
| <a id="v-ffe927d368cd"></a>data/idioms/tcgen05_ld.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_ld.md` `3` |
| <a id="v-65208c90a05c"></a>data/idioms/tcgen05_ld.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_ld.md` `4` |
| <a id="v-20429bc0b8fa"></a>data/idioms/tcgen05_ld.md | TMEM 到寄存器的形状/列、lane 映射、打包、依赖延时及实际读带宽。 来源中的参数与具名操作见同一行的条件字段。；[nvcc 13.2.51, compute_103a, sm_103a]；[16b, 13.2] | `get p:data/idioms/tcgen05_ld.md` `8` |
| <a id="v-32c2913d051d"></a>data/idioms/tcgen05_ld.md | 仅对比了可用 ptxas 12.9/13.2，生成码相同，其他版本没有测试。；[ptxas 12.9]；[12.9/13.2] | `get p:data/idioms/tcgen05_ld.md` `79` |
| <a id="v-917f2d01766b"></a>data/idioms/tcgen05_ld.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_ld.md` `83` |

## tcgen05 shift的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-beb7da0cd18f"></a>data/idioms/tcgen05_shift.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_shift.md` `2` |
| <a id="v-a16b04db8f1e"></a>data/idioms/tcgen05_shift.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_shift.md` `3` |
| <a id="v-dab3c50d370d"></a>data/idioms/tcgen05_shift.md | 滑窗位移、分区边缘、完成渠道、卷积组合和资源干扰。 来源中的参数与具名操作见同一行的条件字段。；[compute_103a, sm_103a]；[1, 2, 8] | `get p:data/idioms/tcgen05_shift.md` `7` |
| <a id="v-9a17edeca3bd"></a>data/idioms/tcgen05_shift.md | collector/端口/吞吐问题在本族已有测试，端到端多级卷积加 TMA 的收益未测。；[3] | `get p:data/idioms/tcgen05_shift.md` `55` |
| <a id="v-1f4e7e5346a3"></a>data/idioms/tcgen05_shift.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_shift.md` `59` |

## tcgen05 st的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-7fc6537e13a0"></a>data/idioms/tcgen05_st.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 tcgen05_ldst.jsonl, memory.md, cross_ref.md 对应 cells。；[12, 16b] | `get p:data/idioms/tcgen05_st.md` `2` |
| <a id="v-33a9e15ff030"></a>data/idioms/tcgen05_st.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tcgen05_st.md` `3` |
| <a id="v-9ffb486599b8"></a>data/idioms/tcgen05_st.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tcgen05_st.md` `4` |
| <a id="v-81ae4f2e4dd9"></a>data/idioms/tcgen05_st.md | 寄存器到 TMEM 的布局和完成，按有效字节和尾等待解释发起。 来源中的参数与具名操作见同一行的条件字段。；[nvcc 13.2.51, compute_103a, sm_103a]；[16b, 13.2] | `get p:data/idioms/tcgen05_st.md` `8` |
| <a id="v-d2d3ed89ff10"></a>data/idioms/tcgen05_st.md | 寄存器尾声可做任意缩放/偏置/激活，与仅决定累加的 scaleC 不等价；每八列约 55 cyc 是部件成本。；[~55 cyc, 8, ~37, ~15] | `get p:data/idioms/tcgen05_st.md` `54` |
| <a id="v-ab8a2976e6c2"></a>data/idioms/tcgen05_st.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tcgen05_st.md` `58` |

## tma gather scatter的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-7ba3d5bca546"></a>data/idioms/tma_gather_scatter.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 tma_gather4.jsonl, memory.md, atomic.jsonl, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/tma_gather_scatter.md` `2` |
| <a id="v-72f60c83e7bd"></a>data/idioms/tma_gather_scatter.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/tma_gather_scatter.md` `3` |
| <a id="v-48c9d9cb2bf8"></a>data/idioms/tma_gather_scatter.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/tma_gather_scatter.md` `4` |
| <a id="v-050dba9b1af0"></a>data/idioms/tma_gather_scatter.md | gather4 的行粒度与 bulk reduce 的原子性、MoE 数据流及端到端缺口。 来源中的参数与具名操作见同一行的条件字段。；[sm_103a, CUDA 13.2, compute_103a]；[148 SM, 126.5MB, 267.7GB, 13.2, 9.2] | `get p:data/idioms/tma_gather_scatter.md` `8` |
| <a id="v-3ae183dc381e"></a>data/idioms/tma_gather_scatter.md | 所试 reduce 后 wait_group0 加删 proxy fence 的读取都对，跨代理的正式排序要求仍在。 | `get p:data/idioms/tma_gather_scatter.md` `47` |
| <a id="v-20586f6afd43"></a>data/idioms/tma_gather_scatter.md | MoE I/O 用 CUDA core GEMM 验证，TCGEN 替换仅由布局证据支撑。 | `get p:data/idioms/tma_gather_scatter.md` `48` |
| <a id="v-9683650937e6"></a>data/idioms/tma_gather_scatter.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/tma_gather_scatter.md` `52` |

## vectorized ldst的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-add63f615d59"></a>data/idioms/vectorized_ldst.md | 本族保留指令行为和 SASS；系统参数扫量另参 前期资料 B 的 global_ld.jsonl, v8_align.jsonl, constant_cache.jsonl, memory.md, cross_ref.md 对应 cells。；[12] | `get p:data/idioms/vectorized_ldst.md` `2` |
| <a id="v-d1f6d2caa8e0"></a>data/idioms/vectorized_ldst.md | 本页原机为 NVIDIA B300，目标与环境参数见本行；FP4 专页的环境字段单独按原文。；[NVIDIA B300, sm_103a, CUDA 13.2]；[10.3, 148 SM, 228 KB, 13.2] | `get p:data/idioms/vectorized_ldst.md` `3` |
| <a id="v-87b00e6798b3"></a>data/idioms/vectorized_ldst.md | 作者对族页赋予实测标签，单项区分编译、运行、推断或受阻。 | `get p:data/idioms/vectorized_ldst.md` `4` |
| <a id="v-d0a4fc376bc9"></a>data/idioms/vectorized_ldst.md | 向量宽度、自然对齐、缓存策略、sector 与乱序/按行 gather。 来源中的参数与具名操作见同一行的条件字段。；[CUDA 13.2, ncu 2026.1]；[256, 126 MB, 8 TB/s, 13.2, 2026.1] | `get p:data/idioms/vectorized_ldst.md` `8` |
| <a id="v-c471ed2b7aa3"></a>data/idioms/vectorized_ldst.md | 12.8 及更早工具不接受 sm_103a，本页比较为 13.2 与 13.0。；[sm_103a]；[≤12.8, ≥12.9, 13.2, 13.0] | `get p:data/idioms/vectorized_ldst.md` `50` |
| <a id="v-6d5e77598eaf"></a>data/idioms/vectorized_ldst.md | 按行 gather 的读取已测，随后进 SMEM 再喂 TCGEN 的完整链未在本族重建。；[0] | `get p:data/idioms/vectorized_ldst.md` `51` |
| <a id="v-c68d514ac7bc"></a>data/idioms/vectorized_ldst.md | 整 MoE 的 gather/scatter 分段计时仍需在真正的融合流水中测。 | `get p:data/idioms/vectorized_ldst.md` `52` |
| <a id="v-08248571f671"></a>data/idioms/vectorized_ldst.md | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法；具体取法遵各 finding。 | `get p:data/idioms/vectorized_ldst.md` `56` |

## memory的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-e201af836ada"></a>data/memory/memory.md | B300 / sm_103a 的传输探针按完整配置定位，单个峰值的使用范围由其格的轴和测法决定。 | `get p:data/memory/memory.md` |
| <a id="v-96485a777bf1"></a>data/memory/memory.md | D1/D2 是传输路径与指令；D3–D12 分别限定格式、形状、模式、对齐、缓存策略、驻留、并发、方向、执行单元及稀疏。 | `get p:data/memory/memory.md` |
| <a id="v-28c9619b3535"></a>data/memory/memory.md | 每格分别回答事务/字节、有效带宽、sector 利用、冲突、延迟、占用、工作区间与 SASS；各指标可能为 null。 | `get p:data/memory/memory.md` |
| <a id="v-cb67df50a598"></a>data/memory/memory.md | 工作集跨缓存容量、tile 深度改变 SMEM 占用、对齐影响访问有效性，而驻留和在途请求共同影响吞吐。 | `get p:data/memory/memory.md` |
| <a id="v-0129f9c02999"></a>data/memory/memory.md | 测量键需附部分或完整 D 轴以及实测输出；技术页摘要与同族 cell 共享原始观测。 | `get p:data/memory/memory.md` |
| <a id="v-70c84451c00e"></a>data/memory/memory.md | 带宽来自无 profiler 开销的计时，延迟用依赖链，编译及目标指令的核验另记。 | `get p:data/memory/memory.md` |
| <a id="v-425e19872125"></a>data/memory/memory.md | 早期计划标记由下面已执行各族取代，引用一个实际格时使用精确 get 和该格条件。 | `get p:data/memory/memory.md` |
| <a id="v-aad1f008fd20"></a>data/memory/memory.md | 报告实例 CC 10.3、148 SM、L2 126.50 MB；连续负载的驻留层随工作集而变。归入 global_ld。 | `get p:data/memory/memory.md` |
| <a id="v-9756c3bb7d38"></a>data/memory/memory.md | 指针存下一个地址，clock64 测 p=*p、循环展开 32；大遍历取得 DRAM 工作集，避免 flush 与地址算术进计时。归入 latency。 | `get p:data/memory/memory.md` |
| <a id="v-7cffc7b1faac"></a>data/memory/memory.md | TMA 的 2D/3D 形状、tile 字节、并发 stage 及工作集须同时比较；tensor 与 linear 分行。归入 tma_bulk。 | `get p:data/memory/memory.md` |
| <a id="v-0194d8f4e81b"></a>data/memory/memory.md | cg16 的 tile 和 stage 共同决定使用的 SMEM 和带宽；8 KB、592 CTA 的 st4 高于 st12。归入 cp_async。 | `get p:data/memory/memory.md` |
| <a id="v-5fea5753b142"></a>data/memory/memory.md | 128x256b 从单发到成批后带宽逐步上升；后续按真实行列公式回读，1024/1024 正确。归入 tcgen05_cp。 | `get p:data/memory/memory.md` |
| <a id="v-34c1c7525219"></a>data/memory/memory.md | UTCCP 出现且执行时 pipe_tma 计数可以为零；探针还使用静态反汇编与数据对照。 | `get p:data/memory/memory.md` |
| <a id="v-96dd06a9a165"></a>data/memory/memory.md | TMEM 宽读可拆多条。burst 的最小每次间隔和带 wait 的寄存器依赖链分开，宽依赖值受消费寄存器影响。 | `get p:data/memory/memory.md` |
| <a id="v-6753772d9875"></a>data/memory/memory.md | LDS bank 冲突和 64/128-bit 宽读的自然分阶段分别计；LDSM 的普通 LDS 冲突计数不适用。归入 smem_bank。 | `get p:data/memory/memory.md` |
| <a id="v-cd126e044e6f"></a>data/memory/memory.md | Cluster peer 依赖链约 201 cyc；v4 流式 peer 约 18.4 B/cyc。不同源宽度及本地路径各保留。 | `get p:data/memory/memory.md` |
| <a id="v-12b7dcb0bf37"></a>data/memory/memory.md | 原子用独立地址数、是否返回旧值和每原子有效元素进行比较；bulk reduce 的单向字节须区别双向 RMW 计数。 | `get p:data/memory/memory.md` |
| <a id="v-1d2fbd853cb5"></a>data/memory/memory.md | 相同数据移动的 GB/s 与 Gelem/s 有不同分母；亚字节格式需包含 scale 字节。归入 format_xbytes。 | `get p:data/memory/memory.md` |
| <a id="v-df98ee973801"></a>data/memory/memory.md | 跨单元矩阵转引各传输族、compute_units 及规格，频率和计数单位需逐项查原探针。 | `get p:data/memory/memory.md` |
| <a id="v-cfe24a244893"></a>data/memory/memory.md | GPU3 补测的单发 RMW、LDSM、TMA 和 TMEM 写可各与旧值对账；cp.async.bulk linear 在充分流水与不同 tile 下另见约 6.6–7.0 TB/s。 | `get p:data/memory/memory.md` |
| <a id="v-285643d968d3"></a>data/memory/memory.md | GPU4/6 同 NUMA1、NV18。DMA、寄存器 peer 访问及单 CTA TMA 分三路径；两向相加与单向吞吐另记。跨 NUMA 无本次对照。 | `get p:data/memory/memory.md` |
| <a id="v-b626000c53b5"></a>data/memory/memory.md | GPU2 的后续扫描覆盖缓存控制、TMA 预取、TLB、256-bit 对齐和指令取数。 | `get p:data/memory/memory.md` |
| <a id="v-0236d6bc7da6"></a>data/memory/memory.md | 热集合、persist window 与 warp 聚合会改变不同指标；流式访问的逐次 evict_last 不能代替已证明的持久化窗口。 | `get p:data/memory/memory.md` |
| <a id="v-8c4183efd168"></a>data/memory/memory.md | 分开测序列化 TMA 的冷读和提前 prefetch 时延，保留预取距离、tile 和 dtype。 | `get p:data/memory/memory.md` |
| <a id="v-159077061158"></a>data/memory/memory.md | 每页访问一个节点，可看随页数增长的附加时延，无法直接求硬件 TLB 的表项数和相联度。 | `get p:data/memory/memory.md` |
| <a id="v-3655fe6dcc73"></a>data/memory/memory.md | 128-bit/256-bit 对齐要求为 16/32 B；违反时捕获错误，不能填入一个较低带宽。 | `get p:data/memory/memory.md` |
| <a id="v-a5adfa9a6332"></a>data/memory/memory.md | L0i 以代码字节规模和每条 FFMA 的周期衡量，属于指令获取。 | `get p:data/memory/memory.md` |
| <a id="v-85104aef4f2c"></a>data/memory/memory.md | GPU3 的后续扫描覆盖 DMA、gather4、cluster bulk、常量缓存、解压和宽 TMEM 读。 | `get p:data/memory/memory.md` |
| <a id="v-486dd8f2020c"></a>data/memory/memory.md | 只在满足主机内存类型、方向、流数、块大小后比较 H2D/D2H/D2D。 | `get p:data/memory/memory.md` |
| <a id="v-8ca524161cf6"></a>data/memory/memory.md | gather4 的 TMA 使用 4 行坐标；单发周期与深流水 GB/s 要按 box 宽和模式比较。 | `get p:data/memory/memory.md` |
| <a id="v-5b9ffeb07d33"></a>data/memory/memory.md | cluster 传输含 peer 写的 B/cyc 和多目标分发的有效带宽。直接 DRAM 计数的对照另见 f:cp_async_bulk_tensor/M030。 | `get p:data/memory/memory.md` |
| <a id="v-91615d960fb7"></a>data/memory/memory.md | constant buffer 的 warp 一致地址由广播服务，分歧地址在 LDC 路径出现序列化；__ldg 对照另走读路径。 | `get p:data/memory/memory.md` |
| <a id="v-d227ca424542"></a>data/memory/memory.md | 硬件解压的 GB/s 以输出字节计；算法、batch、每块输出大小与压缩比均影响结果。该 Driver API 无 ANS。 | `get p:data/memory/memory.md` |
| <a id="v-a8dcc018dce3"></a>data/memory/memory.md | 宽 x64/x128 的依赖使用试验受寄存器压力污染；依赖延迟主参见 f:tcgen05_ld/M044。 | `get p:data/memory/memory.md` |
| <a id="v-bf872733b726"></a>data/memory/cross_ref.md | 作者把机制、实现、测量与组件的用途分别登记。指向同一实验的重引只计一次观测。 | `get p:data/memory/cross_ref.md` |
| <a id="v-0e7c9397ac45"></a>data/memory/cross_ref.md | 各 memory 家族与 idiom/组件/历史标定的连接用于回引；具体来源行另由 cell 和 finding 标识。 | `get p:data/memory/cross_ref.md` |
| <a id="v-e211e5c11812"></a>data/memory/cross_ref.md | 宽 TMEM 依赖时延取 M044；SMEM→TMEM 峰值需保留并发；bulk linear 的新测试为大连续 tile、干净流水。 | `get p:data/memory/cross_ref.md` |
| <a id="v-734b537e8eb7"></a>data/memory/cross_ref.md | NVLink、DMA、TLB、解压、L0i 没有独立 idiom 族；组件与实际 cell 共同提供结构/测量范围。 | `get p:data/memory/cross_ref.md` |
| <a id="v-ab8468a4cb06"></a>data/memory/gap_spec.md | 初版访存补测方案；其中预期值只用于测试设计。 | `get p:data/memory/gap_spec.md` |
| <a id="v-4f6cb35ef0f5"></a>data/memory/gap_spec.md | F1–F12 的问题按传输端点和测量轴列出，各自以执行后的 cell 和复核页入表。 | `get p:data/memory/gap_spec.md` |
| <a id="v-22230d094248"></a>data/memory/gap_spec.md | 设备之间分配任务的历史信息作为运行条件。 | `get p:data/memory/gap_spec.md` |
| <a id="v-5594992b9d63"></a>data/memory/gap_spec.md | 每个方向定义工作集、可观测量和退出条件，实际完成状态回到各族结果。 | `get p:data/memory/gap_spec.md` |
| <a id="v-00d86975f944"></a>data/memory/gap_spec.md | F1 用方向、块大小和流数对照 DMA 固定开销与饱和吞吐。 | `get p:data/memory/gap_spec.md` |
| <a id="v-d2401e011f06"></a>data/memory/gap_spec.md | F2 设计多 GPU 单向、双向和跨 NUMA 对照，已执行实例使用 GPU4 与 GPU6。 | `get p:data/memory/gap_spec.md` |
| <a id="v-285530953665"></a>data/memory/gap_spec.md | F3 区分 cache hint、持久窗口和工作集过量三种机制。 | `get p:data/memory/gap_spec.md` |
| <a id="v-5116fe8b3816"></a>data/memory/gap_spec.md | F4 用同一坐标结构比较连续、随机和重复行的 gather4。 | `get p:data/memory/gap_spec.md` |
| <a id="v-630027956562"></a>data/memory/gap_spec.md | F5 分开测 cluster peer 直写与 TMA multicast。 | `get p:data/memory/gap_spec.md` |
| <a id="v-4ef79d484196"></a>data/memory/gap_spec.md | F6 按提前距离与 tile 区分预取发射和后继搬运完成。 | `get p:data/memory/gap_spec.md` |
| <a id="v-3fec6d3d690e"></a>data/memory/gap_spec.md | F7 每页一次依赖读取测翻译压力，硬件结构细节保留缺测。 | `get p:data/memory/gap_spec.md` |
| <a id="v-a49e8a128928"></a>data/memory/gap_spec.md | F8 将 256-bit 的运行时对齐错误与合法偏移带宽分开登记。 | `get p:data/memory/gap_spec.md` |
| <a id="v-563a3dd0c99c"></a>data/memory/gap_spec.md | F9 按 warp 内地址一致或分歧检查常量缓存行为。 | `get p:data/memory/gap_spec.md` |
| <a id="v-120dcbb3778e"></a>data/memory/gap_spec.md | F10 约定按输出字节衡量批解压；ANS 的独立接口依赖另记。 | `get p:data/memory/gap_spec.md` |
| <a id="v-3ac32cf657f5"></a>data/memory/gap_spec.md | F11 改变指令工作集以测访问 L0i 的代价。 | `get p:data/memory/gap_spec.md` |
| <a id="v-20c3da66f59b"></a>data/memory/gap_spec.md | F12 为宽 TMEM 读补依赖链；寄存器压力构成测法限制。 | `get p:data/memory/gap_spec.md` |
| <a id="v-df66e4d6c6d4"></a>data/memory/gap_spec.md | 规格中的拟测项与后来的实测及阻塞结果分别回指。 | `get p:data/memory/gap_spec.md` |
| <a id="v-3a76c3c55795"></a>data/memory/reconcile_report.md | 多来源校准同时保留默认/绕 L1、标量/向量、单发/饱和和不同流量分母。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-be3b99b035ee"></a>data/memory/reconcile_report.md | GPU3 复查旧表与联合探针；每项按观测、误差来源及模型用法给裁定。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-b6be66679bcc"></a>data/memory/reconcile_report.md | 2335 GB/s 的标量 store 和超 6 TB/s 的 STG.E.128 有不同适用核。8 KB tile 的 cp.async 深流水受限于动态 SMEM。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-43bbc0abf4a5"></a>data/memory/reconcile_report.md | 比较跨工作集、宽度、波数或 cache policy 时保留原条件；旧的 L2=2×DRAM 是估算。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-02d054afc306"></a>data/memory/reconcile_report.md | 历史完整性检查将受测路径、补充探针和未解决的形状分别登记。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-dfb618fd57e9"></a>data/memory/reconcile_report.md | 已覆盖的同类指标可通过旧 idiom 与 12 轴 cell 对齐。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-24afac9abc3e"></a>data/memory/reconcile_report.md | 新增实测包括 atom 回程 532.7 cyc、ldmatrix 39.5 cyc、TMEM st 完成 15.7 cyc。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-41813ac507fd"></a>data/memory/reconcile_report.md | 早期未覆盖列表随 F1–F12 后续结果更新，宽 TMEM 读的复杂量测仍受寄存器影响。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-d9aa13f30761"></a>data/memory/reconcile_report.md | 旧库变更建议是历史记录，仅作数据迁移沿革。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-3b8d7e03d537"></a>data/memory/reconcile_report.md | 旧模型承重值的保守口径和后续替换分开追踪。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-0e0a9bb767cb"></a>data/memory/reconcile_report.md | CSV 中 st 与深 cp.async 的标签/方差需结合受测项重新解释。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-b8531aa98c18"></a>data/memory/reconcile_report.md | 指令机制与组件引用沿各自原键保留。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-ae1f2b64d1b5"></a>data/memory/reconcile_report.md | 涉及代码读取的数据须先辨认消费者所用的单位。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-7d3885e8e6fd"></a>data/memory/reconcile_report.md | 2026-08-05 执行部分以保守指针和注释为主。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-27a45ceb7be6"></a>data/memory/reconcile_report.md | 作者回归的是代码路径，不能将测试通过数当作新硬件结果。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-52e34b12a080"></a>data/memory/reconcile_report.md | 后续复核又核了冲突、缺项和模型输入。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-3dba0ac89ffe"></a>data/memory/reconcile_report.md | 22 个裁定含方法差、用错层级及修正的建模量。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-312b31851900"></a>data/memory/reconcile_report.md | 高价值项目另经新探针补测，结果回到对应 transfer family。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-75d132c0220d"></a>data/memory/reconcile_report.md | 历史处理保留各自有消费者或比较用途的数据记录。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-46425f6a0fbb"></a>data/memory/reconcile_report.md | 回归通过表明既有消费者仍能运行。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-227b07d02bf7"></a>data/memory/reconcile_report.md | 16 MB L2 驻留复用实测约 29.4 TB/s，旧 13.18 TB/s 为两倍 DRAM 的估算。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-078cfdc94660"></a>data/memory/reconcile_report.md | 模型后续接入按模式/层级取出的实测量，和原始测量、定性机制保持独立来源。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-e4a3add9e94b"></a>data/memory/reconcile_report.md | 带宽表按实际使用保留 745 B/cyc/SM 聚合 L1 读取口径、18.5 TB/s SMEM→TMEM 与 1.80 TB/s/SM TMEM 读。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-eba59c434afc"></a>data/memory/reconcile_report.md | 加载器在不改变 opcode 账户的前提下，用联合数据更新相应的 memory 项。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-ea56aa03ac87"></a>data/memory/reconcile_report.md | 迁移记录中默认指针链从 38/309/746 调为 36/293/665 cyc；工作集、提示和来源依然需随值保留。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-e279f8541f83"></a>data/memory/reconcile_report.md | 聚合 L1 请求的 745 B/cyc/SM、单 warp 共享读的约 86–91 B/cyc 具有不同计数范围。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-bc61d3a73879"></a>data/memory/reconcile_report.md | 14 个组件增加测量引用，属于同一套证据的导航。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-342210291d0a"></a>data/memory/reconcile_report.md | 仿真 timeline 中的时长及 bound 判定是回归输出，单独标记模型来源。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-9d84bf429846"></a>data/memory/reconcile_report.md | 最终 store 拆成标量 2335 与 128-bit 向量 6216 GB/s，原子消费方继续使用标量代理。 | `get p:data/memory/reconcile_report.md` |
| <a id="v-b25b9723a407"></a>nvlink_p2p/105a39bd | 该 TMA 对照从本地 DRAM 搬到本 CTA 的 SMEM：64 KiB、1 CTA、在途 1，138.71 GB/s、472.5 ns/call。 | `get c:nvlink_p2p/105a39bd` |

## chip的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-107f351f3ee1"></a>data/gap_spec_v2.md | 第二阶段规格与后来 U/G/A/T 的实测同页，按章区分计划、完成与历史日志。 | `get p:data/gap_spec_v2.md` |
| <a id="v-67f0a8f56b39"></a>data/gap_spec_v2.md | 提出计算单元、调度、grid 与热稳态测量的动机。 | `get p:data/gap_spec_v2.md` |
| <a id="v-8b063cebccbc"></a>data/gap_spec_v2.md | U 的目标是按指令与依赖/独立链刻画每 SM 供给。 | `get p:data/gap_spec_v2.md` |
| <a id="v-ef20b1ff7bc0"></a>data/gap_spec_v2.md | U1–U8 限定单元、指令、格式、ILP、warp/scheduler 位置、依赖形态、共存及谓词。 | `get p:data/gap_spec_v2.md` |
| <a id="v-d1e0fc5ae59d"></a>data/gap_spec_v2.md | 独立吞吐、依赖延迟、发射间隔、共存退化与寄存器闸门分别记。 | `get p:data/gap_spec_v2.md` |
| <a id="v-43f9051b02c1"></a>data/gap_spec_v2.md | 以 ILP、warp 放置和条件执行的重要变化点选取工况。 | `get p:data/gap_spec_v2.md` |
| <a id="v-7313732505c7"></a>data/gap_spec_v2.md | 用旧探针锚点交叉检查方法偏差。 | `get p:data/gap_spec_v2.md` |
| <a id="v-1adb1dbc20f5"></a>data/gap_spec_v2.md | S 族探究 scheduler 位置和受害 warp 窗口。 | `get p:data/gap_spec_v2.md` |
| <a id="v-f1973326bbb5"></a>data/gap_spec_v2.md | issuer/victim 以及是否共享 scheduler 是共存实验坐标。 | `get p:data/gap_spec_v2.md` |
| <a id="v-dbd54b05c8c9"></a>data/gap_spec_v2.md | 对早期重叠不足的测量，记录 contained 和下界。 | `get p:data/gap_spec_v2.md` |
| <a id="v-bba6e0d77a7e"></a>data/gap_spec_v2.md | 需保留反汇编、重复数和覆盖窗口的证明。 | `get p:data/gap_spec_v2.md` |
| <a id="v-7dba8c7cdf51"></a>data/gap_spec_v2.md | G 族同时区分跨 CTA 同步、CTA 数、负载不均和调度组织。 | `get p:data/gap_spec_v2.md` |
| <a id="v-a89a86c57914"></a>data/gap_spec_v2.md | T 族测负载、持续时间、有效时钟、温度及功耗，跨卡需重新校验。 | `get p:data/gap_spec_v2.md` |
| <a id="v-4c029f1f2d88"></a>data/gap_spec_v2.md | E 族登记待补量，包括低精度小 N 和 TMEM 生命周期。 | `get p:data/gap_spec_v2.md` |
| <a id="v-63f755d2df13"></a>data/gap_spec_v2.md | 设备门禁、计时、正确性及落盘角色属于运行方法。 | `get p:data/gap_spec_v2.md` |
| <a id="v-0bce68004671"></a>data/gap_spec_v2.md | GPU 门禁采样用于判别他人运行导致的污染。 | `get p:data/gap_spec_v2.md` |
| <a id="v-b52d10f50ac3"></a>data/gap_spec_v2.md | 出报告前需核验真实指令、正确性、基线和计时方法。 | `get p:data/gap_spec_v2.md` |
| <a id="v-c37d93f4d2ba"></a>data/gap_spec_v2.md | 探针的工作不能被编译器删减，资源与调度对照也应按声明执行。 | `get p:data/gap_spec_v2.md` |
| <a id="v-881476d52e58"></a>data/gap_spec_v2.md | 规格内的落盘约定只说明作者内部材料的来源。 | `get p:data/gap_spec_v2.md` |
| <a id="v-3c32806df0a5"></a>data/gap_spec_v2.md | 历史分工用于解释各族为何可能来自不同设备和日期。 | `get p:data/gap_spec_v2.md` |
| <a id="v-3f099bdf7ceb"></a>data/gap_spec_v2.md | U 族主测在 GPU1，作者报告 985 格，其中 69 个因指令折叠或资源门禁受阻。 | `get p:data/gap_spec_v2.md` |
| <a id="v-ce92626c133d"></a>data/gap_spec_v2.md | 单 CTA 单 SM 的 clock64，使用链长 4–32 的斜率避免算入循环开销；FFMA 依赖斜率 4.161 cyc。 | `get p:data/gap_spec_v2.md` |
| <a id="v-082e5239cd10"></a>data/gap_spec_v2.md | 观察到 fp32 可走双 FMA 管线，IMAD 约 63–64、两源 ALU 126.5 op/cyc/SM；管线归属有单独 NCU 证据。 | `get p:data/gap_spec_v2.md` |
| <a id="v-028cc4bb3d2f"></a>data/gap_spec_v2.md | FP64 的 4 warp 叠同一或分四个 scheduler 都是 1.684 op/cyc/SM；EX2 和其它 MUFU 需区别。 | `get p:data/gap_spec_v2.md` |
| <a id="v-b85465452d53"></a>data/gap_spec_v2.md | 22 对在不同 scheduler 的样本均 1.000 倍。同 scheduler 时 FFMA+FFMA 1.65 倍、MUFU+MUFU 1.98 倍。 | `get p:data/gap_spec_v2.md` |
| <a id="v-c029a7156bf5"></a>data/gap_spec_v2.md | 四 warp 从全 lane 到 32 路发散，FFMA 的单位代价 114.89 倍，MUFU.RCP 为 55.86 倍。 | `get p:data/gap_spec_v2.md` |
| <a id="v-c363ed18b585"></a>data/gap_spec_v2.md | 旧 INT-ALU 79.5 被此处 IMAD 上限 63.25 及管线归属否定；旧 FP32 118 与自计时 113.8 需区分时钟。 | `get p:data/gap_spec_v2.md` |
| <a id="v-e280df9de71f"></a>data/gap_spec_v2.md | 69 项包括 RCP 链代数消除、高 ILP 负载 CSE 和寄存器超额，不能把空循环的时间当延迟。 | `get p:data/gap_spec_v2.md` |
| <a id="v-fe51a363734f"></a>data/gap_spec_v2.md | U 的设备占用记录仅作为测量环境。 | `get p:data/gap_spec_v2.md` |
| <a id="v-5c1dddffe0e7"></a>data/gap_spec_v2.md | 第三阶段提出异步资源占用等问题，这部分处于测量前的设计状态。 | `get p:data/gap_spec_v2.md` |
| <a id="v-d43c121868f9"></a>data/gap_spec_v2.md | A 族探测异步指令对另一 warp 某资源产生多长时间的干扰。 | `get p:data/gap_spec_v2.md` |
| <a id="v-47b611409187"></a>data/gap_spec_v2.md | 在途、完成延迟、发射间隔与端口占用有不同操作定义。 | `get p:data/gap_spec_v2.md` |
| <a id="v-b392b92606b4"></a>data/gap_spec_v2.md | 发起指令、被占/被探测资源、中性控制、burst 和时间偏移共同限定一次观测。 | `get p:data/gap_spec_v2.md` |
| <a id="v-695bea9e12bf"></a>data/gap_spec_v2.md | 错位扫描观察另一个 warp 的探测开销何时回落到基线，带原点偏差及时间分辨率。 | `get p:data/gap_spec_v2.md` |
| <a id="v-b349b02b9706"></a>data/gap_spec_v2.md | 单个资源没有观察到退化时仍有探测窗口的上限。 | `get p:data/gap_spec_v2.md` |
| <a id="v-d496e309c7f5"></a>data/gap_spec_v2.md | A 的原始错位点和占用/发射摘要对应同一格。 | `get p:data/gap_spec_v2.md` |
| <a id="v-6f8bb868ba90"></a>data/gap_spec_v2.md | mbarrier 的此段要求接已有机理资料，与形成新实测分别登记。 | `get p:data/gap_spec_v2.md` |
| <a id="v-bca82744c463"></a>data/gap_spec_v2.md | G 与 T 需区分并发调度与温度、电力和时钟。 | `get p:data/gap_spec_v2.md` |
| <a id="v-5a30449c995e"></a>data/gap_spec_v2.md | G 族在 GPU5 测，按 CTA 数/驻留、barrier 实现及负载不均匀程度成表。 | `get p:data/gap_spec_v2.md` |
| <a id="v-f9094c70a0e6"></a>data/gap_spec_v2.md | 跨 SM 绝对时间用 globaltimer（最小非零增量 32 ns），clock64 只做 CTA 内差分。128 线程时动态共享量控制每 SM 1/2/4 CTA。 | `get p:data/gap_spec_v2.md` |
| <a id="v-a59eee27fbad"></a>data/gap_spec_v2.md | 1 CTA/SM 的 148→149 CTA 时间增到 1.921 倍；2/4 CTA/SM 的驻留边界分别移到 296/592。 | `get p:data/gap_spec_v2.md` |
| <a id="v-f5ca88cf4e8d"></a>data/gap_spec_v2.md | 单波利用率取 CTA 耗时之和除以跨度×槽数；均匀/10 倍交替/单一长尾在 148 CTA 分别 0.998/0.550/0.0076。 | `get p:data/gap_spec_v2.md` |
| <a id="v-cf23b768e655"></a>data/gap_spec_v2.md | 148 CTA，cooperative/手写 barrier 约 2288/1571 cyc；2368 CTA 为 11804/16542，二者随 CTA 数变化不同。 | `get p:data/gap_spec_v2.md` |
| <a id="v-0495fdb1e859"></a>data/gap_spec_v2.md | cluster dim 1/2/4/8 在 occ=1 时最多驻留 148/148/132/120 CTA；连发 1000 次启核约 2.26 µs/次。 | `get p:data/gap_spec_v2.md` |
| <a id="v-e3fea8279937"></a>data/gap_spec_v2.md | 跨 wave 的 blockIdx 单调，在单波内样本无法保证先后；不能据此赋予 CTA 之间同步语义。 | `get p:data/gap_spec_v2.md` |
| <a id="v-ec71cbf1091e"></a>data/gap_spec_v2.md | 旧启动代理 0.97/1.89 µs 与当前相同口径的 2.25–2.42/9.8–10.5 µs 不符，前者不可移作实测。 | `get p:data/gap_spec_v2.md` |
| <a id="v-9dd66e0a1928"></a>data/gap_spec_v2.md | 两点拟得 1956 CTA/µs 只作代理；cluster 与全 grid 同步的组合未扫。 | `get p:data/gap_spec_v2.md` |
| <a id="v-15a025a42259"></a>data/gap_spec_v2.md | G 的设备占用/中断记录用于标注对应运行。 | `get p:data/gap_spec_v2.md` |
| <a id="v-023268b014da"></a>data/gap_spec_v2.md | A 族主测 GPU2，通过间隔扫描和中性对照找资源占用拐点。 | `get p:data/gap_spec_v2.md` |
| <a id="v-8ef66898cf40"></a>data/gap_spec_v2.md | 对比的两个 warp 需使用相同起点，测试用固定 22 cyc 原点偏移并核对窗口包含情况。 | `get p:data/gap_spec_v2.md` |
| <a id="v-8d17facca736"></a>data/gap_spec_v2.md | SMEM 读端口的边际占用，4096 B tcgen05.cp 为 78.75 cyc/条、MMA 为 68.33；TMA 的无可见干扰受 40 cyc 分辨率约束。 | `get p:data/gap_spec_v2.md` |
| <a id="v-8b77560e01a4"></a>data/gap_spec_v2.md | tcgen05.cp 完成需 316 cyc，此次资源占用 78.75 cyc；cp.async.cg 的 31.9/10.94 cyc 也分别指不同计量。 | `get p:data/gap_spec_v2.md` |
| <a id="v-0e891f085490"></a>data/gap_spec_v2.md | 本测法下 cp 与 MMA 的 SMEM 读需求约 52.0 与 119.9 B/cyc，叠加时不能假定彼此都满速。 | `get p:data/gap_spec_v2.md` |
| <a id="v-96f46424e808"></a>data/gap_spec_v2.md | 不同 warp 的 16 个 TMEM 干扰格均在 1.00 倍基线，解释需结合 warp 固有的 32 行分区。 | `get p:data/gap_spec_v2.md` |
| <a id="v-1d81790cea1c"></a>data/gap_spec_v2.md | M003 的非线性列布局重建后，完整 cp 检查 1024/1024 正确；这修复了旧回读基准的验证范围。 | `get p:data/gap_spec_v2.md` |
| <a id="v-08003960702a"></a>data/gap_spec_v2.md | 探针不能排除小于计时分辨率的占用，覆盖不足的工况仍有上/下界。 | `get p:data/gap_spec_v2.md` |
| <a id="v-bf1d43008e46"></a>data/gap_spec_v2.md | A 的设备门禁只用于来源及干扰判断。 | `get p:data/gap_spec_v2.md` |
| <a id="v-4c0f3989894e"></a>data/gap_spec_v2.md | GPU2 为热稳态主样本，GPU5 作部分复核；短/长运行的有效频率、温度、功率按各自时段比较。 | `get p:data/gap_spec_v2.md` |
| <a id="v-9c980ed1bed7"></a>data/gap_spec_v2.md | 有效频率由 clock64 与 CUDA event 求得，监控读数的时间粒度和初始温度需另记。 | `get p:data/gap_spec_v2.md` |
| <a id="v-c89a4d473efa"></a>data/gap_spec_v2.md | GPU2 的存储负载短/稳频率为 2.0322/2.0324 GHz；纯 MMA 300 s 为 1.9048/1.9047 GHz，稳态温度 47.5°C。 | `get p:data/gap_spec_v2.md` |
| <a id="v-96a5b1b61175"></a>data/gap_spec_v2.md | 300 s MMA 温度拟合时间常数 39.4 s，120 s FMA 为 18.3 s；频率稳定快于热平衡。 | `get p:data/gap_spec_v2.md` |
| <a id="v-b7916ac04c72"></a>data/gap_spec_v2.md | 纯 MMA 稳态有效频率 GPU2 1.9047 GHz、GPU5 1.9016 GHz；后者运行 60 s，温度不能直接等同 300 s 稳态。 | `get p:data/gap_spec_v2.md` |
| <a id="v-2efeb05924f7"></a>data/gap_spec_v2.md | 带有限等待与数值核对后，M128N64 的 FP4 K64 和 FP8 K32 都完成，均 56.52 cyc/mma。 | `get p:data/gap_spec_v2.md` |
| <a id="v-0bfb96df5eaf"></a>data/gap_spec_v2.md | group2 中，leader 自己 alloc/dealloc 与两 CTA 分别配对的对照均通过；省略 dealloc 后的 5 次申请全部失败。新进程恢复。 | `get p:data/gap_spec_v2.md` |
| <a id="v-2da9d90ec05e"></a>data/gap_spec_v2.md | 不同热测试的绝对功耗、温度与有效频率现象按工作负载与时间尺度分别比较。 | `get p:data/gap_spec_v2.md` |
| <a id="v-00800d638a4c"></a>data/gap_spec_v2.md | T 的门禁和设备样本范围用于识别污染和跨卡缺口。 | `get p:data/gap_spec_v2.md` |
| <a id="v-6f9bc4290818"></a>data/gap_spec_v2.md | 其余 B300 卡、更多 tensor duty 点或硬件热行为均以仍欠缺的原条件登记。 | `get p:data/gap_spec_v2.md` |

## compute的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-64211e453895"></a>arch/issue_cost.tma_load.default.issue_occupancy_cyc | 4 KiB 的二维 tensor load 实测发起占用 44.8 cyc/条。1024 B 的 linear bulk 给 65.5 cyc 的 R=2…16 斜率，保留为 linear 观测和旧 tensor 代理。 | `get q:arch/issue_cost.tma_load.default.issue_occupancy_cyc` |

## 的方法与判读 · 测法及适用条件

| 测量主题 | 已知条件或失败原因 | 取得方法与原定位 |
| --- | --- | --- |
| <a id="v-1a00c10c6e41"></a>arch/issue_cost.tmem_ld.default.issue_occupancy_cyc.curve | 异步探针的 TMEM LD 在 NB=1/4/16/64 时，整段 issue 窗口 8/11/23/71 cyc；另一个字段的均摊为 8/2.75/1.438/1.109 cyc/条，边际斜率 1.0 cyc/条。 | `get q:arch/issue_cost.tmem_ld.default.issue_occupancy_cyc.curve` |
