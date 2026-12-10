# E20011 位操作、解量化与重排

按实际 SASS 区分 LOP3、PRMT、SHF、FLO 和 POPC，再计算热循环中每个目标操作的依赖或独立发射。重排和解包的指令费用与量化格式节省的 HBM 字节是不同量。

**移位、位计数和字节重排在哪些链上占用 ALU？**

<a id="dequant-bitops-variants"></a>

## dequant bitops · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `bfe.u32` | SHF.R+SGXT | latency=8.6 cyc [cyc] |
| `bfi.b32` | SHF.L+LOP3.LUT | latency=10 cyc [cyc] |
| `bfind.u32` | FLO.U32 | latency=15 cyc [cyc] |
| `brev.b32` | BREV | latency=18 cyc [cyc] |
| `lop3.b32` | LOP3.LUT | latency=4.44 cyc [cyc] |
| `mma.sync.m16n8k16` | HMMA.16816.F32 | 作者判读 correctness=pass [verdict] |
| `popc.b32` | POPC | latency=13 cyc [cyc] |
| `prmt.b32` | PRMT | latency=4.44 cyc [cyc] |
| `shf.l.wrap.b32` | SHF.L.W.U32.HI | latency=4.44 cyc [cyc] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `bfe.u32` · `SHF.R+SGXT` | 实测 latency 8.6 cyc | clock64 · 独立试验 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · cuobjdump-SASS · 常量位抽取需 SHF 与 SGXT，动态位域还需 PRMT |
| `bfi.b32` · `SHF.L+LOP3.LUT` | 实测 latency 10 cyc | clock64 · 独立试验 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · cuobjdump-SASS · 位插入的常量路径至少 SHF 加 LOP3，变量路径另有 PRMT/BMSK |
| `bfind.u32` · `FLO.U32` | 实测 latency 15 cyc | clock64 · 独立试验 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 |
| `brev.b32` · `BREV` | 实测 latency 18 cyc | clock64 · 独立试验 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 |
| `lop3.b32` · `LOP3.LUT` | 实测 latency 4.44 cyc | clock64 · 独立试验 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · full 256-immLut × 4096 random exhaustion (1.05M checks, 0 mismatch) · LOP3 以三个输入位拼查表索引，真值表可由逻辑式代入 F0/CC/AA 生成 |
| `mma.sync.m16n8k16` · `HMMA.16816.F32` | 作者判读 correctness pass | random+host-ref · 独立试验 · random vs fp32 · INT4 解量化的 FP16 喂给 m16n8k16 MMA，与 FP32 参考最大相对误差零 |
| `popc.b32` · `POPC` | 实测 latency 13 cyc | clock64 · 独立试验 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 |
| `prmt.b32` · `PRMT` | 实测 latency 4.44 cyc | clock64 · 独立试验 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · ncu-pipe-metric · 独立吞吐 PRMT 与 LOP3 各 18.3 Top/s，BREV 为 9.6 Top/s |
| `shf.l.wrap.b32` · `SHF.L.W.U32.HI` | 实测 latency 4.44 cyc | clock64 · 独立试验 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · random (0 mismatch) · 左漏斗移位的 wrap 用 c&31，clamp 在 32 封顶，具体输出半字的原文公式待核 |

<a id="dequant-bitops"></a>

## dequant bitops：按拼法选择计量窗口

把解包、位操作、类型转换和后续乘加分别定位到实际 SASS，再比较依赖链。

<a id="dequant-bitops-assembly-targets"></a>

## dequant bitops：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`<br>m16n8k16.row.col.f32.f16.f16.f32 | rc=0 · 0050: HMMA.16816.F32 R4, R4, R4, R4 &#124; 0060: @!UPT UIADD3 URZ, UPT, UPT, URZ, URZ, URZ | rc=0 · 0050: HMMA.16816.F32 R4, R4, R4, R4 &#124; 0060: @!UPT UIADD3 URZ, UPT, UPT, URZ, URZ, URZ | rc=0 · 0050: HMMA.16816.F32 R4, R4, R4, R4 &#124; 0060: @!UPT UIADD3 URZ, UPT, UPT, URZ, URZ, URZ |

<a id="dequant-bitops-machine-code"></a>

