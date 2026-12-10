# E20013 超越函数与激活序列

EX2 的 clock64 依赖链约 14 cyc/op，NCU 的 XU 饱和观测为 1 warp-inst/cyc/SM（32 thread-op/cyc/SM）。SIN、COS、LG2、RSQ、TANH 的独立链与混合负载要匹配实际生成的 MUFU 及参与调度器。

**独立的 SIN、COS、EX2、LG2、RSQ 和 TANH 各受哪种链或共跑限制？**

<a id="special-function-rates"></a>

## rates 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 速率 / latency / sass opclass cyc / 数列 / mufu | 40.0 未确定 / mufu | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |
| SFU / MUFU / 指令 / MUFU COS / 依赖时延（cyc） | 24.0 实测 / 此探针依赖链的拟合量 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU COS / 峰值操作率（op/cyc/SM） | 15.979 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU COS / single warp issue cyc per warp instr | 8.9794 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| SFU / MUFU / 指令 / MUFU EX2 / 依赖时延（cyc） | 14.0 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU EX2 / 峰值操作率（op/cyc/SM） | 31.992 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU EX2 / single warp issue cyc per warp instr | 4.0012 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| SFU / MUFU / 指令 / MUFU LG2 / 依赖时延（cyc） | 18.0 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU LG2 / 峰值操作率（op/cyc/SM） | 16.0 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU LG2 / single warp issue cyc per warp instr | 8.0012 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| SFU / MUFU / 指令 / MUFU RCP / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| SFU / MUFU / 指令 / MUFU RCP / 峰值操作率（op/cyc/SM） | 16.0 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU RCP / single warp issue cyc per warp instr | 8.0012 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| SFU / MUFU / 指令 / MUFU RCP NOFTZ / 依赖时延（cyc） | 42.0 实测 / 此探针依赖链的拟合量 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU RCP NOFTZ / 峰值操作率（op/cyc/SM） | 14.051 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU RCP NOFTZ / single warp issue cyc per warp instr | 8.5325 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| SFU / MUFU / 指令 / MUFU RSQ / 依赖时延（cyc） | 18.0 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU RSQ / 峰值操作率（op/cyc/SM） | 16.0 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU RSQ / single warp issue cyc per warp instr | 8.0012 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| SFU / MUFU / 指令 / MUFU SIN / 依赖时延（cyc） | 24.0 实测 / 此探针依赖链的拟合量 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU SIN / 峰值操作率（op/cyc/SM） | 15.979 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU SIN / single warp issue cyc per warp instr | 8.9794 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| SFU / MUFU / 指令 / MUFU TANH / 依赖时延（cyc） | 18.0 实测 / 依赖链结果延迟 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU TANH / 峰值操作率（op/cyc/SM） | 16.0 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| SFU / MUFU / 指令 / MUFU TANH / single warp issue cyc per warp instr | 8.0012 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| sfu per cyc sm | 16.0 op/cyc/SM 实测，代码/跨架构表 |
| lane rate / sfu / aggregate | 16.0 未确定，代码/跨架构表 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / sfu / ops | [rcp, rsqrt, sin, cos, ex2, lg2] 未确定 | — |

<a id="ex2-approx-f32"></a>

## 指数近似的依赖与差分计时

| PTX 变体 / 探针记录的 SASS | 被计量的工作 | 实测（单位） |
| --- | --- | --- |
| `ex2.approx.f32` / `MUFU.EX2` | 同一依赖链 / XU 饱和时每 SM 的线程操作 | 14.0 cyc/op / 32 thread-op/cyc/SM |

<a id="activation-math-variants"></a>

