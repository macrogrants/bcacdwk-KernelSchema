# atomics：按拼法选择计量窗口

按是否消费返回值选择 atom 或 red。再对齐地址争用、数据类型和内存序；同地址的 warp 汇聚收益不能搬到独立地址。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#atom-global-add-f32) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## atomics：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-b712d8ceae1f"></a>`atom.global-warp-aggregate` | 实测 speedup 14 x | 原变体未单列测法 · 独立试验 f:atomics/M007 · event timing · 同地址整数加，静态统一地址 2966 µs、运行时统一地址 42821 µs。 | `get i:atom.global-warp-aggregate/merged` · memory_bandwidth.csv:44 |
| <a id="v-5571bff12eaf"></a>`atom.global.add.f32` · `ATOMG.E.ADD.STRONG.GPU` | 判词 latency 298-720 cyc（完成往返） | clock64 · 独立试验 f:atomics/M033 · clock64 dependency chain · 共享 atom 约 48 cyc，全局 red 背靠背发射约 48 cyc；全局 atom 的 RMW 往返在两次测量间为 298–720 cyc。 · f:atomics/M035 · clock64 + SASS · release 和 acq_rel 带外围 MEMBAR；相对 relaxed 约 2.07 倍，acquire 接近 relaxed。 | `get i:atom.global.add.f32/merged` · instruction_measured.csv:40 |
| <a id="v-225216243763"></a>`atom.global.add.f64` · `REDG.E.ADD.F64.RN` | 判词 correctness native | cuobjdump · 独立试验 f:atomics/M011 · SASS · 全局 f64 原子加反汇编有 RN，未出现 f32 的 FTZ 修饰。 | `get i:atom.global.add.f64/merged` · instruction_measured.csv:44 |
| <a id="v-3253f12947fe"></a>`atom.shared.add.f32` · `ATOMS.CAST.SPIN` | 判词 note cas-spin | cuobjdump · 独立试验 f:atomics/M009 · SASS · 共享 f32 加编成 CAS 自旋，共享 32 位整数加编成原生 ATOMS.ADD。 | `get i:atom.shared.add.f32/merged` · instruction_measured.csv:43 |
| <a id="v-fcd5cb5d16a6"></a>`red.global.add.bf16x2` · `REDG.E.ADD.BF16x2.RN` | 实测 throughput 2 x-elem-vs-f32 | timing · 独立试验 f:atomics/M021 · timing · 按元素，bf16x2 约为 f32 标量吞吐的 2 倍、f32x2 约 1.26 倍，标量 bf16 的 CAS 路径约慢 6.6 倍。 | `get i:red.global.add.bf16x2/merged` · instruction_measured.csv:42 |
| <a id="v-9014a1063a59"></a>`red.global.add.f16x2` · `REDG.E.ADD.F16x2.RN` | 实测 throughput 2 x-elem-vs-f32 | timing · 独立试验 f:atomics/M003 · compile probe · 半精度 x2 原子加要求 .noftz；f32 及其 x2 默认 FTZ。 · f:atomics/M022 · run · f16x2/bf16x2 要求 4 B、f32x2 要求 8 B 自然对齐，偏移错误在执行时报告。 | `get i:red.global.add.f16x2/merged` · instruction_measured.csv:41 |
| <a id="v-587683da4637"></a>`red.global.add.f32` · `REDG.E.ADD.F32.FTZ.RN` | 实测 throughput 1048 Gatom/s（独立工作）；实测 contention 1595 x-slower；实测 scope-effect 1 x | ncu+timing · 独立试验 f:atomics/M023 · timing · f32 red 的 8192、65536 独立槽分别约 1048、1041 Gatom/s。 | `get i:red.global.add.f32/merged` · instruction_measured.csv:39 |

