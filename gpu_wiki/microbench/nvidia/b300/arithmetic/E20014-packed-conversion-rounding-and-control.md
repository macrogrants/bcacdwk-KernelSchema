# E20014 转换、打包、舍入与控制链

单向打包与把 FP16/BF16 转回 FP32 的往返链计入不同条数的 SASS。先选输入格式和舍入，再以热回边的目标数及 XOR 对照解释斜率；输出格式的每元素字节数用于另一个带宽计算。

**如何区别单向 FP4/FP8 打包、往返转换和 XOR 对照？**

<a id="fp4-folded-chain"></a>

## 链长写了 32，实际回边发了几条 FP4 转换？

B300 GPU1，32 线程、单 warp 全 lane 活动，独占、每线程 20 个寄存器、零 spill。程序计划每轮串联 32 条 FP32→E2M1x2，4096 轮给名义目标数 131072。计时为 135210 cyc，直接相除会得到 1.0316 cyc/条；然而 10 条 SASS 回边指令里只有 **1 条** 目标 F2FP，预期为 32 条。编译器已折叠这条构造，延迟和吞吐两栏均无有效值。

再看每轮随计划链长 4/8/16/32 的周期：33.0104、33.0104、33.0096、33.0112。近乎水平的拟合斜率在原精度印为 0、R²=0.27826。要复核这类短链，需把实际回边的目标助记符计数与工作量一起保存。

<a id="nibble-operand-order"></a>

## 两个 FP4 输入的逻辑顺序与 PTX 形参

E2M1 的幅值编码 0…7 分别表示 0、0.5、1、1.5、2、3、4、6，负数另设符号位。逻辑数组 [first, second] 约定元素 0 放低四位。PTX `cvt.rn.satfinite.e2m1x2.f32 dst,a,b` 将 **b 放低四位、a 放高四位**。因此固定 CUTLASS 转换器对 source[0]、source[1] 依次绑定 %1、%2，却发 `dst,%2,%1`。

给逻辑输入 [1, −3]，低位 0x2、高位 0xD，写 `dst,−3,1` 得 **0xD2**。若题目直接给 PTX 的 `dst,1,−3`，字节为 **0x2D**。CUDA 13.1 的 float2 主机转换也可对照两种输入次序；这项字节校验只验证编码。

