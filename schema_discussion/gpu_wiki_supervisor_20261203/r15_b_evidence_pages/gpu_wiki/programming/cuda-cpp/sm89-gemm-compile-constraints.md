# SM89 gemm · 编译时的形状与类型条件

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mma_sm89 · `Mma`

<a id="gate-b44e9c2033addaf5"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm89.h#L118)

<a id="gate-5b38e57069d4ac79"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 184 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm89.h#L184)

<a id="gate-0d3a079a58190475"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 250 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm89.h#L250)

<a id="gate-fca1ffae9fba79f8"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 316 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm89.h#L316)

<a id="gate-80c98c7ad0e263ec"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 388 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm89.h#L388)

<a id="gate-8ced7a8f7baef80f"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 454 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm89.h#L454)

<a id="gate-97276249295ef8d2"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 520 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm89.h#L520)

<a id="gate-066569e558b4fb77"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 586 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sm89.h#L586)

<a id="gate-364b80912bf0ff27"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 119 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm89.h#L119)

<a id="gate-a282dd58c6e706c2"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 185 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm89.h#L185)

<a id="gate-594190d917385458"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 251 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm89.h#L251)

<a id="gate-d59c5e1ef5d4884d"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 317 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm89.h#L317)

<a id="gate-1e7dbf97312375c7"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 389 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm89.h#L389)

<a id="gate-105fcb13dd2e58b3"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 455 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm89.h#L455)

<a id="gate-33ac63a103be1cd3"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 521 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm89.h#L521)

<a id="gate-7d25624b3e733f00"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 587 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sm89.h#L587)

## mma_sparse_sm89 · `SparseMma`

<a id="gate-363820d191152c22"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 77 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sparse_sm89.h#L77)

<a id="gate-4be822654c820724"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sparse_sm89.h#L162)

<a id="gate-46423e8833db9ee9"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 247 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sparse_sm89.h#L247)

<a id="gate-29754a9aa7d73ca3"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@f3fde583 第 332 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/mma_sparse_sm89.h#L332)

<a id="gate-4d5f576a666b43cd"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 77 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sparse_sm89.h#L77)

<a id="gate-ea71760f8dac966d"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 162 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sparse_sm89.h#L162)

<a id="gate-30330113caf72a6b"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 247 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sparse_sm89.h#L247)

<a id="gate-f539c7953a7c28fc"></a> 以下任选一项：（`Operator_`、`OpMultiplyAdd` 必须满足“类型相同”）；（`Operator_`、`OpMultiplyAddFastAccum` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 332 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/arch/mma_sparse_sm89.h#L332)

## sm89_fp8_gemm_1d1d · `AdaBlockwiseGemmKernel::operator()`

<a id="gate-1079fc9338efa5e6"></a> `decltype(tXrA.layout())` 必须满足编译期静态形状或布局条件。 [flashinfer@0cb2bc9b 第 314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_fp8_gemm_1d1d.cuh#L314)

## sm89_utils · `AdaBlockwiseGemmTraits`

<a id="gate-4819478370deb2c9"></a> `Stages` 最小为 `2`。 [flashinfer@0cb2bc9b 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L238)

<a id="gate-651b969a449d2a7c"></a> `TileK_` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L125)

<a id="gate-4b6a8ed66fa76233"></a> `TileM_` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L123)

<a id="gate-21b67fcf2b6c35e5"></a> `TileN_` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/ada_blockwise_gemm/sm89_utils.cuh#L124)

[返回SM89 gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-a75d9b18f)
