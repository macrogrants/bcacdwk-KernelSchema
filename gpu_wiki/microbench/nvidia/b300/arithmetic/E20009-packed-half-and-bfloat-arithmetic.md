# E20009 FP16 与 BF16 双元素算术

fma.rn.bf16x2 每个活动 lane 一次处理两个元素。NCU 的 2.00 warp-inst/cyc/SM 对应 2×32×2=128 bf16-elem/cyc/SM；FLOP 计数还需说明是否把乘、加分别计一次。

**打包加乘的每指令吞吐怎样换算成元素率？**

<a id="bffma2-fits"></a>

## BFFMA2 的依赖斜率、端点和四 warp 吞吐

B300 GPU1 独占。每 warp 的 32 个 lane 均活动。下表的目标条数合计所有活动 warp，回边计一轮静态指令。每个 lane 每条 BFFMA2 处理两个 BF16 元素。

| 配置 | 目标条数 / CTA 周期 | 回边目标 / 总条 | 寄存器/thread，spill B | 端点 cyc/目标条/warp | lane-op / elem 每 cyc/SM |
| --- | --- | --- | --- | --- | --- |
| 单 warp，32 线程，mask 0x1，单链长 32，4096 轮 | 131072 / 573481 | 32 / 37 | 20，0 | 4.3753 | 7.314 / 14.628 |
| 单 warp，32 线程，mask 0x1，64 个独立累加器，1536 轮 | 98304 / 225888 | 64 / 73 | 77，0 | 2.2979 | 13.926 / 27.852 |
| 四 warp，128 线程，mask 0xf，分布在四个调度器，每 warp 独立 64 路，1536 轮 | 393216 / 225888 | 64 / 73 | 77，0 | 2.2979 | 55.704 / 111.408 |

以每迭代周期对链长 4/8/16/32 拟合，原报斜率 4.1238 cyc/依赖操作、截距 8.403、R²=0.99876。独立累加器取 8/16/32/64 时原报 2.0512 cyc/warp-inst、截距 16.992、R²=0.99788。最长点直接用总周期除以每 warp 目标条数，仍含固定回边成本。四 warp 的 32×393216/225888 ≈ 55.704 lane-op/cyc/SM，乘 2 得元素率。[两次单 warp 拟合的八个印值](E20009-fit-points.tsv)

<a id="packed-half-controls"></a>

## packed_16b 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 16 位打包 / 指令 / BFADD2 / 依赖时延（cyc） | 3.976 实测 / 此探针依赖链的拟合量 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / BFADD2 / pct of structural limit | 49.4 实测 / pct_of_structural_limit | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / BFADD2 / 峰值操作率（op/cyc/SM） | 63.246 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / BFADD2 / single warp issue cyc per warp instr | 2.0011 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 16 位打包 / 指令 / BFFMA2 / 依赖时延（cyc） | 4.124 实测 / 此探针依赖链的拟合量 | 单 CTA/SM，clock64，本指令的单 warp 链长 4/8/16/32、独立累加器 8/16/32/64。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / BFFMA2 / pct of structural limit | 43.5 实测 / pct_of_structural_limit | 单 CTA/SM，clock64，本指令的单 warp 链长 4/8/16/32、独立累加器 8/16/32/64。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / BFFMA2 / 峰值操作率（op/cyc/SM） | 55.704 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，本指令的单 warp 链长 4/8/16/32、独立累加器 8/16/32/64。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / BFFMA2 / single warp issue cyc per warp instr | 2.0512 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，本指令的单 warp 链长 4/8/16/32、独立累加器 8/16/32/64。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 16 位打包 / 指令 / HADD2 / 依赖时延（cyc） | 3.976 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HADD2 / pct of structural limit | 49.4 实测 / pct_of_structural_limit | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HADD2 / 峰值操作率（op/cyc/SM） | 63.246 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HADD2 / single warp issue cyc per warp instr | 2.0011 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 16 位打包 / 指令 / HFMA2 / 依赖时延（cyc） | 4.124 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HFMA2 / pct of structural limit | 50.0 实测 / pct_of_structural_limit | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HFMA2 / 峰值操作率（op/cyc/SM） | 63.994 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HFMA2 / single warp issue cyc per warp instr | 2.051 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 16 位打包 / 指令 / HMUL2 / 依赖时延（cyc） | 3.976 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HMUL2 / pct of structural limit | 50.0 实测 / pct_of_structural_limit | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HMUL2 / 峰值操作率（op/cyc/SM） | 63.997 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 16 位打包 / 指令 / HMUL2 / single warp issue cyc per warp instr | 2.0011 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| packed half math | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| packed half math | 成对半精度算术、逐 lane 舍入与修饰、TMEM 出口转换及融合尾声。 [CUDA 13.2, ncu 2026.1]，[13.2, 2026.1] |
| packed half math | sm_103a 用 13.0/13.2 验证，12.8/13.2 仅在 sm_90a 比 opcode，缺针对 sm_103a 的跨主版本对照。 [sm_103a, sm_90a, sm_53, sm_80]，[12, 13, 12.6, 12.8, 12.8, 13.0, 13.2, 12.8, 13.2] |
| packed half math | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

