# tcgen05 commit：按拼法选择计量窗口

确认 commit 通知哪个 barrier、覆盖多少先前操作。循环中每次等待与末尾只等待一次的发射代价不同。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#tcgen05-commit) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 commit：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-1bd1755e1891"></a>`tcgen05.commit.cta_group::2.multicast` | 判词 semantics required | 原变体未单列测法 · 独立试验 f:tcgen05_commit/M032 · run 2-CTA cluster (E2/E3) · mask 1/2/3 各选 rank0/1/两者，每个被选者收到一次 · f:tcgen05_commit/M034 · run (E9) · 远端 follower 依赖通知时须 multicast，否则可一直等待 | `get i:tcgen05.commit.cta_group::2.multicast/merged` · sync_async.csv:45 |
| <a id="v-828ef06117ec"></a>`tcgen05.commit` | 实测 latency 44 cyc（背靠背）；实测 mma-release 160 cyc（完成往返）；判词 arrive-semantics deferred | 原变体未单列测法 · 独立试验 f:tcgen05_commit/M042 · clock64 min-over-50 (I1) · 空组背靠背提交约 44 cyc/commit，属于发起端计时 · 原变体未单列测法 · 独立试验 f:tcgen05_commit/M043 · clock64 (I4) · 单 CTA 的 M64N128K16 MMA 到 commit 再到 parity0 约 160 cyc · f:tcgen05_commit/M044 · clock64 (I2/I3/D6) · 两 CTA cluster 空组测试的提交者各 189/188/188 cyc，未分辨普通/组播/group2 差异 · 原变体未单列测法 · 独立试验 f:tcgen05_commit/M015 · controlled N-lane arrive count + true gating · 每个执行 lane 产生一次到达；初始化为 1 时应只由一个 leader 发提交 · f:tcgen05_commit/M019 · random GEMM (C5) · 到达延后到被跟踪运算完成，才能保证消费者读到完整结果 | `get i:tcgen05.commit/merged` · sync_async.csv:42、sync_async.csv:43、sync_async.csv:44 |

## tcgen05 commit：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-a9ff3c842f42"></a>`tcgen05.commit.cta_group::2.mbarrier::arrive::one.shared::cluster.multicast::cluster.b64 [r1],h1;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen-async-sync-operations-commit) | rc=255 · Instruction 'tcgen05.commit' not supported on .target 'sm_103'；Feature '.cta_group::2' not supported on .target 'sm_103' · `ae29c4602662c68b` | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x0080）；ULOP3.LUT @0x0040；ELECT @0x0050；UTCBAR.2CTA.MULTICAST @0x0060；BRA.U.ANY @0x0090 · `fea654bad37ddacd` | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x0080）；ULOP3.LUT @0x0040；ELECT @0x0050；UTCBAR.2CTA.MULTICAST @0x0060；BRA.U.ANY @0x0090 · `bed7e690e96df014` |

