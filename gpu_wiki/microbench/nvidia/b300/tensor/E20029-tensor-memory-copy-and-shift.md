# E20029 SMEM 到 TMEM 搬运与位移

128x256b、grid 296、在途 128 个 SMEM→TMEM 拷贝时，整卡测得 17,830 GB/s。另一组 148 SM、每 SM 1/2/4 warp 各约 14.6/18.0/18.6 TB/s。单次 cp 到 commit 通知约 142–144 cyc，有独立的等待窗口。

**tcgen05.cp 和 shift 分别复制哪些行，何时计完成？**

<a id="scale-row-alias"></a>

## 用一个错误坐标区分 SF 行别名与数值误差

32x128b 的 SF 搬运按四组、每组八行读取。对同一个 32 行输出，如果沿用 8×16 的 CuTe atom 来构造描述符，SBO=0，四组都从前八行取值。在非均匀 SF 的随机对照中，坐标 dp8/c0 应读 32，实际读到 0。端到端试验只约 2947/16384 项匹配。按实际搬运的 32×16 形状构造使 SBO=128 B，并用每阶段自己的到达通知。用相同常量填所有行会掩盖这个失败；配对时先核 descriptor 与逐坐标读回，再核 MMA 的输出。

<a id="tcgen05-cp-variants"></a>

