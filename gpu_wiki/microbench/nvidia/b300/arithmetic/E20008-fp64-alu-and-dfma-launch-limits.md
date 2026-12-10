# E20008 FP64 算术与 DFMA 启动失败

单 CTA/SM 的 clock64 探针把 DADD 依赖链拟合为 64.015 cycles，饱和扫量为 1.684 op/cyc/SM。138 regs/thread 的 DFMA 在 416 与 448 线程的两个配置均启动失败：按 256 reg/warp 粒度与四个子分区取整，准入预算可达 73,728 reg32，超过 65,536。

**DFMA 的依赖斜率与寄存器门槛怎样分别核验？**

<a id="fp64-rates"></a>

## fp64_alu 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| FP64 ALU / 指令 / DADD / 依赖时延（cyc） | 64.015 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP64 ALU / 指令 / DADD / 峰值操作率（op/cyc/SM） | 1.684 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP64 ALU / 指令 / DADD / single warp issue cyc per warp instr | 63.9892 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| FP64 ALU / 指令 / DFMA / 依赖时延（cyc） | 63.976 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP64 ALU / 指令 / DFMA / 峰值操作率（op/cyc/SM） | 1.684 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP64 ALU / 指令 / DFMA / single warp issue cyc per warp instr | 64.3903 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| FP64 ALU / 指令 / DMUL / 依赖时延（cyc） | 64.015 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP64 ALU / 指令 / DMUL / 峰值操作率（op/cyc/SM） | 1.684 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP64 ALU / 指令 / DMUL / single warp issue cyc per warp instr | 63.9892 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| lane rate / fp64 / aggregate | 1.68 未确定，代码/跨架构表 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / fp64 pipe / count | 2 据规格推导 | — |
| SM / subpartition / fp64 pipe / note | 向量 FP64 管线运行 DFMA，Tensor Core 的 DMMA 是另一条路径。 吞吐与 FLOP 分母沿各自探针。 未确定 | — |
| SM / subpartition / fp64 pipe / ops | [fp64 add/mul/fma (CUDA core)] 未确定 | — |
| SM / subpartition / fp64 pipe / throughput per cycle | 1.68 实测 | — |

<a id="dfma-launch-gate"></a>

## DFMA 启动失败时怎样核对寄存器

独立微测 GPU1 的两个 DFMA 工况有 64 个累加器，报告启动失败，吞吐为 null。 函数的寄存器数按每线程 138 个记。 仅用线程数乘寄存器，两者看起来都低于 65,536。 把每个 warp 的 4,416 个寄存器按 256 粒度取整得到 4,608，再按四个子分区将 warp 数向上取整，就能复算准入模型。

| threads / mask | 未取整乘积 | 实际 warp 的分配记账 | 准入性检查 | 独立微测 失败工况 |
| --- | --- | --- | --- | --- |
| 416 / `0x1111` | 57,408 | 13 × 4,608 = 59,904 | 16 × 4,608 = **73,728** | — |
| 448 / `0x3333` | 61,824 | 14 × 4,608 = 64,512 | 16 × 4,608 = **73,728** | — |

以上分母均为 32-bit 寄存器/block。 CUDA 13.1.80 的 `include/cuda_occupancy.h` 中 `cudaOccMaxBlocksPerSMRegsLimit`给取整规则。 用 NCU 2025.4.1 离线模型，CC 10.3、配置 233,472 B SMEM/SM、每 block 请求 0 B、1 barrier，这两组的 `allocated_blocks` 都是 0。 保持 138 regs 改为 384 threads，模型给 1，保持 416/448 threads 改为 128 regs，也各为 1。 要给原设备的失败指认驱动错误，仍需同函数的资源属性与原 CUDA 错误码。