## tcgen05 commit 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-cac7e2496cbe"></a>group1/2 均可把 TCGEN 完成挂到一个 64 位 mbarrier，可选 cluster multicast | 编译可接受性；compile | `get f:tcgen05_commit/M001` |
| <a id="v-ec3bf5c79158"></a>group、cluster 地址限定和 multicast 的八种合法组合中，仅 multicast 须多传掩码 | 编译可接受性；compile | `get f:tcgen05_commit/M002` |
| <a id="v-c9de792a19da"></a>mbarrier::arrive::one 完成机制必填，未见另一种同名机制 | 编译可接受性；compile · 完成往返 | `get f:tcgen05_commit/M003` |
| <a id="v-e141f4fb3aca"></a>位宽固定 b64，省略或改小均被拒 | 编译可接受性；compile | `get f:tcgen05_commit/M004` |
| <a id="v-afc096208886"></a>发起线程此前 1/2/4 个独立累加器的 MMA 可用一次 commit 覆盖，随机 GEMM 正确 | 随机输入/种子；random GEMM + true mbar gating (B7) · 完成往返 | `get f:tcgen05_commit/M009` |
| <a id="v-af0abcb7783a"></a>cp 后 commit/wait 再喂 MMA，四种 BF16 随机输入各 8192/8192 | 随机输入/种子、逐元素/位对照；random round-trip (B4) · 完成往返 | `get f:tcgen05_commit/M010` |
| <a id="v-03e7bd63fdf1"></a>WS、稀疏、WS 稀疏及普通 MMA 的完成都可按同一 commit 通知 | 随机输入/种子；random GEMM (B3) | `get f:tcgen05_commit/M011` |
| <a id="v-b8d3fc8aa225"></a>覆盖先前操作以提交线程的程序顺序界定 | 随机输入/种子；random GEMM (B6, B7) · [single-thread] | `get f:tcgen05_commit/M012` |
| <a id="v-12fcd5f9802c"></a>MMA/cp 与 TMEM ld/st 的完成渠道分离，后者用对应 wait | 运行返回/正确性；run (B5, H4) | `get f:tcgen05_commit/M013` |
| <a id="v-b344fdbf6136"></a>探针时序不能区分 CTA 全体与单线程归属，作者按执行模型归给提交线程 | 运行前后计时；timing + model inference (B1) | `get f:tcgen05_commit/M014` |
| <a id="v-f97ecc98d3e8"></a>每个执行 lane 产生一次到达；初始化为 1 时应只由一个 leader 发提交 | 方法类别见本行报告方法/试验名；controlled N-lane arrive count + true gating · [single lane, 32 lanes, Single-lane] · 完成往返 | `get f:tcgen05_commit/M015` |
| <a id="v-ceae9a728719"></a>一个 commit 贡献一次到达，初始 2 或 4 分别须有同数 commit | 运行返回/正确性；run (C4) | `get f:tcgen05_commit/M016` |
| <a id="v-4680379b699b"></a>每代期待的计数应按提交方的实际贡献数设计 | 运行返回/正确性；run (C2) | `get f:tcgen05_commit/M017` |
| <a id="v-2dab30f77314"></a>新 barrier 首等 parity0，此后逐代翻转；新对象上等 parity1 会误当已完成 | 运行返回/正确性；run + calibration (C3) · [single-lane] · 完成往返 | `get f:tcgen05_commit/M018` |
| <a id="v-c7b0ae4c2edb"></a>到达延后到被跟踪运算完成，才能保证消费者读到完整结果 | 随机输入/种子；random GEMM (C5) | `get f:tcgen05_commit/M019` |
| <a id="v-f534be0c115e"></a>必须先初始化目标 mbarrier，未初始化即 commit 本例报错 | 负对照；negative-control (C1, K1) | `get f:tcgen05_commit/M020` |
| <a id="v-952e95189a6d"></a>已完成一次后可继续用于下代，消费者需切换 parity | 运行返回/正确性；run (C6/C7) | `get f:tcgen05_commit/M021` |
| <a id="v-9d00e2e598c8"></a>commit 按执行 lane 独立生效，无集体自动合并，整 warp 发会改变相位计数 | 方法类别见本行报告方法/试验名；controlled N-lane (F1) · [32 lanes, single lane] | `get f:tcgen05_commit/M022` |
| <a id="v-d44b085d7a8d"></a>其余 lane 跳过而被选 lane 提交符合所试供应库模式 | 运行返回/正确性；run (F2) · [Single-lane] | `get f:tcgen05_commit/M023` |
| <a id="v-f9530c7fbae8"></a>多个 warp 各由一名 leader 提交，公共对象初始 N 可汇集 N 个通知 | 随机输入/种子；random GEMM (F3) · [single-lane] | `get f:tcgen05_commit/M024` |
| <a id="v-03a7918ac410"></a>同 CTA 不同 warp 对同一共享对象的到达会累加 | 运行返回/正确性；run (F4) | `get f:tcgen05_commit/M025` |
| <a id="v-2036f0304dcd"></a>__syncthreads 约束线程会合，不能替代 MMA 完成后才发生的通知 | 运行返回/正确性；run (F5, H2) · 完成往返 | `get f:tcgen05_commit/M026` |
| <a id="v-7d3bc4ca3772"></a>在关联 MMA 后提交的随机对照全部正确 | 随机输入/种子；random GEMM (G1) | `get f:tcgen05_commit/M027` |
| <a id="v-0078d34187b0"></a>先发 commit 只能涵盖此前空组，后发 MMA 未被覆盖 | 运行返回/正确性；run (G2) | `get f:tcgen05_commit/M028` |
| <a id="v-cc0e6856ce1f"></a>即便没有 MMA，空 commit 也产生一次到达 | 运行返回/正确性；run (G3) | `get f:tcgen05_commit/M029` |
| <a id="v-b54b95cca32f"></a>commit 后的 MMA 属下一批，需新一次提交并正确切换相位 | 运行返回/正确性；run (G4) | `get f:tcgen05_commit/M030` |
| <a id="v-de8d262697fd"></a>普通非 multicast 只通知提交 CTA 的本地对象 | 运行返回/正确性；run (E1) | `get f:tcgen05_commit/M031` |
| <a id="v-c577d153ce3b"></a>mask 1/2/3 各选 rank0/1/两者，每个被选者收到一次 | 运行返回/正确性；run 2-CTA cluster (E2/E3) · [2-CTA] | `get f:tcgen05_commit/M032` |
| <a id="v-70741fa27acd"></a>提交者自身要在 mask 中才接收，无默认自包含 | 运行返回/正确性；run (E7) | `get f:tcgen05_commit/M033` |
| <a id="v-7a0c73a18f30"></a>零 mask 无接收端，此次未报告错误 | 运行返回/正确性；run (E4) | `get f:tcgen05_commit/M035` |
| <a id="v-12ac15e4bd5f"></a>置位超过实际 cluster 规模会报运行时错误 | 负对照；negative-control (E5/E6/E10, K5) | `get f:tcgen05_commit/M036` |
| <a id="v-786dc0e88c6a"></a>multicast 的目标 mbarrier 须让 cluster 可见 | 运行返回/正确性；run (E8) | `get f:tcgen05_commit/M037` |
| <a id="v-63533d7a158a"></a>此条对 group1 描述的本地语义须连同 M032 的 multicast 选址辨读 | 运行返回/正确性；run (D1) | `get f:tcgen05_commit/M038` |
| <a id="v-8b09aa3c0e69"></a>M256 双 CTA、mask3 的提交能正确覆盖 group2 MMA，随机 16384/16384 | 随机输入/种子；random GEMM (D2) · [M=256] · 完成往返 | `get f:tcgen05_commit/M040` |
| <a id="v-91e22696d40a"></a>没有真实 CTA 对的 group2 测例未正常完成，按 launch 支持条件核对 | 运行返回/正确性；run (D4) | `get f:tcgen05_commit/M041` |
| <a id="v-a3e04baa0f86"></a>200 次取最小的远端额外传播低于 globaltimer 分辨率，只能给上界 | GPU 全局时钟；globaltimer (I2/I3) | `get f:tcgen05_commit/M045` |
| <a id="v-61ea5c5081cb"></a>所测混用普通 arrive 和 commit 的组合没有按朴素相加方式完成，见 M050/M059 的不同条件 | 方法类别见本行报告方法/试验名；calibration control (H3) · 完成往返 | `get f:tcgen05_commit/M047` |
| <a id="v-2f112ee47a68"></a>commit 通知与 wait::ld/st 互不覆盖；先等 MMA 后仍须按合同等 load | 运行返回/正确性；run (H4) · 完成往返 | `get f:tcgen05_commit/M048` |
| <a id="v-b7e42527680a"></a>commit 跟踪完成，after_thread_sync 属可见性排序，不能把 fence 当完成计时 | 运行返回/正确性；run (H1) · 完成往返 | `get f:tcgen05_commit/M049` |
| <a id="v-a733be16341a"></a>来源还报组合到达可协同，必须与 M047/M059 的计数及 pending-tx 条件同查 | 运行返回/正确性；run (H5) · 完成往返 | `get f:tcgen05_commit/M050` |
| <a id="v-086109995591"></a>多个 warp 的 leader 对同一完成设施发出提交，功能正确；串行端口解释为时序推断 | clock64 计时、随机输入/种子；random GEMM + clock64 (J3) · 背靠背 | `get f:tcgen05_commit/M053` |
| <a id="v-f8830b8ad588"></a>目标地址须指向合法共享内存中的已初始化 barrier | 负对照；negative-control (K9) | `get f:tcgen05_commit/M055` |
| <a id="v-ed648482c642"></a>其他 lane 已退出时，由仍活着的单 lane 提交可完成 | 运行返回/正确性；run (K11) | `get f:tcgen05_commit/M056` |
| <a id="v-ba1ba751f81f"></a>8/16/32 个 lane 提交逐一对应 8/16/32 次到达，count=1 的单提交合同需单 lane | 方法类别见本行报告方法/试验名；controlled N-lane · [32 lanes, single lane] · 完成往返 | `get f:tcgen05_commit/M057` |
| <a id="v-f595d2b57746"></a>对同累加器覆盖的最多 64 次 MMA，在最后一次真实提交完成后观察到最后写入的结果 | 随机输入/种子；random GEMM · [single-lane] · 背靠背 | `get f:tcgen05_commit/M058` |
| <a id="v-dde28191e4a0"></a>目标仍有 expect_tx 未结清时本例 commit 报错，零待结字节的对照正常 | 负对照；negative-control (commit × expect_tx) · 完成往返 | `get f:tcgen05_commit/M059` |