## atomics：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-c70717942d0b"></a>`atom.global.add.f32 r0, [b], r1;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-atom) | rc=0 · 0040: ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU PT, R3, desc[UR4][R2.64], R7 · `a30a16498cd632b9` | rc=0 · 0040: ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU PT, R3, desc[UR4][R2.64], R7 · `bdeaaef3b0095ef0` | rc=0 · 0040: ATOMG.E.ADD.F32.FTZ.RN.STRONG.GPU PT, R3, desc[UR4][R2.64], R7 · `e3abccab6e1a1dfc` |
| <a id="v-0b3700fee06f"></a>`atom.global.add.f64 t, [b], c;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-atom) | rc=0 · 0040: ATOMG.E.ADD.F64.RN.STRONG.GPU PT, R2, desc[UR4][R2.64], R6 · `7fde83eedbde9f45` | rc=0 · 0040: ATOMG.E.ADD.F64.RN.STRONG.GPU PT, R2, desc[UR4][R2.64], R6 · `07d056ce3af2be0c` | rc=0 · 0040: ATOMG.E.ADD.F64.RN.STRONG.GPU PT, R2, desc[UR4][R2.64], R6 · `f497f7b541d3ec16` |
| <a id="v-5c3068f5aa90"></a>`atom.shared.add.f32 r0, [r1], r2;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-atom) | rc=0 · 0010: BSSY.RECONVERGENT B0, `(.L_x_0) &#124; 0050: LDS R4, [UR4] &#124; 0070: FADD R5, R4, UR5 &#124; 0080: ATOMS.CAST.SPIN P0, [R0], R4, R5 &#124; 0090: @!P0 BRA `(.L_x_1) &#124; 00a0: BSYNC.RECONVERGENT B0 · `814052e650fb52e6` | rc=0 · 0010: BSSY.RECONVERGENT B0, `(.L_x_0) &#124; 0050: LDS R4, [UR4] &#124; 0070: FADD R5, R4, UR5 &#124; 0080: ATOMS.CAST.SPIN P0, [R0], R4, R5 &#124; 0090: @!P0 BRA `(.L_x_1) &#124; 00a0: BSYNC.RECONVERGENT B0 · `0a5483919361ce60` | rc=0 · 0010: BSSY.RECONVERGENT B0, `(.L_x_0) &#124; 0050: LDS R4, [UR4] &#124; 0070: FADD R5, R4, UR5 &#124; 0080: ATOMS.CAST.SPIN P0, [R0], R4, R5 &#124; 0090: @!P0 BRA `(.L_x_1) &#124; 00a0: BSYNC.RECONVERGENT B0 · `4a8358d3598cb669` |

## atomics 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-4eb787870032"></a>全局 red 丢弃旧值，atom 返回旧值；SASS 分别为 REDG、ATOMG，共享内存用 ATOMS。 | cuobjdump SASS；SASS 静态检查 | `get f:atomics/M001` |
| <a id="v-4386bf25408f"></a>f16x2、bf16x2、v2.f32 向量规约分别生成专门的单条 REDG。 | SASS/compile；SASS 静态检查、编译可接受性 | `get f:atomics/M002` |
| <a id="v-101bbc15324f"></a>cta/gpu/sys 分别映射 STRONG.SM/GPU/SYS，受测 cluster 与 gpu 编码相同。 | SASS；SASS 静态检查 | `get f:atomics/M005` |
| <a id="v-71016b894b5e"></a>地址可静态证明一致时，编译器能在 warp 内聚合整数加、位操作与 min/max，再单发全局规约。 | SASS；SASS 静态检查 | `get f:atomics/M006` |
| <a id="v-362a5f79de97"></a>受测浮点加没有整数路径的 warp 聚合；竞争基准使用运行期地址。 | SASS + timing；SASS 静态检查、运行前后计时 | `get f:atomics/M008` |
| <a id="v-18771dbebf94"></a>共享 f32 加编成 CAS 自旋，共享 32 位整数加编成原生 ATOMS.ADD。 | SASS；SASS 静态检查 | `get f:atomics/M009` |
| <a id="v-b2b17092bfbb"></a>64 位全局整数加、极值及位操作有原生 REDG，交换及 CAS 有 ATOMG。 | SASS；SASS 静态检查 | `get f:atomics/M010` |
| <a id="v-da53c356f070"></a>全局 f64 原子加反汇编有 RN，未出现 f32 的 FTZ 修饰。 | SASS；SASS 静态检查 | `get f:atomics/M011` |
| <a id="v-50297070e7eb"></a>全局标量 f16/bf16 的原子加走 CAS 循环，双元素形式有专用指令。 | SASS；SASS 静态检查 | `get f:atomics/M012` |
| <a id="v-c4cad2114905"></a>共享 64 位整数加走 64 位 CAS 循环。 | SASS；SASS 静态检查 | `get f:atomics/M013` |
| <a id="v-ef2dc62ed6ff"></a>两个变体集在 ptxas 13.0.48/13.2.51 的反汇编一致；12.9 未能以 sm_103a 为目标。 | SASS diff；SASS 静态检查 · gpu=[sm_103a]，toolkit=[ptxas 13.0.48] | `get f:atomics/M014` |
| <a id="v-300398fa37e4"></a>release 和 acq_rel 带外围 MEMBAR；相对 relaxed 约 2.07 倍，acquire 接近 relaxed。 | clock64 + SASS；SASS 静态检查、clock64 计时 | `get f:atomics/M035` |

