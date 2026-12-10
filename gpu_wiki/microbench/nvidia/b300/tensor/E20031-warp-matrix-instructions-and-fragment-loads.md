# E20031 warp MMA 与矩阵 fragment 进出

mma.sync.m16n8k16 的 F16 依赖链在单 warp 下为 39.9 cyc/op，八个独立累加器为 9.6 cyc/op。ldmatrix.x4 在 512 B 单 warp 加载中为 55 cyc/op；比较普通 shared 读时还需匹配矩阵布局和读回。

**如何按 dtype、矩阵宽度和转置检查 mma.sync、ldmatrix 的实际路径？**

<a id="mma-sync-latency"></a>

## 估一段热点指令要用哪个数？

| PTX 变体 / 探针记录的 SASS | 被计量的工作 | 实测（单位） |
| --- | --- | --- |
| `mma.sync`，m16n8k16 F16 / `HMMA.16816.F32` | 同一累加器的依赖链 | 39.9 cyc/op |
| 同一 m16n8k16 F16 | 八个独立累加器，clock64 计八发后均摊 | 9.6 cyc/op |

<a id="dense-s8-warp"></a>

## Dense S8×S8→S32 的 warp MMA 在 B300 测到多少？

两组测量都用寄存器中的输入反复发 `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32`。按一次乘和一次加各计一项，单条 warp 指令计 16×8×32=4,096 MAC，即 **8,192 个整数 op**。这是指令微测，两个报告均未提供完整 S8 矩阵从 DRAM 读入、算完、写回所花的时间。[两组发布的输入与计量值（TSV）](E20031-dense-s8-windows.tsv)

| 实验与设备 | 正在计量的工作 | 结果 |
| --- | --- | --- |
| xzwgit，B300，整卡 CUDA event | grid.x = 8×设备 SM 数，256 threads/CTA、8 warp/CTA。外层每次每 warp 执行 256 条同一累加依赖链的 MMA。预热，event 校准外层迭代数，三次正式 event 取最高吞吐。 | 作者分别报 `int8_mma` 与 cuBLASLt INT8 约 **151 TOPS**。指令结果取前者。SM 数、频率、正式迭代数与逐次 ms 未随测值发布。 |
| AbiralShakya，B300 SXM6 AC，单 warp 依赖链 | 一 CTA、32 threads、一个累加器组；两段分别做 8×16、40×16 条，周期差除以 512 条。每个长度各取三次中最短的 CTA 周期。 | **73.9492 cyc/warp MMA**。 |
| AbiralShakya，同卡，独立累加器 | 148 CTA，对应 148 SM，每 CTA 512 threads，16 个 warp，各有四组独立累加器。每 CTA 执行 16×64×16×4=65,536 次 warp MMA。每个 CTA 的 span 由各 warp 最晚结束与最早起始的 clock64 相减。每次取各 CTA 周期中位，三次再取最小。 | **0.0615007 warp MMA/(SM·cycle)**，即 **503.814 整数 op/(SM·cycle)**。原 JSON 的通用字段写 `flop_per_clk_per_sm`，此行输入是有符号整数。 |