## tcgen05 commit 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-034d18d74392"></a>ctaMask 为 16 位寄存器，第 i 位选 rank i；受测立即数或 32 位操作数不通过 | SASS 静态检查、编译可接受性；compile+SASS | `get f:tcgen05_commit/M005` |
| <a id="v-fb3b75aadee3"></a>SASS 核心 UTCBAR，双 CTA 与 multicast 分别编码，shared::cluster 本身不改码 | SASS 静态检查；SASS | `get f:tcgen05_commit/M006` |
| <a id="v-50895777e937"></a>一条 PTX commit 对应一条 UTCBAR | SASS 静态检查；SASS | `get f:tcgen05_commit/M007` |
| <a id="v-90d0aa6d4efc"></a>12.9/13.0/13.2 以同 PTX 生成相同 UTCBAR 变体，所测 12.8 工具不识此目标 | SASS 静态检查、编译可接受性；cross-ptxas SASS diff (A7_RESULTS) | `get f:tcgen05_commit/M008` |
| <a id="v-06f1818a4aa3"></a>mbarrier 存 SMEM，由 UTCBAR 单元写入完成通知 | SASS 静态检查、运行返回/正确性；SASS+run (J2) · 完成往返 | `get f:tcgen05_commit/M052` |

## tcgen05 commit 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-b083b81dbba9"></a>远端 follower 依赖通知时须 multicast，否则可一直等待 | 运行返回/正确性；run (E9) | `get f:tcgen05_commit/M034` |