## atomics 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-ca7dd9de4dbd"></a>半精度 x2 原子加要求 .noftz；f32 及其 x2 默认 FTZ。 | compile probe；编译可接受性 | `get f:atomics/M003` |
| <a id="v-73d5fbf7ab2c"></a>FP32 双元素用 .v2.f32 向量操作数；半精度使用 x2 后缀。 | compile probe；编译可接受性 | `get f:atomics/M004` |
| <a id="v-e868fe1ccf8b"></a>同地址整数加，静态统一地址 2966 µs、运行时统一地址 42821 µs。 | event timing；运行前后计时 | `get f:atomics/M007` |
| <a id="v-13f555fd764c"></a>低竞争时丢弃旧值的 red 比返回旧值的 atom 快 1.5–1.7 倍。 | event timing；运行前后计时 · 完成往返 | `get f:atomics/M015` |
| <a id="v-d19bb7d3ee9d"></a>高竞争下同址串行化，red 与 atom 实测相近。 | timing；运行前后计时 | `get f:atomics/M016` |
| <a id="v-2fbd6c7dc33b"></a>全部竞争同址时，f32 加耗时约为整数加的 2.4 倍。 | timing；运行前后计时 | `get f:atomics/M017` |
| <a id="v-f516a0a96235"></a>一百万次随机 f32 累加，相对误差约 1e-5，摊到更多槽位减小误差。 | random mt19937 + double ref；随机输入/种子 | `get f:atomics/M018` |
| <a id="v-1b54423697a6"></a>浮点累加次序随调度变化，两次运行出现位级差异。 | repeated runs, multi-seed；随机输入/种子 | `get f:atomics/M019` |
| <a id="v-d34c64e27552"></a>半精度单槽 50 万次相加相对误差超过 0.6；top-2 每槽两次约 0.004。 | random ref；随机输入/种子 · [k=2] | `get f:atomics/M020` |
| <a id="v-65312cf56c17"></a>f16x2/bf16x2 要求 4 B、f32x2 要求 8 B 自然对齐，偏移错误在执行时报告。 | run；运行返回/正确性 · dimensions=[4B, 8B] | `get f:atomics/M022` |
| <a id="v-00b4853dd856"></a>f32 red 的 8192、65536 独立槽分别约 1048、1041 Gatom/s。 | timing；运行前后计时 · 独立工作 | `get f:atomics/M023` |
| <a id="v-3d5636740516"></a>同址浮点 red 的 L2 atomic ALU busy 为 0.18%，相邻分散地址为 34.8%，计数器显示累加在 L2 内完成。 | ncu；NCU 计数器 · timing=[ncu] | `get f:atomics/M025` |
| <a id="v-773e00736028"></a>全局原子加把 scope 从 gpu 缩到 cta，竞争测量比约 1.00。 | timing；运行前后计时 | `get f:atomics/M026` |
| <a id="v-baac0876cd36"></a>先在共享内存归约再每 block 写一次，全局集中竞争基准提速 f32 28 倍、整数约 110 倍。 | timing；运行前后计时 | `get f:atomics/M027` |
| <a id="v-bf545303945c"></a>两级归约的共享 CAS 使 f32 用时 1801 µs，整数约 6 µs。 | timing；运行前后计时 | `get f:atomics/M028` |
| <a id="v-d711aa2d25d6"></a>MoE top-2 相对误差，f32 scatter 与重排加约 3e-8、bf16x2 累加约 2e-3。 | random routing (std::shuffle) + double ref；随机输入/种子 · [k=2] | `get f:atomics/M029` |
| <a id="v-94b06de27af4"></a>T=4096、H=1024 的 top-2 scatter 四路径为 8.4–10.7 µs，最低为重排加。 | event timing；运行前后计时 · [k=2] | `get f:atomics/M030` |
| <a id="v-3097c3bb4002"></a>共享向全局的 cp.reduce.async.bulk 在该 scatter 比标量 f32 原子加快约 1.21 倍。 | timing；运行前后计时 | `get f:atomics/M031` |
| <a id="v-3fc304bb0df1"></a>双元素 bf16 scatter 相对 f32 标量快约 18%。 | timing；运行前后计时 | `get f:atomics/M032` |
| <a id="v-8cd0d6efe856"></a>跨 block 发布与获取传递随机数据，4000 轮和复核 2000 轮均未见可见性违规。 | random litmus；随机输入/种子 · workload=[block visibility, block message] | `get f:atomics/M036` |
| <a id="v-d8479c6b4c44"></a>单卡中 relaxed.sys 与 relaxed.gpu 的时延近似。 | timing；运行前后计时 | `get f:atomics/M037` |
| <a id="v-fccf6dfb8d5d"></a>一百万线程竞争一个地址时软件 CAS 超过重试上限，观察到无声丢更新；每线程重试约 8400 次。 | random ref；随机输入/种子 | `get f:atomics/M038` |
| <a id="v-3efd9fda7c41"></a>全竞争检验，原子 f32 加相对误差约 1e-5，拆成普通读加写约 1.0。 | negative control；负对照 | `get f:atomics/M039` |
| <a id="v-b543a347ed3e"></a>scatter 的错误索引和忽略权重分别使相对误差到 1.43、1.0，正确路径约 3e-8。 | negative control；负对照 | `get f:atomics/M040` |

