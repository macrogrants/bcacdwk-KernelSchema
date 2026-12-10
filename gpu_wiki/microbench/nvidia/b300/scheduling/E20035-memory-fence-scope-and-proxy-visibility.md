# E20035 内存栅栏、作用域与代理可见性

单 warp、无争用的 clock64 斜率中，fence.proxy.async.global 为 4 clk，CTA 强序/acq_rel 为 8/9 clk，普通 proxy 为 145 clk，GPU/cluster acq_rel 为 265/266 clk。计时按作用域、代理和待排序工作匹配。

**CTA、GPU、SYS 与 async proxy 的 fence 应怎样测？**

<a id="scope-and-order"></a>

## rates 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 速率 / misc rulings / fence proxy async cyc | 145 cyc 实测 | — |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| fence | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| fence | 按线程范围、代理和发布方向对齐 PTX、SASS、完成机制与计时。 [sm_103a, CUDA 13.2, compute_103a]，[10.3, 148 SM, 233472 B, 13.2] |
| fence | 常规 mbarrier 事务完成路径未复现漏 fence 导致的错误，硬件时序与编译器自动插 fence 是限定条件。 |
| fence | 应单列泛型写向异步存储发布、描述符修改、relaxed cluster arrive 三类位置的正式排序需求。 |
| fence | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| fence cost / fence acq rel gpu | 265 实测 | — |
| fence cost / fence proxy async | 145 clk 实测 | [gpu 265] |
| fence cost / fence proxy async global | 4.0 clk 实测 | — |
| fence cost / fence sc cta | 8.0 实测 | — |
| fence cost / fence sc sys | 15835 实测 | — |
| fence cost / proxy fence necessity | "redundant" 实测 | — |
| fence cost / tcgen05 fence necessity | "not-required" 实测 | [B300] |
| SM / fence proxy / alias cycles | 2515 实测 | — |
| SM / fence proxy / async cycles | 168 实测 | — |
| SM / fence proxy / tcgen05 fence cycles | 21 实测 | — |

<a id="fence-sc-cta"></a>

## 单 warp 无争用的 fence 斜率

同一个无争用、单 warp 的 clock64 背靠背斜率窗另测得 fence.proxy.async.global 为 4 clk、fence.acq_rel.gpu 为 265 clk；地址空间、作用域和排序语义均须匹配。

| PTX 变体 / 探针记录的 SASS | 被计量的工作 | 实测（单位） |
| --- | --- | --- |
| `fence.sc.cta` | CTA scope，单 warp、无竞争 | 8 clk |

<a id="fence-variants"></a>

## fence · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `fence.acq_rel.gpu` | 作者未给 | latency=265 clk [clk] |
| `fence.mbarrier_init.release.cluster` | 作者未给 | 作者判读 sass=no-barrier [verdict] |
| `fence.proxy.async` | 作者未给 | latency=145 clk [clk] / 作者判读 necessity=redundant [verdict] |
| `fence.proxy.async.global` | 作者未给 | latency=4 clk [clk] |
| `fence.sc.sys` | 作者未给 | 作者判读 latency=3976-15835 [clk] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `fence.acq_rel.gpu` | 实测 latency 265 clk | 旁证 · PERF slope clock64 · 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 · PERF · 所测 CTA 域约 8–9 clk，GPU/cluster 域约 265，普通 proxy 因所需错误/缓存操作少而居中 |
| `fence.mbarrier_init.release.cluster` | 作者判读 sass no-barrier | 旁证 · SASS+run · mbarrier_init.release.cluster 在此只约束编译排序，CTA 的真实线程会合需 BAR.SYNC |
| `fence.proxy.async.global` | 实测 latency 4 clk | 旁证 · PERF slope clock64 · 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 |
| `fence.proxy.async` | 实测 latency 145 clk，作者判读 necessity redundant | 旁证 · PERF slope clock64 · 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 · 旁证 · run+SASS · 完成等待保留时，移去消费者侧 proxy fence 的多种设置均未见陈旧读 |
| `fence.sc.cta` | 实测 latency 8 clk | 旁证 · PERF slope clock64 · 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 |
| `fence.sc.sys` | 作者判读 latency 3976-15835 clk | 旁证 · PERF · 系统强序随竞争档次由 3976、7925、15811 至 15835 clk |