## activation math · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `fma.rn.f16x2` | HFMA2 | throughput (fp16-elem~1cyc~1SM)=128 fp16-elem/cyc/SM [fp16-elem/cyc/SM] / throughput (TElem~1s)=37 TElem/s [TElem/s] |
| `lg2.approx.f32` | MUFU.LG2 | latency=18 cyc [cyc] |
| `rsqrt.approx.f32` | MUFU.RSQ | latency=18 cyc [cyc] |
| `tanh.approx.f32` | MUFU.TANH | latency=18 cyc [cyc] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `ex2.approx.f32` · `MUFU.EX2` | 实测 latency 14 cyc，实测 throughput 32 thread-op/cyc/SM | clock64 · 独立试验 · clock64-microbench · EX2 依赖时延 14.0 cyc/op · ncu · 独立试验 · ncu-pipe-metric sm__inst_executed_pipe_xu · EX2 在 XU 每 SM 每周期 1 warp-inst，即 32 个线程操作 |
| `fma.rn.bf16x2` · `HFMA2` | 实测 throughput 128 bf16-elem/cyc/SM | ncu · 独立试验 · ncu-pipe-metric · HFMA2 BF16 每 SM 每周期 2 warp-inst，折 128 元素，达峰 99.9% |
| `fma.rn.f16x2` · `HFMA2` | 实测 throughput (fp16-elem~1cyc~1SM) 128 fp16-elem/cyc/SM，实测 throughput (TElem~1s) 37 TElem/s | ncu · 独立试验 · ncu-pipe-metric · HFMA2 半精度每 SM 每周期 2 warp-inst，折 128 个元素，达峰 99.9% |
| `fma.rn.f32` · `FFMA` | 实测 latency 4.06 cyc | clock64 · 独立试验 · clock64-microbench (fully-unrolled dependency chain) · FFMA 依赖时延 4.06 cyc/op，参考约 4.22 · ncu-pipe-metric sm__inst_executed_pipe_fma · FFMA 每 SM 每周期 3.98–4.0 warp-inst，折 128 个 FP32 元素，达峰 99.4% |
| `lg2.approx.f32` · `MUFU.LG2` | 实测 latency 18 cyc | clock64 · 独立试验 · clock64-microbench · LG2 依赖时延 18.0 cyc/op |
| `rcp.approx.f32` · `MUFU.RCP` | 实测 latency 20.04 cyc | clock64 · 独立试验 · clock64-microbench · RCP 会自逆折叠，交替加 FFMA 再扣去 FFMA 得约 20.04 cyc/op |
| `rsqrt.approx.f32` · `MUFU.RSQ` | 实测 latency 18 cyc | clock64 · 独立试验 · clock64-microbench · RSQ 依赖时延 18.0 cyc/op |
| `tanh.approx.f32` · `MUFU.TANH` | 实测 latency 18 cyc | clock64 · 独立试验 · clock64-microbench · TANH 依赖时延 18.0 cyc/op |

<a id="activation-math"></a>

## 激活函数与 MUFU：按拼法选择计量窗口

把近似指数、倒数或 tanh 放入依赖链时，先核具体 MUFU 编码，估算多个独立元素的速率要另选有并发的试验。

<a id="activation-math-other-windows"></a>

## 激活函数与 MUFU：按拼法选择计量窗口 · 另一个原行给出的窗口与结果

| 变体 | 具名字段和原值 | 计时窗口与限制 |
| --- | --- | --- |
| `fma.rn.f16x2` | throughput 128 fp16-elem/cyc/SM | ncu，各独立旁证的测法和结果，ncu-pipe-metric，HFMA2 半精度每 SM 每周期 2 warp-inst，折 128 个元素，达峰 99.9% |

<a id="activation-math-machine-code"></a>

