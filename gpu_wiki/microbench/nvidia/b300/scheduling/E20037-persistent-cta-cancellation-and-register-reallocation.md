# E20037 持久 CTA、取消工作与动态寄存器

常驻方案让 148 个 CTA 用原子队列分派 tile，与普通多波网格比较整核 wall。保持 128 threads/CTA、1 CTA/SM、同一 tile 负载与迭代数，speedup 才能按普通/常驻求。动态调寄存器的 warpgroup 另受占用与伙伴释放约束。

**常驻 CTA 如何取得新工作或调整寄存器，哪些尝试会失败？**

<a id="cancellation"></a>

## 持久 CTA 调度与 cluster launch control

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / cluster launch control / query cancel available | true 实测 | [ptxas] |
| GPU / cluster launch control / role | 持久 kernel 可用 cluster launch control 试取消尚未派发的 CTA 工作，并查询是否取得该工作。 实际成功和加速另查对应格。 未确定 | — |
| GPU / cluster launch control / try cancel available | true 实测 | [sm_103a] |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.cluster_launch_control` | 持久 CTA 可尝试取消尚未派发的 CTA 工作并查询结果，再接受下一 tile。 一次请求不保证获取成功。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.cluster_launch_control` | 控制 gpu.cluster_cga。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| cluster launch control | 持久 CTA 可尝试取消尚未派发的 CTA 工作并查询结果，再接受下一 tile。 一次请求不保证获取成功。 |

| 原始问题与实际配置 | 时间窗及比例 |
| --- | --- |
| grid(cooperative_groups grid.sync) · 1 · uniform(zero inner work) · grid_barrier x N in one kernel · block=128 · barriers=800 | m_round_trip_cyc=2493.32 cyc，m_round_trip_us=1.2264 µs，m_bar_cyc_total_med=2121482.0 cyc，m_neutral_ctrl_cyc_total=126823.0 cyc，m_cyc_spread_min=2121482.0 cyc，m_cyc_spread_max=2121482.0 cyc，m_spin_iters_per_bar=0.0，m_timeouts=0 |
| none · 1184 · uniform · persistent(148 resident, atomic work queue) vs plain_multi_wave | m_wall_us_multiwave=563.68 µs，m_wall_us_persistent=562.112 µs，m_persistent_speedup_x=1.0028，m_tiles_per_cta_imbalance_x=1.0 |

工况为 GPU5 的 persist 阶段，每点 5 次，128 threads/CTA、1 CTA/SM。 各 tile 负载均匀，plain 网格按多波启动，另一侧以 148 个常驻 CTA 通过原子队列取 tile。 speedup 为普通 wall 除以常驻 wall。 相同 CTA 数必须再匹配 work_iters_ffma。

| 相同输入的两种执行 | 普通 multiwave 的整核 wall（µs） | 148 CTA 常驻原子工作队列的整核 wall（µs） | 原 speedup / 每 CTA 的 tile 分配不均比 |
| --- | --- | --- | --- |
| 148 CTA，200 FFMA 工作迭代，1.0 波 | 7.552 | 7.584 | 0.9958× / 1.0×，作者判读 tie |
| 296 CTA，200 FFMA 工作迭代，2.0 波 | 8.608 | 8.544 | 1.0075× / 1.0×，作者判读 tie |
| 296 CTA，2000 FFMA 工作迭代，2.0 波 | 20.736 | 20.864 | 0.9939× / 1.0×，作者判读 tie |
| 297 CTA，2000 FFMA 工作迭代，2.0068 波 | 27.68 | 27.648 | 1.0012× / 1.5×，作者判读 tie |
| 592 CTA，2000 FFMA 工作迭代，4.0 波 | 36.032 | 35.744 | 1.0081× / 1.0×，作者判读 tie |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| persistent sched | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| persistent sched | CLC 动态领任务、过度投放、组调度与 PDL 跨 launch 重叠。 [sm_103a, CUDA 13.2, ncu 2026.1, compute_103a]，[148 SM, 126.5 MB, 267.7 GB, 13.2, 2026.1, 0, 0] |
| persistent sched | 省 PDL wait 的读写对照未可靠触发错误，不能据此删除接口要求的 wait。 [CUDA 13.2]，[13.2, 65536/262144, 0, 1] |
| persistent sched | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

