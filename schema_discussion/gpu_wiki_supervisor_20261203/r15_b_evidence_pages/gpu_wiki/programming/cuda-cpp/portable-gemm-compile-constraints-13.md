# PORTABLE gemm · 编译时的形状与类型条件（13）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## grouped_gemm_operation_profiler · `::GroupedGemmOperationProfiler::initialize_workspace`

<a id="gate-02c8f4aef64bbf10"></a> 当 `条件分支 (allocate_device_tensors)` 生效时，`void* 的字节数` 必须等于 `8`。 [cutlass@147f5673 第 750 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/profiler/src/grouped_gemm_operation_profiler.cu#L750)

<a id="gate-cb4375cb6ec764e4"></a> 当 `条件分支 (allocate_device_tensors)` 生效时，`void* 的字节数` 必须等于 `8`。 [cutlass@71275920 第 750 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/profiler/src/grouped_gemm_operation_profiler.cu#L750)

<a id="gate-9ba93a892271d56e"></a> 当 `条件分支 (allocate_device_tensors)` 生效时，`void* 的字节数` 必须等于 `8`。 [cutlass@df18f5e4 第 608 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/src/grouped_gemm_operation_profiler.cu#L608)

## grouped_problem_visitor · `::next_tile`

<a id="gate-dbd36850c952be3e"></a> `PrefetchTileCount` 必须大于 `0`。 [cute-gemm@37f3a01e 第 344 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/grouped_problem_visitor.h#L344)

<a id="gate-3e3074f9767ddf02"></a> `PrefetchTileCount` 必须大于 `0`。 [cutlass@e8ecfad7 第 344 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/grouped_problem_visitor.h#L344)

<a id="gate-9458e77347f50ff0"></a> `PrefetchTileCount` 必须大于 `0`。 [cutlass@f3fde583 第 344 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/grouped_problem_visitor.h#L344)

## hgemm_mma_stage_swizzle · `::swizzle_permuted_j`

<a id="gate-d28a2cc395e9f6e1"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 130 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L130)

<a id="gate-f9ed93c555e8d281"></a> `kColStride` 最大为 `16`。 [LeetCUDA@a7d8838d 第 127 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L127)

<a id="gate-03a09a94db1e3362"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 135 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L135)

<a id="gate-7a39bc7545156bea"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 129 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_swizzle.cu#L129)

## hgemm_mma_stage_tn_cute · `::launch_hgemm_mma_stages_block_swizzle_tn_cute`

<a id="gate-384ab6fd5395b093"></a> `size<0>(SmemLayoutA{}) * size<1>(SmemLayoutA{})` 最小为 `size(SmemLayoutC{})`。 [LeetCUDA@a7d8838d 第 333 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L333)

## hgemm_mma_stage_tn_swizzle · `::swizzle_permuted_j`

<a id="gate-6f833225dc70f28a"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 130 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L130)

<a id="gate-95a0593d01253cd0"></a> `kColStride` 最大为 `16`。 [LeetCUDA@a7d8838d 第 127 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L127)

<a id="gate-4420c03431c440f8"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 135 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L135)

<a id="gate-cefe37626456023d"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 129 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle.cu#L129)

## hgemm_mma_stage_tn_swizzle_x2 · `::swizzle_permuted_j`

<a id="gate-61a37ef2381f56a1"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 130 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L130)

<a id="gate-23817f3782c218d8"></a> `kColStride` 最大为 `16`。 [LeetCUDA@a7d8838d 第 127 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L127)

<a id="gate-d66ecb5d42c6b9af"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 135 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L135)

<a id="gate-48a3d678dcd978fa"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 129 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x2.cu#L129)

## hgemm_mma_stage_tn_swizzle_x4 · `::hgemm_mma_m16n8k16_mma2x4_warp4x4x2_stages_dsmem_tn_swizzle_x4_kernel`

<a id="gate-a48ae1f6c026489f"></a> 同时满足：（`A_PAD` 必须等于 `0`）；（`B_PAD` 最小为 `0`）；（`B_PAD` 可被 `8` 整除）。 [LeetCUDA@a7d8838d 第 214 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L214)

<a id="gate-a750697a840b0f7d"></a> `K_STAGE` 最小为 `2`。 [LeetCUDA@a7d8838d 第 215 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L215)

<a id="gate-e5c87d0093bbabb9"></a> 同时满足：（`MMA_M` 必须等于 `16`）；（`MMA_N` 必须等于 `8`）；（`MMA_K` 必须等于 `16`）。 [LeetCUDA@a7d8838d 第 211 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L211)

