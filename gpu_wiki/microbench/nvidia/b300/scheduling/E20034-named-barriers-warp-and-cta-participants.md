# E20034 具名 barrier 和 warp/CTA 参与者

bar.arrive 在最多 256 个参与者时约 29 clk；256 人 bar.sync 的立即数或默认计数约 38 clk，寄存器 count 约 50 clk。16 个具名 ID 属于每 CTA，跨块等待需要另一种同步。

**到达与等待、部分参与、超时或死锁分别对应哪个窗口？**

<a id="named-barrier"></a>

## named barrier：按拼法选择计量窗口

CTA 屏障要核 barrier 编号、到达线程数和实际等待者，减少参与者会改变同步范围。

<a id="named-barrier-variants"></a>

## named barrier · 助记符、SASS 与时间窗

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `bar.arrive` | 实测 latency 29 cyc | 旁证 · clock64 · 不等待的 arrive 在至多 256 人的组约 29 clk |
| `bar.sync-subset` | 实测 speedup 58.9 x | 旁证 · clock64 · K200 时把重工作 warp 排除在同步组外，4.03M 降至 68K clk，约 58.9 倍 |
| `bar.sync` | 实测 latency 38 cyc，实测 id-space 16 count | 旁证 · clock64 · 256 人的立即数和默认方式约 38 clk，寄存器 count 约 50 clk · 旁证 · run random + deterministic neg-control · 16 个独立 ID 并用，1024 项交换零错 · compile · 立即 ID 合法范围 0–15，达到 16 即编译失败 |
| `bar.warp.sync` | 实测 sass-cost 0 instr | 旁证 · SASS · 编译器在所测已收敛路径消去 warp barrier，与跨线程内存依赖/真实重收敛分开 |
| `barrier.red.popc.u32` | 作者判读 semantics pass | 旁证 · run random 0/1 predicate · barrier.red 一起完成屏障与 popc/AND/OR，该例真值计数 120 |

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `bar.arrive` | 作者未给 | latency=29 cyc [cyc] |
| `bar.sync` | 作者未给 | latency=38 cyc [cyc] / id-space=16 count [count] |
| `bar.sync-subset` | 作者未给 | speedup=58.9 x [x] |
| `bar.warp.sync` | 作者未给 | sass-cost=0 instr [instr] |
| `barrier.red.popc.u32` | 作者未给 | 作者判读 semantics=pass [verdict] |

<a id="named-barrier-assembly-targets"></a>

## named barrier：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

