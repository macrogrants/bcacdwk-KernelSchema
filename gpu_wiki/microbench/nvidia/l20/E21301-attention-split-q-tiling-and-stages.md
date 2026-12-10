# E21301 L20 attention 的分工与流水

L20 的一组打印形状为 H=48、N=16384、D=512。二级 split-Q、tiling-QK 中仅 swizzle Q 为 318.7205 ms，同时 swizzle Q/K 为 321.8044 ms，换成 tiling-QKV 为 290.3107 ms。

**按实际打印的 H、N、D，改变 tiling 或 swizzle 怎样影响时间？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

原件标明设备为 NVIDIA L20。原标题把 N 与 D 写成 8192 和 16384，而实际打印的形状为 `H=48、N=16384、D=512`（该段未附独立 argv）。对 `split-Q + tiling-QK` 的 stage2，仅 swizzle Q 得 318.7205 ms，同时 swizzle Q/K 得 321.8044 ms，改用 `tiling-QKV` 的 stage2 则降至 290.3107 ms；逐项改动时须保留完整的 tiling 与 swizzle 组合。

作者采用 FP16 输入，热身 1 次后连续执行 10 次，以 GPU 同步包住主机 wall time 再除以迭代数。表中 TFLOP/s 按 shape 与 wall time 计算：默认分子包含 `QKᵀ`、缩放、safe softmax 与 `PV`（脚本另有只计两次矩阵乘的选项）。打印输出仅展示开头两个与最末一个元素，数值校验仍需另指定参考实现与误差范围。

<a id="b-1-h-48-n-16384-d-512"></a>

## B=1, H=48, N=16384, D=512

| 实现与 stage | 平均 ms | TFLOP/s |
| --- | --- | --- |
| mma(split-q+tiling-qk+stage1) | 374.5436 | 70.63 |
| mma(split-q+tiling-qk+stage2) | 320.5431 | 82.52 |
| mma(split-q+tiling-qk+swizzle-q+stage1) | 370.0427 | 71.48 |
| mma(split-q+tiling-qk+swizzle-q+stage2) | 318.7205 | 83.00 |
| mma(split-q+tiling-qk+swizzle-qk+stage1) | 374.6879 | 70.60 |
| mma(split-q+tiling-qk+swizzle-qk+stage2) | 321.8044 | 82.20 |
| mma(split-q+tiling-qkv+stage1) | 383.5075 | 68.97 |
| mma(split-q+tiling-qkv+stage2) | 290.3107 | 91.12 |
| (sdpa) | 452.0751 | 58.51 |

<a id="leet-attention-shapes"></a>

## 按 B、H、N、D 读取 attention 速率

下表保留作者按 GPU 栏给出的整数量级，只有形状与实现都相符时才可与同一作者的详细计时对照。

| 形状 (B,H,N,D) | 实现 | TFLOP/s |
| --- | --- | --- |
| (1,8,8192,64) | FlashAttention-2 | 100 |
| (1,8,8192,64) | share-qkv+stage2 | 99 |
| (1,48,8192,64) | FlashAttention-2 | 109 |
| (1,48,8192,64) | share-qkv+stage2 | 107 |
| (1,48,8192,512) | SDPA(EFFICIENT ATTENTION) | 58 |
| (1,48,8192,512) | ffpa-attn-mma | 104 |

同系列对照表还可查看 [RTX 3080 Laptop](../rtx-3080-laptop/E21401-attention-shape-pipeline-and-gemm-controls.md#leet-attention-shapes) 与 [RTX 4090](../rtx-4090/E21402-attention-and-gemm-shape-throughput.md#leet-attention-shapes) 的设备读数。

## 相关实验与规格

[L20 的 FP16 Tensor Core 吞吐预算](../../../hardware/nvidia/E10010-l20-hardware-specifications.md) · [attention 后端选择和 split-KV 合并](../../../programming/cuda-cpp/E50008-attention-backends-and-split-kv.md#laptop-stages) · [RTX 3080 Laptop 的 attention 与 GEMM 对照](../rtx-3080-laptop/E21401-attention-shape-pipeline-and-gemm-controls.md#leet-attention-shapes) · [RTX 4090 的 attention 与 GEMM 形状结果](../rtx-4090/E21402-attention-and-gemm-shape-throughput.md#leet-attention-shapes)
