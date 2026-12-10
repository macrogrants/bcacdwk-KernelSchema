# E10012 RTX 4090 的 HGEMM 吞吐预算

RTX 4090 的 HGEMM 作者采用 FP16 Tensor Core 理论值 330 TFLOP/s，并报告多数输入达到默认 Tensor Core cuBLAS 的 95%–99%。该参考没有单列额定功耗或频率。

**HGEMM 如何同时与作者理论分母和实测 cuBLAS 比较？**

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| FP16 Tensor Core theoretical | 330 TFLOPS | RTX 4090（库或项目条件），源作者的性能分母，无额定模式与官方前提。 |

<a id="specifications"></a>

## 规格与适用边界

按案例的精度与矩阵路径读 RTX 4090 的估算分母。

## 相关实验与规格

[RTX 4090 的 attention 与 GEMM 形状结果](../../microbench/nvidia/rtx-4090/E21402-attention-and-gemm-shape-throughput.md)