逐 SM 窗中，0.0615007×8,192≈503.814。用该程序单独约 20 ms 的 `%clock64` / `%globaltimer` 校准值 **2032.39 MHz**，得 503.814×148×2032.39/1,000,000=**151.5441 TOPS**。发布物未附三次原 span、逐时钟曲线或此核的 SASS。整卡 event 的测值用各线程工作量和整个 kernel 时长相除，其频率与每 SM 周期率无法由另一组的参数还原。[Apache-2.0 的设备与原数](https://github.com/AbiralShakya/ChewingOn_RackScaleSimulation/blob/dc22efcfbe84dcb50da02d08b02debd094c7c2bb/calibration/results/b300-sxm6-ac-sm103/raw/tc_mma_sync.json) · [该测法](https://github.com/AbiralShakya/ChewingOn_RackScaleSimulation/blob/dc22efcfbe84dcb50da02d08b02debd094c7c2bb/calibration/src/bench_tc.cu#L54-L132) · [时钟校准](https://github.com/AbiralShakya/ChewingOn_RackScaleSimulation/blob/dc22efcfbe84dcb50da02d08b02debd094c7c2bb/calibration/src/common.cuh#L236) · [MIT 的 event 实现与作者公布的整数测值](https://github.com/xzwgit/gpu-flops-bench/commit/4096252f05430f656c2ef66b6ff10ca5617aa2c0) · [同作者复述](https://github.com/xzwgit/gpu-flops-bench/blob/9393b78bb6685bb67a61fc464612810cbd136b48/README.md#L60)

xzwgit 的 4096252f 提交正文分别点名两项整数结果，代码沿用公共的浮点吞吐显示字符串，运算次数和作者给出的单位应按整数 TOPS 读。其 9393b78b 版 README 同时谈及 mma.sync 与 cuBLASLt，两项约 149–152 TOPS，属于同一作者系列。仅标作 cuBLASLt 的汇总行只可解释库调用。AbiralShakya 的 c6df191d 数据与带 Apache-2.0 许可的 dc22efcf 版本字节相同，后版 bench_tc 的可选 grid 上限默认关闭。这两版数据合计一个周期实验。

原来的 B300 正确性探针对这条指令记录 `IMMA.16832.S8.S8`，检查 16×8=128 个输出，错误数为 0。就同套 warp 形状试验，S8 K32 通过，改为 S8 K8 则在汇编阶段拒绝。另一套 tcgen05 的 per-kind 同条件对照里，BF16 可以计时，i8 在 sm_103a 获取指令前被拒绝。SDK 13.2 对 i8 的 100a/110a 与 103a/120a 也有接受和拒绝的区别。上述两个 151 附近的吞吐值属于 legacy warp `mma.sync`；这几个编译和正确性窗口均未给出新的持续速率。[本页的静态编译矩阵](#mma-sync-ldmatrix-assembly-targets) · [tcgen05 的同条件对照、厂规与模型字段](E20049-tensor-peak-by-cta-group-and-operand-source.md#int8-denominators)

<a id="mma-sync-ldmatrix-variants"></a>

## mma sync ldmatrix · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `ldmatrix.x2.trans` | LDSM.16.MT88.2 | 作者判读 correctness=pass [verdict] |
| `ldmatrix.x4` | LDSM.16.M88.4 | latency=55 cyc/op [cyc/op] |
| `mma.sync.m16n8k256.b1` | IMMA | 作者判读 correctness=pass [verdict] |
| `mma.sync.m16n8k32.e4m3` | F2FP+HMMA.16816.F32 | 作者判读 note=emulated [verdict] |
| `mma.sync.m16n8k32.s8` | IMMA.16832.S8.S8 | 作者判读 correctness=pass [verdict] |
| `mma.sync-vs-tcgen05` | HMMA vs UTC | launch-overhead=507 cyc [cyc] |
| `movmatrix.m8n8.trans.b16` | MOVM.16.MT88 | 作者判读 correctness=pass [verdict] |
| `stmatrix.x4` | STSM.16.M88.4 | 作者判读 correctness=pass [verdict] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `ldmatrix.x2.trans` · `LDSM.16.MT88.2` | 作者判读 correctness pass | 旁证 · marker probe · .trans 保持行首地址语义，寄存器内改为同一列的两个相邻行元素 |
| `ldmatrix.x4` · `LDSM.16.M88.4` | 实测 latency 55 cyc/op | 旁证 · clock64 · 单 warp 512B 下 ldmatrix.x4 为 55 cyc/op，四次普通共享加载合计 23，矩阵加载兼具转置和减少发射数 |
| `mma.sync-vs-tcgen05` · `HMMA vs UTC` | 实测 launch-overhead 507 cyc | 旁证 · clock64 · 此测量分配和释放 TMEM 各 272/235 cyc，约等于十三次单 warp MMA 延迟，同 CTA relinquish 后重分配失败 |
| `mma.sync.m16n8k16.f16` · `HMMA.16816.F32` | 实测 latency 39.9 cyc/op（显式依赖链） | 旁证 · clock64 · m16n8k16 F16 依赖链 39.9 cyc/op，八个独立 MMA 平均 9.6 cyc/op |
| `mma.sync.m16n8k256.b1` · `IMMA` | 作者判读 correctness pass | 旁证 · random + neg-control · B1 K256 每字 32 位、最低位最小 K，K 段偏 128，XOR 人口计数的负对照 124/128 错 |
| `mma.sync.m16n8k32.e4m3` · `F2FP+HMMA.16816.F32` | 作者判读 note emulated | 旁证 · SASS · 此目标的 warp FP8 K32 被展开为 12 条 F2FP、2 条 HMMA，原生 FP8 路径见 tcgen05 · random ref · E4M3 K32 的四元素寄存器布局同 INT8，本次结果精确但由 FP16 路径执行 |
| `mma.sync.m16n8k32.s8` · `IMMA.16832.S8.S8` | 作者判读 correctness pass | 旁证 · random + neg-control · INT8 K32 的每个寄存器打包连续 4 个 K，第二段偏 16，128 输出全对 |
| `movmatrix.m8n8.trans.b16` · `MOVM.16.MT88` | 作者判读 correctness pass | 旁证 · random · MOVM 可在 warp 寄存器中转置一块 8×8，64/64 对齐 |
| `stmatrix.x4` · `STSM.16.M88.4` | 作者判读 correctness pass | 旁证 · random round-trip · x4 读写回同布局 256/256 相符，转置存储在每个 8×8 块内转置 |

<a id="mma-sync-ldmatrix"></a>

## mma sync ldmatrix：按拼法选择计量窗口

按 M/N/K、输入 dtype、布局、累加器和加载形态选行，有依赖的 MMA 与多个独立累加器的发射节奏分别计。

<a id="mma-sync-ldmatrix-assembly-targets"></a>

## mma sync ldmatrix：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `ldmatrix.sync.aligned.m8n8.x2.trans.shared.b16 {r0,r5}, [r1];`<br>exact form | rc=0 · 0030: LDSM.16.MT88.2 R4, [UR4] | rc=0 · 0030: LDSM.16.MT88.2 R4, [UR4] | rc=0 · 0030: LDSM.16.MT88.2 R4, [UR4] |
| `mma.sync.aligned.m16n8k256.row.col.s32.b1.b1.s32.xor.popc {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`<br>m16n8k256.row.col.s32.b1.b1.s32.xor.popc | rc=0 · 0030: CALL.REL.NOINC `($__internal_1_$__cuda_sm_10x_mma_bit_internal_xor_m16n8k256)；LOP3.LUT @0x0070（选段中 28 次，末 PC 0x0960）；SHF.R.U32.HI @0x0090（选段中 18 次，末 PC 0x0690）；MOVM.U4TO8.M832 @0x00c0（选段中 24 次，末 PC 0x0780）；IMMA.16832.U8.U8 @0x0130（选段中 8 次，末 PC 0x07f0）；@!UPT @0x0200（选段中 23 次，末 PC 0x07e0）；RET.REL.NODEC @0x0820（选段中 2 次，末 PC 0x0ae0）；UMOV @0x0840（选段中 4 次，末 PC 0x0870）；IMAD.U32 @0x0880（选段中 4 次，末 PC 0x08d0）；CS2R @0x09d0（选段中 2 次，末 PC 0x0a20）；IADD3 @0x0a90（选段中 4 次，末 PC 0x0ad0） | rc=0 · 0030: CALL.REL.NOINC `($__internal_1_$__cuda_sm_10x_mma_bit_internal_xor_m16n8k256)；LOP3.LUT @0x0070（选段中 28 次，末 PC 0x0960）；SHF.R.U32.HI @0x0090（选段中 18 次，末 PC 0x0690）；MOVM.U4TO8.M832 @0x00c0（选段中 24 次，末 PC 0x0780）；IMMA.16832.U8.U8 @0x0130（选段中 8 次，末 PC 0x07f0）；@!UPT @0x0200（选段中 23 次，末 PC 0x07e0）；RET.REL.NODEC @0x0820（选段中 2 次，末 PC 0x0ae0）；UMOV @0x0840（选段中 4 次，末 PC 0x0870）；IMAD.U32 @0x0880（选段中 4 次，末 PC 0x08d0）；CS2R @0x09d0（选段中 2 次，末 PC 0x0a20）；IADD3 @0x0a90（选段中 4 次，末 PC 0x0ad0） | rc=0 · 0030: CALL.REL.NOINC `($__internal_1_$__cuda_sm_10x_mma_bit_internal_xor_m16n8k256)；LOP3.LUT @0x0070（选段中 28 次，末 PC 0x0960）；SHF.R.U32.HI @0x0090（选段中 18 次，末 PC 0x0690）；MOVM.U4TO8.M832 @0x00c0（选段中 24 次，末 PC 0x0780）；IMMA.16832.U8.U8 @0x0130（选段中 8 次，末 PC 0x07f0）；@!UPT @0x0200（选段中 23 次，末 PC 0x07e0）；RET.REL.NODEC @0x0820（选段中 2 次，末 PC 0x0ae0）；UMOV @0x0840（选段中 4 次，末 PC 0x0870）；IMAD.U32 @0x0880（选段中 4 次，末 PC 0x08d0）；CS2R @0x09d0（选段中 2 次，末 PC 0x0a20）；IADD3 @0x0a90（选段中 4 次，末 PC 0x0ad0） |
| `mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e4m3.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`<br>m16n8k32.row.col.f32.e4m3.e4m3.f32 | rc=0 · F2FP.F16.E4M3.UNPACK_B @0x0070（选段中 8 次，末 PC 0x0130）；HMMA.16816.F32 @0x00e0（选段中 2 次，末 PC 0x0160）；@!UPT @0x0150（选段中 2 次，末 PC 0x0170）；FADD @0x0180（选段中 4 次，末 PC 0x01b0） | rc=0 · F2FP.F16.E4M3.UNPACK_B @0x0070（选段中 8 次，末 PC 0x0130）；HMMA.16816.F32 @0x00e0（选段中 2 次，末 PC 0x0160）；@!UPT @0x0150（选段中 2 次，末 PC 0x0170）；FADD @0x0180（选段中 4 次，末 PC 0x01b0） | rc=0 · F2FP.F16.E4M3.UNPACK_B @0x0070（选段中 8 次，末 PC 0x0130）；HMMA.16816.F32 @0x00e0（选段中 2 次，末 PC 0x0160）；@!UPT @0x0150（选段中 2 次，末 PC 0x0170）；FADD @0x0180（选段中 4 次，末 PC 0x01b0） |
| `mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`<br>m16n8k32.row.col.s32.s8.s8.s32 | rc=0 · 0050: IMMA.16832.S8.S8 R4, R4.ROW, R4.COL, R4 | rc=0 · 0050: IMMA.16832.S8.S8 R4, R4.ROW, R4.COL, R4 | rc=0 · 0050: IMMA.16832.S8.S8 R4, R4.ROW, R4.COL, R4 |
| `movmatrix.sync.aligned.m8n8.trans.b16 r0, r1;`<br>exact form | rc=0 · 0040: MOVM.16.MT88 R5, R5 | rc=0 · 0040: MOVM.16.MT88 R5, R5 | rc=0 · 0040: MOVM.16.MT88 R5, R5 |
| `stmatrix.sync.aligned.m8n8.x4.shared.b16 [r1],{r1,r2,r3,r4};`<br>exact form | rc=0 · 0040: STSM.16.M88.4 [R0], R4 | rc=0 · 0040: STSM.16.M88.4 [R0], R4 | rc=0 · 0040: STSM.16.M88.4 [R0], R4 |

<a id="mma-sync-ldmatrix-operands-and-participants"></a>

## mma sync ldmatrix · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| M16N8 row.col 的可编译 K 随类型变化，F16/BF16 为 8/16，TF32 为 4/8，INT8 为 16/32，FP8 为 32，INT4 为 64，B1 为 256 | 编译可接受性，compile probe (15 variants) · [m16n8, M=16, N=8] |
| 每 lane 的 A/B/C 片段寄存器随 K 和累加格式变化，K16 半精度输入配 FP32 为 4/2/4，配 FP16 为 4/2/2 | 编译可接受性，compile + probe · [m16n8k16, m16n8k8] |
| F16 片段取 g=lane/4、t=lane%4，A/B 沿 2t 配对，第二半行或 K 段偏 8，FP32 D 每 lane 四寄存器 | 随机输入/种子，encoding probe + random A@B, maxerr≈0, bad=0/128 · [m16n8k16] |
| INT8 K32 的每个寄存器打包连续 4 个 K，第二段偏 16，128 输出全对 | 随机输入/种子、负对照，random + neg-control · [m16n8k32] |
| TF32 K8 每寄存器一元素，K 段偏 4，先按 TF32 舍入参考，最大绝对误差 4.5e-7 | 随机输入/种子，random ref · [m16n8k8] |
| E4M3 K32 的四元素寄存器布局同 INT8，本次结果精确但由 FP16 路径执行 | 随机输入/种子，random ref · [m16n8k32] |
| BF16 K16 的 4/2/4 布局与 F16 一致，正确 0/128 坏值，负对照全错 | 随机输入/种子、负对照，random + neg-control · [m16n8k16] |
| FP16 累加器将四个 FP32 布局位置压成两个半字对，最大误差 1e-3，错误映射全错 | 随机输入/种子、负对照，random + neg-control · [m16n8k16] |
| INT4 K64 每寄存器八元素，K 段偏 32，随机输入全部匹配 | 随机输入/种子、负对照，random + neg-control · [m16n8k64] |
| B1 K256 每字 32 位、最低位最小 K，K 段偏 128，XOR 人口计数的负对照 124/128 错 | 随机输入/种子、负对照，random + neg-control · [m16n8k256] |
| 整型共通规则为每字 32/位宽 个元素，第二 K 段偏 K/2，lane 组内偏移乘每字元素数 | 参数扫量、分析/估计，derived from B-sweep |
| K 减半的 F16、TF32、S8 省掉高 K 寄存器，保留其余映射，经负对照验证 | 随机输入/种子、负对照，random + neg-control |
| ldmatrix.xN 使用前 8N 个 lane 的地址，每八个 lane 提供一块矩阵的八个行首 | unique-marker probe · [8 lanes] |
| 普通 ldmatrix 在每 lane 寄存器中放同一行相邻两元素 | marker probe |
| .trans 保持行首地址语义，寄存器内改为同一列的两个相邻行元素 | marker probe |
| A 的 x4 与 B 的 x2.trans 可直接供给 m16n8k16，无额外重排 | 随机输入/种子，random |
| 128B 行距的 x4 探针得 784 冲突/896 波前，144B padding 或 XOR 两者均为 0/112 | NCU 计数器，ncu (l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld) |
| x4 读写回同布局 256/256 相符，转置存储在每个 8×8 块内转置 | 随机输入/种子、逐元素/位对照，random round-trip |
| MOVM 可在 warp 寄存器中转置一块 8×8，64/64 对齐 | 随机输入/种子，random · [m8n8, one warp] |
| 64×64×16、四 warp 的完整 HMMA 路线在 256/512/1024 立方阵均通过，误差随 K 增 | 随机输入/种子，random vs cuBLAS · [4 warp] |
| 单次 batched warp MMA 对逐 expert cuBLAS 循环在 E64/K=N512 与 E128/K=N256 分别快 4.9、17.4 倍，基线含多次 launch | 运行前后计时、随机输入/种子，timing + random · [N=512, N=256] |
| 千次迭代的 8 路冲突 4096 波前/12.70 µs，padding 512/9.09 µs，XOR 512/9.22 µs | NCU 计数器、运行前后计时，ncu + timing · [single-warp] |
| 寄存器数量不对会被 ptxas 拒，同为 32 位但约束类型不对可被静默重解释 | 编译可接受性，compile probe |
| ldmatrix 要求行首 16B 对齐，偏 2/4/8B 均故障 | 运行返回/正确性，run |
| B 需转置却普通加载时 128/128 错，改对后零错 | 随机输入/种子、负对照，random + neg-control |

<a id="mma-sync-ldmatrix-machine-code"></a>

## mma sync ldmatrix · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| F16 K16 降为 HMMA.16816，S8 K32 为 IMMA.16832，矩阵载入、存储、转置分别见 LDSM/STSM/MOVM | SASS 静态检查，cuobjdump SASS |
| 此目标的 warp FP8 K32 被展开为 12 条 F2FP、2 条 HMMA，原生 FP8 路径见 tcgen05 | SASS 静态检查，SASS |
| 相同 sm_103a PTX 在 12.9/13.0/13.2 生成相同 32 条 SASS，旧版本需降低 PTX 头 | SASS 静态检查，SASS diff |
| K64 的四次 K16 HMMA 连用同四个 D 寄存器，无中间写回 | SASS 静态检查、随机输入/种子，SASS + random · [K=64] |
| MMA FP32 累加转 half，经 stmatrix.x2 再以 uint4 写出，最大误差 2e-4 | SASS 静态检查、随机输入/种子，random + SASS |
| 小 tile/MoE 样例用 HMMA/LDSM/STSM 完成 GEMM，无需分配 TMEM | SASS 静态检查，SASS opcode count |
| sm_103a 汇编接受 m8n16 x1/x2/x4 的 FP6/FP4 打包加载形态 | 编译可接受性，ptxas compile-legality · [m8n16] |
| 字节矩阵的 m16n16 x1/x2.trans 可用，m16n8.trans 被拒 | 编译可接受性，ptxas compile-legality · [m16n16, m16n8] |
| ldmatrix 的 x4 与 m8n8 修饰顺序对换得到相同 SASS | SASS 静态检查、编译可接受性，ptxas + SASS · [m8n8] |

<a id="mma-sync-ldmatrix-issue-rate"></a>

## mma sync ldmatrix · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 所测密集形状均由 cuBLAS 获胜，4096³ 为 87 µs/1576 TFLOP/s 对 6704 µs/20 TFLOP/s，库端用双 SM TCGEN+TMA | NCU 计数器、运行前后计时，ncu + timing · [2-SM] |
| 单 warp 512B 下 ldmatrix.x4 为 55 cyc/op，四次普通共享加载合计 23，矩阵加载兼具转置和减少发射数 | clock64 计时，clock64 · [single warp, single-warp] |

<a id="mma-sync-ldmatrix-dependency-latency"></a>

## mma sync ldmatrix · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| m16n8k16 F16 依赖链 39.9 cyc/op，八个独立 MMA 平均 9.6 cyc/op | clock64 计时，clock64 · [m16n8k16, 8 independent mma] · 显式依赖链、独立工作 |
| 只有半 warp 进入收敛指令时该次未挂起，结果无可依赖的语义 | 运行返回/正确性，run with timeout guard · [32 lanes] |

<a id="mma-sync-ldmatrix-invalid-inputs"></a>

## mma sync ldmatrix · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 此测量分配和释放 TMEM 各 272/235 cyc，约等于十三次单 warp MMA 延迟，同 CTA relinquish 后重分配失败 | clock64 计时，clock64 |
| 所试 FP8 K16、INT8 K8、BF16 配 F16 累加及不匹配的 m8n8k4 均编译失败 | 编译可接受性，compile probe · [m16n8k8, m8n8k4] |

<a id="mma-sync-ldmatrix-independent-controls"></a>

## ldmatrix.x2.trans 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `ldmatrix.x2.trans` | 固定外部源有完全相符的 x2.trans PTX，r2b 摘要 27.902 是 LDSM x1.mt0 的斜率减 acceptance，LDSM 类 slope 1.048 不给 x2.trans 的独立延迟。 |
| `mma.sync.m16n8k256.b1` | 外部是 and.popc，历史 选择 xor.popc，见本地子程序 CALL。 这些语义和子程序的窗口分别引用。 |
| `mma.sync.m16n8k32.e4m3` | 本地展开含 E4M3→F16 unpack，外援的 sparse HMMA 子程序与这个 dense E4M3 编译体不同。 |
| `mma.sync.m16n8k32.s8` | 外部源带 satfinite，历史 本地 IMMA.16832.S8.S8 正例未写 satfinite，第三方 Gate1 是文档审计。 不能由 ISA 研究给时长。 |
| `movmatrix.m8n8.trans.b16` | MOVM 寄存器重排，外部 LDSM/STSM 的 memory acceptance 不能赋给 MOVM。 |
| `stmatrix.x4` | 存在明确 x4 shared.b16 源码，外部 STSM 类 issue/acceptance 和版本中的 structural service_owner 不给单个 x4 路径的实测时长。 |

<a id="matrix-fragments"></a>

## mma sync ldmatrix的测法与边界

测得 m8n8.x1 的加载结果决定下个行地址，1 warp、b16、39.54 cyc。x2.trans 的正确性不能回答 x1 的延迟，亦不能独自确定 bank conflict。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| mma sync ldmatrix | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| mma sync ldmatrix | 区分 warp 矩阵片段、寄存器布局、转置搬运、独立累加器与小 tile/MoE 基线。 [sm_103a, CUDA 13.2, ncu 2026.1]，[148 SM, 126.50 MB, 267.69 GB, 232448 B, 233472 B, 13.2, 2026.1] |
| mma sync ldmatrix | 区分 warp 矩阵片段、寄存器布局、转置搬运、独立累加器与小 tile/MoE 基线。 [sm_103a] |
| mma sync ldmatrix | 4.9–17.4 倍来自逐 expert 的库调用基线，大 tile 的 TCGEN 对照用 cuBLAS 代理，TMEM 固定开销另测。 [4.9–17.4] |
| mma sync ldmatrix | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

[E20031 mma sync ldmatrix · 助记符、SASS 与时间窗](#mma-sync-ldmatrix-variants) · [E20019 smem bank · 测量与输入条件](../memory/E20019-shared-memory-bank-service-and-vector-access.md#smem-bank-conditions)

<a id="mma-sync-issue"></a>

## 同步与调度参数

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `mma_sync_path.aggregate_throughput.curve` | 0→249.7，1→499.0，2→996.8，3→1013.7，4→1015.3 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| mma sync path / tcgen05 launch overhead cyc | 579 实测 | [m16n8k16, SASS] |

[与 TMEM 32x32b.x8 输出布局比较](../arithmetic/E20014-packed-conversion-rounding-and-control.md#row-major-quant-writeback)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [shared 访存的 bank、宽度与服务率](../memory/E20019-shared-memory-bank-service-and-vector-access.md#smem-bank-conditions) · [具名 barrier 和 warp/CTA 参与者](../scheduling/E20034-named-barriers-warp-and-cta-participants.md#participants)