## atomics 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-5b4be69b8c4b"></a>按元素，bf16x2 约为 f32 标量吞吐的 2 倍、f32x2 约 1.26 倍，标量 bf16 的 CAS 路径约慢 6.6 倍。 | timing；运行前后计时 | `get f:atomics/M021` |
| <a id="v-96281d39083e"></a>全竞争与分散地址的吞吐比约 1:1595；联合表另一次竞争扫描约 876 倍，见 reconcile_report.md:49。 | timing；运行前后计时 | `get f:atomics/M024` |
| <a id="v-eec000b37034"></a>两次时钟条件下 relaxed/acquire/release/acq_rel 分别为 304/312/705/711 与 721/729/1493/1502 cyc。 | clock64；clock64 计时 | `get f:atomics/M034` |

## atomics 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-d1519537778e"></a>共享 atom 约 48 cyc，全局 red 背靠背发射约 48 cyc；全局 atom 的 RMW 往返在两次测量间为 298–720 cyc。 | clock64 dependency chain；clock64 计时 · timing=[clock64] · 显式依赖链、背靠背、完成往返 | `get f:atomics/M033` |

## atom.global.add.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-f928012a7c7e"></a>`atom.global.add.f32` | 前期资料 PC 的 ADD.F32.FTZ.RN 与该外部原子整型 u32 不同。作者的 16-warp、1/32 个 cache lines 两组 ATOMG 约 4.7/55.7 cyc/SM admission；保留作整型负载对照。 | `atomic_issue.b300.r5；atomic_issue/probe/atomic.cu:50` · `get i:atom.global.add.f32/merged` |

## atom.global.add.f64 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-c48c48ea11ee"></a>`atom.global.add.f64` | 真实 1024 threads×nsm 的 u32 同址 thread-ops/ns 及 r5 独立地址返回型 u32 均未测 double。 | `atomic_issue/probe/atomic.cu:50；fullgpu.mechtree.m3.global_atomic` · `get i:atom.global.add.f64/merged` |

## atom.shared.add.f32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-df2c3ef84493"></a>`atom.shared.add.f32` | 外部单 CTA 的普通 shared u32 原子；本地 f32 反汇编 LDS/FADD/ATOMS.CAST.SPIN 有循环。仅可引其各自地址/类型。 | `atomic_issue/probe/atomic.cu:52；atomic_issue.b300.r1` · `get i:atom.shared.add.f32/merged` |