## dequant bitops · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 默认字节置换降低为一条 PRMT | SASS 静态检查，cuobjdump-SASS |
| 六种定向/广播/边缘模式各用带对应后缀的一条 PRMT | SASS 静态检查，cuobjdump-SASS |
| 三输入布尔查表用单条 LOP3.LUT | SASS 静态检查，cuobjdump-SASS |
| SHF 左右移的 wrap 生成带 W 的 SASS，clamp 无 W | SASS 静态检查，cuobjdump-SASS |
| 最高位搜索用 FLO.U32，返回移位量时加 SH | SASS 静态检查，cuobjdump-SASS |
| 位逆序与计数分别降低成 BREV 与 POPC | SASS 静态检查，cuobjdump-SASS |
| 常量位抽取需 SHF 与 SGXT，动态位域还需 PRMT | SASS 静态检查，cuobjdump-SASS |
| 位插入的常量路径至少 SHF 加 LOP3，变量路径另有 PRMT/BMSK | SASS 静态检查，cuobjdump-SASS |
| 最多三个输入的布尔链 ptxas 可融合为单 LOP3，显式 LUT 可固定表达式 | SASS 静态检查，SASS |
| 快速反量化约 1.5 指令/元素，朴素路径约 2.9，另有不同宽度写回 | SASS 静态检查，SASS count |
| 在共同目标 sm_90a 上，12.8 与 13.2 的 32 行位操作码相同，此项是跨版本对照 | SASS 静态检查，cuobjdump-SASS cross-version |

<a id="dequant-bitops-operands-and-participants"></a>

## dequant bitops · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| PRMT/LOP3/SHF 等走 ALU，POPC/BREV/FLO 走 XU，测得 13–18 周期 | clock64 计时、NCU 计数器，ncu sm__inst_executed_pipe_alu/xu + clock64 |
| LOP3 以三个输入位拼查表索引，真值表可由逻辑式代入 F0/CC/AA 生成 | 随机输入/种子，full 256-immLut × 4096 random exhaustion (1.05M checks, 0 mismatch) |
| 三输入与/或/异或为 80/FE/96，EA 表示与后或，6A 为与后异或，CA 为选位 | truth-table verified |
| PRMT 默认按选择器每 nibble 的低三位选源字节，高位置一则广播其符号位 | 随机输入/种子，probe→model→random 200k (0 mismatch) |
| F4E 从 c 的低两位指定处向前取连续四字节 | 随机输入/种子，random 200k |
| B4E 从 c 的低两位指定处逆向取四个字节，跨界模 8 | 随机输入/种子，random 200k |
| RC8 把选中的一字节复制到四个字节 | 随机输入/种子，random 200k |
| ECL/ECR 分别把越过左/右边界的选择夹到边缘字节 | 随机输入/种子，random 200k |
| RC16 由 c 的最低位从 a 选半字并重复 | 随机输入/种子，random 200k |
| 左漏斗移位的 wrap 用 c&31，clamp 在 32 封顶，具体输出半字的原文公式待核 | 随机输入/种子，random (0 mismatch) |
| 右漏斗移位可一次对齐跨字位流，62500 个跨界样本均通过，wrap/clamp 边界不同 | 随机输入/种子，random |
| 无符号 BFE 先右移再按长度取低位，零长度给零 | 随机输入/种子，random |
| 有符号 BFE 从提取最高位扩展符号，零长度给零 | 随机输入/种子，random |
| BFI 在 base 的指定掩码内写入 ins 的低位 | 随机输入/种子，random |
| BFIND 返回最高置位编号，零输入给全 1，shiftamt 变体给归一化移位量 | 随机输入/种子，random |
| ballot 配 FLO 可取最大命中 lane，配 POPC 可计数，反转位序可定位最低命中 lane | 随机输入/种子，random |
| u4 解包经四次字节置换、查表注入 half 指数和 half2 仿射校正，160 万元素对齐 | 随机输入/种子、逐元素/位对照、运行返回/正确性 |
| s8 经字节符号扩展、LOP3 注入偏置、half2 减 1536，120 万元素无误 | 随机输入/种子、逐元素/位对照，random bit-exact |
| FP4 查表、算位和原生解包三路在各 160 万元素吻合，低 nibble 对输出 lane0 | 随机输入/种子、逐元素/位对照，random bit-exact |
| INT4 解量化的 FP16 喂给 m16n8k16 MMA，与 FP32 参考最大相对误差零 | 随机输入/种子，random vs fp32 · [m16n8k16] |
| 每 128 元素一组，以一条 HFMA2 实现带 scale 的 nibble 去偏，最大相对误差 0.0005 | 随机输入/种子，random |
| 128M 元素独立反量化的 DRAM/计算利用 58.5%/27.8%，写 FP16 占约八成流量，融合时输入 INT4 为 0.5B/元素 | NCU 计数器，ncu-SOL |
| 解码占 ALU/FMA/LSU，与异步 TC 路径不同，可尝试跨 tile 重叠 | inference from 实测 pipe attribution |
| LOP3 把 EA 错写 6A，十万样本有 99996 个不同 | 随机输入/种子、负对照，random neg-control |
| 同 selector 误换默认 PRMT 与 F4E，探针的字节全部错位 | 随机输入/种子、负对照，random neg-control |
| 移量 40 时 wrap 与 clamp 在此对照全部不同 | 随机输入/种子、负对照，random neg-control · [n=40] |
| INT4 负 nibble 需符号扩展，误用无符号提取时 50192 个负例全错 | 随机输入/种子、负对照，random neg-control |

