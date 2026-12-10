# E20030 Tensor Core commit、wait 与 fence

背靠背提交空组约 44 cyc/commit。commit 对 mbarrier 安排延迟到达，消费者按 barrier 的完成代读取结果；wait::ld/st 等待对应线程的 TMEM 读写。fence 约束访问次序，测 fence 要固定前后的操作与参与者。

**提交、可见和完成各由哪个参与者判断？**

<a id="depth-and-group-width"></a>

## 轮转屏障的深度与一次提交的 MMA 条数

B300 单 issuer。第一项改变屏障槽数 D，每次换槽、延后 D 轮再等，测**每组**的往返。D=1/2/3/4/6/8 分别为 488.7/489.2/490.1/485.8/490.4/486.8 cyc/组。源实验将曲线平坦归因于该 issuer 只有五个队列信用。

第二项固定组末 commit，每组打包 n 条 MMA。无逐组等待的对照向实验屏障 commit 后继续发，等待组在每次 commit 后 try_wait 直到完成。时间均除以本窗的 MMA 条数。

| n（MMA/组） | 无逐组等待 cyc/MMA | 每组等待 cyc/MMA |
| --- | --- | --- |
| 1 | 263.4 | 394.5 |
| 2 | 174.7 | 245.2 |
| 4 | 106.0 | 140.8 |
| 8 | 78.9 | 117.5 |
| 16 | 66.5 | 85.4 |
| 32 | 65.3 | 74.7 |

n=16 时每条平均多 85.4−66.5=18.9 cyc；这是完整协议的差额。屏障深度 D 没有出现在这一除式中。[深度与组宽的各自窗口、分母及全部采样点](E20030-barrier-depth-group-size.tsv)

<a id="participants-and-visibility"></a>

## CTA group 参与、分配与可见性规则

可移植 cluster 上限 8 CTA，该实验的特定机器另给非可移植 16。 CTA group 的两个 peer 参与要求来自 PTX。 独立微测 对 TPC 放置在组件页作肯定描述，GPC 页仍有假设。 具体 SMID 配对、GPC 分布和 peer 带宽提升需要同一部署的实测映射。

| 值与单位 | 适用范围 |
| --- | --- |
| ::1 每 CTA 一 warp，::2 每个 peer CTA 各一 warp 共同申请/释放，且释放前使两 CTA 的 TMEM 访问同步，两方 warp 最终都要参与。 全 warp 活跃、全 lane 同指令同 nCols，.sync 等待全 warp，.aligned 分支须一致。  | tcgen05.alloc / dealloc.cta_group::2.sync.aligned |
| 申请分配粒度 32 列，nCols 为 [32,512] 中 2 的幂，同 CTA 后继申请列数不得增加，退出前显式归还所有申请，dealloc 指向此前分配。 relinquish 放弃该 CTA 以后分配的权限，commit 让 mbarrier 跟踪本发出线程先前同 CTA group 的受支持异步操作，完成后 arrive::one。  | tcgen05.relinquish_alloc_permit / commit |
| 位 4–5 的 dtype 对该列可 F16=0 或 F32=1，bits 7–9 A、10–12 B 可 E4M3=0、E5M2=1、E2M3=3、E3M2=4、E2M1=5。 dense no-ws、group1 可 M64/128、N 为 8 的倍数至 256、K32。 D 是 TMEM accumulation/destination，enable-input-d 决定是否读原 D。  | .kind::f8f6f4 / non-blockscaled / D |
| 16-bit D 在 TMEM 每 32-bit word 仅低半字有一个元素，tcgen05.ld 可选择把两个 16-bit chunk 打包进一个寄存器。 warpgroup 的 warp 0/1/2/3 分别可读 TMEM lanes 0–31/32–63/64–95/96–127，M=128 group1 的地址见 Fig 211–212。  | Matrix D in Tensor Memory / tcgen05.ld.pack::16b |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| ::1 每 CTA 一 warp，::2 每个 peer CTA 各一 warp 共同申请/释放，且释放前使两 CTA 的 TMEM 访问同步，两方 warp 最终都要参与。 全 warp 活跃、全 lane 同指令同 nCols，.sync 等待全 warp，.aligned 分支须一致。 | 文档允许 dealloc 阻塞。 T-5-E7 leader-only 后续 5/5 是该报告的行为，即使能运行，也不改变文档合作参与要求。 |
| 申请分配粒度 32 列，nCols 为 [32,512] 中 2 的幂，同 CTA 后继申请列数不得增加，退出前显式归还所有申请，dealloc 指向此前分配。 relinquish 放弃该 CTA 以后分配的权限，commit 让 mbarrier 跟踪本发出线程先前同 CTA group 的受支持异步操作，完成后 arrive::one。 | 释放、放弃许可、异步完成是三个动作。后继 kernel 的 5/5、0/5 属实测观测，模型手册不生成次数。 |
| 位 4–5 的 dtype 对该列可 F16=0 或 F32=1，bits 7–9 A、10–12 B 可 E4M3=0、E5M2=1、E2M3=3、E3M2=4、E2M1=5。 dense no-ws、group1 可 M64/128、N 为 8 的倍数至 256、K32。 D 是 TMEM accumulation/destination，enable-input-d 决定是否读原 D。 | 这确立允许的 D 表示。 内部逐步累加精度、一个未辨 descriptor 的实际指令及长 K 的舍入结论仍需原实测。 |
| 16-bit D 在 TMEM 每 32-bit word 仅低半字有一个元素，tcgen05.ld 可选择把两个 16-bit chunk 打包进一个寄存器。 warpgroup 的 warp 0/1/2/3 分别可读 TMEM lanes 0–31/32–63/64–95/96–127，M=128 group1 的地址见 Fig 211–212。 | 物理 TMEM 存放和寄存器读回分开。 不能从 N128 占列数、数到半字错误或一次全零测试推断累加格式。 |

