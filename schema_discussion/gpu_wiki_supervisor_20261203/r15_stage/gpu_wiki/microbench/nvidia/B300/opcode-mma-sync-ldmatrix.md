# mma sync ldmatrix：按拼法选择计量窗口

按 M/N/K、输入 dtype、布局、累加器和加载形态选行；有依赖的 MMA 与多个独立累加器的发射节奏分别计。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#ldmatrix-x2-trans) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## mma sync ldmatrix：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-5afc88f1dfe7"></a>`ldmatrix.x2.trans` · `LDSM.16.MT88.2` | 判词 correctness pass | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M019 · marker probe · .trans 保持行首地址语义，寄存器内改为同一列的两个相邻行元素 | `get i:ldmatrix.x2.trans/merged` · tensorcore.csv:24 |
| <a id="v-35ad46d4e9dd"></a>`ldmatrix.x4` · `LDSM.16.M88.4` | 实测 latency 55 cyc/op | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M031 · clock64 · 单 warp 512B 下 ldmatrix.x4 为 55 cyc/op，四次普通共享加载合计 23；矩阵加载兼具转置和减少发射数 | `get i:ldmatrix.x4/merged` · tensorcore.csv:23 |
| <a id="v-2dc7bb22eb78"></a>`mma.sync-vs-tcgen05` · `HMMA vs UTC` | 实测 launch-overhead 507 cyc | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M030 · clock64 · 此测量分配和释放 TMEM 各 272/235 cyc，约等于十三次单 warp MMA 延迟；同 CTA relinquish 后重分配失败 | `get i:mma.sync-vs-tcgen05/merged` · tensorcore.csv:27 |
| <a id="v-df3e0f948cec"></a>`mma.sync.m16n8k16.f16` · `HMMA.16816.F32` | 实测 latency 39.9 cyc/op（显式依赖链） | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M029 · clock64 · m16n8k16 F16 依赖链 39.9 cyc/op；八个独立 MMA 平均 9.6 cyc/op | `get i:mma.sync.m16n8k16.f16/merged` · tensorcore.csv:19 |
| <a id="v-d7addd8398d6"></a>`mma.sync.m16n8k256.b1` · `IMMA` | 判词 correctness pass | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M013 · random + neg-control · B1 K256 每字 32 位、最低位最小 K，K 段偏 128；XOR 人口计数的负对照 124/128 错 | `get i:mma.sync.m16n8k256.b1/merged` · tensorcore.csv:22 |
| <a id="v-54b3635d6dc1"></a>`mma.sync.m16n8k32.e4m3` · `F2FP+HMMA.16816.F32` | 判词 note emulated | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M004 · SASS · 此目标的 warp FP8 K32 被展开为 12 条 F2FP、2 条 HMMA，原生 FP8 路径见 tcgen05 · f:mma_sync_ldmatrix/M009 · random ref · E4M3 K32 的四元素寄存器布局同 INT8，本次结果精确但由 FP16 路径执行 | `get i:mma.sync.m16n8k32.e4m3/merged` · tensorcore.csv:21 |
| <a id="v-4d8ce4a6feed"></a>`mma.sync.m16n8k32.s8` · `IMMA.16832.S8.S8` | 判词 correctness pass | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M007 · random + neg-control · INT8 K32 的每个寄存器打包连续 4 个 K，第二段偏 16，128 输出全对 | `get i:mma.sync.m16n8k32.s8/merged` · tensorcore.csv:20 |
| <a id="v-dc9956b81d86"></a>`movmatrix.m8n8.trans.b16` · `MOVM.16.MT88` | 判词 correctness pass | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M023 · random · MOVM 可在 warp 寄存器中转置一块 8×8，64/64 对齐 | `get i:movmatrix.m8n8.trans.b16/merged` · tensorcore.csv:26 |
| <a id="v-8cbb16f07011"></a>`stmatrix.x4` · `STSM.16.M88.4` | 判词 correctness pass | 原变体未单列测法 · 独立试验 f:mma_sync_ldmatrix/M022 · random round-trip · x4 读写回同布局 256/256 相符，转置存储在每个 8×8 块内转置 | `get i:stmatrix.x4/merged` · tensorcore.csv:25 |