<a id="dequant-bitops-dependency-latency"></a>

## dequant bitops · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 | clock64 计时，clock64 dependency-chain · 显式依赖链 |

<a id="dequant-bitops-issue-rate"></a>

## dequant bitops · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 独立吞吐 PRMT 与 LOP3 各 18.3 Top/s，BREV 为 9.6 Top/s | NCU 计数器，ncu-pipe-metric |

<a id="dequant-bitops-invalid-inputs"></a>

## dequant bitops · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| M16N8K64、G16、逐行逐 K 组 scale，正常 0/128 坏值，强制 scale=1 则 128/128 失败 | 随机输入/种子、负对照，random + neg-control |
| BFE/BFI 的尾端超出 32 位时在 bit31 截止，未报告范围错误 | 随机输入/种子、负对照，random neg-control |

<a id="dequant-bitops-independent-controls"></a>

## mma.sync.m16n8k16 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `mma.sync.m16n8k16` | 独立源码包含同 f16 HMMA 形状，公布的 v3r1 摘要数字是 DMMA，r6 experimental 又是稀疏 HMMA，有 call。 不能把两条数字给 dense f16。 |

<a id="flo"></a>

## FLO

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=INT-ALU，被测指令=FLO，格式=int32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FLO · 汇总工况 · FLO · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 15.874；元素率 (elem/cyc/SM) = 15.874；单 warp 占用 (cyc/unit/warp) = 8.0635；回边均摊 (cyc/loop-instr) = 7.7024 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 128；全块寄存器 (reg32) = 9472；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FLO.U32×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| FLO · 汇总工况 · FLO · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 1.778；元素率 (elem/cyc/SM) = 1.778；单 warp 占用 (cyc/unit/warp) = 18.0003；回边均摊 (cyc/loop-instr) = 16.4574；返回延迟=18.0 cyc，依赖链斜率=18.0 cyc/op，循环截距=0.008 cyc，拟合 R²=1.0 R²，依赖长度4→72.008 cyc/iter，依赖长度8→144.0096 cyc/iter，依赖长度16→288.008 cyc/iter，依赖长度32→576.0096 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FLO.U32×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| FLO · 汇总工况 · FLO · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 3.969；元素率 (elem/cyc/SM) = 3.969；单 warp 占用 (cyc/unit/warp) = 8.0011；回边均摊 (cyc/loop-instr) = 7.7024；拟合 R²=1.0 R²，独立链斜率=8.0011 cyc/warp-instr，拟合截距=3.992 cyc，独立累加器8→68.0032 cyc/iter，独立累加器16→132.0064 cyc/iter，独立累加器32→260.032 cyc/iter，独立累加器64→516.064 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FLO.U32×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| FLO · 汇总工况 · FLO · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 16.0；元素率 (elem/cyc/SM) = 16.0；单 warp 占用 (cyc/unit/warp) = 64.0006；回边均摊 (cyc/loop-instr) = 46.5459 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FLO.U32×8, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="flo-missing-fields"></a>

## flo · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| FLO | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| FLO | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="lop3"></a>

## LOP3

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=INT-ALU，被测指令=LOP3，格式=int32，谓词=all-32-lane，GPU=1。