<a id="gate-f735fb8eb68e6cee"></a> 同时满足：（`MMA_TILE_M` 必须等于 `2`）；（`MMA_TILE_N` 必须等于 `4`）。 [LeetCUDA@a7d8838d 第 212 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L212)

<a id="gate-ab598d8038bb3415"></a> 同时满足：（`WARP_TILE_M` 必须等于 `4`）；（`WARP_TILE_M` 必须等于 `4`）；（`WARP_TILE_K` 必须等于 `2`）。 [LeetCUDA@a7d8838d 第 213 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L213)

## hgemm_mma_stage_tn_swizzle_x4 · `::swizzle_permuted_j`

<a id="gate-5a1d524a8add3ece"></a> `kColStride` 可被 `kStep` 整除。 [LeetCUDA@a7d8838d 第 130 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L130)

<a id="gate-70ad594e74d709ff"></a> `kColStride` 最大为 `16`。 [LeetCUDA@a7d8838d 第 127 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L127)

<a id="gate-2657a39f087ac42d"></a> 当 `条件分支 (kStep == 8)，前项的 else 分支` 生效时，`kStep` 必须等于 `4`。 [LeetCUDA@a7d8838d 第 135 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L135)

<a id="gate-294dea570dbbb2a0"></a> 以下任选一项：（`kStep` 必须等于 `4`）；（`kStep` 必须等于 `8`）。 [LeetCUDA@a7d8838d 第 129 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/mma/swizzle/hgemm_mma_stage_tn_swizzle_x4.cu#L129)

## implicit_gemm_convolution · `ImplicitGemmConvolution`

<a id="gate-07727adbf1e30b19"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cute-gemm@37f3a01e 第 114 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L114)

<a id="gate-7d832fa3e7cc3060"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@e8ecfad7 第 114 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L114)

<a id="gate-0b521e40079601ea"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@f3fde583 第 114 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution.h#L114)

## implicit_gemm_convolution_fusion · `ImplicitGemmConvolutionFusion`

<a id="gate-a57ef1d2896dc13b"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cute-gemm@37f3a01e 第 115 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L115)

<a id="gate-0084318b6cc63708"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@e8ecfad7 第 115 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L115)

<a id="gate-9e2548fe84e3ca08"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@f3fde583 第 115 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_fusion.h#L115)

## implicit_gemm_convolution_strided_dgrad · `ImplicitGemmConvolutionStridedDgrad`

<a id="gate-b545a72308d37527"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cute-gemm@37f3a01e 第 113 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L113)

<a id="gate-f734079aceb3591e"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@e8ecfad7 第 113 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L113)

<a id="gate-90f7481e9ed7f926"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@f3fde583 第 113 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_strided_dgrad.h#L113)

## implicit_gemm_convolution_with_absmax · `ImplicitGemmConvolutionWithAbsMax`

<a id="gate-46bc24c524847c95"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@e8ecfad7 第 117 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L117)

<a id="gate-33830e1c38eb22f6"></a> `Mma::IteratorA::kConvDim` 必须等于 `Mma::IteratorB::kConvDim`。 [cutlass@f3fde583 第 117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/implicit_gemm_convolution_with_absmax.h#L117)

## implicit_gemm_fprop_fusion_multistage · `MmaFpropFusionBase`

<a id="gate-c56947d53cf5533d"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cute-gemm@37f3a01e 第 146 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L146)

<a id="gate-04ffbcc6432529ac"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@e8ecfad7 第 146 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L146)

<a id="gate-d20540a023ee053e"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L146)

<a id="gate-f443457ac406e750"></a> `kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 142 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L142)

<a id="gate-89bd39a0c9ea59dc"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 142 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L142)

<a id="gate-434326bcc31a663e"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 142 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L142)

## implicit_gemm_fprop_fusion_multistage · `MmaFpropFusionBase::ImplicitGemmFpropFusionMultistage::Detail::copy_tiles_and_advance`

<a id="gate-0192485a3d592cf3"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 356 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L356)

<a id="gate-cbe60be3da32836e"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 356 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L356)

<a id="gate-80086c86d7ffb666"></a> `Base::kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 356 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L356)

## implicit_gemm_pipelined · `ImplicitGemmPipelined::operator()`

<a id="gate-2490a639c9898e95"></a> `Base::kStages` 必须等于 `2`。 [cute-gemm@37f3a01e 第 137 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L137)

<a id="gate-896a48399d9d45a5"></a> `Base::kStages` 必须等于 `2`。 [cutlass@e8ecfad7 第 137 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L137)