<a id="fma-rn-bf16x2"></a>

## 每条打包 BF16 FMA 有多少元素操作？

该 NCU pipe 计数按 32 个活跃 lane、每 lane 两个 BF16 元素折算。2.00 × 32 × 2 = 128 bf16-elem/cyc/SM。

| PTX 变体 / 探针记录的 SASS | 被计量的工作 | 实测（单位） |
| --- | --- | --- |
| `fma.rn.bf16x2` / `HFMA2` | 每线程一次指令处理两个 BF16 元素 | 2.00 warp-inst/cyc/SM，128 bf16-elem/cyc/SM |

<a id="hfma2"></a>

## HFMA2

这里是 GPU1 的 FP16×2 数据。 一个线程操作可以处理两个元素，与 FFMA 共跑时，要从对应 warp 子集的计时窗取数。

| 实际工作与原 phase | 原计数与分母 |
| --- | --- |
| `chain`，32 threads、1 个满 warp，8 条独立链、每链长度 1，12,288 轮 | 7.757 op/cyc/SM，15.514 elem/cyc/SM，4.1254 cyc/unit/warp |
| `sched`，相同 block、mask `0x1`、8 个独立累加器，warp 0 放在 scheduler 0，12,288 轮 | 同样为 7.757 op/cyc/SM、15.514 elem/cyc/SM。 两个 phase 各有原行，同值只展示各自实验目的，独立采样身份未证 |
| `coex`，512 threads，HFMA2 的 warp 4/8/12 都在 scheduler 0、mask `0x1110`，与 FFMA 的 warp 0 共跑，两侧各 8 累加器 | HFMA2 单跑 8.6274、共跑 12.3764 cyc/unit，后者约为前者 1.435 倍，共跑 7.757 op/cyc/SM，此格未报 elem/cyc/SM |

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=FP16x2-ALU(packed)，被测指令=HFMA2，格式=fp16x2(packed)，GPU=1。

