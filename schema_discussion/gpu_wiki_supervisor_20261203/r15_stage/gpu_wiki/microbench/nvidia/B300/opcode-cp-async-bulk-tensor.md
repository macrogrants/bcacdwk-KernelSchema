# cp async bulk tensor：按拼法选择计量窗口

TMA 读写前确定 tensor map、方向、tile 与完成 barrier。单次等待和多发后收尾测出的是不同的量。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#cp-async-bulk-prefetch-tensor-2d) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## cp async bulk tensor：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-08421a01b2e9"></a>`cp.async.bulk.prefetch.tensor.2d` | 实测 latency-hit 795 cyc（初次冷态） | 原变体未单列测法 · 独立试验 f:cp_async_bulk_tensor/M033 · clock64 latency (f_prefetch_latency) · 256 MB 张量、clock64 发射至完成；冷读约 1630 cyc，提前至少 2000 cyc 预取后约 795 cyc。 | `get i:cp.async.bulk.prefetch.tensor.2d/merged` · memory_bandwidth.csv:27 |
| <a id="v-15c596f8c01d"></a>`cp.async.bulk.tensor-vs-cp.async` | 实测 sm-inst 6.8 x-fewer | 原变体未单列测法 · 独立试验 f:cp_async_bulk_tensor/M042 · ncu (i_cpasync_vs_tma) · 4 stages 的 TMA/cp.async 带宽为峰值的 82.8/80.3%，SM 执行指令数分别 1.89M/12.8M。 | `get i:cp.async.bulk.tensor-vs-cp.async/merged` · memory_bandwidth.csv:28 |
| <a id="v-a2fef8428b06"></a>`cp.async.bulk.tensor.2d` | 实测 bandwidth 6350 GB/s；判词 latency 1100-1550 cyc（初次冷态） | 原变体未单列测法 · 独立试验 f:cp_async_bulk_tensor/M023 · ncu bandwidth (d_bandwidth2, 256MB tensor) · 4 stages、64×128 box 的测量约 6.35 TB/s，16 KB 左右开始接近平台。 · 原变体未单列测法 · 独立试验 f:cp_async_bulk_tensor/M044 · clock64 latency (j_latency) · 工作集大于 L2 时 2D TMA 单读从发射至完成约 1100–1550 cyc，三个 box 宽度差异很小。 | `get i:cp.async.bulk.tensor.2d/merged` · memory_bandwidth.csv:25、memory_bandwidth.csv:26 |
| <a id="v-299c57bcc3b8"></a>`cp.async.bulk.tensor.multicast::cluster` | 实测 dram-saving 1 x；判词 correctness pass 判词 | 原变体未单列测法 · 独立试验 f:cp_async_bulk_tensor/M030 · ncu dram__bytes_read (e_bw_savings, e_bw_1cluster) · 两个具体多播对照均未省下可测 DRAM 字节；74 cluster 的两路径均读约 134.24 MB。cluster_bulk 的目标数折算另计。 | `get i:cp.async.bulk.tensor.multicast::cluster/merged` · memory_bandwidth.csv:29 |

## cp async bulk tensor 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-5117214551a6"></a>此实例报告 148 SM、3996 MHz 内存时钟和 7680-bit 总线；作者折算理论约 7672 GB/s。 | deviceprop + spec；与规格/库对照 · gpu=[sm_103a]，dimensions=[7672 GB] | `get f:cp_async_bulk_tensor/M001` |
| <a id="v-064bd4b2d6de"></a>该流水深度 1/2/3/4/6/8 时约为理论带宽的 53/74/81/82/81/80%。 | ncu bandwidth；NCU 计数器 · workload=[STAGES depth] | `get f:cp_async_bulk_tensor/M024` |
| <a id="v-e1db17533b20"></a>等 tile 的 SW128 与 NONE 分别约 76.5% 和 77.2% 带宽。 | ncu bandwidth；NCU 计数器 · workload=[tile 76.5] | `get f:cp_async_bulk_tensor/M025` |
| <a id="v-257fe6183c6e"></a>256 MB 张量、clock64 发射至完成；冷读约 1630 cyc，提前至少 2000 cyc 预取后约 795 cyc。 | clock64 latency (f_prefetch_latency)；clock64 计时 · timing=[clock64]，dimensions=[256MB, 2.03GHz] · 完成往返、初次冷态 | `get f:cp_async_bulk_tensor/M033` |
| <a id="v-524ea4549373"></a>4 stages 的 TMA/cp.async 带宽为峰值的 82.8/80.3%，SM 执行指令数分别 1.89M/12.8M。 | ncu (i_cpasync_vs_tma)；NCU 计数器 · [1 thread, 128 threads]；workload=[tile per]，timing=[ncu]，dimensions=[16KB, 16B] | `get f:cp_async_bulk_tensor/M042` |
| <a id="v-0bd7809ac71a"></a>工作集大于 L2 时 2D TMA 单读从发射至完成约 1100–1550 cyc，三个 box 宽度差异很小。 | clock64 latency (j_latency)；clock64 计时 · timing=[clock64]，dimensions=[2.03GHz, 8x64, 128x64, 256x64] · 初次冷态 | `get f:cp_async_bulk_tensor/M044` |

