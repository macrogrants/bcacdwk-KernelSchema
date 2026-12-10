# E20050 依赖、发射、差分与负对照

后一步要读前一步结果时，以依赖长度对 clock64 总周期拟合斜率；可独立发起时用多累加器并给 warp、SM 或 SMSP 分母。单指令差分还应固定伴随指令，失败 launch、折叠回边与空吞吐各自留空。

**同一个操作在 clock64 链、多个独立操作和整核中各能回答什么？**

四种问题使用不同的读数。单指令选依赖 latency、独立 throughput、SASS 与正确性；Tensor Core 选精度、CTA group、操作数来源和 MAC/SM/cycle；数据移动按层级、有效或物理字节、工作集和并发计带宽；屏障、选举和异步资源按发起、到达、完成与可见性计时。

<a id="warp-shuffle-example"></a>

## 在同一张卡上比较一条依赖链和多条独立链

在导出的 Wiki 根运行以下命令。将 `sm_80` 换成当前 GPU 和 Toolkit 支持的目标。CUDA 程序只使用标准 SDK，实测需要可见的兼容设备。[自写 SHFL 发射实验](../../../../examples/instructions/warp_issue.cu) · [预期输出、编译与反汇编](../../../../examples/instructions/README.md)

```bash
cd examples/instructions
nvcc -O3 -std=c++17 -arch=sm_80 -lineinfo warp_issue.cu -o warp_issue
./warp_issue
```

三个工况都只启动一 CTA，各 warp 均有 32 个活跃 lane。给定每 warp 的 SHFL 总数 N，`warps × N` 是全部目标 warp 指令数。输出将其除以运行该 CTA 的 SM 上 thread 0 从开始到全 CTA 核验结束所经历的周期。计时还含循环控制、同步与终点检查。程序用 N=4100 和 8196 各取五次中位，第一轮另作热身。

| warp 数 × 每 warp 链数 | 各 lane 的依赖与用途 |
| --- | --- |
| 1 × 1 | 每次 SHFL 消费同一寄存器的上次结果。用两个总周期中位数的差除以 4096，可估这条循环中每多做一个依赖步骤的周期。 |
| 8 × 1 | 各 warp 内仍串行，但调度器多了其他就绪 warp。分子为 8N 条 warp 指令，适合与上一行比较 warp 并发的贡献。 |
| 8 × 4 | 每 warp 的 N 条指令分四个寄存器轮用。与上行同为 8N 条目标指令，端点仍须全部正确。每回边包含的 SHFL 由一条变四条，控制指令占比随之改变。 |