<a id="tcgen05-commit-variants"></a>

## tcgen05 commit · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.commit` | 作者未给 | latency=44 cyc [cyc] / mma-release=160 cyc [cyc] / 作者判读 arrive-semantics=deferred [verdict] |
| `tcgen05.commit.cta_group::2.multicast` | 作者未给 | 作者判读 semantics=required [verdict] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.commit.cta_group::2.multicast` | 作者判读 semantics required | 旁证 · run 2-CTA cluster (E2/E3) · mask 1/2/3 各选 rank0/1/两者，每个被选者收到一次 · run (E9) · 远端 follower 依赖通知时须 multicast，否则可一直等待 |
| `tcgen05.commit` | 实测 latency 44 cyc（背靠背），实测 mma-release 160 cyc（完成往返），作者判读 arrive-semantics deferred | 旁证 · clock64 min-over-50 (I1) · 空组背靠背提交约 44 cyc/commit，属于发起端计时 · 旁证 · clock64 (I4) · 单 CTA 的 M64N128K16 MMA 到 commit 再到 parity0 约 160 cyc · clock64 (I2/I3/D6) · 两 CTA cluster 空组测试的提交者各 189/188/188 cyc，未分辨普通/组播/group2 差异 · 旁证 · controlled N-lane arrive count + true gating · 每个执行 lane 产生一次到达，初始化为 1 时应只由一个 leader 发提交 · random GEMM (C5) · 到达延后到被跟踪运算完成，才能保证消费者读到完整结果 |

<a id="tcgen05-fence-variants"></a>

## tcgen05 fence · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.fence` | 作者未给 | 作者判读 necessity=not-required [verdict] |
| `tcgen05.fence::after_thread_sync` | 作者未给 | 作者判读 semantics=acquire [verdict] |
| `tcgen05.fence::before_thread_sync` | 作者未给 | latency=2.4 clk [clk] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.fence` | 作者判读 necessity not-required | 旁证 · J.3 · SMEM→TMEM copy 后 M128N64K16 BF16 MMA，有 commit+mbar 时加删 fence 均 8192/8192 |
| `tcgen05.fence::after_thread_sync` | 作者判读 semantics acquire | 旁证 · SASS + placement + OSS usage + PTX §9.7.17.11.1 · before 在生产者同步前发布，after 在消费者同步后获取 |
| `tcgen05.fence::before_thread_sync` | 实测 latency 2.4 clk（完成往返） | 旁证 · clock64 slope · before 约 2.4 clk，after 约 2.4–3，CTA MEMBAR 对照 8 · 有待完成 load 时 fence 自身约 2 clk，约 110 clk 的停顿在消费寄存器处 |

<a id="tcgen05-wait-variants"></a>

## tcgen05 wait · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.wait` | 作者未给 | 作者判读 coverage=ld-only [verdict] |
| `tcgen05.wait::ld` | 作者未给 | latency=2 cyc [cyc] / 作者判读 partial-lane=no-hang [verdict] |
| `tcgen05.wait::st` | 作者未给 | latency=14 cyc [cyc] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.wait` | 作者判读 coverage ld-only | 旁证 · F1/FU1 · 64 次 MMA 仅用 wait::ld 得到部分累加 2901.69，commit 后为 2906.01，说明要用正确完成通道 · F4 · 混合 load/store/MMA/cp 之后一个 wait::ld 只覆盖 load |
| `tcgen05.wait::ld` | 实测 latency 2 cyc（完成往返），作者判读 partial-lane no-hang | 旁证 · D5/G1/D3 · 已完成时第二次 wait::ld 接近计钟底数，最小约 2 cyc · G6 · 无待写入时第二次 wait::st 仍约 14 cyc，ld 的额外开销接近零 · 旁证 · C2 · 半 warp 跳过 wait 的未定义输入这次仍通过，不能作可移植收敛保证 |
| `tcgen05.wait::st` | 实测 latency 14 cyc | 旁证 · G6 · 无待写入时第二次 wait::st 仍约 14 cyc，ld 的额外开销接近零 |

<a id="tcgen05-commit"></a>

## tcgen05 commit：按拼法选择计量窗口

确认 commit 通知哪个 barrier、覆盖多少先前操作。 循环中每次等待与末尾只等待一次的发射代价不同。

<a id="tcgen05-commit-assembly-targets"></a>

## tcgen05 commit：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64 [r1],h1;`<br>exact form | rc=255 · Instruction 'tcgen05.commit' not supported on .target 'sm_103'；Feature '.cta_group::2' not supported on .target 'sm_103' | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x0080）；ULOP3.LUT @0x0040；ELECT @0x0050；UTCBAR.2CTA.MULTICAST @0x0060；BRA.U.ANY @0x0090 | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x0080）；ULOP3.LUT @0x0040；ELECT @0x0050；UTCBAR.2CTA.MULTICAST @0x0060；BRA.U.ANY @0x0090 |