<a id="persistent-sched-variants"></a>

## persistent sched · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `clusterlaunchcontrol.query_cancel` | 作者未给 | 作者判读 semantics=exit-on-false [verdict] |
| `clusterlaunchcontrol.try_cancel` | UGETNEXTWORKID.SELFCAST | latency=2554 cyc [cyc] |
| `clusterlaunchcontrol.try_cancel.multicast` | UGETNEXTWORKID.BROADCAST | 作者判读 correctness=pass [verdict] |
| `griddepcontrol.launch_dependents` | none | overlap-saving=11.1 percent [percent] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `clusterlaunchcontrol.query_cancel` | 作者判读 semantics exit-on-false | 旁证 · run (B2) · is_canceled 为假时退出，之后重复 try_cancel 属未定义 |
| `clusterlaunchcontrol.try_cancel.multicast` · `UGETNEXTWORKID.BROADCAST` | 作者判读 correctness pass | random+host-ref · 独立试验 · run sweep (B5) · cluster2/4 均按整组领取，返回首 CTA，编号能被组大小整除 |
| `clusterlaunchcontrol.try_cancel` · `UGETNEXTWORKID.SELFCAST` | 实测 latency 2554 cyc | clock64 · 独立试验 · clock64 latency (E1) · 2368/296 个并发 CTA 的未重叠取工往返约 2554/510 周期，分别约 1.26/0.25 µs |
| `griddepcontrol.launch_dependents` · `none` | 实测 overlap-saving 11.1 percent | timing · 独立试验 · timing (C1/C3/E3) · 前后两个 kernel 重叠后每对由 1.750 到 1.556 ms，节约 11.1% |

<a id="setmaxnreg-variants"></a>

## setmaxnreg · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `setmaxnreg.dec.sync.aligned.u32` | USETMAXREG.DEALLOC.CTAPOOL | latency=78 cyc [cyc] |
| `setmaxnreg.inc.sync.aligned.u32` | USETMAXREG.TRY_ALLOC.CTAPOOL | latency=53 cyc [cyc] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `setmaxnreg.dec.sync.aligned.u32` · `USETMAXREG.DEALLOC.CTAPOOL` | 实测 latency 78 cyc | clock64 · 独立试验 · clock64 (e1) · 资源足够的 inc 约 53 cyc，dec 约 78，成对约 100–150 cyc，计钟底数约 2 |
| `setmaxnreg.inc.sync.aligned.u32` · `USETMAXREG.TRY_ALLOC.CTAPOOL` | 实测 latency 53 cyc | clock64 · 独立试验 · clock64 (e1) · 资源足够的 inc 约 53 cyc，dec 约 78，成对约 100–150 cyc，计钟底数约 2 |

<a id="persistent-sched"></a>

## persistent sched：按拼法选择计量窗口

从可常驻 CTA 数、取消或取新任务的操作和退出分支判断调度开销，同样的 grid 尺寸可以有不同尾部。

<a id="persistent-sched-assembly-targets"></a>

## persistent sched：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `mov.b128 q, {r1,r2,r3,r4}; clusterlaunchcontrol.query_cancel.is_canceled.pred.b128 p, q; selp.u32 r0, 1, 0, p;`<br>is_canceled form only | rc=0 · 0050: LOP3.LUT P0, RZ, R6, 0x1, RZ, 0xc0, !PT &#124; 0060: SEL R5, RZ, 0x1, !P0 | rc=0 · 0050: LOP3.LUT P0, RZ, R6, 0x1, RZ, 0xc0, !PT &#124; 0060: SEL R5, RZ, 0x1, !P0 | rc=0 · 0050: LOP3.LUT P0, RZ, R6, 0x1, RZ, 0xc0, !PT &#124; 0060: SEL R5, RZ, 0x1, !P0 |
| `clusterlaunchcontrol.try_cancel.async.shared::cta.mbarrier::complete_tx::bytes.multicast::cluster::all.b128 [r1], [r2];`<br>exact form | rc=255 · Feature '.multicast::cluster::all' not supported on .target 'sm_103' | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0070）；ELECT @0x0040；UGETNEXTWORKID.BROADCAST @0x0050；BRA.U.ANY @0x0080 | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0070）；ELECT @0x0040；UGETNEXTWORKID.BROADCAST @0x0050；BRA.U.ANY @0x0080 |

