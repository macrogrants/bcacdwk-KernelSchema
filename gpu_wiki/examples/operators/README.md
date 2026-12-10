# 在 CPU 上核对量化 GEMM、attention 与 MoE

[样例目录](../README.md) › [operators](README.md)

| 源文件或输入 | 关联条目、用途与先决条件 |
| --- | --- |
| [mxfp4_writeback.py](mxfp4_writeback.py) | E50001 / E70001 · MXFP4 尾行、alpha 与旧 C。Python 3.9+ 标准库，M129/N128/K256、独立 A/B，核 BF16 写回的 28、14、15。 |
| [fmha_contract.py](fmha_contract.py) | E50002 · 三种 FMHA 入口写什么。Python 3.9+ 标准库，输入 V=(2,6)、sink 与逐头 scale，核 out、旧 LSE 和返回值。 |
| [moe_rounding.py](moe_rounding.py) | E50004 · MoE 三处 BF16 舍入。Python 3.9+ 标准库，单 token、可变路由分数，核 FC1、加权激活、FC2 与两路合并。 |

<a id="run"></a>

在本目录使用 Python 3.9 或更新版本。默认数据在程序中构造，所有结果都是宿主标量运算。三个例子按相应历史入口的可见结果设置输入，未在 GPU 上计时。

## 缩放后的同一乘积怎样得到 28、14、15

```sh
python3 mxfp4_writeback.py
```

M=129、N=128、K=256。A、B 独立存成 (M,K) 与 (N,K) 的行，每 16 个 packed 字节共有一个 FP32 scale。代码分别解开每字节的低、高 E2M1 nibble，再沿 K 计算每个 (m,n) 的点积。本例每侧各重复一行，首个 K32 组抵消；下一组两侧 scale 均为 2，得到 4+24=28。每次都会写到最后一行，输出 16,512 个 BF16 的 min、max 和末元素依次同为 28、14、15。三个分支分别用纯乘积、alpha=0.5、alpha=0.5 加初始为 1 的旧 C（与 D 别名）。CUDA 入口原位写 D 并返回 None，CuTe DSL 例的默认 c_tensor 是纯乘积的目的。

在同一合法形状，单独把 A 最后一行的第 17 个 packed 字节从 0x42 改为 0x62。该组贡献变为 4+48=52。令 alpha=0.25、旧 C=D=2，前 128 行的每个元素为 9，最后一行的 128 个元素全为 15。漏写尾行会留下 2，错误复用首行则会得到 9。

最后的坐标对照用两行 A、三行 B 和 K=32，得到 (1,−1,4)、(2,−2,8)，能发现误取转置或忽略行号。它只检查标量参考的矩阵轴。历史候选的入口还要求 N 能被 128、K 能被 64 整除。此处整数点积在 FP32 中精确；对一般输入，GPU 的归约顺序也会影响末位。

[源码](mxfp4_writeback.py) · [E50001 解包、分派与写回](../../programming/cuda-cpp/E50001-mxfp4-gemm-writeback.md) · [E70001 CuTe DSL 独立参考](../../programming/cute-dsl/E70001-blockscaled-gemm-reference.md)

## 给了 LSE 缓冲却只返回 out，旧缓冲会怎样

```sh
python3 fmha_contract.py
```

同一 query/head 看见两把零分数 key，V=(2,6)。无 sink，两种半精度均输出 4，写入的 FP32 LSE 为 log₂2=1，并返回 (out,lse)。加入零分数 sink 后，分母从 2 变为 3。输出 BF16 为 2.671875、FP16 为 2.666015625。即使 return_lse=False，两者仍将 1.5849624872207642 写入原 LSE 缓冲，这时只返回原 out。若根本没给 LSE 缓冲，return_lse=False 返回 out，True 返回 (out,None)，两种调用都写 out，不会自行分配可返回的 LSE。

逐 token/head 的 E4M3 KV 入口只写 BF16 out，返回 None。单位 scale 给 4；只把第二个 V scale 加倍得到 7。第三行对照将第二个 K 从 0 改为 −0.5。第二个未归一权重约 0.60653067，分母为 1.60653067，参与 PV 的权重先舍为 BF16 的 0.60546875，最终写 3.5。误把分母的权重也舍入，或省去 PV 前的舍入，本输入均会得到 3.515625。本例的一组有两个可见 key，完整入口每组至多 32 个，换组要重标定累加状态。FlashMLA 合并分片另有自然对数输出。

[源码](fmha_contract.py) · [E50002 FMHA 的三个输出合同](../../programming/cuda-cpp/E50002-fmha-normalization-and-outputs.md) · [E50008 FlashMLA 分片、sink 与 LSE](../../programming/cuda-cpp/E50008-attention-backends-and-split-kv.md#split-lse)

## score 放到 FC2 后，差异能否由最后一次转换消除

```sh
python3 moe_rounding.py
```

一个 token 的 x=(1,1/128)，gate 权重=(1,0.5)、up 权重=(1,0)，FC2 系数 1.5。SwiGLU 取 alpha=1、beta=0、无 clamp。FP32 的 FC1 gate=1.00390625 在两个 BF16 值正中，最近偶数舍入得到 1。score=0.3 时，激活乘 score 后舍为 BF16，FC2 后再舍为 BF16，得 0.330078125。把 score 后移得到 0.328125；省去 FC1 舍入得到 0.33203125。两路分数 0.3 和 0.7 的贡献分别是 0.330078125、0.765625，先用 FP32 合到同一 token，再回写 y 的 BF16 值 1.09375，返回 None。

两个额外对照保持激活、FC2 权重和写回类型不变。分数 (0.05,0.30) 的正确 y 为 0.384765625，单独略过第二次舍入得 0.3828125。分数 (0.05,0.35) 的正确 y 为 0.4375，单独略过第三次舍入得 0.439453125。最后一个控制用两路相加，使 FC2 后舍入的差异在最终 BF16 输出上可见。

[源码](moe_rounding.py) · [E50004 BF16 MoE 的分数、舍入与合并](../../programming/cuda-cpp/E50004-bf16-moe-routing-and-rounding.md)