## activation math · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| EX2 的 FP32 近似指令只需 MUFU.EX2 | SASS 静态检查，cuobjdump-SASS |
| 倒数的近似 FP32 形态用 MUFU.RCP | SASS 静态检查，cuobjdump-SASS |
| 以 2 为底的近似对数用 MUFU.LG2 | SASS 静态检查，cuobjdump-SASS |
| 近似 tanh 映射 MUFU.TANH | SASS 静态检查，cuobjdump-SASS |
| 近似平方根倒数映射 MUFU.RSQ | SASS 静态检查，cuobjdump-SASS |
| FP32 最近舍入乘加映射 FFMA | SASS 静态检查，cuobjdump-SASS |
| f16x2、bf16x2 的成对乘加都发 HFMA2 | SASS 静态检查，cuobjdump-SASS |
| EX2、RCP、LG2、RSQ 的近似指令可加 FTZ，sin/cos 也通过 | 编译可接受性、参数扫量，ptxas-legality-sweep |
| FTZ 路径为单 MUFU，保留非规格化数的 EX2 路径含范围测试、缩放与平方 | SASS 静态检查，cuobjdump-SASS |
| 相同 PTX 在 ptxas 12.9.41、13.0.48、13.2.51 下得到相同的 704 条指令，版本头分别调整 | SASS 静态检查，cuobjdump-SASS cross-version |
| 此构建含 FFMA 36、HFMA2 6、EX2 5、LG2 2、RCP 10、RSQ 5、TANH 1 | SASS 静态检查，cuobjdump-SASS |
| IEEE FP32 除法的生成码含 17 FFMA、2 RCP 和 1 RSQ | SASS 静态检查，cuobjdump-SASS |
| 近似 FP32 除法为 1 RCP 加 3 FMUL | SASS 静态检查，cuobjdump-SASS |
| 最近舍入平方根用 2 RSQ、5 FFMA、5 FMUL | SASS 静态检查，cuobjdump-SASS |
| __expf 的 EX2 配 3 FMUL，expf 的 EX2 配 4 FFMA | SASS 静态检查，cuobjdump-SASS |
| 默认精度 sigmoid 除法产生 5 RCP、9 FFMA，显式近似倒数只需 1 RCP | SASS 静态检查，cuobjdump-SASS |
| 近似 SiLU 先以负 x 乘 log2(e)，再 EX2、加一、取倒数并乘 x，SASS 含两条 MUFU | SASS 静态检查，cuobjdump-SASS |
| BF16 输入转 FP32 运算后写 BF16 额外涉及 F2FP 与 SHF，内存每元素 2B | SASS 静态检查，cuobjdump-SASS |
| 寄存器 BF16x2 FMA 自身无地址对齐要求，uint4 载入需 16B，单 bfloat162 需 4B | SASS 静态检查，cuobjdump-SASS/analysis |

<a id="activation-math-invalid-inputs"></a>

## activation math · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| tanh.approx.f32 加 FTZ 会被本次 ptxas 拒绝 | 编译可接受性、参数扫量，ptxas-legality-sweep |
| 同输入负对照缺乘 x、指数符号错及 gate/up 对换均失败，正确两路相对误差约 5e-7 | 随机输入/种子、负对照，random-vs-double neg-control |

<a id="activation-math-dependency-latency"></a>

## activation math · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| FFMA 依赖时延 4.06 cyc/op，参考约 4.22 | clock64 计时，clock64-microbench (fully-unrolled dependency chain) |
| EX2 依赖时延 14.0 cyc/op | clock64 计时，clock64-microbench |
| LG2 依赖时延 18.0 cyc/op | clock64 计时，clock64-microbench |
| TANH 依赖时延 18.0 cyc/op | clock64 计时，clock64-microbench |
| RSQ 依赖时延 18.0 cyc/op | clock64 计时，clock64-microbench |

<a id="activation-math-issue-rate"></a>

## activation math · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| RCP 会自逆折叠，交替加 FFMA 再扣去 FFMA 得约 20.04 cyc/op | clock64 计时，clock64-microbench |
| LG2、TANH、RSQ、RCP 在 XU 各为 0.5 warp-inst/cyc/SM，即 16 个线程操作 | NCU 计数器，ncu-pipe-metric · [16 thread] |
| 同 XU 上 EX2 发射率是其余四个近似运算的两倍 | NCU 计数器，ncu-pipe-metric |
| 1 EX2 配 4 FFMA 时 XU 和 FMA 同时工作，各约 0.48、1.90 warp-inst/cyc/SM | NCU 计数器，ncu-pipe-metric co-issue test |
| 成对半精度乘加每条处理两元素，发射率仅为 FFMA 一半，两者元素速率均 128/SM/cyc | NCU 计数器，ncu-pipe-metric (ILP=8 and ILP=16 agree, 99.9% saturation) · [ILP=8, ILP=16] |
| 6700 万 BF16、uint4、每线程八元素的 SwiGLU 用时 57–62 µs，有效带宽 6526 GB/s，算强 1.17 op/B | clock64 计时、运行前后计时、host/CPU 参考，clock64/host-timing |

