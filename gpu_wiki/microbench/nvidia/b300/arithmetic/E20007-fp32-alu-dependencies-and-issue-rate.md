# E20007 FP32 加、乘与 FFMA 发射

FP32 FFMA 的完全展开依赖链约 4.06 cyc/op。两个活动 warp、每 warp 64 个独立累加器时，另测得 50.524 op/cyc/SM；该回边的 68 条指令中 64 条为目标。谓词导致部分 lane 空闲时还要独立计算 useful lane-op。

**怎样组合 warp、独立累加器和共跑负载解释 op/cyc/SM？**

<a id="fadd-32-warps"></a>

## 32 个 warp 的 FADD 发射与回边

GPU1 独占的 1024 线程 CTA 启动全部 32 个 warp（mask 0xffffffff，四个调度器），满 lane、每 warp 八个独立 FP32 累加器，12288 轮。每线程 22 个寄存器、零 spill。目标 FADD 共 32×8×12288=3,145,728 条，CTA 用时 1,118,291 cyc，得到 **90.015 lane-op/cyc/SM**。将同一窗口除以单个 warp 的 98304 条得 11.3758 cyc/目标条/warp。回边每轮共 11 条静态指令、其中 FADD 八条，1,118,291/(12288×11)=8.2733 cyc/回边指令/warp。

<a id="predicated-lane-rate"></a>

## 每个 warp 只有 16 个 lane 计算时怎样读吞吐

GPU1 独占，12288 轮、ILP8，分别发一个 warp（mask 0x1）或四个 warp（mask 0xf，分到四个调度器）。这些 mask 选活动 **warp**，每个 warp 的谓词再选 16 个 **lane**。计数器给出目标 warp 指令总数。报告操作率用 32×目标数/CTA 周期，实际有用操作率用 16×目标数/CTA 周期。表中有效列保留原报小数，原报告按已舍入的操作率折半。

例如单 warp MUFU.RCP 共 98304 条、835636 cyc，报告 3.764、有效 1.882 lane-op/cyc/SM。HFMA2 的每个活动 lane 又处理两个 half，单 warp 的报告操作/元素/有效操作三列为 3.012/6.023/1.506，四 warp 为 12.047/24.093/6.0235。四 warp IMAD 得 12.641/12.641/6.3205。四 warp HFMA2 的回边有 19 条静态指令，按助记符统计含 9 条 HFMA2，探针构造并确认的目标工作是每轮 8 条。393216 的分子取 4×12288×8。相同的助记符可服务于回边中的其他工作，不能直接用 9 替代目标数。[FFMA、IMAD、HFMA2、MUFU.RCP 的八个采集窗](E20007-predicated-warp-rates.tsv)

<a id="fp32-rates"></a>

