# E20012 普通倒数与无 FTZ 复合探针

普通 RCP 与 FFMA 交替、减去 FFMA 对照得约 20.04 cyc/op；无 FTZ 探针每步另有两次 FMUL、两次 FSEL 和两条比较。32 次复合依赖操作的 228 条静态回边含 MUFU.RCP×32、FMUL×64、FSEL×64、两种 FSETP 各×32，斜率 42.0 cyc/op。

**为什么相关操作会得到约 20.04 和 42.0 cyc/op？**

可以直接验证复合链的斜率。依赖步数 4、8、16、32 对应 175.0116、343.012、679.0112、1351.0112 cyc/iteration。末两点之差除以 16 约为 42.0。32 是回边中 RCP 次数；每次输入还穿过选择、比较与乘法。

<a id="rcp-approx-f32"></a>

## 普通 RCP 的 FFMA 差分

另一组双 GPU 探针交替 RCP/SIN 与 FADD/FMUL 得 24 cyc/step；作者扣除消费者的 6 cyc，推得 18 cyc。下表的 20.04 使用 FFMA 差分，NOFTZ 的 42.0 则计入逐步比较、选择和乘法。[双 GPU 的原始配对分母](../measurement/E20110-sass-dependency-and-issue-calibration.md#calibration-windows)

| PTX 变体 / 探针记录的 SASS | 被计量的工作 | 实测（单位） |
| --- | --- | --- |
| `rcp.approx.f32` / `MUFU.RCP` | 交替 RCP、FFMA，扣去 FFMA | 约 20.04 cyc/op |

<a id="mufu-rcp-noftz"></a>

## MUFU.RCP.NOFTZ

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=SFU(MUFU)，被测指令=MUFU.RCP_NOFTZ，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.RCP_NOFTZ · 汇总工况 · MUFU.RCP_NOFTZ · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 14.051；元素率 (elem/cyc/SM) = 14.051；单 warp 占用 (cyc/unit/warp) = 72.8788；回边均摊 (cyc/loop-instr) = 9.7172 | 每线程寄存器 (reg32/thread) = 26；每块线程数 (count) = 1024；全块寄存器 (reg32) = 26624；回边指令数 (条) = 60；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FMUL×16, FSEL×16, FSETP.GEU.AND×8, FSETP.GT.AND×8, IMAD.MOV.U32×1, MUFU.RCP×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP_NOFTZ · 汇总工况 · MUFU.RCP_NOFTZ · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 3.33；元素率 (elem/cyc/SM) = 3.33；单 warp 占用 (cyc/unit/warp) = 8.5325；回边均摊 (cyc/loop-instr) = 1.3608；独立链斜率=8.5325 cyc/warp-instr，拟合截距=66.3 cyc，拟合 R²=0.98709 R²，独立累加器8→116.004 cyc/iter，独立累加器16→236.008 cyc/iter，独立累加器32→322.032 cyc/iter，独立累加器64→615.0592 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 90；每块线程数 (count) = 32；全块寄存器 (reg32) = 2880；回边指令数 (条) = 452；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FMUL×128, FSEL×128, FSETP.GEU.AND×64, FSETP.GT.AND×64, IMAD.MOV.U32×1, MUFU.RCP×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP_NOFTZ · 汇总工况 · 无 FTZ 倒数复合依赖链（MUFU.RCP_NOFTZ） · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 0.758；元素率 (elem/cyc/SM) = 0.758；单 warp 占用 (cyc/unit/warp) = 42.2191；回边均摊 (cyc/loop-instr) = 5.9255；拟合 R²=1.0 R²，返回延迟=42.0 cyc，依赖链斜率=42.0 cyc/op，循环截距=7.012 cyc，依赖长度4→175.0116 cyc/iter，依赖长度8→343.012 cyc/iter，依赖长度16→679.0112 cyc/iter，依赖长度32→1351.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 32；全块寄存器 (reg32) = 576；回边指令数 (条) = 228；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FMUL×64, FSEL×64, FSETP.GEU.AND×32, FSETP.GT.AND×32, IMAD.MOV.U32×1, MUFU.RCP×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP_NOFTZ · 汇总工况 · MUFU.RCP_NOFTZ · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 13.319；元素率 (elem/cyc/SM) = 13.319；单 warp 占用 (cyc/unit/warp) = 9.6104；回边均摊 (cyc/loop-instr) = 1.3608 | 每线程寄存器 (reg32/thread) = 90；每块线程数 (count) = 128；全块寄存器 (reg32) = 11520；回边指令数 (条) = 452；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FMUL×128, FSEL×128, FSETP.GEU.AND×64, FSETP.GT.AND×64, IMAD.MOV.U32×1, MUFU.RCP×64, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="mufu-rcp-noftz-missing-fields"></a>

## mufu rcp noftz · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.RCP_NOFTZ | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| MUFU.RCP_NOFTZ | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="mufu-rcp"></a>

## MUFU.RCP

普通 RCP 的 4 个独立累加器工况，回边为 4 条 MUFU.RCP 加 3 条循环控制，独立发起和串行依赖应分别取窗。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=SFU(MUFU)，被测指令=MUFU.RCP，格式=fp32，GPU=1。

固定条件：未给定计时起止，共跑=exclusive，谓词=all-32-lane，阶段=chain。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.RCP · 依赖链长度扫描 · MUFU.RCP · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=mixed(chain_len=2) | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 0；回边目标指令 (条) = 0；期望目标指令 (条) = 16；未通过回边目标指令核对 |
| MUFU.RCP · 依赖链长度扫描 · MUFU.RCP · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率=3.555 op/cyc/SM，元素率=3.555 elem/cyc/SM，单 warp 占用=9.0005 cyc/unit/warp，回边均摊=5.1431 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, MUFU.RCP×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 依赖链长度扫描 · MUFU.RCP · 实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率=3.764 op/cyc/SM，元素率=3.764 elem/cyc/SM，单 warp 占用=8.5005 cyc/unit/warp，回边均摊=6.1822 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.RCP×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 依赖链长度扫描 · MUFU.RCP · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=4) | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 0；回边目标指令 (条) = 0；期望目标指令 (条) = 4；未通过回边目标指令核对 |
| MUFU.RCP · 依赖链长度扫描 · MUFU.RCP · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=mixed(chain_len=8) | 仅有执行状态或计数，未给该性能量 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 0；回边目标指令 (条) = 0；期望目标指令 (条) = 32；未通过回边目标指令核对 |