<a id="persistent-sched-operands-and-participants"></a>

## persistent sched · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| CLC 的 b128 result 需 16B 对齐的共享内存，异步完成向 mbarrier 计 16B，待完成后查被取消坐标 | 编译可接受性、运行返回/正确性，compile+run |
| 128 线程块的同时驻留上限 2368，4096/8192 CTA 各取消 1728/5824，低于上限时无工作可取消 | 运行返回/正确性、设备属性，run + occupancy API (B1/B2) · [128-thread] |
| is_canceled 为假时退出，之后重复 try_cancel 属未定义 | 运行返回/正确性，run (B2) |
| 众多小 tile 的 CLC 对全局 atomicAdd 队列约快 10%，工作大时差异收窄 | 运行前后计时，timing + balance stats (B4) · 尾端等待 |
| cluster2/4 均按整组领取，返回首 CTA，编号能被组大小整除 | 参数扫量、运行返回/正确性，run sweep (B5) |
| 观测领取大致沿原 grid 波次，若需 L2 复用另行安排 tile 顺序 | 运行返回/正确性，run per-CTA analysis (B6) · [single CTA] |
| 生产端 launch_dependents 使后继可调度，后继 wait 取得前序完成和可见性 | 编译可接受性、运行返回/正确性，compile+run (C) · 完成往返 |
| 后继 launch 需在同一 stream 启用 programmaticStreamSerializationAllowed | 运行返回/正确性，run (C4) |
| 前后两个 kernel 重叠后每对由 1.750 到 1.556 ms，节约 11.1% | 运行前后计时，timing (C1/C3/E3) |
| 1024 线程块 GEMM 最多驻留 296 CTA，1024/2304 tile 各经 CLC 领取 728/2008，全部 tile 各一次 | 随机输入/种子、运行返回/正确性，random verify + cover (D1) · [1024 threads, M=1024, M=1536, M=512] |
| 均衡 1536³ 下动态、静态轮转、swizzle 分别约 0.70/0.74/0.74 ms，调度与空间遍历可组合 | 运行前后计时，timing (D2) |
| 偏斜 MoE 对单 expert 静态分配有最高 15–19 倍优势，对公平扁平轮转仅 1.0–1.07 倍 | 运行前后计时、随机输入/种子，random skewed multi-seed timing + cover (D3, clc_moe_balance2) |
| 2–8 级 PDL 链的随机正确性均通过，节约 4.7%–15.3% | 运行前后计时、随机输入/种子、运行返回/正确性，random verify + timing (D4) |
| 2000 次 launch 平均 4.38 µs，超整波一个 tile 约多 4.9%，均衡负载普通 grid 约快 8% | 运行前后计时，timing (E2) |
| CLC 结果地址偏 4B 时触发未对齐错误 | 运行返回/正确性，run |
| CUDA 13 读取频率可用 cudaDevAttrClockRate，所述 cudaDeviceProp 成员已移除 | 编译可接受性，compile |

<a id="persistent-sched-machine-code"></a>

## persistent sched · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 本地取工作和 multicast 分别用 UGETNEXTWORKID.SELFCAST/BROADCAST | SASS 静态检查，SASS cuobjdump |
| query 的实现载入 128 位 handle，取 bit0 判取消并解出 CTA 坐标 | SASS 静态检查，SASS cuobjdump |
| arrive.expect_tx 与 parity wait 分别用 SYNCS 到达和相位检查 | SASS 静态检查，SASS cuobjdump |
| try_cancel/query 需 PTX≥8.6、sm_100+，multicast 另有架构家族要求，griddepcontrol 从 sm_90+ | 编译可接受性，ptxas |
| sm_90 上该 CLC 指令在编译阶段被拒 | 编译可接受性，ptxas |
| 13.0/13.2 汇编同一 CLC PTX，43 条操作序列相同 | SASS 静态检查、编译可接受性，cross-ptxas SASS diff |