<a id="activation-math-operands-and-participants"></a>

## activation math · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| FFMA 每 SM 每周期 3.98–4.0 warp-inst，折 128 个 FP32 元素，达峰 99.4% | NCU 计数器，ncu-pipe-metric sm__inst_executed_pipe_fma |
| HFMA2 半精度每 SM 每周期 2 warp-inst，折 128 个元素，达峰 99.9% | NCU 计数器，ncu-pipe-metric |
| HFMA2 BF16 每 SM 每周期 2 warp-inst，折 128 元素，达峰 99.9% | NCU 计数器，ncu-pipe-metric |
| EX2 在 XU 每 SM 每周期 1 warp-inst，即 32 个线程操作 | NCU 计数器，ncu-pipe-metric sm__inst_executed_pipe_xu · [32 thread] |
| 419 万随机值相对 double 的最大相对/绝对误差约 1.0e-6/1.4e-6，至多 16 ULP，RMS 2.8e-7 | 随机输入/种子，random-vs-double |
| expf 配 IEEE 除法的 SiLU 误差至多 3 ULP | 随机输入/种子，random-vs-double |
| 同式 double 对照，近似 tanh 的 GELU 绝对误差约 5.5e-6，近零须看绝对误差 | 随机输入/种子，random-vs-double |
| [-40,40] 百万样本，sigmoid 在绝对输入大于 15 和其余区间的最大绝对误差分别 5.96e-8、1.12e-7 | 随机输入/种子，random-vs-double |
| EX2 在 FTZ 下对低于 -126 的次正规结果清零，关闭时 -127 得 5.877e-39 | 随机输入/种子、host/CPU 参考，random-vs-host boundary probe |
| FTZ 将次正规倒数输入视零，5e-39 保留时得 2e38，1e-40 在两路均溢出 | host/CPU 参考，host boundary probe |
| EX2 在 127 得 1.70e38，自 128 溢出，FTZ 下 -150 得零 | host/CPU 参考，host boundary probe |
| SwiGLU 的 NCU DRAM/SM 利用率各为 85.1%/38.3%，指向内存瓶颈 | NCU 计数器，ncu-SOL |
| 同流量 SwiGLU/拷贝分别 61.44/61.82 µs，相差约 -0.6%，此工作集内计算被掩盖 | NCU 计数器、运行前后计时，ncu/timing comparison · 完成往返 |
| 去访存后 SiLU 两个 XU 操作每 SM 每周期约 10.4 元素，按整卡估 3.05 Telem/s | NCU 计数器，ncu-pipe-metric (g_silu_ceiling) · [SM = 10.4] |
| 此独立 SwiGLU 的 1.18 Telem/s 与 SFU 上限之间约有 2.6 倍余量 | 分析/估计，derived from / |
| BF16 写回后最大相对误差 0.020–0.0203，近似计算本身约 1e-6 | 随机输入/种子，random-vs-double |
| 把门控激活融合入第一个 GEMM 尾声，该中间层每行 GMEM 流量由 6I 减至 2I | analysis (data-flow accounting) |
| 作者估算融合可省约 0.2 ms（约 4%）及约 60 µs 中间转换 | analysis (data-flow accounting) · 估算/外推 |

<a id="mufu-cos"></a>

## MUFU.COS