固定条件：未给定计时起止，实测，MUFU.RCP，独立累加器=8，依赖=all-independent，共跑=exclusive，阶段=div。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.RCP · 谓词与分歧 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，谓词=all-32-lane | 操作率 (op/cyc/SM) = 15.058；元素率 (elem/cyc/SM) = 15.058；单 warp 占用 (cyc/unit/warp) = 8.5005；回边均摊 (cyc/loop-instr) = 6.1822；有效 lane 操作率 (useful lane-op/cyc/SM) = 15.058 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.RCP×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 谓词与分歧 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，谓词=branch-divergent 2-way | 操作率 (op/cyc/SM) = 5.657；元素率 (elem/cyc/SM) = 5.657；单 warp 占用 (cyc/unit/warp) = 22.6255；回边均摊 (cyc/loop-instr) = 7.8697；有效 lane 操作率 (useful lane-op/cyc/SM) = 5.657 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 128；全块寄存器 (reg32) = 2816；回边指令数 (条) = 23；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA×3, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, IADD3×1, ISETP.NE.U32.AND×1, MUFU.RCP×16 |
| MUFU.RCP · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 2-way | 操作率 (op/cyc/SM) = 1.414；元素率 (elem/cyc/SM) = 1.414；单 warp 占用 (cyc/unit/warp) = 22.6255；回边均摊 (cyc/loop-instr) = 7.8697；有效 lane 操作率 (useful lane-op/cyc/SM) = 1.414 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 23；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA×3, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, IADD3×1, ISETP.NE.U32.AND×1, MUFU.RCP×16 |
| MUFU.RCP · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 4-way | 操作率 (op/cyc/SM) = 0.602；元素率 (elem/cyc/SM) = 0.602；单 warp 占用 (cyc/unit/warp) = 53.1255；回边均摊 (cyc/loop-instr) = 9.2392；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.602 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 46；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA×7, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, ISETP.GT.AND×1, ISETP.NE.U32.AND×3, MUFU.RCP×32, VIADD×1 |
| MUFU.RCP · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 32-way | 操作率 (op/cyc/SM) = 0.067；元素率 (elem/cyc/SM) = 0.067；单 warp 占用 (cyc/unit/warp) = 474.8761；回边均摊 (cyc/loop-instr) = 10.7317；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.067 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 354；回边目标指令 (条) = 256；期望目标指令 (条) = 256；静态回边：BRA×63, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, ISETP.GT.AND×15, ISETP.NE.U32.AND×17, MUFU.RCP×256, VIADD×1 |
| MUFU.RCP · 谓词与分歧 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，谓词=branch-divergent 8-way | 操作率 (op/cyc/SM) = 0.282；元素率 (elem/cyc/SM) = 0.282；单 warp 占用 (cyc/unit/warp) = 113.3755；回边均摊 (cyc/loop-instr) = 10.0778；有效 lane 操作率 (useful lane-op/cyc/SM) = 0.282 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 90；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA×15, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, ISETP.GT.AND×3, ISETP.NE.U32.AND×5, MUFU.RCP×64, VIADD×1 |