固定条件：未给定计时起止，共跑=exclusive，阶段=sched。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| LOP3 · warp 与调度器放置 · LOP3 · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率=9.845 op/cyc/SM，元素率=9.845 elem/cyc/SM，单 warp 占用=3.2504 cyc/unit/warp，回边均摊=2.3639 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；该工况的其他量 = 回边指令数=11 code instruction count，回边目标指令=8 code instruction count，期望目标指令=8 code instruction count；静态回边：BRA.U×1, LOP3.LUT×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · warp 与调度器放置 · LOP3 · 实测 · 线程=288，掩码=0x111，活动 warp=[0, 4, 8]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率=3.877 op/cyc/SM，元素率=3.877 elem/cyc/SM，单 warp 占用=24.7605 cyc/unit/warp，回边均摊=6.1901 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 288；全块寄存器 (reg32) = 5760；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · warp 与调度器放置 · LOP3 · 实测 · 线程=160，掩码=0x11，活动 warp=[0, 4]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率=2.783 op/cyc/SM，元素率=2.783 elem/cyc/SM，单 warp 占用=23.0005 cyc/unit/warp，回边均摊=5.7501 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 160；全块寄存器 (reg32) = 3200；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · warp 与调度器放置 · LOP3 · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率=2.783 op/cyc/SM，元素率=2.783 elem/cyc/SM，单 warp 占用=23.0004 cyc/unit/warp，回边均摊=5.7501 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · warp 与调度器放置 · LOP3 · 阻塞或无有效目标数 · 线程=928，掩码=0x11111111，活动 warp=[0, 4, 8, 12, 16, 20, 24, 28]，调度器=[0]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 928；该工况的其他量 = 启动资源/regs_needed=68672 见字段，未标独立单位，启动资源/regs_avail_per_sm=65536 见字段，未标独立单位 |
| LOP3 · warp 与调度器放置 · LOP3 · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=64，依赖=all-independent | 操作率=28.631 op/cyc/SM，元素率=28.631 elem/cyc/SM，单 warp 占用=2.2354 cyc/unit/warp，回边均摊=2.1039 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 64；全块寄存器 (reg32) = 4736；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · warp 与调度器放置 · LOP3 · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率=14.315 op/cyc/SM，元素率=14.315 elem/cyc/SM，单 warp 占用=2.2354 cyc/unit/warp，回边均摊=2.1039 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · warp 与调度器放置 · LOP3 · 实测 · 线程=160，掩码=0x11，活动 warp=[0, 4]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率=15.991 op/cyc/SM，元素率=15.991 elem/cyc/SM，单 warp 占用=4.0022 cyc/unit/warp，回边均摊=3.7668 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 160；全块寄存器 (reg32) = 11840；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×64, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，LOP3，共跑=exclusive，阶段=ilp。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| LOP3 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 12.957；元素率 (elem/cyc/SM) = 12.957；单 warp 占用 (cyc/unit/warp) = 2.4697；回边均摊 (cyc/loop-instr) = 2.1953 | 每线程寄存器 (reg32/thread) = 41；每块线程数 (count) = 32；全块寄存器 (reg32) = 1312；该工况的其他量 = 回边指令数=36 code instruction count，回边目标指令=32 code instruction count，期望目标指令=32 code instruction count；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 23.0004；回边均摊 (cyc/loop-instr) = 5.7501 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 10.239；元素率 (elem/cyc/SM) = 10.239；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 3.5717 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；该工况的其他量 = 回边指令数=7 code instruction count，回边目标指令=4 code instruction count，期望目标指令=4 code instruction count；静态回边：BRA.U×1, LOP3.LUT×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 5.12；元素率 (elem/cyc/SM) = 5.12；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 3.5717 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；该工况的其他量 = 回边指令数=7 code instruction count，回边目标指令=4 code instruction count，期望目标指令=4 code instruction count；静态回边：BRA.U×1, LOP3.LUT×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 19.69；元素率 (elem/cyc/SM) = 19.69；单 warp 占用 (cyc/unit/warp) = 3.2504；回边均摊 (cyc/loop-instr) = 2.3639 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 64；全块寄存器 (reg32) = 1408；该工况的其他量 = 回边指令数=11 code instruction count，回边目标指令=8 code instruction count，期望目标指令=8 code instruction count；静态回边：BRA.U×1, LOP3.LUT×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 11.5004；回边均摊 (cyc/loop-instr) = 4.6002 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；该工况的其他量 = 回边指令数=5 code instruction count，回边目标指令=2 code instruction count，期望目标指令=2 code instruction count；静态回边：BRA.U×1, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 5.565；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 11.5004；回边均摊 (cyc/loop-instr) = 4.6002 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；该工况的其他量 = 回边指令数=5 code instruction count，回边目标指令=2 code instruction count，期望目标指令=2 code instruction count；静态回边：BRA.U×1, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 9.845；元素率 (elem/cyc/SM) = 9.845；单 warp 占用 (cyc/unit/warp) = 3.2504；回边均摊 (cyc/loop-instr) = 2.3639 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；该工况的其他量 = 回边指令数=11 code instruction count，回边目标指令=8 code instruction count，期望目标指令=8 code instruction count；静态回边：BRA.U×1, LOP3.LUT×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=16，依赖=all-independent | 操作率 (op/cyc/SM) = 10.892；元素率 (elem/cyc/SM) = 10.892；单 warp 占用 (cyc/unit/warp) = 2.9379；回边均摊 (cyc/loop-instr) = 2.3503 | 每线程寄存器 (reg32/thread) = 29；每块线程数 (count) = 32；全块寄存器 (reg32) = 928；该工况的其他量 = 回边指令数=20 code instruction count，回边目标指令=16 code instruction count，期望目标指令=16 code instruction count；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×16, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=16，依赖=all-independent | 操作率 (op/cyc/SM) = 21.784；元素率 (elem/cyc/SM) = 21.784；单 warp 占用 (cyc/unit/warp) = 2.9379；回边均摊 (cyc/loop-instr) = 2.3503 | 每线程寄存器 (reg32/thread) = 29；每块线程数 (count) = 64；全块寄存器 (reg32) = 1856；回边指令数 (条) = 20；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×16, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 28.631；元素率 (elem/cyc/SM) = 28.631；单 warp 占用 (cyc/unit/warp) = 2.2354；回边均摊 (cyc/loop-instr) = 2.1039 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 64；全块寄存器 (reg32) = 4736；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 25.914；元素率 (elem/cyc/SM) = 25.914；单 warp 占用 (cyc/unit/warp) = 2.4697；回边均摊 (cyc/loop-instr) = 2.1953 | 每线程寄存器 (reg32/thread) = 41；每块线程数 (count) = 64；全块寄存器 (reg32) = 2624；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| LOP3 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.315；元素率 (elem/cyc/SM) = 14.315；单 warp 占用 (cyc/unit/warp) = 2.2354；回边均摊 (cyc/loop-instr) = 2.1039 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×64, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，LOP3，独立累加器=8，依赖=all-independent，阶段=coex。