独立微测 GPU1 两个 DFMA 配置均失败，吞吐与时延留空。 138 regs/thread × 416 或 448 threads 得 57,408 或 61,824，均小于 65,536。 按 warp 向上取整记账是 59,904、64,512。 NCU 的四 warp 准入算法对两者均按 73,728 计，输出 0 CTA/SM。 依次保留原失败事实、错误不等式更正和离线模型。 128 regs 同线程数或 138 regs×384 的模型均允许 1 CTA。 同机原 CUDA 错码、实际函数资源与控制 launch 未取得。 另一机的 DFMA 依赖链 64 cycles 独立引用。

裸需求 57408/61824，每 warp 4608，实际 13/14 warps 记 59904/64512，硬件检查 16×4608=73728>65536，模型 0 CTA，128 regs 同两形状及 138×384 各 1 CTA 138 regs/thread × 416/448 threads，64 累加器，mask 0x1111/0x3333。 失败探针的 cell 与 dead 共用物理行，离线准入和驻留分别计算。 源 >，算式错误已更正，具体 CUDA 错码、同 kernel 分配属性欠取，不同 CFBI kernel 的 occupancy API 另陈

| 失败原因、输入与证据边界 |
| --- |
| 138 × 448 = 61824 <，65536，实际 launch 失败，原吞吐字段 null，原错码未给，[448 threads]，U1_unit=FP64-ALU，U2_instr=DFMA，U3_fmt=fp64，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=448，mask=0x3333，负对照 |
| 138 × 416 = 57408 <，65536，实际 launch 失败，原吞吐字段 null，原错码未给，[416 threads]，U1_unit=FP64-ALU，U2_instr=DFMA，U3_fmt=fp64，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=416，mask=0x1111，负对照 |
| compute_units_ext/ / 修订 / 138 × 416 = 57408，小于 65536，余 8128，保留 DFMA 配置失败状态，删除总寄存器超上限的归因。 |
| compute_units_ext/ / 修订 / 138 × 448 = 61824，小于 65536，余 3712，保留 DFMA 配置失败状态，删除总寄存器超上限的归因。 |

<a id="dadd"></a>

## DADD

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=FP64-ALU，被测指令=DADD，格式=fp64，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| DADD · 汇总工况 · DADD · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 0.505；元素率 (elem/cyc/SM) = 0.505；单 warp 占用 (cyc/unit/warp) = 63.4063；回边均摊 (cyc/loop-instr) = 12.6025；返回延迟=64.015 cyc，依赖链斜率=64.0152 cyc/op，循环截距=-19.475 cyc，拟合 R²=1.0 R²，依赖长度4→237.002 cyc/iter，依赖长度8→492.0032 cyc/iter，依赖长度16→1005.0032 cyc/iter，依赖长度32→2029.0016 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 161；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, DADD×32, NOP×124, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DADD · 汇总工况 · DADD · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 1.684；元素率 (elem/cyc/SM) = 1.684；单 warp 占用 (cyc/unit/warp) = 608.0296；回边均摊 (cyc/loop-instr) = 118.6399 | 每线程寄存器 (reg32/thread) = 30；每块线程数 (count) = 1024；全块寄存器 (reg32) = 30720；回边指令数 (条) = 41；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, DADD×8, NOP×28, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DADD · 汇总工况 · DADD · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 0.506；元素率 (elem/cyc/SM) = 0.506；单 warp 占用 (cyc/unit/warp) = 63.9892；回边均摊 (cyc/loop-instr) = 12.6108；拟合 R²=1.0 R²，独立链斜率=63.9892 cyc/warp-instr，拟合截距=-47.399 cyc，独立累加器8→465.0032 cyc/iter，独立累加器16→976.0064 cyc/iter，独立累加器32→2000.032 cyc/iter，独立累加器64→4048.064 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 32；全块寄存器 (reg32) = 4416；回边指令数 (条) = 321；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, DADD×64, NOP×252, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DADD · 汇总工况 · DADD · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 1.684；元素率 (elem/cyc/SM) = 1.684；单 warp 占用 (cyc/unit/warp) = 75.9972；回边均摊 (cyc/loop-instr) = 15.1521 | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 128；全块寄存器 (reg32) = 17664；回边指令数 (条) = 321；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, DADD×64, NOP×252, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |

共同值：启动资源/spill_bytes = 0 B。