<a id="gate-3c1ddb4b535bd997"></a> `Base::kStages` 必须等于 `2`。 [cutlass@f3fde583 第 137 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_pipelined.h#L137)

## implicit_gemm_wgrad_fusion_multistage · `MmaWgradFusionBase`

<a id="gate-87f7e23fa7ce3f12"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cute-gemm@37f3a01e 第 145 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L145)

<a id="gate-0ccdd3fef37b42c5"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@e8ecfad7 第 145 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L145)

<a id="gate-44543d69bee48bcf"></a> `(kWarpGemmIterations % 2)` 必须等于 `0`。 [cutlass@f3fde583 第 145 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L145)

<a id="gate-210ea294c98cbed5"></a> `kWarpGemmIterations` 必须大于 `1`。 [cute-gemm@37f3a01e 第 141 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L141)

<a id="gate-9b9c02c653652907"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@e8ecfad7 第 141 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L141)

<a id="gate-c181eede31a8d1a1"></a> `kWarpGemmIterations` 必须大于 `1`。 [cutlass@f3fde583 第 141 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L141)

## int_tuple · `::ceil_div`

<a id="gate-e592f29b359926c7"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cute-gemm@37f3a01e 第 329 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L329)

<a id="gate-d705492ba79ad5e7"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cutlass@f3fde583 第 330 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L330)

<a id="gate-f75e924a33023bd3"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cutlass@df18f5e4 第 329 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L329)

## int_tuple · `::decltype(auto) get`

<a id="gate-aca29e305c00c1e3"></a> `I` 必须等于 `0`。 [cute-gemm@37f3a01e 第 56 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L56)

<a id="gate-ce7dfe0128fdd9e9"></a> `I` 必须等于 `0`。 [cutlass@f3fde583 第 56 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L56)

<a id="gate-dcac4f521a2c283f"></a> `I` 必须等于 `0`。 [cutlass@df18f5e4 第 55 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L55)

## int_tuple · `::fill_int_tuple_from`

<a id="gate-afd831a0b739d575"></a> 当 `条件分支 (is_static<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支，条件分支 (is_tuple<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支` 生效时，`tuple_size<remove_cvref_t<decltype(init)>>::value` 必须大于 `0`。 [cute-gemm@37f3a01e 第 614 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L614)

<a id="gate-d5fed14f2f337f68"></a> 当 `条件分支 (is_static<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支，条件分支 (is_tuple<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支` 生效时，`tuple_size<remove_cvref_t<decltype(init)>>::value` 必须大于 `0`。 [cutlass@f3fde583 第 673 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L673)

<a id="gate-01a69290797c2bd9"></a> 当 `条件分支 (is_static<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支，条件分支 (is_tuple<remove_cvref_t<decltype(r)>>::value)，前项的 else 分支` 生效时，`tuple_size<remove_cvref_t<decltype(init)>>::value` 必须大于 `0`。 [cutlass@df18f5e4 第 620 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L620)

## int_tuple · `::increment`

<a id="gate-ec8d05ab53db4c4e"></a> 当 `条件分支 (is_integral<Coord>::value && is_integral<Shape>::value)，前项的 else 分支，条件分支 (is_tuple<Coord>::value && is_tuple<Shape>::value)，前项的 else 分支` 生效时，`Coord 的字节数` 必须等于 `0`。 [cute-gemm@37f3a01e 第 903 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L903)

<a id="gate-d863eb3d8776ee59"></a> 当 `条件分支 (is_integral<Coord>::value && is_integral<Shape>::value)，前项的 else 分支，条件分支 (is_tuple<Coord>::value && is_tuple<Shape>::value)` 生效时，`tuple_size<Coord>::value` 必须等于 `tuple_size<Shape>::value`。 [cute-gemm@37f3a01e 第 900 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L900)

## int_tuple · `::inner_product`

<a id="gate-89daa3c0409868c1"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cute-gemm@37f3a01e 第 309 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L309)

<a id="gate-e792df6f77b7c784"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cutlass@f3fde583 第 309 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L309)

<a id="gate-b06e648c6299e8e3"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cutlass@df18f5e4 第 308 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L308)

## int_tuple · `::make_int_tuple`

<a id="gate-8925c68ba742e263"></a> `N` 必须大于 `0`。 [cute-gemm@37f3a01e 第 586 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L586)

<a id="gate-b34d7343a89c22ed"></a> `N` 必须大于 `0`。 [cutlass@f3fde583 第 645 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L645)