需要谓词计数的 `bar.red.popc` 编成 `BAR.RED.POPC.DEFER_BLOCKING`，结果由 `B2R.RESULT` 取回。同样的后缀也见于普通 [BAR.SYNC 的到达与释放窗口](../models/E20107-control-flow-launch-and-synchronization.md#synchronization-cta-release)。

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `bar.red.popc.u32 r0, 0, p;`<br>exact form | rc=0 · 0030: ISETP.NE.U32.AND P0, PT, RZ, UR4, PT &#124; 0050: BAR.RED.POPC.DEFER_BLOCKING 0x0, P0 &#124; 0060: B2R.RESULT R5 | rc=0 · 0030: ISETP.NE.U32.AND P0, PT, RZ, UR4, PT &#124; 0050: BAR.RED.POPC.DEFER_BLOCKING 0x0, P0 &#124; 0060: B2R.RESULT R5 | rc=0 · 0030: ISETP.NE.U32.AND P0, PT, RZ, UR4, PT &#124; 0050: BAR.RED.POPC.DEFER_BLOCKING 0x0, P0 &#124; 0060: B2R.RESULT R5 |

<a id="named-barrier-machine-code"></a>

## named barrier · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| bar 与 barrier 的 CTA 同义写法及阻塞、到达、谓词归约形式可编译 | SASS 静态检查、编译可接受性，compile+SASS |
| sm_103/13.2 的同步、到达、计数归约分别映射 BAR.SYNC、BAR.ARV、BAR.RED.POPC | SASS 静态检查，SASS |
| ID 和 count 可从运行时寄存器提供 | SASS 静态检查，SASS |
| 12.9/13.2 的已测 BAR 族机器码一致 | SASS 静态检查，SASS cross-version |
| ID0 的全 CTA 默认同步与 __syncthreads 生成码及交换结果一致 | SASS 静态检查、运行返回/正确性，SASS+run |
| 命名 barrier 有 16 个 CTA 槽、无 token，mbarrier 用 64 位共享对象并跟踪事务字节 | SASS 静态检查，SASS |
| 立即 count=0 的 sync 被折叠为省略 count 的全 CTA 形态 | SASS 静态检查，SASS |
| 寄存器零计数的 sync 在本探针可立即释放，和立即数零的生成码不同 | SASS 静态检查、运行返回/正确性，SASS + run |

<a id="named-barrier-operands-and-participants"></a>

## named barrier · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| warp 同步拼写为 bar.warp.sync，barrier.warp.sync 被拒 | 编译可接受性，compile |
| 16 个独立 ID 并用，1024 项交换零错 | 随机输入/种子、负对照、运行返回/正确性，run random + deterministic neg-control |
| 同一 ID 可在释放后自动复位，三阶段交换通过 | 运行返回/正确性，run |
| count=64 只同步两个 warp，其他 warp 可跳过 | 运行返回/正确性，run + timeout |
| 要求的线程数大于实际到达时不能释放 | 负对照、运行返回/正确性，run negative-control + timeout |
| 要求数小于实际到达可提前换代，64 人用 32 计数的消费者 32 项全错 | 负对照、运行返回/正确性，run negative-control |
| 立即 33/48 被拒，寄存器 48 在运行时报错，count 须为整 warp | 编译可接受性、运行返回/正确性，compile + run |
| 128/64/64 人的三个不同 ID 可同时正确交换 | 随机输入/种子、运行返回/正确性，run random |
| 生产者 arrive 与消费者 sync 各 32 人，共同满足 64 的一次握手 | 随机输入/种子、负对照、运行返回/正确性，run random + deterministic neg-control |
| 生产/计算/写出三 warp 用八个命名 barrier 组成双缓冲，2048 项均正确 | 随机输入/种子、运行返回/正确性，run random |
| 相同转换的子组同步与全 CTA 同步输出都匹配参考 | 随机输入/种子、运行返回/正确性，run random |
| K200 时把重工作 warp 排除在同步组外，4.03M 降至 68K clk，约 58.9 倍 | clock64 计时，clock64 · [K=200] |
| 32/64/128/256/512/1024 个参与者分别为 36/38/42/50/66/98 clk/op | clock64 计时，clock64 amortized |
| 256 人的立即数和默认方式约 38 clk，寄存器 count 约 50 clk | clock64 计时，clock64 |
| 运行时超界 ID 的实测按低四位别名，20/36 都落到槽 4 | 编译可接受性、运行返回/正确性，compile + run |
| 部分 warp 到达属于未定义用法，synccheck 报分歧，即使本次未卡 | 运行返回/正确性，run + sanitizer · [32-lane] |
| 仅有生产 warp 做 arrive 然后退出、没有等待者时，核可结束。加入稍后在同一 ID 上 sync 的消费 warp 后，测试超时；握手须让生产 warp 保持存活直至到齐。 | 运行返回/正确性，run + timeout |
| 同时工作的子组共享同一个 ID 导致 64/64 错，工具未报告 | 负对照、运行返回/正确性，run negative-control + sanitizer |
| barrier.red 一起完成屏障与 popc/AND/OR，该例真值计数 120 | 随机输入/种子、运行返回/正确性，run random 0/1 predicate |
| 本例零计数同步后，同 ID 的全 CTA 同步可正常工作 | 运行返回/正确性，run |

<a id="named-barrier-dependency-latency"></a>

## named barrier · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 编译器在所测已收敛路径消去 warp barrier，与跨线程内存依赖/真实重收敛分开 | SASS 静态检查，SASS |
| arrive 可继续执行，sync 会等待，对照中只有后者卡住 | 运行返回/正确性，run + timeout |
| 去掉空槽反压后发生跨代等待，生产失去限速 | 负对照、运行返回/正确性，run negative-control |
| 不等待的 arrive 在至多 256 人的组约 29 clk | clock64 计时，clock64 · [256 threads] |
| 子集同步既减去等待无关 warp 的耗时，也可降低参与计数相关的固定成本 | clock64 计时，clock64 |

<a id="named-barrier-invalid-inputs"></a>

## named barrier · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 立即 ID 合法范围 0–15，达到 16 即编译失败 | 编译可接受性，compile |
| arrive 的 count=0 即使是立即数也触发运行时非法指令 | 运行返回/正确性，run |

<a id="named-barrier-independent-controls"></a>

## barrier.red.popc.u32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `barrier.red.popc.u32` | 外部的 BAR.SYNC arrival/释放时窗，与本地 BAR.RED.POPC + B2R.RESULT 的参与规约和结果消费不同。 |

<a id="participants"></a>

## 参与者范围与各类屏障成本

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| named barrier | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| named barrier | 按命名 ID、参与线程数、阻塞/只到达与生产消费角色计量。 [sm_103a, CUDA 13.2, ptxas 13.2.51, compute_103a]，[13.2, 13.2, 16, 0.] |
| named barrier | 退出生产者影响到达计数属于外在行为推断，内部计数机制未直接观测。 |
| named barrier | 每 CTA 的 16 个命名 barrier 没覆盖跨 CTA 的 DSMEM 同步。 [16] |
| named barrier | 周期来自 clock64 的摊销，未采命名屏障专用 NCU 计数。 |
| named barrier | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |
| sched5 gpu log. schema | GPU5 门禁，计算进程为零、util=0%、占用显存小于 1024 MiB，前后均检查。 |
| sched issue. schema | GPU2 独占，grid=1，nrep=64000，nunit=400，contained=false 表示下界。 |

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| 网格 CTA 数、1…2368 的 13 个测点 | [cooperative/手写两种周期与比值](E20054-grid-barrier-timing-and-convergence.md#grid-barrier-crossing) | cyc/barrier、手写/合作的无量纲周期比。 |
| `sync_cost.named_barrier.round_trip_cyc.scaling.curve` | 0→36，1→38，2→98 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 同步成本 / cluster barrier / round trip cyc | 356.46 cyc/barrier 实测 / round_trip_cyc | 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |
| 同步成本 / cluster barrier / semantics acquire only | true 实测 / semantics_acquire_only | 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |
| 同步成本 / cross kernel / dispatch rate cta per us | 1956 CTA/us proxy / dispatch_rate_cta_per_us | 设备 globaltimer 记录 CTA 时段，该组还用 host event 对照端到端时间。 不同字段可能是测得、两点模型或不可直接归因的代理。 |
| 同步成本 / cross kernel / round trip cyc | 4562 cyc 实测 / round_trip_cyc | 设备 globaltimer 记录 CTA 时段，该组还用 host event 对照端到端时间。 不同字段可能是测得、两点模型或不可直接归因的代理。 |
| 同步成本 / cross kernel / round trip with host sync cyc | 19845 cyc 实测 / round_trip_with_host_sync_cyc | 设备 globaltimer 记录 CTA 时段，该组还用 host event 对照端到端时间。 不同字段可能是测得、两点模型或不可直接归因的代理。 |
| 同步成本 / cta barrier / round trip cyc | 38 实测 / round_trip_cyc | 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |
| 同步成本 / grid barrier / floor round trip cyc | 3309 cyc 实测 / floor_round_trip_cyc | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 同步成本 / grid barrier / handwritten vs cooperative x | null 无单标量，未确定 / 源投影没有单一数值 | 设备 globaltimer 记录 CTA 时段，该组还用 host event 对照端到端时间。 不同字段可能是测得、两点模型或不可直接归因的代理。 |
| 同步成本 / grid barrier / round trip cyc | null cyc 无单标量，未确定 / 源投影没有单一数值 | 设备 globaltimer 记录 CTA 时段，该组还用 host event 对照端到端时间。 不同字段可能是测得、两点模型或不可直接归因的代理。 |
| 同步成本 / grid barrier / round trip cyc handwritten | null cyc 无单标量，未确定 / 源投影没有单一数值 | 设备 globaltimer 记录 CTA 时段，该组还用 host event 对照端到端时间。 不同字段可能是测得、两点模型或不可直接归因的代理。 |
| 同步成本 / mapa / 发起占用（cyc） | 13.0 cyc/op 实测 / 发起者占用周期 | 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |
| 同步成本 / named barrier / arrive only cyc | 29 实测 / arrive_only_cyc | 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |
| 同步成本 / named barrier / id space | 16 实测 / id_space | 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |
| 同步成本 / named barrier / round trip cyc | 38 cyc 实测 / round_trip_cyc | 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |
| 同步成本 / named barrier / subset speedup x | 58.9 实测 / subset_speedup_x | 按线程与 CTA 的参与范围分别解释发射、完成和屏障 ID 容量。 |

适用范围：B300 微测 / sm_103 系列，实验机/编译版本只取该键明示内容。

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [mbarrier 到达、事务与 parity](E20036-mbarrier-arrival-transaction-and-parity.md#participants-and-bytes) · [波次和尾部 CTA](E20016-grid-waves-and-tail-occupancy.md#grid-sched-rates) · [调度器放置与混合负载](E20015-warp-placement-and-contended-scheduler-issue.md#sched-remaining-rates) · [内存栅栏、作用域与代理可见性](E20035-memory-fence-scope-and-proxy-visibility.md#scope-and-order)
