# E20010 整数乘加与 uniform 发射

uniform 输入仍可能生成普通 LOP3.LUT、VIADD 或 IADD3。评估 uniform 执行资源先反汇编热循环，再按实际回边算指令数。独立整数乘加和以刚计算的结果为输入的 IMAD 分开取样。

**IMAD 和 uniform XOR+ADD 如何随掩码与调度位置变化？**

<a id="integer-throughput"></a>

## int_alu 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 整数 ALU / 指令 / FLO / 依赖时延（cyc） | 18.0 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / FLO / 峰值操作率（op/cyc/SM） | 16.0 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / FLO / single warp issue cyc per warp instr | 8.0011 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 整数 ALU / 指令 / IADD / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| 整数 ALU / 指令 / IADD / 峰值操作率（op/cyc/SM） | 107.701 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / IADD / single warp issue cyc per warp instr | 0.9511 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 整数 ALU / 指令 / IMAD / 依赖时延（cyc） | 4.161 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / IMAD / 峰值操作率（op/cyc/SM） | 63.247 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / IMAD / single warp issue cyc per warp instr | 2.0609 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 整数 ALU / 指令 / LOP3 / 依赖时延（cyc） | 4.161 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / LOP3 / 峰值操作率（op/cyc/SM） | 63.965 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / LOP3 / single warp issue cyc per warp instr | 2.0609 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 整数 ALU / 指令 / POPC / 依赖时延（cyc） | 18.0 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / POPC / 峰值操作率（op/cyc/SM） | 16.0 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / POPC / single warp issue cyc per warp instr | 7.9793 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 整数 ALU / 指令 / PRMT / 依赖时延（cyc） | 4.074 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / PRMT / 峰值操作率（op/cyc/SM） | 55.704 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / PRMT / single warp issue cyc per warp instr | 2.049 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 整数 ALU / 指令 / SHF / 依赖时延（cyc） | 4.161 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / SHF / 峰值操作率（op/cyc/SM） | 63.246 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 整数 ALU / 指令 / SHF / single warp issue cyc per warp instr | 2.0609 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.int_pipe` | 按 opcode 查实际管线。 该实验的特定 IMAD 观察归 fmaheavy，不能用一条早期 INT/FP32 lane 比覆盖整数指令。 |
| `gpu.gpc.tpc.sm.subpartition.uniform_pipe` | warp 内读取一致数值时可出现 uniform datapath，实际选择以编译目标和 SASS 为准。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| int pipe | 按 opcode 查实际管线。 该实验的特定 IMAD 观察归 fmaheavy，不能用一条早期 INT/FP32 lane 比覆盖整数指令。 |
| uniform pipe | warp 内读取一致数值时可出现 uniform datapath，实际选择以编译目标和 SASS 为准。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / int pipe / imad per cycle per sm achieved | 63.18 实测 | — |
| SM / subpartition / int pipe / int32 units per sm | 64 实测 | — |
| SM / subpartition / int pipe / note | 早期组件表用 64 对 128 lane 描述 INT/FP32 发射关系。 B300 指令实测在 gap_spec_v2 的 U-1 把 IMAD 归入 fmaheavy，不要把该旧描述推广至全部整数 opcode。 未确定 | — |
| SM / subpartition / uniform pipe / ops | [uniform int add/mul, uniform compare/branch, address calc] 未确定 | — |
| SM / subpartition / uniform pipe / present | true 据规格推导 | [SASS] |
| SM / subpartition / uniform pipe / throughput per cycle per sm | 1.66 实测 | [32warp] |
| SM / subpartition / uniform pipe / uniform op latency cyc | 11.5 实测 | — |

<a id="imad"></a>

## IMAD

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=INT-ALU，被测指令=IMAD，格式=int32，GPU=1。

固定条件：未给定计时起止，实测，IMAD，独立累加器=8，依赖=all-independent，谓词=all-32-lane，阶段=coex。