固定条件：未给定计时起止，实测，HFMA2，共跑=exclusive，谓词=all-32-lane，阶段=chain。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| HFMA2 · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=mixed(chain_len=4) | 操作率 (op/cyc/SM) = 12.486；元素率 (elem/cyc/SM) = 24.972；单 warp 占用 (cyc/unit/warp) = 2.5629；回边均摊 (cyc/loop-instr) = 1.7829；结构上限比例 (%) = 9.8 | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 32；全块寄存器 (reg32) = 768；回边指令数 (条) = 46；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, HFMA2×36, MOV×7, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=mixed(chain_len=8) | 操作率 (op/cyc/SM) = 14.025；元素率 (elem/cyc/SM) = 28.05；单 warp 占用 (cyc/unit/warp) = 2.2817；回边均摊 (cyc/loop-instr) = 1.7594；结构上限比例 (%) = 11.0 | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 32；全块寄存器 (reg32) = 768；回边指令数 (条) = 83；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HFMA2×68, MOV×12, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=mixed(chain_len=8) | 操作率 (op/cyc/SM) = 13.126；元素率 (elem/cyc/SM) = 26.252；单 warp 占用 (cyc/unit/warp) = 2.4379；回边均摊 (cyc/loop-instr) = 1.9028；结构上限比例 (%) = 10.3 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 41；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, HFMA2×34, MOV×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=8) | 操作率 (op/cyc/SM) = 6.563；元素率 (elem/cyc/SM) = 13.127；单 warp 占用 (cyc/unit/warp) = 4.8755；回边均摊 (cyc/loop-instr) = 3.5458；结构上限比例 (%) = 5.1 | 每线程寄存器 (reg32/thread) = 23；每块线程数 (count) = 32；全块寄存器 (reg32) = 736；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, HFMA2×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=2) | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 11.5004；回边均摊 (cyc/loop-instr) = 4.6002；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, HFMA2×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=mixed(chain_len=4) | 操作率 (op/cyc/SM) = 4.923；元素率 (elem/cyc/SM) = 9.846；单 warp 占用 (cyc/unit/warp) = 6.5004；回边均摊 (cyc/loop-instr) = 3.7145；结构上限比例 (%) = 3.8 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, HFMA2×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 依赖链长度扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 5.12；元素率 (elem/cyc/SM) = 10.239；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 3.5717；结构上限比例 (%) = 4.0 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, HFMA2×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 依赖链长度扫描 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 20.479；元素率 (elem/cyc/SM) = 40.957；单 warp 占用 (cyc/unit/warp) = 6.2505；回边均摊 (cyc/loop-instr) = 3.5717；结构上限比例 (%) = 16.0 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 128；全块寄存器 (reg32) = 2560；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, HFMA2×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 谓词与分歧 · HFMA2 · 未给定计时起止，实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent，共跑=exclusive，谓词=branch-divergent 4-way，阶段=div | 操作率=3.543 op/cyc/SM，元素率=7.086 elem/cyc/SM，单 warp 占用=36.1255 cyc/unit/warp，回边均摊=4.3788 cyc/loop-instr，结构上限比例=2.8 %，有效 lane 操作率=3.543 useful lane-op/cyc/SM | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 128；全块寄存器 (reg32) = 3072；回边指令数 (条) = 66；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA×7, BSSY.RECONVERGENT×1, BSYNC.RECONVERGENT×1, HFMA2×38, IADD3×1, IMAD.MOV.U32×5, ISETP.GT.AND×1, ISETP.NE.U32.AND×3, MOV×9 |

固定条件：未给定计时起止，实测，HFMA2，共跑=exclusive，谓词=all-32-lane，阶段=ilp。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| HFMA2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 23.0004；回边均摊 (cyc/loop-instr) = 5.7501；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 5.12；元素率 (elem/cyc/SM) = 10.239；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 3.5717；结构上限比例 (%) = 4.0 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, HFMA2×4, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 11.5004；回边均摊 (cyc/loop-instr) = 4.6002；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, HFMA2×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 5.565；元素率 (elem/cyc/SM) = 11.13；单 warp 占用 (cyc/unit/warp) = 11.5004；回边均摊 (cyc/loop-instr) = 4.6002；结构上限比例 (%) = 4.3 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 5；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, HFMA2×2, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 7.757；元素率 (elem/cyc/SM) = 15.514；单 warp 占用 (cyc/unit/warp) = 4.1254；回边均摊 (cyc/loop-instr) = 2.2002；结构上限比例 (%) = 6.1 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 15；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, HFMA2×9, IMAD.MOV.U32×2, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 10.239；元素率 (elem/cyc/SM) = 20.479；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 3.5717；结构上限比例 (%) = 8.0 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 7；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, HFMA2×4, UIADD3×1, UISETP.NE.U32.AND×1 |