## cp async bulk tensor 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-1e12272912ee"></a>CUDA 13.2 头文件的 Tiled 编码器 ABI，TensorMap 使用要求 64 B 对齐，TMA 适用 CC 9.0 起。 | header inspection；与规格/库对照 · toolkit=[CUDA 13.2] | `get f:cp_async_bulk_tensor/M002` |
| <a id="v-fa7267aa4e6e"></a>CUDA 13.2 的映射枚举支持 BF16、整数及打包窄格式；FP8 传输按字节处理。 | header inspection；与规格/库对照 | `get f:cp_async_bulk_tensor/M003` |
| <a id="v-4dead4695492"></a>13.2 的 swizzle 枚举含 128B 新 atom 变体；interleave、L2promotion 各有独立枚举。 | header inspection；与规格/库对照 · toolkit=[CUDA 13.2]，dimensions=[16B, 32B, 64B, 128B] | `get f:cp_async_bulk_tensor/M004` |
| <a id="v-1c5fe25e5b21"></a>本探针构建需要显式 compute_103a/sm_103a 和 CUDA Driver 链接配置。 | compile/link + dryrun；编译可接受性 · gpu=[sm_103a] | `get f:cp_async_bulk_tensor/M011` |
| <a id="v-7cd2f25f5fc1"></a>2D 参数中 SMEM 目的与 mbar 地址为 u32，tensorMap 指针为 u64，坐标以内维在前。 | compile；编译可接受性 | `get f:cp_async_bulk_tensor/M012` |
| <a id="v-0114091f66c5"></a>BF16 用枚举 9；FP8 以 UINT8 传输，打包 FP4 可用枚举 13；误作 FLOAT32 改变了字节步长。 | random cell verify + run；随机输入/种子、逐元素/位对照、运行返回/正确性 | `get f:cp_async_bulk_tensor/M013` |
| <a id="v-78fe624283a3"></a>globalDim 和 boxDim 均内维在前；rank−1 项 globalStrides 以字节计。 | random BF16 cell verify (b_encode_verify)；随机输入/种子、逐元素/位对照、运行返回/正确性 · workload=[stride semantics, tile shape] | `get f:cp_async_bulk_tensor/M014` |
| <a id="v-07c03387c927"></a>CUtensorMap 的描述符占 128 B。 | compile inspection；编译可接受性、与规格/库对照 | `get f:cp_async_bulk_tensor/M015` |
| <a id="v-a05c0dd48130"></a>host encode 接受了错位地址，设备访问偏移 8 B 的 map 出现 misaligned address。 | run；运行返回/正确性 · dimensions=[64B] | `get f:cp_async_bulk_tensor/M016` |
| <a id="v-d869c71455f1"></a>按值传 __grid_constant__ 或传 64 B 对齐的 GMEM map 指针，两种路径均校验通过。 | random cell verify；随机输入/种子、逐元素/位对照、运行返回/正确性 · dimensions=[4KB, 64B] | `get f:cp_async_bulk_tensor/M017` |
| <a id="v-cec385c2ca61"></a>为 4 个专家各编码 map，再按 tile_to_expert 选取，6 个随机 tile 校验正确。 | random cell verify；随机输入/种子、逐元素/位对照、运行返回/正确性 | `get f:cp_async_bulk_tensor/M018` |
| <a id="v-7090bac6ae7a"></a>256 个 map 单独编码约 11 µs；逐一 H2D 约 1985 µs，集中编码并一次拷贝约 22 µs。 | timing (b_timing_rigorous)；运行前后计时 · 完成往返 | `get f:cp_async_bulk_tensor/M019` |
| <a id="v-48dac0de6ad9"></a>swizzle 开启时内维 box 字节不能超过对应 swizzle 宽度。 | encode legality sweep (c_encode_legality)；编译可接受性、参数扫量 · dimensions=[512B, 32B, 64B, 128B] | `get f:cp_async_bulk_tensor/M020` |
| <a id="v-455ae288141d"></a>16 B chunk 在同一行内按 XOR 置换；SW128/SW64/SW32 的 key 分别为 row&7、(row&gt;&gt;1)&3、(row&gt;&gt;2)&1。 | random cell verify (c_decode_pattern)；随机输入/种子、逐元素/位对照、运行返回/正确性 · dimensions=[16B] | `get f:cp_async_bulk_tensor/M021` |
| <a id="v-04dbc82439a7"></a>4 stages、64×128 box 的测量约 6.35 TB/s，16 KB 左右开始接近平台。 | ncu bandwidth (d_bandwidth2, 256MB tensor)；NCU 计数器 · workload=[tile total, tile 2KB, tile saturates.]，timing=[ncu]，dimensions=[2KB, 4KB, 8KB, 16KB, 32KB, 7672 GB, 64x128, 256B, 256MB] | `get f:cp_async_bulk_tensor/M023` |
| <a id="v-a09852b49052"></a>边界外浮点元素可根据 OOB_FILL 枚举置零或 NaN；边界内值正确。 | random cell verify (d_oob_fill)；随机输入/种子、逐元素/位对照、运行返回/正确性 | `get f:cp_async_bulk_tensor/M026` |
| <a id="v-3e1c79a41e29"></a>16 位多播 mask 以 cluster rank 为位索引，0x5 命中 rank 0、2。 | random BF16 verify (e_multicast_mask)；随机输入/种子、运行返回/正确性 | `get f:cp_async_bulk_tensor/M028` |
| <a id="v-aed73c96fb61"></a>两个具体多播对照均未省下可测 DRAM 字节；74 cluster 的两路径均读约 134.24 MB。cluster_bulk 的目标数折算另计。 | ncu dram__bytes_read (e_bw_savings, e_bw_1cluster)；NCU 计数器 · [two CTAs]；timing=[ncu]，dimensions=[134MB, 134.24MB, 132.6MB, 134.6MB, 134.34MB] | `get f:cp_async_bulk_tensor/M030` |
| <a id="v-c7b69380c95a"></a>共用一个 barrier 的多个 TMA 以传入字节数之和设置 expect_tx。 | random cell verify (g_expect_tx)；随机输入/种子、逐元素/位对照、运行返回/正确性 · [N=64] | `get f:cp_async_bulk_tensor/M035` |
| <a id="v-594bada7fa80"></a>TMA 写后等 mbar 再 MMA，未另加 proxy fence 的普通和多播样本均通过。 | random cell verify (ref_tma_n64, d7_multicast)；随机输入/种子、逐元素/位对照、运行返回/正确性 | `get f:cp_async_bulk_tensor/M038` |
| <a id="v-25c0b64bbf87"></a>删除 mbar try_wait 后连续 5 次 8192 个结果全部错误。 | negative-control (h_hazard)；负对照 | `get f:cp_async_bulk_tensor/M039` |
| <a id="v-b1f4300929d5"></a>环形缓冲每槽按 (iter/STAGES)&1 翻相；2/3 stages 使用全局 iter&1 的测试挂起。 | random cell verify + negative-control (h_phase)；随机输入/种子、逐元素/位对照、负对照、运行返回/正确性 · [STAGES=3, STAGES=2]；workload=[STAGES=3,, STAGES=2, STAGES iters] | `get f:cp_async_bulk_tensor/M040` |
| <a id="v-af023b6ad73e"></a>独立生产/消费 warp 用每槽 full 和 empty 两种 barrier，2/3/4 stages 的 64 tile 测试均通过。 | random cell verify (i_ws_producer_consumer)；随机输入/种子、逐元素/位对照、运行返回/正确性 · workload=[STAGES 2/3/4] | `get f:cp_async_bulk_tensor/M041` |
| <a id="v-0accb710c1cd"></a>两种实现共享相同缓冲时均限 3 block/SM，TMA/cp.async 每线程寄存器为 19/32。 | ncu (i_cpasync_vs_tma)；NCU 计数器 | `get f:cp_async_bulk_tensor/M043` |
| <a id="v-c9f67e18810d"></a>把 BF16 误编码为 FLOAT32 的 map 编码成功，执行中越界。 | run isolated process；运行返回/正确性 · dimensions=[4B] | `get f:cp_async_bulk_tensor/M045` |
| <a id="v-d79b63bff5ab"></a>没有 cluster launch 的多播访问不存在 rank 会报错；全越界坐标的合法 tile 返回零。 | run isolated process；运行返回/正确性 | `get f:cp_async_bulk_tensor/M048` |

