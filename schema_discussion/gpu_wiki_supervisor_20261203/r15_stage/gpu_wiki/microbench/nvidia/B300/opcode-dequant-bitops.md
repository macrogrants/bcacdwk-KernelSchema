# dequant bitops：按拼法选择计量窗口

把解包、位操作、类型转换和后续乘加分别定位到实际 SASS，再比较依赖链。先选带类型与修饰符的变体。原键区分实测字段和作者判词；若带宽与等待来自不同的原行，表中分别标出窗口。下方的机制观察和静态汇编用于解释读数。 [返回主题](instructions.md#bfe-u32) · [Wiki 入口](../../../README.md)

ATH 选取的读数与工程判断面向原授权读者。通过固定版本 `4b36474c` 的 `bash b300kb/tools/query.sh get <原键>` 回查各条。

## dequant bitops：按拼法选择计量窗口 · 这条变体测到了什么

| 助记符与作者报告的 SASS | 字段、单位与窗口 | 方法与独立对照 | 出处 |
| --- | --- | --- | --- |
| <a id="v-485c487debad"></a>`bfe.u32` · `SHF.R+SGXT` | 实测 latency 8.6 cyc | clock64 · 独立试验 f:dequant_bitops/M026 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · f:dequant_bitops/M007 · cuobjdump-SASS · 常量位抽取需 SHF 与 SGXT；动态位域还需 PRMT | `get i:bfe.u32/merged` · instruction_measured.csv:22 |
| <a id="v-28db75907afe"></a>`bfi.b32` · `SHF.L+LOP3.LUT` | 实测 latency 10 cyc | clock64 · 独立试验 f:dequant_bitops/M026 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · f:dequant_bitops/M008 · cuobjdump-SASS · 位插入的常量路径至少 SHF 加 LOP3，变量路径另有 PRMT/BMSK | `get i:bfi.b32/merged` · instruction_measured.csv:23 |
| <a id="v-6cdacdea3b20"></a>`bfind.u32` · `FLO.U32` | 实测 latency 15 cyc | clock64 · 独立试验 f:dequant_bitops/M026 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 | `get i:bfind.u32/merged` · instruction_measured.csv:25 |
| <a id="v-6091f21c22ce"></a>`brev.b32` · `BREV` | 实测 latency 18 cyc | clock64 · 独立试验 f:dequant_bitops/M026 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 | `get i:brev.b32/merged` · instruction_measured.csv:26 |
| <a id="v-ad02142a0398"></a>`lop3.b32` · `LOP3.LUT` | 实测 latency 4.44 cyc | clock64 · 独立试验 f:dequant_bitops/M026 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · f:dequant_bitops/M010 · full 256-immLut × 4096 random exhaustion (1.05M checks, 0 mismatch) · LOP3 以三个输入位拼查表索引，真值表可由逻辑式代入 F0/CC/AA 生成 | `get i:lop3.b32/merged` · instruction_measured.csv:20 |
| <a id="v-19c027418686"></a>`mma.sync.m16n8k16` · `HMMA.16816.F32` | 判词 correctness pass | random+host-ref · 独立试验 f:dequant_bitops/M031 · random vs fp32 · INT4 解量化的 FP16 喂给 m16n8k16 MMA，与 FP32 参考最大相对误差零 | `get i:mma.sync.m16n8k16/merged` · instruction_measured.csv:27 |
| <a id="v-14ee9dd50ac1"></a>`popc.b32` · `POPC` | 实测 latency 13 cyc | clock64 · 独立试验 f:dequant_bitops/M026 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 | `get i:popc.b32/merged` · instruction_measured.csv:24 |
| <a id="v-18466fc52324"></a>`prmt.b32` · `PRMT` | 实测 latency 4.44 cyc | clock64 · 独立试验 f:dequant_bitops/M026 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · f:dequant_bitops/M027 · ncu-pipe-metric · 独立吞吐 PRMT 与 LOP3 各 18.3 Top/s，BREV 为 9.6 Top/s | `get i:prmt.b32/merged` · instruction_measured.csv:19 |
| <a id="v-045e8f7d186c"></a>`shf.l.wrap.b32` · `SHF.L.W.U32.HI` | 实测 latency 4.44 cyc | clock64 · 独立试验 f:dequant_bitops/M026 · clock64 dependency-chain · 依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 · f:dequant_bitops/M019 · random (0 mismatch) · 左漏斗移位的 wrap 用 c&31，clamp 在 32 封顶；具体输出半字的原文公式待核 | `get i:shf.l.wrap.b32/merged` · instruction_measured.csv:21 |

## dequant bitops：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| <a id="v-03a18421a67b"></a>`mma.sync.aligned.m16n8k16.row.col.f32.f16.f16.f32 {r5,r6,r7,r8},{r1,r2,r3,r4},{r1,r2},{r1,r2,r3,r4};`<br>m16n8k16.row.col.f32.f16.f16.f32 · [ISA](https://docs.nvidia.com/cuda/archive/13.1.1/parallel-thread-execution/index.html#warp-level-matrix-instructions-mma) | rc=0 · 0050: HMMA.16816.F32 R4, R4, R4, R4 &#124; 0060: @!UPT UIADD3 URZ, UPT, UPT, URZ, URZ, URZ · `85226fece4e8d8e7` | rc=0 · 0050: HMMA.16816.F32 R4, R4, R4, R4 &#124; 0060: @!UPT UIADD3 URZ, UPT, UPT, URZ, URZ, URZ · `6ffd042c1ba724c5` | rc=0 · 0050: HMMA.16816.F32 R4, R4, R4, R4 &#124; 0060: @!UPT UIADD3 URZ, UPT, UPT, URZ, URZ, URZ · `cb1c5176ed307be5` |

## dequant bitops 的探针判断 · 编译器实际生成什么

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-ce52315463ea"></a>默认字节置换降低为一条 PRMT | SASS 静态检查；cuobjdump-SASS | `get f:dequant_bitops/M001` |
| <a id="v-6b615a5cfbe8"></a>六种定向/广播/边缘模式各用带对应后缀的一条 PRMT | SASS 静态检查；cuobjdump-SASS | `get f:dequant_bitops/M002` |
| <a id="v-125a793401d9"></a>三输入布尔查表用单条 LOP3.LUT | SASS 静态检查；cuobjdump-SASS | `get f:dequant_bitops/M003` |
| <a id="v-63f91159f144"></a>SHF 左右移的 wrap 生成带 W 的 SASS，clamp 无 W | SASS 静态检查；cuobjdump-SASS | `get f:dequant_bitops/M004` |
| <a id="v-408f2ec27d27"></a>最高位搜索用 FLO.U32，返回移位量时加 SH | SASS 静态检查；cuobjdump-SASS | `get f:dequant_bitops/M005` |
| <a id="v-015b95cb69a1"></a>位逆序与计数分别降低成 BREV 与 POPC | SASS 静态检查；cuobjdump-SASS | `get f:dequant_bitops/M006` |
| <a id="v-4d2f5ae695cb"></a>常量位抽取需 SHF 与 SGXT；动态位域还需 PRMT | SASS 静态检查；cuobjdump-SASS | `get f:dequant_bitops/M007` |
| <a id="v-65bacb5f163a"></a>位插入的常量路径至少 SHF 加 LOP3，变量路径另有 PRMT/BMSK | SASS 静态检查；cuobjdump-SASS | `get f:dequant_bitops/M008` |
| <a id="v-ea14fd8e5a47"></a>最多三个输入的布尔链 ptxas 可融合为单 LOP3；显式 LUT 可固定表达式 | SASS 静态检查；SASS | `get f:dequant_bitops/M012` |
| <a id="v-618aba5b8af2"></a>快速反量化约 1.5 指令/元素，朴素路径约 2.9，另有不同宽度写回 | SASS 静态检查；SASS count | `get f:dequant_bitops/M034` |
| <a id="v-b804a59badc5"></a>在共同目标 sm_90a 上，12.8 与 13.2 的 32 行位操作码相同，此项是跨版本对照 | SASS 静态检查；cuobjdump-SASS cross-version | `get f:dequant_bitops/M042` |

## dequant bitops 的探针判断 · 布局、参与者和运行结果

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-d48b120699fd"></a>PRMT/LOP3/SHF 等走 ALU；POPC/BREV/FLO 走 XU，测得 13–18 周期 | clock64 计时、NCU 计数器；ncu sm__inst_executed_pipe_alu/xu + clock64 | `get f:dequant_bitops/M009` |
| <a id="v-326e7d67a1b1"></a>LOP3 以三个输入位拼查表索引，真值表可由逻辑式代入 F0/CC/AA 生成 | 随机输入/种子；full 256-immLut × 4096 random exhaustion (1.05M checks, 0 mismatch) | `get f:dequant_bitops/M010` |
| <a id="v-908ba6ab953e"></a>三输入与/或/异或为 80/FE/96，EA 表示与后或，6A 为与后异或，CA 为选位 | 方法类别见本行报告方法/试验名；truth-table verified | `get f:dequant_bitops/M011` |
| <a id="v-f66417788e65"></a>PRMT 默认按选择器每 nibble 的低三位选源字节，高位置一则广播其符号位 | 随机输入/种子；probe→model→random 200k (0 mismatch) | `get f:dequant_bitops/M013` |
| <a id="v-54ffb93674aa"></a>F4E 从 c 的低两位指定处向前取连续四字节 | 随机输入/种子；random 200k | `get f:dequant_bitops/M014` |
| <a id="v-75911a16072d"></a>B4E 从 c 的低两位指定处逆向取四个字节，跨界模 8 | 随机输入/种子；random 200k | `get f:dequant_bitops/M015` |
| <a id="v-a3e766067be9"></a>RC8 把选中的一字节复制到四个字节 | 随机输入/种子；random 200k | `get f:dequant_bitops/M016` |
| <a id="v-f63b286bed79"></a>ECL/ECR 分别把越过左/右边界的选择夹到边缘字节 | 随机输入/种子；random 200k | `get f:dequant_bitops/M017` |
| <a id="v-692f4f3d184a"></a>RC16 由 c 的最低位从 a 选半字并重复 | 随机输入/种子；random 200k | `get f:dequant_bitops/M018` |
| <a id="v-7c395949a317"></a>左漏斗移位的 wrap 用 c&31，clamp 在 32 封顶；具体输出半字的原文公式待核 | 随机输入/种子；random (0 mismatch) | `get f:dequant_bitops/M019` |
| <a id="v-f42abc624939"></a>右漏斗移位可一次对齐跨字位流，62500 个跨界样本均通过，wrap/clamp 边界不同 | 随机输入/种子；random | `get f:dequant_bitops/M020` |
| <a id="v-af47b5b012dc"></a>无符号 BFE 先右移再按长度取低位，零长度给零 | 随机输入/种子；random | `get f:dequant_bitops/M021` |
| <a id="v-61bd3955e19c"></a>有符号 BFE 从提取最高位扩展符号；零长度给零 | 随机输入/种子；random | `get f:dequant_bitops/M022` |
| <a id="v-0df7a60dd7e4"></a>BFI 在 base 的指定掩码内写入 ins 的低位 | 随机输入/种子；random | `get f:dequant_bitops/M023` |
| <a id="v-f97d16a6ece2"></a>BFIND 返回最高置位编号，零输入给全 1，shiftamt 变体给归一化移位量 | 随机输入/种子；random | `get f:dequant_bitops/M024` |
| <a id="v-6271d9cc7f92"></a>ballot 配 FLO 可取最大命中 lane，配 POPC 可计数，反转位序可定位最低命中 lane | 随机输入/种子；random | `get f:dequant_bitops/M025` |
| <a id="v-b9d12670dab1"></a>u4 解包经四次字节置换、查表注入 half 指数和 half2 仿射校正，160 万元素对齐 | 随机输入/种子、逐元素/位对照、运行返回/正确性；回原子 /measured_via | `get f:dequant_bitops/M028` |
| <a id="v-1c90fd5a297d"></a>s8 经字节符号扩展、LOP3 注入偏置、half2 减 1536；120 万元素无误 | 随机输入/种子、逐元素/位对照；random bit-exact | `get f:dequant_bitops/M029` |
| <a id="v-469a65052ea8"></a>FP4 查表、算位和原生解包三路在各 160 万元素吻合，低 nibble 对输出 lane0 | 随机输入/种子、逐元素/位对照；random bit-exact | `get f:dequant_bitops/M030` |
| <a id="v-d0b2c0acf352"></a>INT4 解量化的 FP16 喂给 m16n8k16 MMA，与 FP32 参考最大相对误差零 | 随机输入/种子；random vs fp32 · [m16n8k16] | `get f:dequant_bitops/M031` |
| <a id="v-1ec9fd52cdb3"></a>每 128 元素一组，以一条 HFMA2 实现带 scale 的 nibble 去偏；最大相对误差 0.0005 | 随机输入/种子；random | `get f:dequant_bitops/M032` |
| <a id="v-6c96a4677f2f"></a>128M 元素独立反量化的 DRAM/计算利用 58.5%/27.8%，写 FP16 占约八成流量；融合时输入 INT4 为 0.5B/元素 | NCU 计数器；ncu-SOL | `get f:dequant_bitops/M035` |
| <a id="v-1c3552301997"></a>解码占 ALU/FMA/LSU，与异步 TC 路径不同，可尝试跨 tile 重叠 | 方法类别见本行报告方法/试验名；inference from measured pipe attribution | `get f:dequant_bitops/M036` |
| <a id="v-06ab716a0724"></a>LOP3 把 EA 错写 6A，十万样本有 99996 个不同 | 随机输入/种子、负对照；random neg-control | `get f:dequant_bitops/M037` |
| <a id="v-c7af40b2b719"></a>同 selector 误换默认 PRMT 与 F4E，探针的字节全部错位 | 随机输入/种子、负对照；random neg-control | `get f:dequant_bitops/M038` |
| <a id="v-f8f2adb7638a"></a>移量 40 时 wrap 与 clamp 在此对照全部不同 | 随机输入/种子、负对照；random neg-control · [n=40] | `get f:dequant_bitops/M040` |
| <a id="v-56b3a67bf822"></a>INT4 负 nibble 需符号扩展；误用无符号提取时 50192 个负例全错 | 随机输入/种子、负对照；random neg-control | `get f:dequant_bitops/M041` |

## dequant bitops 的探针判断 · 需要等待多久

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-b37c9a988a6e"></a>依赖链 cyc/op 为 LOP3/PRMT/SHF 各约 4.44，常量 BFE/BFI 约 8.6/10，BREV/POPC/BFIND 约 18/13/15 | clock64 计时；clock64 dependency-chain · 显式依赖链 | `get f:dequant_bitops/M026` |

## dequant bitops 的探针判断 · 怎样估算发射率或吞吐

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-c6f6b8717e6e"></a>独立吞吐 PRMT 与 LOP3 各 18.3 Top/s，BREV 为 9.6 Top/s | NCU 计数器；ncu-pipe-metric | `get f:dequant_bitops/M027` |

## dequant bitops 的探针判断 · 哪些输入或操作会被拒绝

| 条件下的技术结论 | 观测方法 | 可复核的证据 |
| --- | --- | --- |
| <a id="v-88f5817256e0"></a>M16N8K64、G16、逐行逐 K 组 scale，正常 0/128 坏值；强制 scale=1 则 128/128 失败 | 随机输入/种子、负对照；random + neg-control | `get f:dequant_bitops/M033` |
| <a id="v-acb194003c22"></a>BFE/BFI 的尾端超出 32 位时在 bit31 截止，未报告范围错误 | 随机输入/种子、负对照；random neg-control | `get f:dequant_bitops/M039` |

## mma.sync.m16n8k16 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 | 回源 |
| --- | --- | --- |
| <a id="v-d2750f3da0bb"></a>`mma.sync.m16n8k16` | 独立源码包含同 f16 HMMA 形状，公布的 v3r1 摘要数字是 DMMA；r6 experimental 又是稀疏 HMMA，有 call。不能把两条数字给 dense f16。 | `mma_sync/probe/mma.cu:57；mma_sync.b300.v3r1` · `get i:mma.sync.m16n8k16/merged` |