共同值：共存/over_control_x = 1.0 ratio。

同一格的值依表头顺序排列。 — 表示该工况未给此项。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| LOP3 · 混合负载 · 线程=512，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 9.051 / 3.5356 / 3.2511；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.5356 / 1.0875088431607765 / 1.0875088431607765；共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) = 9.843 / 9.051 / 0.918；共跑 summed_vs_best_solo (ratio) = 1.0905211825662908 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 512；全块寄存器 (reg32) = 11776 |
| LOP3 · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 9.845 / 3.2504 / 3.2504；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.2504 / 1.0 / 1.0；共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) = 9.845 / 9.845 / 1.0；共跑 summed_vs_best_solo (ratio) = 1.1710512950736414 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 128；全块寄存器 (reg32) = 2944 |
| LOP3 · 混合负载 · 线程=128，掩码=0xe，活动 warp=[1, 2, 3]，调度器=[1, 2, 3]，共跑=with FFMA (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 29.534 / 3.2505 / 3.2505；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.2505 / 1.0 / 1.0；共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) = 29.534 / 29.534 / 1.0；共跑 summed_vs_best_solo (ratio) = 1.376819936344552 | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 128；全块寄存器 (reg32) = 3584 |
| LOP3 · 汇总工况 · LOP3 · 未给定计时起止，实测，依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit)，共跑=exclusive | 操作率=7.314 op/cyc/SM，元素率=7.314 elem/cyc/SM，返回延迟=4.161 cyc，单 warp 占用=4.3753 cyc/unit/warp，回边均摊=3.8892 cyc/loop-instr，依赖链斜率=4.1608 cyc/op，循环截距=6.097 cyc，拟合 R²=0.99936 R²，依赖长度4→24.0104 cyc/iter，依赖长度8→39.0104 cyc/iter，依赖长度16→71.0096 cyc/iter，依赖长度32→140.0096 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；该工况的其他量 = 回边指令数=36 code instruction count，回边目标指令=32 code instruction count，期望目标指令=32 code instruction count；静态回边：BRA.U×1, IMAD.MOV.U32×1, LOP3.LUT×32, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