<a id="gate-d897f92335aead91"></a> `N` 必须大于 `0`。 [cutlass@df18f5e4 第 592 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L592)

## int_tuple · `::round_up`

<a id="gate-ea8b736b2d6ddd92"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cute-gemm@37f3a01e 第 351 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L351)

<a id="gate-f5a8cf87af577011"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cutlass@f3fde583 第 361 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L361)

<a id="gate-4f0b043435b83d73"></a> 当 `条件分支 (is_tuple<IntTupleA>::value && is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 最小为 `tuple_size<IntTupleB>::value`。 [cutlass@df18f5e4 第 361 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L361)

## int_tuple · `::shape_div`

<a id="gate-7340749dcc0e0973"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，前项的 else 分支，条件分支 (is_tuple<IntTupleB>::value)，前项的 else 分支，条件分支 (is_static<IntTupleA>::value and is_static<IntTupleB>::value)` 生效时，以下任选一项：（`(IntTupleA::value % IntTupleB::value)` 必须等于 `0`）；（`(IntTupleB::value % IntTupleA::value)` 必须等于 `0`）。 [cutlass@f3fde583 第 408 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L408)

<a id="gate-b313acd1822e4985"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，前项的 else 分支，条件分支 (is_tuple<IntTupleB>::value)，前项的 else 分支，条件分支 (is_static<IntTupleA>::value && is_static<IntTupleB>::value)` 生效时，以下任选一项：（`IntTupleA::value` 可被 `IntTupleB::value` 整除）；（`IntTupleB::value` 可被 `IntTupleA::value` 整除）。 [cute-gemm@37f3a01e 第 394 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L394)

<a id="gate-ae38b34fa48065fa"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，前项的 else 分支，条件分支 (is_tuple<IntTupleB>::value)，前项的 else 分支，条件分支 (is_static<IntTupleA>::value && is_static<IntTupleB>::value)` 生效时，以下任选一项：（`IntTupleA::value` 可被 `IntTupleB::value` 整除）；（`IntTupleB::value` 可被 `IntTupleA::value` 整除）。 [cutlass@df18f5e4 第 404 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L404)

<a id="gate-c5923268cecdeb02"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cute-gemm@37f3a01e 第 380 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L380)

<a id="gate-952ea3b5e0262cb2"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cutlass@f3fde583 第 390 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L390)

<a id="gate-63e2ccfd9e16eb4d"></a> 当 `条件分支 (is_tuple<IntTupleA>::value)，条件分支 (is_tuple<IntTupleB>::value)` 生效时，`tuple_size<IntTupleA>::value` 必须等于 `tuple_size<IntTupleB>::value`。 [cutlass@df18f5e4 第 390 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L390)

## int_tuple · `::shape_min`

<a id="gate-c97f3e8f1a5829df"></a> 当 `条件分支 (is_tuple<IntTupleA>::value &#124;&#124; is_tuple<IntTupleB>::value)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 412 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/int_tuple.hpp#L412)

<a id="gate-0e759ec9456771d5"></a> 当 `条件分支 (is_tuple<IntTupleA>::value &#124;&#124; is_tuple<IntTupleB>::value)` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 422 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/int_tuple.hpp#L422)

## int_tuple · `::test_evenly_divides`

<a id="gate-763aad2e903eda4b"></a> 当 `条件分支 (is_static<A>::value && is_static<B>::value)` 生效时，`decltype(result)` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 92 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L92)

<a id="gate-386f56ef4af0d5ab"></a> 当 `条件分支 (is_constant<true, decltype(result)>::value)` 生效时，`size(a)` 必须等于 `size(logical_divide(make_layout(shape(a)), b))`。 [cutlass@f3fde583 第 96 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L96)

## int_tuple · `Sort<seq<Vs...>, seq<Is...>>`

<a id="gate-6bc78819049a366b"></a> `sizeof...(Vs)` 必须等于 `sizeof...(Is)`。 [cutlass@f3fde583 第 602 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L602)

## int_tuple · `SortByKey<seq<Ks...>, seq<Vs...>, seq<Is...>>`

<a id="gate-c529879a0bd1830f"></a> `sizeof...(Ks)` 必须等于 `sizeof...(Is)`。 [cutlass@f3fde583 第 619 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L619)