该链每次余弦同时执行 FMUL.RZ。 24.0 cyc/op 是两种操作构成的探针链斜率。 该工况的静态回边为 67 条，其中包括 `FMUL.RZ ×32, MUFU.COS ×32`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=SFU(MUFU)，被测指令=MUFU.COS，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.COS · 汇总工况 · MUFU.COS · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.026；元素率 (elem/cyc/SM) = 14.026；单 warp 占用 (cyc/unit/warp) = 9.126；回边均摊 (cyc/loop-instr) = 4.4585 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 131；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FMUL.RZ×64, MUFU.COS×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.COS · 汇总工况 · MUFU.COS · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 3.506；元素率 (elem/cyc/SM) = 3.506；单 warp 占用 (cyc/unit/warp) = 8.9794；回边均摊 (cyc/loop-instr) = 4.4585；独立链斜率=8.9794 cyc/warp-instr，拟合截距=9.645 cyc，拟合 R²=0.99998 R²，独立累加器8→82.004 cyc/iter，独立累加器16→152.0064 cyc/iter，独立累加器32→298.032 cyc/iter，独立累加器64→584.064 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 131；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FMUL.RZ×64, MUFU.COS×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.COS · 汇总工况 · MUFU.COS · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 15.979；元素率 (elem/cyc/SM) = 15.979；单 warp 占用 (cyc/unit/warp) = 64.0851；回边均摊 (cyc/loop-instr) = 26.9832 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 19；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FMUL.RZ×8, MUFU.COS×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.COS · 汇总工况 · MUFU.COS · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 1.337；元素率 (elem/cyc/SM) = 1.337；单 warp 占用 (cyc/unit/warp) = 23.9379；回边均摊 (cyc/loop-instr) = 11.433；拟合 R²=1.0 R²，返回延迟=24.0 cyc，依赖链斜率=24.0 cyc/op，循环截距=-1.987 cyc，依赖长度4→94.0128 cyc/iter，依赖长度8→190.0128 cyc/iter，依赖长度16→382.0128 cyc/iter，依赖长度32→766.0128 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 67；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FMUL.RZ×32, MUFU.COS×32, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="mufu-cos-missing-fields"></a>

## mufu cos · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.COS | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| MUFU.COS | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="mufu-ex2"></a>

## MUFU.EX2

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=SFU(MUFU)，被测指令=MUFU.EX2，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.EX2 · 汇总工况 · MUFU.EX2 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 31.022；元素率 (elem/cyc/SM) = 31.022；单 warp 占用 (cyc/unit/warp) = 4.1261；回边均摊 (cyc/loop-instr) = 3.9413 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.EX2×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.EX2 · 汇总工况 · MUFU.EX2 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 7.756；元素率 (elem/cyc/SM) = 7.756；单 warp 占用 (cyc/unit/warp) = 4.0012；回边均摊 (cyc/loop-instr) = 3.9413；独立链斜率=4.0012 cyc/warp-instr，拟合截距=7.992 cyc，拟合 R²=1.0 R²，独立累加器8→40.004 cyc/iter，独立累加器16→72.008 cyc/iter，独立累加器32→136.0352 cyc/iter，独立累加器64→264.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.EX2×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.EX2 · 汇总工况 · MUFU.EX2 · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 2.286；元素率 (elem/cyc/SM) = 2.286；单 warp 占用 (cyc/unit/warp) = 14.0004；回边均摊 (cyc/loop-instr) = 12.8004；拟合 R²=1.0 R²，返回延迟=14.0 cyc，依赖链斜率=14.0 cyc/op，循环截距=0.013 cyc，依赖长度4→56.0128 cyc/iter，依赖长度8→112.0128 cyc/iter，依赖长度16→224.0128 cyc/iter，依赖长度32→448.0128 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, MUFU.EX2×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.EX2 · 汇总工况 · MUFU.EX2 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 31.992；元素率 (elem/cyc/SM) = 31.992；单 warp 占用 (cyc/unit/warp) = 32.0083；回边均摊 (cyc/loop-instr) = 23.2788 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.EX2×8, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="mufu-ex2-missing-fields"></a>

## mufu ex2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.EX2 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| MUFU.EX2 | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="mufu-lg2"></a>

