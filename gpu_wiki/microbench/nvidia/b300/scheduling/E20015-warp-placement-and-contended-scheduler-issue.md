# E20015 调度器放置与混合负载

固定被测 warp 的操作、累加器与掩码，按另一组 warp 是否落在同一 SMSP 比较。solo 和共跑各记每条 victim 指令的周期，再将共跑/单跑的倍率除以中性对照倍率，同时报告两个窗口的重叠分数。

**同一 SMSP 与分离 SMSP 的施压者如何改变 victim 的发射？**

<a id="accumulator-targets"></a>

## 同一 issuer 写一个或四个累加器目标

B300，M128N128K32、f8f6f4、fresh-write（丢弃旧 D），固定单 issuer 连发 R=8。计时排除 commit 和 wait。八条发起的整窗同一目标为 732.9 cyc，轮换四目标为 738.7 cyc。独立目标需要更多 TMEM 列，这一窗没有加速。拆分 issuer 的其他对照涉及独立的发起资源；改变目标地址与增加发起者是两个试验变量。读旧 D 的累加链需要自己的对照。

<a id="neighbor-warps"></a>

## 连续邻 warp 的数目与固定 warp 的发射密度

8 月 9 日的 B300 样本将 MMA issuer 放在调度器 0，连续从 warp1 起放 1/2/3/4/5 个 FP32 worker。相对 issuer 单跑的减速倍数依次为 **1.02/1.02/1.02/6.06/1.81**。第 4 个 worker（warp4）映回调度器 0，第 5 个映到 1。增加总数同时改变了调度器分布，不能据此给每个 warp 指定一个固定惩罚。

8 月 11 日另固定 issuer0 和 warp4，改 worker 的发射密度。FFMA ILP32（1.13 cyc/instr）使 MMA 慢 6.79×，ld.shared.v4（1.99）为 1.03×，IMAD ILP32（2.10）为 1.01×；FFMA ILP1（4.09）及 MUFU 链（42.15）都为 1.00×。1.13 与 1.99 来自两条不同的 worker 指令。对同一 FFMA，已给点是 ILP32 的 1.13 与 ILP1 的 4.09；在两者之间的转折位置仍需其它固定放置的测点。连续邻居那五点的固定 worker 集合、等发射密度因果对照仍缺。三同槽样本中 7980.22 cyc/MMA 的计时段没有包住全部工作，124.29× 只给下界。

<a id="placed-warp-observations"></a>

## 固定指令主体，warp 集中到一个 SMSP 时能看到什么？

CycleScope 的 `sched_basic` 在每 CTA 32 warp、64 轮的同一 stall-4 NOP 循环中改变活跃 warp 掩码。在按 warp 编号模 4 放置的假设下，`0x11111111` 选中的 8 个 warp 都落到一个 SMSP。作者在 B300 上给出循环计数指令 VIADD **后一个 PC** 的 `not_selected` 为 **128.0**。该值是每次执行这个 PC 的归一化采样，度量 warp 已可发射而未被选中；不能读作 VIADD 依赖延迟。相同协议还检查了只在循环计数处、只在第 15 个填充 NOP 处、两处或每条填充 NOP 带 yield 提示的变体。其余掩码的主要读数来自 H100，未给这些格子的 B300 逐 PC 原表。[CycleScope 的 MIT 掩码与提示实验](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/tools/microbench/sched_basic/protocol.json)

在独立的 `warp_issue` 组，H100 与 B300 各采两遍。作者明确标为两卡相同的单 warp 码热窗（launch 2）如下，分母是执行的目标指令数。

| 直线段 | cyc/指令 |
| --- | ---: |
| 64 条 VIADD | 2.02 |
| 64 条 LOP3 | 2.03 |
| 32 对 VIADD、LOP3 交替 | 1.05 |
| 32 对 VIADD、IMAD 交替 | 2.02 |

