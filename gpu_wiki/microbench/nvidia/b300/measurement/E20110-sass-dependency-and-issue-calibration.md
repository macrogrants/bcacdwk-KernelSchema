# E20110 按 SASS 操作校准依赖、结果和发射

同一 SASS 操作的 result latency 来自单 warp 的 U 步依赖链，issue interval 来自每 SMSP 四个 warp、各八条独立链。FLO 在这两个窗分别为 18 cycles 与 8.015 cycles/warp-inst/SMSP。

**同一操作的 issue interval 和 result latency 各来自哪些参与者？**

<a id="calibration-windows"></a>

## 依赖链、空窗和推断的分母

作者对本条件、操作和窗口报告的观察。 以同次操作与计时器确定分母，模型的常量及结构回退另列。

FADD、IADD3 等 `wps4` 窗口每 SMSP 用 4 个 warp，每 warp 8 条独立链，K 取 16、32、64。单一 opcode 的间隔不能单独确定不同 opcode 是否共享执行资源。另测 HADD2、HMUL2 时，约半数目标操作编成 HFMA2，混合链分别为 1.9570、1.9733 cyc/warp-inst/SMSP。[两条混合链的 SASS 条件与结果](#issue-and-result)

| 对象与配置 | 原统计量及值 | 计时、分母及证据 |
| --- | --- | --- |
| LDTM 16x256b.x1 | TMEM-wait-16x256b.x1 18.11 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [18.11, 18.11], n=6144 per GPU · TMEM-wait-16x256b.x1 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 16x256b.x16 | TMEM-wait-16x256b.x16 139.2 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [139.17, 139.17], n=6144 per GPU · TMEM-wait-16x256b.x16 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 16x256b.x2 | TMEM-wait-16x256b.x2 26.03 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [26.03, 26.03], n=6144 per GPU · TMEM-wait-16x256b.x2 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 16x256b.x4 | TMEM-wait-16x256b.x4 42.03 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [42.03, 42.03], n=6144 per GPU · TMEM-wait-16x256b.x4 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 16x256b.x8 | TMEM-wait-16x256b.x8 74.41 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [74.41, 74.41], n=6144 per GPU · TMEM-wait-16x256b.x8 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x1 | TMEM-wait-32x32b.x1 11.44 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [11.44, 11.44], n=6144 per GPU · TMEM-wait-32x32b.x1 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x128 | TMEM-wait-32x32b.x128 76.41 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [76.41, 76.41], n=6144 per GPU · TMEM-wait-32x32b.x128 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x16 | TMEM-wait-32x32b.x16 18.25 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [18.25, 18.25], n=6144 per GPU · TMEM-wait-32x32b.x16 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x2 | TMEM-wait-32x32b.x2 11.58 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [11.58, 11.58], n=6144 per GPU · TMEM-wait-32x32b.x2 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x32 | TMEM-wait-32x32b.x32 26.99 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [26.99, 26.99], n=6144 per GPU · TMEM-wait-32x32b.x32 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x4 | TMEM-wait-32x32b.x4 12.45 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [12.45, 12.45], n=6144 per GPU · TMEM-wait-32x32b.x4 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x64 | TMEM-wait-32x32b.x64 43.73 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [43.73, 43.73], n=6144 per GPU · TMEM-wait-32x32b.x64 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x8 | TMEM-wait-32x32b.x8 14.38 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [14.38, 14.38], n=6144 per GPU · TMEM-wait-32x32b.x8 / cycles / dependent step · uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| F2FP | issue-F2FP 2.001325334821429 cycles / warp instruction per SMSP | thr.F2FP.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-F2FP / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| FADD | issue-FADD 1.0030691964285716 cycles / warp instruction per SMSP | thr.FADD.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-FADD / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| FADD2 | issue-FADD2 1.985909598214286 cycles / warp instruction per SMSP | thr.FADD2.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-FADD2 / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| FFMA | issue-FFMA 1.0068359375 cycles / warp instruction per SMSP | thr.FFMA.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-FFMA / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| FFMA2 | issue-FFMA2 1.9869559151785716 cycles / warp instruction per SMSP | thr.FFMA2.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-FFMA2 / cycles / warp instruction per SMSP · 这里是独立发射窗。同表另测 1、2、3 对变化输入，分别为 2.01、2.26、3.03 cycles/op，标量 FFMA 对照为 1.49，对应先前窗口约 1.007。 |
| FMNMX | issue-FMNMX 2.001569475446429 cycles / warp instruction per SMSP | thr.FMNMX.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-FMNMX / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| FMUL | issue-FMUL 1.0089285714285716 cycles / warp instruction per SMSP | thr.FMUL.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-FMUL / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| FMUL2 | issue-FMUL2 1.9869559151785716 cycles / warp instruction per SMSP | thr.FMUL2.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-FMUL2 / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| HFMA2 | issue-HFMA2 1.9732840401785716 cycles / warp instruction per SMSP | thr.HFMA2.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-HFMA2 / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| I2FP | issue-I2FP 1.9933035714285718 cycles / warp instruction per SMSP | thr.I2FP.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-I2FP / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| IADD3 | issue-IADD3 1.9972098214285716 cycles / warp instruction per SMSP | thr.IADD3.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-IADD3 / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| IMAD | issue-IMAD 1.9974888392857146 cycles / warp instruction per SMSP | thr.IMAD.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-IMAD / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| LOP3 | issue-LOP3 1.9994419642857144 cycles / warp instruction per SMSP | thr.LOP3.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-LOP3 / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| PRMT | issue-PRMT 1.9994419642857144 cycles / warp instruction per SMSP | thr.PRMT.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-PRMT / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| SHF | issue-SHF 1.9994419642857144 cycles / warp instruction per SMSP | thr.SHF.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-SHF / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| VIMNMX | issue-VIMNMX 1.9972098214285716 cycles / warp instruction per SMSP | thr.VIMNMX.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 · issue-VIMNMX / cycles / warp instruction per SMSP · 按所列 opcode 统计独立发射间隔 |
| empty group1 commit minus arrive baseline | commit-1 -4.70 cycles difference | offset-corrected spin waiter，GPU values -5.17 / -4.24，n not reported · commit-1 / cycles difference · compatible with zero within ~2 SE，installed lower bound 1 cycle belongs to model |
| empty 2CTA multicast commit minus arrive baseline | commit-2 21.5 cycles difference | leader spin waiter，GPU values 18.72 / 24.28，n not reported · commit-2 / cycles difference · empty commit, no queued MMA，no throughput or payload round trip |
| estimated peer minus leader wake | commit-pair-skew 29.93 cycles | peer sends flag to leader shared memory，subtract half 实测 flag RTT，n=1024/card, 30.04 / 29.82 · commit-pair-skew / cycles · symmetric path assumed，experimental |
| alloc group1 residual | alloc-1 183 cycles residual | alloc-only window less empty and known ptxas wrapper stall corrections，source compares groups at 32/128/512 columns · alloc-1 / cycles residual · includes wrapper dependencies, reference 历史 C-ALLOC for 2CTA 114 |
| dealloc residual over stalls | dealloc-residual 78 cycles residual | reported dealloc sub-observation in alloc-only source, per-dealloc grouping/sample count not given · dealloc-residual / cycles residual · experimental，no subsequent launch/ownership proof |
| phase completion to waiter release | mbar-release 87.78 cycles | 等待者已阻塞在 try_wait；加入计时抖动，分别由 arrive 或 complete_tx 完成本 phase，合并两类样本。从发信端时间戳 t_s 到等待者解锁后的 t_w，按 E[t_w−t_s]−o_s−o_w−r_sync 扣除两侧计时开销和同步校准项。两张 B300 各 2,048 样本，各为 88.36、87.24 cycles；87.78 是 phase 完成到等待者释放的估计。 |
| 32x32b.x64 independent load interval | tmem-ld-32x32x64 32.0 cycles/op | tmem2-104 pair，U=1,2，per author stable on both GPUs · tmem-ld-32x32x64 / cycles/op · x128 could fit only U=1 in this throughput probe |
| 16x256b.x16 independent load interval | tmem-ld-16x256x16 128.0 cycles/op | tmem2-104 pair，U=1,2,4，interval across two GPUs · tmem-ld-16x256x16 / cycles/op · independent from ld;wait;consume slope |
| 32x32b.x128 st + wait::st | tmem-st-x128 75.0 cycles/step | tmem2-105 pair，slope over U=4,8,16，x128 · tmem-st-x128 / cycles/step · store with wait，not store issue |
| FFMA2 distinct changing input pairs 1 | ffma2-pairs-1 2.01 cycles/operation in SMSP throughput probe | ffma2_operands r1c1/r2b1，compare all three in one harness · ffma2-pairs-1 / cycles/operation in SMSP throughput probe · contested, not installed: scalar FFMA control 1.49 vs installed 1.007 |
| FFMA2 distinct changing input pairs 2 | ffma2-pairs-2 2.26 cycles/operation in SMSP throughput probe | ffma2_operands r1c1/r2b1，compare all three in one harness · ffma2-pairs-2 / cycles/operation in SMSP throughput probe · contested, not installed: scalar FFMA control 1.49 vs installed 1.007 |
| FFMA2 distinct changing input pairs 3 | ffma2-pairs-3 3.03 cycles/operation in SMSP throughput probe | ffma2_operands r1c1/r2b1，compare all three in one harness · ffma2-pairs-3 / cycles/operation in SMSP throughput probe · contested, not installed: scalar FFMA control 1.49 vs installed 1.007 |
| storage.async.service_start.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | tile-one-service-4096 55.932203389830505 cycles/op | global→shared tensor tile，dc0-1，OLS over U · tile-one-service-4096 / cycles/op · source registration at field level，no raw timing samples or individual revision/quality flag for every knot，other ranks/forms not assigned |
| storage.async.service_start.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | tile-one-service-16384 132.30372748940678 cycles/op | global→shared tensor tile，dc0-1，OLS over U · tile-one-service-16384 / cycles/op · source registration at field level，no raw timing samples or individual revision/quality flag for every knot，other ranks/forms not assigned |
| storage.async.service_start.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | tile-one-service-32768 260.6920352224576 cycles/op | global→shared tensor tile，dc0-1，OLS over U · tile-one-service-32768 / cycles/op · source registration at field level，no raw timing samples or individual revision/quality flag for every knot，other ranks/forms not assigned |
| storage.tma.completion.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | tile-one-completion-256 312.9 cycles | Stage 5 Group L, dc0-1 tile, BRA behind SYNCS.PHASECHK long_scoreboard · tile-one-completion-256 / cycles · S5 window per registry and protocol-install-v1，field also cites prior r3, which is not this point source |
| storage.tma.completion.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | tile-one-completion-8192 387.4 cycles | Stage 5 Group L, dc0-1 tile, BRA behind SYNCS.PHASECHK long_scoreboard · tile-one-completion-8192 / cycles · S5 window per registry and protocol-install-v1，field also cites prior r3, which is not this point source |
| storage.tma.completion.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 | tile-one-completion-16384 466.076171875 cycles | global→shared tensor tile，dc0-1，own completion with issue offsets · tile-one-completion-16384 / cycles · source registration at field level，no raw timing samples or individual revision/quality flag for every knot，other ranks/forms not assigned |
| L1 | 38.47 cyc/load | 协议预设 4 KiB。该版实现为 8 KiB、4 B 步长、.ca、整环预热后 128 hops。摘要没有与运行版本配对的逐样本记录。 |
| L2 | 320.7 cyc/load，spread 1.7% | 2 MiB、4 KiB 步长、.cg、整环预热后 128 hops。一个 block 一个 thread。该次单发 306.4、早期单发 305.4 cyc/load。预设的 8 SM near/far 双簇没有实测分组，作者标实验性。 |
| DRAM | 894.4 cyc/load，spread 6.2% | 协议为 pass 0、cache-control all、1 GiB，波动超过 5% 门槛。该版实现为 2 GiB、64 hops，4 KiB 随机页环，循环前和每样本前写 512 MiB scratch，.cg/.cv 分批。旧模型取 874.9 cyc/load。 |
| RCP/SIN 与消费者交替 | 24 cyc/step | 两块 GPU 上交替 FADD 或 FMUL，作者扣除消费者 6 cyc 推得 18 cyc。RSQ/LG2/SQRT/TANH 的纯依赖链斜率另为 18 cyc。[普通 RCP 的 FFMA 差分和 NOFTZ 复合链](../arithmetic/E20012-reciprocal-latency-and-noftz-composite.md#rcp-approx-f32) |
| UTCATOMSWS.2CTA alloc residual | UTCATOMSWS.2CTA alloc residual 114 cycles | two SXM6 AC, driver 580.159.03, nvcc 13.2.78，1024/GPU，c128, median minus empty and wrapper-stall corrections，experimental，does not test subsequent alloc or dealloc ownership · 原厂 PTX 9.1 §9.7.16.5 表 46–48 要求配对 CTA 各一 warp 参与 group2 资源管理。 离线生命周期样例只验证汇编展开，R7/历史 第三方残差含基线扣除及 wrapper。 #alloc-protocol-1/2，历史 C-ALLOC 114，历史 alloc-1 183、dealloc-residual 78，commit-1 的原差 −4.70，模型最低 1。 不能用两个残差给 leader-only 赋予正确性，成败保留实际参与者、对象和后继 launch 未核。 注册摘要 · 作者来源记录，该次原始样本未发布 |

CycleScope r2 依赖追址协议为四轮各 1,024 hops，运行参数为每格 32 个样本、4 次热身。同一次采集缺少原始工作集、二进制以及分卡或分 SM 的逐样本对应关系。[逐层协议、实现与报告的读数](../memory/E20002-pointer-chase-latency-by-working-set.md#pointer-chase)

<a id="issue-and-result"></a>

## 独立指令发起间隔和依赖结果时延

作者对本条件、操作和窗口报告的观察。 以同次操作与计时器确定分母，模型的常量及结构回退另列。

| 对象与配置 | 原统计量及值 | 计时、分母及证据 |
| --- | --- | --- |
| BREV | issue interval 8.015 cycles/warp-inst/SMSP | 4 warps/SMSP × 8 independent chains，K16/32/64，slope/32 · issue interval · 依 author SASS gate，与单 warp 结果时延独立 |
| BREV | result latency 18 cycles | — |
| DADD | result latency 64 cycles | — |
| DFMA | result latency 64 cycles | — |
| DMUL | result latency 64 cycles | — |
| F2FP | result latency 4 cycles | — |
| F2I | issue interval 8.015 cycles/warp-inst/SMSP | 4 warps/SMSP × 8 independent chains，K16/32/64，slope/32 · issue interval · 依 author SASS gate，与单 warp 结果时延独立 |
| F2I | result latency 18 cycles | — |
| FADD | result latency 4 cycles | — |
| FADD2 | result latency 4 cycles | — |
| FFMA | result latency 4 cycles | — |
| FFMA2 | result latency 4 cycles | — |
| FLO | issue interval 8.015 cycles/warp-inst/SMSP | 4 warps/SMSP × 8 independent chains，K16/32/64，slope/32 · issue interval · 依 author SASS gate，与单 warp 结果时延独立 |
| FLO | result latency 18 cycles | — |
| FMNMX | result latency 4 cycles | — |
| FMNMX3 | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · 三输入 max.f32 |
| FMUL | result latency 4 cycles | — |
| FMUL2 | result latency 4 cycles | — |
| FSEL | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · 谓词循环不变 |
| HADD2 | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · 与 HFMA2 交错，只归编译后组合链 |
| HFMA2 | result latency 4 cycles | — |
| HMUL2 | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · 与 HFMA2 交错，只归编译后组合链 |
| I2F | issue interval 8.015 cycles/warp-inst/SMSP | 4 warps/SMSP × 8 independent chains，K16/32/64，slope/32 · issue interval · 依 author SASS gate，与单 warp 结果时延独立 |
| I2F | result latency 18 cycles | — |
| I2FP | result latency 4 cycles | — |
| IADD3 | result latency 4 cycles | — |
| IMAD | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · 单列 IMAD.HI.U32 9 cycles，IMAD.WIDE 未计时 |
| ISETP | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · ISETP+SEL 双指令链减 SEL 伙伴链 |
| LEA | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · 64-bit LEA + LEA.HI.X，低位到下一低位为关键路径，不代入 32-bit LEA/IMAD 混跑 |
| LOP3 | result latency 4 cycles | — |
| MUFU | issue interval 7.996 cycles/warp-inst/SMSP | 4 warps/SMSP × 8 independent chains，K16/32/64，slope/32 · issue interval · 依 author SASS gate，与单 warp 结果时延独立 |
| POPC | issue interval 8.021 cycles/warp-inst/SMSP | 4 warps/SMSP × 8 independent chains，K16/32/64，slope/32 · issue interval · 依 author SASS gate，与单 warp 结果时延独立 |
| POPC | result latency 18 cycles | — |
| PRMT | result latency 4 cycles | — |
| S2R | result latency 23 cycles | 单次 issue→等待消费者发射，以时戳差减窗口 stalls 再加 S2R stall，SR_VIRTID · result latency |
| S2UR | result latency 35 cycles | 单次 issue→等待消费者发射，以时戳差减窗口 stalls 再加 S2UR stall，SR_VIRTUALSMID · result latency |
| SEL | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · 谓词循环不变 |
| SHF | result latency 4 cycles | — |
| SHFL.BFLY | result latency 24 cycles | — |
| SHFL.DOWN | result latency 24 cycles | — |
| SHFL.IDX | result latency 26 cycles | — |
| SHFL.UP | result latency 24 cycles | — |
| UFLO | result latency 4 cycles | — |
| UIADD3 | result latency 4 cycles | — |
| UIMAD | result latency 4 cycles | — |
| UISETP | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · UISETP+USEL 双指令链减 USEL 伙伴链 |
| ULEA | result latency 4 cycles | — |
| ULOP3 | result latency 4 cycles | — |
| UPOPC | result latency 4 cycles | — |
| UPRMT | result latency 4 cycles | — |
| USEL | result latency 4 cycles | — |
| USHF | result latency 4 cycles | — |
| VIMNMX | result latency 4 cycles | — |
| VIMNMX3 | result latency 4 cycles | 单 warp 的 U 依赖实例拟合斜率，fixed-latency stall dependency · result latency · 两条 min.s32 被 ptxas 融为一条 |
| IMAD+FFMA | pair cycles [1.95, 1.97] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| FFMA2+FFMA | pair cycles [3.26, 3.26] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| MUFU_RSQ+FFMA | pair cycles [7.95, 7.92] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| MUFU_RSQ+IMAD | pair cycles [8.21, 8.22] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| MUFU_EX2+MUFU_RSQ | pair cycles [11.92, 11.91] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| F2I+MUFU_RSQ | pair cycles [16.03, 16.03] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| POPC+MUFU_RSQ | pair cycles [16.01, 16.02] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| SHFL_BFLY+FFMA | pair cycles [4.52, 4.51] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| SHFL_BFLY+MUFU_RSQ | pair cycles [8.11, 8.11] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| IMAD+FFMA2 | pair cycles [3.82, 3.82] cycles/paired mix, two cards | k_mix 成对 probe，两卡分列，依原配对观测推断管线共享 · pair cycles · 十个配对共享本注册键，XU 分类和 resource 编号属于模型 |
| HADD2 | mixed issue interval 1.9570312500000004 cycles/warp-inst/SMSP | 4 warps/SMSP × 8 chains，K16/32/64 · mixed issue interval · 约半条链变为 HFMA2，mix 未过作者 SASS gate，原注册 experimental，仅引混合链 |
| HMUL2 | mixed issue interval 1.9732840401785716 cycles/warp-inst/SMSP | 4 warps/SMSP × 8 chains，K16/32/64 · mixed issue interval · 约半条链变为 HFMA2，mix 未过作者 SASS gate，原注册 experimental，仅引混合链 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [依赖、发射、差分与负对照](E20050-dependency-chain-and-independent-issue-windows.md#dependency-and-issue)
