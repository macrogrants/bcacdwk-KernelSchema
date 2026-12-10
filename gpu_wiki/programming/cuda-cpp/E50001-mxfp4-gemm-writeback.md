# E50001　MXFP4 GEMM 的解包、缩放与写回

<a id="input-contract"></a>

对第 (i,j) 个输出，先解 A、B 两行的 E2M1 nibble，分别乘该行第 k//32 个 FP32 尺度，沿 K 做 FP32 点积。结果乘 alpha（默认 1），再加可选旧 C，转 BF16 原位写 D，返回 None。一个字节低半表示偶 k，高半表示奇 k；绝对值码表为 0、0.5、1、1.5、2、3、4、6，最高位给符号。

适用条件为 CUDA C++，历史 L20D SM103；人工 M129 N128 K256，按此输入合同。

[复算 16512 个写回位置](../../examples/operators/mxfp4_writeback.py)

<a id="contract"></a>

## 输入和验证

L20D 的这个候选要求 M≥1、N%128=0、K%64=0、(K/2)%16=0，D 连续；C 若给出须同形、同 dtype 且连续。cc_major≥10 且 K%256=0 时可选 native，否则走先解量化的后备路径。逻辑 scale 分组 K32、入口 K64、native K256 与指令 K96 分别约束不同层。

<a id="epilogue-oracle"></a>

在 `examples/operators` 运行 `python3 mxfp4_writeback.py` 可复算以下三组人工对照：

- **M129×N128×K256 基线（行重复至全矩阵）：** A 首 16 字节置 `0xA2`、第 17 字节置 `0x42`，B 对应 `0x22`、`0x52`，余字节全 0；两侧 scale 开头为 1、2。前一组 K32 抵消，第二组贡献 4+24=28。16,512 个输出在默认（`alpha=1`）、`alpha=0.5`、以及 `alpha=0.5` 加 `C=D`（原 `D=1`）三次调用中，应全部为 28、14、15。构造离线参考时须先保存旧 C 再核写后 D；逐元素 epilogue 只需在覆盖该元素前读出旧值。
- **同形尾行对照：** 仅把 `A[128]` 的第 17 字节改为 `0x62`，使末行点积由 28 变为 52。取 `alpha=0.25`、`C=D` 且初值为 2，前 128 行的 16,384 个元素应为 9，尾行 128 个元素应为 15。
- **2×3 标量坐标对照：** 让 A 两行与 B 三行各取不同值，输出 `(1, −1, 4)` 与 `(2, −2, 8)`，用于单独校验参考实现的行列寻址。

<a id="dispatch"></a>

## 输入分组与 native 路径的门槛

| 想决定什么 | 这个候选如何判断 |
| --- | --- |
| 第 k 个值要取哪个 scale？ | K32 是逻辑分组长。第 k 个值使用本行第 `k//32` 个 FP32 scale；每个组覆盖 32 个值，即 16 个 packed 字节 |
| 形状能否进入该实现？ | 令 `K2=K/2` 为每行 packed 字节数。入口检查 `M≥1, N%128==0, K%64==0, K2%16==0`，两侧 scale 形状应为 `(M,K/32)`、`(N,K/32)`，D 为 BF16 的 `(M,N)`。例如 N=128 时 K=32 在此拒绝 |
| K=64 可以用哪条路？ | N=128、K=64 可通过形状检查，K 不能被 256 整除，先将两侧解量化为 BF16 再做 GEMM。后备实现按 M≤16、≤32、≤64、>64 分别选 16×64、32×64、64×64、128×128 的 CTA tile |
| K=256 可以走 native 吗？ | 上述检查通过且设备主版本至少为 10 时，分派到 native block-scaled 路径。M=129 仍合法，最后一个不满 tile 的行必须写回。单条 Ultra MMA 的 K96 是指令几何 |

## 相关条目

[例 89 的 SFA、SFB 地址与容量](../cute-cpp/E60001-blockscaled-scale-layout.md) · [CuTe DSL blockscaled GEMM 的独立参考](../cute-dsl/E70001-blockscaled-gemm-reference.md) · [tcgen05 block-scaled MMA 的操作数和尺度](../ptx/E80001-blockscaled-mma-operands.md) · [L20D 多 launch 的五窗中位](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md) · [B300 的硬件规格与适用条件 · identity](../../hardware/nvidia/E10001-b300-hardware-specifications.md#identity)
