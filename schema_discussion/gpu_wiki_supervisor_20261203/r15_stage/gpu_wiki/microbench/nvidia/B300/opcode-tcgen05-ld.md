# tcgen05 ld：按拼法选择计量窗口

区分发起一个 TMEM load、等待 load、以及将结果用于后续运算。shape、.xN、寄存器足迹都可能改变窗口。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#tcgen05-ld) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## tcgen05 ld：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-e7e29ac3ee9c"></a>`tcgen05.ld.16x256b.x32` | 实测 latency 293 cyc | 原变体未单列测法 · 独立试验 f:tcgen05_ld/M045 · L1 · 每线程同为 128 个寄存器时，32x32b.x128 为 101 cyc，16x256b.x32 为 293 cyc。 | `get i:tcgen05.ld.16x256b.x32/merged` · memory_bandwidth.csv:17 |
| <a id="v-16b4a90014d7"></a>`tcgen05.ld.32x32b.x128` | 实测 latency 101 cyc | 原变体未单列测法 · 独立试验 f:tcgen05_ld/M044 · L1 %clock64 dep chain · 32x32b 的依赖链含 wait::ld，x1/2/4/8/16/32/64/128 为 38/38/39/41/45/53/69/101 cyc。 | `get i:tcgen05.ld.32x32b.x128/merged` · memory_bandwidth.csv:16 |
| <a id="v-a9d1bd2e4b90"></a>`tcgen05.ld.32x32b.x8` | 实测 throughput 4.7 cyc/load（尾端等待） | 原变体未单列测法 · 独立试验 f:tcgen05_ld/M046 · L2 burst · 64 次 burst 末尾一次 wait，32x32b 的 x8/16/32/64/128 为 4.7/14/22/38/80 cyc/load。 · f:tcgen05_ld/M050 · L7 · 32x32b.x8 的 pack 对无 pack，吞吐为 8.2 对 4.7 cyc/load、时延为 45 对 41 cyc。 | `get i:tcgen05.ld.32x32b.x8/merged` · memory_bandwidth.csv:18 |
| <a id="v-cfa299787800"></a>`tcgen05.ld.32x32b` | 实测 bandwidth 1.8 TB/s/SM | 原变体未单列测法 · 独立试验 f:tcgen05_ld/M056 · L5 from M1 saturation · 4 warp 读约 888 B/cyc/SM，按该时钟约 1.80 TB/s/SM、148 SM 折算约 267 TB/s。 | `get i:tcgen05.ld.32x32b/merged` · memory_bandwidth.csv:15 |

## tcgen05 ld 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-19ed34a46121"></a>TMEM 读编为 LDTM；16x32bx2 形态拆两条，其余测试形态单条。 | cuobjdump --dump-sass；SASS 静态检查 · dimensions=[16x32] | `get f:tcgen05_ld/M001` |
| <a id="v-73787961205e"></a>16x32bx2 的两条 LDTM 分别服务前后半 warp，第二条使用半区偏移。 | SASS dump；SASS 静态检查 · dimensions=[16x32] | `get f:tcgen05_ld/M002` |
| <a id="v-4bd4a8206299"></a>32x32b 用基本 LDTM，16x64/128/256b 用对应 datapath 宽度修饰。 | SASS dump；SASS 静态检查 · dimensions=[32x32, 16x64, 16x128, 16x256] | `get f:tcgen05_ld/M003` |
| <a id="v-a61b394675f5"></a>.xN 选择宽度，pack 添加 PACK16BIT，带规约的读用 LDTM.STAT。 | SASS dump；SASS 静态检查 · dimensions=[16b] | `get f:tcgen05_ld/M004` |
| <a id="v-8716501bc8c0"></a>半区立即数 16 在 SASS 地址中体现为 +0x10，单位是列。 | SASS dump；SASS 静态检查 | `get f:tcgen05_ld/M005` |
| <a id="v-c2c1b1e90e61"></a>将 PTX 版本降至 8.8 后，对照 ptxas 12.9 和 13.2 的相关 LDTM 编码一致。 | P4 ptxas 12.9 vs 13.2 diff；编译可接受性 | `get f:tcgen05_ld/M007` |
| <a id="v-af47085c88ba"></a>寄存器数随形状分别为 num、2num、4num，合法最大 num 因此为 128、64、32。 | ptxas compile sweep；编译可接受性、参数扫量 · dimensions=[32x32, 16x64, 16x32, 16x128, 16x256] | `get f:tcgen05_ld/M015` |
| <a id="v-7cbcd9b694e5"></a>所有合法形状/num 均可带 pack::16b，结果寄存器数维持不变。 | ptxas packsweep；编译可接受性、参数扫量 · dimensions=[16b] | `get f:tcgen05_ld/M018` |
| <a id="v-f629a191619a"></a>PTX 8.8 的 ld.red 限 32x32b 或 16x32bx2，且 num 至少为 x2。 | ptxas sweep + spec；编译可接受性、参数扫量、与规格/库对照 · dimensions=[32x32, 16x32, 16x64, 128b, 256b] | `get f:tcgen05_ld/M021` |