<a id="tcgen05-commit-operands-and-participants"></a>

## tcgen05 commit · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| group1/2 均可把 TCGEN 完成挂到一个 64 位 mbarrier，可选 cluster multicast | 编译可接受性，compile |
| group、cluster 地址限定和 multicast 的八种合法组合中，仅 multicast 须多传掩码 | 编译可接受性，compile |
| mbarrier::arrive::one 完成机制必填，未见另一种同名机制 | 编译可接受性，compile · 完成往返 |
| 位宽固定 b64，省略或改小均被拒 | 编译可接受性，compile |
| 发起线程此前 1/2/4 个独立累加器的 MMA 可用一次 commit 覆盖，随机 GEMM 正确 | 随机输入/种子，random GEMM + true mbar gating (B7) · 完成往返 |
| cp 后 commit/wait 再喂 MMA，四种 BF16 随机输入各 8192/8192 | 随机输入/种子、逐元素/位对照，random round-trip (B4) · 完成往返 |
| WS、稀疏、WS 稀疏及普通 MMA 的完成都可按同一 commit 通知 | 随机输入/种子，random GEMM (B3) |
| 覆盖先前操作以提交线程的程序顺序界定 | 随机输入/种子，random GEMM (B6, B7) · [single-thread] |
| MMA/cp 与 TMEM ld/st 的完成渠道分离，后者用对应 wait | 运行返回/正确性，run (B5, ) |
| 探针时序不能区分 CTA 全体与单线程归属，作者按执行模型归给提交线程 | 运行前后计时，timing + model inference (B1) |
| 每个执行 lane 产生一次到达，初始化为 1 时应只由一个 leader 发提交 | controlled N-lane arrive count + true gating · [single lane, 32 lanes, Single-lane] · 完成往返 |
| 一个 commit 贡献一次到达，初始 2 或 4 分别须有同数 commit | 运行返回/正确性，run (C4) |
| 每代期待的计数应按提交方的实际贡献数设计 | 运行返回/正确性，run (C2) |
| 新 barrier 首等 parity0，此后逐代翻转，新对象上等 parity1 会误当已完成 | 运行返回/正确性，run + calibration (C3) · [single-lane] · 完成往返 |
| 到达延后到被跟踪运算完成，才能保证消费者读到完整结果 | 随机输入/种子，random GEMM (C5) |
| 必须先初始化目标 mbarrier，未初始化即 commit 本例报错 | 负对照，negative-control (C1, K1) |
| 已完成一次后可继续用于下代，消费者需切换 parity | 运行返回/正确性，run (C6/C7) |
| commit 按执行 lane 独立生效，无集体自动合并，整 warp 发会改变相位计数 | controlled N-lane (F1) · [32 lanes, single lane] |
| 其余 lane 跳过而被选 lane 提交符合所试供应库模式 | 运行返回/正确性，run (F2) · [Single-lane] |
| 多个 warp 各由一名 leader 提交，公共对象初始 N 可汇集 N 个通知 | 随机输入/种子，random GEMM (F3) · [single-lane] |
| 同 CTA 不同 warp 对同一共享对象的到达会累加 | 运行返回/正确性，run (F4) |
| __syncthreads 约束线程会合，不能替代 MMA 完成后才发生的通知 | 运行返回/正确性，run (F5, ) · 完成往返 |
| 在关联 MMA 后提交的随机对照全部正确 | 随机输入/种子，random GEMM (G1) |
| 先发 commit 只能涵盖此前空组，后发 MMA 未被覆盖 | 运行返回/正确性，run (G2) |
| 即便没有 MMA，空 commit 也产生一次到达 | 运行返回/正确性，run (G3) |
| commit 后的 MMA 属下一批，需新一次提交并正确切换相位 | 运行返回/正确性，run (G4) |
| 普通非 multicast 只通知提交 CTA 的本地对象 | 运行返回/正确性，run (E1) |
| mask 1/2/3 各选 rank0/1/两者，每个被选者收到一次 | 运行返回/正确性，run 2-CTA cluster (E2/E3) · [2-CTA] |
| 提交者自身要在 mask 中才接收，无默认自包含 | 运行返回/正确性，run (E7) |
| 零 mask 无接收端，此次未报告错误 | 运行返回/正确性，run (E4) |
| 置位超过实际 cluster 规模会报运行时错误 | 负对照，negative-control (E5/E6/E10, K5) |
| multicast 的目标 mbarrier 须让 cluster 可见 | 运行返回/正确性，run (E8) |
| 此条对 group1 描述的本地语义须连同 的 multicast 选址辨读 | 运行返回/正确性，run (D1) |
| M256 双 CTA、mask3 的提交能正确覆盖 group2 MMA，随机 16384/16384 | 随机输入/种子，random GEMM (D2) · [M=256] · 完成往返 |
| 没有真实 CTA 对的 group2 测例未正常完成，按 launch 支持条件核对 | 运行返回/正确性，run (D4) |
| 200 次取最小的远端额外传播低于 globaltimer 分辨率，只能给上界 | GPU 全局时钟，globaltimer (I2/I3) |
| 所测混用普通 arrive 和 commit 的组合没有按朴素相加方式完成，见 / 的不同条件 | calibration control () · 完成往返 |
| commit 通知与 wait::ld/st 互不覆盖，先等 MMA 后仍须按合同等 load | 运行返回/正确性，run () · 完成往返 |
| commit 跟踪完成，after_thread_sync 属可见性排序，不能把 fence 当完成计时 | 运行返回/正确性，run () · 完成往返 |
| 来源还报组合到达可协同，必须与 / 的计数及 pending-tx 条件同查 | 运行返回/正确性，run () · 完成往返 |
| 多个 warp 的 leader 对同一完成设施发出提交，功能正确，串行端口解释为时序推断 | clock64 计时、随机输入/种子，random GEMM + clock64 (J3) · 背靠背 |
| 目标地址须指向合法共享内存中的已初始化 barrier | 负对照，negative-control (K9) |
| 其他 lane 已退出时，由仍活着的单 lane 提交可完成 | 运行返回/正确性，run (K11) |
| 8/16/32 个 lane 提交逐一对应 8/16/32 次到达，count=1 的单提交合同需单 lane | controlled N-lane · [32 lanes, single lane] · 完成往返 |
| 对同累加器覆盖的最多 64 次 MMA，在最后一次真实提交完成后观察到最后写入的结果 | 随机输入/种子，random GEMM · [single-lane] · 背靠背 |
| 目标仍有 expect_tx 未结清时本例 commit 报错，零待结字节的对照正常 | 负对照，negative-control (commit × expect_tx) · 完成往返 |