<a id="fence"></a>

## fence：按拼法选择计量窗口

先选作用域与内存序，再核被等待的前序工作。 背靠背 fence 和含写入的完成窗回答不同问题。

<a id="fence-assembly-targets"></a>

## fence：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `fence.mbarrier_init.release.cluster;`<br>exact form | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 |
| `fence.sc.sys;`<br>exact form | rc=0 · 0010: MEMBAR.SC.SYS &#124; 0020: ERRBAR &#124; 0030: CGAERRBAR &#124; 0040: CCTL.IVALL | rc=0 · 0010: MEMBAR.SC.SYS &#124; 0020: ERRBAR &#124; 0030: CGAERRBAR &#124; 0040: CCTL.IVALL | rc=0 · 0010: MEMBAR.SC.SYS &#124; 0020: ERRBAR &#124; 0030: CGAERRBAR &#124; 0040: CCTL.IVALL |

<a id="fence-operands-and-participants"></a>

## fence · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 四种顺序与四种作用域共 16 组合均可用，须写作用域，普通 fence 不接受 state space | 编译可接受性，compile |
| membar 可写 cta/gl/sys，cluster 用 fence | 编译可接受性，compile |
| 双向 proxy fence 的 async 变体用地址空间，不能附普通 acquire/release | 编译可接受性，compile |
| membar.proxy 只支持 alias，async 需写 fence.proxy.async | 编译可接受性，compile |
| mbarrier 初始化发布只有 release.cluster 的写法通过 | 编译可接受性，compile |
| tensormap→generic 的 release 可选四个范围，acquire 需给地址及大小 | 编译可接受性，compile |
| 所列 shared 与 async::generic 的 sync_restrict 变体通过编译 | 编译可接受性，compile |
| 单 CTA 的五种初始化同步方法在六种种子上都通过，外推须保留作用域 | 运行返回/正确性，run bounded-spin · [single-CTA] |
| 2 万轮跨 CTA 消息测试均未见 stale，反转标志/数据的负对照出现陈旧读，跨域发布仍需遵守合同 | 负对照、运行返回/正确性，run negative-control |
| 生产 TMA warp 与 MMA warp 经 mbarrier 握手 | 运行返回/正确性，run |
| 单 warp 无争用斜率，global proxy 4 clk、CTA 强序 8、CTA acq_rel 9、普通 proxy 145、GPU/cluster acq_rel 265/266 | clock64 计时、计量斜率，PERF slope clock64 · [single warp, cta=8.2, cta=9.0] |
| 所测 CTA 域约 8–9 clk，GPU/cluster 域约 265，普通 proxy 因所需错误/缓存操作少而居中 | PERF |
| 34.1 clk/轮基线，加普通 proxy 为 162.8，CTA shared 为 59.6，global view 为 34.9 | PERF throughput · [cta=59.6] |
| 148 SM 的竞争探针由约 735 clk 增至 16 CTA/SM 下 1240–1265 clk | PERF · [SM=148, 1 CTA] |
| 系统强序随竞争档次由 3976、7925、15811 至 15835 clk | PERF |

<a id="fence-machine-code"></a>

