# B300 算术与 warp 指令

[B300 总目录](../README.md) › 算术与 warp 指令（9 篇）

按**依赖延迟（单链）**和**独立发射率（多链/多 warp）**分开查数，并注意核对回边 SASS 是否存在指令折叠或 uniform 路径改写；通用链式测法见 [E20050 依赖链与独立发射](../measurement/E20050-dependency-chain-and-independent-issue-windows.md)，同条 SASS 的逐项校准见 [E20110](../measurement/E20110-sass-dependency-and-issue-calibration.md)，模拟器参数表见 [E20103](../models/E20103-instruction-service-result-and-completion.md)。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E20001 CREDUX 归约](E20001-warp-reduction-latency-and-throughput.md) · [SHFL.BFLY / shuffle 蝶形交换与归约树](E20001-warp-reduction-latency-and-throughput.md#dependency-variants) | 单 warp 等一次交换、整树或独立归约时，如何选分母？ | 单 warp 同批 53 cyc/SHFL、161 cyc/整树；另一次 bfly 链 26.0 cyc。CREDUX 31 cyc/依赖结果、1.70–1.71 warp-inst/clk/SM |
| [E20007 FP32 与 FFMA](E20007-fp32-alu-dependencies-and-issue-rate.md) · [半 warp 谓词八个工况](E20007-predicated-warp-rates.tsv) | 怎样由 FFMA 依赖链、独立累加器和活跃 lane 算吞吐？ | [依赖 FFMA 的 cyc/op](E20007-fp32-alu-dependencies-and-issue-rate.md#fma-rn-f32) · [16 个有效 lane 的操作率](E20007-fp32-alu-dependencies-and-issue-rate.md#predicated-lane-rate) · [校准结果延迟与独立发射](../measurement/E20110-sass-dependency-and-issue-calibration.md#issue-and-result) |
| [E20008 FP64 与 DFMA](E20008-fp64-alu-and-dfma-launch-limits.md) | DADD 有多慢，为什么另一组 DFMA 不能启动？ | 单 CTA/SM，138 regs/thread、分区取整 |
| [E20009 半精度双元素算术](E20009-packed-half-and-bfloat-arithmetic.md) · [BFFMA2 两次拟合的八个坐标](E20009-fit-points.tsv) | 一个 bf16x2 FMA 的 warp 指令率如何换算为元素率？ | 每 lane 两个元素，FP16/BF16 · [两种精度的 FMA 舍入样本](E20009-packed-half-and-bfloat-arithmetic.md#packed-half-math-operands-and-participants) |
| [E20010 IMAD 与 uniform 操作](E20010-integer-multiply-add-and-uniform-issue.md) | 输入统一时热循环实际发了哪类整数指令？ | IMAD、LOP3、IADD3，独立链与依赖链 |
| [E20011 位运算与解量化](E20011-bitwise-dequantization-and-permutation.md) | 低位解包里哪些移位和字节重排占用 ALU？ | PRMT、LOP3、SHF，回边 SASS |
| [E20012 普通倒数与无 FTZ 倒数](E20012-reciprocal-latency-and-noftz-composite.md) | 同样含 RCP，为什么差分为 20.04 和 42.0 cyc/op？ | FFMA 对照，无 FTZ 回边另含乘、选择、比较 |
| [E20013 特殊函数与激活](E20013-special-function-and-activation-throughput.md) | 单链延迟和饱和吞吐分别怎样解释 EX2、SIN 等操作？ | MUFU、XU，32 thread-op/warp-inst |
| [E20014 打包转换与舍入](E20014-packed-conversion-rounding-and-control.md) | 怎样拆开 FP4/FP8 单向打包、往返转换和对照开销？ | [TMEM 读回行列与一字节量化写回](E20014-packed-conversion-rounding-and-control.md#row-major-quant-writeback) · [FP4 回边折叠判废](E20014-packed-conversion-rounding-and-control.md#fp4-folded-chain) · [FP4 的 PTX/SASS 源操作数](../../../../programming/ptx/E80003-async-bulk-copy-and-address-spaces.md#conversion) |

## 可复现实例

- E20001：CREDUX.MAX.F32 与 shared 读写混跑（QuACK 改写）。[源码](../../../../examples/instructions/quack_gpu_pipe_microbench.cu) · [运行与校验说明](../../../../examples/instructions/README.md#credux-paired)
- E20014：FP4 逻辑次序离线反汇编与 TMEM x8 写回坐标枚举。[FP4 反汇编例](../../../../examples/disassembly/README.md#fp4) · [TMEM x8 坐标例](../../../../examples/layout/README.md#tmem-x8)
