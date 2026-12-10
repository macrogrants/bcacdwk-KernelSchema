# E10010 L20 的 FP16 Tensor Core 吞吐预算

L20 上 HGEMM 作者采用 119.5 TFLOP/s 的 FP16 Tensor Core 理论分母，适合解释同一组 WMMA、MMA 与 cuBLAS 数据。另见原名 `NVIDIA L20D` 的 SM103 实例，须独立识别（见 [E10001 设备身份](E10001-b300-hardware-specifications.md#identity)）。

**HGEMM 的 FP16 利用率以哪个理论吞吐为分母？**

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| FP16 Tensor Core theoretical | 119.5 TFLOPS | L20（库或项目条件），源作者对 HGEMM 的理论分母，与任务别名 L20D 区分。 |

<a id="specifications"></a>

## 规格与适用边界

这里的 L20 来自具名工作负载预算。 用于移植前应核原精度、运算和代码所用分母。

## 相关实验与规格

[L20 attention 的分工与流水](../../microbench/nvidia/l20/E21301-attention-split-q-tiling-and-stages.md) · [L20 GEMM 的精度、swizzle 与同形状基线](../../microbench/nvidia/l20/E21302-gemm-precision-swizzle-and-matched-baseline.md)

[L20 的前向、反向与梯度缓冲精度](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#l20)

[L20 上仅合并前后缀两段状态的 event 毫秒](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#l20-merge)