<a id="tcgen05-commit-machine-code"></a>

## tcgen05 commit · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| ctaMask 为 16 位寄存器，第 i 位选 rank i，受测立即数或 32 位操作数不通过 | SASS 静态检查、编译可接受性，compile+SASS |
| SASS 核心 UTCBAR，双 CTA 与 multicast 分别编码，shared::cluster 本身不改码 | SASS 静态检查，SASS |
| 一条 PTX commit 对应一条 UTCBAR | SASS 静态检查，SASS |
| 12.9/13.0/13.2 以同 PTX 生成相同 UTCBAR 变体，所测 12.8 工具不识此目标 | SASS 静态检查、编译可接受性，cross-ptxas SASS diff (A7_RESULTS) |
| mbarrier 存 SMEM，由 UTCBAR 单元写入完成通知 | SASS 静态检查、运行返回/正确性，SASS+run (J2) · 完成往返 |

<a id="tcgen05-commit-dependency-latency"></a>

## tcgen05 commit · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 远端 follower 依赖通知时须 multicast，否则可一直等待 | 运行返回/正确性，run (E9) |

<a id="tcgen05-commit-invalid-inputs"></a>

## tcgen05 commit · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 同 kernel 的相关 TCGEN 指令需一致采用 group1 或 group2，混用 ptxas 拒绝 | 编译可接受性，compile (D3) |