## cp async bulk tensor 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-096ab2035b73"></a>360 个汇编组合中 162 个通过，tile 支持 1–5D，gather4 限 2D，im2col 支持 3–5D。 | ptxas enumeration；编译可接受性 | `get f:cp_async_bulk_tensor/M005` |
| <a id="v-dfd539d21fce"></a>multicast::cluster 需要 shared::cluster 目的。 | ptxas；编译可接受性 | `get f:cp_async_bulk_tensor/M006` |
| <a id="v-0e46877f4810"></a>Nd tensor 读对应 UTMALDG.ND，组、广播、gather4 和 im2col 有专门 SASS 修饰。 | SASS cuobjdump；SASS 静态检查 | `get f:cp_async_bulk_tensor/M008` |
| <a id="v-10827a942484"></a>每条 Nd tensor load 对应一条 UTMALDG，描述符与坐标取自 uniform register。 | SASS cuobjdump；SASS 静态检查 | `get f:cp_async_bulk_tensor/M010` |
| <a id="v-663e0225d06f"></a>普通 multicast 可在 sm_90a 汇编；cta_group::2 要求相应 Blackwell 加速目标。 | ptxas；编译可接受性 · gpu=[sm_103a, sm_100a, sm_103] | `get f:cp_async_bulk_tensor/M031` |
| <a id="v-8fbeabb0ef0f"></a>Tensor 预取只送到 L2，无 mbar 完成操作数。 | SASS + run；SASS 静态检查、运行返回/正确性 | `get f:cp_async_bulk_tensor/M032` |
| <a id="v-7ac920b4e9b7"></a>sm_103a 汇编器接受 2D scatter4 的 shared→global bulk_group。 | ptxas compile-legality；编译可接受性 · gpu=[sm_103a] | `get f:cp_async_bulk_tensor/M050` |
| <a id="v-bd061ee9dc2e"></a>sm_103a 接受 im2col_no_offs，不能与 .2d 搭配。 | ptxas compile-legality；编译可接受性 · gpu=[sm_103a] | `get f:cp_async_bulk_tensor/M051` |

