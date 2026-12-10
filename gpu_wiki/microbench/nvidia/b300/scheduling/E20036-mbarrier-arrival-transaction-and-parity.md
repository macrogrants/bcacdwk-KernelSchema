# E20036 mbarrier 到达、事务与 parity

mbarrier 的代翻转要求本代的到达数和待完成事务字节均归零。arrive.expect_tx 同时贡献一次到达并登记字节。纯握手往返约 487 cyc/stage；32 至 1024 个线程并发到达同一 barrier 时，从约 16 增至 73 clk。

**参与计数、期待字节和阶段翻转满足哪些条件才能脱离等待？**

<a id="participants-and-bytes"></a>

## 到达数、字节与代翻转

本代的到达数和待完成事务字节必须同时归零，才会翻转 phase。要给等待计时，先确定终点是单次 arrive、读到 parity 已翻转，还是两方完成一轮握手。

| 所见的量 | 可用于哪个窗口 |
| --- | --- |
| `mbarrier_latency_cyc` / `mbarrier_cyc` = 56 | 旧构建兼容值；发布记录已弃用这一混合别名，arrive、test_wait、往返各有独立条件。通用名没有一条对应的实测指令延迟。 |
| arrive→观察相位翻转，56 cyc | 另一项具名实验在 count=1 初始化后 arrive，再用 try_wait.parity 观察翻转。原登记也以这**同一次往返**代理 commit-and-observe 的耗时。不能单独分出 commit 或 TMA 的事务完成周期。 |
| `mbarrier-pingpong`，约 487 cyc/stage | clock64 测得一轮纯握手往返。改变流水级数可隐藏部分等待，单轮握手仍按这个协议计。 |