<a id="tcgen05-commit-issue-rate"></a>

## tcgen05 commit · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 空组背靠背提交约 44 cyc/commit，属于发起端计时 | clock64 计时，clock64 min-over-50 (I1) · 背靠背 |
| 单 CTA 的 M64N128K16 MMA 到 commit 再到 parity0 约 160 cyc | clock64 计时，clock64 (I4) · [M64N128K16, single CTA] · 完成往返 |
| 两 CTA cluster 空组测试的提交者各 189/188/188 cyc，未分辨普通/组播/group2 差异 | clock64 计时，clock64 (I2/I3/D6) · [2-CTA] |
| 多次 MMA 合批可少付约 44 cyc/次的提交开销 | clock64 计时，clock64 (I5) |
| UTCBAR 约 44 cyc 发起后，后续 MMA 仍可异步发射 | 运行返回/正确性，run (J1) |
| cluster 内连续提交约 67 cyc/commit，普通与 multicast 在所测配置一样 | clock64 计时，clock64 (J4) · 背靠背 |

<a id="tcgen05-commit-independent-controls"></a>

## tcgen05.commit.cta_group::2.multicast 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `tcgen05.commit.cta_group::2.multicast` | 两张 SXM6 AC，空 commit 与 arrive 基线差 18.72/24.28，均 21.5 cycles，leader 自旋等待，这是匹配操作的不同应用窗。 没有在飞 MMA 时才引用。 |

<a id="tcgen05-fence"></a>

## tcgen05 fence：按拼法选择计量窗口

先确定 fence 位于线程同步之前或之后，并从实际 SASS 确认后端是否保留了它。

<a id="tcgen05-fence-assembly-targets"></a>

## tcgen05 fence：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `tcgen05.fence::before_thread_sync;`<br>before_thread_sync instance of broad historical label | rc=255 · Instruction 'tcgen05.fence' not supported on .target 'sm_103' | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 |
| `tcgen05.fence::after_thread_sync;`<br>exact form | rc=255 · Instruction 'tcgen05.fence' not supported on .target 'sm_103' | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 |

<a id="tcgen05-fence-operands-and-participants"></a>