## tcgen05 commit 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-a93557fda672"></a>同 kernel 的相关 TCGEN 指令需一致采用 group1 或 group2，混用 ptxas 拒绝 | 编译可接受性；compile (D3) | `get f:tcgen05_commit/M039` |

## tcgen05 commit 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-acd69c06a8e5"></a>空组背靠背提交约 44 cyc/commit，属于发起端计时 | clock64 计时；clock64 min-over-50 (I1) · 背靠背 | `get f:tcgen05_commit/M042` |
| <a id="v-c0d2c8a39aa0"></a>单 CTA 的 M64N128K16 MMA 到 commit 再到 parity0 约 160 cyc | clock64 计时；clock64 (I4) · [M64N128K16, single CTA] · 完成往返 | `get f:tcgen05_commit/M043` |
| <a id="v-12d83ee98c65"></a>两 CTA cluster 空组测试的提交者各 189/188/188 cyc，未分辨普通/组播/group2 差异 | clock64 计时；clock64 (I2/I3/D6) · [2-CTA] | `get f:tcgen05_commit/M044` |
| <a id="v-41a938c2c6ca"></a>多次 MMA 合批可少付约 44 cyc/次的提交开销 | clock64 计时；clock64 (I5) | `get f:tcgen05_commit/M046` |
| <a id="v-be31c209b1c1"></a>UTCBAR 约 44 cyc 发起后，后续 MMA 仍可异步发射 | 运行返回/正确性；run (J1) | `get f:tcgen05_commit/M051` |
| <a id="v-1891e5d0a0c1"></a>cluster 内连续提交约 67 cyc/commit，普通与 multicast 在所测配置一样 | clock64 计时；clock64 (J4) · 背靠背 | `get f:tcgen05_commit/M054` |

## tcgen05.commit.cta_group::2.multicast 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-35d335cff646"></a>`tcgen05.commit.cta_group::2.multicast` | 两张 SXM6 AC，空 commit 与 arrive 基线差 18.72/24.28，均 21.5 cycles，leader 自旋等待；这是匹配操作的不同应用窗。没有在飞 MMA 时才引用。 | `mechtree.w1.tensor.umma.commit.cta_group.2；原字段复核` · `get i:tcgen05.commit.cta_group::2.multicast/merged` |