[逐操作的 arrive、test_wait 与 ping-pong 探针](E20036-mbarrier-arrival-transaction-and-parity.md#mbarrier-variants)

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.mbarrier_hw` | mbarrier 的到达数、事务字节及 phase/parity 分别参与完成判断，TMA 生产者和等待者必须遵守同一阶段的协议。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.gpc.tpc.sm.mbarrier_hw` | 与对方同步 gpu.gpc.tpc.sm.subpartition.ldst_unit、gpu.gpc.tpc.sm.subpartition.tensor_core、gpu.gpc.tpc.sm.tma_engine。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| mbarrier hw | mbarrier 的到达数、事务字节及 phase/parity 分别参与完成判断，TMA 生产者和等待者必须遵守同一阶段的协议。 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| mbarrier | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| mbarrier | 核对到达数、事务字节、奇偶相位、TMA/MMA 完成、跨 CTA 到达。 [sm_103a, CUDA 13.2, ptxas 13.2.51, 2032 MHz, compute_103a]，[13.2, 13.2, ~2032 MHz, 1 clk, 0.492 ns] |
| mbarrier | 原页此处自报本族范围内无另列缺项。 |
| mbarrier | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

本类含 mbarrier、named barrier、fence、elect、cluster、tcgen05 生命周期。发起、完成、作用域及次序语义分别写。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| README | 源记录分设备实验与汇编工具链边界，原始实验目录仅作追溯坐标。 [sm_103a] |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / mbarrier hw / arrive count mode / available | true 实测 | — |
| SM / mbarrier hw / arrive count mode / block barrier cycles by nthreads | n1024=299，n128=110，n256=136，n32=101，n512=187，n64=101 实测 | — |
| SM / mbarrier hw / mbar latency cycles | 26 实测 | — |
| SM / mbarrier hw / modes | [arrive_count, transaction_count, phase_parity] 未确定 | — |
| SM / mbarrier hw / tcgen05 fence latency cycles | 21 实测 | — |

[E20036 mbarrier · 助记符、SASS 与时间窗](#mbarrier-variants)

<a id="mbarrier-variants"></a>

## mbarrier · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `mbarrier` | 作者未给 | max-per-cta=29040 count [count] |
| `mbarrier.arrive` | 作者未给 | latency=24 cyc [cyc] |
| `mbarrier.arrive-concurrent` | 作者未给 | scaling=73 cyc [cyc] |
| `mbarrier.arrive.expect_tx` | 作者未给 | latency=24 cyc [cyc] |
| `mbarrier.arrive.shared::cluster` | 作者未给 | 作者判读 semantics=remote-arrive [verdict] |
| `mbarrier.init` | 作者未给 | latency=46 cyc [cyc] |
| `mbarrier-pingpong` | 作者未给 | round-trip=487 cyc [cyc] |
| `mbarrier.test_wait.parity` | 作者未给 | latency=50 cyc [cyc] |
| `mbarrier.try_wait.parity` | 作者未给 | latency-suspend=7772 cyc [cyc] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `mbarrier-pingpong` | 实测 round-trip 487 cyc | 旁证 · clock64 · 纯握手往返每 stage 约 487 clk/240ns，增加级数隐藏等待而不缩短单握手 |
| `mbarrier.arrive-concurrent` | 实测 scaling 73 cyc | 旁证 · clock64 · 同一 barrier 的并发到达从 32 线程约 16 clk 到 1024 线程约 73 clk |
| `mbarrier.arrive.expect_tx` | 实测 latency 24 cyc | 旁证 · run random bytes · arrive.expect_tx 同时贡献一次到达并登记本代事务字节 · run random · 相位翻转需要到达数和剩余事务字节两者同时归零 · clock64 · 登记事务字节的 arrive 与普通 arrive 在本计时等价 |
| `mbarrier.arrive.shared::cluster` | 作者判读 semantics remote-arrive | 旁证 · run random payload · follower 对映射过的 leader 地址作 cluster arrive，leader 用本地 wait · compile matrix + run · 没有远端 try_wait/test_wait 指令，消费者应等待自身 CTA 的对象 |
| `mbarrier.arrive` | 实测 latency 24 cyc | 旁证 · clock64 amortized loop · 单线程 clock64 中 init 约 46、arrive/expect_tx/complete_tx 各 24、未就绪 test_wait 26 clk · run · arrive 按线程计数，T 个线程各一次正好完成 init(T) |
| `mbarrier.init` | 实测 latency 46 cyc | 旁证 · clock64 amortized loop · 单线程 clock64 中 init 约 46、arrive/expect_tx/complete_tx 各 24、未就绪 test_wait 26 clk |
| `mbarrier.test_wait.parity` | 实测 latency 50 cyc | 旁证 · clock64 · test_wait 立即返回，重复调用会热轮询，有的单步未就绪计时仅 26 clk |
| `mbarrier.try_wait.parity` | 实测 latency-suspend 7772 cyc | 旁证 · clock64 latency · 未就绪 try_wait 一次约 7772 clk 后返假，就绪时约 50 clk |
| `mbarrier` | 实测 max-per-cta 29040 count | 旁证 · run · opt-in 232448B 给容量推算 29056 个，实际 29040 个工作 |

<a id="mbarrier"></a>

## mbarrier：按拼法选择计量窗口

同步代价依参与者、phase、arrival 和预期传输字节。 先核进展条件，再用所需的到达或等待窗口。

<a id="mbarrier-assembly-targets"></a>

## mbarrier：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `mbarrier.arrive.release.cluster.shared::cluster.b64 _, [r1];`<br>exact form | rc=0 · 0020: MEMBAR.ALL.CTA &#124; 0030: MEMBAR.ALL.GPU &#124; 0040: ERRBAR &#124; 0050: CGAERRBAR &#124; 0060: SYNCS.ARRIVE.TRANS64.RED.A1T0 RZ, [UR4], RZ | rc=0 · 0020: MEMBAR.ALL.CTA &#124; 0030: MEMBAR.ALL.GPU &#124; 0040: ERRBAR &#124; 0050: CGAERRBAR &#124; 0060: SYNCS.ARRIVE.TRANS64.RED.A1T0 RZ, [UR4], RZ | rc=0 · 0020: MEMBAR.ALL.CTA &#124; 0030: MEMBAR.ALL.GPU &#124; 0040: ERRBAR &#124; 0050: CGAERRBAR &#124; 0060: SYNCS.ARRIVE.TRANS64.RED.A1T0 RZ, [UR4], RZ |

<a id="mbarrier-machine-code"></a>

## mbarrier · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| .shared 与 .shared::cta 在探针的编码相同 | SASS 静态检查、编译可接受性，compile+SASS |
| 初始化、失效、到达、事务完成、相位查询各有不同 SYNCS opcode，try_wait 带 TRYWAIT 位 | SASS 静态检查，SASS (cuobjdump) |

<a id="mbarrier-dependency-latency"></a>

## mbarrier · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 远端 cluster 地址可用于到达/事务/退出计数等，初始化、废止和等待限本地 | 编译可接受性，compile matrix |
| 普通项各一条 SASS，带 ticks 的尝试等待包括 TRYWAIT、NANOSLEEP 和复查 | SASS 静态检查，SASS |
| 没有远端 try_wait/test_wait 指令，消费者应等待自身 CTA 的对象 | 编译可接受性、运行返回/正确性，compile matrix + run |
| 随机 TMA 强制按完整字节数登记，带完成通知的读入后等待，再读 SMEM，零错 | 运行返回/正确性，run real TMA |
| 消费者等待 TMA 完成约 890 clk，返回后数据正确 | clock64 计时，clock64 |
| TMA 消费侧的事务等待提供可见性，初始化向异步代理发布仍有对应排序要求 | SASS 静态检查、运行返回/正确性，run+SASS |
| MMA、commit、等待后读取 TMEM，三个种子各 8192/8192 | 运行返回/正确性，run · 完成往返 |
| 纯握手往返每 stage 约 487 clk/240ns，增加级数隐藏等待而不缩短单握手 | clock64 计时，clock64 · 完成往返 |
| synccheck 未能报告错相位的逻辑等待，地址错误可由 memcheck | 运行返回/正确性，sanitizer + run |
| 等待错误 parity 可一直不结束 | 负对照、运行返回/正确性，run negative-control (bounded spin) |

<a id="mbarrier-operands-and-participants"></a>

## mbarrier · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 远端 arrive 须将返回端写为丢弃，不能取本地 token | 编译可接受性，compile |
| 退出用 arrive_drop、带下划线，本地形式有返回 token | 编译可接受性，compile |
| 共享对象为八字节且须 8B 对齐 | 负对照、运行返回/正确性，run negative-control |
| 初始化 N 表示每代须满足 N 次到达，2–15 的随机检查直到末次才换代 | 随机输入/种子、运行返回/正确性，run random |
| 初始当前相位为 0，查询相位 P 返回该 P 是否已完成，随后交替 | 运行返回/正确性，run test_wait probe · 完成往返 |
| init(0) 在本例立即完成，随后再 arrive 会因下溢报错 | 负对照、运行返回/正确性，run negative-control (isolated launch) |
| 再次 init 抹去未完成的旧计数，回到新相位 0 | 运行返回/正确性，run |
| inval 废止对象后可在原地址重新初始化 | 运行返回/正确性，run |
| 单次普通到达减一，返回 token 可读操作前的 pending 数 | 运行返回/正确性，run + pending_count token |
| 一次显式 count=M 可抵 M 次到达 | 随机输入/种子、运行返回/正确性，run random |
| arrive 按线程计数，T 个线程各一次正好完成 init(T) | 运行返回/正确性，run |
| arrive_drop 本代贡献一个到达，从下一代起永久减一名参与者 | 随机输入/种子、运行返回/正确性，run random N |
| arrive.expect_tx 同时贡献一次到达并登记本代事务字节 | 随机输入/种子、运行返回/正确性，run random bytes |
| complete_tx 按交付字节计入，真实带 complete_tx::bytes 的 TMA 自动触发 | 运行返回/正确性，run |
| 相位翻转需要到达数和剩余事务字节两者同时归零 | 随机输入/种子、运行返回/正确性，run random |
| 多个 expect_tx 的字节量相加 | 运行返回/正确性，run |
| 交付不足或跨过预期字节的两个错误设置均不能完成 | 负对照、运行返回/正确性，run negative-control (dunder/dover, bounded spin) |
| TMA 的计量单位是字节，32×64×4 一块为 8192B，逐元素无错 | 随机输入/种子、运行返回/正确性，run real TMA random tensor |
| try_wait.parity(P) 在当前 parity 已异于 P 时成功，消费者每轮翻转跟踪位 | clock64 计时、随机输入/种子、运行返回/正确性，run random N + clock64 |
| try_wait 与 test_wait 判据相同，挂起行为不同 | 运行返回/正确性，run |
| 未就绪 try_wait 一次约 7772 clk 后返假，就绪时约 50 clk | clock64 计时，clock64 latency |
| test_wait 立即返回，重复调用会热轮询，有的单步未就绪计时仅 26 clk | clock64 计时，clock64 |
| ticks 从零扫至一百万仍约 7.7–7.9k clk，带参数形态生成三条 SASS | clock64 计时，clock64 |
| 旧 parity 的完成信号仅在下一次同 parity 回绕前有效 | 运行返回/正确性，run |
| S 级 ring 用两组 S 个 load/free barrier，空槽初始需预先 arrive | 随机输入/种子、host/CPU 参考、运行返回/正确性，run random+host ref |
| STAGES1–5 及两级深 K512–2048 均可正确，之前卡住源于软件相位跟踪 | 随机输入/种子、host/CPU 参考、运行返回/正确性，run multi-seed+host ref · [STAGES=1..5, STAGES=2] |
| 每槽分别维护 load/free 相位，用后翻位，persistent 跨 tile 继续累计 | 运行返回/正确性，run |
| 两级以上误用全局单相位会读未就绪槽，导致错误或卡住 | 负对照、运行返回/正确性，run negative-control |
| 普通共享写、arrive、wait、读的跨线程发布在多种种子通过 | 运行返回/正确性，run |
| follower 对映射过的 leader 地址作 cluster arrive，leader 用本地 wait | 随机输入/种子、运行返回/正确性，run random payload |
| 远端写随机负载后 arrive，leader 在本地 wait 后读回正确值 | 随机输入/种子、运行返回/正确性，run random payload |
| 整组会合用 cluster barrier，计数、事务字节及定向通知用 mbarrier | 运行返回/正确性，run |
| 本例 expect_tx 放在 TMA 发起前后均通过，两者都在消费者 wait 前 | 运行返回/正确性，run mode0/mode1 |
| 两个 8192B TMA 共用一个对象，登记 16384B 后两 tile 都正确 | 运行返回/正确性，run end-to-end |
| commit 在本线程先前 MMA 完成后贡献一个到达，配 init(1) | 随机输入/种子、运行返回/正确性，run random BF16 GEMM · 完成往返 |
| 一个 kernel 内可用独立对象分别记 TMA 字节和 MMA 完成 | 运行返回/正确性，run |
| 单 tile 加删 after_thread_sync 都通过，commit 本身跟踪完成 | 负对照、运行返回/正确性，run negative-control · 完成往返 |
| TMA、MMA、尾声完整链通过对照 | 运行返回/正确性，run |
| 单线程 clock64 中 init 约 46、arrive/expect_tx/complete_tx 各 24、未就绪 test_wait 26 clk | clock64 计时，clock64 amortized loop · [single-thread] |
| 登记事务字节的 arrive 与普通 arrive 在本计时等价 | clock64 计时，clock64 |
| 同一 barrier 的并发到达从 32 线程约 16 clk 到 1024 线程约 73 clk | clock64 计时，clock64 |
| 每对象占共享内存 8B，容量和驻留受 SMEM 配置约束 | 运行返回/正确性，run |
| opt-in 232448B 给容量推算 29056 个，实际 29040 个工作 | 运行返回/正确性，run |
| 至多 256 对象时 32 块/SM，4096 时 6 块，至少 16384 时此配置占用查询返回 0 | 运行返回/正确性，run · [N=4096] |
| 应 arrive 的一部分线程跳过时计数不归零 | 负对照、运行返回/正确性，run negative-control |
| 对象已 inval 后继续用属未定义，这次未崩溃 | 运行返回/正确性，run |

<a id="mbarrier-invalid-inputs"></a>

## mbarrier · 失败输入与运行边界

观测方法：负对照、运行返回/正确性，run negative-control。

| 结果 |
| --- |
| 未初始化时等待不换代，直接 arrive 报 launch 失败 |
| 并发超额到达会失败，顺序多次可以正常跨代 |
| 将非共享地址传入对象操作报非法访存 |

<a id="mbarrier-issue-rate"></a>

## mbarrier · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 远端与本地 arrive 的发射端约 24 clk，不含远端完成 | clock64 计时，clock64 |

<a id="mbarrier-independent-controls"></a>

## mbarrier.arrive.shared::cluster 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `mbarrier.arrive.shared::cluster` | 87.78 cycles 是扣除开销后的 phase-completion→waiter release，该远端 arrive 的发起、参与和地址独立。 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