## tcgen05 fence · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 仅 before_thread_sync 与 after_thread_sync 两个无操作数形态合法 | 编译可接受性，A1 compile matrix |
| before 约 2.4 clk，after 约 2.4–3，CTA MEMBAR 对照 8 | clock64 计时、计量斜率，clock64 slope |
| 有待完成 load 时 fence 自身约 2 clk，约 110 clk 的停顿在消费寄存器处 | 依赖结果的回读、完成往返 |
| TMEM load 到实际用其结果约 110 clk | G1 incidental · 依赖结果的回读、完成往返 |
| 单 lane 或 7/32 lane 执行此 per-thread 操作的测试均可结束 | 运行返回/正确性，E1/E2 run · [32 lanes, single-lane] |
| 256 次 MMA 每次插 fence 与仅循环前插分别 17160/17162 clk，开销在本流水中隐藏 | H.3 latency |
| 部分其他线程已退出时，存活线程执行 fence 的两组测试可完成 | 运行返回/正确性，I.5 run |
| SMEM→TMEM copy 后 M128N64K16 BF16 MMA，有 commit+mbar 时加删 fence 均 8192/8192 | J.3 · [m128n64k16] · 完成往返 |
| 一次 fence 可排序之前混合的 TCGEN 异步操作 | J.5 PTX ISA doc |
| wait::ld 和 fence 外形都可见 NOP/控制位，前者跟踪载入完成、后者排序 | F mechanism · 完成往返 |
| 线程全局内存 fence 和 TCGEN fence 作用于不同代理，单项时钟须按具体范围核对 | F |
| 来源将该形式列在 PTX8.6 及 sm_100 架构专有/家族目标，sm_103a 可用 | PTX ISA 9.3 doc |
| 文档范式在生产发布标志前用 before，消费者读到标志后用 after，再消费数据 | PTX ISA 9.3 §9.7.17.11.1 |
| 跨 warp 用同列索引访问的 TMEM slice 可以不同，改 fence/wait 不能修复布局不匹配 | s0/s1/s2 debug · 完成往返 |

<a id="tcgen05-fence-invalid-inputs"></a>

## tcgen05 fence · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 加入 .sync 或 .aligned 会被 ptxas 拒绝 | 编译可接受性，A1 ptxas |
| 无异步操作、逆序、成串多余调用等测试均可执行，仍可能无效排序 | 运行返回/正确性，I run · 背靠背 |

<a id="tcgen05-fence-machine-code"></a>

## tcgen05 fence · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| before/after 必须显式给出，不接受 CTA/cluster 作用域或寄存器参数 | 编译可接受性，A1 ptxas |
| 生成码以 NOP 和相邻异步指令 scoreboard 控制位表达排序 | SASS 静态检查，A4 cuobjdump |
| 没有单独 MEMBAR/DEPBAR/BAR，线程 fence 与会合另有专用码 | SASS 静态检查，A4 SASS |
| 无异步上下文时两方向均为 NOP，五条仍保留五个 NOP | SASS 静态检查，A4/A5 SASS |
| 在 TMEM load 后排序改变 LDTM 的写屏障控制字，并增加带控制位 NOP | SASS 静态检查，A4 SASS control-word diff |
| 五种 TCGEN 数据操作均可被该排序约束，底层相应码仍为 STTM/UTCCP/UTCSHIFT/UTCHMMA/LDTM | SASS 静态检查、运行返回/正确性，B1 SASS+run |
| commit 有真实完成通知，此前排序可随 commit 提供 | SASS 静态检查，B2/C2/B.commit SASS · 完成往返 |
| 普通 cp.async/bulk 的完成和代理不同，插入 TCGEN fence 未改其路径 | SASS 静态检查，B4 SASS · 完成往返 |
| before 在生产者同步前发布，after 在消费者同步后获取 | SASS 静态检查，SASS + placement + OSS usage + PTX §9.7.17.11.1 |
| 两次独立 LDTM 间加 fence 会保留调度边界 | SASS 静态检查，SASS |
| O0–O3 的 MEMBAR+DEPBAR 数都为 2，来自分配自旋 | SASS 静态检查，O-level/a6 SASS |
| 在双 CTA 下仍是线程本地排序，无跨 CTA 会合指令 | SASS 静态检查、运行返回/正确性，E.4 run+SASS |