<a id="gate-428b7b7b05d1e556"></a> `sizeof...(Ks)` 必须等于 `sizeof...(Vs)`。 [cutlass@f3fde583 第 618 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/int_tuple.hpp#L618)

## integer_sequence · `::tuple_element_t<I, integer_sequence<T, Ints...>> get`

<a id="gate-05409f34cf1cbbf6"></a> `I` 必须小于 `sizeof...(Ints)`。 [cute-gemm@37f3a01e 第 147 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/integer_sequence.hpp#L147)

<a id="gate-6086672f586fecf6"></a> `I` 必须小于 `sizeof...(Ints)`。 [cutlass@f3fde583 第 172 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/integer_sequence.hpp#L172)

<a id="gate-e4592f91ad6340f6"></a> `I` 必须小于 `sizeof...(Ints)`。 [cutlass@df18f5e4 第 147 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/integer_sequence.hpp#L147)

## integer_subbyte · `integer_subbyte`

<a id="gate-2bc458733661b2c2"></a> `Bits` 最大为 `8*Storage 的字节数`。 [cute-gemm@37f3a01e 第 55 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/integer_subbyte.hpp#L55)

## integral_constant · `::safe_div`

<a id="gate-c59a1cbe3d681378"></a> `t` 可被 `u` 整除。 [cute-gemm@37f3a01e 第 362 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/integral_constant.hpp#L362)

<a id="gate-908bdaf330eb73dc"></a> `t` 可被 `u` 整除。 [cutlass@f3fde583 第 397 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/integral_constant.hpp#L397)

<a id="gate-d75658717c9a956f"></a> `t` 可被 `u` 整除。 [cutlass@df18f5e4 第 388 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/integral_constant.hpp#L388)

## integral_ratio · `::log_2`

<a id="gate-72df5ec0e99491ec"></a> `R<a,b>::den` 必须大于 `0`。 [cute-gemm@37f3a01e 第 233 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/integral_ratio.hpp#L233)

<a id="gate-27a838d597751b75"></a> `R<a,b>::den` 必须大于 `0`。 [cutlass@f3fde583 第 286 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/integral_ratio.hpp#L286)

<a id="gate-cdd765fcfbd22e96"></a> `R<a,b>::den` 必须大于 `0`。 [cutlass@df18f5e4 第 265 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/integral_ratio.hpp#L265)

<a id="gate-653d8e61a656bcc2"></a> `R<a,b>::num` 必须大于 `0`。 [cute-gemm@37f3a01e 第 232 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/integral_ratio.hpp#L232)

<a id="gate-f7c61b4dd9288dd1"></a> `R<a,b>::num` 必须大于 `0`。 [cutlass@f3fde583 第 285 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/integral_ratio.hpp#L285)

<a id="gate-c061f66e9479fcac"></a> `R<a,b>::num` 必须大于 `0`。 [cutlass@df18f5e4 第 264 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/integral_ratio.hpp#L264)

## integral_ratio · `R`

<a id="gate-f61d3176ab2bb97d"></a> `d` 必须不同于 `0`。 [cute-gemm@37f3a01e 第 56 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/numeric/integral_ratio.hpp#L56)

<a id="gate-ac220bcc892f2e23"></a> `d` 必须不同于 `0`。 [cutlass@f3fde583 第 55 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/numeric/integral_ratio.hpp#L55)

<a id="gate-2d9fbc5e569c71c7"></a> `d` 必须不同于 `0`。 [cutlass@df18f5e4 第 55 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/numeric/integral_ratio.hpp#L55)

## kernel_backward · `AttentionBackwardKernel`

<a id="gate-6d7d9109d98c8230"></a> 以下任选一项：（`kPreload` 必须为假）；（同时满足：（`kIsHalf` 必须为真）；（`ArchTag::kMinComputeCapability` 最小为 `80`）；（`kOutputInRF` 必须为真））。 [cutlass@f3fde583 第 279 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L279)

## kernel_backward · `GmemTile`

<a id="gate-a734a7deba5c4019"></a> `FragmentType::kElements` 可被 `AccessType::kElements` 整除。 [cutlass@f3fde583 第 139 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L139)

## kernel_backward · `SharedStorageNoPrologue::computeDelta`

<a id="gate-eadfa22613316094"></a> `kNumThreads` 最小为 `kBlockSizeI`。 [cutlass@f3fde583 第 2450 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L2450)

<a id="gate-e8a4f8ba74cc7b48"></a> 以下任选一项：（`kNumThreadsPerLine` 必须等于 `1`）；（`kNumThreadsPerLine` 必须等于 `2`）；（`kNumThreadsPerLine` 必须等于 `4`）。 [cutlass@f3fde583 第 2527 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L2527)

[返回PORTABLE gemm 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