## fence · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| CTA 范围采用 CTA MEMBAR，GPU 与所试 cluster 路径采用 GPU MEMBAR 并带错误处理和缓存操作 | SASS 静态检查，SASS |
| GPU acquire 只失效缓存，release 排空写入，acq_rel 组合两者 | SASS 静态检查，SASS |
| global proxy 只需异步全局 view 指令，shared CTA/cluster 各加 CTA/GPU 范围 MEMBAR | SASS 静态检查，SASS |
| ASYNC.S/G 区分共享与全局异步视图，普通线程 fence 没有这条指令 | SASS 静态检查，SASS |
| alias fence 经 GPU/SYS 两级强序及失效，tensormap 的 GPU release 排空写入 | SASS 静态检查，SASS |
| 所列 GPU/SYS/cluster 通用强序/发布路径伴随错误屏障，acquire 单独路径另见 | SASS 静态检查，SASS |
| membar.cta/gl/sys 的受测编码与相应 fence.sc 完全相同 | SASS 静态检查，SASS |
| 连续五次 async proxy fence 未被合并，五次对应十条 SASS | SASS 静态检查，SASS |
| 改变 -O0 至 -O3，受测 fence 的指令数量相同 | SASS 静态检查，SASS |
| 单 CTA 先同步再用 async store 时，加删显式 fence 均通过，内存模型的 generic→async 发布仍须遵守 | SASS 静态检查、运行返回/正确性，run+SASS · [single CTA, single-CTA] |
| mbarrier_init.release.cluster 在此只约束编译排序，CTA 的真实线程会合需 BAR.SYNC | SASS 静态检查、运行返回/正确性，SASS+run |
| cluster release arrive 已包含发布 fence 与信号，relaxed 只有信号，wait 再失效缓存 | SASS 静态检查，SASS |
| 若使用 relaxed arrive，需另行提供跨 CTA 所需发布顺序 | SASS 静态检查、运行返回/正确性，SASS+run |
| cluster 上下文里的初始化 fence 也未发独立 fence，约束 init 在 relaxed arrive 之前 | SASS 静态检查，SASS |
| 该深流水没有逐 stage proxy fence | SASS 静态检查，SASS |
| 以 L2 为目标的 tensor 预取未生成 SMEM 可见性 fence | SASS 静态检查，SASS |
| 两个 TMEM load 间加 tcgen05.fence 的代码与原样相同，proxy.async 加的是独立共享视图路径 | SASS 静态检查、运行返回/正确性，SASS+run |
| MMA 写 TMEM 后读的顺序由 TCGEN 的提交、排序、scoreboard 负责 | SASS 静态检查、运行返回/正确性，SASS+run |
| shared::cta 的 sync_restrict 可把 cluster release 降成 CTA MEMBAR 加 ASYNC.S，三种种子的 DSMEM 检查通过 | SASS 静态检查、运行返回/正确性，SASS+run |
| 跨 CTA 错用 CTA fence 本机 2 万轮无陈旧读，其编码作用域不足以给出跨 CTA 保证 | SASS 静态检查、运行返回/正确性，run+SASS |
| 描述符缓存失效使用 tensormap::generic acquire，数据用的 async proxy fence 无法替代 | SASS 静态检查，SASS |

<a id="fence-dependency-latency"></a>

## fence · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| TMA 到 SMEM 后经事务完成、parity 等待及显式 fence 的泛型读零错 | 随机输入/种子、运行返回/正确性，run random BF16 |
| 完成等待保留时，移去消费者侧 proxy fence 的多种设置均未见陈旧读 | SASS 静态检查、运行返回/正确性，run+SASS · 完成往返 |
| 去掉 mbarrier 等待后出现约 3.3–4.3 万个错误，多数来自预置哨兵 | 负对照、运行返回/正确性，run negative-control |
| 未显式请求时编译器在生产侧插入一个 ASYNC.S，消费者等待后无 fence 仍正确 | SASS 静态检查、运行返回/正确性，SASS+run |
| 该读方向消费者侧省去 fence 的观测，成立于有事务完成等待和生产发布的路径 | SASS 静态检查、运行返回/正确性，SASS+run |
| 真实 TMA→MMA 序列约 18 次载入共用初始化区一次 ASYNC.S，消费靠事务完成等待 | SASS 静态检查、运行返回/正确性，run+SASS |
| 两 CTA multicast TMA 各自 group1 MMA，三种额外 fence 设置均 8192/8192 正确，有每 CTA 的事务等待 | 运行返回/正确性，run · [2-CTA] |

<a id="fence-issue-rate"></a>

## fence · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| GPU 范围排空可阻塞后续发射，单纯 global view 在该循环里几乎被掩盖 | PERF |

<a id="fence-independent-controls"></a>

## fence.mbarrier_init.release.cluster 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `fence.mbarrier_init.release.cluster` | 空标本完整反汇编 0x0 LDC、0x10 NOP、0x20 EXIT，没有待初始化/消费者，无法把 NOP 时长指定给 release.cluster。 |
| `fence.sc.sys` | MEMBAR.ALL.CTA 的资源间隔和 drain 实验与 MEMBAR.SC.SYS/ERRBAR/CGAERRBAR 的 scope 与强度各异。 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