<a id="tcgen05-fence-dependency-latency"></a>

## tcgen05 fence · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 排序由相邻操作的依赖位表达，不是独立阻塞等待 | A4 qualitative |
| alloc/dealloc 为带等待的同步操作，独立于异步数据排序 | SASS 静态检查，B3 SASS |

<a id="tcgen05-fence-independent-controls"></a>

## tcgen05.fence 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `tcgen05.fence` | 空标本 before_thread_sync 到 EXIT 只有 LDC/NOP/EXIT，需两侧线程同步及 TMEM consumer 才能考察可见性或代价。 |
| `tcgen05.fence::after_thread_sync` | 空标本 after_thread_sync 到 EXIT 只有 LDC/NOP/EXIT，先前另一线程 TMEM 生产和实际消费者均未执行。 |

<a id="tcgen05-wait"></a>

## tcgen05 wait：按拼法选择计量窗口

等待哪一类 TMEM 操作由 wait 的变体决定，应把前序工作和观测者一起列入时延条件。

<a id="tcgen05-wait-assembly-targets"></a>

## tcgen05 wait：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `tcgen05.wait::ld.sync.aligned;`<br>load-side instance, compare tmem-load-plain where a returned register is consumed | rc=255 · Instruction 'tcgen05.wait' not supported on .target 'sm_103' | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 | rc=0 · 该独立体已编译；所选范围没有可指认的目标操作。 |

<a id="tcgen05-wait-dependency-latency"></a>

## tcgen05 wait · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 仅有 wait::ld 和 wait::st 两种，不能组合或等待 cp/mma | 编译可接受性，A1 ptxas |
| ld 等待表现为带寄存器依赖的 NOP，st 等待为 FENCE.VIEW.ASYNC.T | SASS 静态检查，A4 cuobjdump |
| 32 lane 应共同执行 aligned 形式，各自等待自身先前发出的操作 | B1 · [32 lanes] · 完成往返 |
| ld 与 st 的完成通道分开，依赖控制与视图 fence 不能互换 | B4 |
| 若仅有同线程寄存器 RAW，去掉十六个显式等待的 GEMM 五种种子各 8192/8192 | E3 |
| CTA 同步不负责 TCGEN 的异步完成，同线程寄存器依赖仍由 scoreboard 处理 | E6/ |
| 空等待、重复等待或错通道在此探针没报错，完成保证仍按通道判断 | J1/J2/J5/J6/J3 |
| 不能用本线程 wait 等待另一 CTA 的读写 | J7 |
| cp 的短延迟可使错用 wait::ld 也偶然读对，正式依赖应由 commit 覆盖 | F2/ |
| 到达加等待的 mbarrier 往返 53 cyc，ld/st 的轻量 wait 分别约 2/14 cyc | 完成往返 |
| ld.red 的 wait 同样依赖寄存器，1024 个载入和每 lane 对 32 列的最大值都正确 | FU4 |
| 译码显示 wait 的 NOP 读取 LDTM 分配的 scoreboard 槽0，与填充 NOP 的零等待掩码不同 | SASS 静态检查，FU3 nvdisasm -hex |

<a id="tcgen05-wait-operands-and-participants"></a>

