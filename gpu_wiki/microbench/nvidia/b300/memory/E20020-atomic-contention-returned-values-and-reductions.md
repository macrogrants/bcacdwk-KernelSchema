# E20020 原子争用、返回旧值与批量归约

1 个线程在 1,048,576 个地址间以原子返回旧值决定下一地址，测得 532.7 cyc。单独两次 clock64 RMW 测量范围为 298–720 cyc，受 DVFS 影响；另一系统汇总登记为 298–791 cyc。16 KiB bulk.add 的 5,890.88 GB/s 属批量 RMW 带宽。

**同址争用、独立地址与返回值参与寻址时分别测到什么？**

若消费返回旧值，依赖会包含 RMW 结果回程。共享 atom 约 48 cyc、全局 red 背靠背约 48 cyc 的两个观察分别是共享原子和丢弃返回值的连续发起。仅凭相近数字无法替代 532.7 cyc 的单线程全局返回链。

<a id="atomic-return"></a>

## 返回旧值与 RMW 往返

1 线程、1048576 地址、返回值参与下次寻址测 532.7 cyc。共享/全局、返回旧值与丢弃结果分开。专门测量的两次往返 298–720。另一系统汇总 298–791，逐条端点不可互换。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| atomics | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| atomics | 区分有返回、无返回、打包类型、内存层、作用域和地址争用。 [sm_103a, CUDA 13.2, ptxas 13.2.51, ncu 2026.1, compute_103a]，[32/64, 2, 10.3, 148 SM, 126.5MB, 13.2, 13.2, 2026.1] |
| atomics | 整 MoE scatter 约 5%、GEMM 约 73% 均引自外部资料，非此探针分段实测。 [~5%, ~73%] |
| atomics | 所试 B300 没有给出弱序违例的可重复观测，不能推导通用顺序保证。 |
| atomics | cluster 作用域汇编可对应 STRONG.GPU，但此项目没用真实 cluster 验证语义。 |
| atomics | 只有单卡，缺 NVLink 多卡 multicast reduce 实验。 |
| atomics | 成对 F16/BF16 原子形式要求 noftz，无法构成同指令的 FTZ 对照。 |
| atomics | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / ldst unit / atomic / contended throughput gatomics s | 1.57 实测 | — |
| SM / subpartition / ldst unit / atomic / contention penalty x | 485 实测 | — |
| SM / subpartition / ldst unit / atomic / global atomicadd serial latency cycles | 791 实测 | — |
| SM / subpartition / ldst unit / atomic / independent throughput gatomics s | 759.5 实测 | — |
| SM / subpartition / ldst unit / atomic / shared atomic gatomics per s | 9200 实测 | — |