固定条件：未给定计时起止，实测，HFMA2，独立累加器=1，依赖=single-chain，共跑=exclusive，谓词=all-32-lane，阶段=sched。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| HFMA2 · warp 与调度器放置 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1] | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 23.0004；回边均摊 (cyc/loop-instr) = 5.7501；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · warp 与调度器放置 · 线程=160，掩码=0x11，活动 warp=[0, 4]，调度器=[0] | 操作率 (op/cyc/SM) = 2.783；元素率 (elem/cyc/SM) = 5.565；单 warp 占用 (cyc/unit/warp) = 23.0005；回边均摊 (cyc/loop-instr) = 5.7501；结构上限比例 (%) = 2.2 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 160；全块寄存器 (reg32) = 3200；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · warp 与调度器放置 · 线程=288，掩码=0x111，活动 warp=[0, 4, 8]，调度器=[0] | 操作率 (op/cyc/SM) = 3.877；元素率 (elem/cyc/SM) = 7.754；单 warp 占用 (cyc/unit/warp) = 24.7605；回边均摊 (cyc/loop-instr) = 6.1901；结构上限比例 (%) = 3.0 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 288；全块寄存器 (reg32) = 5760；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, HFMA2×1, UIADD3×1, UISETP.NE.U32.AND×1 |
| HFMA2 · 混合负载 · HFMA2 · 未给定计时起止，实测 · 线程=128，掩码=0xe，活动 warp=[1, 2, 3]，调度器=[1, 2, 3]，独立累加器=8，依赖=all-independent，共跑=with FFMA (A1s0_B3s123)，谓词=all-32-lane，阶段=coex | 操作率=23.269 op/cyc/SM，单 warp 占用=4.1256 cyc/unit/warp，结构上限比例=18.2 %，共跑 solo_cyc_per_unit=4.1256 cyc/unit，共跑 coex_cyc_per_unit=4.1256 cyc/unit，共跑 degradation_x=1.0 ratio，共跑 solo_op_per_cyc_sm=23.269 op/cyc/SM，共跑 coex_op_per_cyc_sm=23.269 op/cyc/SM，共跑 window_overlap=1.0 ratio，共跑 summed_vs_best_solo=1.4782758176114144 ratio | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 128；全块寄存器 (reg32) = 3584 |

共同值：启动资源/spill_bytes = 0 B。

<a id="packed-half-math-variants"></a>

## packed half math · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `fma.rn.relu.f16x2` | HFMA2.RELU | speedup=1.14 x [x] |
| `min.f16x2` | HMNMX2 | latency=2 cyc [cyc] |
| `mul.f16x2` | HMUL2 | latency=4 cyc [cyc] |
| `sub.f16x2` | HADD2 | latency=4 cyc [cyc] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `fma.rn.relu.f16x2` · `HFMA2.RELU` | 实测 speedup 1.14 x | clock64 · 独立试验 · microbench · 纯计算探针里融合 ReLU 和 SAT 分别加速 1.14、2.10 倍 |
| `min.f16x2` · `HMNMX2` | 实测 latency 2 cyc | clock64 · 独立试验 · clock64 dependency-chain · packed 乘加、乘、加约 4 cyc/op，HMNMX2 约 2 |
| `mul.f16x2` · `HMUL2` | 实测 latency 4 cyc | clock64 · 独立试验 · clock64 dependency-chain · packed 乘加、乘、加约 4 cyc/op，HMNMX2 约 2 |
| `sub.f16x2` · `HADD2` | 实测 latency 4 cyc | clock64 · 独立试验 · cuobjdump-SASS · 减法走 HADD2 并对源取负，BF16 使用 BF16_V2 · clock64 dependency-chain · packed 乘加、乘、加约 4 cyc/op，HMNMX2 约 2 |

<a id="packed-half-math"></a>

## 半精度打包运算：按拼法选择计量窗口

半精度打包操作需区分每条指令和每个元素。 看完整 SASS 和打包的 lane，再决定哪些独立链能填满管线。

<a id="packed-half-math-machine-code"></a>