## mma sync ldmatrix：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-1b9378e55625"></a>`ldmatrix.sync.aligned.m8n8.x2.trans.shared.b16 {r0,r5}, [r1];`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-ldmatrix) | rc=0 · 0030: LDSM.16.MT88.2 R4, [UR4] · `34e3fc93116f484f` | rc=0 · 0030: LDSM.16.MT88.2 R4, [UR4] · `d07af948028c887f` | rc=0 · 0030: LDSM.16.MT88.2 R4, [UR4] · `f36a95e177f597f1` |
| <a id="v-d52583c7c7b7"></a>`mma.sync.aligned.m16n8k256.row.col.s32.b1.b1.s32.xor.popc {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`<br>m16n8k256.row.col.s32.b1.b1.s32.xor.popc · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-mma) | rc=0 · 0030: CALL.REL.NOINC `($__internal_1_$__cuda_sm_10x_mma_bit_internal_xor_m16n8k256)；LOP3.LUT @0x0070（选段中 28 次，末 PC 0x0960）；SHF.R.U32.HI @0x0090（选段中 18 次，末 PC 0x0690）；MOVM.U4TO8.M832 @0x00c0（选段中 24 次，末 PC 0x0780）；IMMA.16832.U8.U8 @0x0130（选段中 8 次，末 PC 0x07f0）；@!UPT @0x0200（选段中 23 次，末 PC 0x07e0）；RET.REL.NODEC @0x0820（选段中 2 次，末 PC 0x0ae0）；UMOV @0x0840（选段中 4 次，末 PC 0x0870）；IMAD.U32 @0x0880（选段中 4 次，末 PC 0x08d0）；CS2R @0x09d0（选段中 2 次，末 PC 0x0a20）；IADD3 @0x0a90（选段中 4 次，末 PC 0x0ad0） · `42cd3fa7cc258e67` | rc=0 · 0030: CALL.REL.NOINC `($__internal_1_$__cuda_sm_10x_mma_bit_internal_xor_m16n8k256)；LOP3.LUT @0x0070（选段中 28 次，末 PC 0x0960）；SHF.R.U32.HI @0x0090（选段中 18 次，末 PC 0x0690）；MOVM.U4TO8.M832 @0x00c0（选段中 24 次，末 PC 0x0780）；IMMA.16832.U8.U8 @0x0130（选段中 8 次，末 PC 0x07f0）；@!UPT @0x0200（选段中 23 次，末 PC 0x07e0）；RET.REL.NODEC @0x0820（选段中 2 次，末 PC 0x0ae0）；UMOV @0x0840（选段中 4 次，末 PC 0x0870）；IMAD.U32 @0x0880（选段中 4 次，末 PC 0x08d0）；CS2R @0x09d0（选段中 2 次，末 PC 0x0a20）；IADD3 @0x0a90（选段中 4 次，末 PC 0x0ad0） · `844e54af226eb248` | rc=0 · 0030: CALL.REL.NOINC `($__internal_1_$__cuda_sm_10x_mma_bit_internal_xor_m16n8k256)；LOP3.LUT @0x0070（选段中 28 次，末 PC 0x0960）；SHF.R.U32.HI @0x0090（选段中 18 次，末 PC 0x0690）；MOVM.U4TO8.M832 @0x00c0（选段中 24 次，末 PC 0x0780）；IMMA.16832.U8.U8 @0x0130（选段中 8 次，末 PC 0x07f0）；@!UPT @0x0200（选段中 23 次，末 PC 0x07e0）；RET.REL.NODEC @0x0820（选段中 2 次，末 PC 0x0ae0）；UMOV @0x0840（选段中 4 次，末 PC 0x0870）；IMAD.U32 @0x0880（选段中 4 次，末 PC 0x08d0）；CS2R @0x09d0（选段中 2 次，末 PC 0x0a20）；IADD3 @0x0a90（选段中 4 次，末 PC 0x0ad0） · `3ee2facc78138caa` |
| <a id="v-1a908dc4e45d"></a>`mma.sync.aligned.m16n8k32.row.col.f32.e4m3.e4m3.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`<br>m16n8k32.row.col.f32.e4m3.e4m3.f32 · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-mma) | rc=0 · F2FP.F16.E4M3.UNPACK_B @0x0070（选段中 8 次，末 PC 0x0130）；HMMA.16816.F32 @0x00e0（选段中 2 次，末 PC 0x0160）；@!UPT @0x0150（选段中 2 次，末 PC 0x0170）；FADD @0x0180（选段中 4 次，末 PC 0x01b0） · `e5747cf8ffc8e300` | rc=0 · F2FP.F16.E4M3.UNPACK_B @0x0070（选段中 8 次，末 PC 0x0130）；HMMA.16816.F32 @0x00e0（选段中 2 次，末 PC 0x0160）；@!UPT @0x0150（选段中 2 次，末 PC 0x0170）；FADD @0x0180（选段中 4 次，末 PC 0x01b0） · `c1b1d0ddf40db152` | rc=0 · F2FP.F16.E4M3.UNPACK_B @0x0070（选段中 8 次，末 PC 0x0130）；HMMA.16816.F32 @0x00e0（选段中 2 次，末 PC 0x0160）；@!UPT @0x0150（选段中 2 次，末 PC 0x0170）；FADD @0x0180（选段中 4 次，末 PC 0x01b0） · `ce12f046f8f5ce2e` |
| <a id="v-e2ed87078282"></a>`mma.sync.aligned.m16n8k32.row.col.s32.s8.s8.s32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`<br>m16n8k32.row.col.s32.s8.s8.s32 · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-mma) | rc=0 · 0050: IMMA.16832.S8.S8 R4, R4.ROW, R4.COL, R4 · `bb8147f9f2927f23` | rc=0 · 0050: IMMA.16832.S8.S8 R4, R4.ROW, R4.COL, R4 · `c1b82b184bd89752` | rc=0 · 0050: IMMA.16832.S8.S8 R4, R4.ROW, R4.COL, R4 · `2a022e79f432413d` |
| <a id="v-ff0afa33d32e"></a>`movmatrix.sync.aligned.m8n8.trans.b16 r0, r1;`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-movmatrix) | rc=0 · 0040: MOVM.16.MT88 R5, R5 · `6958e5c893e19d7e` | rc=0 · 0040: MOVM.16.MT88 R5, R5 · `a2daeee50b338853` | rc=0 · 0040: MOVM.16.MT88 R5, R5 · `3861abb2b190b7b8` |
| <a id="v-c836e0aef48d"></a>`stmatrix.sync.aligned.m8n8.x4.shared.b16 [r1],{r1,r2,r3,r4};`<br>exact form · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-stmatrix) | rc=0 · 0040: STSM.16.M88.4 [R0], R4 · `433c5c582e9a9fec` | rc=0 · 0040: STSM.16.M88.4 [R0], R4 · `a1177678029fa22e` | rc=0 · 0040: STSM.16.M88.4 [R0], R4 · `cb504757c7ef429f` |

## mma sync ldmatrix 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-dfe4483f2a9c"></a>M16N8 row.col 的可编译 K 随类型变化，F16/BF16 为 8/16，TF32 为 4/8，INT8 为 16/32，FP8 为 32，INT4 为 64，B1 为 256 | 编译可接受性；compile probe (15 variants) · [m16n8, M=16, N=8] | `get f:mma_sync_ldmatrix/M001` |
| <a id="v-10cd3b0162d8"></a>每 lane 的 A/B/C 片段寄存器随 K 和累加格式变化，K16 半精度输入配 FP32 为 4/2/4，配 FP16 为 4/2/2 | 编译可接受性；compile + probe · [m16n8k16, m16n8k8] | `get f:mma_sync_ldmatrix/M002` |
| <a id="v-d64af7af76a7"></a>F16 片段取 g=lane/4、t=lane%4，A/B 沿 2t 配对，第二半行或 K 段偏 8，FP32 D 每 lane 四寄存器 | 随机输入/种子；encoding probe + random A@B, maxerr≈0, bad=0/128 · [m16n8k16] | `get f:mma_sync_ldmatrix/M006` |
| <a id="v-997951da2dac"></a>INT8 K32 的每个寄存器打包连续 4 个 K，第二段偏 16，128 输出全对 | 随机输入/种子、负对照；random + neg-control · [m16n8k32] | `get f:mma_sync_ldmatrix/M007` |
| <a id="v-72ec21aaadce"></a>TF32 K8 每寄存器一元素，K 段偏 4，先按 TF32 舍入参考，最大绝对误差 4.5e-7 | 随机输入/种子；random ref · [m16n8k8] | `get f:mma_sync_ldmatrix/M008` |
| <a id="v-68367169c22d"></a>E4M3 K32 的四元素寄存器布局同 INT8，本次结果精确但由 FP16 路径执行 | 随机输入/种子；random ref · [m16n8k32] | `get f:mma_sync_ldmatrix/M009` |
| <a id="v-8ba3d5c4d3e8"></a>BF16 K16 的 4/2/4 布局与 F16 一致，正确 0/128 坏值，负对照全错 | 随机输入/种子、负对照；random + neg-control · [m16n8k16] | `get f:mma_sync_ldmatrix/M010` |
| <a id="v-79aee886aac9"></a>FP16 累加器将四个 FP32 布局位置压成两个半字对，最大误差 1e-3，错误映射全错 | 随机输入/种子、负对照；random + neg-control · [m16n8k16] | `get f:mma_sync_ldmatrix/M011` |
| <a id="v-c26e37e640c8"></a>INT4 K64 每寄存器八元素，K 段偏 32；随机输入全部匹配 | 随机输入/种子、负对照；random + neg-control · [m16n8k64] | `get f:mma_sync_ldmatrix/M012` |
| <a id="v-a665fed06087"></a>B1 K256 每字 32 位、最低位最小 K，K 段偏 128；XOR 人口计数的负对照 124/128 错 | 随机输入/种子、负对照；random + neg-control · [m16n8k256] | `get f:mma_sync_ldmatrix/M013` |
| <a id="v-8a659c3577f5"></a>整型共通规则为每字 32/位宽 个元素，第二 K 段偏 K/2，lane 组内偏移乘每字元素数 | 参数扫量、分析/估计；derived from B-sweep | `get f:mma_sync_ldmatrix/M014` |
| <a id="v-8ce45b18695a"></a>K 减半的 F16、TF32、S8 省掉高 K 寄存器，保留其余映射，经负对照验证 | 随机输入/种子、负对照；random + neg-control | `get f:mma_sync_ldmatrix/M015` |
| <a id="v-583a777f72a0"></a>ldmatrix.xN 使用前 8N 个 lane 的地址，每八个 lane 提供一块矩阵的八个行首 | 方法类别见本行报告方法/试验名；unique-marker probe · [8 lanes] | `get f:mma_sync_ldmatrix/M017` |
| <a id="v-7c2f35303c71"></a>普通 ldmatrix 在每 lane 寄存器中放同一行相邻两元素 | 方法类别见本行报告方法/试验名；marker probe | `get f:mma_sync_ldmatrix/M018` |
| <a id="v-139aa2b9c2f4"></a>.trans 保持行首地址语义，寄存器内改为同一列的两个相邻行元素 | 方法类别见本行报告方法/试验名；marker probe | `get f:mma_sync_ldmatrix/M019` |
| <a id="v-b2e6a0e858fe"></a>A 的 x4 与 B 的 x2.trans 可直接供给 m16n8k16，无额外重排 | 随机输入/种子；random | `get f:mma_sync_ldmatrix/M020` |
| <a id="v-b1e8380b04a5"></a>128B 行距的 x4 探针得 784 冲突/896 波前，144B padding 或 XOR 两者均为 0/112 | NCU 计数器；ncu (l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld) | `get f:mma_sync_ldmatrix/M021` |
| <a id="v-0853b19ed75a"></a>x4 读写回同布局 256/256 相符，转置存储在每个 8×8 块内转置 | 随机输入/种子、逐元素/位对照；random round-trip | `get f:mma_sync_ldmatrix/M022` |
| <a id="v-e5dfb8d73af4"></a>MOVM 可在 warp 寄存器中转置一块 8×8，64/64 对齐 | 随机输入/种子；random · [m8n8, one warp] | `get f:mma_sync_ldmatrix/M023` |
| <a id="v-4053f790bd7e"></a>64×64×16、四 warp 的完整 HMMA 路线在 256/512/1024 立方阵均通过，误差随 K 增 | 随机输入/种子；random vs cuBLAS · [4 warp] | `get f:mma_sync_ldmatrix/M025` |
| <a id="v-6f7080f9124a"></a>单次 batched warp MMA 对逐 expert cuBLAS 循环在 E64/K=N512 与 E128/K=N256 分别快 4.9、17.4 倍，基线含多次 launch | 运行前后计时、随机输入/种子；timing + random · [N=512, N=256] | `get f:mma_sync_ldmatrix/M027` |
| <a id="v-41b267572397"></a>千次迭代的 8 路冲突 4096 波前/12.70 µs，padding 512/9.09 µs，XOR 512/9.22 µs | NCU 计数器、运行前后计时；ncu + timing · [single-warp] | `get f:mma_sync_ldmatrix/M032` |
| <a id="v-e54e59d4031d"></a>寄存器数量不对会被 ptxas 拒，同为 32 位但约束类型不对可被静默重解释 | 编译可接受性；compile probe | `get f:mma_sync_ldmatrix/M033` |
| <a id="v-67cb24ea5339"></a>ldmatrix 要求行首 16B 对齐，偏 2/4/8B 均故障 | 运行返回/正确性；run | `get f:mma_sync_ldmatrix/M035` |
| <a id="v-20b305588129"></a>B 需转置却普通加载时 128/128 错，改对后零错 | 随机输入/种子、负对照；random + neg-control | `get f:mma_sync_ldmatrix/M036` |

## mma sync ldmatrix 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-505737c9acc7"></a>F16 K16 降为 HMMA.16816，S8 K32 为 IMMA.16832；矩阵载入、存储、转置分别见 LDSM/STSM/MOVM | SASS 静态检查；cuobjdump SASS | `get f:mma_sync_ldmatrix/M003` |
| <a id="v-f34d7abb4fea"></a>此目标的 warp FP8 K32 被展开为 12 条 F2FP、2 条 HMMA，原生 FP8 路径见 tcgen05 | SASS 静态检查；SASS | `get f:mma_sync_ldmatrix/M004` |
| <a id="v-8fe1c3b6613d"></a>相同 sm_103a PTX 在 12.9/13.0/13.2 生成相同 32 条 SASS，旧版本需降低 PTX 头 | SASS 静态检查；SASS diff | `get f:mma_sync_ldmatrix/M005` |
| <a id="v-ba2ba4a324df"></a>K64 的四次 K16 HMMA 连用同四个 D 寄存器，无中间写回 | SASS 静态检查、随机输入/种子；SASS + random · [K=64] | `get f:mma_sync_ldmatrix/M016` |
| <a id="v-52e95eb924c5"></a>MMA FP32 累加转 half，经 stmatrix.x2 再以 uint4 写出，最大误差 2e-4 | SASS 静态检查、随机输入/种子；random + SASS | `get f:mma_sync_ldmatrix/M024` |
| <a id="v-9bafbab71f5e"></a>小 tile/MoE 样例用 HMMA/LDSM/STSM 完成 GEMM，无需分配 TMEM | SASS 静态检查；SASS opcode count | `get f:mma_sync_ldmatrix/M028` |
| <a id="v-59c201212ed9"></a>sm_103a 汇编接受 m8n16 x1/x2/x4 的 FP6/FP4 打包加载形态 | 编译可接受性；ptxas compile-legality · [m8n16] | `get f:mma_sync_ldmatrix/M038` |
| <a id="v-33d7844493bc"></a>字节矩阵的 m16n16 x1/x2.trans 可用，m16n8.trans 被拒 | 编译可接受性；ptxas compile-legality · [m16n16, m16n8] | `get f:mma_sync_ldmatrix/M039` |
| <a id="v-d17e979af940"></a>ldmatrix 的 x4 与 m8n8 修饰顺序对换得到相同 SASS | SASS 静态检查、编译可接受性；ptxas + SASS · [m8n8] | `get f:mma_sync_ldmatrix/M040` |

## mma sync ldmatrix 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-861c4d4f4fed"></a>所测密集形状均由 cuBLAS 获胜，4096³ 为 87 µs/1576 TFLOP/s 对 6704 µs/20 TFLOP/s，库端用双 SM TCGEN+TMA | NCU 计数器、运行前后计时；ncu + timing · [2-SM] | `get f:mma_sync_ldmatrix/M026` |
| <a id="v-a93bc7167168"></a>单 warp 512B 下 ldmatrix.x4 为 55 cyc/op，四次普通共享加载合计 23；矩阵加载兼具转置和减少发射数 | clock64 计时；clock64 · [single warp, single-warp] | `get f:mma_sync_ldmatrix/M031` |

## mma sync ldmatrix 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-77ec7233f28a"></a>m16n8k16 F16 依赖链 39.9 cyc/op；八个独立 MMA 平均 9.6 cyc/op | clock64 计时；clock64 · [m16n8k16, 8 independent mma] · 显式依赖链、独立工作 | `get f:mma_sync_ldmatrix/M029` |
| <a id="v-89d6f5139748"></a>只有半 warp 进入收敛指令时该次未挂起；结果无可依赖的语义 | 运行返回/正确性；run with timeout guard · [32 lanes] | `get f:mma_sync_ldmatrix/M037` |

## mma sync ldmatrix 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-e181ec85eac2"></a>此测量分配和释放 TMEM 各 272/235 cyc，约等于十三次单 warp MMA 延迟；同 CTA relinquish 后重分配失败 | clock64 计时；clock64 | `get f:mma_sync_ldmatrix/M030` |
| <a id="v-cbae28f61e1f"></a>所试 FP8 K16、INT8 K8、BF16 配 F16 累加及不匹配的 m8n8k4 均编译失败 | 编译可接受性；compile probe · [m16n8k8, m8n8k4] | `get f:mma_sync_ldmatrix/M034` |

## ldmatrix.x2.trans 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-24b79b055c14"></a>`ldmatrix.x2.trans` | 固定外部源有完全相符的 x2.trans PTX；r2b 摘要 27.902 是 LDSM x1.mt0 的斜率减 acceptance，LDSM 类 slope 1.048 不给 x2.trans 的独立延迟。 | `shared/probe/smem.cu:101,215；shared.b300.r2,r2b` · `get i:ldmatrix.x2.trans/merged` |

## mma.sync.m16n8k256.b1 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-53abe1bfa088"></a>`mma.sync.m16n8k256.b1` | 外部是 and.popc；前期资料 选择 xor.popc，见本地子程序 CALL。这些语义和子程序的窗口分别引用。 | `mma_sync/probe/mma.cu:165` · `get i:mma.sync.m16n8k256.b1/merged` |

## mma.sync.m16n8k32.e4m3 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-ea5c844dd277"></a>`mma.sync.m16n8k32.e4m3` | 本地展开含 E4M3→F16 unpack；外援的 sparse HMMA 子程序与这个 dense E4M3 编译体不同。 | `原字段复核；mma_sync.b300.r6.experimental` · `get i:mma.sync.m16n8k32.e4m3/merged` |

## mma.sync.m16n8k32.s8 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-82b9860fc846"></a>`mma.sync.m16n8k32.s8` | 外部源带 satfinite，前期资料 本地 IMMA.16832.S8.S8 正例未写 satfinite；第三方 Gate1 是文档审计。不能由 ISA 研究给时长。 | `mma_sync/probe/mma.cu:98；原字段复核` · `get i:mma.sync.m16n8k32.s8/merged` |

## movmatrix.m8n8.trans.b16 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-0e244a7cc059"></a>`movmatrix.m8n8.trans.b16` | MOVM 寄存器重排，外部 LDSM/STSM 的 memory acceptance 不能赋给 MOVM。 | `shared.b300.r2；原字段复核` · `get i:movmatrix.m8n8.trans.b16/merged` |

## stmatrix.x4 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-995475dfe804"></a>`stmatrix.x4` | 存在明确 x4 shared.b16 源码；外部 STSM 类 issue/acceptance 和版本中的 structural service_owner 不给单个 x4 路径的实测时长。 | `shared/probe/smem.cu:252；shared.b300.r2,r2b` · `get i:stmatrix.x4/merged` |