<a id="dadd-missing-fields"></a>

## dadd · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| DADD | coexist_degradation、pct_of_structural_limit 为 null | 1 |
| DADD | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |

<a id="dfma"></a>

## DFMA

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=FP64-ALU，被测指令=DFMA，格式=fp64，共跑=exclusive，谓词=all-32-lane，GPU=1。

固定条件：未给定计时起止，阶段=sched。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| DFMA · warp 与调度器放置 · DFMA · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率=1.684 op/cyc/SM，元素率=1.684 elem/cyc/SM，单 warp 占用=76.001 cyc/unit/warp，回边均摊=15.059 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 128；全块寄存器 (reg32) = 17664；该工况的其他量 = 回边指令数=323 code instruction count，回边目标指令=64 code instruction count，期望目标指令=64 code instruction count；静态回边：BRA.U×1, DFMA×64, HFMA2×1, MOV×1, NOP×252, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DFMA · warp 与调度器放置 · DFMA · 实测 · 线程=416，掩码=0x1111，活动 warp=[0, 4, 8, 12]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率=1.684 op/cyc/SM，元素率=1.684 elem/cyc/SM，单 warp 占用=76.0032 cyc/unit/warp，回边均摊=19.0008 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 416；全块寄存器 (reg32) = 7488；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA · 实测 · 线程=288，掩码=0x111，活动 warp=[0, 4, 8]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率=1.684 op/cyc/SM，元素率=1.684 elem/cyc/SM，单 warp 占用=57.0023 cyc/unit/warp，回边均摊=14.2506 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 288；全块寄存器 (reg32) = 5184；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA · 实测 · 线程=96，掩码=0x7，活动 warp=[0, 1, 2]，调度器=[0, 1, 2]，独立累加器=1，依赖=single-chain | 操作率=1.684 op/cyc/SM，元素率=1.684 elem/cyc/SM，单 warp 占用=57.0004 cyc/unit/warp，回边均摊=14.2501 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 96；全块寄存器 (reg32) = 1728；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA · 实测 · 线程=192，掩码=0x33，活动 warp=[0, 1, 4, 5]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率=1.684 op/cyc/SM，元素率=1.684 elem/cyc/SM，单 warp 占用=76.0009 cyc/unit/warp，回边均摊=19.0002 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 192；全块寄存器 (reg32) = 3456；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA · 实测 · 线程=160，掩码=0x11，活动 warp=[0, 4]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率=1.333 op/cyc/SM，元素率=1.333 elem/cyc/SM，单 warp 占用=48.001 cyc/unit/warp，回边均摊=12.0002 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 160；全块寄存器 (reg32) = 2880；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率=1.333 op/cyc/SM，元素率=1.333 elem/cyc/SM，单 warp 占用=48.0004 cyc/unit/warp，回边均摊=12.0001 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 64；全块寄存器 (reg32) = 1152；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA · 阻塞或无有效目标数 · 线程=416，掩码=0x1111，活动 warp=[0, 4, 8, 12]，调度器=[0]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 416；该工况的其他量 = 启动资源/regs_needed=57408 见字段，未标独立单位，启动资源/regs_avail_per_sm=65536 见字段，未标独立单位 |
| DFMA · warp 与调度器放置 · DFMA · 阻塞或无有效目标数 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 512；该工况的其他量 = 启动资源/regs_needed=70656 见字段，未标独立单位，启动资源/regs_avail_per_sm=65536 见字段，未标独立单位 |
| DFMA · warp 与调度器放置 · DFMA · 阻塞或无有效目标数 · 线程=448，掩码=0x3333，活动 warp=[0, 1, 4, 5, 8, 9, 12, 13]，调度器=[0, 1]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 448；该工况的其他量 = 启动资源/regs_needed=61824 见字段，未标独立单位，启动资源/regs_avail_per_sm=65536 见字段，未标独立单位 |
| DFMA · warp 与调度器放置 · DFMA · 阻塞或无有效目标数 · 线程=928，掩码=0x11111111，活动 warp=[0, 4, 8, 12, 16, 20, 24, 28]，调度器=[0]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 928；该工况的其他量 = 启动资源/regs_needed=128064 见字段，未标独立单位，启动资源/regs_avail_per_sm=65536 见字段，未标独立单位 |
| DFMA · 汇总工况 · DFMA · 未给定计时起止，实测，依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率=0.504 op/cyc/SM，元素率=0.504 elem/cyc/SM，返回延迟=63.976 cyc，单 warp 占用=63.5002 cyc/unit/warp，回边均摊=12.4663 cyc/loop-instr，依赖链斜率=63.9762 cyc/op，循环截距=-15.389 cyc，拟合 R²=1.0 R²，依赖长度4→241.0012 cyc/iter，依赖长度8→496.0048 cyc/iter，依赖长度16→1008.0048 cyc/iter，依赖长度32→2032.0064 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；该工况的其他量 = 回边指令数=163 code instruction count，回边目标指令=32 code instruction count，期望目标指令=32 code instruction count；静态回边：BRA.U×1, DFMA×32, IMAD.MOV.U32×2, NOP×124, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |

固定条件：未给定计时起止，阶段=ilp。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率=0.533 op/cyc/SM，元素率=0.533 elem/cyc/SM，单 warp 占用=60.0003 cyc/unit/warp，回边均摊=10.4348 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；该工况的其他量 = 回边指令数=23 code instruction count，回边目标指令=4 code instruction count，期望目标指令=4 code instruction count；静态回边：BRA.U×1, DFMA×4, HFMA2×1, IMAD.MOV.U32×1, NOP×12, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率=1.333 op/cyc/SM，元素率=1.333 elem/cyc/SM，单 warp 占用=48.0004 cyc/unit/warp，回边均摊=12.0001 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 64；全块寄存器 (reg32) = 1152；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 操作率=0.831 op/cyc/SM，元素率=0.831 elem/cyc/SM，单 warp 占用=38.5005 cyc/unit/warp，回边均摊=8.5557 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；该工况的其他量 = 回边指令数=9 code instruction count，回边目标指令=2 code instruction count，期望目标指令=2 code instruction count；静态回边：BRA.U×1, DFMA×2, NOP×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=2，依赖=all-independent | 操作率=1.684 op/cyc/SM，元素率=1.684 elem/cyc/SM，单 warp 占用=75.9999 cyc/unit/warp，回边均摊=16.8889 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；该工况的其他量 = 回边指令数=9 code instruction count，回边目标指令=2 code instruction count，期望目标指令=2 code instruction count；静态回边：BRA.U×1, DFMA×2, NOP×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率=0.542 op/cyc/SM，元素率=0.542 elem/cyc/SM，单 warp 占用=59.0005 cyc/unit/warp，回边均摊=10.9768 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 30；每块线程数 (count) = 32；全块寄存器 (reg32) = 960；该工况的其他量 = 回边指令数=43 code instruction count，回边目标指令=8 code instruction count，期望目标指令=8 code instruction count；静态回边：BRA.U×1, DFMA×8, HFMA2×1, IMAD.MOV.U32×1, NOP×28, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=32，依赖=all-independent | 操作率=0.51 op/cyc/SM，元素率=0.51 elem/cyc/SM，单 warp 占用=62.7198 cyc/unit/warp，回边均摊=12.3131 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；该工况的其他量 = 回边指令数=163 code instruction count，回边目标指令=32 code instruction count，期望目标指令=32 code instruction count；静态回边：BRA.U×1, DFMA×32, HFMA2×1, MOV×1, NOP×124, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=2，依赖=all-independent | 操作率=1.662 op/cyc/SM，元素率=1.662 elem/cyc/SM，单 warp 占用=38.5007 cyc/unit/warp，回边均摊=8.5557 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 64；全块寄存器 (reg32) = 1408；该工况的其他量 = 回边指令数=9 code instruction count，回边目标指令=2 code instruction count，期望目标指令=2 code instruction count；静态回边：BRA.U×1, DFMA×2, NOP×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=256，掩码=0xff，活动 warp=[0…7]，调度器=[0, 1, 2, 3]，独立累加器=1，依赖=single-chain | 操作率=1.684 op/cyc/SM，元素率=1.684 elem/cyc/SM，单 warp 占用=152.0002 cyc/unit/warp，回边均摊=38.0001 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 256；全块寄存器 (reg32) = 4608；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=1，依赖=single-chain | 操作率=1.684 op/cyc/SM，元素率=1.684 elem/cyc/SM，单 warp 占用=76.0002 cyc/unit/warp，回边均摊=19.0001 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 128；全块寄存器 (reg32) = 2304；该工况的其他量 = 回边指令数=4 code instruction count，回边目标指令=1 code instruction count，期望目标指令=1 code instruction count；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率=0.501 op/cyc/SM，元素率=0.501 elem/cyc/SM，单 warp 占用=63.8604 cyc/unit/warp，回边均摊=12.6535 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 32；全块寄存器 (reg32) = 4416；回边指令数 (条) = 323；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, DFMA×64, HFMA2×1, MOV×1, NOP×252, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DFMA · 独立累加器数扫描 · DFMA · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=16，依赖=all-independent | 操作率=0.508 op/cyc/SM，元素率=0.508 elem/cyc/SM，单 warp 占用=63.0002 cyc/unit/warp，回边均摊=12.1446 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 42；每块线程数 (count) = 32；全块寄存器 (reg32) = 1344；回边指令数 (条) = 83；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, DFMA×16, IMAD.MOV.U32×1, MOV×1, NOP×60, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DFMA · 独立累加器数扫描 · DFMA · 阻塞或无有效目标数 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 1024；该工况的其他量 = 启动资源/regs_needed=141312 见字段，未标独立单位，启动资源/regs_avail_per_sm=65536 见字段，未标独立单位 |
| DFMA · 独立累加器数扫描 · DFMA · 阻塞或无有效目标数 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=32，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 1024；该工况的其他量 = 启动资源/regs_needed=75776 见字段，未标独立单位，启动资源/regs_avail_per_sm=65536 见字段，未标独立单位 |
| DFMA · 独立累加器数扫描 · DFMA · 阻塞或无有效目标数 · 线程=512，掩码=0xffff，活动 warp=[0…15]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 512；该工况的其他量 = 启动资源/regs_needed=70656 见字段，未标独立单位，启动资源/regs_avail_per_sm=65536 见字段，未标独立单位 |