固定条件：未给定计时起止，实测，MUFU.RCP，共跑=exclusive，谓词=all-32-lane，阶段=ilp。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.RCP · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 7.937；元素率 (elem/cyc/SM) = 7.937；单 warp 占用 (cyc/unit/warp) = 8.0636；回边均摊 (cyc/loop-instr) = 7.7025 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 64；全块寄存器 (reg32) = 5184；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.RCP×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 7.529；元素率 (elem/cyc/SM) = 7.529；单 warp 占用 (cyc/unit/warp) = 8.5005；回边均摊 (cyc/loop-instr) = 6.1822 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 64；全块寄存器 (reg32) = 1408；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.RCP×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 3.555；元素率 (elem/cyc/SM) = 3.555；单 warp 占用 (cyc/unit/warp) = 9.0005；回边均摊 (cyc/loop-instr) = 5.1431 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, MUFU.RCP×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 2.783；单 warp 占用 (cyc/unit/warp) = 23.0005；回边均摊 (cyc/loop-instr) = 5.7501 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, MUFU.RCP×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 3.938；元素率 (elem/cyc/SM) = 3.938；单 warp 占用 (cyc/unit/warp) = 8.1261；回边均摊 (cyc/loop-instr) = 7.4296 | 每线程寄存器 (reg32/thread) = 41；每块线程数 (count) = 32；全块寄存器 (reg32) = 1312；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, MUFU.RCP×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 2.782；元素率 (elem/cyc/SM) = 2.782；单 warp 占用 (cyc/unit/warp) = 11.5005；回边均摊 (cyc/loop-instr) = 4.6002 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, MUFU.RCP×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 5.565；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 11.5005；回边均摊 (cyc/loop-instr) = 4.6002 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, MUFU.RCP×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 7.111；元素率 (elem/cyc/SM) = 7.111；单 warp 占用 (cyc/unit/warp) = 9.0005；回边均摊 (cyc/loop-instr) = 5.1431 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 64；全块寄存器 (reg32) = 1408；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, MUFU.RCP×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 3.764；元素率 (elem/cyc/SM) = 3.764；单 warp 占用 (cyc/unit/warp) = 8.5005；回边均摊 (cyc/loop-instr) = 6.1822 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.RCP×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=16，依赖=all-independent | 操作率 (op/cyc/SM) = 3.879；元素率 (elem/cyc/SM) = 3.879；单 warp 占用 (cyc/unit/warp) = 8.2505；回边均摊 (cyc/loop-instr) = 6.9478 | 每线程寄存器 (reg32/thread) = 27；每块线程数 (count) = 32；全块寄存器 (reg32) = 864；回边指令数 (条) = 19；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, MUFU.RCP×16, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 3.968；元素率 (elem/cyc/SM) = 3.968；单 warp 占用 (cyc/unit/warp) = 8.0636；回边均摊 (cyc/loop-instr) = 7.7025 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.RCP×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · warp 与调度器放置 · MUFU.RCP · 未给定计时起止，实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent，共跑=exclusive，谓词=all-32-lane，阶段=sched | 操作率=3.764 op/cyc/SM，元素率=3.764 elem/cyc/SM，单 warp 占用=8.5005 cyc/unit/warp，回边均摊=6.1822 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.RCP×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RCP · warp 与调度器放置 · MUFU.RCP · 未给定计时起止，实测 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent，共跑=exclusive，谓词=all-32-lane，阶段=sched | 操作率=3.968 op/cyc/SM，元素率=3.968 elem/cyc/SM，单 warp 占用=8.0636 cyc/unit/warp，回边均摊=7.7025 cyc/loop-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.RCP×64, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，MUFU.RCP，独立累加器=8，依赖=all-independent，谓词=all-32-lane，阶段=coex。