## tcgen05 wait · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| .sync 与 .aligned 都是必需，修饰顺序可交换 | A2 |
| 两次 ld wait 与三次 st wait 的计数均逐条还原 | A5 |
| 一次 wait::ld 覆盖线程之前四个独立载入，1024/1024 | B2/B6 |
| 同 warp 先 ld 再覆盖同处的实验，即使省显式 wait 仍得到旧值，五种种子各 256/256 | B-WAR |
| 完整 warp 的 wait::ld 样例随机 256/256 | C1 · [32-lane] |
| 半 warp 跳过 wait 的未定义输入这次仍通过，不能作可移植收敛保证 | C2 |
| 部分 lane 提前退出后再执行集体 TMEM 操作，可静默返回错误数据 | C3 · [32 lanes] |
| wait 的 aligned 是编程合同，生成的 NOP/fence 自身没有硬件线程会合语义 | C4 |
| 同 warp 的 ld 后 MMA 覆盖实验捕获第一次结果，加删 wait::ld 均未见覆盖竞态 | E5 |
| 已捕获到寄存器再释放 TMEM 的随机对照 256/256 | J8 |
| 64 次 MMA 仅用 wait::ld 得到部分累加 2901.69，commit 后为 2906.01，说明要用正确完成通道 | F1/FU1 · [NMMA=64] · 完成往返 |
| 混合 load/store/MMA/cp 之后一个 wait::ld 只覆盖 load | F4 |
| 四个 warp 各等自身 load，8192/8192，对其他 warp 无完成保证 | F5/I3 · [4-warp] |
| ld wait 不提供全局或共享顺序，st wait 含异步 TMEM 写视图 fence | — |
| NCU 显示 long/short scoreboard 0.44/0.71，barrier/membar 为零，调度器可切换 warp | NCU 计数器，FU6/G5 ncu |
| 重型异步链若漏正确完成能读到部分结果，轻载入竞态窗口小的通过观察不能作一般保证 | FU2 · 完成往返 |

<a id="tcgen05-wait-machine-code"></a>

## tcgen05 wait · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 无寄存器操作数及可选 group/cluster，完成对象限定发起线程 | 编译可接受性，A3 ptxas |
| 省略 wait::st 时后续全局写可移到 STTM 之前，加上后保持顺序 | SASS 静态检查，A-bonus SASS |

<a id="tcgen05-wait-issue-rate"></a>

## tcgen05 wait · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 已完成时第二次 wait::ld 接近计钟底数，最小约 2 cyc | D5/G1/D3 · 背靠背 |
| 无待写入时第二次 wait::st 仍约 14 cyc，ld 的额外开销接近零 | G6 |
| x1/x128 的 ld+wait 发起窗口都约 3 cyc，缺实际消费点时不能推出读出完成时延 | G2 |
| ld wait 占一个发射槽，st wait 还付视图 fence 成本，合批对后者更重要 | G4/G3/I2 |

<a id="tcgen05-wait-independent-controls"></a>

## tcgen05.wait 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `tcgen05.wait` | 空 wait::ld 标本到 EXIT 只有 LDC/NOP/EXIT，真实 ld+wait+consume 的 13 个形状簇有测时但只适用整段。 PC0 wait 可能含 entry fragment，不能作为单 wait 的 cycles。 |

<a id="commit"></a>

## tcgen05 commit的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 commit | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 commit | 通知粒度、MMA/copy 组完成、每 lane 到达与跨 CTA multicast。 [NVIDIA B300, sm_103a, CUDA 13.2.51, nvcc 13.2.51]，[13.2, 13.2, 580.105, 5%, 512 columns, 128] |
| tcgen05 commit | 跨 warp 与发起者专属的时序对照无区分力，CHAIN 50–800 时跨端约 351 cyc，线程归属还依靠模型。 [~160cyc, 351cyc, 50→800] |
| tcgen05 commit | 单 kernel 不能混 group1/2，因此 group2 commit 等待 group1 MMA 的组合无法编译。 [2, 1, 1, 2] |
| tcgen05 commit | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

<a id="fence"></a>

## tcgen05 fence的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 fence | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 fence | TCGEN 与线程同步之间的排序、寄存器依赖和实际硬件编码。 [CUDA 13.2, nvcc 13.2.51]，[13.2, 13.2, 9.3, 9.7] |
| tcgen05 fence | 单 CTA 下三类排序载体、三种种子均未使省 fence 的错误显现，不构成可移植性证据。 [3, 3, 900-3000, 0.] |
| tcgen05 fence | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

<a id="wait"></a>

## tcgen05 wait的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 wait | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 wait | 分别检查 ld 与 st 的完成通道、scoreboard 和跨线程边界。 [CUDA 13.2]，[13.2, 580.105] |
| tcgen05 wait | 轻量读写未在本时序触发竞态，重 MMA 漏完成已有反例，不可证明普遍没有 hazard。 |
| tcgen05 wait | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

[每四条一组时改变 A/B 供数的结果](E20003-tcgen05-mma-issue-and-completion.md#operand-supply-by-form)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