## MUFU.LG2

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=SFU(MUFU)，被测指令=MUFU.LG2，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.LG2 · 汇总工况 · MUFU.LG2 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 3.968；元素率 (elem/cyc/SM) = 3.968；单 warp 占用 (cyc/unit/warp) = 8.0012；回边均摊 (cyc/loop-instr) = 7.7025；独立链斜率=8.0012 cyc/warp-instr，拟合截距=3.992 cyc，拟合 R²=1.0 R²，独立累加器8→68.004 cyc/iter，独立累加器16→132.008 cyc/iter，独立累加器32→260.0352 cyc/iter，独立累加器64→516.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.LG2×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.LG2 · 汇总工况 · MUFU.LG2 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 16.0；元素率 (elem/cyc/SM) = 16.0；单 warp 占用 (cyc/unit/warp) = 64.0008；回边均摊 (cyc/loop-instr) = 46.546 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.LG2×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.LG2 · 汇总工况 · MUFU.LG2 · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 1.778；元素率 (elem/cyc/SM) = 1.778；单 warp 占用 (cyc/unit/warp) = 18.0004；回边均摊 (cyc/loop-instr) = 16.4575；拟合 R²=1.0 R²，返回延迟=18.0 cyc，依赖链斜率=18.0 cyc/op，循环截距=0.013 cyc，依赖长度4→72.0128 cyc/iter，依赖长度8→144.0128 cyc/iter，依赖长度16→288.0128 cyc/iter，依赖长度32→576.0128 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, MUFU.LG2×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.LG2 · 汇总工况 · MUFU.LG2 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 15.874；元素率 (elem/cyc/SM) = 15.874；单 warp 占用 (cyc/unit/warp) = 8.0636；回边均摊 (cyc/loop-instr) = 7.7025 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.LG2×64, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="mufu-lg2-missing-fields"></a>

## mufu lg2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.LG2 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| MUFU.LG2 | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="mufu-rsq"></a>

## MUFU.RSQ

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=SFU(MUFU)，被测指令=MUFU.RSQ，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.RSQ · 汇总工况 · MUFU.RSQ · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 16.0；元素率 (elem/cyc/SM) = 16.0；单 warp 占用 (cyc/unit/warp) = 64.0008；回边均摊 (cyc/loop-instr) = 46.546 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.RSQ×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RSQ · 汇总工况 · MUFU.RSQ · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 15.874；元素率 (elem/cyc/SM) = 15.874；单 warp 占用 (cyc/unit/warp) = 8.0636；回边均摊 (cyc/loop-instr) = 7.7025 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.RSQ×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RSQ · 汇总工况 · MUFU.RSQ · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 1.778；元素率 (elem/cyc/SM) = 1.778；单 warp 占用 (cyc/unit/warp) = 18.0004；回边均摊 (cyc/loop-instr) = 16.4575；返回延迟=18.0 cyc，依赖链斜率=18.0 cyc/op，循环截距=0.013 cyc，拟合 R²=1.0 R²，依赖长度4→72.0128 cyc/iter，依赖长度8→144.0128 cyc/iter，依赖长度16→288.0128 cyc/iter，依赖长度32→576.0128 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, MUFU.RSQ×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.RSQ · 汇总工况 · MUFU.RSQ · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 3.968；元素率 (elem/cyc/SM) = 3.968；单 warp 占用 (cyc/unit/warp) = 8.0012；回边均摊 (cyc/loop-instr) = 7.7025；拟合 R²=1.0 R²，独立链斜率=8.0012 cyc/warp-instr，拟合截距=3.992 cyc，独立累加器8→68.004 cyc/iter，独立累加器16→132.008 cyc/iter，独立累加器32→260.0352 cyc/iter，独立累加器64→516.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.RSQ×64, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="mufu-rsq-missing-fields"></a>

## mufu rsq · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.RSQ | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| MUFU.RSQ | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="mufu-sin"></a>

## MUFU.SIN