## packed half math · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 成对乘法用 HMUL2，BF16 加 BF16_V2 类型 | SASS 静态检查，cuobjdump-SASS |
| 成对乘加用 HFMA2，简单加法也可被折成乘一再加 | SASS 静态检查，cuobjdump-SASS |
| 减法走 HADD2 并对源取负，BF16 使用 BF16_V2 | SASS 静态检查，cuobjdump-SASS |
| 半精度极值用 HMNMX2，谓词选 min/max，NaN 传播有专用修饰 | SASS 静态检查，cuobjdump-SASS |
| neg/abs 由 HADD2 的源操作数修饰实现 | SASS 静态检查，cuobjdump-SASS |
| set 给浮点 1/0 或按半字给全一/零的掩码，取决于输出类型 | SASS 静态检查，cuobjdump-SASS |
| HSETP2 一次产生低半和高半的两个谓词 | SASS 静态检查，cuobjdump-SASS |
| 两个 FP32 压成半精度对分别用 F2FP 的 F16/BF16 PACK_AB | SASS 静态检查，cuobjdump-SASS |
| 两种半精度的 ReLU 修饰在所试算术中仅适用于 FMA | 编译可接受性，ptxas-legality |
| 所试 add/mul/sub/fma 的 SAT、FTZ 适用于 F16x2，BF16x2 被拒 | 编译可接受性，ptxas-legality |
| SAT、ReLU 可编码在同一条半精度 SASS 中 | SASS 静态检查，cuobjdump-SASS |
| 标量半精度 FMA 也使用双宽 HFMA2，只占一 lane | SASS 静态检查，cuobjdump-SASS + microbench · [one lane] |
| 双输入窄化第一源置高半、第二源置低半，1/2 输入得到低 2 高 1 | SASS 静态检查，probe + SASS |
| BF16 尾声可用 BF16 PACK_AB、HFMA2.BF16_V2.RELU 和存储，结果位级吻合 | SASS 静态检查、随机输入/种子，random + SASS |
| 融合 ReLU 每元素从两条降一条，饱和从三条降一条 | SASS 静态检查，construction/SASS |
| 立即数 1.0 在 F16/BF16 的编码各为 0x3c00/0x3f80 | SASS 静态检查，SASS/encoding |
| sm_103a 上 ptxas 13.0/13.2 代码一致，sm_90a 上 12.8/13.2 操作码集合一致 | SASS 静态检查，cuobjdump-SASS cross-version |

<a id="packed-half-math-operands-and-participants"></a>

