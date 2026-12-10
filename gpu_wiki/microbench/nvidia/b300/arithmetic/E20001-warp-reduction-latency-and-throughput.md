# E20001 warp 归约、shuffle 与投票

单 warp 的 redux.sync.max.f32 依赖链测得 31 cyc；QuACK 的 B300/SM103a 独立归约在 grid.x=可见 SM 数、256 threads/CTA 下得到 1.70–1.71 warp-inst/clk/SM。前者可估计下一步等待结果的时间，后者可估计有足够独立工作的持续发射率。

**CREDUX 的依赖延迟和多条独立归约的发射率分别是多少？**

静态检查。在 PTX 9.1 中编译 sm_103a 的 redux.sync.max.f32，检查同一函数是否生成 CREDUX.MAX.F32。下面的独立 PTX 输入与汇编命令只检查编码，时间取自各自的测量窗口。

<a id="conditions"></a>

## 配对测量如何布置 CTA、计算分子和时间

QuACK 在 B300 上查询设备 SM 数作为 grid.x，每块 256 线程。每次启动先设 prefer-shared 与最大 shared carveout 偏好。带 shared 的核申请 `min(块的 opt-in 上限或默认回退, 每 SM shared 上限)` 字节，纯归约申请 0。访问区为 16 步 × 256 线程 × 16 B = 65,536 B，程序再预留 128 B 作起址对齐检查。该核的 occupancy API 返回每 SM **最多**可驻留的 CTA 数。采集没有记逐 CTA 的 SM 坐标。

一次热身后独立启动计时。线程 0 记从热循环开始到末端 CTA 同步后的 `clock64` 差值，跨 CTA 取最大值。16 B/lane 的连续访问每 warp 共 512 B，分成四个对齐的 128 B 事务。每块 shared 读或写的分子为 50,000 × 16 × 256 × 16 = **3,276,800,000 B**。r4 每步四条满 warp 归约，八个 warp 的分子为 **25,600,000 warp-inst**，每条 128 个寄存器输入字节。