<a id="persistent-sched-dependency-latency"></a>

## persistent sched · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 前序写出并发布后触发，后继先做无依赖 prologue，再 wait 读数据，随机对照通过 | 随机输入/种子、运行返回/正确性，random verify (C2/C3) |
| 2368/296 个并发 CTA 的未重叠取工往返约 2554/510 周期，分别约 1.26/0.25 µs | clock64 计时，clock64 latency (E1) · 完成往返 |
| 缺匹配 launch_dependents 的 wait 在本例退为等待前序 grid 完成，结果正确 | 运行返回/正确性，run · 完成往返 |

<a id="persistent-sched-invalid-inputs"></a>

## persistent sched · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 未等 mbar 完成即读 handle 的样例启动失败 | 运行返回/正确性，run · 完成往返 |
| 忽略取消失败可导致漏项、重做或循环不退出，应在首次失败结束该领取循环 | 运行返回/正确性，run (F5) |

<a id="persistent-sched-independent-controls"></a>

## clusterlaunchcontrol.query_cancel 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `clusterlaunchcontrol.query_cancel` | 该测试命名为 query，实际从 UGETNEXTWORKID 发起经 test_wait 到完成，扣 arrive 得 266.4 cycles，本地 query.is_canceled 只是位测试 LOP3+SEL。 |
| `clusterlaunchcontrol.try_cancel.multicast` | 32 个探针 SM、总 n=4096，取消/拒绝响应的 266.4 cycles 与该 multicast::cluster::all 的独立 issue 或一次掩码的完成各自独立。 |

<a id="setmaxnreg"></a>

## setmaxnreg：按拼法选择计量窗口

寄存器在 warpgroup 间的增减涉及同步与可用预算，先确认具体目标接受所选操作，再读实验机观察。

<a id="setmaxnreg-operands-and-participants"></a>

## setmaxnreg · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 设备字段为 65536 个 32 位寄存器/SM、65536/CTA、warp32、148 SM | 设备属性，cudaGetDeviceProperties (b_regfile_probe) · [warp=32.] |
| 各 warpgroup 每线程预算总和不能超过 warpgroup 数乘入口预算，池容量再乘 128 | 随机输入/种子、运行返回/正确性，random verify + hang-boundary (b_conserve_nwg) |
| 五组受控测试最大可行值均刚好到池总额，消费者再加 8 就挂起 | 参数扫量、运行返回/正确性，hang-boundary sweep isolated (rv_boundary_sweep) |
| 本例双参数 launch_bounds 以 65536/(最低驻留块数×线程数) 约束入口，maxnreg 显式给值 | 编译可接受性，compile |
| 部分 warpgroup 执行属未定义，池足够的本例未报错，不能据此外推 | 负对照、运行返回/正确性，run negative-control (b_aligned) · [128 threads] |
| 单消费者可申请上限为 min(256,WG数×入口−其余生产者总额) | 分析/估计、运行返回/正确性，derivation + verify |
| 两组的 40/232 在入口128 卡住、144 成功，入口128 时消费者至多216 | 运行返回/正确性，run (c1) · [1-CTA, 2-CTA] |
| 总请求超过生产者释放额会让消费者永久重试 | 运行返回/正确性，run (c3) |
| 重负载消费者的驻留从 1.00 到 1.76 CTA/SM，warp 利用从 6.34% 到 11.2% | NCU 计数器，ncu (d_occupancy) |
| 该样例在入口一次重分配约百周期，置于 tile 循环会每轮重复支付 | 运行前后计时，timing (e4) |
| 超池的 inc 表现为持续自旋，不能期待自动 spill 解决 | 运行返回/正确性，run |
| 160 线程的尾部不满 warpgroup 属未定义，此次未观察到故障 | 运行返回/正确性，run (f6_boundary) |

<a id="setmaxnreg-machine-code"></a>