## tcgen05 ld 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-bb034365c088"></a>-O0 和 -O3 的 LDTM 形态及条数一致。 | compile sweep A7；编译可接受性、参数扫量 | `get f:tcgen05_ld/M006` |
| <a id="v-137590875caa"></a>32x32b 中线程 L 的第 b 个寄存器来自行 L、列 base+b。 | cell-encoding fingerprint decode + random reverify (../ )；随机输入/种子、运行返回/正确性 · dimensions=[32x32] | `get f:tcgen05_ld/M008` |
| <a id="v-842ee5661591"></a>16x64b 行为 (L&gt;&gt;2)+8*(L&1)，列为 base+2b+((L&gt;&gt;1)&1)。 | fingerprint decode + random reverify；随机输入/种子、运行返回/正确性 · dimensions=[16x64, 2b] | `get f:tcgen05_ld/M009` |
| <a id="v-1c86c8558a96"></a>16x128b 的寄存器 2b+h 取行 (L&gt;&gt;2)+8h、列 base+4b+(L&3)。 | fingerprint decode + random reverify；随机输入/种子、运行返回/正确性 · dimensions=[16x128, 2b, 4b] | `get f:tcgen05_ld/M010` |
| <a id="v-30616ab7aff2"></a>16x256b 的寄存器 4b+2h+e 取行 (L&gt;&gt;2)+8h、列 base+8b+2*(L&3)+e。 | fingerprint decode + random reverify；随机输入/种子、运行返回/正确性 · dimensions=[16x256, 4b, 8b] | `get f:tcgen05_ld/M011` |
| <a id="v-369da5e06279"></a>16x32bx2 取行 L&15、列 base+off*(L&gt;&gt;4)+b。 | fingerprint decode + random reverify；随机输入/种子、运行返回/正确性 · dimensions=[16x32] | `get f:tcgen05_ld/M012` |
| <a id="v-146c77588e61"></a>形状里的 16 指 TMEM 行数，执行 .sync 的 warp 仍有 32 个线程。 | map decode；方法类别见本行报告方法/试验名 · [shape = 16, 2 threads] | `get f:tcgen05_ld/M013` |
| <a id="v-f4647285e7c6"></a>半区立即数的单位为列，1/4/64 偏移分别取对应列。 | random reverify；随机输入/种子、运行返回/正确性 · dimensions=[16x32] | `get f:tcgen05_ld/M014` |
| <a id="v-4c2099210cba"></a>每个 num 块占 W=shape_bits/32 个连续列；先排块，再排半区与列对。 | random reverify .x2/.x4 per shape；随机输入/种子、运行返回/正确性 · workload=[block ordering, block b, block by] | `get f:tcgen05_ld/M017` |
| <a id="v-9776a1ae14c2"></a>pack::16b 将两相邻列的低半字并入一个寄存器，覆盖列数加倍。 | D_pack tagged-halves probe；方法类别见本行报告方法/试验名 · dimensions=[16b] | `get f:tcgen05_ld/M019` |
| <a id="v-127116ee446c"></a>偶数列低 16 位放结果低半，奇数列低 16 位放结果高半。 | D_pack probe；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M020` |
| <a id="v-d33089b933cb"></a>ld.red 对每个 lane 自身的 num 列取极值，同时返回原读向量。 | H_red random data + host FP model；随机输入/种子、host/CPU 参考 | `get f:tcgen05_ld/M022` |
| <a id="v-a0cdc64109f9"></a>规约输出寄存器的预置值不影响结果。 | H_red REDIN=1；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M023` |
| <a id="v-79b9b3242518"></a>受测 u32/s32/f32 极值正确，f32 的 abs 在归约前应用，NaN 修饰控制传播。 | H_red random, 2 seeds；随机输入/种子 | `get f:tcgen05_ld/M024` |
| <a id="v-d6fe5e98913b"></a>带 red 的 xN 要求目的访问列按 num 对齐；普通 ld 未见同样约束。 | runtime L-extra；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M025` |
| <a id="v-98d07979ea77"></a>16x32bx2.red 的两半各自在自己的列区间内归约。 | random, 3 seeds (H_red x2red)；随机输入/种子 · dimensions=[16x32] | `get f:tcgen05_ld/M026` |
| <a id="v-03b365066665"></a>taddr 为 32 位，高 16 位表示 lane 基址、低 16 位表示列。 | E_addr probe + spec；与规格/库对照 | `get f:tcgen05_ld/M027` |
| <a id="v-9abd8e4bcb13"></a>warp w 默认访问 32w 至 32w+31 行，各 warp 可以传同一 alloc 基址。 | probe + spec §9.7.17.8.1；与规格/库对照 · workload=[Warp w, warp chunk, warp ID, warps pass] | `get f:tcgen05_ld/M029` |
| <a id="v-6574270b4ac9"></a>逐 lane 提供不同列时观测到全 warp 取 lane 0 的列，无运行错误。 | E5/E6 probe；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M030` |
| <a id="v-72885954efbc"></a>分配内未写列读到零；越分配界可静默读到其他内容。 | E3/N1 probe；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M031` |
| <a id="v-928b72f7d09a"></a>多次读之间省略逐条 wait，受测列循环与一次 x32 均正确。 | G6 random；随机输入/种子 | `get f:tcgen05_ld/M034` |
| <a id="v-bdf4ced599f8"></a>同线程 ld→st 无 wait 的 3 个种子均读到旧值，PTX 顺序保证仍需独立判断。 | G4；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M035` |
| <a id="v-fd91b36f5ea7"></a>同线程 st→ld 无 wait 的 3 个种子均看到新值，这只是该测试的观测。 | J3；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M036` |
| <a id="v-57de4896e2fc"></a>读出的值选择 MMA A 描述符，省略 wait::ld 的三个种子仍有 2048/2048 个结果正确。 | G3；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M037` |
| <a id="v-e673f9d7690b"></a>小 K=16 的 MMA→ld 对照中有无 after_thread_sync 均读对；时序样本不足以推广。 | J1, 5 runs each；方法类别见本行报告方法/试验名 · [K=16] | `get f:tcgen05_ld/M038` |
| <a id="v-8a4babd26ec2"></a>没有先行操作时 wait::ld 和 wait::st 都可返回。 | I3；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M040` |
| <a id="v-c977cd9ed912"></a>读和写分开追踪，wait::ld 与 wait::st 不能互换。 | I1 spec §9.7.17.6.2.1；与规格/库对照 · 完成往返 | `get f:tcgen05_ld/M041` |
| <a id="v-00b9ef2f0aa6"></a>commit 追踪 MMA/cp/shift，ld/st 的完成分别由 wait::ld/st 处理。 | G5 spec；与规格/库对照 · 完成往返 | `get f:tcgen05_ld/M043` |
| <a id="v-96ecfff44e17"></a>首批约 16–32 条较慢，正式矩阵使用预热后结果。 | L4；方法类别见本行报告方法/试验名 · 初次冷态 | `get f:tcgen05_ld/M048` |
| <a id="v-92faeba75743"></a>clock64 与 CUDA event 对照得到约 2.03 GHz。 | 未明示；原记录未给 · timing=[clock64, cudaEvent]，dimensions=[2.03 GHz] | `get f:tcgen05_ld/M055` |
| <a id="v-a78f4b9333b7"></a>只分配 32 列却读取列 200，可静默返回零或其他数据。 | N1；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M058` |
| <a id="v-027a19696d5d"></a>未调用 alloc 且以 taddr=0 发 ld 的这次测试读到零。 | N4；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M059` |
| <a id="v-8702cc67270c"></a>对已 dealloc 区域再发 ld 的测试超时。 | N5；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M060` |
| <a id="v-1092979ecd62"></a>只有半个 warp 走到 .aligned 的 ld，测试挂起。 | N9；方法类别见本行报告方法/试验名 · [32 lanes] | `get f:tcgen05_ld/M061` |
| <a id="v-0582500c9387"></a>另半 warp 已退出时该样本返回错误的列数据，未出现前一种挂起。 | N10, 3 runs；方法类别见本行报告方法/试验名 · dimensions=[32x32] | `get f:tcgen05_ld/M062` |
| <a id="v-d712a15bb430"></a>M=64 的 layout F 结果，32x32b 读出前 16 个 lane 有效、后 16 个为零。 | F8- mma m-tag probe；方法类别见本行报告方法/试验名 · [M=64]；dimensions=[32x32] | `get f:tcgen05_ld/M063` |
| <a id="v-5a870639ca76"></a>ld 的 .cta_group::1 修饰在汇编时报错，只能直接读本 CTA 的 TMEM。 | O1 syntax + architectural；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M064` |
| <a id="v-5c459d0b9ac3"></a>每 SM 共 512 列 TMEM，同驻留 CTA 以各自的 alloc 分配。 | M2 architectural；方法类别见本行报告方法/试验名 · [SM: 512] | `get f:tcgen05_ld/M065` |

## tcgen05 ld 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-264b59bbc08e"></a>每线程结果向量最多 128 个寄存器，256 个的组合汇编失败。 | ptxas sweep；编译可接受性、参数扫量 · dimensions=[16x128, 16x256] | `get f:tcgen05_ld/M016` |
| <a id="v-b4347557d874"></a>形状与 num 不属于允许矩阵时 ptxas 拒绝。 | N2/A；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M057` |

