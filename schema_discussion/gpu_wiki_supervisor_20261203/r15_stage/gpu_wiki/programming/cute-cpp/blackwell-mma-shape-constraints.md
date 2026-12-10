# Blackwell MMA · M/N、SS/TS 和 CTA 数怎样共同决定编译门槛

取相同的 F16/BF16、单 CTA 和 M=128，令 N=24。SS 几何接受 24；A 改成 TMEM 的 TS 特化后，M=128 这一支要求 N 为 16 的倍数，因此 24 被拒，32 可过这条检查。改到两 CTA 的 TS 后最小/步长按对应行再核。这个差别解释了为什么不能把所有 M=128 的 atom 合并成一个“宽度不超过 256”条件。[SS 的两个几何条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L80-L98) · [相同 M、不同 A 来源的 TS 条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L167-L188)

SM100 头把 M/N 作为模板形参。相同数值谓词且同一份源能证实的家族并列；表只回答几何门槛，dtype、主序、scale 和指令目标仍按具体 atom 验证。

| 实际参与范围、A 的来源与运算家族 | 允许的 M 和相应 N | 代表特化 |
|---|---|---|
| <a id="geometry-0d45ec11"></a>双 CTA / SS 的 TF32, F16BF16, TF32 scaled, F16BF16 scaled, TF32 sparse, F16BF16 sparse, MXF4, SM103 | M=128：N=16–256，步长 16；M=256：N=16–256，步长 16 | [具体门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L514-L516) |
| <a id="geometry-0ecb3b21"></a>单 CTA / SS 的 SM103 | M=128：N=16–256，步长 16 | [具体门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1908-L1910) |
| <a id="geometry-61b5ca70"></a>双 CTA / TS 的 TF32, F16BF16, TF32 scaled, F16BF16 scaled, S8, F8F6F4；双 CTA / SS 的 S8, S8 sparse, F8F6F4 sparse | M=128：N=32–256，步长 32；M=256：N=32–256，步长 32 | [具体门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L595-L597) |
| <a id="geometry-236cdca9"></a>单 CTA / SS 的 MXF8F6F4, MXF8F6F4 sparse, MXF4, MXF4NVF4 sparse | M=128：N=8–256，步长 8 | [具体门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1252-L1254) |
| <a id="geometry-39809205"></a>双 CTA / SS 的 MXF8F6F4 sparse, MXF8F6F4 | M=256：N=16–256，步长 16 | [具体门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L1502-L1504) |
| <a id="geometry-87287ef9"></a>单 CTA / TS 的 TF32, F16BF16, TF32 scaled, F16BF16 scaled, F8F6F4；单 CTA / SS 的 F8F6F4 sparse | M=64：N=8–256，步长 8；M=128：N=16–256，步长 16 | [具体门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L129-L131) |
| <a id="geometry-5605fe05"></a>单 CTA / SS 的 TF32, F16BF16, TF32 scaled, F16BF16 scaled, TF32 sparse, F16BF16 sparse | M=64：N=8–256，步长 8；M=128：N=8–256，步长 8 | [具体门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L48-L50) |
| <a id="geometry-d31a4ac5"></a>单 CTA / SS 的 S8, S8 sparse；单 CTA / TS 的 S8 | M=64：N=8、16、32、48、64、80、96、112、128、144、160、176、192、208、224、240、256；M=128：N=8、16、32、48、64、80、96、112、128、144、160、176、192、208、224、240、256 | [具体门槛](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/mma_sm100_umma.hpp#L971-L973) |

[返回Blackwell MMA 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)