## tcgen05 cp · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.cp` | 作者未给 | 作者判读 completion-latency=142-144 [cyc] |
| `tcgen05.cp.128x256b` | 作者未给 | bandwidth=18.5 TB/s [TB/s] / latency=142 cyc [cyc] / effective-bw=59.8 B/cyc [B/cyc] |
| `tcgen05.cp.32x128b.warpx4` | 作者未给 | bandwidth-saving=4 x [x] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.cp.128x256b` | 实测 bandwidth 18.5 TB/s，实测 latency 142 cyc（完成往返），实测 effective-bw 59.8 B/cyc | 旁证 · CUDA event timing (j3_aggregate_bw) · 148 SM、每 SM 1/2/4 warp 的整卡值分别约 14.6/18.0/18.6 TB/s。 clock64 (k_multiwarp) · 同 SM 的 1/2/4 warp 共耗 4540/4688/8403 cyc，两 warp 可并发。 旁证 · clock64 (cp_complete) · 单次从 cp 到 commit 通知的完成时延约 142–144 cyc。 旁证 · clock64 (cp_complete) · 单 warp 单 SM 的 128x256b、128x128b、4x256b 分别为 59.8/29.9/1.9 B/cyc。 |
| `tcgen05.cp.32x128b.warpx4` | 实测 bandwidth-saving 4 x | 旁证 · ncu · 四路多播的 SMEM 读取量约为四份独立读的四分之一，参见同族 的计数器。 |
| `tcgen05.cp` | 作者判读 completion-latency 142-144 cyc | 旁证 · clock64 (cp_complete) · 单次从 cp 到 commit 通知的完成时延约 142–144 cyc。 |

<a id="tcgen05-shift-variants"></a>

## tcgen05 shift · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.mma.ashift` | 作者未给 | 作者判读 semantics=read-then-shift [verdict] |
| `tcgen05.shift.down` | 作者未给 | latency=145 cyc [cyc] / 作者判读 semantics=1-row-down [verdict] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.mma.ashift` | 作者判读 semantics read-then-shift | 旁证 · H.1 random M128N128K16 · MMA 的 .ashift 在读取 A 后执行同样的组内下移，最高行保留旧值。 |
| `tcgen05.shift.down` | 实测 latency 145 cyc（背靠背、完成往返），作者判读 semantics 1-row-down | 旁证 · J.1 clock64 · 单发约 46 cyc，含 commit+mbarrier 的完成约 145–172 cyc，其中通知往返约 126 cyc。 旁证 · B.1 random, 4 seeds · 数据沿行移动，执行后行 m 获得原行 m+1。 B.5 · 在 taddr.column 起的 8 列（32 B）窗口内生效。 B semantics · 128 个 datapath 分成 4 组，每 32 行独立移位。 |

<a id="tcgen05-cp"></a>

## SMEM 到 TMEM 的搬运：按拼法选择计量窗口

按源 SMEM descriptor、TMEM 列布局、指令形态和在途数选行。 用 TS 供给 MMA 时应把这条拷贝的节奏计入。

<a id="tcgen05-cp-assembly-targets"></a>

## SMEM 到 TMEM 的搬运：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `tcgen05.cp.cta_group::1.128x256b [r1],b;`<br>one shape; completion protocol not exercised | rc=255 · Feature '.128x256b' not supported on .target 'sm_103'；Instruction 'tcgen05.cp' not supported on .target 'sm_103'；Feature '.cta_group::1' not supported on .target 'sm_103' | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；ELECT @0x0050；UTCCP.T.S @0x0060；BRA.U.ANY @0x0090 | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；ELECT @0x0050；UTCCP.T.S @0x0060；BRA.U.ANY @0x0090 |

<a id="tcgen05-cp-operands-and-participants"></a>

## tcgen05 cp · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| SMEM→TMEM 搬运可复用 MMA 的 SMEM matrix descriptor。 | random round-trip (cp_harness)，随机输入/种子、逐元素/位对照 |
| 目的 taddr 为 32 位，按列寻址，形态分别指定组、形状、广播和可选窄格式。 | compile，编译可接受性 |
| 128x256b、INTER 的 word 下标为 (SBO/4)⌊r/8⌋+(LBO/4)⌊c/4⌋+4(r mod 8)+(c mod 4)。 | random round-trip (cp_harness)，随机输入/种子、逐元素/位对照 · dimensions=[128x256] · 完成往返 |
| 最小块 8 行×128 bit，每块 128 B，跨列块走 LBO、跨行组走 SBO。 | random round-trip + idx discovery，随机输入/种子、逐元素/位对照 · workload=[stride SBO, stride LBO, tile stride]，dimensions=[4KB] · 完成往返 |
| 128x256b 逐行映到 128 datapath 行、每行 8 列，4 个种子正确。 | random round-trip (cp_shape)，随机输入/种子、逐元素/位对照 · dimensions=[128x256, 4KB] |
| 128x128b 的每个逻辑行写对应的 datapath 行，每行 4 列。 | random round-trip (cp_shape)，随机输入/种子、逐元素/位对照 · dimensions=[128x128] |
| 4x256b 共 128 B，四行分别写 datapath 的 0/32/64/96 行。 | random round-trip (cp_shape)，随机输入/种子、逐元素/位对照 · [4 sm]，dimensions=[4x256, 128B] · 完成往返 |
| 64x128b 的 02_13 模式把前半源行写 SP0/2、后半写 SP1/3。 | random round-trip (cp_mc)，随机输入/种子、逐元素/位对照 · dimensions=[64x128] |
| 64x128b 的 01_23 模式把前半源行写 SP0/1、后半写 SP2/3。 | random round-trip (cp_mc)，随机输入/种子、逐元素/位对照 · dimensions=[64x128] |
| 32x128b.warpx4 将同一 32 行送至四个 SP。 | random round-trip (cp_mc)，随机输入/种子、逐元素/位对照 · dimensions=[32x128] |
| warpx4 和 128x128b 的 bank read 为 67610 对 264218 次，支持广播复用一次源读取。 | ncu，NCU 计数器 · timing=[ncu]，dimensions=[128x128] |
| 6 位转换的目标字节低 6 位保留源值，高 2 位清零。 | random round-trip (cp_fmt)，随机输入/种子、逐元素/位对照 |
| 4 位转换把原值左移 2 位放到字节的 bit[5:2]。 | random round-trip (cp_fmt)，随机输入/种子、逐元素/位对照 |
| 每个 128 bit 源单元放 16 个 LE 紧包元素，6 位/4 位格式各有 32/64 填充位。 | random round-trip，随机输入/种子、逐元素/位对照 · workload=[tile stride] · 完成往返 |
| 窄格式转换保持有效位模式，测得操作是移动位，数值解释留给消费端。 | random round-trip (cp_fmt D6)，随机输入/种子、逐元素/位对照 · 完成往返 |
| 省略格式转换的随机数据逐位回读正确。 | random round-trip，随机输入/种子、逐元素/位对照 |
| cp 与 MMA 共同使用 64 位 descriptor，地址、LBO、SBO 分别用低 14、16–29、32–45 位编码。 | random round-trip + vendor lib source，随机输入/种子、逐元素/位对照、与规格/库对照 |
| INTER 和 SW128/64/32 可以执行，SW128_BASE32B 对此 cp 在执行时出错。 | run + random round-trip (cp_harness, e2_swizzle)，随机输入/种子、逐元素/位对照、运行返回/正确性 · 完成往返 |
| 用匹配的源布局，SW32/SW128 的 cp 再 MMA 在多个种子上得到 8192/8192 个正确值。 | random round-trip cp→mma (e2_swizzle, e2_sw128_v2)，随机输入/种子、逐元素/位对照 · 完成往返 |
| INTER 下 base_offset 取 0–7 的采样结果均正确。 | random round-trip，随机输入/种子、逐元素/位对照 |
| INTER 下 descriptor version 取 0–3 的采样结果均正确。 | random round-trip，随机输入/种子、逐元素/位对照 |
| descriptor 以 16 B 为单位记录 SMEM 起址，低四位不会保留。 | run，运行返回/正确性 · dimensions=[16B] |
| taddr 低位以 32-bit 列为单位，偏移 4/8 分别从第 4/8 列开始。 | random round-trip (f_taddr)，随机输入/种子、逐元素/位对照 |
| 受测 128-bit 形态的目的要求 4 列对齐。 | run (f_taddr)，运行返回/正确性 · dimensions=[128b] |
| 越分配界但在 512 列物理范围内可静默写入，越物理边界报访问错误。 | run (f_taddr)，运行返回/正确性 |
| 由一个选举出的 lane 发 cp，warp 使用统一目的地址。 | run，运行返回/正确性 |
| CTA group1 在本 CTA 内把 SMEM 拷至 TMEM。 | run，运行返回/正确性 |
| 2-CTA 完成通知用组 2 的多播 commit，mask=3，缺少 follower 通知会挂起。 | run (cp_cg2)，运行返回/正确性 · [2 CTAs, 2 CTA] · 完成往返 |
| group2 可叠加 02_13 广播，两 CTA 各自从本地源正确复制到对应两个 SP。 | random round-trip (cp_cg2_mc)，随机输入/种子、逐元素/位对照 · 完成往返 |
| 修饰矩阵 120 组合有 36 合法，64x128b、32x128b 分别要求对应 warpx2/warpx4。 | compile sweep (a1_modifier_sweep, 120 combos w/ per-compile 90s timeout)，编译可接受性、参数扫量 · [2 CTA]，dimensions=[64x128, 32x128, 128x256, 4x256, 128x128] |
| 四路多播的 SMEM 读取量约为四份独立读的四分之一，参见同族 的计数器。 | ncu，NCU 计数器 · timing=[ncu] |
| 148 SM、每 SM 1/2/4 warp 的整卡值分别约 14.6/18.0/18.6 TB/s。 | CUDA event timing (j3_aggregate_bw)，运行前后计时 · timing=[CUDA event]。单 warp 单 SM 约 99 GB/s，grid=8 约 806 GB/s，扩大到 148 SM 后分别取各自 warp 数的整卡读数。 |
| 重叠目的的两个 cp 测试中连续 100 次只看到一个写者的结果，未见逐单元撕裂。 | random round-trip，随机输入/种子、逐元素/位对照 |
| 128x256b 将 A 送 TMEM 后作 K-major MMA，五种子 8192/8192 与 SMEM 控制一致。 | random round-trip (i1_cp_to_mma)，随机输入/种子、逐元素/位对照 · dimensions=[128x256] · 完成往返 |
| 未分配但物理合法的目的地址未触发所有权错误。 | run (l_runtime)，运行返回/正确性 |
| 格式修饰限成对使用 b8x16 与 b6x16_p32/b4x16_p64。 | compile，编译可接受性 |
| 把任意位模式标成 6 位格式仍完成搬运，数值问题在 MMA 使用时体现。 | run，运行返回/正确性 |
| 修饰错误由汇编检查，SMEM/物理越界和错位可在执行报错，分配所有权和浮点内容缺少检查。 | compile+run，编译可接受性、运行返回/正确性 |
| 32x128b.warpx4 可一次搬入并复制 block-scale 的 SF，dp=x%32、word_col=x/32、byte=K-block。 | random round-trip (sf_desc)，随机输入/种子、逐元素/位对照 · workload=[block into, block kb]，dimensions=[32x128] · 完成往返 |
| 32 行×16 B 的 SF 表使用 LBO=16、SBO=128、INTER，端到端 MXF4 检查 16384/16384。 | random round-trip (sf_desc, mxf4 e2e)，随机输入/种子、逐元素/位对照 · workload=[block SF]，dimensions=[16B] · 完成往返 |
| 8 行 CuTe 描述符的 SBO=0 使后 24 行别名到前 8 行，不能直接供 32 行 SF 搬运。 | random round-trip (sf_desc mode1)，随机输入/种子、逐元素/位对照 · dimensions=[32x128, 4x32] · 完成往返 |
| 相同的 SF 值会遮蔽 SBO 错误，用非均匀 SF、单选举线程及每 stage 独立 barrier 检验。 | random round-trip + methodology，随机输入/种子、逐元素/位对照 · workload=[warp cp/commit] · 完成往返 |

<a id="tcgen05-cp-issue-rate"></a>

## tcgen05 cp · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 128 个 datapath 分成四组连续 32 行，单 warp 发射可触发组内广播。 | random round-trip + ncu (cp_mc)，NCU 计数器、随机输入/种子、逐元素/位对照 · [Single-warp]，workload=[warp issue] |
| group2 由 leader 发射，两个 CTA 分别从自己的本地 SMEM 读入各自 TMEM。 | run (cp_cg2)，运行返回/正确性 · dimensions=[128x256] |
| 单条异步入队五种形状同为约 67.05 cyc/cp。 | clock64 (cp_loop)，clock64 计时 |
| 单次从 cp 到 commit 通知的完成时延约 142–144 cyc。 | clock64 (cp_complete)，clock64 计时 · 完成往返 |
| 单 warp 单 SM 的 128x256b、128x128b、4x256b 分别为 59.8/29.9/1.9 B/cyc。 | clock64 (cp_complete)，clock64 计时 · [single warp, single SM]，workload=[warp single]。以 1.8 GHz 折算，59.8 B/cyc 对应该 SM 约 108 GB/s。 |
| 普通、6 位和 4 位格式单次完成均约 142 cyc。 | clock64，clock64 计时 · 完成往返 |
| 近似相同的 68 cyc 可搬 4 KB 或 128 B，两形态每周期有效字节相差约 32 倍。 | clock64，clock64 计时 · dimensions=[128x256, 4KB, 4x256, 128B] |
| 同 SM 的 1/2/4 warp 共耗 4540/4688/8403 cyc，两 warp 可并发。 | clock64 (k_multiwarp)，clock64 计时 · [single-SM, 2 warps]，workload=[warp cp, warps truly]，timing=[clock64] |
| 两 warp 的 issue-bound 工况，加并行 cp、ld、MMA 或 bulk 后目标 cp 约 74.26 cyc，单独约 74.20。 | clock64 (k234_contention, k24_cp_vs_mma_bulk)，clock64 计时 · [2-warp, 2 warp]，workload=[warp issue]，timing=[clock64] |
| group2 宿主启动需要 cluster，warpx4 指 datapath 广播，单 warp 也能发射。 | run + reasoning，运行返回/正确性 · [4 warps, single-warp]，workload=[warp issue, warp count.] |

<a id="tcgen05-cp-machine-code"></a>

## tcgen05 cp · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 各形态均用 UTCCP.T.S，形状、group2 以及窄格式在 SASS 修饰中区分。 | SASS，SASS 静态检查 · dimensions=[128x256, 4x256, 128x128, 64x128, 2x64, 32x128, 4x32] |
| 每条 PTX cp 生成一条 UTCCP，本探针 -O0/-O3 编码一致。 | SASS，SASS 静态检查 |

<a id="tcgen05-cp-dependency-latency"></a>

## tcgen05 cp · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 异步 cp 用 tcgen05.commit 加 mbarrier 等待完成，200 次检查通过。 | run 200 reps (h_sync)，运行返回/正确性 · 完成往返 |
| 同区 cp→ld 的四种同步变体均通过 200 次，跨线程完成另依赖显式通知。 | run 200 reps (h_sync)，运行返回/正确性 · 完成往返 |

<a id="tcgen05-cp-invalid-inputs"></a>

## tcgen05 cp · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 持续发射约 68.5 cyc/cp，此次受发射速率限制。 | clock64，clock64 计时 |
| 越界的 SMEM 源 descriptor 触发非法访问。 | run，运行返回/正确性 |
| 64x128b 缺少 warpx2 或 128x256b 误加广播都会在汇编阶段拒绝。 | compile，编译可接受性 · dimensions=[64x128, 128x256] |
| 同一 kernel 混用 group1 与 group2 cp，ptxas 拒绝编译。 | compile，编译可接受性 · [single CTA] |

<a id="tcgen05-cp-independent-controls"></a>

## tcgen05.cp 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `tcgen05.cp` | 同形 group1 128x256b→裸 UTCCP.T.S，两轮、16 launches×128 reps，elected 独立目的 OLS 服务窗。 有源 field 的 copy_default 发布 knot =64.01543598790323，原 PTX、shape 代码和模型节点联合引用，未取得逐次 timing。 |

<a id="tcgen05-shift"></a>

## tcgen05 shift：按拼法选择计量窗口

查看 shift 是独立指令还是融合进 MMA 修饰符，再检查 A 来源和相对 PC。

<a id="tcgen05-shift-assembly-targets"></a>

## tcgen05 shift：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `mov.b32 r9, 136314896; tcgen05.mma.cta_group::1.kind::f16.ashift [r1],[r2],b,r9,p;`<br>M128N128, F16 inputs K16, F32 D, idesc 0x08200010 | rc=255 · Instruction 'tcgen05.mma' not supported on .target 'sm_103'；Feature '.cta_group::1' not supported on .target 'sm_103'；Feature '.kind::f16' not supported on .target 'sm_103'；Feature '.ashift' not supported on .target 'sm_103' | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x00b0）；UMOV @0x0050（选段中 2 次，末 PC 0x0070）；UISETP.NE.U32.AND @0x0060；ELECT @0x0080；UTCHMMA.ASHIFT @0x0090；BRA.U.ANY @0x00c0 | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x00b0）；UMOV @0x0050（选段中 2 次，末 PC 0x0070）；UISETP.NE.U32.AND @0x0060；ELECT @0x0080；UTCHMMA.ASHIFT @0x0090；BRA.U.ANY @0x00c0 |

<a id="tcgen05-shift-operands-and-participants"></a>

## tcgen05 shift · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 合法形式为 .cta_group::1/2.down，组和方向都是必需项。 | A.1 compile matrix，编译可接受性 |
| 数据沿行移动，执行后行 m 获得原行 m+1。 | B.1 random, 4 seeds，随机输入/种子 |
| 每条移位一次、一行，无法在一条指令里指定更大距离。 | B.2，方法类别见本行报告方法/试验名 |
| 在 taddr.column 起的 8 列（32 B）窗口内生效。 | B.5，方法类别见本行报告方法/试验名 · [K=16]，dimensions=[32B] |
| 128 个 datapath 分成 4 组，每 32 行独立移位。 | B semantics，方法类别见本行报告方法/试验名 |
| 每组最低行的旧值移出后丢弃，无环绕。 | B.3，方法类别见本行报告方法/试验名 |
| 每组最高行在空出的位置保留旧值。 | B.4，方法类别见本行报告方法/试验名 |
| 窗口外 120 列对照未变，证据支持局部移动。 | B.6，方法类别见本行报告方法/试验名 · dimensions=[32B] |
| 源和目的共用同一窗口，原地执行。 | C.1，方法类别见本行报告方法/试验名 |
| 宽度固定为 8 列，在整个 128 行上生效，lane 地址未改变范围。 | C.2，方法类别见本行报告方法/试验名 · dimensions=[32B] |
| 列基址须 4 对齐、lane 基址须 32 对齐，违规在运行时报错。 | C.3，方法类别见本行报告方法/试验名 · dimensions=[16B] |
| 窗口越分配界可影响相邻物理列，越 512 列物理边界会报错。 | C.4，方法类别见本行报告方法/试验名 |
| 单线程连续 N=1–32 次时，各行从原行 min(组内行+N,31) 取值。 | D.3 random，随机输入/种子 · [single-thread, N=1..32] · 背靠背 |
| 组内有效位移上限 31，再多发各行仍取最高行值。 | D.4，方法类别见本行报告方法/试验名 |
| 每次每组丢弃一行且无补零。 | E.1/E.2/E.5 random, 3 seeds，随机输入/种子 |
| 受测 ISA 没有逆向移位，丢弃的数据无法由重复 down 恢复。 | E.4，方法类别见本行报告方法/试验名 |
| shift 是异步操作，属于 commit 追踪的操作。 | I.1，方法类别见本行报告方法/试验名 |
| 同 cta_group 的 cp→mma→shift→mma 仅在结尾提交，也得到 16384/16384 正确。 | G/H random，随机输入/种子 |
| 以 wait::st 替代 shift 的完成跟踪，在夹着异步 MMA 的用例中挂起。 | G/H.5' + K.2，方法类别见本行报告方法/试验名 · 完成往返 |
| commit 向 mbarrier 报告对应 shift 完成。 | I.2/I.4，方法类别见本行报告方法/试验名 · 完成往返 |
| 原子性测试未观察到半幅移位的中间态。 | I.3，方法类别见本行报告方法/试验名 |
| group1 只更改本 CTA 的 TMEM。 | F.1，方法类别见本行报告方法/试验名 |
| group2 在两个 CTA 各自的 TMEM 内移位，未跨 CTA 传数据。 | F.3，方法类别见本行报告方法/试验名 |
| group2 需要成对 CTA 的 cluster 启动，不满足时测试虽未崩溃但数据不可用。 | F.4/L.3，方法类别见本行报告方法/试验名 · [2-CTA] |
| 卷积式 MMA→滑动 A→累加 MMA 的数值链通过。 | H.0/H.4/H.5，方法类别见本行报告方法/试验名 |
| 同一更新既用 .ashift 又显式 shift 会移动两次。 | H.2，方法类别见本行报告方法/试验名 |
| 填好 B collector 后移位独立窗口，读取缓存 B 的 MMA 仍有 8192/8192 正确。 | H.3, 3 seeds (NOFILL neg control D1=0/8192)，随机输入/种子、负对照 |
| 分配满 512 列仍原地移位正确，未另外分配 scratch。 | K.3，方法类别见本行报告方法/试验名 |
| 未分配或释放后再 shift 的所测情形静默返回。 | L.1/L.4，方法类别见本行报告方法/试验名 |

<a id="tcgen05-shift-invalid-inputs"></a>

## tcgen05 shift · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 测试汇编器拒绝 up/left/right/down2 和 group0/group4。 | A.2 ptxas，编译可接受性 |
| 移位量固定，立即数、额外寄存器及扩展量修饰均被拒绝。 | A.3 ptxas，编译可接受性 |

<a id="tcgen05-shift-machine-code"></a>

## tcgen05 shift · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| shift 不接受 .sync.aligned。 | A.3 ptxas，编译可接受性 |
| 两组分别生成 UTCSHIFT.DOWN 和 UTCSHIFT.2CTA.DOWN，以 uniform register 传地址。 | A.4 cuobjdump，SASS 静态检查 |

<a id="tcgen05-shift-issue-rate"></a>

## tcgen05 shift · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 每个发射线程执行一次 shift，需要只移一行时由单线程发出。 | A.4 SASS，SASS 静态检查 · [single-thread] |
| k 个发射 lane 会产生 k 行的实际位移。 | D.3，方法类别见本行报告方法/试验名 · [single-thread] |
| group2 由 leader 单线程发射，两个 CTA 各 124/124 个应移动行正确。 | F.2 random，随机输入/种子 · [single-thread] |
| 持续发射约 67 cyc/shift，移动多行所需时间随发射次数增长。 | J.2/J.4，方法类别见本行报告方法/试验名 · 背靠背 |
| 同次比较 128x256b cp 和 shift 单发完成 171/145 cyc，持续间隔均约 67–68 cyc。 | J.3，方法类别见本行报告方法/试验名 · dimensions=[128x256] · 背靠背、完成往返 |

<a id="tcgen05-shift-dependency-latency"></a>

## tcgen05 shift · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 随后用 ld 读移位结果时，用相应 group 的 commit 与 mbarrier 等待。 | G.2/I.2，方法类别见本行报告方法/试验名 |
| 单发约 46 cyc，含 commit+mbarrier 的完成约 145–172 cyc，其中通知往返约 126 cyc。 | J.1 clock64，clock64 计时 · 完成往返 |
| 并发移位下另一 warp 的 ld 发射窗口 1433 对 1434 cyc，等待未提交 shift 的测试可能挂起。 | K.2，方法类别见本行报告方法/试验名 · workload=[block ld/st, block on] · 完成往返 |

<a id="tcgen05-shift-independent-controls"></a>

## tcgen05.mma.ashift 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `tcgen05.mma.ashift` | / 一个输入通过相对正确性验证，另一编译输入遭拒，CycleScope ws/max_shift 轴与融合 .ashift 不相等。 A shift 原 shape/二进制缺失。 |

<a id="copy"></a>

## SMEM 供数与复制通知

128x256b、grid=296、in-flight 128 的整卡结果 17830 GB/s。另一工况摘要 18.5 TB/s。单 warp 单 in-flight 回程有单独的 cycles 窗。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 cp | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 cp | SMEM→TMEM 的数据布局、copy 形状、广播、完成、发起及带宽。 [NVIDIA B300, sm_103a, CUDA 13.2, nvcc V13.2.51, compute_103a]，[10.3, 148 SM, 13.2, 1/42/77/2024/555, 512 columns, 128, 4, 32] |
| tcgen05 cp | copy 形态与 WS collector 消费的配对需按 WS 布局复核，普通 TS 主路线已验证。 |
| tcgen05 cp | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |
| memory | 128x256b 从单发到成批后带宽逐步上升，后续按真实行列公式回读，1024/1024 正确。 归入 tcgen05_cp。 |
| 交叉测量 | 带宽表按实际使用保留 745 B/cyc/SM 聚合 L1 读取口径、18.5 TB/s SMEM→TMEM 与 1.80 TB/s/SM TMEM。 |

[E20029 tcgen05 cp · 助记符、SASS 与时间窗](#tcgen05-cp-variants) · [E20029 tcgen05 cp · 测量与输入条件](#tcgen05-cp-conditions)

<a id="shift"></a>

## tcgen05 shift的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 shift | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 shift | 滑窗位移、分区边缘、完成渠道、卷积组合和资源干扰。 [compute_103a, sm_103a]，[1, 2, 8] |
| tcgen05 shift | collector/端口/吞吐问题在本族已有测试，端到端多级卷积加 TMA 的收益未测。 [3] |
| tcgen05 shift | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

<a id="tcgen05-cp-conditions"></a>

## tcgen05 cp · 测量与输入条件

把 TMEM 拷贝形态、每次字节和在途请求配齐，再看 SMEM→TMEM 的发射与持续速率。

共同输入：格式=b32 tile，访问模式=SMEM matrix-descriptor(swizzle none)，对齐=128B smem desc，执行单元=tcgen05-engine，稀疏性=dense。

固定条件：SMEM→TMEM / SMEM→TMEM on-chip / copy / default，工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| tcgen05.cp.128x256b (peak) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · grid=296，in_flight_cp=128，shape=128x256b，in_flight_batch=128 | 带宽 (GB/s) = 17830.0 | — |
| tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · 受时延限制 · grid=296，warps_per_SM=2，in_flight_cp=32，shape=128x256b，bytes_per_cp=4096，in_flight_batch=32 | 带宽 (GB/s) = 15780.0；事务大小 (B) = 4096 | — |
| tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · 受时延限制 · grid=296，warps_per_SM=2，in_flight_cp=64，shape=128x256b，bytes_per_cp=4096，in_flight_batch=64 | 带宽 (GB/s) = 17080.0；事务大小 (B) = 4096 | — |
| tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · 受时延限制 · grid=296，warps_per_SM=2，in_flight_cp=2，shape=128x256b，bytes_per_cp=4096，in_flight_batch=2 | 带宽 (GB/s) = 4880.0；事务大小 (B) = 4096 | — |
| tcgen05.cp.32x128b.warpx4 (UTCCP.T.S.4) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测(emit+run)，4x-saving=reference(KB)，混入旁路工作，保留原组、形状、TMEM 目的、时钟。 elected 独立目的 OLS/UTCCP 及已安装 knot 与工况两种窗口对读。 CycleScope /.cg2 tcgen05.cp · grid=148，活动 warp=4，shape=32x128b.warpx4 | 带宽 (GB/s) = 430.0 | — |
| tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · 受时延限制 · grid=296，warps_per_SM=2，in_flight_cp=1，shape=128x256b，bytes_per_cp=4096，in_flight_batch=1 | 带宽 (GB/s) = 3080.0；事务大小 (B) = 4096 | — |
| tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · 受时延限制 · grid=296，warps_per_SM=2，in_flight_cp=4，shape=128x256b，bytes_per_cp=4096，in_flight_batch=4 | 带宽 (GB/s) = 7400.0；事务大小 (B) = 4096 | — |
| tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · 受时延限制 · grid=296，warps_per_SM=2，in_flight_cp=128，shape=128x256b，bytes_per_cp=4096，in_flight_batch=128 | 带宽 (GB/s) = 17830.0；事务大小 (B) = 4096 | — |
| tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · 受时延限制 · grid=296，warps_per_SM=2，in_flight_cp=16，shape=128x256b，bytes_per_cp=4096，in_flight_batch=16 | 带宽 (GB/s) = 13530.0；事务大小 (B) = 4096 | — |
| tcgen05.cp.128x256b (pipelined) · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，接近平稳吞吐 · 受时延限制 · grid=296，warps_per_SM=2，in_flight_cp=8，shape=128x256b，bytes_per_cp=4096，in_flight_batch=8 | 带宽 (GB/s) = 11320.0；事务大小 (B) = 4096 | — |
| tcgen05.cp.cta_group::1.128x128b · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，完成窗口 · 受时延限制 · 活动 warp=1，SMs=1，in_flight=1，shape=128x128b，bytes_per_cp=2048 | 事务大小 (B) = 2048；返回延迟 (cyc) = 173.94 | Bcyc=11.8 B/cyc，cyc_per_cp=173.94 cyc/cp |
| tcgen05.cp.cta_group::1.128x256b · ["UTCCP.T.S.128","UTCCP.T.S","UTCCP.T.S.4"] · 实测，完成窗口 · 受时延限制 · 活动 warp=1，SMs=1，in_flight=1，shape=128x256b，bytes_per_cp=4096 | 事务大小 (B) = 4096；返回延迟 (cyc) = 173.94 | Bcyc=23.5 B/cyc，cyc_per_cp=173.94 cyc/cp |

<a id="tcgen05-cp-missing-fields"></a>

## tcgen05 cp · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| tcgen05.cp.128x256b (peak)、tcgen05.cp.32x128b.warpx4 (UTCCP.T.S.4) | conflict、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 为 null | 2 |
| tcgen05.cp.128x256b (pipelined) | conflict、latency_cyc、occupancy_pct、sector_util_pct 为 null | 8 |
| tcgen05.cp.cta_group::1.128x128b、tcgen05.cp.cta_group::1.128x256b | bw_gbps、conflict、occupancy_pct、sector_util_pct 为 null | 2 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
