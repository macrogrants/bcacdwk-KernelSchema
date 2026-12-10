# SMEM 到 TMEM 的搬运：按拼法选择计量窗口

按源 SMEM descriptor、TMEM 列布局、指令形态和在途数选行。用 TS 供给 MMA 时应把这条拷贝的节奏计入。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](memory.md#tcgen05-cp) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## SMEM 到 TMEM 的搬运：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-5bdb7db88293"></a>`tcgen05.cp.128x256b` | 实测 bandwidth 18.5 TB/s；实测 latency 142 cyc（完成往返）；实测 effective-bw 59.8 B/cyc | 原变体未单列测法 · 独立试验 f:tcgen05_cp/M044 · CUDA event timing (j3_aggregate_bw) · 148 SM、每 SM 1/2/4 warp 的整卡值分别约 14.6/18.0/18.6 TB/s。 · f:tcgen05_cp/M045 · clock64 (k_multiwarp) · 同 SM 的 1/2/4 warp 共耗 4540/4688/8403 cyc，两 warp 可并发。 · 原变体未单列测法 · 独立试验 f:tcgen05_cp/M038 · clock64 (cp_complete) · 单次从 cp 到 commit 通知的完成时延约 142–144 cyc。 · 原变体未单列测法 · 独立试验 f:tcgen05_cp/M040 · clock64 (cp_complete) · 单 warp 单 SM 的 128x256b、128x128b、4x256b 分别为 59.8/29.9/1.9 B/cyc。 | `get i:tcgen05.cp.128x256b/merged` · memory_bandwidth.csv:21、memory_bandwidth.csv:22、memory_bandwidth.csv:23 |
| <a id="v-417e1482cabe"></a>`tcgen05.cp.32x128b.warpx4` | 实测 bandwidth-saving 4 x | 原变体未单列测法 · 独立试验 f:tcgen05_cp/M043 · ncu · 四路多播的 SMEM 读取量约为四份独立读的四分之一，参见同族 M012 的计数器。 | `get i:tcgen05.cp.32x128b.warpx4/merged` · memory_bandwidth.csv:24 |
| <a id="v-f48bb9185865"></a>`tcgen05.cp` | 判词 completion-latency 142-144 cyc | 原变体未单列测法 · 独立试验 f:tcgen05_cp/M038 · clock64 (cp_complete) · 单次从 cp 到 commit 通知的完成时延约 142–144 cyc。 | `get i:tcgen05.cp/merged` · sync_async.csv:56 |

## SMEM 到 TMEM 的搬运：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-679de1cfcab6"></a>`tcgen05.cp.cta_group::1.128x256b [r1],b;`<br>one shape; completion protocol not exercised · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-cp) | rc=255 · Feature '.128x256b' not supported on .target 'sm_103'；Instruction 'tcgen05.cp' not supported on .target 'sm_103'；Feature '.cta_group::1' not supported on .target 'sm_103' · `d7e6e6442d3caaf4` | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；ELECT @0x0050；UTCCP.T.S @0x0060；BRA.U.ANY @0x0090 · `f27729085525c723` | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；ELECT @0x0050；UTCCP.T.S @0x0060；BRA.U.ANY @0x0090 · `d03bf49c0a039798` |

## SMEM 到 TMEM 的搬运 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-3066683884c3"></a>SMEM→TMEM 搬运可复用 MMA 的 SMEM matrix descriptor。 | random round-trip (cp_harness)；随机输入/种子、逐元素/位对照 | `get f:tcgen05_cp/M001` |
| <a id="v-f5ea2a0e90d2"></a>目的 taddr 为 32 位，按列寻址，形态分别指定组、形状、广播和可选窄格式。 | compile；编译可接受性 | `get f:tcgen05_cp/M002` |
| <a id="v-f05b98e2f474"></a>128x256b、INTER 的 word 下标为 (SBO/4)⌊r/8⌋+(LBO/4)⌊c/4⌋+4(r mod 8)+(c mod 4)。 | random round-trip (cp_harness)；随机输入/种子、逐元素/位对照 · dimensions=[128x256] · 完成往返 | `get f:tcgen05_cp/M003` |
| <a id="v-caea35420df6"></a>最小块 8 行×128 bit，每块 128 B；跨列块走 LBO、跨行组走 SBO。 | random round-trip + idx discovery；随机输入/种子、逐元素/位对照 · workload=[stride SBO, stride LBO, tile stride]，dimensions=[4KB] · 完成往返 | `get f:tcgen05_cp/M004` |
| <a id="v-074baf8db93b"></a>128x256b 逐行映到 128 datapath 行、每行 8 列，4 个种子正确。 | random round-trip (cp_shape)；随机输入/种子、逐元素/位对照 · dimensions=[128x256, 4KB] | `get f:tcgen05_cp/M005` |
| <a id="v-a4a24613f904"></a>128x128b 的每个逻辑行写对应的 datapath 行，每行 4 列。 | random round-trip (cp_shape)；随机输入/种子、逐元素/位对照 · dimensions=[128x128] | `get f:tcgen05_cp/M006` |
| <a id="v-ff2ea5041a51"></a>4x256b 共 128 B，四行分别写 datapath 的 0/32/64/96 行。 | random round-trip (cp_shape)；随机输入/种子、逐元素/位对照 · [4 sm]；dimensions=[4x256, 128B] · 完成往返 | `get f:tcgen05_cp/M007` |
| <a id="v-122b039c3637"></a>64x128b 的 02_13 模式把前半源行写 SP0/2、后半写 SP1/3。 | random round-trip (cp_mc)；随机输入/种子、逐元素/位对照 · dimensions=[64x128] | `get f:tcgen05_cp/M009` |
| <a id="v-7b46183ff958"></a>64x128b 的 01_23 模式把前半源行写 SP0/1、后半写 SP2/3。 | random round-trip (cp_mc)；随机输入/种子、逐元素/位对照 · dimensions=[64x128] | `get f:tcgen05_cp/M010` |
| <a id="v-cc3437211e18"></a>32x128b.warpx4 将同一 32 行送至四个 SP。 | random round-trip (cp_mc)；随机输入/种子、逐元素/位对照 · dimensions=[32x128] | `get f:tcgen05_cp/M011` |
| <a id="v-3f52ff56bec4"></a>warpx4 和 128x128b 的 bank read 为 67610 对 264218 次，支持广播复用一次源读取。 | ncu；NCU 计数器 · timing=[ncu]，dimensions=[128x128] | `get f:tcgen05_cp/M012` |
| <a id="v-f87a1ae17146"></a>6 位转换的目标字节低 6 位保留源值，高 2 位清零。 | random round-trip (cp_fmt)；随机输入/种子、逐元素/位对照 | `get f:tcgen05_cp/M013` |
| <a id="v-c1d1b080e634"></a>4 位转换把原值左移 2 位放到字节的 bit[5:2]。 | random round-trip (cp_fmt)；随机输入/种子、逐元素/位对照 | `get f:tcgen05_cp/M014` |
| <a id="v-28972c5e2107"></a>每个 128 bit 源单元放 16 个 LE 紧包元素，6 位/4 位格式各有 32/64 填充位。 | random round-trip；随机输入/种子、逐元素/位对照 · workload=[tile stride] · 完成往返 | `get f:tcgen05_cp/M015` |
| <a id="v-2cead879d9ce"></a>窄格式转换保持有效位模式，测得操作是移动位，数值解释留给消费端。 | random round-trip (cp_fmt D6)；随机输入/种子、逐元素/位对照 · 完成往返 | `get f:tcgen05_cp/M016` |
| <a id="v-09cb737f3cd7"></a>省略格式转换的随机数据逐位回读正确。 | random round-trip；随机输入/种子、逐元素/位对照 | `get f:tcgen05_cp/M017` |
| <a id="v-7174547746b2"></a>cp 与 MMA 共同使用 64 位 descriptor；地址、LBO、SBO 分别用低 14、16–29、32–45 位编码。 | random round-trip + vendor lib source；随机输入/种子、逐元素/位对照、与规格/库对照 | `get f:tcgen05_cp/M018` |
| <a id="v-45c5993794e7"></a>INTER 和 SW128/64/32 可以执行；SW128_BASE32B 对此 cp 在执行时出错。 | run + random round-trip (cp_harness, e2_swizzle)；随机输入/种子、逐元素/位对照、运行返回/正确性 · 完成往返 | `get f:tcgen05_cp/M019` |
| <a id="v-ff72d6eac317"></a>用匹配的源布局，SW32/SW128 的 cp 再 MMA 在多个种子上得到 8192/8192 个正确值。 | random round-trip cp→mma (e2_swizzle, e2_sw128_v2)；随机输入/种子、逐元素/位对照 · 完成往返 | `get f:tcgen05_cp/M020` |
| <a id="v-e0461867f6d1"></a>INTER 下 base_offset 取 0–7 的采样结果均正确。 | random round-trip；随机输入/种子、逐元素/位对照 | `get f:tcgen05_cp/M021` |
| <a id="v-1b48a9378457"></a>INTER 下 descriptor version 取 0–3 的采样结果均正确。 | random round-trip；随机输入/种子、逐元素/位对照 | `get f:tcgen05_cp/M022` |
| <a id="v-a75b6ddc9601"></a>descriptor 以 16 B 为单位记录 SMEM 起址，低四位不会保留。 | run；运行返回/正确性 · dimensions=[16B] | `get f:tcgen05_cp/M023` |
| <a id="v-b4df25c13b96"></a>taddr 低位以 32-bit 列为单位，偏移 4/8 分别从第 4/8 列开始。 | random round-trip (f_taddr)；随机输入/种子、逐元素/位对照 | `get f:tcgen05_cp/M024` |
| <a id="v-ac009f2cff0e"></a>受测 128-bit 形态的目的要求 4 列对齐。 | run (f_taddr)；运行返回/正确性 · dimensions=[128b] | `get f:tcgen05_cp/M025` |
| <a id="v-bf163f51267c"></a>越分配界但在 512 列物理范围内可静默写入；越物理边界报访问错误。 | run (f_taddr)；运行返回/正确性 | `get f:tcgen05_cp/M026` |
| <a id="v-b771d2403255"></a>由一个选举出的 lane 发 cp，warp 使用统一目的地址。 | run；运行返回/正确性 | `get f:tcgen05_cp/M027` |
| <a id="v-d38026269585"></a>CTA group1 在本 CTA 内把 SMEM 拷至 TMEM。 | run；运行返回/正确性 | `get f:tcgen05_cp/M028` |
| <a id="v-873cdf9b7044"></a>2-CTA 完成通知用组 2 的多播 commit，mask=3；缺少 follower 通知会挂起。 | run (cp_cg2)；运行返回/正确性 · [2 CTAs, 2 CTA] · 完成往返 | `get f:tcgen05_cp/M030` |
| <a id="v-a24e7219e4f0"></a>group2 可叠加 02_13 广播，两 CTA 各自从本地源正确复制到对应两个 SP。 | random round-trip (cp_cg2_mc)；随机输入/种子、逐元素/位对照 · 完成往返 | `get f:tcgen05_cp/M031` |
| <a id="v-7d9c1f854e40"></a>修饰矩阵 120 组合有 36 合法；64x128b、32x128b 分别要求对应 warpx2/warpx4。 | compile sweep (a1_modifier_sweep, 120 combos w/ per-compile 90s timeout)；编译可接受性、参数扫量 · [2 cta]；dimensions=[64x128, 32x128, 128x256, 4x256, 128x128] | `get f:tcgen05_cp/M032` |
| <a id="v-c0b651d61b8e"></a>四路多播的 SMEM 读取量约为四份独立读的四分之一，参见同族 M012 的计数器。 | ncu；NCU 计数器 · timing=[ncu] | `get f:tcgen05_cp/M043` |
| <a id="v-834c61089409"></a>148 SM、每 SM 1/2/4 warp 的整卡值分别约 14.6/18.0/18.6 TB/s。 | CUDA event timing (j3_aggregate_bw)；运行前后计时 · [single warp, single SM, SM: 1, SM=14.6, 2 warp, SM=18.0, 4 warp, SM=18.6]；workload=[warp single, grid linear]，timing=[CUDA event]，dimensions=[99 GB, 806 GB] | `get f:tcgen05_cp/M044` |
| <a id="v-22e72444598f"></a>重叠目的的两个 cp 测试中连续 100 次只看到一个写者的结果，未见逐单元撕裂。 | random round-trip；随机输入/种子、逐元素/位对照 | `get f:tcgen05_cp/M047` |
| <a id="v-ff3273449a6e"></a>128x256b 将 A 送 TMEM 后作 K-major MMA，五种子 8192/8192 与 SMEM 控制一致。 | random round-trip (i1_cp_to_mma)；随机输入/种子、逐元素/位对照 · dimensions=[128x256] · 完成往返 | `get f:tcgen05_cp/M048` |
| <a id="v-3832feb881a6"></a>未分配但物理合法的目的地址未触发所有权错误。 | run (l_runtime)；运行返回/正确性 | `get f:tcgen05_cp/M049` |
| <a id="v-45c2afc7fe19"></a>格式修饰限成对使用 b8x16 与 b6x16_p32/b4x16_p64。 | compile；编译可接受性 | `get f:tcgen05_cp/M052` |
| <a id="v-d6dc9a384aa6"></a>把任意位模式标成 6 位格式仍完成搬运，数值问题在 MMA 使用时体现。 | run；运行返回/正确性 | `get f:tcgen05_cp/M053` |
| <a id="v-6edc097788dc"></a>修饰错误由汇编检查，SMEM/物理越界和错位可在执行报错，分配所有权和浮点内容缺少检查。 | compile+run；编译可接受性、运行返回/正确性 | `get f:tcgen05_cp/M055` |
| <a id="v-6fc8643edf8c"></a>32x128b.warpx4 可一次搬入并复制 block-scale 的 SF，dp=x%32、word_col=x/32、byte=K-block。 | random round-trip (sf_desc)；随机输入/种子、逐元素/位对照 · workload=[block into, block kb]，dimensions=[32x128] · 完成往返 | `get f:tcgen05_cp/M057` |
| <a id="v-3c7142b75038"></a>32 行×16 B 的 SF 表使用 LBO=16、SBO=128、INTER；端到端 MXF4 检查 16384/16384。 | random round-trip (sf_desc, mxf4 e2e)；随机输入/种子、逐元素/位对照 · workload=[block SF]，dimensions=[16B] · 完成往返 | `get f:tcgen05_cp/M058` |
| <a id="v-790a27862dc1"></a>8 行 CuTe 描述符的 SBO=0 使后 24 行别名到前 8 行，不能直接供 32 行 SF 搬运。 | random round-trip (sf_desc mode1)；随机输入/种子、逐元素/位对照 · dimensions=[32x128, 4x32] · 完成往返 | `get f:tcgen05_cp/M059` |
| <a id="v-4dc4c7ddc74e"></a>相同的 SF 值会遮蔽 SBO 错误；用非均匀 SF、单选举线程及每 stage 独立 barrier 检验。 | random round-trip + methodology；随机输入/种子、逐元素/位对照 · workload=[warp cp/commit] · 完成往返 | `get f:tcgen05_cp/M060` |

## SMEM 到 TMEM 的搬运 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-6b1006c041b4"></a>128 个 datapath 分成四组连续 32 行；单 warp 发射可触发组内广播。 | random round-trip + ncu (cp_mc)；NCU 计数器、随机输入/种子、逐元素/位对照 · [Single-warp]；workload=[warp issue] | `get f:tcgen05_cp/M008` |
| <a id="v-5a581a0481a7"></a>group2 由 leader 发射，两个 CTA 分别从自己的本地 SMEM 读入各自 TMEM。 | run (cp_cg2)；运行返回/正确性 · dimensions=[128x256] | `get f:tcgen05_cp/M029` |
| <a id="v-2a61b913d32b"></a>单条异步入队五种形状同为约 67.05 cyc/cp。 | clock64 (cp_loop)；clock64 计时 | `get f:tcgen05_cp/M037` |
| <a id="v-764c5b5fa4b2"></a>单次从 cp 到 commit 通知的完成时延约 142–144 cyc。 | clock64 (cp_complete)；clock64 计时 · 完成往返 | `get f:tcgen05_cp/M038` |
| <a id="v-9301829e64ce"></a>单 warp 单 SM 的 128x256b、128x128b、4x256b 分别为 59.8/29.9/1.9 B/cyc。 | clock64 (cp_complete)；clock64 计时 · [single warp, single SM]；workload=[warp single]，dimensions=[128x256, 59.8 B, 108 GB, 1.8GHz, 128x128, 4x256] | `get f:tcgen05_cp/M040` |
| <a id="v-22fd916f8512"></a>普通、6 位和 4 位格式单次完成均约 142 cyc。 | clock64；clock64 计时 · 完成往返 | `get f:tcgen05_cp/M041` |
| <a id="v-1d5835ad5cb1"></a>近似相同的 68 cyc 可搬 4 KB 或 128 B，两形态每周期有效字节相差约 32 倍。 | clock64；clock64 计时 · dimensions=[128x256, 4KB, 4x256, 128B] | `get f:tcgen05_cp/M042` |
| <a id="v-25c7b003c3c4"></a>同 SM 的 1/2/4 warp 共耗 4540/4688/8403 cyc，两 warp 可并发。 | clock64 (k_multiwarp)；clock64 计时 · [single-SM, 2 warps]；workload=[warp cp, warps truly]，timing=[clock64] | `get f:tcgen05_cp/M045` |
| <a id="v-95a0978be0f6"></a>两 warp 的 issue-bound 工况，加并行 cp、ld、MMA 或 bulk 后目标 cp 约 74.26 cyc，单独约 74.20。 | clock64 (k234_contention, k24_cp_vs_mma_bulk)；clock64 计时 · [2-warp, 2 warp]；workload=[warp issue]，timing=[clock64] | `get f:tcgen05_cp/M046` |
| <a id="v-c06d7feab12b"></a>group2 宿主启动需要 cluster；warpx4 指 datapath 广播，单 warp 也能发射。 | run + reasoning；运行返回/正确性 · [4 warps, single-warp]；workload=[warp issue, warp count.] | `get f:tcgen05_cp/M054` |

## SMEM 到 TMEM 的搬运 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-cdbd5683ef7a"></a>各形态均用 UTCCP.T.S；形状、group2 以及窄格式在 SASS 修饰中区分。 | SASS；SASS 静态检查 · dimensions=[128x256, 4x256, 128x128, 64x128, 2x64, 32x128, 4x32] | `get f:tcgen05_cp/M033` |
| <a id="v-8bc6594a34fe"></a>每条 PTX cp 生成一条 UTCCP；本探针 -O0/-O3 编码一致。 | SASS；SASS 静态检查 | `get f:tcgen05_cp/M034` |

## SMEM 到 TMEM 的搬运 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-21c2f73e5ef0"></a>异步 cp 用 tcgen05.commit 加 mbarrier 等待完成，200 次检查通过。 | run 200 reps (h_sync)；运行返回/正确性 · 完成往返 | `get f:tcgen05_cp/M035` |
| <a id="v-6c79838ab8f4"></a>同区 cp→ld 的四种同步变体均通过 200 次；跨线程完成另依赖显式通知。 | run 200 reps (h_sync)；运行返回/正确性 · 完成往返 | `get f:tcgen05_cp/M036` |

## SMEM 到 TMEM 的搬运 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-47d7c22699cc"></a>持续发射约 68.5 cyc/cp，此次受发射速率限制。 | clock64；clock64 计时 | `get f:tcgen05_cp/M039` |
| <a id="v-a13b65288406"></a>越界的 SMEM 源 descriptor 触发非法访问。 | run；运行返回/正确性 | `get f:tcgen05_cp/M050` |
| <a id="v-a672ef422d0f"></a>64x128b 缺少 warpx2 或 128x256b 误加广播都会在汇编阶段拒绝。 | compile；编译可接受性 · dimensions=[64x128, 128x256] | `get f:tcgen05_cp/M051` |
| <a id="v-57130aa03860"></a>同一 kernel 混用 group1 与 group2 cp，ptxas 拒绝编译。 | compile；编译可接受性 · [single CTA] | `get f:tcgen05_cp/M056` |

## tcgen05.cp 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-99c5b27fae6a"></a>`tcgen05.cp` | 同形 group1 128x256b→裸 UTCCP.T.S；两轮、16 launches×128 reps，elected 独立目的 OLS 服务窗。有源 field 的 copy_default 发布 knot a19d54fd9041b24c=64.01543598790323；原 PTX、shape 代码和模型节点联合引用，未取得逐次 timing。 | `tmem_pipeline/probe.cu:9,11；tmem_pipeline/protocol.json:55–56；tmem_pipeline.b300.r5.cg1` · `get i:tcgen05.cp/merged` |