[E20020 atomics · 依赖与结果时延](#atomics-dependency-latency) · [E20020 atomic · 测量与输入条件](#atomic-conditions)

<a id="atomic-contention-curve"></a>

## 直方图热点：同一地址有多少线程竞争？

C 表示每个地址的争用线程数。B300 全局原子的历史测量按 C 给出整组操作的吞吐，每秒十亿次（Gatom/s）。

| C（线程/地址） | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 | 4096 | 全部同址 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Gatom/s | 912 | 853 | 735 | 601 | 574 | 517 | 461 | 256 | 140 | 69 | 35 | 14 | 1.48 |

这条曲线没有附类型、launch 几何或具体计时边界。直方图知道 bin 数时还需知道各 bin 实际命中的线程数才能选档。若 `atomicAdd` 返回的旧值驱动下一次寻址，另读[有依赖的原子往返](#atomic-return)。丢弃旧值的 `red.global.add.f32` 及独立槽的吞吐各有自己的[指令与工况](#atomics-variants)。

<a id="atomics-variants"></a>

## atomics · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `atom.global.add.f32` | ATOMG.E.ADD.STRONG.GPU | 作者判读 latency=298-720 [cyc] |
| `atom.global.add.f64` | REDG.E.ADD.F64.RN | 作者判读 correctness=native [verdict] |
| `atom.global-warp-aggregate` | 作者未给 | speedup=14 x [x] |
| `atom.shared.add.f32` | ATOMS.CAST.SPIN | 作者判读 note=cas-spin [verdict] |
| `red.global.add.bf16x2` | REDG.E.ADD.BF16x2.RN | throughput=2 x-elem-vs-f32 [x-elem-vs-f32] |
| `red.global.add.f16x2` | REDG.E.ADD.F16x2.RN | throughput=2 x-elem-vs-f32 [x-elem-vs-f32] |
| `red.global.add.f32` | REDG.E.ADD.F32.FTZ.RN | throughput=1048 Gatom/s [Gatom/s] / contention=1595 x-slower [x-slower] / scope-effect=1 x [x] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `atom.global-warp-aggregate` | 实测 speedup 14 x | 旁证 · event timing · 同地址整数加，静态统一地址 2966 µs、运行时统一地址 42821 µs。 |
| `atom.global.add.f32` · `ATOMG.E.ADD.STRONG.GPU` | 作者判读 latency 298-720 cyc（完成往返） | clock64 · 独立试验 · clock64 dependency chain · 共享 atom 约 48 cyc，全局 red 背靠背发射约 48 cyc，全局 atom 的 RMW 往返在两次测量间为 298–720 cyc。 clock64 + SASS · release 和 acq_rel 带外围 MEMBAR，相对 relaxed 约 2.07 倍，acquire 接近 relaxed。 |
| `atom.global.add.f64` · `REDG.E.ADD.F64.RN` | 作者判读 correctness native | cuobjdump · 独立试验 · SASS · 全局 f64 原子加反汇编有 RN，未出现 f32 的 FTZ 修饰。 |
| `atom.shared.add.f32` · `ATOMS.CAST.SPIN` | 作者判读 note cas-spin | cuobjdump · 独立试验 · SASS · 共享 f32 加编成 CAS 自旋，共享 32 位整数加编成原生 ATOMS.ADD。 |
| `red.global.add.bf16x2` · `REDG.E.ADD.BF16x2.RN` | 实测 throughput 2 x-elem-vs-f32 | timing · 独立试验 · timing · 按元素，bf16x2 约为 f32 标量吞吐的 2 倍、f32x2 约 1.26 倍，标量 bf16 的 CAS 路径约慢 6.6 倍。 |
| `red.global.add.f16x2` · `REDG.E.ADD.F16x2.RN` | 实测 throughput 2 x-elem-vs-f32 | timing · 独立试验 · compile probe · 半精度 x2 原子加要求 .noftz，f32 及其 x2 默认 FTZ。 run · f16x2/bf16x2 要求 4 B、f32x2 要求 8 B 自然对齐，偏移错误在执行时报告。 |
| `red.global.add.f32` · `REDG.E.ADD.F32.FTZ.RN` | 实测 throughput 1048 Gatom/s（独立工作），实测 contention 1595 x-slower，实测 scope-effect 1 x | ncu+timing · 独立试验 · timing · f32 red 的 8192、65536 独立槽分别约 1048、1041 Gatom/s。 |

<a id="atomics"></a>

## atomics：按拼法选择计量窗口

按是否消费返回值选择 atom 或 red。 再对齐地址争用、数据类型和内存序，同地址的 warp 汇聚收益不能搬到独立地址。

<a id="atomics-assembly-targets"></a>

## atomics：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `atom.global.add.f32 r0, [b], r1;`<br>exact form | rc=0 · 0040: ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU PT, R3, desc[UR4][R2.64], R7 | rc=0 · 0040: ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU PT, R3, desc[UR4][R2.64], R7 | rc=0 · 0040: ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU PT, R3, desc[UR4][R2.64], R7 |
| `atom.global.add.f64 t, [b], c;`<br>exact form | rc=0 · 0040: ATOMG.E.ADD.F64.RN.STRONG.GPU PT, R2, desc[UR4][R2.64], R6 | rc=0 · 0040: ATOMG.E.ADD.F64.RN.STRONG.GPU PT, R2, desc[UR4][R2.64], R6 | rc=0 · 0040: ATOMG.E.ADD.F64.RN.STRONG.GPU PT, R2, desc[UR4][R2.64], R6 |
| `atom.shared.add.f32 r0, [r1], r2;`<br>exact form | rc=0 · 0010: BSSY.RECONVERGENT B0, `(.L_x_0) &#124; 0050: LDS R4, [UR4] &#124; 0070: FADD R5, R4, UR5 &#124; 0080: ATOMS.CAST.SPIN P0, [R0], R4, R5 &#124; 0090: @!P0 BRA `(.L_x_1) &#124; 00a0: BSYNC.RECONVERGENT B0 | rc=0 · 0010: BSSY.RECONVERGENT B0, `(.L_x_0) &#124; 0050: LDS R4, [UR4] &#124; 0070: FADD R5, R4, UR5 &#124; 0080: ATOMS.CAST.SPIN P0, [R0], R4, R5 &#124; 0090: @!P0 BRA `(.L_x_1) &#124; 00a0: BSYNC.RECONVERGENT B0 | rc=0 · 0010: BSSY.RECONVERGENT B0, `(.L_x_0) &#124; 0050: LDS R4, [UR4] &#124; 0070: FADD R5, R4, UR5 &#124; 0080: ATOMS.CAST.SPIN P0, [R0], R4, R5 &#124; 0090: @!P0 BRA `(.L_x_1) &#124; 00a0: BSYNC.RECONVERGENT B0 |

<a id="atomics-machine-code"></a>

## atomics · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 全局 red 丢弃旧值，atom 返回旧值，SASS 分别为 REDG、ATOMG，共享内存用 ATOMS。 | cuobjdump SASS，SASS 静态检查 |
| f16x2、bf16x2、v2.f32 向量规约分别生成专门的单条 REDG。 | SASS/compile，SASS 静态检查、编译可接受性 |
| cta/gpu/sys 分别映射 STRONG.SM/GPU/SYS，受测 cluster 与 gpu 编码相同。 | SASS，SASS 静态检查 |
| 地址可静态证明一致时，编译器能在 warp 内聚合整数加、位操作与 min/max，再单发全局规约。 | SASS，SASS 静态检查 |
| 受测浮点加没有整数路径的 warp 聚合，竞争基准使用运行期地址。 | SASS + timing，SASS 静态检查、运行前后计时 |
| 共享 f32 加编成 CAS 自旋，共享 32 位整数加编成原生 ATOMS.ADD。 | SASS，SASS 静态检查 |
| 64 位全局整数加、极值及位操作有原生 REDG，交换及 CAS 有 ATOMG。 | SASS，SASS 静态检查 |
| 全局 f64 原子加反汇编有 RN，未出现 f32 的 FTZ 修饰。 | SASS，SASS 静态检查 |
| 全局标量 f16/bf16 的原子加走 CAS 循环，双元素形式有专用指令。 | SASS，SASS 静态检查 |
| 共享 64 位整数加走 64 位 CAS 循环。 | SASS，SASS 静态检查 |
| 两个变体集在 ptxas 13.0.48/13.2.51 的反汇编一致，12.9 未能以 sm_103a 为目标。 | SASS diff，SASS 静态检查 · gpu=[sm_103a]，toolkit=[ptxas 13.0.48] |
| release 和 acq_rel 带外围 MEMBAR，相对 relaxed 约 2.07 倍，acquire 接近 relaxed。 | clock64 + SASS，SASS 静态检查、clock64 计时 |

<a id="atomics-operands-and-participants"></a>

## atomics · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 半精度 x2 原子加要求 .noftz，f32 及其 x2 默认 FTZ。 | compile probe，编译可接受性 |
| FP32 双元素用 .v2.f32 向量操作数，半精度使用 x2 后缀。 | compile probe，编译可接受性 |
| 同地址整数加，静态统一地址 2966 µs、运行时统一地址 42821 µs。 | event timing，运行前后计时 |
| 低竞争时丢弃旧值的 red 比返回旧值的 atom 快 1.5–1.7 倍。 | event timing，运行前后计时 · 完成往返 |
| 高竞争下同址串行化，red 与 atom 实测相近。 | timing，运行前后计时 |
| 全部竞争同址时，f32 加耗时约为整数加的 2.4 倍。 | timing，运行前后计时 |
| 一百万次随机 f32 累加，相对误差约 1e-5，摊到更多槽位减小误差。 | random mt19937 + double ref，随机输入/种子 |
| 浮点累加次序随调度变化，两次运行出现位级差异。 | repeated runs, multi-seed，随机输入/种子 |
| 半精度单槽 50 万次相加相对误差超过 0.6，top-2 每槽两次约 0.004。 | random ref，随机输入/种子 · [k=2] |
| f16x2/bf16x2 要求 4 B、f32x2 要求 8 B 自然对齐，偏移错误在执行时报告。 | run，运行返回/正确性 · dimensions=[4B, 8B] |
| f32 red 的 8192、65536 独立槽分别约 1048、1041 Gatom/s。 | timing，运行前后计时 · 独立工作 |
| 同址浮点 red 的 L2 atomic ALU busy 为 0.18%，相邻分散地址为 34.8%，计数器显示累加在 L2 内完成。 | ncu，NCU 计数器 · timing=[ncu] |
| 全局原子加把 scope 从 gpu 缩到 cta，竞争测量比约 1.00。 | timing，运行前后计时 |
| 先在共享内存归约再每 block 写一次，全局集中竞争基准提速 f32 28 倍、整数约 110 倍。 | timing，运行前后计时 |
| 两级归约的共享 CAS 使 f32 用时 1801 µs，整数约 6 µs。 | timing，运行前后计时 |
| MoE top-2 相对误差，f32 scatter 与重排加约 3e-8、bf16x2 累加约 2e-3。 | random routing (std::shuffle) + double ref，随机输入/种子 · [k=2] |
| T=4096、H=1024 的 top-2 scatter 四路径为 8.4–10.7 µs，最低为重排加。 | event timing，运行前后计时 · [k=2] |
| 共享向全局的 cp.reduce.async.bulk 在该 scatter 比标量 f32 原子加快约 1.21 倍。 | timing，运行前后计时 |
| 双元素 bf16 scatter 相对 f32 标量快约 18%。 | timing，运行前后计时 |
| 跨 block 发布与获取传递随机数据，4000 轮和复核 2000 轮均未见可见性违规。 | random litmus，随机输入/种子 · workload=[block visibility, block message] |
| 单卡中 relaxed.sys 与 relaxed.gpu 的时延近似。 | timing，运行前后计时 |
| 一百万线程竞争一个地址时软件 CAS 超过重试上限，观察到无声丢更新，每线程重试约 8400 次。 | random ref，随机输入/种子 |
| 全竞争检验，原子 f32 加相对误差约 1e-5，拆成普通读加写约 1.0。 | negative control，负对照 |
| scatter 的错误索引和忽略权重分别使相对误差到 1.43、1.0，正确路径约 3e-8。 | negative control，负对照 |

<a id="atomics-issue-rate"></a>

## atomics · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 按元素，bf16x2 约为 f32 标量吞吐的 2 倍、f32x2 约 1.26 倍，标量 bf16 的 CAS 路径约慢 6.6 倍。 | timing，运行前后计时 |
| 全竞争与分散地址的吞吐比约 1:1595，联合表另一次竞争扫描约 876 倍。 | timing，运行前后计时 |
| 两次时钟条件下 relaxed/acquire/release/acq_rel 分别为 304/312/705/711 与 721/729/1493/1502 cyc。 | clock64，clock64 计时 |

<a id="atomics-dependency-latency"></a>

## atomics · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 共享 atom 约 48 cyc，全局 red 背靠背发射约 48 cyc，全局 atom 的 RMW 往返在两次测量间为 298–720 cyc。 | clock64 dependency chain，clock64 计时 · timing=[clock64] · 显式依赖链、背靠背、完成往返 |

<a id="atomics-independent-controls"></a>

## atom.global.add.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `atom.global.add.f32` | 早期指令采样 的 ADD.F32.FTZ.RN 与该外部原子整型 u32 不同。 作者的 16-warp、1/32 个 cache lines 两组 ATOMG 约 4.7/55.7 cyc/SM admission，保留作整型负载对照。 |
| `atom.global.add.f64` | 真实 1024 threads×nsm 的 u32 同址 thread-ops/ns 及 r5 独立地址返回型 u32 均未测 double。 |
| `atom.shared.add.f32` | 外部单 CTA 的普通 shared u32 原子，本地 f32 反汇编 LDS/FADD/ATOMS.CAST.SPIN 有循环。 仅可引其各自地址/类型。 |

<a id="atomic-conditions"></a>

## atomic · 测量与输入条件

先定位返回形式、争用地址数及数据步长。 带宽、每秒原子操作及有效元素率各有独立分母。

共同输入：稀疏性=dense。

固定条件：工况未给具体计时边界，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| red.global.add.bf16x2(ATOM.E.ADD.BF16) · ["ATOM.E.ADD.BF16"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=256，iters=64，格式=bf16x2(2x2B packed)，访问模式=contention C=256 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 122.628；Gatom_s (Gatom/s) = 30.657；Gelem_s (Gelem/s) = 61.314；争用度 (count) = 256；争用下的原子率 (Gatom/s) = 30.657 | — |
| cp.reduce.async.bulk.add.f32(UBLKRED.G.S.ADD.F32.RN) · ["UBLKRED.G.S.ADD.F32.RN"] · SMEM→global(RMW reduce) / DRAM / reduce(2x RMW traffic) / default · grid=592，block=256，tile_bytes=16384，nTiles=64，格式=f32(4B)，访问模式=bulk async reduce shared→global，对齐=16B，执行单元=TMA/bulk-reduce engine | 事务大小 (B) = 16384；带宽 (GB/s) = 5890.88 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=1，iters=64，格式=f32(4B)，访问模式=contention C=1 (max-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2.6；Gatom_s (Gatom/s) = 0.65；Gelem_s (Gelem/s) = 0.65；争用度 (count) = 1；争用下的原子率 (Gatom/s) = 0.65 | — |
| atom.shared.add.f32(ATOMS.CAST.SPIN) · ["ATOMS.CAST.SPIN"] · SMEM RMW / SMEM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=256，iters=64，格式=f32(4B)，访问模式=contention C=256 (partial)，对齐=4B，执行单元=SMEM-atomic-unit | 事务大小 (B) = 4；带宽 (GB/s) = 4299.348；Gatom_s (Gatom/s) = 1074.837；Gelem_s (Gelem/s) = 1074.837；争用度 (count) = 256；争用下的原子率 (Gatom/s) = 1074.837 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=1024，iters=64，格式=f32(4B)，访问模式=contention C=1024 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 457.516；Gatom_s (Gatom/s) = 114.379；Gelem_s (Gelem/s) = 114.379；争用度 (count) = 1024；争用下的原子率 (Gatom/s) = 114.379 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=8，iters=64，格式=f32(4B)，访问模式=contention C=8 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 20.752；Gatom_s (Gatom/s) = 5.188；Gelem_s (Gelem/s) = 5.188；争用度 (count) = 8；争用下的原子率 (Gatom/s) = 5.188 | — |
| red.global.add.f16x2(ATOM.E.ADD.F16) · ["ATOM.E.ADD.F16"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=1，iters=64，格式=f16x2(2x2B packed)，访问模式=contention C=1 (max-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2.6；Gatom_s (Gatom/s) = 0.65；Gelem_s (Gelem/s) = 1.3；争用度 (count) = 1；争用下的原子率 (Gatom/s) = 0.65 | — |
| red.global.add.f16x2(ATOM.E.ADD.F16) · ["ATOM.E.ADD.F16"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=151552，iters=64，格式=f16x2(2x2B packed)，访问模式=contention C=151552 (no-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2145.868；Gatom_s (Gatom/s) = 536.467；Gelem_s (Gelem/s) = 1072.934；争用度 (count) = 151552；争用下的原子率 (Gatom/s) = 536.467 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default，接近平稳吞吐 · grid=592，block=256，contenders=151552，distinct_addrs_C=65536，iters=64，格式=f32(4B)，访问模式=contention C=65536 (no-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2278.976；Gatom_s (Gatom/s) = 569.744；Gelem_s (Gelem/s) = 569.744；争用度 (count) = 65536；争用下的原子率 (Gatom/s) = 569.744 | — |
| atom.global.add.f32(ATOMG) · ["ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=151552，iters=64，格式=f32(4B)，访问模式=contention C=151552 (no-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2161.168；Gatom_s (Gatom/s) = 540.292；Gelem_s (Gelem/s) = 540.292；争用度 (count) = 151552；争用下的原子率 (Gatom/s) = 540.292 | — |
| atom.global.add.f32(ATOMG) · ["ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=1，iters=64，格式=f32(4B)，访问模式=contention C=1 (max-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2.6；Gatom_s (Gatom/s) = 0.65；Gelem_s (Gelem/s) = 0.65；争用度 (count) = 1；争用下的原子率 (Gatom/s) = 0.65 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=256，iters=64，格式=f32(4B)，访问模式=contention C=256 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 122.9；Gatom_s (Gatom/s) = 30.725；Gelem_s (Gelem/s) = 30.725；争用度 (count) = 256；争用下的原子率 (Gatom/s) = 30.725 | — |
| cp.reduce.async.bulk.add.f32(UBLKRED.G.S.ADD.F32.RN) · ["UBLKRED.G.S.ADD.F32.RN"] · SMEM→global(RMW reduce) / DRAM / reduce(2x RMW traffic) / default · grid=592，block=256，tile_bytes=4096，nTiles=64，格式=f32(4B)，访问模式=bulk async reduce shared→global，对齐=16B，执行单元=TMA/bulk-reduce engine | 事务大小 (B) = 4096；带宽 (GB/s) = 4806.41 | — |
| atom.global.add.f32(ATOMG) · ["ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic / default · 线程=1，single_thread_dep_chain=True，N_addr=1048576，格式=f32(4B)，访问模式=dependency-chain(return feeds next addr)，对齐=natural，执行单元=LSU | 返回延迟 (cyc) = 532.7 | — |
| red.global.add.bf16x2(ATOM.E.ADD.BF16) · ["ATOM.E.ADD.BF16"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=151552，iters=64，格式=bf16x2(2x2B packed)，访问模式=contention C=151552 (no-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2168.9；Gatom_s (Gatom/s) = 542.225；Gelem_s (Gelem/s) = 1084.45；争用度 (count) = 151552；争用下的原子率 (Gatom/s) = 542.225 | — |
| atom.shared.add.f32(ATOMS.CAST.SPIN) · ["ATOMS.CAST.SPIN"] · SMEM RMW / SMEM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=1，iters=64，格式=f32(4B)，访问模式=contention C=1 (max-contention)，对齐=4B，执行单元=SMEM-atomic-unit | 事务大小 (B) = 4；带宽 (GB/s) = 50.556；Gatom_s (Gatom/s) = 12.639；Gelem_s (Gelem/s) = 12.639；争用度 (count) = 1；争用下的原子率 (Gatom/s) = 12.639 | — |
| atom.shared.add.f32(ATOMS.CAST.SPIN) · ["ATOMS.CAST.SPIN"] · SMEM RMW / SMEM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=4，iters=64，格式=f32(4B)，访问模式=contention C=4 (partial)，对齐=4B，执行单元=SMEM-atomic-unit | 事务大小 (B) = 4；带宽 (GB/s) = 214.396；Gatom_s (Gatom/s) = 53.599；Gelem_s (Gelem/s) = 53.599；争用度 (count) = 4；争用下的原子率 (Gatom/s) = 53.599 | — |
| red.global.add.bf16x2(ATOM.E.ADD.BF16) · ["ATOM.E.ADD.BF16"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=1，iters=64，格式=bf16x2(2x2B packed)，访问模式=contention C=1 (max-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2.6；Gatom_s (Gatom/s) = 0.65；Gelem_s (Gelem/s) = 1.3；争用度 (count) = 1；争用下的原子率 (Gatom/s) = 0.65 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=2，iters=64，格式=f32(4B)，访问模式=contention C=2 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 5.196；Gatom_s (Gatom/s) = 1.299；Gelem_s (Gelem/s) = 1.299；争用度 (count) = 2；争用下的原子率 (Gatom/s) = 1.299 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=4，iters=64，格式=f32(4B)，访问模式=contention C=4 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 10.388；Gatom_s (Gatom/s) = 2.597；Gelem_s (Gelem/s) = 2.597；争用度 (count) = 4；争用下的原子率 (Gatom/s) = 2.597 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=32，iters=64，格式=f32(4B)，访问模式=contention C=32 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 61.496；Gatom_s (Gatom/s) = 15.374；Gelem_s (Gelem/s) = 15.374；争用度 (count) = 32；争用下的原子率 (Gatom/s) = 15.374 | — |
| atom.shared.add.f32(ATOMS.CAST.SPIN) · ["ATOMS.CAST.SPIN"] · SMEM RMW / SMEM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=32，iters=64，格式=f32(4B)，访问模式=contention C=32 (partial)，对齐=4B，执行单元=SMEM-atomic-unit | 事务大小 (B) = 4；带宽 (GB/s) = 1544.48；Gatom_s (Gatom/s) = 386.12；Gelem_s (Gelem/s) = 386.12；争用度 (count) = 32；争用下的原子率 (Gatom/s) = 386.12 | — |
| red.global.add.f16x2(ATOM.E.ADD.F16) · ["ATOM.E.ADD.F16"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=256，iters=64，格式=f16x2(2x2B packed)，访问模式=contention C=256 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 122.452；Gatom_s (Gatom/s) = 30.613；Gelem_s (Gelem/s) = 61.226；争用度 (count) = 256；争用下的原子率 (Gatom/s) = 30.613 | — |
| atom.global.add.f32(ATOMG) · ["ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=256，iters=64，格式=f32(4B)，访问模式=contention C=256 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 122.576；Gatom_s (Gatom/s) = 30.644；Gelem_s (Gelem/s) = 30.644；争用度 (count) = 256；争用下的原子率 (Gatom/s) = 30.644 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default，接近平稳吞吐 · grid=592，block=256，contenders=151552，distinct_addrs_C=151552，iters=64，格式=f32(4B)，访问模式=contention C=151552 (no-contention)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 2274.7；Gatom_s (Gatom/s) = 568.675；Gelem_s (Gelem/s) = 568.675；争用度 (count) = 151552；争用下的原子率 (Gatom/s) = 568.675 | — |
| cp.reduce.async.bulk.add.f32(UBLKRED.G.S.ADD.F32.RN) · ["UBLKRED.G.S.ADD.F32.RN"] · SMEM→global(RMW reduce) / DRAM / reduce(2x RMW traffic) / default · grid=592，block=256，tile_bytes=8192，nTiles=64，格式=f32(4B)，访问模式=bulk async reduce shared→global，对齐=16B，执行单元=TMA/bulk-reduce engine | 事务大小 (B) = 8192；带宽 (GB/s) = 5449.06 | — |
| red.global.add.f32(REDG) · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU"] · reg→L2/DRAM RMW / L2/DRAM / atomic/RMW(2x traffic) / default · grid=592，block=256，contenders=151552，distinct_addrs_C=4096，iters=64，格式=f32(4B)，访问模式=contention C=4096 (partial)，对齐=4B，执行单元=LSU/L2-ALU | 事务大小 (B) = 4；带宽 (GB/s) = 1482.172；Gatom_s (Gatom/s) = 370.543；Gelem_s (Gelem/s) = 370.543；争用度 (count) = 4096；争用下的原子率 (Gatom/s) = 370.543 | — |

<a id="atomic-missing-fields"></a>

## atomic · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| red.global.add.bf16x2(ATOM.E.ADD.BF16)、red.global.add.f32(REDG)、atom.shared.add.f32(ATOMS.CAST.SPIN)、red.global.add.f16x2(ATOM.E.ADD.F16)、atom.global.add.f32(ATOMG) | latency_cyc、occupancy_pct、sector_util_pct 为 null | 23 |
| cp.reduce.async.bulk.add.f32(UBLKRED.G.S.ADD.F32.RN) | conflict、latency_cyc、occupancy_pct、sector_util_pct 为 null | 3 |
| atom.global.add.f32(ATOMG) | bw_gbps、conflict、occupancy_pct、sector_util_pct、txn_bytes 为 null | 1 |

## 相关实验与规格

[TMA gather4 与 scatter](E20022-tensor-memory-accelerator-gather-and-scatter.md) · [按字段看极值、覆盖数与重复观测](../measurement/E20053-probe-family-maxima-coverage-and-repeat-observations.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [依赖、发射、差分与负对照](../measurement/E20050-dependency-chain-and-independent-issue-windows.md#independent-controls)