## tcgen05 ld 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-b129dc340830"></a>行基址加 16 时运行报告错位，加 32/64 可用；每线程映射还依赖 lane ID。 | E_addr probe；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M028` |
| <a id="v-644a958d3299"></a>b32 的 st→ld 随机往返保持全部 32 位。 | many roundtrip probes；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M032` |
| <a id="v-db571514daba"></a>没有 wait::ld 时寄存器真依赖的消费指令仍等到 LDTM 产出。 | G1 random, 3 seeds (0/1024 mismatch)；随机输入/种子 | `get f:tcgen05_ld/M033` |
| <a id="v-4e24a7238415"></a>wait::ld 等待该执行线程此前发出的全部 ld，.sync 需要 warp 参与。 | I2/G2 spec + G-consistent；与规格/库对照 | `get f:tcgen05_ld/M039` |
| <a id="v-7d58f9c41522"></a>32x32b 的依赖链含 wait::ld，x1/2/4/8/16/32/64/128 为 38/38/39/41/45/53/69/101 cyc。 | L1 %clock64 dep chain；clock64 计时 · dimensions=[32x32] · 显式依赖链 | `get f:tcgen05_ld/M044` |
| <a id="v-1aec3de629b1"></a>以 38 cyc 延迟除约 3.6 cyc 发射间隔推估可在途约 10 条读。 | L3；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M047` |
| <a id="v-452c3d6fa56c"></a>依赖读含 wait 约 36.9 cyc；写含 wait 的差分值约 15.4 cyc。 | L6, 3 runs；方法类别见本行报告方法/试验名 · 显式依赖链、完成往返 | `get f:tcgen05_ld/M049` |