该链每次正弦同时执行 FMUL.RZ。 24.0 cyc/op 是两种操作构成的探针链斜率。 该工况的静态回边为 67 条，其中包括 `FMUL.RZ ×32, MUFU.SIN ×32`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=SFU(MUFU)，被测指令=MUFU.SIN，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.SIN · 汇总工况 · MUFU.SIN · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 1.337；元素率 (elem/cyc/SM) = 1.337；单 warp 占用 (cyc/unit/warp) = 23.9379；回边均摊 (cyc/loop-instr) = 11.433；返回延迟=24.0 cyc，依赖链斜率=24.0 cyc/op，循环截距=-1.987 cyc，拟合 R²=1.0 R²，依赖长度4→94.0128 cyc/iter，依赖长度8→190.0128 cyc/iter，依赖长度16→382.0128 cyc/iter，依赖长度32→766.0128 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 67；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, FMUL.RZ×32, MUFU.SIN×32, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.SIN · 汇总工况 · MUFU.SIN · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.026；元素率 (elem/cyc/SM) = 14.026；单 warp 占用 (cyc/unit/warp) = 9.126；回边均摊 (cyc/loop-instr) = 4.4585 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 131；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FMUL.RZ×64, MUFU.SIN×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.SIN · 汇总工况 · MUFU.SIN · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 3.506；元素率 (elem/cyc/SM) = 3.506；单 warp 占用 (cyc/unit/warp) = 8.9794；回边均摊 (cyc/loop-instr) = 4.4585；拟合 R²=0.99998 R²，独立链斜率=8.9794 cyc/warp-instr，拟合截距=9.645 cyc，独立累加器8→82.004 cyc/iter，独立累加器16→152.0064 cyc/iter，独立累加器32→298.032 cyc/iter，独立累加器64→584.064 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 131；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, FMUL.RZ×64, MUFU.SIN×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.SIN · 汇总工况 · MUFU.SIN · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 15.979；元素率 (elem/cyc/SM) = 15.979；单 warp 占用 (cyc/unit/warp) = 64.0832；回边均摊 (cyc/loop-instr) = 26.9824 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 19；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, FMUL.RZ×8, MUFU.SIN×8, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="mufu-sin-missing-fields"></a>

## mufu sin · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.SIN | coexist_degradation、pct_of_structural_limit 为 null | 1 |
| MUFU.SIN | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |

<a id="mufu-tanh"></a>

## MUFU.TANH

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=SFU(MUFU)，被测指令=MUFU.TANH，格式=fp32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| MUFU.TANH · 汇总工况 · MUFU.TANH · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 15.874；元素率 (elem/cyc/SM) = 15.874；单 warp 占用 (cyc/unit/warp) = 8.0636；回边均摊 (cyc/loop-instr) = 7.7025 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.TANH×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.TANH · 汇总工况 · MUFU.TANH · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 16.0；元素率 (elem/cyc/SM) = 16.0；单 warp 占用 (cyc/unit/warp) = 64.0008；回边均摊 (cyc/loop-instr) = 46.546 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, MUFU.TANH×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.TANH · 汇总工况 · MUFU.TANH · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 3.968；元素率 (elem/cyc/SM) = 3.968；单 warp 占用 (cyc/unit/warp) = 8.0012；回边均摊 (cyc/loop-instr) = 7.7025；独立链斜率=8.0012 cyc/warp-instr，拟合截距=3.992 cyc，拟合 R²=1.0 R²，独立累加器8→68.004 cyc/iter，独立累加器16→132.008 cyc/iter，独立累加器32→260.0352 cyc/iter，独立累加器64→516.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, MUFU.TANH×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| MUFU.TANH · 汇总工况 · MUFU.TANH · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 1.778；元素率 (elem/cyc/SM) = 1.778；单 warp 占用 (cyc/unit/warp) = 18.0004；回边均摊 (cyc/loop-instr) = 16.4575；拟合 R²=1.0 R²，返回延迟=18.0 cyc，依赖链斜率=18.0 cyc/op，循环截距=0.013 cyc，依赖长度4→72.0128 cyc/iter，依赖长度8→144.0128 cyc/iter，依赖长度16→288.0128 cyc/iter，依赖长度32→576.0128 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 35；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, MUFU.TANH×32, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="mufu-tanh-missing-fields"></a>

## mufu tanh · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.TANH | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| MUFU.TANH | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="activation-controls"></a>

## 激活函数与 MUFU的测法与边界

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| activation math | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| activation math | 近似超越函数和 FMA 的依赖/发射，及激活函数精度、整段流量与融合估算。 [CUDA 13.2, ncu 2026.1, compute_103a, sm_103a]，[13.2, 2026.1] |
| activation math | 未搭建双 GEMM 的 MoE 完整流水，NN=2 的 SMEM/驻留代价与融合反转点仍需真实流水核验。 [2, 2] |
| activation math | 约 60µs 的中间 BF16 转换节省依赖该未测完整流水，是估算。 [~60us] |
| activation math | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [普通倒数与无 FTZ 复合探针](E20012-reciprocal-latency-and-noftz-composite.md#mufu-rcp-noftz)