对多 warp 行也可取 `8 × (8196 − 4100) / (T8196 − T4100)` 来估这一 CTA 的持续 warp-inst/clk，前提是两组时间随工作量稳定增长。该结果限于单 CTA 和该片段的 ILP。B300 的 **31 cyc/归约** 与 **1.70–1.71 warp-inst/clk/SM** 各有真实测窗和 CREDUX 操作数。[B300 归约链、r4 和最慢 CTA 分母](../arithmetic/E20001-warp-reduction-latency-and-throughput.md#credux-max-f32)

<a id="rate-denominators"></a>

## 速率汇总与按下标读曲线

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `rates.bandwidth.l2.working_set_curve.curve.items` | 0→24.0，1→29.4，2→24.6，3→18.7，4→6.9 | 单位 TB/s · 未确定 |
| `rates.bandwidth.tmem.throughput_curve.curve.items` | 0→33.3，1→66.6，2→112.7，3→209.7 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |

条件与窗口：按 SASS 或操作数精度从原探针投影 lane/元素率，用单位判断粒度。

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| lane rate / cvt / per opcode[0] / speedup vs scalar | 2.57 实测 / 按 opcode 的来源速率、倍率或时延 |
| lane rate / fp32 / aggregate | 87 op/cyc/SM 实测 / aggregate |
| lane rate / fp32 / per opcode[0] / rate | 128 fp32-elem/cyc/SM 实测 / 按 opcode 的来源速率、倍率或时延 |
| lane rate / fp32 / per opcode[1] / rate | 128 fp16-elem/cyc/SM 实测 / 按 opcode 的来源速率、倍率或时延 |
| lane rate / fp32 / per opcode[2] / rate | 128 bf16-elem/cyc/SM 实测 / 按 opcode 的来源速率、倍率或时延 |
| lane rate / fp64 / aggregate | 1.68 op/cyc/SM 实测 / aggregate |
| lane rate / int / aggregate | 63 op/cyc/SM 实测 / aggregate |
| lane rate / int / per opcode[0] / latency cyc | 4.44 实测 / 按 opcode 的来源速率、倍率或时延 |
| lane rate / int / per opcode[1] / latency cyc | 13 实测 / 按 opcode 的来源速率、倍率或时延 |
| lane rate / lsu / aggregate | 45 req/cyc/SM 实测 / aggregate |
| lane rate / sfu / aggregate | 16 op/cyc/SM 实测 / aggregate |
| lane rate / sfu / per opcode[0] / rate | 32 thread-op/cyc/SM 实测 / 按 opcode 的来源速率、倍率或时延 |
| lane rate / sfu / per opcode[1] / rate | 16 thread-op/cyc/SM 实测 / 按 opcode 的来源速率、倍率或时延 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 速率 / compute / fp32 / ilp sensitive | True 实测 | — |
| 速率 / compute / fp32 / peak fma per cyc sm | 115.4 FMA/cyc/SM 实测 | 8 个 warp × 64 个独立累加器，结构上限 128 FMA/cyc/SM；另一独立测窗用 4 个 warp × 32 个累加器，得 113.6 FMA/cyc/SM |
| 速率 / compute / fp32 / sustained fma per cyc sm | 87.0 FMA/cyc/SM 据规格推导 | — |
| 速率 / compute / mma sync f16 / peak mac per cyc sm | 1015.6 MAC/cyc/SM 实测 | workload=[warp 即饱和] |
| 速率 / datasheet reference / 数列 / fp4 real ceiling | 9150.0 TFLOPS 据规格推导 | — |
| 速率 / datasheet reference / 数列 / peak tflops bf16 | 3375.0 TFLOPS vendor-spec | — |
| 速率 / datasheet reference / 数列 / peak tflops fp32 | 76.0 TFLOPS derived | — |
| 速率 / datasheet reference / 数列 / peak tflops fp4 | 13500.0 TFLOPS vendor-spec | — |
| 速率 / datasheet reference / 数列 / peak tflops fp8 | 6750.0 TFLOPS vendor-spec | — |
| 速率 / latency / sass opclass cyc / 数列 / control | 4.0 未确定 / control | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| 速率 / latency / sass opclass cyc / 数列 / fp | 8.0 未确定 / fp | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| 速率 / latency / sass opclass cyc / 数列 / int | 6.0 未确定 / int | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| 速率 / latency / sass opclass cyc / 数列 / mem global | 400.0 未确定 / mem_global | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| 速率 / latency / sass opclass cyc / 数列 / mem shared | 30.0 未确定 / mem_shared | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| 速率 / latency / sass opclass cyc / 数列 / misc | 6.0 未确定 / misc | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| 速率 / latency / sass opclass cyc / 数列 / sync | 50.0 未确定 / sync | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| 速率 / latency / sass opclass cyc / 数列 / tensor | 512.0 未确定 / tensor | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| 速率 / misc rulings / cluster barrier cyc | 356.46 cyc 实测 | — |
| 速率 / misc rulings / cp async st12 refuted | 6182.0 GB/s 实测 | — |

<a id="dependency-and-issue"></a>

## 等待结果与连续发射

同一个 warp 的下一次 MMA 若读取上一次写的累加器，该实验的 m16n8k16 F16 探针给 **39.9 cyc/op**。 把工作拆成八份独立累加后，均摊降到 **9.6 cyc/op**。 估串行工作时读前一列，估流水循环还应核对独立累加器数量和循环末等待。 板卡标识以各探针所报 B300 为限，运行 cubin 或后端版本未随所有行返回。

选择 dtype 时也应核对原代码走到了哪条路径。 例 89 的 group 1/2 与 BLOCK16 等形态可在同一静态模块逐函数检查，不同函数命中的 opcode 不给历史 launch 增加动态计数。

独立 FFMA 的线程数、活动 warp 和回边指令数可在同一工况核对。 若关注一条 SASS 的后继何时能读结果，CycleScope 的三列分别给发射、结果可用和完成的模型周期。

### 单链依赖、独立发射与模型标定各自如何读？

- **依赖链与减法估计**：单 warp 的 U 依赖链斜率（W3）包括纯单指令链、双指令复合链减伙伴开销、单发扣 stall 与 64-bit 地址链。例如两张卡的 MUFU.RCP/SIN + FADD/FMUL 复合链为 24 cyc/step，扣除 6 cyc 消费者后推得 18 cyc/step（属来源推导）；ISETP+SEL 扣 SEL 得 4 cycles；DFMA 两卡依赖链为 64/64 cycles（与 GPU1 因 138 regs/thread 启动受限的失败 launch 独立）；13 个 TMEM shape 则按 `TCGEN ld + wait + consume` 各自测量。实际观测、减法估计、对照异常与模型值必须分开读。
- **独立发射与混合链**：独立发射窗口（`wps4`）按每 SMSP 4 warps × 8 条独立链、K=16/32/64 测量；此批校准汇总了 48 项 result、6 项 issue、10 组配对组合与 2 条 W4 half/HFMA2 混合链（测 HADD2/HMUL2 时因编译器混入 HFMA2，不能当作纯单指令速率）。在 FFMA2 变化操作数对照中，1/2/3 对变化输入分别为 2.01 / 2.26 / 3.03 cycles/op，同框架标量 FFMA 对照报 1.49（相对已装入模型值 1.007），故归为 contested、未直接替换模型。不同寄存器操作数会改变分母，多 opcode 的 SASS gate 与模型 resource 编号也不可当作独立单指令实测。
- **模型字段状态与缺测保留**：CycleScope 发布模型按 guard、轴与作者状态（如 static、regression、held control、experimental）分别解释：tensor pipe 的 beat 与 completion 残差仅在其规定基线和 SASS offset 扣除法内成立，模型指针本身不独自证明每个点都实测过。17 个缺测命名项须按原样保留 null、曲线或带定义的具名替代工况，不补造精确单值。

FADD、IADD3 等 `wps4` 窗口每 SMSP 用 4 个 warp，每 warp 8 条独立链，K 取 16、32、64。单一 opcode 的间隔不能单独确定不同 opcode 是否共享执行资源。另测 HADD2、HMUL2 时，约半数目标操作编成 HFMA2，混合链分别为 1.9570、1.9733 cyc/warp-inst/SMSP。[两条混合链的 SASS 条件与结果](E20110-sass-dependency-and-issue-calibration.md#issue-and-result)

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| F2FP 2.001325334821429 cycles / warp instruction per SMSP | thr.F2FP.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| FADD 1.0030691964285716 cycles / warp instruction per SMSP | thr.FADD.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| FADD2 1.985909598214286 cycles / warp instruction per SMSP | thr.FADD2.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| FFMA 1.0068359375 cycles / warp instruction per SMSP | thr.FFMA.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| FFMA2 1.9869559151785716 cycles / warp instruction per SMSP | thr.FFMA2.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 这里是独立发射窗。同表另测 1、2、3 对变化输入，分别为 2.01、2.26、3.03 cycles/op，标量 FFMA 对照为 1.49，对应先前窗口约 1.007。 |
| FMNMX 2.001569475446429 cycles / warp instruction per SMSP | thr.FMNMX.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| FMUL 1.0089285714285716 cycles / warp instruction per SMSP | thr.FMUL.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| FMUL2 1.9869559151785716 cycles / warp instruction per SMSP | thr.FMUL2.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| HFMA2 1.9732840401785716 cycles / warp instruction per SMSP | thr.HFMA2.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| I2FP 1.9933035714285718 cycles / warp instruction per SMSP | thr.I2FP.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| IADD3 1.9972098214285716 cycles / warp instruction per SMSP | thr.IADD3.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| IMAD 1.9974888392857146 cycles / warp instruction per SMSP | thr.IMAD.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| LOP3 1.9994419642857144 cycles / warp instruction per SMSP | thr.LOP3.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| PRMT 1.9994419642857144 cycles / warp instruction per SMSP | thr.PRMT.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| SHF 1.9994419642857144 cycles / warp instruction per SMSP | thr.SHF.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| VIMNMX 1.9972098214285716 cycles / warp instruction per SMSP | thr.VIMNMX.wps4: 4 warps/SMSP × 8 independent chains, K 16/32/64 按所列 opcode 统计独立发射间隔 |
| empty group1 commit minus arrive baseline -4.70 cycles difference | offset-corrected spin waiter，GPU values -5.17 / -4.24，n not reported compatible with zero within ~2 SE，installed lower bound 1 cycle belongs to model |
| empty 2CTA multicast commit minus arrive baseline 21.5 cycles difference | leader spin waiter，GPU values 18.72 / 24.28，n not reported empty commit, no queued MMA，no throughput or payload round trip |
| estimated peer minus leader wake 29.93 cycles | peer sends flag to leader shared memory，subtract half 实测 flag RTT，n=1024/card, 30.04 / 29.82 symmetric path assumed，experimental |
| phase completion to waiter release 87.78 cycles | 等待者已阻塞在 try_wait；加入计时抖动，分别由 arrive 或 complete_tx 完成本 phase，合并两类样本。从发信端时间戳 t_s 到等待者解锁后的 t_w，按 E[t_w−t_s]−o_s−o_w−r_sync 扣除两侧计时开销和同步校准项。两张 B300 各 2,048 样本，各为 88.36、87.24 cycles；87.78 是 phase 完成到等待者释放的估计。 |
| FFMA2 distinct changing input pairs 1 2.01 cycles/operation in SMSP throughput probe | ffma2_operands r1c1/r2b1，compare all three in one harness contested, not installed: scalar FFMA control 1.49 vs installed 1.007 |
| FFMA2 distinct changing input pairs 2 2.26 cycles/operation in SMSP throughput probe | ffma2_operands r1c1/r2b1，compare all three in one harness contested, not installed: scalar FFMA control 1.49 vs installed 1.007 |
| FFMA2 distinct changing input pairs 3 3.03 cycles/operation in SMSP throughput probe | ffma2_operands r1c1/r2b1，compare all three in one harness contested, not installed: scalar FFMA control 1.49 vs installed 1.007 |
| MUFU.RCP/SIN paired slope 24 cyc/step | two GPUs, RCP/SIN + FADD/FMUL，author decomposes slope with consumer 6 cycles, isolated 18 inferred，pure RSQ/LG2/SQRT/TANH dependent chain slope 18 / 作者来源记录，该次原始样本未发布 |
| UTCATOMSWS.2CTA alloc residual 114 cycles | two SXM6 AC, driver 580.159.03, nvcc 13.2.78，1024/GPU，c128, median minus empty and wrapper-stall corrections，experimental，does not test subsequent alloc or dealloc ownership / 作者来源记录，该次原始样本未发布 |

[E20035 fence · 助记符、SASS 与时间窗](../scheduling/E20035-memory-fence-scope-and-proxy-visibility.md#fence-variants)

<a id="dependent-and-bulk-windows"></a>

## 附表 · TMA 的发起与完成

CycleScope 的 4 KiB **linear** 热 L2 探针进一步区分了发起斜率与本地完成。 单目的以 U≥1 扫量拟合服务间隔 **68.93 cyc/op**，校正计时开销后，用单发相对空发得到的完成差为 **422.65 cycles**，作者标 experimental。 多播 dc=2/4 的服务间隔 **67.02 cyc/op**（experimental），完成差 **419.83 cycles** 只等 rank 0 自己的 barrier。 其他 CTA 的确认另记。 若问题在最后一个 peer 何时可读，需其对应时间戳。 若问题在节省多少 HBM 流量，还要同一运行的实际 DRAM 字节。

Moral 的单播 TMA 固定 4 stages、每 SM 在途 65,536 B。每批 30 个整核 CUDA event 样本按有效 GB/s 取中位，三批分别为 6,953.327489、6,965.338509、6,964.392601 GB/s，三者均值为 6,961.019533 GB/s。[其余 stage、在途量与实际时间](../memory/E20004-ldgsts-and-tma-pipeline-bandwidth.md#ldgsts-tma)

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| torch.copy_ read-only numerator | requested input bytes / elapsed_us × 1e-3 GB/s | 未附本次卡型（库或项目条件），默认 BF16、20 次预热、100 次同流 copy_，CUDA event 区间求每次时间，输出只计读。 奇数请求用 num_bytes//2 分配，分子仍用请求 bytes。 |
| memcpy read+write numerator | 2 × xnumel × element_size / (time_ms / 1000) / 1e12 TB/s | 未附本次卡型（库或项目条件），do_bench 包围同一 memcpy kernel，读写字节两侧相加。 同一数据规模作基线，须留卡与运行输出。 |

<a id="independent-controls"></a>

## 独立对照与探针覆盖边界

**给定实例的参数，实测、规格推导与未知按值标示**

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| 探针覆盖边界 | 第二阶段规格与后来 U/G/A/T 的实测同页，按章区分计划、完成与历史日志。 |
| 探针覆盖边界 | 提出计算单元、调度、grid 与热稳态测量的动机。 |
| 探针覆盖边界 | U 的目标是按指令与依赖/独立链刻画每 SM 供给。 |
| 探针覆盖边界 | U1–U8 限定单元、指令、格式、ILP、warp/scheduler 位置、依赖形态、共存及谓词。 |
| 探针覆盖边界 | 独立吞吐、依赖延迟、发射间隔、共存退化与寄存器闸门分别记。 |
| 探针覆盖边界 | 以 ILP、warp 放置和条件执行的重要变化点选取工况。 |
| 探针覆盖边界 | S 族探究 scheduler 位置和受害 warp 窗口。 |
| 探针覆盖边界 | issuer/victim 以及是否共享 scheduler 是共存实验坐标。 |
| 探针覆盖边界 | 对早期重叠不足的测量，记录 contained 和下界。 |
| 探针覆盖边界 | 需保留反汇编、重复数和覆盖窗口的证明。 |

<a id="dependency-shape-rates"></a>

## 依赖形态曲线（未列物理轴）

单位、来源与测量轴：未注明单位，下标为返回顺序，物理轴未列 · 未确定。

| 曲线 | 返回下标 → 原值 |
| --- | --- |
| `dependency_shape.FFMA` | 0→1.391，10→21.326，11→25.59，12→5.565，13→11.13，14→21.331 |
| `dependency_shape.HFMA2` | 0→1.391，10→12.486，11→14.025，12→5.565，13→11.13，14→19.691 |
| `dependency_shape.IMAD` | 0→1.391，10→13.126，11→14.42，12→5.565，13→11.13，14→21.332 |
| `dependency_shape.MUFU_RCP` | 0→1.391，1→3.555，2→3.764，3→5.565，4→14.221，5→15.058 |

<a id="invalid-measurements"></a>

## 无效测量与启动受限负对照

| 失败原因、输入与证据边界 |
| --- |
| 编译器折叠后回边中的被测指令数不符，此结构的读数作废，负对照 |
| 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量，[1024 threads]，负对照 |
| 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量，[928 threads]，负对照 |
| 来源以每线程寄存器乘线程数判为启动受限，故无有效性能测量，[512 threads]，负对照 |

[同一目标 warp 单位的有效 lane 计量](../arithmetic/E20007-fp32-alu-dependencies-and-issue-rate.md#predicated-lane-rate)

## 相关实验与规格

[warp 归约、shuffle 与投票](../arithmetic/E20001-warp-reduction-latency-and-throughput.md) · [TCGEN05 MMA 的发射、完成和供数](../tensor/E20003-tcgen05-mma-issue-and-completion.md) · [LDGSTS 与 TMA 流水的有效带宽](../memory/E20004-ldgsts-and-tma-pipeline-bandwidth.md) · [mbarrier 到达、事务与 parity](../scheduling/E20036-mbarrier-arrival-transaction-and-parity.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [内存栅栏、作用域与代理可见性](../scheduling/E20035-memory-fence-scope-and-proxy-visibility.md#fence-variants) · [指针链与工作集延迟](../memory/E20002-pointer-chase-latency-by-working-set.md#pointer-chase) · [例 89 的 SFA、SFB 地址与容量](../../../../programming/cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout)