在含两个独立 global 输入的函数里，可按 R0、R7 追到 F2FP 的数值源，再到单字节写回。[PTX 签名与同函数的机器操作数](../../../../programming/ptx/E80003-async-bulk-copy-and-address-spaces.md#conversion)

<a id="row-major-quant-writeback"></a>

## TMEM fragment 逐 lane 量化写回的地址

在 M=128 的普通 b32 整行布局中，取 GEMM 的 .32x32b.x8 读回路径。下式从首列 0 开始。warp w 的 32 个 lane 各取一行，行号 m=32w+lane，某次读出的列 n=8×step+reg，reg=0…7；16 个 step 覆盖 128 列。固定 step=2、reg=3，则列 19 不动，warp0 的 lane 0/1/31 分别写行 0/1/31。

若每行 128 个一字节结果、基址按 32 B sector 对齐，标量 store 地址偏移为 128m+19 B。三个示例地址为 19、147、3987 B，sector 编号为 0、4、124，整 warp 跨 **32 个 sector**。这是给定布局的地址算例。另一全局 stride 探针给 s1/s32 为 2334/206 GB/s，有自己的发射和缓存条件；上述地址不提供该 epilogue 的实测 GB/s。

warp2、lane5 在该步从 TMEM 行 69、列 19 取值，若按上述一字节行主序存出，则偏移为 8,851 B、sector 276。改用 pack 时同为 step=2、r3 却从两列 38/39 取两个 16 位分量，量化和最终 global 存储仍要单独定义。[仓内逐坐标演算](../../../../examples/layout/README.md#tmem-x8)

另一 B300 行标记实验用 M=64、无 .ws 的 Layout F 读 MMA 输出 D，发 `.32x32b` 时线程 0…15 得到有效值，16…31 读回 0。PTX 允许每个 32-lane 组使用低 16 或高 16 个 TMEM lane。逻辑 m=37 在两种对齐下分别占 lane 69/85；这次未用半组读零不能推出所有布局的未用位恒零。[四版 PTX 的 Layout F、同一 warp 的参与条件](../../../../programming/ptx/E80007-tensor-memory-allocation-and-completion.md#layout-f)

<a id="conversion-controls"></a>

## cvt_unit 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 转换单元 / 指令 / CVT BF16X2 / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| 转换单元 / 指令 / CVT BF16X2 / 峰值操作率（op/cyc/SM） | 62.934 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT BF16X2 / single warp issue cyc per warp instr | 4.0011 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 转换单元 / 指令 / CVT CTL XOR / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| 转换单元 / 指令 / CVT CTL XOR / 峰值操作率（op/cyc/SM） | 126.493 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT CTL XOR / single warp issue cyc per warp instr | 2.0011 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 转换单元 / 指令 / CVT E2M1X2 / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| 转换单元 / 指令 / CVT E2M1X2 / 峰值操作率（op/cyc/SM） | 53.357 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT E2M1X2 / single warp issue cyc per warp instr | 4.4207 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 转换单元 / 指令 / CVT E4M3X2 / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| 转换单元 / 指令 / CVT E4M3X2 / 峰值操作率（op/cyc/SM） | 53.357 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT E4M3X2 / single warp issue cyc per warp instr | 4.4207 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 转换单元 / 指令 / CVT E5M2X2 / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| 转换单元 / 指令 / CVT E5M2X2 / 峰值操作率（op/cyc/SM） | 53.357 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT E5M2X2 / single warp issue cyc per warp instr | 4.4207 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 转换单元 / 指令 / CVT F16X2 / 依赖时延（cyc） | null 无单标量，未确定 / 源投影没有单一数值 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 可构造的有效依赖未确认，检查编译器消链/CSE 及该项 measured_via。 |
| 转换单元 / 指令 / CVT F16X2 / 峰值操作率（op/cyc/SM） | 59.781 实测 / 每 SM 的峰值操作率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT F16X2 / single warp issue cyc per warp instr | 4.0011 实测 / 单 warp 独立发起的边际周期/warp 指令 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 转换单元 / 指令 / CVT RT BF16 / 依赖时延（cyc） | 24.0 实测 / 此探针依赖链的拟合量 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT RT BF16 / 峰值操作率（op/cyc/SM） | 31.99 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT RT BF16 / single warp issue cyc per warp instr | 12.5012 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 转换单元 / 指令 / CVT RT F16 / 依赖时延（cyc） | 10.0 实测 / 此探针依赖链的拟合量 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT RT F16 / 峰值操作率（op/cyc/SM） | 113.722 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT RT F16 / single warp issue cyc per warp instr | 2.0197 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |
| 转换单元 / 指令 / CVT RT S32 / 依赖时延（cyc） | 24.0 实测 / 此探针依赖链的拟合量 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT RT S32 / 峰值操作率（op/cyc/SM） | 31.995 实测 / 按此探针定义的操作/SM | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 |
| 转换单元 / 指令 / CVT RT S32 / single warp issue cyc per warp instr | 12.5012 实测 / 独立探针操作的单 warp 发起斜率 | 单 CTA/SM，clock64，全探针扫 ILP1–64、warp1–32 和依赖长度1–8。 逐格查 SASS 与 NCU 管线。 具体档位见单项字段。 单 warp 改独立累加器数取每轮时钟对累加器数的斜率，单项未给完整拟合时不补。 |

cvt.f32.bf16 的展开可看 SASS。相同表的 BF16 2 B/元素、无 scale，在该连续读输入测 6704.85 GB/s。不能由格式带宽反推单条 CVT 延迟。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| cvt quant | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| cvt quant | 覆盖窄化/舍入、打包、块级 scale、吞吐和量化误差。 [CUDA 13.2, ncu 2026.1]，[13.2, 2026.1] |
| cvt quant | 量化页未独自搭建完整 FP8/FP4 GEMM，消费端正确性引用 TCGEN 的对应记录。 [4096/4096, 16384/16384] |
| cvt quant | K512 的量化占比小于 0.2% 是估算和独立核对，仍缺真实融合尾声分段计时。 [<0.2%, 512] |
| cvt quant | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

[E20014 cvt quant · 助记符、SASS 与时间窗](#cvt-quant-variants) · [E20025 format xbytes · 测量与输入条件](../memory/E20025-packed-payload-scale-and-transfer-bytes.md#format-xbytes-conditions)

<a id="cvt-quant-variants"></a>

## cvt quant · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `cvt.f32.bf16` | SHF.L.U32 | 作者判读 correctness=pass [verdict] |
| `cvt.rn.bf16.f32` | F2FP | 作者判读 correctness=pass [verdict] |
| `cvt.rn.bf16x2.f32` | F2FP.PACK_AB | throughput=2.57 x-vs-scalar [x-vs-scalar] |
| `cvt.rn.satfinite.e2m1x2.f32` | F2FP | 作者判读 correctness=pass [verdict] |
| `cvt.rn.satfinite.e4m3x2.f32` | F2FP | 作者判读 correctness=pass [verdict] |
| `cvt.rp.satfinite.ue8m0x2.f32` | F2FP | 作者判读 correctness=pass [verdict] |
| `cvt.rs.bf16x2.f32` | F2FP.RS | 作者判读 correctness=pass [verdict] |
| `redux.sync.max.abs.f32` | CREDUX.MAXABS.F32 | 作者判读 correctness=pass [verdict] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `cvt.f32.bf16` · `SHF.L.U32` | 作者判读 correctness pass | random+host-ref · 独立试验 · cuobjdump-SASS · BF16 到 FP32 由 SHF 左移 16 位完成 |
| `cvt.rn.bf16.f32` · `F2FP` | 作者判读 correctness pass | random+host-ref · 独立试验 · random bit-exact vs host · 最近偶舍入 BF16 在百万随机样本对齐标量与向量，回扩 FP32 无损 |
| `cvt.rn.bf16x2.f32` · `F2FP.PACK_AB` | 实测 throughput 2.57 x-vs-scalar | clock64 · 独立试验 · microbench · BF16x2 的元素吞吐约为标量的 2.57 倍 |
| `cvt.rn.satfinite.e2m1x2.f32` · `F2FP` | 作者判读 correctness pass | random+host-ref · 独立试验 · random bit-exact · FP4 E2M1 的幅值为 0、0.5、1、1.5、2、3、4、6，字节低四位为逻辑元素 0，对 PTX 的 dst,a,b 取 b |
| `cvt.rn.satfinite.e4m3x2.f32` · `F2FP` | 作者判读 correctness pass | random+host-ref · 独立试验 · random bit-exact · E4M3/E5M2 最大有限值分别 448/57344，最小次正规分别 2^-9/2^-16，饱和最近舍入通过随机对照 |
| `cvt.rp.satfinite.ue8m0x2.f32` · `F2FP` | 作者判读 correctness pass | random+host-ref · 独立试验 · random bit-exact + neg-control · ue8m0 值为 2^(code-127)，RP/RZ 对参考一致，91.6 万样本结果有别，饱和上限 2^127 · ptxas-legality · ue8m0 只通过 RZ/RP，RN 在所测汇编器被拒 |
| `cvt.rs.bf16x2.f32` · `F2FP.RS` | 作者判读 correctness pass | random+host-ref · 独立试验 · statistical (sr_stats) · 随机舍入往上取整概率随剩余小数比例变化，2^20 样本均值误差约 1e-6 · microbench · 含随机位生成的 SR 比 RN 向量路径慢约 20%，转换本身各用单条 F2FP |
| `redux.sync.max.abs.f32` · `CREDUX.MAXABS.F32` | 作者判读 correctness pass | random+host-ref · 独立试验 · random bit-exact + SASS · sm_103a 的 max.abs.f32 用一条 CREDUX，fabs 位串再 u32 reduction 也对齐参考 |

<a id="cvt-quant"></a>

## CVT.QUANT

按源类型、舍入模式和输出编码选变体，打包两个元素时同时查看每指令与每元素分母。

<a id="cvt-quant-assembly-targets"></a>

## CVT.QUANT.ASSEMBLY.TARGETS

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `cvt.f32.bf16 r0, h1;`<br>exact form | rc=0 · 0040: SHF.L.U32 R5, R0, 0x10, RZ | rc=0 · 0040: SHF.L.U32 R5, R0, 0x10, RZ | rc=0 · 0040: SHF.L.U32 R5, R0, 0x10, RZ |
| `cvt.rn.bf16.f32 h0, r1;`<br>exact form | rc=0 · 0040: F2FP.BF16.F32.PACK_AB R0, RZ, UR6 | rc=0 · 0040: F2FP.BF16.F32.PACK_AB R0, RZ, UR6 | rc=0 · 0040: F2FP.BF16.F32.PACK_AB R0, RZ, UR6 |
| `cvt.rn.satfinite.e2m1x2.f32 u, r1, r2; mov.b16 h0, {u,u};`<br>exact form | rc=255 · Feature 'cvt.e2m1x2.f32' not supported on .target 'sm_103' | rc=0 · 0040: F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C R0, R4, R5, RZ &#124; 0050: LOP3.LUT R5, R0, 0xff, RZ, 0xc0, !PT &#124; 0060: PRMT R5, R0, 0x6540, R5 | rc=0 · 0040: F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C R0, R4, R5, RZ &#124; 0050: LOP3.LUT R5, R0, 0xff, RZ, 0xc0, !PT &#124; 0060: PRMT R5, R0, 0x6540, R5 |
| `cvt.rn.satfinite.e4m3x2.f32 h0, r1, r2;`<br>exact form | rc=0 · 0040: F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C R5, R4, R5, RZ | rc=0 · 0040: F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C R5, R4, R5, RZ | rc=0 · 0040: F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C R5, R4, R5, RZ |
| `cvt.rp.satfinite.ue8m0x2.f32 h0, r1, r2;`<br>exact form | rc=255 · Instruction 'cvt with .ue8m0x2' not supported on .target 'sm_103' | rc=0 · 0040: F2FP.SATFINITE.E8.F32.PACK_AB_MERGE_C.RP R5, R4, R5, RZ | rc=0 · 0040: F2FP.SATFINITE.E8.F32.PACK_AB_MERGE_C.RP R5, R4, R5, RZ |
| `cvt.rs.bf16x2.f32 r0, r1,r2,r3;`<br>exact form | rc=255 · Feature '.rs' not supported on .target 'sm_103' | rc=255 · Feature '.rs' not supported on .target 'sm_103f' | rc=0 · 0050: F2FP.BF16.F32.PACK_AB.RS R4, R4, R5, UR6 |
| `redux.sync.max.abs.f32 r0,r1,0xffffffff;`<br>exact form | rc=255 · Instruction 'redux.f32' not supported on .target 'sm_103' | rc=0 · 0040: CREDUX.MAXABS.F32 UR6, R0 | rc=0 · 0040: CREDUX.MAXABS.F32 UR6, R0 |

<a id="cvt-quant-machine-code"></a>

## cvt quant · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| FP32 窄化的 F2FP 通过格式、打包和舍入位区分变体 | SASS 静态检查，cuobjdump-SASS |
| BF16 到 FP32 由 SHF 左移 16 位完成 | SASS 静态检查，cuobjdump-SASS |
| 整数压缩用 I2IP，FP4 字节拼装另用 LOP3/PRMT | SASS 静态检查，cuobjdump-SASS |
| 从 FP32 到列出的 FP8/FP6/FP4/指数格式须 satfinite，BF16/F16 可省 | 编译可接受性，ptxas-legality |
| 作者列举各打包目标寄存器宽度，含 E2M1x2 使用 b8、FP6x2 使用 b16，BF16x2/F16x2 的 b16 记述需按 PTX 复核 | 编译可接受性，ptxas/probe |
| 随机舍入支持带随机位的 packed x2/x4 形式，标量 BF16 形式被拒 | SASS 静态检查、编译可接受性，ptxas/SASS |
| cvt.pack.sat 可将两个 s32 压成 s8/u8/s4/u4 并与第三个寄存器合并 | SASS 静态检查，SASS |
| 所试 E4M3x2、BF16x2 形式可把 ReLU 融入转换 | 编译可接受性，ptxas |
| sm_103a 的 max.abs.f32 用一条 CREDUX，fabs 位串再 u32 reduction 也对齐参考 | SASS 静态检查、随机输入/种子、逐元素/位对照，random bit-exact + SASS · [one warp] |
| ue8m0 只通过 RZ/RP，RN 在所测汇编器被拒 | 编译可接受性，ptxas-legality |
| 量化尾声从 TMEM 提取累加器，经单 F2FP 后写出 | SASS 静态检查，analysis + SASS |
| MERGE_C 把结果装入目标字节位，FP4 每字节含两元素 | SASS 静态检查，SASS/analysis |
| 13.0/13.2 的 17 条转换 SASS 相同，12.9 需 PTX≥8.8，在 FP4 解包的字节选择上有差异 | SASS 静态检查，cuobjdump-SASS cross-version |

<a id="cvt-quant-operands-and-participants"></a>

## cvt quant · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 最近偶舍入 BF16 在百万随机样本对齐标量与向量，回扩 FP32 无损 | 随机输入/种子、host/CPU 参考、逐元素/位对照，random bit-exact vs host · [N=2] |
| 四种 BF16 舍入各对 CPU 无失配，不同舍入在 1048447/1048576 输入上出现分歧 | 随机输入/种子、逐元素/位对照、负对照，random bit-exact + neg-control · [N=2] |
| E4M3/E5M2 最大有限值分别 448/57344，最小次正规分别 2^-9/2^-16，饱和最近舍入通过随机对照 | 随机输入/种子、逐元素/位对照，random bit-exact · [N=2] |
| 有限输入溢出时 satfinite 输出有限端点 | 随机输入/种子、逐元素/位对照，random bit-exact |
| 两种 FP6 的 x2 窄化都通过百万次对照，每字节取低六位，所有码有限 | 随机输入/种子、逐元素/位对照，random bit-exact · [N=2] |
| FP4 E2M1 的幅值为 0、0.5、1、1.5、2、3、4、6，字节低四位为逻辑元素 0，对 PTX 的 dst,a,b 取 b | 随机输入/种子、逐元素/位对照，random bit-exact · [N=2] |
| 近似倒数最大相对误差 1.19e-7，可用于乘倒数路径 | 随机输入/种子、host/CPU 参考，random vs host |
| ue8m0 值为 2^(code-127)，RP/RZ 对参考一致，91.6 万样本结果有别，饱和上限 2^127 | 随机输入/种子、逐元素/位对照、负对照，random bit-exact + neg-control · [N=2] |
| MXF4 配 block32、ue8m0、scale_vec 2X 的 SNR 约 18.77 dB | roundtrip-SNR |
| NVFP4 配 block16、ue4m3、张量级 FP32 scale 的 SNR 约 20.44 dB | roundtrip-SNR |
| 固定 E8M0，块长 8/16/32/64/128/256 的 SNR 依次 18.99/18.63/18.13/17.35/15.23/13.10 dB | 参数扫量，roundtrip-SNR sweep |
| 三种种子的块幅值负对照中，正确逐块、单 scale、打乱布局约 18.7、12.0、0.56 dB | 负对照，neg-control |
| 随机舍入往上取整概率随剩余小数比例变化，2^20 样本均值误差约 1e-6 | statistical (sr_stats) · [K=2] |
| 反复累加小于半 ULP 的增量时最近舍入停滞，随机舍入保留统计期望 | statistical |
| 含随机位生成的 SR 比 RN 向量路径慢约 20%，转换本身各用单条 F2FP | microbench |
| 各形态整卡 GElem/s 为 E4M3 pack4 15575、s8 pack 13499、BF16x2 11838、E4M3x2 10982、随机 BF16x2 9447、E2M1x2 7366、BF16 4601 | microbench (anti-DCE sink) |
| 转换探针 NCU 计算利用约 88%，DRAM 近零 | NCU 计数器，ncu-SOL |
| MoE 中间量化对 FP32 参照的相对误差 BF16 0.17%、逐行 FP8 2.6%、block16 FP4 9.5% | 随机输入/种子，random weights/activations vs fp32 |
| K512 的融合样例中量化计算占比低于 0.2% | NCU 计数器、分析/估计，estimate + ncu microbench · [K=512] |
| 逐行 E4M3 在按 amax 缩放时 SNR 31.53 dB，过大 1e4 倍降至 0，过小 1e-4 倍为 22.74 dB | 参数扫量，SNR sweep (precision_modes) |
| 正态逐行缩放的 E4M3/E5M2 SNR 分别约 31.6/25.7 dB | roundtrip-SNR |
| BF16 与 F32 指数宽相同，源称有限 F32 不溢出，接近最大值的舍入边界须另核 | analysis/probe |
| FP8/FP4 从 FP32 的形态有强制饱和，次正规数可保留 | probe |
| f8f6f4、mxf8f6f4 用 K32，后者带 block32，mxf4 和 mxf4nvf4 用 K64，分别配 block32/16 | cvt output + cite (tcgen05 MMA experiments) |
| scale 位于 TMEM，SF 标识来自地址高位，idesc bit23 选 UE8M0/UE4M3，每行四个 K 块占一字 | cite (tcgen05 MMA experiments) |

<a id="cvt-quant-issue-rate"></a>

## cvt quant · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| BF16x2 的元素吞吐约为标量的 2.57 倍 | microbench |
| 按 TC 上限估 FP8、FP4 可达 BF16 的约 2/4 倍，被引 FP8 记录为 64 cyc/mma | 分析/估计，estimate + cite (tcgen05 MMA experiments) · 估算/外推 |

<a id="cvt-quant-independent-controls"></a>

## CVT.QUANT.INDEPENDENT.CONTROLS

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `cvt.f32.bf16` | 本地为 SHF.L.U32 左移，外援 SHF.L.W.U32.HI 的寄存器依赖有不同后缀/输入，不能给这个转换赋时。 |
| `cvt.rn.bf16.f32` | 本地 0x40 与作者实测同 F2FP.BF16.F32.PACK_AB，作者两卡 4/4 cycles，单 warp U 依赖 slope，另有四 warp/SMSP 独立链 interval。 可写这个机器指令/窗口，缺 的原时长。 |
| `cvt.rn.satfinite.e2m1x2.f32` | 实测 BF16.PACK_AB，本地 E2M1 双输入、satfinite、MERGE_C 还附带结果整理，须另测。 |
| `cvt.rn.satfinite.e4m3x2.f32` | 该外援是 BF16，不能为 E4M3.PACK_AB_MERGE_C 的饱和转换测时。 |
| `cvt.rp.satfinite.ue8m0x2.f32` | 实测试为 UE8M0 的 .RP，作者 BF16 测时和 DSL 的 scale 选择各回答不同问题。 |
| `cvt.rs.bf16x2.f32` | 该变体需随机位/双输入和 .RS，BF16 的定型依赖链无相同舍入/熵参数。 |
| `redux.sync.max.abs.f32` | CREDUX.MAXABS.F32 对照另一助记符 CREDUX.MAX.F32。 吞吐及 单链 31 cyc 留给无 abs 原变体。 |

<a id="cvt-bf16x2"></a>

## CVT.BF16X2

原标签命名被测转换，回边含打包指令和消费结果的指令。 该工况的静态回边为 8 条，其中包括 `F2FP.BF16.F32.PACK_AB ×1, IMAD.MOV.U32 ×1, LOP3.LUT ×2, VIADD ×1`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=cvt/format-unit，被测指令=CVT_BF16X2，格式=fp32→bf16x2，谓词=all-32-lane，GPU=1。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_BF16X2 · 汇总工况 · CVT_BF16X2 · 未给定计时起止，阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit)，共跑=exclusive | 依赖链斜率=0.0 cyc/op，循环截距=25.01 cyc，拟合 R²=0.27826 R²，依赖长度4→25.0104 cyc/iter，依赖长度8→25.0104 cyc/iter，依赖长度16→25.0096 cyc/iter，依赖长度32→25.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 8；回边目标指令 (条) = 1；期望目标指令 (条) = 32；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×1, IMAD.MOV.U32×1, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1；未通过回边目标指令核对 |

固定条件：未给定计时起止，实测，CVT_BF16X2，共跑=exclusive，阶段=ilp。

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 28.052；元素率 (elem/cyc/SM) = 28.052；单 warp 占用 (cyc/unit/warp) = 4.5629；回边均摊 (cyc/loop-instr) = 2.0859 | 每线程寄存器 (reg32/thread) = 44；每块线程数 (count) = 64；全块寄存器 (reg32) = 2816；回边指令数 (条) = 70；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×32, IMAD.MOV.U32×1, LOP3.LUT×33, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=16，依赖=all-independent | 操作率 (op/cyc/SM) = 24.974；元素率 (elem/cyc/SM) = 24.974；单 warp 占用 (cyc/unit/warp) = 5.1254；回边均摊 (cyc/loop-instr) = 2.1581 | 每线程寄存器 (reg32/thread) = 31；每块线程数 (count) = 64；全块寄存器 (reg32) = 1984；回边指令数 (条) = 38；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×16, IMAD.MOV.U32×1, LOP3.LUT×17, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 14.222；元素率 (elem/cyc/SM) = 14.222；单 warp 占用 (cyc/unit/warp) = 9.0004；回边均摊 (cyc/loop-instr) = 2.5715 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 64；全块寄存器 (reg32) = 1280；回边指令数 (条) = 14；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×4, IMAD.MOV.U32×1, LOP3.LUT×5, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=4，依赖=all-independent | 操作率 (op/cyc/SM) = 7.111；元素率 (elem/cyc/SM) = 7.111；单 warp 占用 (cyc/unit/warp) = 9.0004；回边均摊 (cyc/loop-instr) = 2.5715 | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 14；回边目标指令 (条) = 4；期望目标指令 (条) = 4；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×4, IMAD.MOV.U32×1, LOP3.LUT×5, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 10.239；元素率 (elem/cyc/SM) = 10.239；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 2.2729 | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 32；全块寄存器 (reg32) = 768；回边指令数 (条) = 22；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×8, IMAD.MOV.U32×1, LOP3.LUT×9, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 4.741；元素率 (elem/cyc/SM) = 4.741；单 warp 占用 (cyc/unit/warp) = 13.5004；回边均摊 (cyc/loop-instr) = 2.7001 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 10；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×2, IMAD.MOV.U32×1, LOP3.LUT×3, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 29.89；元素率 (elem/cyc/SM) = 29.89；单 warp 占用 (cyc/unit/warp) = 4.2824；回边均摊 (cyc/loop-instr) = 2.0453 | 每线程寄存器 (reg32/thread) = 79；每块线程数 (count) = 64；全块寄存器 (reg32) = 5056；回边指令数 (条) = 134；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×64, IMAD.MOV.U32×1, LOP3.LUT×65, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=32，依赖=all-independent | 操作率 (op/cyc/SM) = 14.026；元素率 (elem/cyc/SM) = 14.026；单 warp 占用 (cyc/unit/warp) = 4.5629；回边均摊 (cyc/loop-instr) = 2.0859 | 每线程寄存器 (reg32/thread) = 44；每块线程数 (count) = 32；全块寄存器 (reg32) = 1408；回边指令数 (条) = 70；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×32, IMAD.MOV.U32×1, LOP3.LUT×33, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=2，依赖=all-independent | 操作率 (op/cyc/SM) = 9.481；元素率 (elem/cyc/SM) = 9.481；单 warp 占用 (cyc/unit/warp) = 13.5004；回边均摊 (cyc/loop-instr) = 2.7001 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 64；全块寄存器 (reg32) = 1408；回边指令数 (条) = 10；回边目标指令 (条) = 2；期望目标指令 (条) = 2；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×2, IMAD.MOV.U32×1, LOP3.LUT×3, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 14.944；元素率 (elem/cyc/SM) = 14.944；单 warp 占用 (cyc/unit/warp) = 4.2827；回边均摊 (cyc/loop-instr) = 2.0455 | 每线程寄存器 (reg32/thread) = 79；每块线程数 (count) = 32；全块寄存器 (reg32) = 2528；回边指令数 (条) = 134；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×64, IMAD.MOV.U32×1, LOP3.LUT×65, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=1，依赖=single-chain | 操作率 (op/cyc/SM) = 5.12；元素率 (elem/cyc/SM) = 5.12；单 warp 占用 (cyc/unit/warp) = 25.0004；回边均摊 (cyc/loop-instr) = 3.125 | 每线程寄存器 (reg32/thread) = 18；每块线程数 (count) = 64；全块寄存器 (reg32) = 1152；回边指令数 (条) = 8；回边目标指令 (条) = 1；期望目标指令 (条) = 1；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×1, IMAD.MOV.U32×1, LOP3.LUT×2, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=64，掩码=0x3，活动 warp=[0, 1]，调度器=[0, 1]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 20.479；元素率 (elem/cyc/SM) = 20.479；单 warp 占用 (cyc/unit/warp) = 6.2504；回边均摊 (cyc/loop-instr) = 2.2729 | 每线程寄存器 (reg32/thread) = 24；每块线程数 (count) = 64；全块寄存器 (reg32) = 1536；回边指令数 (条) = 22；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×8, IMAD.MOV.U32×1, LOP3.LUT×9, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 独立累加器数扫描 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=16，依赖=all-independent | 操作率 (op/cyc/SM) = 12.487；元素率 (elem/cyc/SM) = 12.487；单 warp 占用 (cyc/unit/warp) = 5.1254；回边均摊 (cyc/loop-instr) = 2.1581 | 每线程寄存器 (reg32/thread) = 31；每块线程数 (count) = 32；全块寄存器 (reg32) = 992；回边指令数 (条) = 38；回边目标指令 (条) = 16；期望目标指令 (条) = 16；静态回边：BRA.U×1, F2FP.BF16.F32.PACK_AB×16, IMAD.MOV.U32×1, LOP3.LUT×17, UIADD3×1, UISETP.NE.U32.AND×1, VIADD×1 |
| CVT_BF16X2 · 混合负载 · CVT_BF16X2 · 未给定计时起止，实测 · 线程=128，掩码=0xe，活动 warp=[1, 2, 3]，调度器=[1, 2, 3]，独立累加器=8，依赖=all-independent，共跑=with FFMA (A1s0_B3s123)，阶段=coex | 操作率=30.715 op/cyc/SM，单 warp 占用=6.2509 cyc/unit/warp，共跑 solo_cyc_per_unit=6.2509 cyc/unit，共跑 coex_cyc_per_unit=6.2509 cyc/unit，共跑 degradation_x=1.0 ratio，共跑 solo_op_per_cyc_sm=30.715 op/cyc/SM，共跑 coex_op_per_cyc_sm=30.715 op/cyc/SM，共跑 window_overlap=1.0 ratio，共跑 summed_vs_best_solo=1.3623311085788703 ratio | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 128；全块寄存器 (reg32) = 3584 |

共同值：启动资源/spill_bytes = 0 B。

<a id="cvt-bf16x2-missing-fields"></a>

## cvt bf16x2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| CVT_BF16X2 | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 1 |
| CVT_BF16X2 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 13 |
| CVT_BF16X2 | cyc_per_loop_instr、elem_per_cyc_sm、latency_cyc、pct_of_structural_limit、sass/confirmed、共存/neutral_control_x、共存/over_control_x 为 null | 1 |

<a id="cvt-ctl-xor"></a>

## CVT.CTL.XOR

XOR 对照用于衡量控制序列开销，下面的目标 SASS 是 LOP3.LUT。 该工况的静态回边为 11 条，其中包括 `LOP3.LUT ×8`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=cvt/format-unit，被测指令=CVT_CTL_XOR，格式=int32(control)，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_CTL_XOR · 汇总工况 · CVT_CTL_XOR · 实测，接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 126.493；元素率 (elem/cyc/SM) = 126.493；单 warp 占用 (cyc/unit/warp) = 16.1906；回边均摊 (cyc/loop-instr) = 11.775 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 11；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, LOP3.LUT×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_CTL_XOR · 汇总工况 · CVT_CTL_XOR · 实测，斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 29.668；元素率 (elem/cyc/SM) = 29.668；单 warp 占用 (cyc/unit/warp) = 2.0011；回边均摊 (cyc/loop-instr) = 2.0606；独立链斜率=2.0011 cyc/warp-instr，拟合截距=9.993 cyc，拟合 R²=1.0 R²，独立累加器8→26.0032 cyc/iter，独立累加器16→42.0064 cyc/iter，独立累加器32→74.032 cyc/iter，独立累加器64→138.0608 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 32；全块寄存器 (reg32) = 2368；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, LOP3.LUT×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_CTL_XOR · 汇总工况 · CVT_CTL_XOR · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 118.671；元素率 (elem/cyc/SM) = 118.671；单 warp 占用 (cyc/unit/warp) = 2.1572；回边均摊 (cyc/loop-instr) = 2.0606 | 每线程寄存器 (reg32/thread) = 74；每块线程数 (count) = 128；全块寄存器 (reg32) = 9472；回边指令数 (条) = 67；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, LOP3.LUT×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_CTL_XOR · 汇总工况 · CVT_CTL_XOR · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 拟合 R²=0.83768 R²，依赖链斜率=0.0001 cyc/op，循环截距=23.009 cyc，依赖长度4→23.0096 cyc/iter，依赖长度8→23.0096 cyc/iter，依赖长度16→23.0096 cyc/iter，依赖长度32→23.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 32；全块寄存器 (reg32) = 704；回边指令数 (条) = 4；回边目标指令 (条) = 1；期望目标指令 (条) = 32；静态回边：BRA.U×1, LOP3.LUT×1, UIADD3×1, UISETP.NE.U32.AND×1；未通过回边目标指令核对 |

共同值：启动资源/spill_bytes = 0 B。

<a id="cvt-ctl-xor-missing-fields"></a>

## cvt ctl xor · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| CVT_CTL_XOR | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| CVT_CTL_XOR | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 1 |

<a id="cvt-e2m1x2"></a>

## CVT.E2M1X2

原标签命名被测转换，回边另含打包辅助与结果消费。 该工况的静态回边为 228 条，其中包括 `F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C ×64, HFMA2 ×7, IMAD.MOV.U32 ×50, IMAD.U32 ×27, LOP3.LUT ×64, MOV ×10, ULOP3.LUT ×1, UMOV ×1`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=cvt/format-unit，被测指令=CVT_E2M1X2，格式=fp32→fp4e2m1x2，依赖=all-independent，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_E2M1X2 · 汇总工况 · CVT_E2M1X2 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64 | 操作率 (op/cyc/SM) = 53.357；元素率 (elem/cyc/SM) = 53.357；单 warp 占用 (cyc/unit/warp) = 4.7979；回边均摊 (cyc/loop-instr) = 1.3468 | 每线程寄存器 (reg32/thread) = 95；每块线程数 (count) = 128；全块寄存器 (reg32) = 12160；回边指令数 (条) = 228；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C×64, HFMA2×7, IMAD.MOV.U32×50, IMAD.U32×27, LOP3.LUT×64, MOV×10, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |
| CVT_E2M1X2 · 汇总工况 · CVT_E2M1X2 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8 | 操作率 (op/cyc/SM) = 49.99；元素率 (elem/cyc/SM) = 49.99；单 warp 占用 (cyc/unit/warp) = 40.9685；回边均摊 (cyc/loop-instr) = 8.8581 | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 1024；全块寄存器 (reg32) = 28672；回边指令数 (条) = 37；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C×8, IMAD.MOV.U32×8, IMAD.U32×7, LOP3.LUT×8, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |
| CVT_E2M1X2 · 汇总工况 · CVT_E2M1X2 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64 | 操作率 (op/cyc/SM) = 13.339；元素率 (elem/cyc/SM) = 13.339；单 warp 占用 (cyc/unit/warp) = 4.4207；回边均摊 (cyc/loop-instr) = 1.3468；独立链斜率=4.4207 cyc/warp-instr，拟合截距=20.901 cyc，拟合 R²=0.99476 R²，独立累加器8→55.0032 cyc/iter，独立累加器16→100.0064 cyc/iter，独立累加器32→152.0128 cyc/iter，独立累加器64→307.0656 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 95；每块线程数 (count) = 32；全块寄存器 (reg32) = 3040；回边指令数 (条) = 228；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.SATFINITE.E2M1.F32.PACK_AB_MERGE_C×64, HFMA2×7, IMAD.MOV.U32×50, IMAD.U32×27, LOP3.LUT×64, MOV×10, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="cvt-e2m1x2-missing-fields"></a>

## cvt e2m1x2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| CVT_E2M1X2 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |

<a id="cvt-e4m3x2"></a>

## CVT.E4M3X2

原标签命名被测转换，回边另含打包辅助与结果消费。 该工况的静态回边为 228 条，其中包括 `F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C ×64, HFMA2 ×7, IMAD.MOV.U32 ×50, IMAD.U32 ×27, LOP3.LUT ×64, MOV ×10, ULOP3.LUT ×1, UMOV ×1`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=cvt/format-unit，被测指令=CVT_E4M3X2，格式=fp32→fp8e4m3x2，依赖=all-independent，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_E4M3X2 · 汇总工况 · CVT_E4M3X2 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64 | 操作率 (op/cyc/SM) = 53.357；元素率 (elem/cyc/SM) = 53.357；单 warp 占用 (cyc/unit/warp) = 4.7979；回边均摊 (cyc/loop-instr) = 1.3468 | 每线程寄存器 (reg32/thread) = 95；每块线程数 (count) = 128；全块寄存器 (reg32) = 12160；回边指令数 (条) = 228；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C×64, HFMA2×7, IMAD.MOV.U32×50, IMAD.U32×27, LOP3.LUT×64, MOV×10, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |
| CVT_E4M3X2 · 汇总工况 · CVT_E4M3X2 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8 | 操作率 (op/cyc/SM) = 50.0；元素率 (elem/cyc/SM) = 50.0；单 warp 占用 (cyc/unit/warp) = 40.9598；回边均摊 (cyc/loop-instr) = 8.8562 | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 1024；全块寄存器 (reg32) = 28672；回边指令数 (条) = 37；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C×8, IMAD.MOV.U32×8, IMAD.U32×7, LOP3.LUT×8, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |
| CVT_E4M3X2 · 汇总工况 · CVT_E4M3X2 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64 | 操作率 (op/cyc/SM) = 13.339；元素率 (elem/cyc/SM) = 13.339；单 warp 占用 (cyc/unit/warp) = 4.4207；回边均摊 (cyc/loop-instr) = 1.3468；独立链斜率=4.4207 cyc/warp-instr，拟合截距=20.901 cyc，拟合 R²=0.99476 R²，独立累加器8→55.0032 cyc/iter，独立累加器16→100.0064 cyc/iter，独立累加器32→152.0128 cyc/iter，独立累加器64→307.0656 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 95；每块线程数 (count) = 32；全块寄存器 (reg32) = 3040；回边指令数 (条) = 228；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.SATFINITE.E4M3.F32.PACK_AB_MERGE_C×64, HFMA2×7, IMAD.MOV.U32×50, IMAD.U32×27, LOP3.LUT×64, MOV×10, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="cvt-e4m3x2-missing-fields"></a>

## cvt e4m3x2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| CVT_E4M3X2 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |

<a id="cvt-e5m2x2"></a>

## CVT.E5M2X2

原标签命名被测转换，回边另含打包辅助与结果消费。 该工况的静态回边为 10 条，其中包括 `F2FP.SATFINITE.E5M2.F32.PACK_AB_MERGE_C ×1, IMAD.U32 ×1, LOP3.LUT ×2, ULOP3.LUT ×1, UMOV ×1`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=cvt/format-unit，被测指令=CVT_E5M2X2，格式=fp32→fp8e5m2x2，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_E5M2X2 · 汇总工况 · CVT_E5M2X2 · 阻塞或无有效目标数，回边的目标指令被折叠，伪吞吐无效 · 受阻 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 依赖链斜率=0.0 cyc/op，循环截距=33.01 cyc，拟合 R²=0.27826 R²，依赖长度4→33.0104 cyc/iter，依赖长度8→33.0104 cyc/iter，依赖长度16→33.0096 cyc/iter，依赖长度32→33.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 10；回边目标指令 (条) = 1；期望目标指令 (条) = 32；静态回边：BRA.U×1, F2FP.SATFINITE.E5M2.F32.PACK_AB_MERGE_C×1, IMAD.U32×1, LOP3.LUT×2, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1；未通过回边目标指令核对 |
| CVT_E5M2X2 · 汇总工况 · CVT_E5M2X2 · 实测 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 53.357；元素率 (elem/cyc/SM) = 53.357；单 warp 占用 (cyc/unit/warp) = 4.7979；回边均摊 (cyc/loop-instr) = 1.3468 | 每线程寄存器 (reg32/thread) = 95；每块线程数 (count) = 128；全块寄存器 (reg32) = 12160；回边指令数 (条) = 228；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.SATFINITE.E5M2.F32.PACK_AB_MERGE_C×64, HFMA2×7, IMAD.MOV.U32×50, IMAD.U32×27, LOP3.LUT×64, MOV×10, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |
| CVT_E5M2X2 · 汇总工况 · CVT_E5M2X2 · 实测，斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 13.339；元素率 (elem/cyc/SM) = 13.339；单 warp 占用 (cyc/unit/warp) = 4.4207；回边均摊 (cyc/loop-instr) = 1.3468；拟合 R²=0.99476 R²，独立链斜率=4.4207 cyc/warp-instr，拟合截距=20.901 cyc，独立累加器8→55.0032 cyc/iter，独立累加器16→100.0064 cyc/iter，独立累加器32→152.0128 cyc/iter，独立累加器64→307.0656 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 95；每块线程数 (count) = 32；全块寄存器 (reg32) = 3040；回边指令数 (条) = 228；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.SATFINITE.E5M2.F32.PACK_AB_MERGE_C×64, HFMA2×7, IMAD.MOV.U32×50, IMAD.U32×27, LOP3.LUT×64, MOV×10, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |
| CVT_E5M2X2 · 汇总工况 · CVT_E5M2X2 · 实测，接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 50.0；元素率 (elem/cyc/SM) = 50.0；单 warp 占用 (cyc/unit/warp) = 40.9598；回边均摊 (cyc/loop-instr) = 8.8562 | 每线程寄存器 (reg32/thread) = 28；每块线程数 (count) = 1024；全块寄存器 (reg32) = 28672；回边指令数 (条) = 37；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, F2FP.SATFINITE.E5M2.F32.PACK_AB_MERGE_C×8, IMAD.MOV.U32×8, IMAD.U32×7, LOP3.LUT×8, UIADD3×2, UISETP.NE.U32.AND×1, ULOP3.LUT×1, UMOV×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="cvt-e5m2x2-missing-fields"></a>

## cvt e5m2x2 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| CVT_E5M2X2 | coexist_degradation、cyc_per_loop_instr、elem_per_cyc_sm、issue_occupancy_cyc_per_unit_per_warp、latency_cyc、pct_of_structural_limit、throughput_op_per_cyc_sm 为 null | 1 |
| CVT_E5M2X2 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |

<a id="cvt-rt-bf16"></a>

## CVT.RT.BF16

24.0 cyc/op 按往返过程的一步拟合，回边还有整数运算。 该工况的静态回边为 67 条，其中包括 `F2F.BF16.F32 ×32, IMAD.U32 ×19, SHF.L.U32 ×13`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=cvt/format-unit，被测指令=CVT_RT_BF16，格式=fp32<→bf16，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_RT_BF16 · 汇总工况 · CVT_RT_BF16 · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 2.649；元素率 (elem/cyc/SM) = 1.325；单 warp 占用 (cyc/unit/warp) = 24.1566；回边均摊 (cyc/loop-instr) = 11.5375；返回延迟=24.0 cyc，依赖链斜率=24.0 cyc/op，循环截距=5.012 cyc，拟合 R²=1.0 R²，依赖长度4→101.0116 cyc/iter，依赖长度8→197.012 cyc/iter，依赖长度16→389.0112 cyc/iter，依赖长度32→773.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 67；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, F2F.BF16.F32×32, IMAD.U32×19, SHF.L.U32×13, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_BF16 · 汇总工况 · CVT_RT_BF16 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 5.044；元素率 (elem/cyc/SM) = 2.522；单 warp 占用 (cyc/unit/warp) = 12.5012；回边均摊 (cyc/loop-instr) = 6.199；拟合 R²=1.0 R²，独立链斜率=12.5012 cyc/warp-instr，拟合截距=11.992 cyc，独立累加器8→112.004 cyc/iter，独立累加器16→212.008 cyc/iter，独立累加器32→412.032 cyc/iter，独立累加器64→812.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 82；每块线程数 (count) = 32；全块寄存器 (reg32) = 2624；回边指令数 (条) = 131；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2F.BF16.F32×64, IMAD.U32×40, SHF.L.U32×24, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_BF16 · 汇总工况 · CVT_RT_BF16 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 20.176；元素率 (elem/cyc/SM) = 10.088；单 warp 占用 (cyc/unit/warp) = 12.6886；回边均摊 (cyc/loop-instr) = 6.199 | 每线程寄存器 (reg32/thread) = 82；每块线程数 (count) = 128；全块寄存器 (reg32) = 10496；回边指令数 (条) = 131；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2F.BF16.F32×64, IMAD.U32×40, SHF.L.U32×24, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_BF16 · 汇总工况 · CVT_RT_BF16 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 31.99；元素率 (elem/cyc/SM) = 15.995；单 warp 占用 (cyc/unit/warp) = 64.019；回边均摊 (cyc/loop-instr) = 26.9554 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 19；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, F2F.BF16.F32×8, IMAD.U32×5, SHF.L.U32×3, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="cvt-rt-bf16-missing-fields"></a>

## cvt rt bf16 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| CVT_RT_BF16 | coexist_degradation、pct_of_structural_limit 为 null | 1 |
| CVT_RT_BF16 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |

<a id="cvt-rt-f16"></a>

## CVT.RT.F16

10.0 cyc/op 按往返的一步拟合，此链包含 F2FP.F16.F32.PACK_AB 和 HADD2.F32。 该工况的静态回边为 67 条，其中包括 `F2FP.F16.F32.PACK_AB ×32, HADD2.F32 ×32`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=cvt/format-unit，被测指令=CVT_RT_F16，格式=fp32<→fp16，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_RT_F16 · 汇总工况 · CVT_RT_F16 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 113.722；元素率 (elem/cyc/SM) = 56.861；单 warp 占用 (cyc/unit/warp) = 2.2511；回边均摊 (cyc/loop-instr) = 1.4553 | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 128；全块寄存器 (reg32) = 10368；回边指令数 (条) = 99；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.F16.F32.PACK_AB×32, HADD2.F32×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_F16 · 汇总工况 · CVT_RT_F16 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 105.018；元素率 (elem/cyc/SM) = 52.509；单 warp 占用 (cyc/unit/warp) = 19.5015；回边均摊 (cyc/loop-instr) = 10.4008 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 15；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, F2FP.F16.F32.PACK_AB×4, HADD2.F32×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_F16 · 汇总工况 · CVT_RT_F16 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 28.431；元素率 (elem/cyc/SM) = 14.215；单 warp 占用 (cyc/unit/warp) = 2.0197；回边均摊 (cyc/loop-instr) = 1.4553；独立链斜率=2.0197 cyc/warp-instr，拟合截距=14.688 cyc，拟合 R²=0.99998 R²，独立累加器8→31.004 cyc/iter，独立累加器16→47.008 cyc/iter，独立累加器32→79.0336 cyc/iter，独立累加器64→144.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 81；每块线程数 (count) = 32；全块寄存器 (reg32) = 2592；回边指令数 (条) = 99；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2FP.F16.F32.PACK_AB×32, HADD2.F32×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_F16 · 汇总工况 · CVT_RT_F16 · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 6.282；元素率 (elem/cyc/SM) = 3.141；单 warp 占用 (cyc/unit/warp) = 10.1879；回边均摊 (cyc/loop-instr) = 4.8659；拟合 R²=1.0 R²，返回延迟=10.0 cyc，依赖链斜率=10.0 cyc/op，循环截距=6.011 cyc，依赖长度4→46.0116 cyc/iter，依赖长度8→86.012 cyc/iter，依赖长度16→166.0112 cyc/iter，依赖长度32→326.0128 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 67；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, F2FP.F16.F32.PACK_AB×32, HADD2.F32×32, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="cvt-rt-f16-missing-fields"></a>

## cvt rt f16 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| CVT_RT_F16 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| CVT_RT_F16 | coexist_degradation、pct_of_structural_limit 为 null | 1 |

<a id="cvt-rt-s32"></a>

## CVT.RT.S32

24.0 cyc/op 包含从浮点到整数的 F2I.NTZ 和返回浮点的 I2FP.F32.S32。 该工况的静态回边为 67 条，其中包括 `F2I.NTZ ×32, I2FP.F32.S32 ×32`。

op/cyc/SM、elem/cyc/SM 与每 warp 的 cyc/unit 分母各自独立。 循环回边中的代价包括控制指令。

共同输入：执行单元=cvt/format-unit，被测指令=CVT_RT_S32，格式=fp32<→int32，共跑=exclusive，谓词=all-32-lane，GPU=1，阶段=table。

固定条件：未给定计时起止，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| CVT_RT_S32 · 汇总工况 · CVT_RT_S32 · 接近平稳吞吐 · 线程=1024，掩码=0xffffffff，活动 warp=[0…31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent | 操作率 (op/cyc/SM) = 31.995；元素率 (elem/cyc/SM) = 15.998；单 warp 占用 (cyc/unit/warp) = 64.009；回边均摊 (cyc/loop-instr) = 26.9512 | 每线程寄存器 (reg32/thread) = 22；每块线程数 (count) = 1024；全块寄存器 (reg32) = 22528；回边指令数 (条) = 19；回边目标指令 (条) = 8；期望目标指令 (条) = 8；静态回边：BRA.U×1, F2I.NTZ×8, I2FP.F32.S32×8, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_S32 · 汇总工况 · CVT_RT_S32 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 5.044；元素率 (elem/cyc/SM) = 2.522；单 warp 占用 (cyc/unit/warp) = 12.5012；回边均摊 (cyc/loop-instr) = 6.199；独立链斜率=12.5012 cyc/warp-instr，拟合截距=11.992 cyc，拟合 R²=1.0 R²，独立累加器8→112.004 cyc/iter，独立累加器16→212.008 cyc/iter，独立累加器32→412.032 cyc/iter，独立累加器64→812.0704 cyc/iter，物理下限=1.0 cyc/warp-instr | 每线程寄存器 (reg32/thread) = 82；每块线程数 (count) = 32；全块寄存器 (reg32) = 2624；回边指令数 (条) = 131；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2I.NTZ×64, I2FP.F32.S32×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_S32 · 汇总工况 · CVT_RT_S32 · 线程=128，掩码=0xf，活动 warp=[0, 1, 2, 3]，调度器=[0, 1, 2, 3]，独立累加器=64，依赖=all-independent | 操作率 (op/cyc/SM) = 20.176；元素率 (elem/cyc/SM) = 10.088；单 warp 占用 (cyc/unit/warp) = 12.6886；回边均摊 (cyc/loop-instr) = 6.199 | 每线程寄存器 (reg32/thread) = 82；每块线程数 (count) = 128；全块寄存器 (reg32) = 10496；回边指令数 (条) = 131；回边目标指令 (条) = 64；期望目标指令 (条) = 64；静态回边：BRA.U×1, F2I.NTZ×64, I2FP.F32.S32×64, UIADD3×1, UISETP.NE.U32.AND×1 |
| CVT_RT_S32 · 汇总工况 · CVT_RT_S32 · 依赖链 · 斜率估计 · 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) | 操作率 (op/cyc/SM) = 2.649；元素率 (elem/cyc/SM) = 1.325；单 warp 占用 (cyc/unit/warp) = 24.1566；回边均摊 (cyc/loop-instr) = 11.5375；拟合 R²=1.0 R²，返回延迟=24.0 cyc，依赖链斜率=24.0 cyc/op，循环截距=5.012 cyc，依赖长度4→101.0116 cyc/iter，依赖长度8→197.012 cyc/iter，依赖长度16→389.0112 cyc/iter，依赖长度32→773.0112 cyc/iter | 每线程寄存器 (reg32/thread) = 20；每块线程数 (count) = 32；全块寄存器 (reg32) = 640；回边指令数 (条) = 67；回边目标指令 (条) = 32；期望目标指令 (条) = 32；静态回边：BRA.U×1, F2I.NTZ×32, I2FP.F32.S32×32, UIADD3×1, UISETP.NE.U32.AND×1 |

共同值：启动资源/spill_bytes = 0 B。

<a id="cvt-rt-s32-missing-fields"></a>

## cvt rt s32 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| CVT_RT_S32 | coexist_degradation、latency_cyc、pct_of_structural_limit 为 null | 3 |
| CVT_RT_S32 | coexist_degradation、pct_of_structural_limit 为 null | 1 |

[用地址算全局访存的 sector 数](../memory/E20017-global-vector-access-and-alignment.md)

[独立的 stmatrix 写回布局](../tensor/E20031-warp-matrix-instructions-and-fragment-loads.md)

[CVT_BF16X2 的整块寄存器门槛](../scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#rejected-register-blocks)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [打包载荷、scale 与有效字节](../memory/E20025-packed-payload-scale-and-transfer-bytes.md#format-xbytes-conditions)