## cp async bulk tensor 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-ababf4e6f232"></a>合法的 rank/mode 可用两种 cta_group；group2 运行时依赖 cluster launch；cache_hint 另带 u64。 | ptxas；编译可接受性 · 完成往返 | `get f:cp_async_bulk_tensor/M007` |
| <a id="v-a2032af261c5"></a>tensor prefetch 对应 UTMAPF.L2.2D，bulk 等待对应 DEPBAR.LE。 | SASS cuobjdump；SASS 静态检查 | `get f:cp_async_bulk_tensor/M009` |
| <a id="v-5f68b05b88db"></a>leader 发一次多播，每个目标 CTA 的相同 SMEM 偏移收到数据，各自先设置 expect_tx 并等待本地 barrier。 | random cell verify (e_multicast)；随机输入/种子、逐元素/位对照、运行返回/正确性 · [one CTA] | `get f:cp_async_bulk_tensor/M029` |
| <a id="v-366a425efa92"></a>TMA global→shared 使用 mbarrier 的 complete_tx bytes；shared→global 使用 bulk_group 提交与等待。 | compile + random cell verify (g_store_commit_wait)；编译可接受性、随机输入/种子、逐元素/位对照、运行返回/正确性 · workload=[tile store] · 完成往返 | `get f:cp_async_bulk_tensor/M034` |
| <a id="v-8d7ea874c9c4"></a>store 一侧的 wait_group N 等待剩余未完成 group 数不超过 N。 | run (g4)；运行返回/正确性 · [N=0] | `get f:cp_async_bulk_tensor/M036` |
| <a id="v-e958822a5d97"></a>同线程等待 mbar 完成即能读到 SMEM；该探针 L2 命中/冷 DRAM 单发约 795/1630 cyc。 | random cell verify；随机输入/种子、逐元素/位对照、运行返回/正确性 · 完成往返 | `get f:cp_async_bulk_tensor/M037` |
| <a id="v-4eb94fe35ddd"></a>expect_tx 报半数可能提前翻相，报两倍会一直等待。 | run；运行返回/正确性 | `get f:cp_async_bulk_tensor/M047` |
| <a id="v-0f98e5c3da44"></a>cuTensorMapEncodeTiled 拥有 Driver API 的头和链接依赖。 | link；方法类别见本行报告方法/试验名 | `get f:cp_async_bulk_tensor/M049` |

## cp async bulk tensor 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-2b0f0d432ee2"></a>TMA NONE/32/64/128B 与 MMA layout_type 匹配为 0/6/4/2，错误配对出现错值或非法访存。 | random cell mma verify (c4_lt_sweep, c5_sw64_sw32_lt)；随机输入/种子、参数扫量、运行返回/正确性 · [N=32, K=32, N=16, K=16] | `get f:cp_async_bulk_tensor/M022` |
| <a id="v-7333488853f4"></a>行 stride 要求 16 B 整除，200–206 B 编码失败，208 B 通过。 | run (d_oob_fill)；运行返回/正确性 · workload=[stride must]，dimensions=[16B, 206B, 208B] | `get f:cp_async_bulk_tensor/M027` |
| <a id="v-d1ba3da645d5"></a>SW128 内维超过 128 B 编码失败；小于 128 B 的错误布局可静默放错 3837/4096 个值。 | run；运行返回/正确性 · dimensions=[128B] | `get f:cp_async_bulk_tensor/M046` |