## 算术、格式与操作数参数

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `fp32_throughput.curve.items` | 0→5.6，1→25.0，2→22.2，3→99.8，4→85.2，5→105.0 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| FP32 ALU / 指令 / FADD / 依赖时延（cyc） | 3.976 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FADD / pct of structural limit | 84.1 实测 / pct_of_structural_limit | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FADD / 峰值操作率（op/cyc/SM） | 107.69 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FADD / single warp issue cyc per warp instr | 0.9654 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| FP32 ALU / 指令 / FFMA / 依赖时延（cyc） | 4.161 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FFMA / pct of structural limit | 88.9 实测 / pct_of_structural_limit | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FFMA / 峰值操作率（op/cyc/SM） | 113.774 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FFMA / single warp issue cyc per warp instr | 1.0327 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| FP32 ALU / 指令 / FMUL / 依赖时延（cyc） | 3.976 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FMUL / pct of structural limit | 84.1 实测 / pct_of_structural_limit | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FMUL / 峰值操作率（op/cyc/SM） | 107.69 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| FP32 ALU / 指令 / FMUL / single warp issue cyc per warp instr | 0.9654 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| fp32 throughput | 115.4 FMA/cyc/SM 实测 | — |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| lane rate / fp32 / aggregate | 87.0 未确定，代码/跨架构表 |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.fp32_pipe` | FFMA、FADD 和 FMUL 走单精度运算，频率用同一加载窗口的 SM 实钟。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| fp32 pipe | FFMA、FADD 和 FMUL 走单精度运算，频率用同一加载窗口的 SM 实钟。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / fp32 pipe / ffma per cycle per sm achieved | 87.28 实测 | — |
| SM / subpartition / fp32 pipe / lanes per sm | 128 据规格推导 | — |
| SM / subpartition / register file / ffma readport penalty | false 实测 | — |

<a id="fma-rn-f32"></a>

## FFMA 的单链斜率

| PTX 变体 / 探针记录的 SASS | 被计量的工作 | 实测（单位） |
| --- | --- | --- |
| `fma.rn.f32` / `FFMA` | 后一条用前一条结果 | 4.06 cyc/op |

<a id="ffma"></a>

## FFMA

实验机为 该实验的 GPU1。 各行都用满 32 lane，计热循环，表中的 op/cyc/SM 采用原探针的操作计数。 block 启动了多少线程和实际有多少 warp 做 FFMA 需分开读。

| 调度条件 | FFMA 一侧的实测 |
| --- | --- |
| 32 threads，warp 0 在 scheduler 0 上单跑，mask `0x1`，16 个独立累加器，6,144 轮 | 15.996 op/cyc/SM，2.0005 cyc/unit/warp，原 SASS 回边含 16 条 FFMA |
| 160 threads，warp 0、4 都在 scheduler 0，mask `0x11`，8 个独立累加器，12,288 轮 | 17.064 op/cyc/SM，3.7505 cyc/unit/warp。 相对上一行还同时改变了累加器数 |
| 128 threads，8 个累加器，FFMA 在 warp 0，与另外三个 scheduler 上的 IMAD 共跑（mask A/B 为 `0x1/0xe`） | FFMA 单跑及共跑均为 2.8755 cyc/unit、11.129 op/cyc/SM，共跑 IMAD 一侧为 29.534 op/cyc/SM |

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

64 线程、两个活动 warp、每 warp 64 个独立累加器时，FFMA 得 50.524 op/cyc/SM，回边的 68 条静态指令中有 64 条目标指令。 单 warp、8 个累加器、四路分歧只得 1.008 useful lane-op/cyc/SM。 比较谓词策略时需同时核活跃 lane 和工作量。

共同输入：执行单元=FP32-ALU，被测指令=FFMA，格式=fp32，GPU=1。

固定条件：未给定计时起止，实测，FFMA，共跑=exclusive，谓词=all-32-lane，阶段=ilp。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FFMA · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 50.524；元素率 (elem/cyc/SM) = 50.524；单 warp 占用 (cyc/unit/warp) = 1.2667；回边均摊 (cyc/loop-instr) = 1.1922；结构上限比例 (%) = 39.5 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 64；全块寄存器 (reg32) = 5184；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FFMA×64, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=256，掩码=0xff，活动 warp=[0…7]，调度器=[0, 1, 2, 3]，独立累加器=16，依赖=all-independent | 操作率 (op/cyc/SM) = 89.026；元素率 (elem/cyc/SM) = 89.026；单 warp 占用 (cyc/unit/warp) = 2.8756；回边均摊 (cyc/loop-instr) = 2.3005；结构上限比例 (%) = 69.6 | 每线程寄存器 (reg32/thread) = 27；每块线程数 (count) = 256；全块寄存器 (reg32) = 6912；回边指令数 (条) = 20；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, FFMA×16, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 101.048；元素率 (elem/cyc/SM) = 101.048；单 warp 占用 (cyc/unit/warp) = 1.2667；回边均摊 (cyc/loop-instr) = 1.1922；结构上限比例 (%) = 78.9 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FFMA×64, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 5.565；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 5.7505；回边均摊 (cyc/loop-instr) = 3.286；结构上限比例 (%) = 4.3 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, FFMA×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 5.12；元素率 (elem/cyc/SM) = 5.12；单 warp 占用 (cyc/unit/warp) = 12.5005；回边均摊 (cyc/loop-instr) = 5.0002；结构上限比例 (%) = 4.0 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, FFMA×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 23.0005；回边均摊 (cyc/loop-instr) = 5.7501；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 11.129；元素率 (elem/cyc/SM) = 11.129；单 warp 占用 (cyc/unit/warp) = 2.8755；回边均摊 (cyc/loop-instr) = 2.0913；结构上限比例 (%) = 8.7 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 11.129；元素率 (elem/cyc/SM) = 11.129；单 warp 占用 (cyc/unit/warp) = 5.7505；回边均摊 (cyc/loop-instr) = 3.286；结构上限比例 (%) = 8.7 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 64；全块寄存器 (reg32) = 1408；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, FFMA×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 2.56；元素率 (elem/cyc/SM) = 2.56；单 warp 占用 (cyc/unit/warp) = 12.5005；回边均摊 (cyc/loop-instr) = 5.0002；结构上限比例 (%) = 2.0 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, FFMA×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 22.257；元素率 (elem/cyc/SM) = 22.257；单 warp 占用 (cyc/unit/warp) = 2.8755；回边均摊 (cyc/loop-instr) = 2.0913；结构上限比例 (%) = 17.4 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 64；全块寄存器 (reg32) = 1408；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 41.767；元素率 (elem/cyc/SM) = 41.767；单 warp 占用 (cyc/unit/warp) = 1.5323；回边均摊 (cyc/loop-instr) = 1.362；结构上限比例 (%) = 32.6 | 每线程寄存器 (reg32/thread) = 41；每块线程数 (count) = 64；全块寄存器 (reg32) = 2624；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FFMA×32, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 25.262；元素率 (elem/cyc/SM) = 25.262；单 warp 占用 (cyc/unit/warp) = 1.2667；回边均摊 (cyc/loop-instr) = 1.1922；结构上限比例 (%) = 19.7 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FFMA×64, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 20.884；元素率 (elem/cyc/SM) = 20.884；单 warp 占用 (cyc/unit/warp) = 1.5323；回边均摊 (cyc/loop-instr) = 1.362；结构上限比例 (%) = 16.3 | 每线程寄存器 (reg32/thread) = 41；每块线程数 (count) = 32；全块寄存器 (reg32) = 1312；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FFMA×32, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，FFMA，共跑=exclusive，谓词=all-32-lane，阶段=sched。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FFMA · warp 与调度器放置 · 线程=448，掩码=0x3333，活动 warp=[0, 1, 4, 5, 8, 9, 12, 13]，调度器=[0, 1]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 40.956；元素率 (elem/cyc/SM) = 40.956；单 warp 占用 (cyc/unit/warp) = 6.2505；回边均摊 (cyc/loop-instr) = 4.5458；结构上限比例 (%) = 32.0 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 448；全块寄存器 (reg32) = 9856；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 11.129；元素率 (elem/cyc/SM) = 11.129；单 warp 占用 (cyc/unit/warp) = 2.8755；回边均摊 (cyc/loop-instr) = 2.0913；结构上限比例 (%) = 8.7 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · 线程=160，掩码=0x11，活动 warp=[0, 4]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 23.0005；回边均摊 (cyc/loop-instr) = 5.7501；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 160；全块寄存器 (reg32) = 3200；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 25.262；元素率 (elem/cyc/SM) = 25.262；单 warp 占用 (cyc/unit/warp) = 1.2667；回边均摊 (cyc/loop-instr) = 1.1922；结构上限比例 (%) = 19.7 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FFMA×64, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · 线程=288，掩码=0x111，活动 warp=[0, 4, 8]，调度器=[0]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 3.918；元素率 (elem/cyc/SM) = 3.918；单 warp 占用 (cyc/unit/warp) = 24.5006；回边均摊 (cyc/loop-instr) = 6.1251；结构上限比例 (%) = 3.1 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 288；全块寄存器 (reg32) = 5760；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 23.0005；回边均摊 (cyc/loop-instr) = 5.7501；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，FFMA，共跑=exclusive，谓词=all-32-lane，阶段=chain。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FFMA · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 5.565；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 5.7505；回边均摊 (cyc/loop-instr) = 3.286；结构上限比例 (%) = 4.3 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, FFMA×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=8) | 操作率 (op/cyc/SM) = 6.563；元素率 (elem/cyc/SM) = 6.563；单 warp 占用 (cyc/unit/warp) = 4.8755；回边均摊 (cyc/loop-instr) = 3.5458；结构上限比例 (%) = 5.1 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=4) | 操作率 (op/cyc/SM) = 5.333；元素率 (elem/cyc/SM) = 5.333；单 warp 占用 (cyc/unit/warp) = 6.0005；回边均摊 (cyc/loop-instr) = 3.4289；结构上限比例 (%) = 4.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, FFMA×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=mixed(chain_len=4) | 操作率 (op/cyc/SM) = 18.281；元素率 (elem/cyc/SM) = 18.281；单 warp 占用 (cyc/unit/warp) = 1.7505；回边均摊 (cyc/loop-instr) = 1.4741；结构上限比例 (%) = 14.3 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 19；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, FFMA×16, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=mixed(chain_len=2) | 操作率 (op/cyc/SM) = 11.129；元素率 (elem/cyc/SM) = 11.129；单 warp 占用 (cyc/unit/warp) = 2.8755；回边均摊 (cyc/loop-instr) = 2.0913；结构上限比例 (%) = 8.7 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 11.129；元素率 (elem/cyc/SM) = 11.129；单 warp 占用 (cyc/unit/warp) = 2.8755；回边均摊 (cyc/loop-instr) = 2.0913；结构上限比例 (%) = 8.7 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=2) | 操作率 (op/cyc/SM) = 2.782；元素率 (elem/cyc/SM) = 2.782；单 warp 占用 (cyc/unit/warp) = 11.5005；回边均摊 (cyc/loop-instr) = 4.6002；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, FFMA×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=mixed(chain_len=8) | 操作率 (op/cyc/SM) = 25.59；元素率 (elem/cyc/SM) = 25.59；单 warp 占用 (cyc/unit/warp) = 1.2505；回边均摊 (cyc/loop-instr) = 1.1769；结构上限比例 (%) = 20.0 | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 32；全块寄存器 (reg32) = 768；回边指令数 (条) = 68；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FFMA×64, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 44.514；元素率 (elem/cyc/SM) = 44.514；单 warp 占用 (cyc/unit/warp) = 2.8755；回边均摊 (cyc/loop-instr) = 2.0913；结构上限比例 (%) = 34.8 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 22.259；元素率 (elem/cyc/SM) = 22.259；单 warp 占用 (cyc/unit/warp) = 5.7505；回边均摊 (cyc/loop-instr) = 3.286；结构上限比例 (%) = 17.4 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, FFMA×4, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，FFMA，独立累加器=8，依赖=all-independent，共跑=exclusive，阶段=div。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FFMA · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 4-way | 操作率 (op/cyc/SM) = 1.008；元素率 (elem/cyc/SM) = 1.008；单 warp 占用 (cyc/unit/warp) = 31.7505；回边均摊 (cyc/loop-instr) = 5.0801；结构上限比例 (%) = 0.8；有效 lane 操作率 (useful lane-op/cyc/SM) = 1.008 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 50；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA×7, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, FFMA×32, HFMA2×2, IADD3×1, ISETP.GT.AND×1, ISETP.NE.U32.AND×3, MOV×2 |
| FFMA · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 8-way | 操作率 (op/cyc/SM) = 0.451；元素率 (elem/cyc/SM) = 0.451；单 warp 占用 (cyc/unit/warp) = 71.0007；回边均摊 (cyc/loop-instr) = 5.796；结构上限比例 (%) = 0.4；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.451 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 98；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA×15, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, FFMA×64, HFMA2×4, IADD3×1, ISETP.GT.AND×3, ISETP.NE.U32.AND×5, MOV×4 |
| FFMA · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 32-way | 操作率 (op/cyc/SM) = 0.097；元素率 (elem/cyc/SM) = 0.097；单 warp 占用 (cyc/unit/warp) = 329.6253；回边均摊 (cyc/loop-instr) = 6.8316；结构上限比例 (%) = 0.1；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.097 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 386；回边目标指令 (条) = 256；期望目标指令 (条) = 256；静态回边：BRA×63, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, FFMA×256, HFMA2×16, IADD3×1, ISETP.GT.AND×15, ISETP.NE.U32.AND×17, MOV×16 |
| FFMA · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 2-way | 操作率 (op/cyc/SM) = 2.586；元素率 (elem/cyc/SM) = 2.586；单 warp 占用 (cyc/unit/warp) = 12.3755；回边均摊 (cyc/loop-instr) = 3.9602；结构上限比例 (%) = 2.0；有效 lane 操作率 (useful lane-op/cyc/SM) = 2.586 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 25；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA×3, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, FFMA×16, IADD3×1, IMAD.MOV.U32×1, ISETP.NE.U32.AND×1, MOV×1 |
| FFMA · 谓词与分歧 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，谓词=branch-divergent 8-way | 操作率 (op/cyc/SM) = 1.803；元素率 (elem/cyc/SM) = 1.803；单 warp 占用 (cyc/unit/warp) = 71.0006；回边均摊 (cyc/loop-instr) = 5.796；结构上限比例 (%) = 1.4；有效 lane 操作率 (useful lane-op/cyc/SM) = 1.803 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 98；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA×15, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, FFMA×64, HFMA2×4, IADD3×1, ISETP.GT.AND×3, ISETP.NE.U32.AND×5, MOV×4 |
| FFMA · 谓词与分歧 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，谓词=branch-divergent 4-way | 操作率 (op/cyc/SM) = 4.031；元素率 (elem/cyc/SM) = 4.031；单 warp 占用 (cyc/unit/warp) = 31.7506；回边均摊 (cyc/loop-instr) = 5.0801；结构上限比例 (%) = 3.1；有效 lane 操作率 (useful lane-op/cyc/SM) = 4.031 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 50；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA×7, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, FFMA×32, HFMA2×2, IADD3×1, ISETP.GT.AND×1, ISETP.NE.U32.AND×3, MOV×2 |
| FFMA · 谓词与分歧 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，谓词=branch-divergent 32-way | 操作率 (op/cyc/SM) = 0.387；元素率 (elem/cyc/SM) = 0.387；单 warp 占用 (cyc/unit/warp) = 330.3752；回边均摊 (cyc/loop-instr) = 6.8472；结构上限比例 (%) = 0.3；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.387 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 386；回边目标指令 (条) = 256；期望目标指令 (条) = 256；静态回边：BRA×63, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, FFMA×256, HFMA2×16, IADD3×1, ISETP.GT.AND×15, ISETP.NE.U32.AND×17, MOV×16 |

固定条件：未给定计时起止，实测，FFMA，独立累加器=8，依赖=all-independent，谓词=all-32-lane，阶段=coex。

同一格的值依表头顺序排列。 — 表示该工况未给此项。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FFMA · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 11.129 / 2.8755 / 8.7；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8755 / 2.8755 / 1.0；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.0 / 1.0 / 11.129；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 11.129 / 1.0 / 1.1513163806271902 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816 |
| FFMA · 混合负载 · 线程=512，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LD_GLOBAL_V4 (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 7.627 / 4.1958 / 6.0；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8765 / 4.1958 / 1.4586476620893447；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.1349443671766342 / 1.2852151209120295 / 11.125；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 7.627 / 0.849 / 0.9200898876404495 | 每线程寄存器 (reg32/thread) = 42；每块线程数 (count) = 512；全块寄存器 (reg32) = 21504 |
| FFMA · 混合负载 · 线程=512，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 9.803 / 3.2642 / 7.7；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.876 / 3.2642 / 1.134979137691238；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.1349443671766342 / 1.0000306363162894 / 11.127；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 9.803 / 0.88 / 1.0322638626763727 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 512；全块寄存器 (reg32) = 11264 |
| FFMA · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LD_GLOBAL_V4 (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 11.129 / 2.8755 / 8.7；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8755 / 2.8755 / 1.0；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.0 / 1.0 / 11.129；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 11.129 / 0.976 / 1.329679216461497 | 每线程寄存器 (reg32/thread) = 42；每块线程数 (count) = 128；全块寄存器 (reg32) = 5376 |
| FFMA · 混合负载 · 线程=256，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，共跑=with LD_GLOBAL_V4 (A4s0123_B4s0123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 40.293 / 3.1767 / 31.5；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8757 / 3.1767 / 1.1046701672636228；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.0488593684796217 / 1.053210945586444 / 44.511；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 40.293 / 0.959 / 1.0029880254319157 | 每线程寄存器 (reg32/thread) = 42；每块线程数 (count) = 256；全块寄存器 (reg32) = 10752 |
| FFMA · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with FFMA (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 11.128 / 2.8756 / 8.7；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8756 / 2.8756 / 1.0；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.0 / 1.0 / 11.128；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 11.128 / 1.0 / 1.347804344428817 | 每线程寄存器 (reg32/thread) = 34；每块线程数 (count) = 128；全块寄存器 (reg32) = 4352 |
| FFMA · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LD_SHARED_V4 (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 11.129 / 2.8755 / 8.7；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8755 / 2.8755 / 1.0；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.0 / 1.0 / 11.129；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 11.129 / 0.999 / 1.4257345673465722 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 128；全块寄存器 (reg32) = 5120 |
| FFMA · 混合负载 · 线程=512，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LD_SHARED_V4 (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 7.143 / 4.4802 / 5.6；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8763 / 4.4802 / 1.5576261168862775；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.1349443671766342 / 1.3724250826154023 / 11.125；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 7.143 / 0.818 / 0.8912359550561797 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 512；全块寄存器 (reg32) = 20480 |
| FFMA · 混合负载 · 线程=512，掩码=0x1110，活动 warp=[4, 8, 12]，调度器=[0]，共跑=with LD_SHARED_V4 (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 15.889 / 6.0419 / 12.4；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 5.0003 / 6.0419 / 1.208307501549907；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.1349443671766342 / 1.0646402911851758 / 19.199；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 15.889 / 0.786 / 0.8814521589666127 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 512；全块寄存器 (reg32) = 20480 |
| FFMA · 混合负载 · 线程=128，掩码=0xe，活动 warp=[1, 2, 3]，调度器=[1, 2, 3]，共跑=with LD_SHARED_V4 (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 33.39 / 2.8751 / 26.1；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8751 / 2.8751 / 1.0；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.0 / 1.0 / 33.39；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 33.39 / 1.0 / 1.0476190476190477 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 128；全块寄存器 (reg32) = 5120 |
| FFMA · 混合负载 · 线程=256，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，共跑=with LD_SHARED_V4 (A4s0123_B4s0123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 39.882 / 3.2095 / 31.2；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8757 / 3.2095 / 1.1160760858225822；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.0488593684796217 / 1.0640855384076846 / 44.511；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 39.882 / 0.954 / 1.0116825054480914 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 256；全块寄存器 (reg32) = 10240 |
| FFMA · 混合负载 · 线程=256，掩码=0xf0，活动 warp=[4, 5, 6, 7]，调度器=[0, 1, 2, 3]，共跑=with LD_SHARED_V4 (A4s0123_B4s0123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 结构上限比例 (%) = 37.013 / 3.4583 / 28.9；共跑 solo_cyc_per_unit (cyc/unit) / 共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) = 2.8751 / 3.4583 / 1.2028451184306632；共跑 neutral_control_x (ratio) / 共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) = 1.0488593684796217 / 1.146812580007034 / 44.52；共跑 coex_op_per_cyc_sm (op/cyc/SM) / 共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 37.013 / 0.944 / 0.9499326145552559 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 256；全块寄存器 (reg32) = 10240 |
| FFMA · 汇总工况 · FFMA · 未给定计时起止，实测，依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit)，共跑=exclusive，谓词=all-32-lane | 操作率=7.314 op/cyc/SM，元素率=7.314 elem/cyc/SM，返回延迟=4.161 cyc，单 warp 占用=4.3754 cyc/unit/warp，回边均摊=3.8892 cyc/loop-instr，结构上限比例=5.7 %，依赖链斜率=4.1609 cyc/op，循环截距=6.099 cyc，拟合 R²=0.99936 R²，依赖长度4→24.012 cyc/iter，依赖长度8→39.012 cyc/iter，依赖长度16→71.0112 cyc/iter，依赖长度32→140.0128 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 36；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FFMA×32, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 汇总工况 · FFMA · 未给定计时起止，实测 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent，共跑=exclusive，谓词=all-32-lane | 操作率=89.873 op/cyc/SM，元素率=89.873 elem/cyc/SM，单 warp 占用=11.3939 cyc/unit/warp，回边均摊=8.2865 cyc/loop-instr，结构上限比例=70.2 % | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FFMA×8, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FFMA · 混合负载 · FFMA / fp32，GPU1 coex · warps_total=1，nthreads=128，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · with MUFU.RCP (A1s0_B3s123) · all-32-lane | 选定读数 = 11.128 op/cyc/SM，2.8756 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=2.8756，coex_cyc_per_unit=2.8756，degradation_x=1.0，neutral_control_x=1.0，over_control_x=1.0，solo_op_per_cyc_sm=11.128，coex_op_per_cyc_sm=11.128，window_overlap=1.0，summed_vs_best_solo=1.985476443499823 | — |
| FFMA · 混合负载 · FFMA / fp32，GPU1 coex · warps_total=1，nthreads=512，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · with MUFU.RCP (A1s0_B3s0) · all-32-lane | 选定读数 = 10.478 op/cyc/SM，3.0541 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=2.8763，coex_cyc_per_unit=3.0541，degradation_x=1.0618155268921878，neutral_control_x=1.1349443671766342，over_control_x=0.93556614544344，solo_op_per_cyc_sm=11.126，coex_op_per_cyc_sm=10.478，window_overlap=0.97，summed_vs_best_solo=1.2908502606507282 | — |
| FFMA · 混合负载 · FFMA / fp32，GPU1 coex · warps_total=3，nthreads=512，mask=0x1110，warps=[4, 8, 12]，schedulers=[0]，warps_per_scheduler=0=3 · 8 accumulators · all-independent · with MUFU.RCP (A1s0_B3s0) · all-32-lane | 选定读数 = 16.167 op/cyc/SM，5.9379 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=5.5561，coex_cyc_per_unit=5.9379，degradation_x=1.0687172657079607，neutral_control_x=1.1349443671766342，over_control_x=0.9416472706645308，solo_op_per_cyc_sm=17.278，coex_op_per_cyc_sm=16.167，window_overlap=0.82，summed_vs_best_solo=1.1027896747308719 | — |
| FFMA · 混合负载 · FFMA / fp32，GPU1 coex · warps_total=3，nthreads=128，mask=0xe，warps=[1, 2, 3]，schedulers=[1, 2, 3]，warps_per_scheduler=1=1，2=1，3=1 · 8 accumulators · all-independent · with MUFU.RCP (A1s0_B3s123) · all-32-lane | 选定读数 = 33.389 op/cyc/SM，2.8752 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=2.8752，coex_cyc_per_unit=2.8752，degradation_x=1.0，neutral_control_x=1.0，over_control_x=1.0，solo_op_per_cyc_sm=33.389，coex_op_per_cyc_sm=33.389，window_overlap=1.0，summed_vs_best_solo=1.112731737997544 | — |
| FFMA · 混合负载 · FFMA / fp32，GPU1 coex · warps_total=4，nthreads=256，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 8 accumulators · all-independent · with MUFU.RCP (A4s0123_B4s0123) · all-32-lane | 选定读数 = 44.033 op/cyc/SM，2.9069 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=2.8757，coex_cyc_per_unit=2.9069，degradation_x=1.0108495322877906，neutral_control_x=1.0488593684796217，over_control_x=0.9637607887824576，solo_op_per_cyc_sm=44.51，coex_op_per_cyc_sm=44.033，window_overlap=0.795，summed_vs_best_solo=1.2552909458548642 | — |
| FFMA · 混合负载 · FFMA / fp32，GPU1 coex · warps_total=4，nthreads=256，mask=0xf0，warps=[4, 5, 6, 7]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 8 accumulators · all-independent · with MUFU.RCP (A4s0123_B4s0123) · all-32-lane | 选定读数 = 42.664 op/cyc/SM，3.0002 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=2.8752，coex_cyc_per_unit=3.0002，degradation_x=1.0434752365052866，neutral_control_x=1.0488593684796217，over_control_x=0.9948666788550121，solo_op_per_cyc_sm=44.518，coex_op_per_cyc_sm=42.664，window_overlap=0.8，summed_vs_best_solo=1.2176647648142325 | — |
| FFMA · 独立累加器数扫描 · FFMA / fp32，GPU1 ilp · warps_total=1，nthreads=32，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 1.391 op/cyc/SM，1.391 elem/cyc/SM，23.0005 cyc/unit/warp，5.7501 cyc/循环指令，单链读数含回边控制，纯依赖延迟另用拟合斜率，20 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · FFMA / fp32，GPU1 sched · warps_total=4，nthreads=416，mask=0x1111，warps=[0, 4, 8, 12]，schedulers=[0]，warps_per_scheduler=0=4 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 4.923 op/cyc/SM，4.923 elem/cyc/SM，26.0005 cyc/unit/warp，6.5001 cyc/循环指令，20 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 依赖链长度扫描 · FFMA / fp32，GPU1 chain · warps_total=1，nthreads=32，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 1.391 op/cyc/SM，1.391 elem/cyc/SM，23.0005 cyc/unit/warp，5.7501 cyc/循环指令，单链读数含回边控制，纯依赖延迟另用拟合斜率，20 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · FFMA / fp32，GPU1 sched · warps_total=1，nthreads=32，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 1.391 op/cyc/SM，1.391 elem/cyc/SM，23.0005 cyc/unit/warp，5.7501 cyc/循环指令，单链读数含回边控制，纯依赖延迟另用拟合斜率，20 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · FFMA / fp32，GPU1 sched · warps_total=4，nthreads=192，mask=0x33，warps=[0, 1, 4, 5]，schedulers=[0, 1]，warps_per_scheduler=0=2，1=2 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 5.565 op/cyc/SM，5.565 elem/cyc/SM，23.0005 cyc/unit/warp，5.7501 cyc/循环指令，20 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · FFMA / fp32，GPU1 sched · warps_total=3，nthreads=96，mask=0x7，warps=[0, 1, 2]，schedulers=[0, 1, 2]，warps_per_scheduler=0=1，1=1，2=1 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 4.174 op/cyc/SM，4.174 elem/cyc/SM，23.0005 cyc/unit/warp，5.7501 cyc/循环指令，20 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 独立累加器数扫描 · FFMA / fp32，GPU1 ilp · warps_total=4，nthreads=128，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 5.565 op/cyc/SM，5.565 elem/cyc/SM，23.0005 cyc/unit/warp，5.7501 cyc/循环指令，20 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · warp 与调度器放置 · FFMA / fp32，GPU1 sched · warps_total=8，nthreads=448，mask=0x3333，warps=[0, 1, 4, 5, 8, 9, 12, 13]，schedulers=[0, 1]，warps_per_scheduler=0=4，1=4 · 1 accumulators · single-chain · exclusive · all-32-lane | 选定读数 = 9.846 op/cyc/SM，9.846 elem/cyc/SM，26.0005 cyc/unit/warp，6.5001 cyc/循环指令，20 regs/thread，spill 0 B，回边目标 1 / 4 条指令 | 回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, FFMA×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| FFMA · 混合负载 · FFMA / fp32，GPU1 coex · warps_total=1，nthreads=128，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · with HFMA2 (A1s0_B3s123) · all-32-lane | 选定读数 = 11.129 op/cyc/SM，2.8755 cyc/unit/warp，28 regs/thread，spill 0 B，共存 solo_cyc_per_unit=2.8755，coex_cyc_per_unit=2.8755，degradation_x=1.0，neutral_control_x=1.0，over_control_x=1.0，solo_op_per_cyc_sm=11.129，coex_op_per_cyc_sm=11.129，window_overlap=1.0，summed_vs_best_solo=1.4782758176114144 | — |
| FFMA · 混合负载 · FFMA / fp32，GPU1 coex · warps_total=1，nthreads=512，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · with HFMA2 (A1s0_B3s0) · all-32-lane | 选定读数 = 10.103 op/cyc/SM，3.1674 cyc/unit/warp，28 regs/thread，spill 0 B，共存 solo_cyc_per_unit=2.8762，coex_cyc_per_unit=3.1674，degradation_x=1.101244697865239，neutral_control_x=1.1349443671766342，over_control_x=0.9703072059864672，solo_op_per_cyc_sm=11.126，coex_op_per_cyc_sm=10.103，window_overlap=0.768，summed_vs_best_solo=1.6051047002786014 | — |

| 失败原因、输入与证据边界 |
| --- |
| 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量，[928 threads]，U1_unit=FP32-ALU，U2_instr=FFMA，U3_fmt=fp32，U4_ilp_accumulators=64，U6_dep_shape=all-independent，U7_coexist=exclusive，U8_predication=all-32-lane，U5_conc=nthreads=928，mask=0x11111111，负对照 |

<a id="fadd"></a>

## FADD

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=FP32-ALU，被测指令=FADD，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FADD · 汇总工况 · FADD · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 7.585；元素率 (elem/cyc/SM) = 7.585；单 warp 占用 (cyc/unit/warp) = 4.2191；回边均摊 (cyc/loop-instr) = 3.8575；结构上限比例 (%) = 5.9；返回延迟=3.976 cyc，依赖链斜率=3.9761 cyc/op，循环截距=7.621 cyc，拟合 R²=0.99993 R²，依赖长度4→24.0116 cyc/iter，依赖长度8→39.012 cyc/iter，依赖长度16→71.0112 cyc/iter，依赖长度32→135.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FADD×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| FADD · 汇总工况 · FADD · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 107.69；元素率 (elem/cyc/SM) = 107.69；单 warp 占用 (cyc/unit/warp) = 1.1886；回边均摊 (cyc/loop-instr) = 1.1354；结构上限比例 (%) = 84.1 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| FADD · 汇总工况 · FADD · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 26.922；元素率 (elem/cyc/SM) = 26.922；单 warp 占用 (cyc/unit/warp) = 0.9654；回边均摊 (cyc/loop-instr) = 1.1354；结构上限比例 (%) = 21.0；拟合 R²=0.99744 R²，独立链斜率=0.9654 cyc/warp-instr，拟合截距=13.818 cyc，独立累加器8→23.004 cyc/iter，独立累加器16→28.008 cyc/iter，独立累加器32→44.032 cyc/iter，独立累加器64→76.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FADD×64, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="fadd-missing-fields"></a>

## fadd · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| FADD | coexist_degradation 为 null | 1 |
| FADD | coexist_degradation、latency_cyc 为 null | 2 |

<a id="ffma-missing-fields"></a>

## ffma · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| FFMA | coexist_degradation、latency_cyc 为 null | 30 |
| FFMA | coexist_degradation、latency_cyc、serialization_factor_vs_div1 为 null | 7 |
| FFMA | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、sass/confirmed 为 null | 12 |
| FFMA | coexist_degradation 为 null | 1 |

<a id="fmul"></a>

## FMUL

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=FP32-ALU，被测指令=FMUL，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| FMUL · 汇总工况 · FMUL · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 90.014；元素率 (elem/cyc/SM) = 90.014；单 warp 占用 (cyc/unit/warp) = 11.3761；回边均摊 (cyc/loop-instr) = 8.2735；结构上限比例 (%) = 70.3 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FMUL×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| FMUL · 汇总工况 · FMUL · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 7.585；元素率 (elem/cyc/SM) = 7.585；单 warp 占用 (cyc/unit/warp) = 4.2191；回边均摊 (cyc/loop-instr) = 3.8575；结构上限比例 (%) = 5.9；返回延迟=3.976 cyc，依赖链斜率=3.9761 cyc/op，循环截距=7.621 cyc，拟合 R²=0.99993 R²，依赖长度4→24.0116 cyc/iter，依赖长度8→39.012 cyc/iter，依赖长度16→71.0112 cyc/iter，依赖长度32→135.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FMUL×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| FMUL · 汇总工况 · FMUL · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 26.922；元素率 (elem/cyc/SM) = 26.922；单 warp 占用 (cyc/unit/warp) = 0.9654；回边均摊 (cyc/loop-instr) = 1.1354；结构上限比例 (%) = 21.0；拟合 R²=0.99744 R²，独立链斜率=0.9654 cyc/warp-instr，拟合截距=13.818 cyc，独立累加器8→23.004 cyc/iter，独立累加器16→28.008 cyc/iter，独立累加器32→44.032 cyc/iter，独立累加器64→76.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FMUL×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| FMUL · 汇总工况 · FMUL · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 107.69；元素率 (elem/cyc/SM) = 107.69；单 warp 占用 (cyc/unit/warp) = 1.1886；回边均摊 (cyc/loop-instr) = 1.1354；结构上限比例 (%) = 84.1 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FMUL×64, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="fmul-missing-fields"></a>

## fmul · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| FMUL | coexist_degradation、latency_cyc 为 null | 3 |
| FMUL | coexist_degradation 为 null | 1 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [TMA bulk 发起、预取与完成](../memory/E20021-tensor-memory-accelerator-bulk-and-prefetch.md#issue-and-completion) · [超越函数与激活序列](E20013-special-function-and-activation-throughput.md#activation-math-variants) · [FP64 算术与 DFMA 启动失败](E20008-fp64-alu-and-dfma-launch-limits.md#dfma)

[72.75 TFLOP/s 的纯 FFMA 结构分母](../../../../profile/nsight-compute/nvidia-sm103/2026.1/E40017-calibration-denominators-and-metric-scope.md#calibration)