| 失败原因、输入与证据边界 |
| --- |
| 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量，[928 threads]，U1_unit=INT-ALU，U2_instr=LOP3，U3_fmt=int32，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=928，mask=0x11111111，负对照 |

<a id="lop3-missing-fields"></a>

## lop3 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| LOP3 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 20 |
| LOP3 | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed 为 null | 3 |
| LOP3 | coexist_degradation、pct_of_structural_limit 为 null | 1 |
| LOP3 | U5_conc/warps_total、coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、sass、throughput_op_per_cyc_sm 为 null | 1 |

<a id="popc"></a>

## POPC

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=INT-ALU，被测指令=POPC，格式=int32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| POPC · 汇总工况 · POPC · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 4.0；元素率 (elem/cyc/SM) = 4.0；单 warp 占用 (cyc/unit/warp) = 7.9793；回边均摊 (cyc/loop-instr) = 7.6427；独立链斜率=7.9793 cyc/warp-instr，拟合截距=1.645 cyc，拟合 R²=0.99997 R²，独立累加器8→66.0024 cyc/iter，独立累加器16→128.0048 cyc/iter，独立累加器32→258.0288 cyc/iter，独立累加器64→512.0576 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, POPC×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| POPC · 汇总工况 · POPC · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 15.998；元素率 (elem/cyc/SM) = 15.998；单 warp 占用 (cyc/unit/warp) = 8.0009；回边均摊 (cyc/loop-instr) = 7.6427 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 128；全块寄存器 (reg32) = 9472；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, POPC×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| POPC · 汇总工况 · POPC · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 16.0；元素率 (elem/cyc/SM) = 16.0；单 warp 占用 (cyc/unit/warp) = 64.0005；回边均摊 (cyc/loop-instr) = 46.5458 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, POPC×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| POPC · 汇总工况 · POPC · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 1.778；元素率 (elem/cyc/SM) = 1.778；单 warp 占用 (cyc/unit/warp) = 18.0003；回边均摊 (cyc/loop-instr) = 16.4574；拟合 R²=1.0 R²，返回延迟=18.0 cyc，依赖链斜率=18.0 cyc/op，循环截距=0.009 cyc，依赖长度4→72.0088 cyc/iter，依赖长度8→144.0096 cyc/iter，依赖长度16→288.008 cyc/iter，依赖长度32→576.0096 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, POPC×32, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="popc-missing-fields"></a>

## popc · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| POPC | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| POPC | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="prmt"></a>

## PRMT

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=INT-ALU，被测指令=PRMT，格式=int32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| PRMT · 汇总工况 · PRMT · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 7.211；元素率 (elem/cyc/SM) = 7.211；单 warp 占用 (cyc/unit/warp) = 4.4378；回边均摊 (cyc/loop-instr) = 3.7371；返回延迟=4.074 cyc，依赖链斜率=4.0739 cyc/op，循环截距=11.402 cyc，拟合 R²=0.99994 R²，依赖长度4→28.01 cyc/iter，依赖长度8→44.0104 cyc/iter，依赖长度16→76.0096 cyc/iter，依赖长度32→142.0096 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 38；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, IMAD.U32×2, PRMT×32, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×1 |
| PRMT · 汇总工况 · PRMT · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 55.704；元素率 (elem/cyc/SM) = 55.704；单 warp 占用 (cyc/unit/warp) = 2.2979；回边均摊 (cyc/loop-instr) = 1.9874 | 每线程寄存器 (reg32/thread) = 77；每块线程数 (count) = 128；全块寄存器 (reg32) = 9856；回边指令数 (条) = 74；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.U32×4, MOV×2, PRMT×64, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×1 |
| PRMT · 汇总工况 · PRMT · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 52.506；元素率 (elem/cyc/SM) = 52.506；单 warp 占用 (cyc/unit/warp) = 19.5024；回边均摊 (cyc/loop-instr) = 10.4013 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 15；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD.U32×4, PRMT×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| PRMT · 汇总工况 · PRMT · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 13.926；元素率 (elem/cyc/SM) = 13.926；单 warp 占用 (cyc/unit/warp) = 2.049；回边均摊 (cyc/loop-instr) = 1.9874；拟合 R²=0.99899 R²，独立链斜率=2.049 cyc/warp-instr，拟合截距=16.557 cyc，独立累加器8→31.0032 cyc/iter，独立累加器16→51.0064 cyc/iter，独立累加器32→83.0304 cyc/iter，独立累加器64→147.0656 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 77；每块线程数 (count) = 32；全块寄存器 (reg32) = 2464；回边指令数 (条) = 74；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.U32×4, MOV×2, PRMT×64, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="prmt-missing-fields"></a>

