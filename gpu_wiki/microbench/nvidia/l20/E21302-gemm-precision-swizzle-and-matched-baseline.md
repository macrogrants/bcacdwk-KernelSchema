# E21302 L20 GEMM 的精度、swizzle 与同形状基线

L20 的 SGEMM 可按 M/N/K、FP32/TF32 与实现查询 378 个组合。FP16 HGEMM 的另一组作者预算以 119.5 TFLOP/s 为理论值，WMMA 约 105–113、cuBLAS 约 105–115 TFLOP/s，区间跨多个 shape。

**FP32、TF32、FP16 三组配置分别能与哪一个 cuBLAS 参考比较？**

逐实现查询覆盖 27 个 M/N/K 与 14 种实现，键为 (m,n,k,reported_math_path,implementation)。mean_ms 是平均时间，reported_tflops 是作者速率，swizzle 保留其整型参数或 NOOP。框架 FP32 输出行未给内部数学模式，无法仅凭输出类型判定用 TF32。

[按工况查询完整 TSV](E21302-gemm-precision-swizzle-and-matched-baseline.tsv)

<a id="hgemm-shapes"></a>

## 矩阵计算与乘加

作者以 L20 的 119.5 TFLOP/s 作为 FP16 Tensor Core 理论参照：WMMA 约 105–113 TFLOP/s，cuBLAS 对照约 105–115，MMA 可达 115，带 block 与 SMEM swizzle 的 CuTe 大矩阵可达 116–117（以上均为跨多个 shape 的区间归纳）。其中 NN 采用 SMEM padding，TN 采用 CuTe swizzle；cuBLAS 设置为 `CUBLAS_GEMM_DEFAULT_TENSOR_OP`。

<a id="shared-bank-mapping"></a>

## HGEMM 的 shared memory padding 针对哪种 bank 访问？

作者按 32 lanes、32 banks、每 bank 每周期 4 B 的模型解释同一 warp 中不同地址命中同 bank 带来的额外服务周期。padding 与地址 swizzle 会改变 warp 内的 bank 映射，是否发生冲突取决于具体访问地址和单次事务。

<a id="timings-sgemm"></a>

## 同形状的 SGEMM 时间与速率

作者在性能说明中具名 L20（展示命令指定 Ada，逐窗口未单附 device 查询）。FP32 CUDA core 与 TF32 路径各有对应的 cuBLAS 对照：在 `4096×4096×2048` 下，FP32 双缓冲为 1.877713 ms、FP32 cuBLAS 为 2.229022 ms，TF32 二级流水加动态 shared 与 `swizzle=512` 为 1.627850 ms；不能由这类整核时差反推单条指令延迟。

全部 27 个 M/N/K × 14 种实现（378 格）的 `mean_ms`、`reported_tflops` 与 `swizzle`（`NOOP` 表示未使用 swizzle）按 `(m,n,k,reported_math_path,implementation)` 收录在[同名 TSV 数据表](E21302-gemm-precision-swizzle-and-matched-baseline.tsv)中。

<a id="leet-sgemm-headline"></a>

## L20 的 SGEMM 中 FP32 和 TF32 应与哪一个基线比较？

作者在 L20 性能说明中估计其 CUDA Core FP32 版本约为同形状 cuBLAS 的 85%–90%、TF32 Tensor Core 路径约为 80%，并以 59.8 TFLOP/s 作为 FP32/TF32 额定参照；各形状的原始计时与速率可在上述同名 TSV 中独立核对。源表另列 WMMA `m16n16k16`、MMA `m16n8k16`、128-bit 打包读取与 padding 作为实现能力对照；warp bank 冲突仍须按不同地址单独检查。

## 相关实验与规格

[L20 的 FP16 Tensor Core 吞吐预算](../../../hardware/nvidia/E10010-l20-hardware-specifications.md)