## setmaxnreg · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 让编译器确定入口寄存器预算，双参数 launch_bounds、函数 maxnreg 或 PTX .maxnreg 可启用该指令 | SASS 静态检查，SASS cuobjdump |
| 独立 -maxrregcount 在此例未生成规定入口预算，警告 C7508 后指令被忽略 | SASS 静态检查、编译可接受性，compile + SASS |
| dec 的绝对目标是每线程寄存器数，USETMAXREG.DEALLOC 将富余归还 CTA 池 | SASS 静态检查，SASS cuobjdump |
| inc 的 TRY_ALLOC 加分支重试，池不足时阻塞 | SASS 静态检查，SASS cuobjdump |
| 两侧未发单独 BAR/MEMBAR，收敛由统一指令合同承担 | SASS 静态检查，SASS cuobjdump |
| 每个 warpgroup 共 128 线程，四个 warp 必须一致执行 | SASS 静态检查、运行返回/正确性，SASS + run · [128 threads, 4 warps] |
| dec 与 inc 的寄存器均通过相同 CTA 的池转移 | SASS 静态检查、运行返回/正确性，SASS + run (b_conserve3) |
| 40/216 的双缓冲 GEMM 在三种规模均与禁用重分配的结果一致 | SASS 静态检查、随机输入/种子、运行返回/正确性，random verify + SASS (d_gemm_ws) · [K=256/512/1024] |
| 资源不足的 inc 以 TRY_ALLOC 与分支忙等消耗调度机会 | SASS 静态检查，SASS (e2) |
| 入口128、100 个累加器的例子中 inc 到216 将 300B 本地 spill 降至零 | 编译可接受性，ptxas resource-usage (e3_spill) |
| 生产侧降至 24 后若仍有约 80 活跃寄存器，编译器将多余量 spill，480B 栈样例未见错误 | SASS 静态检查、随机输入/种子、运行返回/正确性，SASS + random verify (f4b_corruption) |
| 12.9/13.0/13.2 对同一 sm_103a PTX 的 dec96/inc232 编码一致 | SASS 静态检查、编译可接受性，cross-ptxas SASS diff (xversion) |
| sm_103a 的本测 PTX 至少 8.8，12.8 ptxas 不接受该目标，12.9 可 | 编译可接受性，ptxas |

<a id="setmaxnreg-invalid-inputs"></a>

## setmaxnreg · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 24–256 按八递增的 30 档都通过，dec 超入口预算或非法立即数被拒 | 编译可接受性，ptxas full enumeration |
| 立即数越界、非八的倍数或 dec 高于入口会在 ptxas 阶段失败 | 编译可接受性，ptxas |

<a id="setmaxnreg-dependency-latency"></a>

## setmaxnreg · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| dec 后立即可释放，inc 成功后随后代码即可用，等待发生在资源不足的重试阶段 | SASS 静态检查，SASS |
| 该依赖链内核仅由 117 到 111 µs，驻留增加的收益取决于瓶颈 | 运行前后计时，timing (d4) |

<a id="setmaxnreg-issue-rate"></a>

## setmaxnreg · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 资源足够的 inc 约 53 cyc，dec 约 78，成对约 100–150 cyc，计钟底数约 2 | clock64 计时，clock64 (e1) |

<a id="register-reallocation"></a>

## warpgroup 动态寄存器重分配

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| setmaxnreg | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| setmaxnreg | warpgroup 寄存器预算转移、CTA 池守恒与驻留、spill 和阻塞。 [sm_103a, CUDA 13.2.51, compute_103a]，[148 SM, 65536, 64, 32, 13.2] |
| setmaxnreg | 1→1.76 CTA/SM 和 spill 清除已测，大 tile TCGEN 整 GEMM 的两版本 TFLOP/s 尚缺。 [1→1.76 CTA/S] |
| setmaxnreg | 此 kernel 的 NCU local 流量为零，300/480/0B 的 spill 来自静态 ptxas 资源报告。 [0, 300B, 480B, 0] |
| setmaxnreg | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / register file / setmaxnreg / available | true 实测 | — |
| SM / subpartition / register file / setmaxnreg / dec inc pair cycles | 104 实测 | — |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