## tcgen05 ld 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-095e9c4328a8"></a>另一 warp 并发执行 400 条 ld 时，本 warp 的 wait::ld 仍为约 7 cyc。 | I4, 3 runs；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M042` |
| <a id="v-479f63358c3f"></a>每线程同为 128 个寄存器时，32x32b.x128 为 101 cyc，16x256b.x32 为 293 cyc。 | L1；方法类别见本行报告方法/试验名 · dimensions=[32x32, 16x256] | `get f:tcgen05_ld/M045` |
| <a id="v-d6582cbfd000"></a>64 次 burst 末尾一次 wait，32x32b 的 x8/16/32/64/128 为 4.7/14/22/38/80 cyc/load。 | L2 burst；方法类别见本行报告方法/试验名 · dimensions=[32x32, 16x256] · 尾端等待 | `get f:tcgen05_ld/M046` |
| <a id="v-5caa364408c0"></a>32x32b.x8 的 pack 对无 pack，吞吐为 8.2 对 4.7 cyc/load、时延为 45 对 41 cyc。 | L7；方法类别见本行报告方法/试验名 · dimensions=[16b, 32x32] | `get f:tcgen05_ld/M050` |
| <a id="v-a020541fb10a"></a>32x32b.x8 的读内归约对普通读增加约 0.2 cyc。 | L8；方法类别见本行报告方法/试验名 · dimensions=[32x32] | `get f:tcgen05_ld/M051` |
| <a id="v-8d4c4c4c715d"></a>1/2/4 warp 各做 256 条 32x32b.x8 时每 warp 均约 1180 cyc。 | M1；方法类别见本行报告方法/试验名 · [4 warps, 32-lane]；workload=[warps each, warp reads]，dimensions=[32x32] | `get f:tcgen05_ld/M052` |
| <a id="v-7a6c4e386761"></a>与 MMA 并行时 TMEM 读 2.07 cyc/load，空闲及整数自旋对照为 4.54。 | M3；方法类别见本行报告方法/试验名 | `get f:tcgen05_ld/M053` |
| <a id="v-3f90540ef0c3"></a>与 cp 并行时读仍约 4.54 cyc/load，cp 的工作窗口覆盖读 burst。 | M4；方法类别见本行报告方法/试验名 · 尾端等待 | `get f:tcgen05_ld/M054` |
| <a id="v-8ed811c96b1a"></a>4 warp 读约 888 B/cyc/SM，按该时钟约 1.80 TB/s/SM、148 SM 折算约 267 TB/s。 | L5 from M1 saturation；方法类别见本行报告方法/试验名 · [4-warp]；workload=[warp saturation]，dimensions=[888 B] | `get f:tcgen05_ld/M056` |
