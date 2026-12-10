# E20017 全局向量读写、对齐与事务

v8.f32 每线程 32 B，自然对齐的偏移 32 B 在一次冷读中测得 6184.01 GB/s。相同逻辑载荷仍会因 lane 的 stride 或 gather 增加 sector/request。对齐错误导致的失败不产生吞吐数。 [顺序读、stride 及有效载荷的实测](E20017-global-vector-access-and-alignment.md#global-ld-conditions) · [FP32 标量 warp 的地址覆盖](E20017-global-vector-access-and-alignment.md#warp-sector-coverage)

**同样的逻辑载荷因偏移、跨距、gather 或 v4/v8 会增加多少事务？**

<a id="alignment"></a>

## 自然对齐、偏移与事务

| 失败原因、输入与证据边界 |
| --- |
| 128 位加载须满足 16B 自然对齐，此形态没有有效搬运时间，D1_pair=DRAM→reg，D2_instr=ld.global.v4.f32，D3_fmt=fp32(4B)，D4_shape=bytes=268435456，D5_pattern=contiguous，D6_align=4B-misaligned(128-bit)，D7_hint=default，D8_resid=cold-DRAM，D10_dir=load，D11_unit=LSU，D12_sparse=dense，负对照 |
| 该具体向量宽度与指针偏移违反自然对齐，报告运行错误，无法计带宽，负对照 |

v8.f32 每线程 32 B，偏移 32 B 保自然对齐，该格 6184.01 GB/s。对照中的 155.81 cyc/load 来自 1 lane、64 KiB、统一地址的 [只读全局 ld.global.nc / LDG.E.CONSTANT](E20039-constant-cache-broadcast-and-divergent-addresses.md#constant-cache-conditions)。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| vectorized ldst | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| vectorized ldst | 向量宽度、自然对齐、缓存策略、sector 与乱序/按行 gather。 [CUDA 13.2, ncu 2026.1]，[256, 126 MB, 8 TB/s, 13.2, 2026.1] |
| vectorized ldst | 12.8 及更早工具不接受 sm_103a，本页比较为 13.2 与 13.0。 [sm_103a]，[≤12.8, ≥12.9, 13.2, 13.0] |
| vectorized ldst | 按行 gather 的读取已测，随后进 SMEM 再喂 TCGEN 的完整链未在本族重建。 [0] |
| vectorized ldst | 整 MoE 的 gather/scatter 分段计时仍需在真正的融合流水中测。 |
| vectorized ldst | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |
| memory | LDS bank 冲突和 64/128-bit 宽读的自然分阶段分别计，LDSM 的普通 LDS 冲突计数不适用。 归入 smem_bank。 |
| memory | 128-bit/256-bit 对齐要求为 16/32 B，违反时捕获错误，不能填入一个较低带宽。 |
| gap spec | F8 将 256-bit 的运行时对齐错误与合法偏移带宽分开登记。 |
| 交叉测量 | 多来源校准同时保留默认/绕 L1、标量/向量、单发/饱和和不同流量分母。 |
| 交叉测量 | 最终 store 拆成标量 2335 与 128-bit 向量 6216 GB/s，原子消费方继续使用标量代理。 |

[E20017 vectorized ldst · 助记符、SASS 与时间窗](#vectorized-ldst-variants) · [E20017 global ld · 测量与输入条件](#global-ld-conditions) · [E20017 v8 align · 测量与输入条件](#v8-align-conditions) · [E20039 constant cache · 测量与输入条件](E20039-constant-cache-broadcast-and-divergent-addresses.md#constant-cache-conditions)

<a id="layout-sweep"></a>

## global_layout：按下标读曲线

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `global_layout.l2_working_set_cliff.curve` | 0→20.0，1→29.4，2→24.6，3→18.7，4→6.9 | 单位 TB/s · 未确定 |

<a id="load-rates"></a>

## lsu_ref 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| lsu ref / 指令 / LD GLOBAL V4 / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| lsu ref / 指令 / LD GLOBAL V4 / 峰值操作率（op/cyc/SM） | 7.987 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| lsu ref / 指令 / LD GLOBAL V4 / single warp issue cyc per warp instr | 14.7555 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| lsu ref / 指令 / LD SHARED V4 / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| lsu ref / 指令 / LD SHARED V4 / 峰值操作率（op/cyc/SM） | 8.0 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| lsu ref / 指令 / LD SHARED V4 / single warp issue cyc per warp instr | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 速率 / load patterns / 数列 / cp async bulk tensor | 6673.6 GB/s 未确定 | — |
| 速率 / load patterns / 数列 / cp async cg | 6181.9 GB/s 未确定 | — |
| 速率 / load patterns / 数列 / ld global gather random | 1069.8 GB/s 未确定 | — |
| 速率 / load patterns / 数列 / ld global v4 128b | 6154.5 GB/s 未确定 | — |
| 速率 / load patterns / 数列 / ld global v4 rowgather | 5687.2 GB/s 未确定 | — |
| 速率 / load patterns / 数列 / ld global v8 256b | 6756.8 GB/s 未确定 | — |
| 速率 / load patterns / 数列 / st global scalar | 2335.0 GB/s 未确定 | — |
| 速率 / load patterns / 数列 / st global vec | 6216.0 GB/s 未确定 | — |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| LOAD PATTERNS / 速率 / load patterns / 数列 / cp async bulk tensor | 6673.6 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| LOAD PATTERNS / 速率 / load patterns / 数列 / cp async cg | 6181.9 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| LOAD PATTERNS / 速率 / load patterns / 数列 / ld global gather random | 1069.8 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| LOAD PATTERNS / 速率 / load patterns / 数列 / ld global v4 128b | 6154.5 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| LOAD PATTERNS / 速率 / load patterns / 数列 / ld global v4 rowgather | 5687.2 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| LOAD PATTERNS / 速率 / load patterns / 数列 / ld global v8 256b | 6756.8 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| LOAD PATTERNS / 速率 / load patterns / 数列 / st global scalar | 2335.0 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| LOAD PATTERNS / 速率 / load patterns / 数列 / st global vec | 6216.0 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| lane rate / lsu / aggregate | 45.0 未确定，代码/跨架构表 |
| 速率 / load patterns / 数列 / cp async bulk tensor | 6673.6 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| 速率 / load patterns / 数列 / cp async cg | 6181.9 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| 速率 / load patterns / 数列 / ld global gather random | 1069.8 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| 速率 / load patterns / 数列 / ld global v4 128b | 6154.5 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| 速率 / load patterns / 数列 / ld global v4 rowgather | 5687.2 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| 速率 / load patterns / 数列 / ld global v8 256b | 6756.8 GB/s 未确定 / 程序/模型引用，代码/跨架构表 |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.ldst_unit` | global/shared/constant load-store 和 atomic 对应多种后端，字节和事务必须按具体地址空间、缓存和操作分母读。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.ldst_unit` | 与对方双向连接 gpu.gpc.tpc.sm.smem。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm.subpartition.ldst_unit` | 读取其描述符 gpu.mmu。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| ldst unit | global/shared/constant load-store 和 atomic 对应多种后端，字节和事务必须按具体地址空间、缓存和操作分母读。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / ldst unit / coalescing / coalesced stride1 gbps | 2334 实测 | — |
| SM / subpartition / ldst unit / coalescing / stride32 efficiency | 0.088 实测 | — |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s1 · SM / subpartition / ldst unit / coalescing / throughput by stride gbps | 2334 GB/s 实测 | — |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s16 · SM / subpartition / ldst unit / coalescing / throughput by stride gbps | 411 GB/s 实测 | — |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s2 · SM / subpartition / ldst unit / coalescing / throughput by stride gbps | 1583 GB/s 实测 | — |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s32 · SM / subpartition / ldst unit / coalescing / throughput by stride gbps | 206 GB/s 实测 | — |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s4 · SM / subpartition / ldst unit / coalescing / throughput by stride gbps | 1313 GB/s 实测 | — |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s8 · SM / subpartition / ldst unit / coalescing / throughput by stride gbps | 805 GB/s 实测 | — |
| SM / subpartition / ldst unit / cp async available | true 实测 | — |
| SM / subpartition / ldst unit / cp async commit wait roundtrip cycles | 54.0 实测 | — |
| SM / subpartition / ldst unit / l1 read bw lower bound bytes per cyc per sm | 745 实测 | — |
| SM / subpartition / ldst unit / ldmatrix available | true 实测 | [m8n8] |
| SM / subpartition / ldst unit / ldmatrix x4 latency cycles | 37.0 实测 | — |
| SM / subpartition / ldst unit / lsu request throughput req per cyc per sm | 45 实测 | [16 warp] |
| SM / subpartition / ldst unit / lsu throughput req per cycle per sm prior achieved | 18.2 实测 | — |
| SM / subpartition / ldst unit / stmatrix available | true 实测 | [m8n8, ptxas] |

**给定实例的参数，实测、规格推导与未知按值标示**

| 属性或实验项 | 值与单位 |
| --- | --- |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s16 | 411 GB/s |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s2 | 1583 GB/s |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s32 | 206 GB/s |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s4 | 1313 GB/s |
| gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s8 | 805 GB/s |

<a id="vectorized-ldst-variants"></a>

## vectorized ldst · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `ld.global` | 作者未给 | latency-L1=38 cyc/load [cyc/load] / latency-L2=296 cyc/load [cyc/load] / latency-DRAM=670 cyc/load [cyc/load] / latency-L1hit=206 cyc [cyc] |
| `ld.global-gather` | 作者未给 | bandwidth=1625 GB/s [GB/s] |
| `ld.global.nc` | 作者未给 | bandwidth=955 GB/s [GB/s] |
| `ld.global.v1.b32` | 作者未给 | bandwidth=4001 GB/s [GB/s] |
| `ld.global.v2.b64` | 作者未给 | bandwidth=5682 GB/s [GB/s] |
| `ld.global.v4.b32` | 作者未给 | bandwidth=5909 GB/s [GB/s] / alignment=16 byte [byte] |
| `ld.global.v4-rowgather` | 作者未给 | bandwidth=6174 GB/s [GB/s] |
| `ld.global.v8.b32` | 作者未给 | bandwidth=6450 GB/s [GB/s] / alignment=32 byte [byte] |
| `st.global` | 作者未给 | bandwidth=2335 GB/s [GB/s] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `ld.global-gather` | 实测 bandwidth 1625 GB/s | 旁证 · event + ncu · 1600 万元素逐 lane 随机索引使顺序的 3349 GB/s 和 100% sector 利用降至 1625 GB/s 和 22.2%。 |
| `ld.global.nc` | 实测 bandwidth 955 GB/s | 旁证 · ncu (GEMV broadcast, random+verify) · .nc 和普通读实测 955.5/954.8 GB/s，L1 hit 都是 87.83%，未测到独立纹理回写流量。 |
| `ld.global.v1.b32` | 实测 bandwidth 4001 GB/s | 旁证 · cudaEvent + ncu · 连续 512 MB，1184 block×256 线程，32/64/128-bit 分别 4001/5682/5909 GB/s。 |
| `ld.global.v2.b64` | 实测 bandwidth 5682 GB/s | 旁证 · cudaEvent + ncu · 连续 512 MB，1184 block×256 线程，32/64/128-bit 分别 4001/5682/5909 GB/s。 |
| `ld.global.v4-rowgather` | 实测 bandwidth 6174 GB/s | 旁证 · event + ncu, random idx shuffle · 16384×4096 的逐行 gather，v4 顺序/随机 token 为 6297/6174 GB/s，两者 sector 利用 98.65%。 |
| `ld.global.v4.b32` | 实测 bandwidth 5909 GB/s，实测 alignment 16 byte | 旁证 · cudaEvent + ncu · 连续 512 MB，1184 block×256 线程，32/64/128-bit 分别 4001/5682/5909 GB/s。 event + ncu calibration · 32-bit 的 4.19M 次负载受 LSU 发射约束，128-bit 的 DRAM 利用约 80.7%，7.3 TB/s 为该比例的反推。 旁证 · per-offset separate process · 128-bit 的自然对齐是 16 B，偏移 1/2/4/8/12 B 均在执行时失败。 |
| `ld.global.v8.b32` | 实测 bandwidth 6450 GB/s，实测 alignment 32 byte | 旁证 · inline PTX bench + ncu, random+verify · 真正 256-bit 单指令在 148 block 为 3621 GB/s，对照 128-bit 2208，4736 block 的对照为 6450/6320。 旁证 · per-offset separate process · 256-bit 要求 32 B 对齐，偏移 16 B 在该形态失败。 |
| `ld.global` | 实测 latency-L1 38 cyc/load（依赖结果的回读），实测 latency-L2 296 cyc/load，实测 latency-DRAM 670 cyc/load，实测 latency-L1hit 206 cyc | 旁证 · clock64 pointer-chase · 单 warp 指针链≤128 KB 约 38–39 cyc/load，4–64 MB 约 296–382，256 MB 约 670，保留其独立探针口径。 |
| `st.global` | 实测 bandwidth 2335 GB/s | 旁证 · ncu + timing, verify OK · 512 MB 流式写各缓存操作约 2335 GB/s，L1 hit 为 0%。 |

<a id="vectorized-ldst"></a>

## vectorized ldst：按拼法选择计量窗口

以实际地址对齐、访问宽度和生成的 load/store 条数选择数据，PTX 向量写法可能被后端拆分。

<a id="vectorized-ldst-machine-code"></a>

## vectorized ldst · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| SASS 负载/存储宽度由向量总位数决定，8–256 位对应不同 LDG/STG 宽度修饰。 | cuobjdump SASS matrix，SASS 静态检查 |
| v4.b64 和 v8.b32 在 Blackwell 可各生成一条 256-bit 访存指令。 | SASS，SASS 静态检查 |
| 256-bit LDG 默认 ENL2，evict_first 变为 EFL2，128-bit 形态没有对应字段。 | SASS，SASS 静态检查 |
| .ca/.cg/.cs/.lu/.cv 的读各有 SASS 对应，.cg 表现 GPU 作用域并绕过 L1。 | SASS，SASS 静态检查 |
| L1 normal/last/first/unchanged/no_allocate 分别为普通/EL/EF/EU/NA。 | SASS，SASS 静态检查 |
| 原探针以 ptxas 13.0 和 13.2 对照 24 个指令编码一致，旧工具目标支持另查。 | SASS diff，SASS 静态检查 · gpu=[sm_103a]，toolkit=[ptxas 13.2] |
| 显式 __ldg 或 const 加 restrict 可产生 LDG.E.CONSTANT，仅 const 的测试生成普通 LDG。 | SASS，SASS 静态检查 |
| 向量存取周围可使用已汇编的 L1/L2 预取、丢弃与策略类指令。 | SASS，SASS 静态检查 |

<a id="vectorized-ldst-operands-and-participants"></a>

## vectorized ldst · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| v4.b32、v2.b64、标量 b128 均生成 128-bit LDG，测试中 b128 不能再向量化。 | compile probe，编译可接受性 |
| sm_103a 的 ptxas 13.2 在 v8.b16 用例异常退出。 | compile probe，编译可接受性 · gpu=[sm_103a]，toolkit=[ptxas 13.2] |
| 该种直接写入指令的 L2 eviction 修饰要求 v8.b32 或 v4.b64。 | compile probe，编译可接受性 |
| 此组同配置比较中，256-bit 在并发线程较少时获益较大。 | timing + analysis，运行前后计时 |
| 64 KB 复用 64 次、148 block 时 .ca/默认/.cs 约 0.048 ms，.cg 约 0.186 ms。 | ncu, random+verify (neg-control src-offset 256/256 mismatch)，NCU 计数器、随机输入/种子、负对照、运行返回/正确性 · timing=[ncu]，dimensions=[64KB] |
| 单次访问本样本各种策略均 0.009 ms，高复用 .cg/.lu 用时约为常规策略的 3.9 倍。 | timing，运行前后计时 |
| T=16384、H=4096、top4 的 v4 gather 用时 0.085 ms，unpermute gather-reduce 0.208 ms。 | event + ncu，NCU 计数器 · timing=[ncu]。gather / gather-reduce 为 6,297 / 6,452 GB/s，DRAM SOL 约 80%–82%。 |
| 本 MoE hidden=4096 的连续行读取，作者将 v4 作为优选宽度，需结合具体网格规模。 | event + ncu，NCU 计数器 |
| 把 fp16 字节读成 float 未触发错误，示例为 −0.0423 对正确值 15.8642。 | run, self-negative-control，负对照、运行返回/正确性 |
| 纯读缓存策略在该用例无数值差异，跨 kernel 的 __ldg 检验 1048576 项均无 stale，同一 kernel 写后用 __ldg 再读同址在规范中未定义。 | run, random + cross-kernel test，随机输入/种子、运行返回/正确性 |

<a id="vectorized-ldst-invalid-inputs"></a>

## vectorized ldst · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| load 接受 L2 预取尺寸 64/128/256 B，store 拒绝该尺寸，wt 与 L1 evict_first 也不兼容。 | compile probe，编译可接受性 · dimensions=[64B, 128B, 256B] |
| 128-bit 的自然对齐是 16 B，偏移 1/2/4/8/12 B 均在执行时失败。 | per-offset separate process，方法类别见本行报告方法/试验名 |
| 256-bit 要求 32 B 对齐，偏移 16 B 在该形态失败。 | per-offset separate process，方法类别见本行报告方法/试验名 |
| 128-bit 未对齐和 gather/scatter 越界分别在运行时报对齐与非法内存错误。 | run，运行返回/正确性 |

<a id="vectorized-ldst-issue-rate"></a>

## vectorized ldst · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 连续 512 MB，1184 block×256 线程，32/64/128-bit 分别 4001/5682/5909 GB/s。 | cudaEvent + ncu，NCU 计数器 · timing=[cudaEvent, ncu]。对应的 DRAM 利用率为 51.4%、73.9%、80.7%，load 指令约 4.19M、2.10M、1.05M。 |
| 32-bit 的 4.19M 次负载受 LSU 发射约束，128-bit 的 DRAM 利用约 80.7%，7.3 TB/s 为该比例的反推。 | event + ncu calibration，NCU 计数器 |
| 真正 256-bit 单指令在 148 block 为 3621 GB/s，对照 128-bit 2208，4736 block 的对照为 6450/6320。 | inline PTX bench + ncu, random+verify，NCU 计数器、随机输入/种子、运行返回/正确性 · timing=[ncu]。128/256 bit 在 4,736 blocks 时分别为 6,320/6,450 GB/s；每请求 16/32 sectors，均完整合并。 |
| 线程规模 148→4736 block 的独立扫描，v1/v4/v8 从 655/2207/3587 增至 3934/6314/6266 GB/s。 | timing sweep，运行前后计时、参数扫量 |
| 标量负载约饱和在 3900–4000 GB/s，148 block 时 256-bit 对标量约 5.5 倍。 | timing，运行前后计时。高并发 v4 约 6,300 GB/s；148 blocks 时 v8/v1 分别 3,587/655 GB/s。 |
| .nc 和普通读实测 955.5/954.8 GB/s，L1 hit 都是 87.83%，未测到独立纹理回写流量。 | ncu (GEMV broadcast, random+verify)，NCU 计数器、随机输入/种子、运行返回/正确性 · timing=[ncu]。两者的 L2 hit 分别为 33.21% 与 33.20%。 |
| 512 MB 流式写各缓存操作约 2335 GB/s，L1 hit 为 0%。 | ncu + timing, verify OK，NCU 计数器、运行前后计时、运行返回/正确性 · timing=[ncu]。该写入窗的 DRAM 利用率为 27.3%。 |
| 16384×4096 的逐行 gather，v4 顺序/随机 token 为 6297/6174 GB/s，两者 sector 利用 98.65%。 | event + ncu, random idx shuffle，NCU 计数器、随机输入/种子 · timing=[ncu]。v1 顺序为 3,654 GB/s；v4 顺序的 DRAM 利用率 82.3%。 |
| 1600 万元素逐 lane 随机索引使顺序的 3349 GB/s 和 100% sector 利用降至 1625 GB/s 和 22.2%。 | event + ncu，NCU 计数器，timing=[ncu]。顺序/随机的 DRAM 利用率为 66.4%/57.7%，随机的 L2 hit 为 46.1%。 |
| 无复用 v4 gather 存寄存器/SMEM 的随机行结果为 6174/6185 GB/s。 | event，方法类别见本行报告方法/试验名。顺序行到寄存器/SMEM 为 6,297/6,316 GB/s。 |
| 随机双射 v4 scatter 校验通过，带宽 6303 GB/s。 | event，方法类别见本行报告方法/试验名。输出通过随机双射的逐元素校验。 |
| top-k 合并每个输出 token 一个 block 做 gather-reduce 为 6428 GB/s，按行原子加 2320 GB/s。 | event, random bijection + neg-control (wrong mapping 63/64 mismatch)，随机输入/种子、负对照。同一测量中 gather-reduce 与逐行原子的有效带宽比约 2.76。 |
| 单 warp 指针链≤128 KB 约 38–39 cyc/load，4–64 MB 约 296–382，256 MB 约 670，保留其独立探针口径。 | clock64 pointer-chase，clock64 计时 · [single-warp]，workload=[warp pointer]，timing=[clock64]，dimensions=[128KB, 256KB, 1MB, 64MB, 126MB, 256MB] · 依赖结果的回读 |
| v4 经寄存器再写 SMEM 为 6205 GB/s，16 B cp.async.cg 为 6194 GB/s。 | SASS + event, verify OK，SASS 静态检查、运行返回/正确性。前者以 LDG.E.128.CONSTANT 和 STS.128 传送，后者用 LDGSTS.E.BYPASS.128 直接写 shared。 |

<a id="vector-issue-and-dependencies"></a>

## vector issue and dependencies

此例的加载是 LDG.E.128.CONSTANT，回边含地址运算和 FADD 消费，整段循环时间包括这些指令。 该工况的静态回边为 56 条，其中包括 `FADD ×40, IADD3 ×1, IMAD.WIDE.U32 ×1, LDC.64 ×1, LDG.E.128.CONSTANT ×8, LOP3.LUT ×2`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=LSU(global)，被测指令=LD_GLOBAL_V4，格式=b32x4，谓词=all-32-lane，GPU=1。

固定条件：未给定计时起止，共跑=exclusive，阶段=table。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| LD_GLOBAL_V4 · 汇总工况 · LD_GLOBAL_V4 · 实测，接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 7.987；元素率 (elem/cyc/SM) = 31.948；单 warp 占用 (cyc/unit/warp) = 128.2101；回边均摊 (cyc/loop-instr) = 18.3157 | 每线程寄存器 (reg32/thread) = 34；每块线程数 (count) = 1024；全块寄存器 (reg32) = 34816；回边指令数 (条) = 56；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FADD×40, IADD3×1, IMAD.WIDE.U32×1, LDC.64×1, LDG.E.128.CONSTANT×8, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| LD_GLOBAL_V4 · 汇总工况 · LD_GLOBAL_V4 · 实测，斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 1.992；元素率 (elem/cyc/SM) = 7.968；单 warp 占用 (cyc/unit/warp) = 14.7555；回边均摊 (cyc/loop-instr) = 2.6161；独立链斜率=14.7555 cyc/warp-instr，拟合截距=120.773 cyc，拟合 R²=0.96059 R²，独立累加器8→229.7408 cyc/iter，独立累加器16→296.4672 cyc/iter，独立累加器32→699.424 cyc/iter，独立累加器64→1028.1216 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 96；每块线程数 (count) = 32；全块寄存器 (reg32) = 3072；回边指令数 (条) = 393；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×320, IMAD.WIDE.U32×1, LDC.64×1, LDG.E.128.CONSTANT×64, LOP3.LUT×1, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1 |
| LD_GLOBAL_V4 · 汇总工况 · LD_GLOBAL_V4 · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 拟合 R²=0.99307 R²，依赖链斜率=7.1859 cyc/op，循环截距=59.394 cyc，依赖长度4→96.1436 cyc/iter，依赖长度8→113.1376 cyc/iter，依赖长度16→165.9744 cyc/iter，依赖长度32→293.4752 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 75；回边目标指令 (条) = 1；期望目标指令 (条) = 32；静态回边：BRA.U×1, FADD×67, IADD3×1, IMAD.WIDE.U32×1, LDG.E.128.CONSTANT×1, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1；未通过回边目标指令核对 |
| LD_GLOBAL_V4 · 汇总工况 · LD_GLOBAL_V4 · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 6.7；元素率 (elem/cyc/SM) = 26.801；单 warp 占用 (cyc/unit/warp) = 19.104；回边均摊 (cyc/loop-instr) = 3.1111 | 每线程寄存器 (reg32/thread) = 96；每块线程数 (count) = 128；全块寄存器 (reg32) = 12288；回边指令数 (条) = 393；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×320, IMAD.WIDE.U32×1, LDC.64×1, LDG.E.128.CONSTANT×64, LOP3.LUT×1, MOV×1, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1 |

固定条件：未给定计时起止，实测，LD_GLOBAL_V4，独立累加器=8，依赖=all-independent，阶段=coex。

同一格的值依表头顺序排列。 — 表示该工况未给此项。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| LD_GLOBAL_V4 · 混合负载 · 线程=128，掩码=0xe，活动 warp=[1, 2, 3]，调度器=[1, 2, 3]，共跑=with FFMA (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 3.669 / 26.1666 / 26.1675；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 26.1666 / 0.9999656061908856 / 3.669；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 3.669 / 0.976 / 1.329679216461497 | 每线程寄存器 (reg32/thread) = 42；每块线程数 (count) = 128；全块寄存器 (reg32) = 5376 |
| LD_GLOBAL_V4 · 混合负载 · 线程=256，掩码=0xf0，活动 warp=[4, 5, 6, 7]，调度器=[0, 1, 2, 3]，共跑=with FFMA (A4s0123_B4s0123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 4.351 / 29.4193 / 26.1758；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 29.4193 / 1.1239121631430558 / 4.89；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 4.351 / 0.959 / 1.0029880254319157 | 每线程寄存器 (reg32/thread) = 42；每块线程数 (count) = 256；全块寄存器 (reg32) = 10752 |
| LD_GLOBAL_V4 · 混合负载 · 线程=512，掩码=0x1110，活动 warp=[4, 8, 12]，调度器=[0]，共跑=with FFMA (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 2.609 / 36.7983 / 30.4663；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 36.7983 / 1.2078361993415674 / 3.151；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 2.609 / 0.849 / 0.9200898876404495 | 每线程寄存器 (reg32/thread) = 42；每块线程数 (count) = 512；全块寄存器 (reg32) = 21504 |

共同值：启动资源/spill_bytes = 0 B。

<a id="vector-issue-and-dependencies-missing-fields"></a>

## vector issue and dependencies · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| LD_GLOBAL_V4 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| LD_GLOBAL_V4 | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 1 |
| LD_GLOBAL_V4 | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed、共存/neutral_control_x、共存/over_control_x 为 null | 3 |

<a id="warp-sector-coverage"></a>

## 一个 warp 的标量跨距覆盖几个 32 B sector？

设起始字节地址 32 B 对齐，32 个 lane 全部活动，各读 1 个 FP32。lane i 读 `base + 4 × stride × i` 起连续 4 B。stride=1 时 128 B 连续覆盖 **4 个 sector**；stride=2 时 128 B 有效载荷分布在 **8 个 sector**。若起点再偏 4 B，stride=1 已会覆盖 5 个。按 lane 地址枚举得到的是几何覆盖；这个标量步长 2 例没有同条件的硬件请求计数。[地址覆盖算法](../../../../examples/memory/warp_addresses.py) · [16 B/lane 向量的实际 stride 扫描](#global-ld-conditions)

<a id="global-ld-conditions"></a>

## 顺序 HBM 读与跨距：同一次计时搬了多少有效字节？

B300 上的冷全局读（DRAM→寄存器）用 `moved` 作分子。每线程连续取 4 个 FP32（16 B），512 MiB 数据、592 CTA × 256 线程、stride=1、offset=0，探针报告 **6154.52 GB/s**。按印出的时长重算：536870912 B ÷ (0.08723 ms × 10⁶) = **6154.66 GB/s**。毫秒印值已舍入，GB 为十进制。这个窗口只给载荷和计时，实际 DRAM 读、写各多少字节仍缺同一 launch 的物理计数。

| 冷读模式（都用 ld.global.v4.f32，592 × 256，offset=0） | 分配范围 | 有效读取 B | 报告的 ms | 原报 GB/s | 源格 sector/request、利用率 |
| --- | --- | ---: | ---: | ---: | --- |
| 连续 load，vw=4，stride=1 | 512 MiB | 536870912 | 0.08723 | 6154.52 | 16，100% |
| strided，步长 1 个 16 B 向量 | 256 MiB | 268435456 | 0.06387 | 4202.71 | 16，100% |
| 同一 strided 模式，步长 2 个 16 B 向量 | 256 MiB | 134217728 | 0.04630 | 2898.62 | 32，50% |

后两行的缓冲区相同，步长翻倍使触及的向量数和有效字节减半。另一组以**元素**为步长的扫描记录 2334→1583 GB/s，stride=1 基线含部分 L2 命中，需单独使用。若要判断标量读是否合并，先看[按 warp 地址计算 32 B sector 覆盖](#warp-sector-coverage)。

共同输入：格式=fp32(4B)，执行单元=LSU，稀疏性=dense。

固定条件：工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / DRAM / load / default，实测 · grid=592，block=256，bytes=67108864，dim=1D，reuse_K=32，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=18693.28 GB/s | — |
| ld.global.f32(32-bit) · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=64B-offset(scalar) | 带宽=1342.61 GB/s，sector 利用率=100.0 %，sectors/request=4.0 sector/request | 动态指令计数 (count) = 2097152.0 |
| ld.global.v4.f32(row-gather) · ["LDG.E.128.CONSTANT","LDG.E.CONSTANT"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=1184，block=256，T_rows=16384，H_per_row=4096，bytes=268435456，row_bytes=16384，访问模式=row-gather(MoE token-shuffled)，对齐=16B | 事务大小=128 B，带宽=5588.68 GB/s，sector 利用率=100.0 % | — |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / DRAM / load / default，实测 · grid=592，block=256，bytes=1073741824，dim=1D，reuse_K=2，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=6575.43 GB/s | — |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，occ_pct=47.8，bytes=536870912，dim=1D，per_thread_bytes=16，访问模式=contiguous，对齐=16B | 事务大小=512 B，带宽=6154.52 GB/s，sector 利用率=100.0 %，sectors/request=16.0 sector/request | 动态指令计数 (count) = 1048576.0；占用率 (%) = 47.8 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=strided(S=16x16B)，对齐=16B | 带宽=688.95 GB/s，sector 利用率=50.0 %，sectors/request=32.0 sector/request | 动态指令计数 (count) = 32768.0；占用率 (%) = 46.96 |
| ld.global.f32(32-bit) · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=4B-offset(scalar) | 带宽=1340.89 GB/s，sector 利用率=100.0 %，sectors/request=4.0 sector/request | 动态指令计数 (count) = 2097152.0 |
| ld.global.v4.f32(gather) · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=random-gather，对齐=16B | 带宽=1069.84 GB/s，sector 利用率=55.56 %，sectors/request=18.0 sector/request | 动态指令计数 (count) = 1048576.0；占用率 (%) = 49.02 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / DRAM / load / default，实测 · grid=592，block=256，bytes=100663296，dim=1D，reuse_K=21，total_moved=2113929216，访问模式=contiguous，对齐=16B | 带宽=16656.65 GB/s | — |
| ld.global.v4.f32(row-gather) · ["LDG.E.128.CONSTANT","LDG.E.CONSTANT"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=1184，block=256，T_rows=16384，H_per_row=4096，bytes=268435456，row_bytes=16384，访问模式=row-gather(MoE identity)，对齐=16B | 事务大小=128 B，带宽=5687.19 GB/s，sector 利用率=100.0 % | — |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / L2-resident / load / default，实测，L2 驻留 · grid=592，block=256，bytes=16777216，dim=1D，reuse_K=128，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=29420.81 GB/s | — |
| ld.global.cg.v4 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / cg(L1-bypass)，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=16B | 带宽=5675.65 GB/s，sector 利用率=100.0 %，conflict/L1_hit%=0.0 % | 动态指令计数 (count) = 524288.0；占用率 (%) = 47.25 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=strided(S=2x16B)，对齐=16B | 带宽=2898.62 GB/s，sector 利用率=50.0 %，sectors/request=32.0 sector/request | 动态指令计数 (count) = 262144.0；占用率 (%) = 46.92 |
| ld.global.v4.f32x2 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，occ_pct=48.17，bytes=536870912，dim=1D，per_thread_bytes=32，访问模式=contiguous，对齐=16B | 事务大小=1024 B，带宽=6727.03 GB/s，sector 利用率=50.0 %，sectors/request=32.0 sector/request | 动态指令计数 (count) = 1048576.0；占用率 (%) = 48.17 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / DRAM / load / default，实测 · grid=592，block=256，bytes=167772160，dim=1D，reuse_K=12，total_moved=2013265920，访问模式=contiguous，对齐=16B | 带宽=6687.35 GB/s | — |
| ld.global.v4 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=16B | 带宽=5645.09 GB/s，sector 利用率=100.0 %，conflict/L1_hit%=0.0 % | 动态指令计数 (count) = 524288.0；占用率 (%) = 47.25 |
| st.global.cs.v4 · ["STG.E.128","STG.E.EF.128","STG.E"] · reg→DRAM(STG) / cold-DRAM(no-write-alloc) / store / cs(streaming)，实测 · grid=592，block=256，bytes=536870912，dim=1D，访问模式=contiguous，对齐=16B | 带宽=6218.39 GB/s，sector 利用率=100.0 %，sectors/request=16.0 sector/request | 动态指令计数 (count) = 1048576.0；占用率 (%) = 49.88 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=strided(S=8x16B)，对齐=16B | 带宽=777.3 GB/s，sector 利用率=50.0 %，sectors/request=32.0 sector/request | 动态指令计数 (count) = 65536.0；占用率 (%) = 47.56 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=strided(S=1x16B)，对齐=16B | 带宽=4202.71 GB/s，sector 利用率=100.0 %，sectors/request=16.0 sector/request | 动态指令计数 (count) = 524288.0；占用率 (%) = 48.03 |
| ld.global.f32(32-bit) · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=16B-offset(scalar) | 带宽=1339.39 GB/s | — |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / DRAM / load / default，实测 · grid=592，block=256，bytes=536870912，dim=1D，reuse_K=4，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=6556.16 GB/s，sector 利用率=100.0 %，conflict/L1_hit%=0.0 %，conflict/L2_hit%=0.0 % | 动态指令计数 (count) = 4194304.0；占用率 (%) = 48.65 |
| ld.global.cs.v4 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / cs(streaming)，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=16B | 带宽=6297.75 GB/s，sector 利用率=100.0 %，conflict/L1_hit%=0.0 % | 动态指令计数 (count) = 524288.0；占用率 (%) = 47.33 |
| ld.global.v2.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，occ_pct=47.86，bytes=536870912，dim=1D，per_thread_bytes=8，访问模式=contiguous，对齐=16B | 事务大小=256 B，带宽=5843.68 GB/s，sector 利用率=100.0 %，sectors/request=8.0 sector/request | 动态指令计数 (count) = 2097152.0；占用率 (%) = 47.86 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / L1/L2-hot / load / default，实测，L2 驻留 · grid=592，block=256，bytes=4194304，dim=1D，reuse_K=512，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=16743.73 GB/s | — |
| st.global.v4 · ["STG.E.128","STG.E.EF.128","STG.E"] · reg→DRAM(STG) / cold-DRAM(no-write-alloc) / store / default，实测 · grid=592，block=256，bytes=536870912，dim=1D，访问模式=contiguous，对齐=16B | 带宽=6216.09 GB/s，sector 利用率=100.0 %，sectors/request=16.0 sector/request | 动态指令计数 (count) = 1048576.0；占用率 (%) = 49.88 |
| ld.global.f32(32-bit) · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=0B-offset(scalar) | 带宽=1337.26 GB/s，sector 利用率=100.0 %，sectors/request=4.0 sector/request | 动态指令计数 (count) = 2097152.0 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=strided(S=32x16B)，对齐=16B | 带宽=1078.78 GB/s，sector 利用率=50.0 %，sectors/request=32.0 sector/request | 动态指令计数 (count) = 16384.0；占用率 (%) = 44.82 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=strided(S=4x16B)，对齐=16B | 带宽=1568.55 GB/s，sector 利用率=50.0 %，sectors/request=32.0 sector/request | 动态指令计数 (count) = 131072.0；占用率 (%) = 47.42 |
| ld.global.f32(32-bit) · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=32B-offset(scalar) | 带宽=1347.35 GB/s | — |
| ld.global.f32(32-bit) · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=8B-offset(scalar) | 带宽=1342.61 GB/s | — |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，阻塞或无有效目标数，错位会失败，每格原访问宽度、缓存/工作集、线程并发与其带宽保留，请求模型、TMA 入口和 BF16 捕获读字节分别引用。 CycleScope · bytes=268435456，访问模式=contiguous，对齐=4B-misaligned(128-bit) | 仅有执行状态或计数，未给该性能量 | — |
| ld.global.nc.v4 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / nc(LDG.NC)，实测 · grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=16B | 带宽=5648.89 GB/s，sector 利用率=100.0 %，conflict/L1_hit%=0.0 % | 动态指令计数 (count) = 524288.0；占用率 (%) = 46.98 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / L1/L2-hot / load / default，实测，L2 驻留 · grid=592，block=256，bytes=2097152，dim=1D，reuse_K=1024，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=14582.54 GB/s，sector 利用率=100.0 %，conflict/L1_hit%=99.9 %，conflict/L2_hit%=5.25 % | 动态指令计数 (count) = 4194304.0；占用率 (%) = 42.21 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / DRAM / load / default，实测 · grid=592，block=256，bytes=268435456，dim=1D，reuse_K=8，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=6570.93 GB/s | — |
| ld.global.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / cold-DRAM / load / default，实测 · grid=592，block=256，occ_pct=49.46，bytes=536870912，dim=1D，per_thread_bytes=4，访问模式=contiguous，对齐=16B | 事务大小=128 B，带宽=1356.83 GB/s，sector 利用率=100.0 %，sectors/request=4.0 sector/request | 动态指令计数 (count) = 4194304.0；占用率 (%) = 49.46 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / L2-resident / load / default，实测，L2 驻留 · grid=592，block=256，bytes=33554432，dim=1D，reuse_K=64，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=24573.0 GB/s，sector 利用率=100.0 %，conflict/L1_hit%=85.46 %，conflict/L2_hit%=76.39 % | 动态指令计数 (count) = 4194304.0；占用率 (%) = 42.94 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / L1/L2-hot / load / default，实测，L2 驻留 · grid=592，block=256，bytes=8388608，dim=1D，reuse_K=256，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=24096.54 GB/s | — |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / DRAM / load / default，实测 · grid=592，block=256，bytes=134217728，dim=1D，reuse_K=16，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=10410.93 GB/s，sector 利用率=100.0 %，conflict/L1_hit%=0.02 %，conflict/L2_hit%=1.75 % | 动态指令计数 (count) = 4194304.0；占用率 (%) = 48.81 |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / L1/L2-hot / load / default，实测，L2 驻留 · grid=592，block=256，bytes=262144，dim=1D，reuse_K=8192，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=2742.61 GB/s | — |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / L1/L2-hot / load / default，实测，L2 驻留 · grid=592，block=256，bytes=1048576，dim=1D，reuse_K=2048，total_moved=2147483648，访问模式=contiguous，对齐=16B | 带宽=8735.86 GB/s | — |
| ld.global.v4.f32 · ["LDG.E.128.CONSTANT","LDG.E.128.STRONG.GPU","LDG.E.EF.128","LDG.E.64.CONSTANT","LDG.E.CONSTANT","LDG.E.STRONG.GPU"] · DRAM→reg / DRAM / load / default，实测 · grid=592，block=256，bytes=117440512，dim=1D，reuse_K=18，total_moved=2113929216，访问模式=contiguous，对齐=16B | 带宽=13109.8 GB/s | — |

<a id="global-ld-missing-fields"></a>

## global ld · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| ld.global.v4.f32 | conflict、latency_cyc、occupancy_pct、sass/confirmed、sass/measured_inst、sector_util_pct、txn_bytes 为 null | 11 |
| ld.global.f32(32-bit) | latency_cyc、occupancy_pct、txn_bytes 为 null | 3 |
| ld.global.v4.f32(row-gather) | conflict、latency_cyc、occupancy_pct 为 null | 2 |
| ld.global.v4.f32、ld.global.v4.f32x2、ld.global.v2.f32、ld.global.f32 | latency_cyc 为 null | 4 |
| ld.global.v4.f32、ld.global.v4.f32(gather)、st.global.cs.v4、st.global.v4 | latency_cyc、txn_bytes 为 null | 13 |
| ld.global.cg.v4、ld.global.v4、ld.global.cs.v4、ld.global.nc.v4 | D2_instr2、latency_cyc、txn_bytes 为 null | 4 |
| ld.global.f32(32-bit) | conflict、latency_cyc、occupancy_pct、sass、sector_util_pct、txn_bytes 为 null | 3 |
| ld.global.v4.f32 | bw_gbps、conflict、latency_cyc、occupancy_pct、sass/confirmed、sass/measured_inst、sector_util_pct、txn_bytes 为 null | 1 |

<a id="v8-align-conditions"></a>

## v8 align · 测量与输入条件

v8.f32 的 offset=32 B 格按 32 B/lane 自然对齐，给 6184.01 GB/s。其「8 sectors/request」带有 256-bit sector-group 的记录标签，未提供同窗 NCU sector 计数。对完整、连续、32 B 对齐的 warp，32 lane × 32 B 在地址上覆盖 32 个 32 B sector；[地址覆盖的假设与算法](#warp-sector-coverage)也适用于这里。

共同输入：block=256，bytes=536870912，dim=1D，格式=fp32(4B)，访问模式=contiguous，执行单元=LSU，稀疏性=dense，page_gpu=GPU2。

固定条件：DRAM→reg / cold-DRAM / load / default，工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 实测 · grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=32B (natural=32B) | 事务大小 (B) = 32；带宽 (GB/s) = 6184.01；sector 利用率 (%) = 100.0；sectors/request (sector/request) = 8 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 实测 · grid=296，vec_bits=256，per_thread_bytes=32，对齐=offset=0B (natural=32B) | 事务大小 (B) = 32；带宽 (GB/s) = 4224.93；sector 利用率 (%) = 100.0；sectors/request (sector/request) = 8 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 实测 · grid=1184，vec_bits=256，per_thread_bytes=32，对齐=offset=0B (natural=32B) | 事务大小 (B) = 32；带宽 (GB/s) = 6756.83；sector 利用率 (%) = 100.0；sectors/request (sector/request) = 8 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 阻塞或无有效目标数，错位会失败 · 受阻，按 该实验的 vector/alignment 条件，外部访存或 compiler 对象没有同一 lane 对齐 sweep。 · grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=4B (natural=32B) | 事务大小 (B) = 32；sectors/request (sector/request) = 8 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 阻塞或无有效目标数，错位会失败 · 受阻，按 该实验的 vector/alignment 条件，外部访存或 compiler 对象没有同一 lane 对齐 sweep。 · grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=48B (natural=32B) | 事务大小 (B) = 32；sectors/request (sector/request) = 8 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 实测 · grid=148，vec_bits=256，per_thread_bytes=32，对齐=offset=0B (natural=32B) | 事务大小 (B) = 32；带宽 (GB/s) = 2361.33；sector 利用率 (%) = 100.0；sectors/request (sector/request) = 8 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 阻塞或无有效目标数，错位会失败 · 受阻，按 该实验的 vector/alignment 条件，外部访存或 compiler 对象没有同一 lane 对齐 sweep。 · grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=16B (natural=32B) | 事务大小 (B) = 32；sectors/request (sector/request) = 8 | — |
| ld.global.v4.f32(LDG.E.128) · ["LDG.E.128.CONSTANT"] / LDG.E.128 · 实测 · grid=592，vec_bits=128，per_thread_bytes=16，对齐=offset=0B (natural=16B) | 事务大小 (B) = 16；带宽 (GB/s) = 4473.92；sector 利用率 (%) = 100.0 | — |
| ld.global.v4.f32(LDG.E.128) · ["LDG.E.128.CONSTANT"] / LDG.E.128 · 阻塞或无有效目标数，错位会失败 · 受阻，按 该实验的 vector/alignment 条件，外部访存或 compiler 对象没有同一 lane 对齐 sweep。 · grid=592，vec_bits=128，per_thread_bytes=16，对齐=offset=4B (natural=16B) | 事务大小 (B) = 16 | — |
| ld.global.v4.f32(LDG.E.128) · ["LDG.E.128.CONSTANT"] / LDG.E.128 · 阻塞或无有效目标数，错位会失败 · 受阻，按 该实验的 vector/alignment 条件，外部访存或 compiler 对象没有同一 lane 对齐 sweep。 · grid=592，vec_bits=128，per_thread_bytes=16，对齐=offset=8B (natural=16B) | 事务大小 (B) = 16 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 实测 · grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=0B (natural=32B) | 事务大小 (B) = 32；带宽 (GB/s) = 6216.09；sector 利用率 (%) = 100.0；sectors/request (sector/request) = 8 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 阻塞或无有效目标数，错位会失败 · 受阻，按 该实验的 vector/alignment 条件，外部访存或 compiler 对象没有同一 lane 对齐 sweep。 · grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=8B (natural=32B) | 事务大小 (B) = 32；sectors/request (sector/request) = 8 | — |
| ld.global.v8.f32(LDG.E.256) · ["LDG.E.ENL2.256"] / LDG.E.ENL2.256 · 实测 · grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=0B (natural=32B) | 事务大小 (B) = 32；带宽 (GB/s) = 6186.29；sector 利用率 (%) = 100.0；sectors/request (sector/request) = 8 | — |
| ld.global.v4.f32(LDG.E.128) · ["LDG.E.128.CONSTANT"] / LDG.E.128 · 实测 · grid=592，vec_bits=128，per_thread_bytes=16，对齐=offset=16B (natural=16B) | 事务大小 (B) = 16；带宽 (GB/s) = 4418.55；sector 利用率 (%) = 100.0 | — |

<a id="v8-align-missing-fields"></a>

## v8 align · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| ld.global.v8.f32(LDG.E.256) | latency_cyc、occupancy_pct 为 null | 6 |
| ld.global.v8.f32(LDG.E.256) | bw_gbps、latency_cyc、occupancy_pct、sector_util_pct 为 null | 4 |
| ld.global.v4.f32(LDG.E.128) | conflict/sectors_per_req、latency_cyc、occupancy_pct 为 null | 2 |
| ld.global.v4.f32(LDG.E.128) | bw_gbps、conflict/sectors_per_req、latency_cyc、occupancy_pct、sector_util_pct 为 null | 2 |

[TMEM 量化输出的行步长与 sector 算例](../arithmetic/E20014-packed-conversion-rounding-and-control.md#row-major-quant-writeback)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [常量缓存的广播与分歧地址](E20039-constant-cache-broadcast-and-divergent-addresses.md#constant-cache-conditions) · [shared 访存的 bank、宽度与服务率](E20019-shared-memory-bank-service-and-vector-access.md#vector-issue-and-dependencies)