共同值：启动资源/spill_bytes = 0 B。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| DFMA · 独立累加器数扫描 · DFMA / fp64，GPU1 ilp · warps_total=1，nthreads=32，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 0.667 op/cyc/SM，0.667 elem/cyc/SM，48.0002 cyc/unit/warp，12.0 cyc/循环指令，单链读数含回边控制，纯依赖延迟另用拟合斜率，18 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA / fp64，GPU1 sched · warps_total=1，nthreads=32，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 0.667 op/cyc/SM，0.667 elem/cyc/SM，48.0002 cyc/unit/warp，12.0 cyc/循环指令，单链读数含回边控制，纯依赖延迟另用拟合斜率，18 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA / fp64，GPU1 sched · warps_total=8，nthreads=448，mask=0x3333，warps=[0, 1, 4, 5, 8, 9, 12, 13]，schedulers=[0, 1]，warps_per_scheduler=0=4，1=4 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 1.684 op/cyc/SM，1.684 elem/cyc/SM，152.0024 cyc/unit/warp，38.0006 cyc/循环指令，18 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA / fp64，GPU1 sched · warps_total=8，nthreads=928，mask=0x11111111，warps=[0, 4, 8, 12, 16, 20, 24, 28]，schedulers=[0]，warps_per_scheduler=0=8 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 1.684 op/cyc/SM，1.684 elem/cyc/SM，152.0075 cyc/unit/warp，38.0019 cyc/循环指令，18 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA / fp64，GPU1 sched · warps_total=4，nthreads=128，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 1.684 op/cyc/SM，1.684 elem/cyc/SM，76.0002 cyc/unit/warp，19.0001 cyc/循环指令，18 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, DFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| DFMA · warp 与调度器放置 · DFMA / fp64，GPU1 sched · warps_total=1，nthreads=32，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · exclusive · all-32-lane | 选定读数 = 0.542 op/cyc/SM，0.542 elem/cyc/SM，59.0005 cyc/unit/warp，10.9768 cyc/循环指令，30 regs/thread，spill 0 B，回边目标 8 / 43 条指令 | 回边指令数 (条) = 43；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, DFMA×8, HFMA2×1, IMAD.MOV.U32×1, NOP×28, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |

<a id="dfma-missing-fields"></a>

## dfma · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| DFMA | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 18 |
| DFMA | coexist_degradation、pct_of_structural_limit 为 null | 1 |
| DFMA | U5_conc/warps_total、coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、sass、throughput_op_per_cyc_sm 为 null | 7 |

<a id="dmul"></a>

## DMUL

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=FP64-ALU，被测指令=DMUL，格式=fp64，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| DMUL · 汇总工况 · DMUL · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 0.506；元素率 (elem/cyc/SM) = 0.506；单 warp 占用 (cyc/unit/warp) = 63.9892；回边均摊 (cyc/loop-instr) = 12.6108；独立链斜率=63.9892 cyc/warp-instr，拟合截距=-47.399 cyc，拟合 R²=1.0 R²，独立累加器8→465.0032 cyc/iter，独立累加器16→976.0064 cyc/iter，独立累加器32→2000.032 cyc/iter，独立累加器64→4048.064 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 32；全块寄存器 (reg32) = 4416；回边指令数 (条) = 321；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, DMUL×64, NOP×252, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DMUL · 汇总工况 · DMUL · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 0.505；元素率 (elem/cyc/SM) = 0.505；单 warp 占用 (cyc/unit/warp) = 63.4063；回边均摊 (cyc/loop-instr) = 12.6025；拟合 R²=1.0 R²，返回延迟=64.015 cyc，依赖链斜率=64.0152 cyc/op，循环截距=-19.475 cyc，依赖长度4→237.002 cyc/iter，依赖长度8→492.0032 cyc/iter，依赖长度16→1005.0032 cyc/iter，依赖长度32→2029.0016 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 161；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, DMUL×32, NOP×124, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DMUL · 汇总工况 · DMUL · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 1.684；元素率 (elem/cyc/SM) = 1.684；单 warp 占用 (cyc/unit/warp) = 608.0297；回边均摊 (cyc/loop-instr) = 118.6399 | 每线程寄存器 (reg32/thread) = 30；每块线程数 (count) = 1024；全块寄存器 (reg32) = 30720；回边指令数 (条) = 41；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, DMUL×8, NOP×28, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |
| DMUL · 汇总工况 · DMUL · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 1.684；元素率 (elem/cyc/SM) = 1.684；单 warp 占用 (cyc/unit/warp) = 75.9972；回边均摊 (cyc/loop-instr) = 15.1521 | 每线程寄存器 (reg32/thread) = 138；每块线程数 (count) = 128；全块寄存器 (reg32) = 17664；回边指令数 (条) = 321；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, DMUL×64, NOP×252, UIADD3×1, UISETP.NE.U32.AND×1, UMOV×2 |

共同值：启动资源/spill_bytes = 0 B。

<a id="dmul-missing-fields"></a>

## dmul · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| DMUL | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| DMUL | coexist_degradation、pct_of_structural_limit 为 null | 1 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [占用预算、周期和计数归一化](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#occupancy) · [FP32 加、乘与 FFMA 发射](E20007-fp32-alu-dependencies-and-issue-rate.md#ffma) · [整数乘加与 uniform 发射](E20010-integer-multiply-add-and-uniform-issue.md#imad) · [普通倒数与无 FTZ 复合探针](E20012-reciprocal-latency-and-noftz-composite.md#mufu-rcp)