按作者单跑近似值，读、写、归约各需 3,276,800,000/128 = 25.60 M、3,276,800,000/112 ≈ 29.26 M、25,600,000/1.71 ≈ 14.97 M 周期。混跑读+r4 与写+r4 分别用自己的两个单跑时间计算分母。实测周期除以两者的最大值为 1.03、1.00，除以两者之和为 0.65、0.66。31 cyc 的依赖链由另一个实验得到。[B300 五个配对工况的 CUDA 小例、编译及输出](../../../../examples/instructions/README.md#credux-paired)

<a id="credux-max-f32"></a>

## 单链结果与独立归约

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| warp reduction | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| warp reduction | warp 内归约、shuffle、投票与匹配，以及 router 负对照。 [CUDA 13.2, ncu 2026.1]，[13.2, 2026.1] |
| warp reduction | router 占整 MoE 的绝对时间百分比缺 grouped/batched GEMM 完整样例。 |
| warp reduction | 对不符合收敛掩码和已退出 lane 的错误用法这里只给合同边界，没有共享 GPU 上直接运行的结论。 |
| warp reduction | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 问题 | 实验设置 | 原报结果与分母 |
| --- | --- | --- |
| 下一条归约必须等上一条结果 | B300，`redux.sync.max.f32`，1 CTA × 32 threads 的真依赖链，`clock64`，多次取最小 | **31 cyc/依赖归约**。 |
| 多条独立归约能发多快 | QuACK B300/SM103a，grid.x=可见 SM 数、256 threads/CTA。先热身，另一次启动用 `clock64` 计热循环，取最慢 CTA 周期 | **1.70–1.71 warp-inst/clk/SM**，其中与混跑配对的独立 r4 约 1.71。 |
| 每周期处理多少输入 | 满 warp 每次 FP32 归约有 32 lanes × 4 B = 128 B 的寄存器输入 | 作者另列约 **217–218 input B/clk/SM**。SMEM 或 HBM 流量要另查读写指令。 |
| 对应 PTX 是否能编码 | 本页独立 `test`，PTX 9.1、ptxas 13.1.115、`sm_103a`、full mask | 函数相对 PC `0x40` 为 `CREDUX.MAX.F32 UR6, R0`。两组历史计时各自的 cubin 未与此静态对象配对。 |

QuACK 的 r4 每轮 16 个交错步、每步 4 条归约，轮用 8 条寄存器链。一 CTA 有 8 个 warp，故分子为 50,000 × 16 × 4 × 8 = **25,600,000 条动态 warp 归约/CTA**。分母是本次所有 CTA 中最大的热循环周期数，发射 CTA 数取设备报告的 SM 数。单 warp 依赖链的分子则是串行归约次数，时间除以这个次数才得到周期/归约。[用 SHFL 自测单链与多条独立链](../measurement/E20050-dependency-chain-and-independent-issue-windows.md#warp-shuffle-example)

配对实验按独立 shared 读/写与独立 r4 的速率分别估算两个阶段时间。以两时间的较大者预测完全重叠，以两时间之和预测串行。读+r4 的实测周期除以这两个预测约为 **1.03、0.65**，写+r4 约为 **1.00、0.66**。其中 shared 的分子为实际读/写的字节，SHFL 的字节率则按 4 B/lane 的有效数据换算。

<a id="elect-sync"></a>

## elect sync：按拼法选择计量窗口

检查参与 mask、选举者和使用选举结果的后继。 只有按相同 warp 布局计时的结果可作为延迟依据。

<a id="elect-sync-variants"></a>

## elect sync · 助记符、SASS 与时间窗

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `elect.sync` | 实测 latency 9 cyc，实测 marginal-cost 1 cyc，作者判读 semantics lowest-active-lane，作者判读 divergence no-deadlock | 旁证 · clock64 dependency-chain, N-scaling · 独立流水约 1 cyc/op，无分歧依赖 leader 约 9 cyc · 旁证 · run · 多个活动集均选编号最小的活动 lane · SASS + run (runtime-varied mask) + negative-control · 硬件轨迹未读取 PTX mask 寄存器，各种 mask 在全活动时仍选 0，须遵守架构的成员合同 · 旁证 · clock64 · 相对空体的边际随 harness 为 1.0、0.265 或约 20.252 周期，相同 harness 中两种 gate 无显著差别 · 旁证 · run + timeout + SASS · even 子组内选举不等待其他 lane，未见额外 WARPSYNC/BAR · run · 低编号线程已退出时转选最低存活 lane |

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `elect.sync` | 作者未给 | latency=9 cyc [cyc] / marginal-cost=1 cyc [cyc] / 作者判读 semantics=lowest-active-lane [verdict] / 作者判读 divergence=no-deadlock [verdict] |

<a id="elect-sync-operands-and-participants"></a>

## elect sync · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 目的寄存器装 leader 的 lane ID，谓词标识是否当选，可丢弃 ID | 编译可接受性，compile |
| 多个活动集均选编号最小的活动 lane | 运行返回/正确性，run |
| 每个活动集恰有一个真谓词 | 运行返回/正确性，run |
| 每个活动 lane 都能读到同一 leader ID | 运行返回/正确性，run |
| 全活动传零掩码这次仍选 0，不能解释为无人执行 | 运行返回/正确性，run |
| 十万次乘六种活动集未观察到选举抖动 | 运行返回/正确性，run 100k |
| 全活动及奇数 lane 分歧时均匹配活动掩码最低置位 | 随机输入/种子、host/CPU 参考、运行返回/正确性，run random + host ref |
| 谓词守卫单 lane 指令可复现全活动时 lane0 守卫的输出 | 运行返回/正确性，run · [single-lane] |
| elect 本身不发同步，跨 warp 通知另走 barrier | 运行返回/正确性，run |
| 每个 warp 独立选举，其 leader ID 是 warp 内坐标 | 运行返回/正确性，run |
| 全 warp 活动时 leader=0，可对齐 lane0 比较 | 运行返回/正确性，run |
| 多种随机 GEMM 形状的 elect 与 lane0 结果逐元素相同 | 随机输入/种子、host/CPU 参考、运行返回/正确性，run random + host ref |
| 相对空体的边际随 harness 为 1.0、0.265 或约 20.252 周期，相同 harness 中两种 gate 无显著差别 | clock64 计时，clock64 |
| 谓词可直接守卫异步发起，完成仍需相应 commit/barrier | 运行返回/正确性，run · 完成往返 |
| 全部活动但传不一致掩码，所试仍选 0，结果局限于该机的未定义输入 | 运行返回/正确性，run |
| 仅 lane8–15 活动时选出 8 | 运行返回/正确性，run |
| 低编号线程已退出时转选最低存活 lane | 运行返回/正确性，run |
| 活动集中没有 lane0 时固定 lane0 会无人执行，elect 仍选一人 | 运行返回/正确性，run · [single-lane] |
| 20/48 线程块的尾 warp 也选出最低活动 lane | 运行返回/正确性，run |
| 用 leader ID 作 shuffle 源可广播 leader 值，256 次检查零错 | 运行返回/正确性，run |

<a id="elect-sync-machine-code"></a>

## elect sync · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 单条 ELECT 把 leader ID 放统一寄存器，谓词可直接驱动条件执行 | SASS 静态检查，SASS |
| 三个 PTX elect 对应三条 SASS | SASS 静态检查，SASS count |
| 13.2 下四种 sm_90a–120a 目标的 opcode 相同，低于 sm_90 被拒 | SASS 静态检查、编译可接受性，compile+SASS |
| 硬件轨迹未读取 PTX mask 寄存器，各种 mask 在全活动时仍选 0，须遵守架构的成员合同 | SASS 静态检查、负对照、运行返回/正确性，SASS + run (runtime-varied mask) + negative-control · [32 lanes] |
| 单独 elect 样例一条 SASS，显式测试 lane0 的对照两条，编译器也可能把后者化为 ELECT | SASS 静态检查，SASS |
| 选举不传递数据可见性，生产消费按作用域用 __syncwarp 或 mbarrier | SASS 静态检查、运行返回/正确性，SASS+run |

<a id="elect-sync-issue-rate"></a>

## elect sync · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 生产 warp 用 elect 发 TMA，MMA warp 同样实施单 lane 发射，随机样例正确 | 随机输入/种子、运行返回/正确性，run random GEMM |
| 单 lane 发 MMA 的两个变体比值均 1，放开所有 lane 发射引发多次累加 | 运行返回/正确性，run · [single-lane, 1 lane] |
| 每轮分歧再收敛的串行链约 54 cyc/op，含额外控制开销 | clock64 计时、负对照，clock64 negative contrast |
| 每 K tile 做一次选举的 GEMM 对照在所报噪声范围内，4096³ 为 687.5/713.3 TFLOP/s | clock64 计时，clock64 + end-to-end |

<a id="elect-sync-dependency-latency"></a>

## elect sync · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 独立流水约 1 cyc/op，无分歧依赖 leader 约 9 cyc | clock64 计时，clock64 dependency-chain, N-scaling · [N=5] · 显式依赖链 |
| even 子组内选举不等待其他 lane，未见额外 WARPSYNC/BAR | SASS 静态检查、运行返回/正确性，run + timeout + SASS · [32 lanes] |

<a id="warp-reduction"></a>

## warp reduction：按拼法选择计量窗口

按 op、dtype 和目标选择 REDUX 或 CREDUX。 独立归约吞吐、每条等价输入字节及链上等待不能互换。

<a id="warp-reduction-variants"></a>

## warp reduction · 助记符、SASS 与时间窗

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `match.sync.any.b32` · `MATCH.ANY` | 实测 latency 94 cyc | clock64 · 独立试验 · clock64 dependency-chain (single warp <<<1,32>>>, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 · clock64 · MATCH 的所测依赖时延 94 周期，未随输入分布变化 |
| `redux.sync.add.f32` · `none` | 作者判读 legality rejected | ptxas · 独立试验 · ptxas-legality · 所测 ptxas 拒绝 FP32 的 redux.add，softmax 分母需其他归约 |
| `redux.sync.add.u32` · `REDUX.SUM` | 实测 latency 71 cyc | clock64 · 独立试验 · clock64 dependency-chain (single warp <<<1,32>>>, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 · clock64 · 全 warp 整数和用 1 条/71 周期，对照树 10 条/161 周期 |
| `redux.sync.max.f32` · `CREDUX.MAX.F32` | 实测 latency 31 cyc | clock64，单 warp 1×32，依赖链，重复取最小· 独立试验 · clock64 dependency-chain (single warp <<<1,32>>>, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 · clock64 · 极值 CREDUX 的 29–31 周期比整数和的 71 周期短 |
| `shfl.sync.bfly.b32` · `SHFL.BFLY` | 实测 latency 53 cyc | clock64 · 独立试验 · clock64 dependency-chain (single warp <<<1,32>>>, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 |
| `vote.sync.ballot.b32` · `VOTE.ANY` | 实测 latency 30 cyc | clock64 · 独立试验 · clock64 dependency-chain (single warp <<<1,32>>>, min-of-many) · 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 |

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `vote.sync.ballot.b32` | VOTE.ANY | latency=30 cyc [cyc] |

<a id="warp-reduction-machine-code"></a>

## warp reduction · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| u32/s32 整数和用 REDUX.SUM，结果在统一寄存器 | SASS 静态检查，cuobjdump-SASS |
| 位与、或、异或分别用 REDUX、REDUX.OR、REDUX.XOR | SASS 静态检查，cuobjdump-SASS |
| u32/s32 极值用 CREDUX.MIN/MAX，并保留有符号后缀 | SASS 静态检查，cuobjdump-SASS |
| FP32 极值在此 Blackwell 目标用 CREDUX.MIN/MAX.F32 | SASS 静态检查，cuobjdump-SASS |
| 绝对值最大并传播 NaN 用 CREDUX.MAXABS.F32.NAN | SASS 静态检查，cuobjdump-SASS |
| 四种 shuffle 映射相应 SHFL，统一输入可能让编译器消去操作 | SASS 静态检查，cuobjdump-SASS |
| ballot 写 mask 寄存器，any/all/uni 的目标码分别选 ANY/ALL/EQ | SASS 静态检查，cuobjdump-SASS |
| 32/64 位的 match.any/all 对应 MATCH.ANY/ALL，64 位带 U64 | SASS 静态检查，cuobjdump-SASS |
| 整数归约从所试 sm_80 支持，sm_75 拒，浮点极值在 sm_100+ 通过，sm_90a 拒 | 编译可接受性，ptxas multi-target |
| warp 整数和用 1 条 REDUX，蝶形对照为 5 SHFL 加 5 IADD | SASS 静态检查，SASS count |
| match 单条完成一组相等比较，替代逐 lane 广播比较循环 | SASS 静态检查，SASS/analysis |
| ptxas 对操作与类型、shuffle 的模式和掩码、match 宽度及 ballot 目标寄存器作合法性检查 | 编译可接受性，ptxas-legality |
| 13.2 下 sm_100a 和 sm_103a 的已测 warp 集合操作码一致 | 编译可接受性，ptxas multi-target |

<a id="warp-reduction-invalid-inputs"></a>

## warp reduction · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 所测 ptxas 拒绝 FP32 的 redux.add，softmax 分母需其他归约 | 编译可接受性，ptxas-legality |

<a id="warp-reduction-operands-and-participants"></a>

## warp reduction · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 64 个 warp 随机输入中所试整数、浮点极值及逻辑归约均对齐 CPU | 随机输入/种子、host/CPU 参考，random vs CPU · [64 warps] |
| 统一寄存器的归约结果自然供 32 lane 读取，广播检查零错 | 随机输入/种子，random · [32 lanes] |
| 任一 NaN 在 .NaN 的最大绝对值归约中向所有 lane 传播 | 随机输入/种子，random |
| shuffle 参数高位编码宽度，up 与 down/bfly/idx 用不同钳位下界 | probe |
| 五级 butterfly 可让所有 lane 得到总归约，idx 可广播指定 lane | 随机输入/种子，random |
| up/down 分别支持前缀/后缀传播，width=8 时各八 lane 互相独立 | 随机输入/种子，random |
| 返回谓词可判断源 lane 是否越界，越界时保留本 lane 值 | 随机输入/种子，random |
| ballot 的第 i 位反映 lane i，any/all 检查存在/全真 | 随机输入/种子，random |
| vote.uni 在所有活动谓词同值时为真，真假混合则为假 | 随机输入/种子，random |
| match.any 给出与当前 lane 同值的 lane 掩码，可按 expert 分组 | 随机输入/种子，random |
| match.all 在活动值全部相同时给真与满掩码，否则给假与零 | 随机输入/种子，random |
| warp argmax 先求 CREDUX 最大值再 ballot 相等 lane，最低置位破平局 | 随机输入/种子、host/CPU 参考，random vs CPU |
| 先屏蔽首选 lane 再做最大归约可求第二名 | 随机输入/种子、host/CPU 参考，random vs CPU |
| softmax 的最大值用 redux，浮点总和用蝶形 shuffle，本例最大误差约 5e-8 | 随机输入/种子、host/CPU 参考，random vs CPU |
| 200 token 随机 router 样例的 top2 softmax 对齐 CPU | 随机输入/种子、host/CPU 参考，random vs CPU |
| 同 expert 的 peers 做低位掩码 popc 求组内序，leader 每组只做一次分配原子 | 随机输入/种子、host/CPU 参考，random vs CPU |
| 直方图、前缀扫描、分组 scatter 在 4096 个随机 expert 上构成连续分组与双射 | 随机输入/种子、host/CPU 参考，random vs CPU · [N=4096] |
| 全 warp 整数和用 1 条/71 周期，对照树 10 条/161 周期 | clock64 计时，clock64 |
| 极值 CREDUX 的 29–31 周期比整数和的 71 周期短 | clock64 计时，clock64 |
| 饱和 grid 每 launch 的 REDUX/树分别 0.010/0.023 ms，NCU 的指令和用时比另报 3.6/2.06 | NCU 计数器、运行前后计时，ncu + timing |
| 全 warp 执行却只声明低 16 lane 属未定义情形，这次仍得到全 warp 的结果 | 负对照 · [32 lanes] |
| 分歧分支用真实活动掩码，相应子组分别归约通过 | 随机输入/种子，random |
| 非均一随机数据能揭露 shuffle、match、min 的错参照，统一值会掩盖错误 | 负对照，neg-control |

<a id="warp-reduction-dependency-latency"></a>

## warp reduction · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 依赖周期为整数 REDUX 71、CREDUX 极值 29–31、单 SHFL 53、全树 161、MATCH 94、ballot 30 | clock64 计时，clock64 dependency-chain (single warp <<<1,32>>>, min-of-many) · [single warp] · 显式依赖链 |
| MATCH 的所测依赖时延 94 周期，未随输入分布变化 | clock64 计时，clock64 |

<a id="election"></a>

## elect.sync 的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| elect sync | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| elect sync | 检验当选谓词、活动 lane、结果依赖时延与单发异步操作。 [sm_103a, CUDA 13.2, ptxas V13.2.51, compute_103a]，[10.3, 148 SM, 233472 B, 13.2, 0] |
| elect sync | 原页此处自报本族范围内无另列缺项。 |
| elect sync | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

<a id="dependency-variants"></a>

## SHFL 蝶形交换、五级 shuffle 归约树和 REDUX 各等多久？

单 warp、1×32、`clock64` 串行依赖链，多次测时取最小。SHFL 从同一 warp 的另一 lane 取寄存器值，不访问 shared bank。单步的分母是一条 SHFL，整树的分母是五条 SHFL 加五条整数加法构成的一次归约。独立链的发射率另按 warp-inst/clk 计。[单链与多链的 CUDA 小例](../measurement/E20050-dependency-chain-and-independent-issue-windows.md#warp-shuffle-example)

| PTX 或实现 | SASS / 工作量 | 结果 |
| --- | --- | --- |
| `redux.sync.add.u32` | `REDUX.SUM`，一次全 warp 整数和 | 71 cyc |
| `shfl.sync.bfly.b32` | `SHFL.BFLY`，一个蝶形步骤 | 53 cyc |
| 五级 shuffle 加法树 | 原整数和对照共 10 条指令 | 161 cyc/整树 |
| `match.sync.any.b32` | `MATCH.ANY` | 94 cyc |
| `redux.sync.add.f32` | 对给定 FP32 操作数，ptxas 13.1.115 在 `sm_103`、`sm_103f`、`sm_103a` 均拒绝 | 无可执行计时 |

另一次 2026-07-10 的 SM103 legacy ISA 实验将单 warp 的 bfly 依赖链记为 **26.0 cyc**。该条目只保存了这一值和实验身份，未给循环体、计时边界与重复统计。要在同一批比较单步和五级树，用上表的 **53 / 161 cyc**；若要用 26.0 cyc 估计自己的链，仍需核自己的 SASS 与测窗。[legacy ISA 的 bfly 依赖链字段](E20011-bitwise-dequantization-and-permutation.md#bit-rearrangement)

QuACK 另在 B300 上配对运行 conflict-free shared load/store 与同一 CREDUX r4。 实际时间除以“完全重叠预测时间（两个单测所需周期取大）”，read 为约 **1.03**、write 约 **1.00**，若分母改为两段时间相加，则分别为 **0.65、0.66**。 这一现象依赖归约种类、访问地址及交错比例。 对于 SMEM + 四条 **SHFL**，作者另有一组具名 H100 的结果。

<a id="ptx-probe"></a>

## 静态验证 CREDUX.MAX.F32

保存下面的独立入口为 `probe.ptx`。 取 ptxas / nvdisasm 13.1.115 对同一目标编译，`test` 的相对 PC 0x40 应为 `CREDUX.MAX.F32`。 这是静态编译检查，吞吐与延迟仍各回本页实际计时窗。

```ptx
.version 9.1
.target sm_103a
.address_size 64
.visible .entry test(.param .u64 out_ptr,.param .u64 desc_b,.param .u64 desc_a,.param .u64 x64,.param .align 16 .b8 args[16]) {
 .reg .b8 u; .reg .b16 h0,h1; .reg .b32 r<10>; .reg .b64 a,b,c,d,t; .reg .b128 q; .reg .pred p;
 ld.param.u64 a,[out_ptr]; ld.param.u64 b,[desc_b]; ld.param.u64 c,[desc_a]; ld.param.u64 d,[x64];
 ld.param.v4.b32 {r1,r2,r3,r4},[args]; cvt.u16.u32 h1,r1; setp.ne.u32 p,r4,0;
 redux.sync.max.f32 r0,r1,0xffffffff;
 st.global.b32 [a], r0;
 ret;
}
```

```bash
ptxas -O3 -arch=sm_103a probe.ptx -o probe.cubin
nvdisasm probe.cubin > probe.sass
sha256sum probe.cubin
grep -nE '[.]text[.]test|0040.*CREDUX' probe.sass
```

<a id="mixed-reduction"></a>

## 独立归约与 shared 混跑小结

B300 / SM103a 的独立 CREDUX.MAX.F32 约 1.70–1.71 warp-inst/clk/SM，与同一探针的无 bank conflict shared 读、写都可重叠。 这些比例来自 grid.x 等于设备 SM 数的 clock64 热循环，按最慢 CTA 的周期归一。 成对循环的竞争不能直接给相依 warp 指令的周期数。

[QuACK CREDUX.MAX.F32 小例的 CUDA 源码](../../../../examples/instructions/quack_gpu_pipe_microbench.cu)

## 相关实验与规格

[调度器放置与混合负载](../scheduling/E20015-warp-placement-and-contended-scheduler-issue.md) · [依赖、发射、差分与负对照](../measurement/E20050-dependency-chain-and-independent-issue-windows.md) · [指令服务、结果可用与完成模型](../models/E20103-instruction-service-result-and-completion.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [H100 shared 与 SHFL 混合归约](../../h100/E21102-shuffle-shared-memory-and-mixed-reduction.md#warp-mix) · [tcgen05 block-scaled MMA 的操作数和尺度](../../../../programming/ptx/E80001-blockscaled-mma-operands.md#build-target) · [mbarrier、fence、atom 和 cluster 同步](../../../../programming/ptx/E80004-barriers-fences-and-memory-orders.md#operands) · [整数 REDUX 与浮点 CREDUX 的 SASS 和目标](../../../../programming/sass/E90003-instruction-classes-and-throughput-units.md#redux)