## prmt · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| PRMT | coexist_degradation、pct_of_structural_limit 为 null | 1 |
| PRMT | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |

<a id="shf"></a>

## SHF

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=INT-ALU，被测指令=SHF，格式=int32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| SHF · 汇总工况 · SHF · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.315；元素率 (elem/cyc/SM) = 14.315；单 warp 占用 (cyc/unit/warp) = 2.0609；回边均摊 (cyc/loop-instr) = 2.1039；独立链斜率=2.0609 cyc/warp-instr，拟合截距=11.948 cyc，拟合 R²=0.99845 R²，独立累加器8→26.0032 cyc/iter，独立累加器16→47.0064 cyc/iter，独立累加器32→79.0304 cyc/iter，独立累加器64→143.0656 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.MOV.U32×1, SHF.L.W.U32.HI×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| SHF · 汇总工况 · SHF · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 63.246；元素率 (elem/cyc/SM) = 63.246；单 warp 占用 (cyc/unit/warp) = 16.1908；回边均摊 (cyc/loop-instr) = 11.7751 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, SHF.L.W.U32.HI×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| SHF · 汇总工况 · SHF · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 7.314；元素率 (elem/cyc/SM) = 7.314；单 warp 占用 (cyc/unit/warp) = 4.3753；回边均摊 (cyc/loop-instr) = 3.8892；拟合 R²=0.99936 R²，返回延迟=4.161 cyc，依赖链斜率=4.1608 cyc/op，循环截距=6.097 cyc，依赖长度4→24.0104 cyc/iter，依赖长度8→39.0104 cyc/iter，依赖长度16→71.0096 cyc/iter，依赖长度32→140.0096 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, IMAD.MOV.U32×1, SHF.L.W.U32.HI×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| SHF · 汇总工况 · SHF · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 57.262；元素率 (elem/cyc/SM) = 57.262；单 warp 占用 (cyc/unit/warp) = 2.2354；回边均摊 (cyc/loop-instr) = 2.1039 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 128；全块寄存器 (reg32) = 9472；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD.MOV.U32×1, SHF.L.W.U32.HI×64, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="shf-missing-fields"></a>

## shf · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| SHF | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| SHF | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="bit-rearrangement"></a>

## dequant bitops的测法与边界

MXFP4 的 payload 每元素 0.5 B，每 32 元素一字节 scale。数据/scale 为 536870912/33554432 B，6.25% 针对 payload。元素率 11732.32 Gelem/s。逐条位操作的机制另看指令。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| dequant bitops | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| dequant bitops | 按 PRMT/LOP3/移位组合检查低位格式解包及对 GEMM 的输入合同。 [CUDA 13.2, ncu 2026.1]，[13.2, 2026.1] |
| dequant bitops | 本族实证的消费端为 warp MMA，反量化直连 TCGEN 的完整 GEMM 没有重建。 [5] |
| dequant bitops | 解码下一 tile 与 TCGEN 同时活跃的真实 NCU 重叠度未测。 [1, >0] |
| dequant bitops | 12.8 不支持 sm_103a，当前跨版本 SASS 对照只能支持 sm_90a，缺 12.6。 [sm_103a, sm_90a]，[12.8, 12.6] |
| dequant bitops | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / shfl sync / available | true 实测 | — |
| SM / subpartition / shfl sync / bfly dep chain latency cycles | 26.0 实测 | — |

[E20011 dequant bitops · 助记符、SASS 与时间窗](#dequant-bitops-variants) · [E20025 format xbytes · 测量与输入条件](../memory/E20025-packed-payload-scale-and-transfer-bytes.md#format-xbytes-conditions)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [打包载荷、scale 与有效字节](../memory/E20025-packed-payload-scale-and-transfer-bytes.md#format-xbytes-conditions) · [PRMT、LOP3、HFMA2 解包的逐元素验证](../tensor/E20041-fp4-matrix-operand-layout-and-scale.md#published-layout-checks)