同一 SMSP 两个 warp 执行 2-cycle 类指令时，作者还见到顺次 **130 + 130 cyc**，或先持有者 **129 cyc**、等待者 **255 cyc** 的逐 warp 窗。用掩码和相同代码可检验放置效应。要在原 MMA issuer 0、worker 4 的相同 FFMA 主体上确定发射密度转折，仍需要在所知 ILP32、ILP1 之间逐档改变依赖/独立链数，同次记录 MMA、worker 工作量和重叠；本组的整数直线段没有这个 issuer。以上为作者公布的硬件观察，逐 warp 底表未随协议发布。[CycleScope 的 MIT 单/双 warp 测窗](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/tools/microbench/warp_issue/protocol-v3.json) · [原 issuer 0、worker 4 的两个 FFMA 点](#neighbor-warps)

<a id="mixed-operation-controls"></a>

## 改变 LOP3 的 warp 放置后，FFMA 的原始倍率和中性对照各是多少？

B300 GPU1，两个操作每 warp 各用 8 路独立累加、各 32 个活动 lane。掩码按 CTA 中的 **warp** 编号。下表列 A 单跑/共跑的周期每目标 warp 指令、A 自己的原始倍率、中性共跑倍率和两者的商。重叠分数另列，两个操作各自结束计时。

| A / B | threads；A / B warp mask | A 的 solo / 共跑周期 | 原始倍率 / 中性倍率 / 商 | 窗口重叠 |
| --- | --- | --- | --- | --- |
| FFMA / LOP3 | 128；0x1 / 0xe | 2.8755 / 2.8755 | 1.000 / 1.000 / 1.000 | 1.000 |
| FFMA / LOP3 | 512；0x1 / 0x1110 | 2.8761 / 3.3757 | 1.174 / 1.135 / 1.034 | 0.903 |
| FFMA / LOP3 | 256；0xf / 0xf0 | 2.8757 / 3.3180 | 1.154 / 1.049 / 1.100 | 0.900 |
| IMAD / LOP3 | 256；0xf / 0xf0 | 3.2508 / 3.7506 | 1.154 / 1.006 / 1.147 | 1.000 |
| FFMA / HFMA2 | 256；0xf / 0xf0 | 2.8757 / 3.0005 | 1.043 / 1.049 / 0.995 | 0.787 |

第一行的三个 LOP3 warp 放在其他三个调度器。第二行改放 warp 4、8、12，与 warp 0 同调度器。两行 FFMA 都完成 98304 条目标指令，用时 282672 和 331843 cyc。第二行 LOP3 的自己计时为 367658 cyc；A 的窗口不等于 B 的整窗。末三行 A 与 B 各用四个 warp，每个调度器有一对，均按对应操作的单跑基准归一。

<a id="predication-and-divergence"></a>

## predication_divergence：按下标读曲线

单位、来源与测量轴：未注明单位，下标为返回顺序，物理轴未列 · 未确定。

| 曲线 | 返回下标 → 原值 |
| --- | --- |
| `predication_divergence.FFMA` | 0→11.129，1→3.413，2→2.586，3→1.008，10→1.803，11→0.387 |
| `predication_divergence.HFMA2` | 0→7.757，1→3.012，2→2.188，3→0.886，10→1.644，11→0.361 |
| `predication_divergence.IMAD` | 0→9.845，1→3.16，2→2.306，3→0.908，10→1.662，11→0.366 |
| `predication_divergence.MUFU_RCP` | 0→3.764，1→3.764，2→1.414，3→0.602，10→1.129，11→0.27 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| 探针覆盖边界 | U 族主测在 GPU1，作者报告 985 格，其中 69 个因指令折叠或资源门禁受阻。 |
| 探针覆盖边界 | 单 CTA 单 SM 的 clock64，使用链长 4–32 的斜率避免算入循环开销，FFMA 依赖斜率 4.161 cyc。 |
| 探针覆盖边界 | 观察到 fp32 可走双 FMA 管线，IMAD 约 63–64、两源 ALU 126.5 op/cyc/SM，管线归属有单独 NCU 证据。 |
| 探针覆盖边界 | FP64 的 4 warp 叠同一或分四个 scheduler 都是 1.684 op/cyc/SM，EX2 和其它 MUFU 需区别。 |
| 探针覆盖边界 | 22 对在不同 scheduler 的样本均 1.000 倍。 同 scheduler 时 FFMA+FFMA 1.65 倍、MUFU+MUFU 1.98 倍。 |
| 探针覆盖边界 | 四 warp 从全 lane 到 32 路发散，FFMA 的单位代价 114.89 倍，MUFU.RCP 为 55.86 倍。 |
| 探针覆盖边界 | 旧 INT-ALU 79.5 被此处 IMAD 上限 63.25 及管线归属否定，旧 FP32 118 与自计时 113.8 需区分时钟。 |
| 探针覆盖边界 | 69 项包括 RCP 链代数消除、高 ILP 负载 CSE 和寄存器超额，不能把空循环的时间当延迟。 |
| 探针覆盖边界 | U 的设备占用记录仅作为测量环境。 |
| 探针覆盖边界 | 第三阶段提出异步资源占用等问题，这部分处于测量前的设计状态。 |

<a id="collector-working-set"></a>

## collector_ws 参数与口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| collector ws / throughput benefit | "none" 实测 | — |

<a id="scheduler-sharing"></a>

## 调度器共享与同槽竞争参数

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.warp_scheduler` | ready warp 能否 issue 还取决于依赖、执行管线和 barrier 等。 stall/yield、读写 barrier index、wait mask、reuse 是来源的编码分类，具体位域和代际须另核。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| warp scheduler | ready warp 能否 issue 还取决于依赖、执行管线和 barrier 等。 stall/yield、读写 barrier index、wait mask、reuse 是来源的编码分类，具体位域和代际须另核。 |

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `scheduler_sharing.dose_curve.curve` | 0→1.0，1→6.79，2→11.36，3→124.29 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |

条件与窗口：[nrep=64000, GPU2]

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| scheduler sharing / dose curve | ×(mma 退化倍数) 无单标量，实测 |
| scheduler sharing / free pileup on other schedulers | true 实测 |
| scheduler sharing / issue rate threshold | 无单标量，实测 |
| scheduler sharing / mechanism | "only_warps_on_issuer_own_scheduler_matter" 实测 |
| scheduler sharing / penalty per colocated warp x | 6.79 ×(cyc/mma 相对 64.21 的倍数) 实测 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / warp scheduler / dual issue | false 实测 | — |
| SM / subpartition / warp scheduler / elect sync cost | "≈free" 实测 | — |
| SM / subpartition / warp scheduler / encoding / read / write barrier index | "记分牌屏障号" 据规格推导 | — |
| SM / subpartition / warp scheduler / encoding / reuse | "操作数复用缓存标志（配合 rf_cache）" 据规格推导 | — |
| SM / subpartition / warp scheduler / encoding / stall count | "固定停顿周期数" 据规格推导 | — |
| SM / subpartition / warp scheduler / encoding / wait barrier mask | "等待哪些屏障" 据规格推导 | — |
| SM / subpartition / warp scheduler / encoding / yield | "让出发射槽标志" 据规格推导 | — |
| SM / subpartition / warp scheduler / issue width per cycle | 1 实测 | — |
| SM / subpartition / warp scheduler / max warps per scheduler | 16 据规格推导 | — |
| SM / subpartition / warp scheduler / predicate extra latency cycles | 2 实测 | — |
| SM / subpartition / warp scheduler / schedulers per sm | 4 据规格推导 | — |
| SM / subpartition / warp scheduler / scheduling control / default dependency mechanism | "scoreboard" 实测 | — |
| SM / subpartition / warp scheduler / scheduling control / depbar only for async | true 实测 | — |
| SM / subpartition / warp scheduler / scheduling control / stall count yield exact bits | 无单标量，缺实测 | [CUDA 13.2] |

<a id="coexistence-sweep"></a>

## coexistence：按下标读曲线

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| 连续邻 warp 数（从 warp1 起） | 1→1.02、2→1.02、3→1.02、4→6.06、5→1.81 | 相对单跑的 MMA 减速倍数，见[两次不同的放置试验](#neighbor-warps)。 |

<a id="coexistence-rates"></a>

## coexistence rates

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| coexistence / smem read ceiling Bpcyc per sm | 126.5 B/cyc/SM 实测 | — |
| coexistence / victim slows mma / root cause is scheduler sharing | true 实测 | — |

<a id="issue-cost-sweep"></a>

## issue_cost：按下标读曲线

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `issue_cost.mbar_arrive.default.issue_occupancy_cyc.scaling.curve` | 0→16，1→73 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| `issue_cost.mma.default.back_to_back_cyc.curve` | 0→45.8，1→45.5，2→100.3，3→62.9，4→64.0，5→64.2，6→130.5 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · M128N128K32、f8f6f4，fresh-write，计时区不含 commit/wait。 该探针把发起速率与执行/完成分开。 实验机标签 L20D/CC10.3，未锁频，NREP500/1500。 |
| `issue_cost.mma.default.issue_occupancy_cyc.curve` | 0→59.0，1→49.25 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| `issue_cost.mma.default.issuer_split_speedup.curve` | 0→1.0，1→1.47，2→1.6 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · M128N128K32、f8f6f4，fresh-write，计时区不含 commit/wait。 该探针把发起速率与执行/完成分开。 实验机标签 L20D/CC10.3，未锁频，NREP500/1500。 |
| `issue_cost.mma.default.resource_occupancy_smem_rd_cyc.curve` | 0→85.0，1→72.5 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| `issue_cost.mma.issue_occupancy_by_n.curve` | 0→44.0，1→44.0，2→43.63，3→119.0 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 按形状重复观察发射/管线占用，曲线的轴值应取真实参数字段，仅有数组位置时不推断实际尺寸。 |
| `issue_cost.mma.pipe_occupancy_by_n.curve` | 0→44.17，1→51.52，2→64.17，3→128.16 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 按形状重复观察发射/管线占用，曲线的轴值应取真实参数字段，仅有数组位置时不推断实际尺寸。 |
| `issue_cost.mma.tensor_efficiency_by_shape.curve` | 0→36.2，1→62.2，2→99.9，3→100.0 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 按形状重复观察发射/管线占用，曲线的轴值应取真实参数字段，仅有数组位置时不推断实际尺寸。 |
| `issue_cost.smem_cp.default.resource_occupancy_cyc.curve` | 0→85.0，1→73.0，2→77.31 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| `issue_cost.smem_ld.default.issuer_scope.curve.items` | 0→1.0，1→1.88，2→2.78 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| `issue_cost.smem_st.default.issuer_scope.curve.items` | 0→1.0，1→1.95，2→2.4 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| `issue_cost.tma_load.default.issue_occupancy_cyc.curve` | 1→71.25，2→52.0 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| `issue_cost.tma_load.default.issuer_scope.curve.items` | 0→1.0，1→1.97，2→2.29 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 2D TMA 搬运 64×32 BF16（4096B），burst 各次目标槽不重叠，发射与完成分窗计量。 |
| `issue_cost.tmem_ld.default.issue_occupancy_cyc.curve` | 0→8.0，1→11.0，2→23.0，3→71.0 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| `issue_cost.tmem_st.default.issuer_scope.curve.items` | 0→1.0，1→2.0，2→4.47 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| `issue_cost.tmem_st.default.write_to_read_turnaround_cyc.curve` | 0→60.0，1→60.0 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 / 仅给返回顺序，物理轴按下列条件解释 · 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |

<a id="issue-cost-rates"></a>

## issue cost rates

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 发起开销 / bulk load / 默认条件 / 完成时延（cyc） | 此字段的目标量未测得，原记录另给 3966 GB/s 占位，据规格推导 / 占位，原数的计量维度不支持字段所指物理量 | 线性 bulk 的 burst 斜率/截距与冷完成区分，各字段按单项 provenance 解释。 3966 的原量是 GB/s，该数不能作冷完成周期。 |
| 发起开销 / bulk load / 默认条件 / fixed overhead cyc | 319.8 cyc 实测 / fixed_overhead_cyc | 线性 bulk 的 burst 斜率/截距与冷完成区分，各字段按单项 provenance 解释。 |
| 发起开销 / bulk load / 默认条件 / 发起占用（cyc） | 65.5 cyc 实测 / 发起者占用周期 | 线性 bulk 的 burst 斜率/截距与冷完成区分，各字段按单项 provenance 解释。 |
| 发起开销 / bulk load / issuer scope | "per_warp" 实测 / 发起线程/warp 的语义范围 | 线性 bulk 的 burst 斜率/截距与冷完成区分，各字段按单项 provenance 解释。 |
| 发起开销 / commit / 默认条件 / 完成时延（cyc） | 160 cyc 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / commit / 默认条件 / 发起占用（cyc） | 44 cyc 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / commit / issuer scope | "elected_lane" 实测 / 发起线程/warp 的语义范围 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / cp async / 默认条件 / completion vs occupancy | 46.6 ×(完成延迟 ÷ 资源占用时长) 实测 / 异步完成或其比值/代理，须看字段与单位 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / cp async / 默认条件 / 发起占用（cyc） | 7.75 cyc/instr 实测 / 发起者占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / cp async / 默认条件 / resource occupancy cyc | 10.94 cyc/instr 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / cp async / 默认条件 / resource occupancy cyc / curve[0] | 10.94 未确定 / 来源数组中的投影 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / cp async / issuer scope | "per_thread" 实测 / 发起线程/warp 的语义范围 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / elect / 默认条件 / 完成时延（cyc） | 9 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / elect / 默认条件 / 发起占用（cyc） | 1.0 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar arrive / 默认条件 / 发起占用（cyc） | 24 cyc 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar arrive / issuer scope | "per_thread" 实测 / 发起线程/warp 的语义范围 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar arrive count / 默认条件 / 发起占用（cyc） | 24 cyc 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar arrive count / 默认条件 / sass | "SYNCS.ARRIVE.TRANS64.ART0" 实测 / sass | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar arrive drop / 默认条件 / 发起占用（cyc） | 24 cyc 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar arrive drop / 默认条件 / sass | "SYNCS.ARRIVE.TRANS64.OPTOUT.A1T0" 实测 / sass | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar arrive expect tx / 默认条件 / 发起占用（cyc） | 24 cyc 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar arrive expect tx / 默认条件 / sass | "SYNCS.ARRIVE.TRANS64" 实测 / sass | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar complete tx / 默认条件 / 发起占用（cyc） | 24 cyc 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar complete tx / 默认条件 / sass | "SYNCS.ARRIVE.TRANS64.RED.A0TX" 实测 / sass | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar init / 默认条件 / 发起占用（cyc） | 46 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar inval / 默认条件 / 发起占用（cyc） | null cyc 无单标量，未确定 / 源投影没有单一数值 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar inval / 默认条件 / sass | "SYNCS.CCTL.IV" 实测 / sass | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar pending count / 默认条件 / cluster scope legal | true 实测 / cluster_scope_legal | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar pending count / 默认条件 / 发起占用（cyc） | null cyc 无单标量，未确定 / 源投影没有单一数值 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar test wait / 默认条件 / 发起占用（cyc） | 50 cyc 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar test wait / 默认条件 / not ready cyc | 26 cyc 实测 / not_ready_cyc | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar test wait / 默认条件 / sass | "SYNCS.PHASECHK.TRANS64" 实测 / sass | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar wait / 默认条件 / 完成时延（cyc） | 487 cyc 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar wait / 默认条件 / 发起占用（cyc） | 50 cyc 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mbar wait / 默认条件 / suspend penalty cyc | 7772 cyc 实测 / suspend_penalty_cyc | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mma / 默认条件 / accumulator target serializes | false 实测 / accumulator_target_serializes | M128N128K32、f8f6f4，fresh-write，计时区不含 commit/wait。 该探针把发起速率与执行/完成分开。 实验机标签 L20D/CC10.3，未锁频，NREP500/1500。 |
| 发起开销 / mma / 默认条件 / 完成时延（cyc） | 334.6 cyc 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mma / 默认条件 / fixed overhead cyc | 229.1 cyc 实测 / fixed_overhead_cyc | M128N128K32、f8f6f4，fresh-write，计时区不含 commit/wait。 该探针把发起速率与执行/完成分开。 实验机标签 L20D/CC10.3，未锁频，NREP500/1500。 |
| 发起开销 / mma / 默认条件 / 发起占用（cyc） | 45.8 cyc 实测 / 发起者占用周期 | M128N128K32、f8f6f4，fresh-write，计时区不含 commit/wait。 该探针把发起速率与执行/完成分开。 实验机标签 L20D/CC10.3，未锁频，NREP500/1500。 |
| 发起开销 / mma / 默认条件 / issuer scope | "elected_lane" 实测 / 发起线程/warp 的语义范围 | M128N128K32、f8f6f4，fresh-write，计时区不含 commit/wait。 该探针把发起速率与执行/完成分开。 实验机标签 L20D/CC10.3，未锁频，NREP500/1500。 |
| 发起开销 / mma / 默认条件 / pipe occupancy cyc | 64.4 cyc/tile-mma 实测 / 执行管线占用或带宽折算 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mma / 默认条件 / queue credit depth | 5 mma-in-flight 实测 / queue_credit_depth | M128N128K32、f8f6f4，fresh-write，计时区不含 commit/wait。 该探针把发起速率与执行/完成分开。 实验机标签 L20D/CC10.3，未锁频，NREP500/1500。 |
| 发起开销 / mma / 默认条件 / resource occupancy smem rd cyc | 68.33 cyc/tile-mma 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / mma / 默认条件 / resource occupancy tmem wr cyc | 0.0 cyc/tile-mma 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / mma / issuer scope | "elected_lane" 实测 / 发起线程/warp 的语义范围 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mma / k segments independent | true 实测 / k_segments_independent | 按形状重复观察发射/管线占用，曲线的轴值应取真实参数字段，仅有数组位置时不推断实际尺寸。 |
| 发起开销 / mma / m64 wastes half | true 实测 / m64_wastes_half | 按形状重复观察发射/管线占用，曲线的轴值应取真实参数字段，仅有数组位置时不推断实际尺寸。 |
| 发起开销 / mma / m independent issue | true 实测 / m_independent_issue | 按形状重复观察发射/管线占用，曲线的轴值应取真实参数字段，仅有数组位置时不推断实际尺寸。 |
| 发起开销 / mma / serialize ratio | 1.0 实测 / serialize_ratio | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mma / variants[0] / 完成时延（cyc） | 129.5 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mma / variants[0] / pipe occupancy cyc | 64.1 实测 / 执行管线占用或带宽折算 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mma / variants[1] / pipe occupancy cyc | 64.4 实测 / 执行管线占用或带宽折算 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / mma / variants[2] / pipe occupancy cyc | 110.1 实测 / 执行管线占用或带宽折算 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / setmaxnreg / 默认条件 / 发起占用（cyc） | 78 实测 / 发起者占用周期 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / sfu / 默认条件 / 完成时延（cyc） | 14.0 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / sfu / issuer scope | "per_thread" 实测 / 发起线程/warp 的语义范围 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / smem cp / 默认条件 / 完成时延（cyc） | 144 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / smem cp / 默认条件 / completion vs occupancy | 4.01 ×(完成延迟 ÷ 资源占用时长) 实测 / 异步完成或其比值/代理，须看字段与单位 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / smem cp / 默认条件 / 发起占用（cyc） | 59.83 cyc/instr 实测 / 发起者占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / smem cp / 默认条件 / resource occupancy cyc | 78.75 cyc/instr 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / smem cp / 默认条件 / resource occupancy tmem wr cyc | 0.0 cyc/instr 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / smem ld / 默认条件 / fixed overhead cyc | 53.0 cyc 实测 / fixed_overhead_cyc | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / smem ld / 默认条件 / 发起占用（cyc） | 8.44 cyc 实测 / 发起者占用周期 | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / smem ld / 默认条件 / issuer scope | "per_warp" 实测 / 发起线程/warp 的语义范围 | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / smem ld / 默认条件 / pipe occupancy cyc | 0.5 cyc 实测 / 执行管线占用或带宽折算 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / smem ld / issuer scope | "per_warp" 实测 / 发起线程/warp 的语义范围 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / smem ld / variants[0] / pipe occupancy cyc | 2.0 实测 / 执行管线占用或带宽折算 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / smem ld / variants[1] / pipe occupancy cyc | 2.95 实测 / 执行管线占用或带宽折算 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / smem ld / variants[2] / pipe occupancy cyc | 8.18 实测 / 执行管线占用或带宽折算 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / smem st / 默认条件 / fixed overhead cyc | 8.0 cyc 实测 / fixed_overhead_cyc | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / smem st / 默认条件 / 发起占用（cyc） | 10.56 cyc 实测 / 发起者占用周期 | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / smem st / 默认条件 / issuer scope | "per_warp" 实测 / 发起线程/warp 的语义范围 | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / smem st / 默认条件 / pipe occupancy cyc | 4.71 cyc 实测 / 执行管线占用或带宽折算 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / smem st / read write asymmetry | 1.09 实测 / read_write_asymmetry | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / tma load / 默认条件 / bandwidth GB s | 6350 实测 / bandwidth_GB_s | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / tma load / 默认条件 / completion cost per instr cyc | 54.5 cyc 实测 / 异步完成或其比值/代理，须看字段与单位 | 2D TMA 搬运 64×32 BF16（4096B），burst 各次目标槽不重叠，发射与完成分窗计量。 |
| 发起开销 / tma load / 默认条件 / 完成时延（cyc） | 1550 cyc 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / tma load / 默认条件 / fixed overhead cyc | 325 cyc 实测 / fixed_overhead_cyc | 2D TMA 搬运 64×32 BF16（4096B），burst 各次目标槽不重叠，发射与完成分窗计量。 |
| 发起开销 / tma load / 默认条件 / 发起占用（cyc） | 44.8 cyc 实测 / 发起者占用周期 | 2D TMA 搬运 64×32 BF16（4096B），burst 各次目标槽不重叠，发射与完成分窗计量。 |
| 发起开销 / tma load / 默认条件 / 发起占用（cyc） / curve[0] | 126.0 未确定 / 来源数组中的投影 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / tma load / 默认条件 / issuer scope | "per_warp" 实测 / 发起线程/warp 的语义范围 | 2D TMA 搬运 64×32 BF16（4096B），burst 各次目标槽不重叠，发射与完成分窗计量。 |
| 发起开销 / tma load / 默认条件 / resource occupancy cyc | 0.0 cyc/instr 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / tma load / 默认条件 / resource occupancy mbarrier cyc | null cyc/instr 无单标量，未确定 / 源投影没有单一数值 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / tma load / 默认条件 / resource occupancy tma engine cyc | 0.0 cyc/instr 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / tma load / issuer scope | "elected_lane" proxy / 发起线程/warp 的语义范围 | 线性 bulk 的 burst 斜率/截距与冷完成区分，各字段按单项 provenance 解释。 |
| 发起开销 / tma load / variants[0] / bandwidth GB s | 1967 实测 / bandwidth_GB_s | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / tma load / variants[0] / 完成时延（cyc） | 2375 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / tma load / variants[1] / 完成时延（cyc） | 795 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / tmem ld / 默认条件 / 完成时延（cyc） | 2 cyc 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / tmem ld / 默认条件 / 发起占用（cyc） | 1.0 cyc 实测 / 发起者占用周期 | 32x32b.xW，计时不含 wait::ld，按斜率收敛段取发射率，NREP2000/3000 对照。 |
| 发起开销 / tmem ld / 默认条件 / measures issue only | true 实测 / measures_issue_only | 32x32b.xW，计时不含 wait::ld，按斜率收敛段取发射率，NREP2000/3000 对照。 |
| 发起开销 / tmem ld / 默认条件 / pipe occupancy cyc | 旧估算 5.77 cyc/x8 | 物理端口占用的解释已被[中性共跑的 TMEM 对照](../tensor/E20006-tensor-memory-load-store-and-wait.md#tmem-ilp-and-port)推翻。 |
| 发起开销 / tmem ld / 默认条件 / resource occupancy cyc | 0.0 cyc/instr 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / tmem ld / 默认条件 / width independent | true 实测 / width_independent | 32x32b.xW，计时不含 wait::ld，按斜率收敛段取发射率，NREP2000/3000 对照。 |
| 发起开销 / tmem ld / issuer scope | "per_warp" 实测 / 发起线程/warp 的语义范围 | 32x32b.xW，计时不含 wait::ld，按斜率收敛段取发射率，NREP2000/3000 对照。 |
| 发起开销 / tmem ld / variants[0] / pipe occupancy cyc | 1.44 实测 / 执行管线占用或带宽折算 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / tmem ld / variants[1] / pipe occupancy cyc | 23.1 实测 / 执行管线占用或带宽折算 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / tmem st / 默认条件 / 完成时延（cyc） | 14 实测 / 异步完成或其比值/代理，须看字段与单位 | 从已命名的操作/探针表汇总。 完成、发射、启动者范围与占用各按字段解释。 |
| 发起开销 / tmem st / 默认条件 / fixed overhead cyc | 29.0 cyc 实测 / fixed_overhead_cyc | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / tmem st / 默认条件 / 发起占用（cyc） | 4.12 cyc 实测 / 发起者占用周期 | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 R 末等待写完成，4.12 是发起槽纯占用的上界。 |
| 发起开销 / tmem st / 默认条件 / issuer scope | "per_warp" 实测 / 发起线程/warp 的语义范围 | 同类 burst 扫 R1–32 与 warp1/2/4，TMEM store 在末尾 wait::st，共享读不需异步完成通知。 |
| 发起开销 / tmem st / 默认条件 / pipe occupancy cyc | 2.17 cyc 实测 / 执行管线占用或带宽折算 | 按每指令字节数与每周期带宽折算管线占用，检查单项证据等级与是否另有直接观测。 |
| 发起开销 / tmem st / 默认条件 / resource occupancy cyc | 0.0 cyc/instr 实测 / 所列资源占用周期 | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |
| 发起开销 / tmem st / 默认条件 / write to read turnaround cyc | 60.0 cyc (固定, 非 per-instr) 实测 / write_to_read_turnaround_cyc | 两 warp 错开发起，取转折点对指令数的边际斜率，GPU2 独占，4000 次重复并有中性对照与 SASS 审核。 |

<a id="per-scheduler-placement-sweep"></a>

## per_scheduler_placement：按下标读曲线

单位、来源与测量轴：未注明单位，下标为返回顺序，物理轴未列 · 未确定。

| 曲线 | 返回下标 → 原值 |
| --- | --- |
| `per_scheduler_placement.DFMA.ilp1` | 0→0.667，1→1.333，2→1.333，3→1.684，10→1.684，11→1.684 |
| `per_scheduler_placement.DFMA.ilp64` | 0→0.501，1→1.002，2→1.002，3→1.503，4→1.503，5→1.684 |
| `per_scheduler_placement.DFMA.ilp8` | 0→0.542，1→1.085，2→1.085，3→1.623，10→1.684，11→1.684 |
| `per_scheduler_placement.FFMA.ilp1` | 0→1.391，1→2.783，2→2.783，3→3.918，10→11.13，11→19.692 |
| `per_scheduler_placement.HFMA2.ilp1` | 0→1.391，1→2.783，2→2.783，3→3.877，10→11.13，11→18.285 |
| `per_scheduler_placement.HFMA2.ilp64` | 0→13.926，1→14.836，2→27.852，3→14.835，4→41.778，10→59.421 |
| `per_scheduler_placement.HFMA2.ilp8` | 0→7.757，1→11.129，2→15.514，3→11.13，10→44.518，11→44.52 |
| `per_scheduler_placement.IMAD.ilp1` | 0→1.391，1→2.783，2→2.783，3→3.877，10→11.13，11→18.285 |
| `per_scheduler_placement.IMAD.ilp64` | 0→14.315，1→15.749，2→28.631，3→15.747，4→42.946，10→62.98 |
| `per_scheduler_placement.IMAD.ilp8` | 0→9.845，1→13.472，2→19.69，3→15.058，10→53.89，11→62.057 |
| `per_scheduler_placement.LOP3.ilp1` | 0→1.391，1→2.783，2→2.783，3→3.877，10→11.13，11→18.285 |
| `per_scheduler_placement.LOP3.ilp64` | 0→14.315，1→15.991，2→28.631，3→15.909，4→42.946，10→63.669 |
| `per_scheduler_placement.LOP3.ilp8` | 0→9.845，1→13.472，2→19.69，3→15.058，10→53.889，11→62.057 |
| `per_scheduler_placement.MUFU_RCP.ilp1` | 0→1.391，1→2.783，2→2.783，3→3.886，10→11.13，11→16.0 |
| `per_scheduler_placement.MUFU_RCP.ilp64` | 0→3.968，1→3.998，2→7.937，3→4.0，4→11.905，10→15.999 |
| `per_scheduler_placement.MUFU_RCP.ilp8` | 0→3.764，1→3.989，2→7.529，3→4.0，10→15.958，11→15.997 |

<a id="per-scheduler-placement-rates"></a>

## per scheduler placement rates

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| per scheduler placement / FFMA / ilp64[0] | 25.262 未确定 | — |
| per scheduler placement / FFMA / ilp8[0] | 11.129 未确定 | — |

<a id="sched-remaining-rates"></a>

## sched_remaining 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| sched remaining / S1 issuer split speedup | x 无单标量，实测 | [b300] |
| sched remaining / S2 3warp degradation x | 无单标量，实测 | [nrep=64000, b300] |
| sched remaining / S3 mma queue credit depth | 5 条 in-flight 实测 | [b300] |
| sched remaining / S4 flow control penalty cyc | cyc 无单标量，实测 | [b300] |
| sched remaining / S4 flow control penalty cyc / by mechanism / ld volatile shared poll high freq | 143.0 未确定 | — |
| sched remaining / S4 flow control penalty cyc / by mechanism / ld volatile shared poll low freq | 120.0 未确定 | — |
| sched remaining / S4 flow control penalty cyc / by mechanism / mbar ping pong round trip | 487.0 未确定 | — |
| sched remaining / S4 flow control penalty cyc / by mechanism / mbar test wait hit | 50.0 未确定 | — |
| sched remaining / S4 flow control penalty cyc / by mechanism / mbar try wait hit | 31.7 未确定 | — |
| sched remaining / S4 flow control penalty cyc / by mechanism / mbar try wait hw suspend miss | 7772.0 未确定 | — |
| sched remaining / S4 flow control penalty cyc / by mechanism / named bar arrive | 29.0 未确定 | — |
| sched remaining / S4 flow control penalty cyc / by mechanism / named bar round trip | 38.0 未确定 | — |
| sched remaining / S4 flow control penalty cyc / by mechanism / pure for | 0.0 未确定 | — |
| sched remaining / S6 rotation depth helps | false 实测 | [b300] |
| sched remaining / S7 cyc per mma vs n | cyc_per_mma 无单标量，实测 | [b300] |

<a id="sched-issue-conditions"></a>

## sched issue · 测量与输入条件

先匹配激活的 warp、scheduler 及依赖链，再读每周期发射率，总活跃线程相同并不保证布局相同。

固定条件：未给定计时起止。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FFMA_ILP32 · 实测 · S1_issuer_warp=1，S2_victim_warps=[2]，n_on_issuer_sched=0，S2_victim_scheds=[2]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.23；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 1.13；window_containment (ratio) = 0.02 | — |
| MUFU_chain(极低发射率对照P4) · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 4]，n_on_issuer_sched=1，S2_victim_scheds=[1, 2, 3, 0]，S2_hits_issuer_sched=True，victim_kind=MUFU_chain(极低发射率对照P4)，contained=True | cyc_per_mma (cyc/mma) = 64.18；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 42.15；window_containment (ratio) = 0.0 | — |
| none(baseline) · 实测 · S1_issuer_warp=0，n_on_issuer_sched=0，S2_hits_issuer_sched=False，victim_kind=none(baseline)，contained=True | cyc_per_mma (cyc/mma) = 64.21；degradation_x (ratio) = 1.0 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[4, 8]，n_on_issuer_sched=2，S2_victim_scheds=[0, 0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 729.25；degradation_x (ratio) = 11.36；victim_cyc_per_instr (cyc/instr) = 2.11；window_containment (ratio) = 0.13 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=1，S2_victim_warps=[0, 2, 3, 4, 8, 12]，n_on_issuer_sched=0，S2_victim_scheds=[0, 2, 3, 0, 0, 0]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.23；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 2.63；window_containment (ratio) = 0.01 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[8]，n_on_issuer_sched=1，S2_victim_scheds=[0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 435.92；degradation_x (ratio) = 6.79；victim_cyc_per_instr (cyc/instr) = 1.13；window_containment (ratio) = 0.15 | — |
| FFMA_ILP32 · 窗口未包住被测工作，只支持下界 · S1_issuer_warp=0，S2_victim_warps=[4, 8, 12]，n_on_issuer_sched=3，S2_victim_scheds=[0, 0, 0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=False | cyc_per_mma (cyc/mma) = 7980.22；degradation_x (ratio) = 124.29；victim_cyc_per_instr (cyc/instr) = 3.09；window_containment (ratio) = 1.01 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=1，S2_victim_warps=[0, 2, 3, 4]，n_on_issuer_sched=0，S2_victim_scheds=[0, 2, 3, 0]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.23；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 1.62；window_containment (ratio) = 0.01 | — |
| FFMA_ILP32 · 窗口未包住被测工作，只支持下界 · S1_issuer_warp=0，S2_victim_warps=[4, 8, 12]，n_on_issuer_sched=3，S2_victim_scheds=[0, 0, 0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=False，nrep=256000 | cyc_per_mma (cyc/mma) = 31728.01；degradation_x (ratio) = 494.2；victim_cyc_per_instr (cyc/instr) = 3.09；window_containment (ratio) = 1.0 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 5, 6, 7, 9, 10, 11]，n_on_issuer_sched=0，S2_victim_scheds=[1, 2, 3, 1, 2, 3, 1, 2, 3]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.23；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 3.09；window_containment (ratio) = 0.01 | — |
| FFMA_ILP1(低发射率对照P4) · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 4]，n_on_issuer_sched=1，S2_victim_scheds=[1, 2, 3, 0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP1(低发射率对照P4)，contained=True | cyc_per_mma (cyc/mma) = 64.15；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 4.09；window_containment (ratio) = 0.01 | — |
| MUFU_chain(极低发射率对照P4) · 实测 · S1_issuer_warp=0，S2_victim_warps=[4]，n_on_issuer_sched=1，S2_victim_scheds=[0]，S2_hits_issuer_sched=True，victim_kind=MUFU_chain(极低发射率对照P4)，contained=True | cyc_per_mma (cyc/mma) = 64.17；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 42.15；window_containment (ratio) = 0.0 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[5, 9, 13]，n_on_issuer_sched=0，S2_victim_scheds=[1, 1, 1]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.23；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 3.09；window_containment (ratio) = 0.01 | — |
| IMAD_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[4]，n_on_issuer_sched=1，S2_victim_scheds=[0]，S2_hits_issuer_sched=True，victim_kind=IMAD_ILP32，contained=True | cyc_per_mma (cyc/mma) = 65.08；degradation_x (ratio) = 1.01；victim_cyc_per_instr (cyc/instr) = 2.1；window_containment (ratio) = 0.01 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 5, 6, 7]，n_on_issuer_sched=0，S2_victim_scheds=[1, 2, 3, 1, 2, 3]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.23；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 2.11；window_containment (ratio) = 0.01 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1…15]，n_on_issuer_sched=3，S2_victim_scheds=[1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 3, 0, 1, 2, 3]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 7980.23；degradation_x (ratio) = 124.29；victim_cyc_per_instr (cyc/instr) = 3.33；window_containment (ratio) = 0.74 | — |
| ld.shared.v4 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 4]，n_on_issuer_sched=1，S2_victim_scheds=[1, 2, 3, 0]，S2_hits_issuer_sched=True，victim_kind=ld.shared.v4，contained=True | cyc_per_mma (cyc/mma) = 67.1；degradation_x (ratio) = 1.04；victim_cyc_per_instr (cyc/instr) = 2.62；window_containment (ratio) = 0.01 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3]，n_on_issuer_sched=0，S2_victim_scheds=[1, 2, 3]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.23；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 1.13；window_containment (ratio) = 0.02 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 5]，n_on_issuer_sched=0，S2_victim_scheds=[1, 2, 3, 1]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.24；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 1.62；window_containment (ratio) = 0.01 | — |
| ld.shared.v4 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 5]，n_on_issuer_sched=0，S2_victim_scheds=[1, 2, 3, 1]，S2_hits_issuer_sched=False，victim_kind=ld.shared.v4，contained=True | cyc_per_mma (cyc/mma) = 67.27；degradation_x (ratio) = 1.05；victim_cyc_per_instr (cyc/instr) = 2.72；window_containment (ratio) = 0.01 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1…5]，n_on_issuer_sched=1，S2_victim_scheds=[1, 2, 3, 0, 1]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 435.71；degradation_x (ratio) = 6.79；victim_cyc_per_instr (cyc/instr) = 1.52；window_containment (ratio) = 0.08 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[4]，n_on_issuer_sched=1，S2_victim_scheds=[0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 435.92；degradation_x (ratio) = 6.79；victim_cyc_per_instr (cyc/instr) = 1.13；window_containment (ratio) = 0.15 | — |
| IMAD_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 4]，n_on_issuer_sched=1，S2_victim_scheds=[1, 2, 3, 0]，S2_hits_issuer_sched=True，victim_kind=IMAD_ILP32，contained=True | cyc_per_mma (cyc/mma) = 65.08；degradation_x (ratio) = 1.01；victim_cyc_per_instr (cyc/instr) = 2.1；window_containment (ratio) = 0.01 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=0，S2_victim_warps=[4, 5, 6, 7]，n_on_issuer_sched=1，S2_victim_scheds=[0, 1, 2, 3]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 435.88；degradation_x (ratio) = 6.79；victim_cyc_per_instr (cyc/instr) = 1.13；window_containment (ratio) = 0.15 | — |
| FFMA_ILP1(低发射率对照P4) · 实测 · S1_issuer_warp=0，S2_victim_warps=[4]，n_on_issuer_sched=1，S2_victim_scheds=[0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP1(低发射率对照P4)，contained=True | cyc_per_mma (cyc/mma) = 64.16；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 4.09；window_containment (ratio) = 0.01 | — |
| ld.shared.v4 · 实测 · S1_issuer_warp=0，S2_victim_warps=[4]，n_on_issuer_sched=1，S2_victim_scheds=[0]，S2_hits_issuer_sched=True，victim_kind=ld.shared.v4，contained=True | cyc_per_mma (cyc/mma) = 65.94；degradation_x (ratio) = 1.03；victim_cyc_per_instr (cyc/instr) = 1.99；window_containment (ratio) = 0.01 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=1，S2_victim_warps=[5]，n_on_issuer_sched=1，S2_victim_scheds=[1]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 435.71；degradation_x (ratio) = 6.78；victim_cyc_per_instr (cyc/instr) = 1.13；window_containment (ratio) = 0.15 | — |
| FFMA_ILP32 · 实测 · S1_issuer_warp=1，S2_victim_warps=[0]，n_on_issuer_sched=0，S2_victim_scheds=[0]，S2_hits_issuer_sched=False，victim_kind=FFMA_ILP32，contained=True | cyc_per_mma (cyc/mma) = 64.22；degradation_x (ratio) = 1.0；victim_cyc_per_instr (cyc/instr) = 1.13；window_containment (ratio) = 0.02 | — |

<a id="sched-issue-missing-fields"></a>

## sched issue · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| none(baseline) | victim_cyc_per_instr、window_containment 为 null | 1 |

[按组宽与屏障深度区分提交与等待](../tensor/E20030-tensor-core-commit-wait-and-fence.md#depth-and-group-width)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [TMA bulk 发起、预取与完成](../memory/E20021-tensor-memory-accelerator-bulk-and-prefetch.md#issue-and-completion) · [具名 barrier 和 warp/CTA 参与者](E20034-named-barriers-warp-and-cta-participants.md#participants)