## packed half math · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| SAT 钳至 [0,1]，正无穷给 1，NaN 给 0 | probe |
| ReLU 将负值清零，正无穷与 NaN 均保留 | probe (opposite NaN handling vs .sat) |
| FTZ 会清零次正规输入和结果，包括乘法的 2^-18 样例 | probe |
| 默认 min/max 遇一个 NaN 取另一数，NaN 修饰改为传播 | probe |
| 十万随机对的受支持 FMA、乘、加、减等形态逐 lane 对齐参考，所测 ptxas 对 F16x2 的 SAT 形式接受，对 BF16x2 的 add/mul/sub/fma SAT 形式拒绝，后者未进入数值比对。[编译检查](#packed-half-math-machine-code) | 随机输入/种子、逐元素/位对照，random bit-exact vs double-intermediate + __double2half/bfloat16 RNE · [N=100000] |
| FMA 单次舍入与先乘后加的两次舍入比较，F16x2 有 49354/100000 个随机样本结果不同，BF16x2 为 48772/100000。原样本分布下分别为 49.354% 和 48.772%，不推到任意输入 | 随机输入/种子，random |
| 每对元素的 affine+ReLU 尾声只需转换、HFMA2.RELU、存储，40 万元素一致 | 随机输入/种子、逐元素/位对照，random bit-exact · [N=4] |
| 逐列打包和逐 token 广播两种 scale 均通过位级验证 | 随机输入/种子，random |
| 成对 residual 加法及接在 affine+ReLU 后的组合均逐位正确 | 随机输入/种子，random |
| SwiGLU 在 FP32 近似 EX2 算 SiLU，最后以成对乘法合并，超越函数最大相对误差 9.4e-4 | 随机输入/种子，random vs double |
| TMEM 的连续列落入连续寄存器，相邻累加列打包、融合 ReLU、写出，三种种子均正确 | real-hardware tcgen05 (d1) |
| 成对 FP16 再窄化到 E4M3/E5M2 的结果与 CUDA FP8 类型逐位相符，40 万元素 | 随机输入/种子、逐元素/位对照，random bit-exact (d2) · [N=4] |
| 近似 tanh GELU 相对精确 erf 版本的最大绝对误差 1.4e-3 | 随机输入/种子，random vs double (d3) |
| 真实尾声 NCU DRAM 66%、计算 39%，瓶颈落在访存 | NCU 计数器，ncu-SOL |
| 纯计算探针里融合 ReLU 和 SAT 分别加速 1.14、2.10 倍 | microbench |
| 十万随机对含 84816 个真钳位 lane，交换高低参考在四种运算均触发大量错误 | 随机输入/种子、负对照，random + neg-control · [N=1] |
| 逐列 scale 正常时零错，向后错一列则 131072 项全错 | 随机输入/种子、负对照，random + neg-control |
| 把打包高低颠倒会静默出错，5000 对随机输入全错 | 随机输入/种子、负对照，random neg-control |
| F16 超过 65504 可溢出无穷，SAT 将无穷/NaN 变 1/0，ReLU 保留 | probe |
| 同一寄存器位型随指令类型解释，BF16 的 3.5 用 F16 解释得 2.1875 | probe |

<a id="packed-half-math-invalid-inputs"></a>

## packed half math · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 依赖限制自动打包时，显式双宽/标量为 36931/18833 GElem/s | clock64 计时，clock64/throughput dependency-chain microbench · 显式依赖链 |

<a id="packed-half-math-issue-rate"></a>

## packed half math · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 独立标量存在足够 ILP 时 ptxas 会自动打包，元素吞吐可与显式向量持平 | SASS 静态检查，microbench + SASS |
| F16x2 与 BF16x2 元素吞吐比 1.00，整卡约 37 TElem/s，乘加约 75 TFLOP/s | NCU 计数器，ncu/microbench (ILP=8 & 16 agree) · [ILP=8] |
| packed 乘加、乘、加约 4 cyc/op，HMNMX2 约 2 | clock64 计时，clock64 dependency-chain |

<a id="bfadd2"></a>

## BFADD2

BFADD2 是实测试名，此例的具体 SASS 为 HADD2.BF16_V2。 该工况的静态回边为 35 条，其中包括 `HADD2.BF16_V2 ×32`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=FP16x2-ALU(packed)，被测指令=BFADD2，格式=bf16x2(packed)，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| BFADD2 · 汇总工况 · BFADD2 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 59.335；元素率 (elem/cyc/SM) = 118.671；单 warp 占用 (cyc/unit/warp) = 2.1572；回边均摊 (cyc/loop-instr) = 2.0606；结构上限比例 (%) = 46.4 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 128；全块寄存器 (reg32) = 9472；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HADD2.BF16_V2×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| BFADD2 · 汇总工况 · BFADD2 · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 7.585；元素率 (elem/cyc/SM) = 15.169；单 warp 占用 (cyc/unit/warp) = 4.2191；回边均摊 (cyc/loop-instr) = 3.8575；结构上限比例 (%) = 5.9；返回延迟=3.976 cyc，依赖链斜率=3.9761 cyc/op，循环截距=7.618 cyc，拟合 R²=0.99993 R²，依赖长度4→24.01 cyc/iter，依赖长度8→39.0104 cyc/iter，依赖长度16→71.0096 cyc/iter，依赖长度32→135.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, HADD2.BF16_V2×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| BFADD2 · 汇总工况 · BFADD2 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 63.246；元素率 (elem/cyc/SM) = 126.492；单 warp 占用 (cyc/unit/warp) = 16.1907；回边均摊 (cyc/loop-instr) = 11.7751；结构上限比例 (%) = 49.4 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, HADD2.BF16_V2×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| BFADD2 · 汇总工况 · BFADD2 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.834；元素率 (elem/cyc/SM) = 29.668；单 warp 占用 (cyc/unit/warp) = 2.0011；回边均摊 (cyc/loop-instr) = 2.0606；结构上限比例 (%) = 11.6；拟合 R²=1.0 R²，独立链斜率=2.0011 cyc/warp-instr，拟合截距=9.993 cyc，独立累加器8→26.0032 cyc/iter，独立累加器16→42.0064 cyc/iter，独立累加器32→74.032 cyc/iter，独立累加器64→138.0608 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HADD2.BF16_V2×64, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="bfadd2-missing-fields"></a>

## bfadd2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| BFADD2 | coexist_degradation、latency_cyc 为 null | 3 |
| BFADD2 | coexist_degradation 为 null | 1 |

<a id="bffma2"></a>

## BFFMA2

BFFMA2 是实测试名，此例确认 HFMA2.BF16_V2，同时出现另一条 HFMA2。 该工况的静态回边为 15 条，其中包括 `HFMA2 ×1, HFMA2.BF16_V2 ×8, IMAD.MOV.U32 ×2, MOV ×1`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| BFFMA2 · 汇总工况 · BFFMA2 · 未给定计时起止，实测 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，执行单元=FP16x2-ALU(packed)，被测指令=BFFMA2，格式=bf16x2(packed)，独立累加器=8，依赖=all-independent，共跑=exclusive，谓词=all-32-lane，GPU=1 | 操作率=44.518 op/cyc/SM，元素率=89.036 elem/cyc/SM，单 warp 占用=23.0018 cyc/unit/warp，回边均摊=12.2676 cyc/loop-instr，结构上限比例=34.8 % | 每线程寄存器=22 reg32/thread，启动资源/spill_bytes=0 B，每块线程数=1024 count，全块寄存器=22528 reg32；回边指令数 (条) = 15；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, HFMA2×1, HFMA2.BF16_V2×8, IMAD.MOV.U32×2, MOV×1, UIADD3×1, UISETP.NE.U32.AND×1 |

<a id="bffma2-missing-fields"></a>

## bffma2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| BFFMA2 | coexist_degradation、latency_cyc 为 null | 1 |

<a id="hadd2"></a>

## HADD2

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=FP16x2-ALU(packed)，被测指令=HADD2，格式=fp16x2(packed)，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| HADD2 · 汇总工况 · HADD2 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.834；元素率 (elem/cyc/SM) = 29.668；单 warp 占用 (cyc/unit/warp) = 2.0011；回边均摊 (cyc/loop-instr) = 2.0606；结构上限比例 (%) = 11.6；独立链斜率=2.0011 cyc/warp-instr，拟合截距=9.993 cyc，拟合 R²=1.0 R²，独立累加器8→26.0032 cyc/iter，独立累加器16→42.0064 cyc/iter，独立累加器32→74.032 cyc/iter，独立累加器64→138.0608 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HADD2×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| HADD2 · 汇总工况 · HADD2 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 59.335；元素率 (elem/cyc/SM) = 118.671；单 warp 占用 (cyc/unit/warp) = 2.1572；回边均摊 (cyc/loop-instr) = 2.0606；结构上限比例 (%) = 46.4 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 128；全块寄存器 (reg32) = 9472；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, HADD2×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| HADD2 · 汇总工况 · HADD2 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 63.246；元素率 (elem/cyc/SM) = 126.493；单 warp 占用 (cyc/unit/warp) = 16.1907；回边均摊 (cyc/loop-instr) = 11.7751；结构上限比例 (%) = 49.4 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, HADD2×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| HADD2 · 汇总工况 · HADD2 · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 7.585；元素率 (elem/cyc/SM) = 15.169；单 warp 占用 (cyc/unit/warp) = 4.2191；回边均摊 (cyc/loop-instr) = 3.8575；结构上限比例 (%) = 5.9；拟合 R²=0.99993 R²，返回延迟=3.976 cyc，依赖链斜率=3.9761 cyc/op，循环截距=7.618 cyc，依赖长度4→24.01 cyc/iter，依赖长度8→39.0104 cyc/iter，依赖长度16→71.0096 cyc/iter，依赖长度32→135.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, HADD2×32, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="hadd2-missing-fields"></a>

## hadd2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| HADD2 | coexist_degradation、latency_cyc 为 null | 3 |
| HADD2 | coexist_degradation 为 null | 1 |

<a id="hfma2-missing-fields"></a>

## hfma2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| HFMA2 | coexist_degradation、latency_cyc 为 null | 17 |
| HFMA2 | coexist_degradation、latency_cyc、serialization_factor_vs_div1 为 null | 1 |
| HFMA2 | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、sass/confirmed、共存/neutral_control_x、共存/over_control_x 为 null | 1 |

[半 warp HFMA2 的 packed 元素和有效 lane 率](E20007-fp32-alu-dependencies-and-issue-rate.md#predicated-lane-rate)

[ILP64 的 HFMA2 启动拒绝](../scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#rejected-register-blocks)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [超越函数与激活序列](E20013-special-function-and-activation-throughput.md#activation-math-variants)