同一格的值依表头顺序排列。 — 表示该工况未给此项。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| IMAD · 混合负载 · 线程=256，掩码=0xf0，活动 warp=[4, 5, 6, 7]，调度器=[0, 1, 2, 3]，共跑=with IMAD (A4s0123_B4s0123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 26.945 / 4.7504 / 3.2507；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 4.7504 / 1.46134678684591 / 1.006213663908456；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.4523225426790283 / 39.376 / 26.945；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.3686001625355548 | 每线程寄存器 (reg32/thread) = 34；每块线程数 (count) = 256；全块寄存器 (reg32) = 8704 |
| IMAD · 混合负载 · 线程=256，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，共跑=with DADD-depchain(neutral) (A4s0123_B4s0123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 39.13 / 3.2711 / 3.2509；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.2711 / 1.006213663908456 / 1.006213663908456；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 39.374 / 39.13；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.993 / 1.0365723573932035 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 256；全块寄存器 (reg32) = 5888 |
| IMAD · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 9.845 / 3.2504 / 3.2504；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.2504 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 9.845 / 9.845；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.1710512950736414 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 128；全块寄存器 (reg32) = 2944 |
| IMAD · 混合负载 · 线程=512，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 9.051 / 3.5355 / 3.2511；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.5355 / 1.0874780843406846 / 1.0874780843406846；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 9.843 / 9.051；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.918 / 1.090419587524129 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 512；全块寄存器 (reg32) = 11776 |
| IMAD · 混合负载 · 线程=128，掩码=0xe，活动 warp=[1, 2, 3]，调度器=[1, 2, 3]，共跑=with FFMA (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 29.534 / 3.2505 / 3.2505；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.2505 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 29.534 / 29.534；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.376819936344552 | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 128；全块寄存器 (reg32) = 3584 |
| IMAD · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LD_SHARED_V4 (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 9.845 / 3.2504 / 3.2504；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.2504 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 9.845 / 9.845；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.481361097003555 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 128；全块寄存器 (reg32) = 5120 |
| IMAD · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LOP3 (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 9.845 / 3.2505 / 3.2505；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 3.2505 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 9.845 / 9.845；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.3333446197602763 | 每线程寄存器 (reg32/thread) = 34；每块线程数 (count) = 128；全块寄存器 (reg32) = 4352 |
| IMAD · 混合负载 · 线程=512，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LOP3 (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 7.89 / 4.056 / 3.2515；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 4.056 / 1.2474242657235122 / 1.0874780843406846；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.147079912400993 / 9.842 / 7.89；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.934 / 1.3829645870706266 | 每线程寄存器 (reg32/thread) = 34；每块线程数 (count) = 512；全块寄存器 (reg32) = 17408 |

固定条件：未给定计时起止，实测，IMAD，共跑=exclusive，谓词=all-32-lane，阶段=ilp。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| IMAD · 独立累加器数扫描 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 57.262；元素率 (elem/cyc/SM) = 57.262；单 warp 占用 (cyc/unit/warp) = 2.2354；回边均摊 (cyc/loop-instr) = 2.1039 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 128；全块寄存器 (reg32) = 9472；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HFMA2×1, IMAD×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 5.12；元素率 (elem/cyc/SM) = 5.12；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 3.5717 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, IMAD×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 19.69；元素率 (elem/cyc/SM) = 19.69；单 warp 占用 (cyc/unit/warp) = 3.2504；回边均摊 (cyc/loop-instr) = 2.3639 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 64；全块寄存器 (reg32) = 1408；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 12.957；元素率 (elem/cyc/SM) = 12.957；单 warp 占用 (cyc/unit/warp) = 2.4697；回边均摊 (cyc/loop-instr) = 2.1953 | 每线程寄存器 (reg32/thread) = 41；每块线程数 (count) = 32；全块寄存器 (reg32) = 1312；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, HFMA2×1, IMAD×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 5.565；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 11.5004；回边均摊 (cyc/loop-instr) = 4.6002 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, IMAD×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 11.5004；回边均摊 (cyc/loop-instr) = 4.6002 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, IMAD×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 28.631；元素率 (elem/cyc/SM) = 28.631；单 warp 占用 (cyc/unit/warp) = 2.2354；回边均摊 (cyc/loop-instr) = 2.1039 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 64；全块寄存器 (reg32) = 4736；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HFMA2×1, IMAD×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 25.914；元素率 (elem/cyc/SM) = 25.914；单 warp 占用 (cyc/unit/warp) = 2.4697；回边均摊 (cyc/loop-instr) = 2.1953 | 每线程寄存器 (reg32/thread) = 41；每块线程数 (count) = 64；全块寄存器 (reg32) = 2624；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, HFMA2×1, IMAD×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 9.845；元素率 (elem/cyc/SM) = 9.845；单 warp 占用 (cyc/unit/warp) = 3.2504；回边均摊 (cyc/loop-instr) = 2.3639 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.315；元素率 (elem/cyc/SM) = 14.315；单 warp 占用 (cyc/unit/warp) = 2.2354；回边均摊 (cyc/loop-instr) = 2.1039 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HFMA2×1, IMAD×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 23.0004；回边均摊 (cyc/loop-instr) = 5.7501 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, IMAD×1, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，IMAD，共跑=exclusive，谓词=all-32-lane，阶段=chain。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=mixed(chain_len=4) | 操作率 (op/cyc/SM) = 13.126；元素率 (elem/cyc/SM) = 13.126；单 warp 占用 (cyc/unit/warp) = 2.4379；回边均摊 (cyc/loop-instr) = 2.167 | 每线程寄存器 (reg32/thread) = 26；每块线程数 (count) = 32；全块寄存器 (reg32) = 832；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, IMAD×32, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 20.479；元素率 (elem/cyc/SM) = 20.479；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 3.5717 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 128；全块寄存器 (reg32) = 2560；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, IMAD×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=mixed(chain_len=2) | 操作率 (op/cyc/SM) = 9.142；元素率 (elem/cyc/SM) = 9.142；单 warp 占用 (cyc/unit/warp) = 3.5004；回边均摊 (cyc/loop-instr) = 2.5457 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=4) | 操作率 (op/cyc/SM) = 5.333；元素率 (elem/cyc/SM) = 5.333；单 warp 占用 (cyc/unit/warp) = 6.0004；回边均摊 (cyc/loop-instr) = 3.4288 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, IMAD×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 9.845；元素率 (elem/cyc/SM) = 9.845；单 warp 占用 (cyc/unit/warp) = 3.2504；回边均摊 (cyc/loop-instr) = 2.3639 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=mixed(chain_len=8) | 操作率 (op/cyc/SM) = 13.126；元素率 (elem/cyc/SM) = 13.126；单 warp 占用 (cyc/unit/warp) = 2.4379；回边均摊 (cyc/loop-instr) = 2.167 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, IMAD×32, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=mixed(chain_len=4) | 操作率 (op/cyc/SM) = 11.635；元素率 (elem/cyc/SM) = 11.635；单 warp 占用 (cyc/unit/warp) = 2.7504；回边均摊 (cyc/loop-instr) = 2.3161 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 19；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, IMAD×16, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 5.12；元素率 (elem/cyc/SM) = 5.12；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 3.5717 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, IMAD×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=2) | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 11.5004；回边均摊 (cyc/loop-instr) = 4.6002 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, IMAD×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=8) | 操作率 (op/cyc/SM) = 6.564；元素率 (elem/cyc/SM) = 6.564；单 warp 占用 (cyc/unit/warp) = 4.8754；回边均摊 (cyc/loop-instr) = 3.5457 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=mixed(chain_len=8) | 操作率 (op/cyc/SM) = 14.42；元素率 (elem/cyc/SM) = 14.42；单 warp 占用 (cyc/unit/warp) = 2.2192；回边均摊 (cyc/loop-instr) = 2.0887 | 每线程寄存器 (reg32/thread) = 26；每块线程数 (count) = 32；全块寄存器 (reg32) = 832；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, IMAD×64, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 39.379；元素率 (elem/cyc/SM) = 39.379；单 warp 占用 (cyc/unit/warp) = 3.2504；回边均摊 (cyc/loop-instr) = 2.3639 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，IMAD，共跑=exclusive，谓词=all-32-lane，阶段=sched。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| IMAD · warp 与调度器放置 · 线程=288，掩码=0x111，活动 warp=[0, 4, 8]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 3.877；元素率 (elem/cyc/SM) = 3.877；单 warp 占用 (cyc/unit/warp) = 24.7605；回边均摊 (cyc/loop-instr) = 6.1901 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 288；全块寄存器 (reg32) = 5760；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, IMAD×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · warp 与调度器放置 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.315；元素率 (elem/cyc/SM) = 14.315；单 warp 占用 (cyc/unit/warp) = 2.2354；回边均摊 (cyc/loop-instr) = 2.1039 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HFMA2×1, IMAD×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · warp 与调度器放置 · 线程=160，掩码=0x11，活动 warp=[0, 4]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 23.0005；回边均摊 (cyc/loop-instr) = 5.7501 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 160；全块寄存器 (reg32) = 3200；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, IMAD×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · warp 与调度器放置 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 23.0004；回边均摊 (cyc/loop-instr) = 5.7501 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, IMAD×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · warp 与调度器放置 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 9.845；元素率 (elem/cyc/SM) = 9.845；单 warp 占用 (cyc/unit/warp) = 3.2504；回边均摊 (cyc/loop-instr) = 2.3639 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，IMAD，独立累加器=8，依赖=all-independent，共跑=exclusive，阶段=div。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| IMAD · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 32-way | 操作率 (op/cyc/SM) = 0.091；元素率 (elem/cyc/SM) = 0.091；单 warp 占用 (cyc/unit/warp) = 349.7502；回边均摊 (cyc/loop-instr) = 7.2487；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.091 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 386；回边目标指令 (条) = 256；期望目标指令 (条) = 256；静态回边：BRA×63, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, HFMA2×16, IADD3×1, IMAD×256, ISETP.GT.AND×15, ISETP.NE.U32.AND×17, MOV×16 |
| IMAD · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 4-way | 操作率 (op/cyc/SM) = 0.908；元素率 (elem/cyc/SM) = 0.908；单 warp 占用 (cyc/unit/warp) = 35.2504；回边均摊 (cyc/loop-instr) = 5.6401；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.908 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 50；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA×7, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, HFMA2×2, IADD3×1, IMAD×32, ISETP.GT.AND×1, ISETP.NE.U32.AND×3, MOV×2 |
| IMAD · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 2-way | 操作率 (op/cyc/SM) = 2.306；元素率 (elem/cyc/SM) = 2.306；单 warp 占用 (cyc/unit/warp) = 13.8754；回边均摊 (cyc/loop-instr) = 4.4401；有效 lane 操作率 (useful lane-op/cyc/SM) = 2.306 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 25；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA×3, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, IADD3×1, IMAD×16, IMAD.MOV.U32×1, ISETP.NE.U32.AND×1, MOV×1 |
| IMAD · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 8-way | 操作率 (op/cyc/SM) = 0.416；元素率 (elem/cyc/SM) = 0.416；单 warp 占用 (cyc/unit/warp) = 77.0005；回边均摊 (cyc/loop-instr) = 6.2858；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.416 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 98；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA×15, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, HFMA2×4, IADD3×1, IMAD×64, ISETP.GT.AND×3, ISETP.NE.U32.AND×5, MOV×4 |
| IMAD · 谓词与分歧 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，谓词=branch-divergent 32-way | 操作率 (op/cyc/SM) = 0.366；元素率 (elem/cyc/SM) = 0.366；单 warp 占用 (cyc/unit/warp) = 349.7505；回边均摊 (cyc/loop-instr) = 7.2487；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.366 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 386；回边目标指令 (条) = 256；期望目标指令 (条) = 256；静态回边：BRA×63, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, HFMA2×16, IADD3×1, IMAD×256, ISETP.GT.AND×15, ISETP.NE.U32.AND×17, MOV×16 |
| IMAD · 谓词与分歧 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，谓词=branch-divergent 4-way | 操作率 (op/cyc/SM) = 3.631；元素率 (elem/cyc/SM) = 3.631；单 warp 占用 (cyc/unit/warp) = 35.2505；回边均摊 (cyc/loop-instr) = 5.6401；有效 lane 操作率 (useful lane-op/cyc/SM) = 3.631 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 50；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA×7, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, HFMA2×2, IADD3×1, IMAD×32, ISETP.GT.AND×1, ISETP.NE.U32.AND×3, MOV×2 |
| IMAD · 谓词与分歧 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，谓词=branch-divergent 8-way | 操作率 (op/cyc/SM) = 1.662；元素率 (elem/cyc/SM) = 1.662；单 warp 占用 (cyc/unit/warp) = 77.0005；回边均摊 (cyc/loop-instr) = 6.2858；有效 lane 操作率 (useful lane-op/cyc/SM) = 1.662 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 98；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA×15, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, HFMA2×4, IADD3×1, IMAD×64, ISETP.GT.AND×3, ISETP.NE.U32.AND×5, MOV×4 |
| IMAD · 汇总工况 · IMAD · 未给定计时起止，实测，依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit)，共跑=exclusive，谓词=all-32-lane | 操作率=7.314 op/cyc/SM，元素率=7.314 elem/cyc/SM，返回延迟=4.161 cyc，单 warp 占用=4.3753 cyc/unit/warp，回边均摊=3.8892 cyc/loop-instr，依赖链斜率=4.1608 cyc/op，循环截距=6.097 cyc，拟合 R²=0.99936 R²，依赖长度4→24.0104 cyc/iter，依赖长度8→39.0104 cyc/iter，依赖长度16→71.0096 cyc/iter，依赖长度32→140.0096 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, IMAD×32, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| IMAD · 依赖链长度扫描 · IMAD / int32，GPU1 chain · warps_total=1，nthreads=32，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · mixed(chain_len=2) · exclusive · all-32-lane | 选定读数 = 10.892 op/cyc/SM，10.892 elem/cyc/SM，2.9379 cyc/unit/warp，2.3503 cyc/循环指令，22 regs/thread，spill 0 B，回边目标 16 / 20 条指令 | 回边指令数 (条) = 20；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, IMAD×16, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · IMAD / int32，GPU1 chain · warps_total=4，nthreads=128，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 1 accumulators · mixed(chain_len=4) · exclusive · all-32-lane | 选定读数 = 21.332 op/cyc/SM，21.332 elem/cyc/SM，6.0004 cyc/unit/warp，3.4288 cyc/循环指令，20 regs/thread，spill 0 B，回边目标 4 / 7 条指令 | 回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, IMAD×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · IMAD / int32，GPU1 chain · warps_total=4，nthreads=128，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 4 accumulators · mixed(chain_len=2) · exclusive · all-32-lane | 选定读数 = 36.567 op/cyc/SM，36.567 elem/cyc/SM，3.5004 cyc/unit/warp，2.5457 cyc/循环指令，22 regs/thread，spill 0 B，回边目标 8 / 11 条指令 | 回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · IMAD / int32，GPU1 chain · warps_total=4，nthreads=128，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 1 accumulators · mixed(chain_len=8) · exclusive · all-32-lane | 选定读数 = 26.254 op/cyc/SM，26.254 elem/cyc/SM，4.8754 cyc/unit/warp，3.5457 cyc/循环指令，20 regs/thread，spill 0 B，回边目标 8 / 11 条指令 | 回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, IMAD×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 依赖链长度扫描 · IMAD / int32，GPU1 chain · warps_total=4，nthreads=128，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 1 accumulators · mixed(chain_len=2) · exclusive · all-32-lane | 选定读数 = 11.13 op/cyc/SM，11.13 elem/cyc/SM，11.5004 cyc/unit/warp，4.6002 cyc/循环指令，20 regs/thread，spill 0 B，回边目标 2 / 5 条指令 | 回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, IMAD×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| IMAD · 混合负载 · IMAD / int32，GPU1 coex · warps_total=1，nthreads=128，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · with MUFU.RCP (A1s0_B3s123) · all-32-lane | 选定读数 = 9.845 op/cyc/SM，3.2504 cyc/unit/warp，28 regs/thread，spill 0 B，共存 solo_cyc_per_unit=3.2504，coex_cyc_per_unit=3.2504，degradation_x=1.0，neutral_control_x=1.0，over_control_x=1.0，solo_op_per_cyc_sm=9.845，coex_op_per_cyc_sm=9.845，window_overlap=1.0，summed_vs_best_solo=1.8717789781280438 | — |
| IMAD · 混合负载 · IMAD / int32，GPU1 coex · warps_total=3，nthreads=128，mask=0xe，warps=[1, 2, 3]，schedulers=[1, 2, 3]，warps_per_scheduler=1=1，2=1，3=1 · 8 accumulators · all-independent · with MUFU.RCP (A1s0_B3s123) · all-32-lane | 选定读数 = 29.537 op/cyc/SM，3.2502 cyc/unit/warp，28 regs/thread，spill 0 B，共存 solo_cyc_per_unit=3.2502，coex_cyc_per_unit=3.2502，degradation_x=1.0，neutral_control_x=1.0，over_control_x=1.0，solo_op_per_cyc_sm=29.537，coex_op_per_cyc_sm=29.537，window_overlap=1.0，summed_vs_best_solo=1.1274333886312085 | — |
| IMAD · 混合负载 · IMAD / int32，GPU1 coex · warps_total=1，nthreads=512，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · with MUFU.RCP (A1s0_B3s0) · all-32-lane | 选定读数 = 9.574 op/cyc/SM，3.3425 cyc/unit/warp，28 regs/thread，spill 0 B，共存 solo_cyc_per_unit=3.2511，coex_cyc_per_unit=3.3425，degradation_x=1.0281135615637784，neutral_control_x=1.0874780843406846，over_control_x=0.9454108329797767，solo_op_per_cyc_sm=9.843，coex_op_per_cyc_sm=9.574，window_overlap=0.988，summed_vs_best_solo=1.3725490196078431 | — |
| IMAD · 混合负载 · IMAD / int32，GPU1 coex · warps_total=3，nthreads=512，mask=0x1110，warps=[4, 8, 12]，schedulers=[0]，warps_per_scheduler=0=3 · 8 accumulators · all-independent · with MUFU.RCP (A1s0_B3s0) · all-32-lane | 选定读数 = 14.536 op/cyc/SM，6.6045 cyc/unit/warp，28 regs/thread，spill 0 B，共存 solo_cyc_per_unit=6.3755，coex_cyc_per_unit=6.6045，degradation_x=1.0359187514704729，neutral_control_x=1.0874780843406846，over_control_x=0.9525881637408159，solo_op_per_cyc_sm=15.058，coex_op_per_cyc_sm=14.536，window_overlap=0.903，summed_vs_best_solo=1.1832912737415326 | — |

| 失败原因、输入与证据边界 |
| --- |
| 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量，[928 threads]，U1_unit=INT-ALU，U2_instr=IMAD，U3_fmt=int32，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=928，mask=0x11111111，负对照 |

<a id="imad-missing-fields"></a>

## imad · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| IMAD | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed 为 null | 8 |
| IMAD | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 28 |
| IMAD | coexist_degradation、latency_cyc、pct_of_structural_limit、serialization_factor_vs_div1 为 null | 7 |
| IMAD | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="uniform-xor-add"></a>

## uniform xor add

该工况用 LOP3.LUT 和 VIADD 实现 XOR 与加法，其他展开长度还可能出现 IADD3。 warp 内值一致本身无法判定机器指令的执行管线。 该工况的静态回边为 5 条，其中包括 `LOP3.LUT ×1, VIADD ×1`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=uniform-pipe(URF)，被测指令=UNIFORM_XOR_ADD (xor+add on warp-uniform values)，格式=int32(warp-uniform)，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=uni。

固定条件：未给定计时起止。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=32，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 44；每块线程数 (count) = 32；全块寄存器 (reg32) = 1408；回边指令数 (条) = 67；假设 uniform 路径的期望指令 (条) = 64；静态回边：BRA.U×1, IADD3×9, LOP3.LUT×32, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×23；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 32；全块寄存器 (reg32) = 576；回边指令数 (条) = 7；假设 uniform 路径的期望指令 (条) = 4；静态回边：BRA.U×1, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×2；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 32；全块寄存器 (reg32) = 736；回边指令数 (条) = 19；假设 uniform 路径的期望指令 (条) = 16；静态回边：BRA.U×1, LOP3.LUT×8, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×8；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=4，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 19；每块线程数 (count) = 512；全块寄存器 (reg32) = 9728；回边指令数 (条) = 11；假设 uniform 路径的期望指令 (条) = 8；静态回边：BRA.U×1, LOP3.LUT×4, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=2，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 128；全块寄存器 (reg32) = 2304；回边指令数 (条) = 7；假设 uniform 路径的期望指令 (条) = 4；静态回边：BRA.U×1, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×2；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=16，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 128；全块寄存器 (reg32) = 3584；回边指令数 (条) = 35；假设 uniform 路径的期望指令 (条) = 32；静态回边：BRA.U×1, IADD3×2, LOP3.LUT×16, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×14；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=16，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 32；全块寄存器 (reg32) = 896；回边指令数 (条) = 35；假设 uniform 路径的期望指令 (条) = 32；静态回边：BRA.U×1, IADD3×2, LOP3.LUT×16, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×14；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 128；全块寄存器 (reg32) = 2944；回边指令数 (条) = 19；假设 uniform 路径的期望指令 (条) = 16；静态回边：BRA.U×1, LOP3.LUT×8, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×8；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 实测，无法强制选用 uniform 数据通路 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率=0.0435 op/cyc/SM，单 warp 占用=23.0004 cyc/unit/warp，回边均摊=4.6001 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 5；假设 uniform 路径的期望指令 (条) = 2；回边指令数 (条) = 5；该工况没有单列目标计数；静态回边：BRA.U×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 19；每块线程数 (count) = 32；全块寄存器 (reg32) = 608；回边指令数 (条) = 11；假设 uniform 路径的期望指令 (条) = 8；静态回边：BRA.U×1, LOP3.LUT×4, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=4，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 19；每块线程数 (count) = 128；全块寄存器 (reg32) = 2432；回边指令数 (条) = 11；假设 uniform 路径的期望指令 (条) = 8；静态回边：BRA.U×1, LOP3.LUT×4, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×4；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=2，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 512；全块寄存器 (reg32) = 9216；回边指令数 (条) = 7；假设 uniform 路径的期望指令 (条) = 4；静态回边：BRA.U×1, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×2；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 实测，无法强制选用 uniform 数据通路 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=1，依赖=single-chain | 操作率=0.5714 op/cyc/SM，单 warp 占用=28.0005 cyc/unit/warp，回边均摊=5.6001 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 512；全块寄存器 (reg32) = 10240；回边指令数 (条) = 5；假设 uniform 路径的期望指令 (条) = 2；回边指令数 (条) = 5；该工况没有单列目标计数；静态回边：BRA.U×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 512；全块寄存器 (reg32) = 11776；回边指令数 (条) = 19；假设 uniform 路径的期望指令 (条) = 16；静态回边：BRA.U×1, LOP3.LUT×8, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×8；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=32，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 44；每块线程数 (count) = 128；全块寄存器 (reg32) = 5632；回边指令数 (条) = 67；假设 uniform 路径的期望指令 (条) = 64；静态回边：BRA.U×1, IADD3×9, LOP3.LUT×32, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×23；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 实测，无法强制选用 uniform 数据通路 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=1，依赖=single-chain | 操作率=0.1739 op/cyc/SM，单 warp 占用=23.0004 cyc/unit/warp，回边均摊=4.6001 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 128；全块寄存器 (reg32) = 2560；回边指令数 (条) = 5；假设 uniform 路径的期望指令 (条) = 2；回边指令数 (条) = 5；该工况没有单列目标计数；静态回边：BRA.U×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=32，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 44；每块线程数 (count) = 512；全块寄存器 (reg32) = 22528；静态回边：BRA.U×1, IADD3×9, LOP3.LUT×32, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×23；未通过回边目标指令核对 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) · uni · UNIFORM_XOR_ADD (xor+add on warp-uniform values) · 阻塞或无有效目标数 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=16，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 512；全块寄存器 (reg32) = 14336；静态回边：BRA.U×1, IADD3×2, LOP3.LUT×16, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×14；未通过回边目标指令核对 |

共同值：启动资源/spill_bytes = 0 B。

<a id="uniform-xor-add-missing-fields"></a>

## uniform xor add · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 15 |
| UNIFORM_XOR_ADD (xor+add on warp-uniform values) | coexist_degradation、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit 为 null | 3 |

[半 warp IMAD 在一个或四个 warp 上的吞吐](E20007-fp32-alu-dependencies-and-issue-rate.md#predicated-lane-rate)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [FP64 算术与 DFMA 启动失败](E20008-fp64-alu-and-dfma-launch-limits.md#dfma)