同一格的值依表头顺序排列。 — 表示该工况未给此项。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.RCP · 混合负载 · 线程=512，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 3.601 / 8.8876 / 8.501；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 8.8876 / 1.0454770027055642 / 1.0454770027055642；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 3.764 / 3.601；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.954 / 1.4040913921360256 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 512；全块寄存器 (reg32) = 11776 |
| MUFU.RCP · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with DADD-depchain(neutral) (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 3.764 / 8.5005 / 8.5005；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 8.5005 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 3.764 / 3.764；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.4473963868225292 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 128；全块寄存器 (reg32) = 2944 |
| MUFU.RCP · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with FFMA (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 3.764 / 8.5006 / 8.5006；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 8.5006 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 3.764 / 3.764；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.112731737997544 | 每线程寄存器 (reg32/thread) = 34；每块线程数 (count) = 128；全块寄存器 (reg32) = 4352 |
| MUFU.RCP · 混合负载 · 线程=128，掩码=0xe，活动 warp=[1, 2, 3]，调度器=[1, 2, 3]，共跑=with FFMA (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 11.292 / 8.5014 / 8.5014；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 8.5014 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 11.292 / 11.292；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 1.0 / 1.985476443499823 | 每线程寄存器 (reg32/thread) = 34；每块线程数 (count) = 128；全块寄存器 (reg32) = 4352 |
| MUFU.RCP · 混合负载 · 线程=128，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LD_SHARED_V4 (A1s0_B3s123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 3.764 / 8.5005 / 8.5005；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 8.5005 / 1.0 / 1.0；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.0 / 3.764 / 3.764；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.991 / 1.7940928270042191 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 128；全块寄存器 (reg32) = 5120 |
| MUFU.RCP · 混合负载 · 线程=512，掩码=0x1，活动 warp=[0]，调度器=[0]，共跑=with LD_SHARED_V4 (A1s0_B3s0) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 2.79 / 11.4684 / 8.501；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 11.4684 / 1.3490648159040115 / 1.0454770027055642；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.2903821054052838 / 3.764 / 2.79；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.827 / 1.565356004250797 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 512；全块寄存器 (reg32) = 20480 |
| MUFU.RCP · 混合负载 · 线程=256，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，共跑=with LD_SHARED_V4 (A4s0123_B4s0123) | 操作率 (op/cyc/SM) / 单 warp 占用 (cyc/unit/warp) / 共跑 solo_cyc_per_unit (cyc/unit) = 13.215 / 9.6861 / 8.5006；共跑 coex_cyc_per_unit (cyc/unit) / 共跑 degradation_x (ratio) / 共跑 neutral_control_x (ratio) = 9.6861 / 1.139460743947486 / 1.0085287094004023；共跑 over_control_x (ratio) / 共跑 solo_op_per_cyc_sm (op/cyc/SM) / 共跑 coex_op_per_cyc_sm (op/cyc/SM) = 1.129824796584052 / 15.058 / 13.215；共跑 window_overlap (ratio) / 共跑 summed_vs_best_solo (ratio) = 0.911 / 1.2676982334971443 | 每线程寄存器 (reg32/thread) = 40；每块线程数 (count) = 256；全块寄存器 (reg32) = 10240 |

共同值：启动资源/spill_bytes = 0 B。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.RCP · 混合负载 · MUFU.RCP / fp32，GPU1 coex · warps_total=1，nthreads=512，mask=0x1，warps=[0]，schedulers=[0]，warps_per_scheduler=0=1 · 8 accumulators · all-independent · with FFMA (A1s0_B3s0) · all-32-lane | 选定读数 = 2.887 op/cyc/SM，11.084 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=8.5012，coex_cyc_per_unit=11.084，degradation_x=1.303815931868442，neutral_control_x=1.0454770027055642，over_control_x=1.247101493858142，solo_op_per_cyc_sm=3.764，coex_op_per_cyc_sm=2.887，window_overlap=0.82，summed_vs_best_solo=1.1027896747308719 | — |
| MUFU.RCP · 混合负载 · MUFU.RCP / fp32，GPU1 coex · warps_total=3，nthreads=512，mask=0x1110，warps=[4, 8, 12]，schedulers=[0]，warps_per_scheduler=0=3 · 8 accumulators · all-independent · with FFMA (A1s0_B3s0) · all-32-lane | 选定读数 = 3.884 op/cyc/SM，24.7178 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=24.0064，coex_cyc_per_unit=24.7178，degradation_x=1.0296337643295121，neutral_control_x=1.0454770027055642，over_control_x=0.9848459235975046，solo_op_per_cyc_sm=3.999，coex_op_per_cyc_sm=3.884，window_overlap=0.97，summed_vs_best_solo=1.2908502606507282 | — |
| MUFU.RCP · 混合负载 · MUFU.RCP / fp32，GPU1 coex · warps_total=4，nthreads=256，mask=0xf，warps=[0, 1, 2, 3]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 8 accumulators · all-independent · with FFMA (A4s0123_B4s0123) · all-32-lane | 选定读数 = 11.544 op/cyc/SM，11.0875 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=8.5007，coex_cyc_per_unit=11.0875，degradation_x=1.3043043514063548，neutral_control_x=1.0085287094004023，over_control_x=1.2932743899594086，solo_op_per_cyc_sm=15.058，coex_op_per_cyc_sm=11.544，window_overlap=0.8，summed_vs_best_solo=1.2176647648142325 | — |
| MUFU.RCP · 混合负载 · MUFU.RCP / fp32，GPU1 coex · warps_total=4，nthreads=256，mask=0xf0，warps=[4, 5, 6, 7]，schedulers=[0, 1, 2, 3]，warps_per_scheduler=0=1，1=1，2=1，3=1 · 8 accumulators · all-independent · with FFMA (A4s0123_B4s0123) · all-32-lane | 选定读数 = 11.84 op/cyc/SM，10.8108 cyc/unit/warp，34 regs/thread，spill 0 B，共存 solo_cyc_per_unit=8.5018，coex_cyc_per_unit=10.8108，degradation_x=1.2715895457432544，neutral_control_x=1.0085287094004023，over_control_x=1.2608362398520603，solo_op_per_cyc_sm=15.056，coex_op_per_cyc_sm=11.84，window_overlap=0.795，summed_vs_best_solo=1.2552909458548642 | — |

实验均为 FP32、每 warp 8 个独立累加器，下表逐格保留被记录一侧的 active mask 和放置标签，A/B 表示同次运行的两组。 solo 与 coex 分别为单跑和共跑。 degradation / neutral 衡量扣除匹配对照后的相对变化。 该批的 SASS 字段未提供逐格核实的回边计数，它引用同操作的独立吞吐格。 寄存器按 32-bit、每 CTA 上限 65,536 个统计，spill 按 B。

| 放置 | 线程 / 活跃 mask | 活跃 warp / 调度器 | 单跑 → 共跑 op/cyc/SM | 单跑 → 共跑 cyc/unit | 共跑 / 单跑 | 中性对照 / 相对中性对照 | 窗口重叠 / summed_vs_best_solo | 寄存器每线程 / 已用 / spill B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| with IMAD (A4s0123_B4s0123) | 256 / `0xf` | [0, 1, 2, 3] / [0, 1, 2, 3] | 15.058 → 13.347 | 8.5007 → 9.5903 | 1.1281776794852187 | 1.0085287094004023 / 1.1186371483226798 | 0.886 / 1.3389365700066023 | 28 / 7168 / 0 |
| with IMAD (A1s0_B3s0) | 512 / `0x1110` | [4, 8, 12] / [0] | 3.999 → 3.936 | 24.0047 → 24.3896 | 1.0160343599378456 | 1.0454770027055642 / 0.9718380770772339 | 0.988 / 1.3725490196078431 | 28 / 14336 / 0 |
| with IMAD (A1s0_B3s123) | 128 / `0x1` | [0] / [0] | 3.764 → 3.764 | 8.5005 → 8.5005 | 1.0 | 1.0 / 1.0 | 1.0 / 1.1274333886312085 | 28 / 3584 / 0 |
| with IMAD (A1s0_B3s123) | 128 / `0xe` | [1, 2, 3] / [1, 2, 3] | 11.293 → 11.293 | 8.5011 → 8.5011 | 1.0 | 1.0 / 1.0 | 1.0 / 1.8717789781280438 | 28 / 3584 / 0 |
| with IMAD (A4s0123_B4s0123) | 256 / `0xf0` | [4, 5, 6, 7] / [0, 1, 2, 3] | 15.056 → 13.346 | 8.5014 → 9.5906 | 1.1281200743406967 | 1.0085287094004023 / 1.1185800303209958 | 0.886 / 1.3389542118495568 | 28 / 7168 / 0 |
| with IMAD (A1s0_B3s0) | 512 / `0x1` | [0] / [0] | 3.764 → 3.282 | 8.5011 → 9.7508 | 1.1470045052993143 | 1.0454770027055642 / 1.0971111773200266 | 0.903 / 1.1832912737415326 | 28 / 14336 / 0 |

<a id="mufu-rcp-missing-fields"></a>

## mufu rcp · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.RCP | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 3 |
| MUFU.RCP | coexist_degradation、latency_cyc、pct_of_structural_limit、serialization_factor_vs_div1 为 null | 6 |
| MUFU.RCP | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 15 |
| MUFU.RCP | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed 为 null | 7 |

[半 warp MUFU.RCP 的计数与周期](E20007-fp32-alu-dependencies-and-issue-rate.md#predicated-lane-rate)

## 相关实验与规格

[FP32 加、乘与 FFMA 发射](E20007-fp32-alu-dependencies-and-issue-rate.md) · [超越函数与激活序列](E20013-special-function-and-activation-throughput.md) · [依赖、发射、差分与负对照](../measurement/E20050-dependency-chain-and-independent-issue-windows.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [FP64 算术与 DFMA 启动失败](E20008-fp64-alu-and-dfma-launch-limits.md#dfma)
