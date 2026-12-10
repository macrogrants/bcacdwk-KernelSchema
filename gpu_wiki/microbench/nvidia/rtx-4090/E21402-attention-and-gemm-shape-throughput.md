# E21402 RTX 4090 的 attention 与 GEMM 形状结果

RTX 4090 的 HGEMM 作者报告多数输入达到默认 Tensor Core cuBLAS 的 95%–99%，其大矩阵描述为 MNK≥8192，未逐轴定义阈值。用 2MNK/时间复算前需确定具体 M、N、K、dtype 与后端。

**哪些报告值能在同一形状、同一分子下重算？**

<a id="hgemm-shapes"></a>

## 矩阵计算与乘加

在 RTX 4090 上，作者报告大部分设置达默认 Tensor Core cuBLAS 的 95%–99%。 作者对大矩阵的描述为“MNK >= 8192”，并称 WMMA m16n16k16 较优，小矩阵下 MMA m16n8k16 较优，原句没有逐轴定义阈值，移植时按实际 M、N、K 复核。 这里的 cuBLAS 比较设置是 CUBLAS_GEMM_DEFAULT_TENSOR_OP。

<a id="leet-attention-shapes"></a>

## 按 B、H、N、D 读取 attention 速率

下表保留作者按 GPU 栏给出的整数量级，只有形状与实现都相符时才可与同一作者的详细计时对照。

| 形状 (B,H,N,D) | 实现 | TFLOP/s |
| --- | --- | --- |
| (1,8,8192,64) | FlashAttention-2 | 145 |
| (1,8,8192,64) | share-qkv+stage2 | 221 |
| (1,48,8192,64) | FlashAttention-2 | 163 |
| (1,48,8192,64) | share-qkv+stage2 | 224 |
| (1,48,8192,512) | SDPA(EFFICIENT ATTENTION) | 85 |
| (1,48,8192,512) | ffpa-attn-mma | 200 |

## 相关实验与规格

[RTX 4090 的 HGEMM 吞吐预算](../../../hardware/nvidia/E10012-rtx-4090-hardware-specifications.md) · [attention 后端选择和 split-KV 合并](../../../programming/cuda-cpp/E50008-attention-backends-and-split-kv.md#laptop-stages)
