# PORTABLE gemm · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-5cffad74991848"></a> **`::gemm_iters`**。

<a id="type-5cffad74991848-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_pipelined.h#L290)

<a id="type-5cffad74991848-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_pipelined.h#L291)

<a id="type-b424a07aff9847"></a> **`::generic_mixed_gemm_kernelLauncher`**。条件 `编译分支 ENABLE_BF16`。

<a id="type-b424a07aff9847-fa5006"></a> 缩放表示 `CutlassScaleZeroType` 在此特化采用 `typename TllmToCutlassTypeAdapter<ScaleZeroType>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L85)

<a id="type-b424a07aff9847-6bf6de"></a> 回写路径 `EpilogueOp` 在此特化采用 `typename tkc::Epilogue<CutlassOutputType, ElementsPerAccessC, ElementAccumulator, EpilogueTag>::Op`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L96)

<a id="type-b424a07aff9847-44ab87"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `gemm::kernel::GemmFpAIntB<typename GemmKernel_::Mma, typename GemmKernel_::Epilogue, typename GemmKernel_::ThreadblockSwizzle, arch, GemmKernel_::kSplitKSerial>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L111)

<a id="type-00dc3dbcd6e54b"></a> **`::get_arguments`**。

<a id="type-00dc3dbcd6e54b-3088fb"></a> `ProblemShapeType` 的形状在该实例绑定为 `Shape<int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L683)

<a id="type-6c439d8cf7b098"></a> **`::gett_epilogue`**。

<a id="type-6c439d8cf7b098-6bfb29"></a> 元素或操作数表示 `ElementSfD` 随 `EpilogueParams::TensorSFD` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L625)

<a id="type-6c439d8cf7b098-107380"></a> 元素或操作数表示 `ElementAux` 随 `EpilogueParams::TensorAux` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L626)

<a id="type-983520392b1bd8"></a> **`::gett_epilogue`**。

<a id="type-983520392b1bd8-6bfb29"></a> 元素或操作数表示 `ElementSfD` 随 `EpilogueParams::TensorSFD` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L625)

<a id="type-983520392b1bd8-107380"></a> 元素或操作数表示 `ElementAux` 随 `EpilogueParams::TensorAux` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L626)

<a id="type-313c7bcf73d1fe"></a> **`::gett_mainloop`**。

<a id="type-313c7bcf73d1fe-c59477"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineSfA::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L534)

<a id="type-313c7bcf73d1fe-41dd0f"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineSfB::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L535)

<a id="type-cd139745325c44"></a> **`::gett_mainloop`**。

<a id="type-cd139745325c44-c59477"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineSfA::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L534)

<a id="type-cd139745325c44-41dd0f"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineSfB::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L535)

<a id="type-0f7425f9545bdf"></a> **`::group_gemm_blockwise_fp8_kernel`**。条件 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。

<a id="type-0f7425f9545bdf-bad70c"></a> 坐标到存储偏移的映射 `SLayoutA` 随 `Config` 的关联类型 `SLayoutX` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L549)

<a id="type-0f7425f9545bdf-ec40a0"></a> 坐标到存储偏移的映射 `SLayoutB` 随 `Config` 的关联类型 `SLayoutW` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L550)

<a id="type-0f7425f9545bdf-99d893"></a> 坐标到存储偏移的映射 `SLayoutCT` 随 `Config` 的关联类型 `SLayoutY` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L551)

<a id="type-0f7425f9545bdf-03abc3"></a> 坐标到存储偏移的映射 `SLayoutAS` 随 `Config` 的关联类型 `SLayoutXS` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L552)

<a id="type-0f7425f9545bdf-0a3eb2"></a> 坐标到存储偏移的映射 `SLayoutBS` 随 `Config` 的关联类型 `SLayoutWS` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L553)

<a id="type-3ed368a5bfb0a2"></a> **`::group_gemm_fp8_kernel`**。条件 `编译分支 SRC_GROUP_GEMM_KERNELS_CUH_`。

<a id="type-3ed368a5bfb0a2-bad70c"></a> 坐标到存储偏移的映射 `SLayoutA` 随 `Config` 的关联类型 `SLayoutX` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L227)

<a id="type-3ed368a5bfb0a2-ec40a0"></a> 坐标到存储偏移的映射 `SLayoutB` 随 `Config` 的关联类型 `SLayoutW` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L228)

<a id="type-3ed368a5bfb0a2-99d893"></a> 坐标到存储偏移的映射 `SLayoutCT` 随 `Config` 的关联类型 `SLayoutY` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/kernels.cuh#L229)

<a id="type-e6dac832bc9899"></a> **`::initialize_reduce_add_linear_combination_cf32_cf32_cf32`**。

<a id="type-e6dac832bc9899-106fe2"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `complex<float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L219)

<a id="type-e6dac832bc9899-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L224)

<a id="type-e6dac832bc9899-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L231)

<a id="type-541807a21be5ad"></a> **`::initialize_reduce_add_linear_combination_f16_f16_f16`**。

<a id="type-541807a21be5ad-87867b"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L49)

<a id="type-541807a21be5ad-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L54)

<a id="type-541807a21be5ad-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L61)

<a id="type-44c1edc912e3af"></a> **`::initialize_reduce_add_linear_combination_f32_f32_bf16`**。

<a id="type-44c1edc912e3af-1e9963"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L117)

<a id="type-44c1edc912e3af-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L122)

<a id="type-44c1edc912e3af-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L129)

<a id="type-41589a58bd4a40"></a> **`::initialize_reduce_add_linear_combination_f32_f32_f16`**。

<a id="type-41589a58bd4a40-1e9963"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L83)

<a id="type-41589a58bd4a40-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L88)

<a id="type-41589a58bd4a40-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L95)

<a id="type-36abda7ef7f5a2"></a> **`::initialize_reduce_add_linear_combination_f32_f32_f32`**。

<a id="type-36abda7ef7f5a2-1e9963"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L151)

<a id="type-36abda7ef7f5a2-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L156)

<a id="type-36abda7ef7f5a2-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L163)

<a id="type-eb195395dbe149"></a> **`::initialize_reduce_add_linear_combination_f64_f64_f64`**。

<a id="type-eb195395dbe149-8cfee3"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L185)

<a id="type-eb195395dbe149-50e82e"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementWorkspace>::value, ElementAccumulator, ElementCompute >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L190)

<a id="type-eb195395dbe149-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reduction/reduction_device.cu#L197)

<a id="type-ad68c2ca7b45dc"></a> **`::launch_hgemm_mma_stages_block_swizzle_tn_cute`**。

<a id="type-ad68c2ca7b45dc-9ce902"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, make_layout(make_shape(Int<8>{}, Int<BK>{}), make_stride(Int<BK>{}, Int<1>{}))))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L227)

<a id="type-ad68c2ca7b45dc-ecb420"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, make_shape(Int<BM>{}, Int<BK>{}, Int<KStage>{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L230)

<a id="type-ad68c2ca7b45dc-c7e57c"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, make_shape(Int<BN>{}, Int<BK>{}, Int<KStage>{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L232)

<a id="type-ad68c2ca7b45dc-72c820"></a> 矩阵原子类型 `MMA_EU_RepeatT` 在此特化采用 `decltype(make_layout(make_shape( Int<kMmaEURepeatM>{}, Int<kMmaEURepeatN>{}, Int<kMmaEURepeatK>{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L267)

<a id="type-ad68c2ca7b45dc-c0934d"></a> 矩阵原子类型 `MMA_P_T` 在此特化采用 `Tile<Int<kMmaPM>, Int<kMmaPN>, Int<kMmaPK>>`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L270)

<a id="type-ad68c2ca7b45dc-faa3d2"></a> 矩阵原子类型 `MMA` 在此特化采用 `decltype(make_tiled_mma(mma_atom{}, MMA_EU_RepeatT{}, MMA_P_T{}))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L271)

<a id="type-ad68c2ca7b45dc-d6e45e"></a> 共享内存映射 `SmemLayoutAtomC` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, make_layout(make_shape(Int<kMmaPM>{}, Int<kMmaPN>{}), make_stride(Int<kMmaPN>{}, Int<1>{}))))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L324)

<a id="type-ad68c2ca7b45dc-fe1f4b"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomC{}, make_shape(Int<kMmaPM>{}, Int<kMmaPN>{}, Int<kSmemLayoutCBatch>{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L329)

<a id="type-bd40a6e88f444a"></a> **`::load`**。

<a id="type-bd40a6e88f444a-b64940"></a> 坐标到存储偏移的映射 `LoadLayout` 在此特化采用 `typename platform:: conditional<kTranspose, layout::ColumnMajor, layout::RowMajor>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L255)

<a id="type-193b83e322bafa"></a> **`::main`**。

<a id="type-193b83e322bafa-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L899)

<a id="type-53bf02083a1ed6"></a> **`::main`**。

<a id="type-53bf02083a1ed6-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/02_dump_reg_shmem/dump_reg_shmem.cu#L138)

<a id="type-f4b9d6c0a50dbb"></a> **`::main`**。

<a id="type-f4b9d6c0a50dbb-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_layernorm.cu#L899)

<a id="type-7b0df7b279dcbe"></a> **`::matrix_diff_inf_norm`**。

<a id="type-7b0df7b279dcbe-7a9e12"></a> 元素表示 `element_type` 随 `EngineType` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/print_error.hpp#L109)

<a id="type-343183094c6856"></a> **`::matrix_inf_norm`**。

<a id="type-343183094c6856-7a9e12"></a> 元素表示 `element_type` 随 `EngineType` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/print_error.hpp#L66)

<a id="type-6f68a98fb432dc"></a> **`::mma_operator`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-6f68a98fb432dc-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L387)

<a id="type-6f68a98fb432dc-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L388)

<a id="type-6f68a98fb432dc-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L389)

<a id="type-92d840006b206c"></a> **`::mma_operator`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-92d840006b206c-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L387)

<a id="type-92d840006b206c-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L388)

<a id="type-92d840006b206c-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L389)

<a id="type-b2cca3ef4da1cd"></a> **`::mma_operator`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-b2cca3ef4da1cd-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L387)

<a id="type-b2cca3ef4da1cd-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L388)

<a id="type-b2cca3ef4da1cd-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L389)

<a id="type-ab6ead8a5de473"></a> **`::mma_unpack`**。

<a id="type-ab6ead8a5de473-b51568"></a> 矩阵原子类型 `MMATraits` 在此特化采用 `MMA_Traits<MMA_Op, MMA_Args...>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_traits.hpp#L128)

<a id="type-b5287a91beed2a"></a> **`::mma_unpack`**。

<a id="type-b5287a91beed2a-efad7a"></a> 矩阵原子类型 `MMA_Op` 在此特化采用 `typename MMA_Op<AnyMMATraits>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits.hpp#L125)

<a id="type-7488f95415868a"></a> **`::mma_unpack`**。

<a id="type-7488f95415868a-efad7a"></a> 矩阵原子类型 `MMA_Op` 在此特化采用 `typename MMA_Op<AnyMMATraits>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits.hpp#L125)

<a id="type-adf1370b3a0134"></a> **`::operator()`**。

<a id="type-adf1370b3a0134-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L276)

<a id="type-adf1370b3a0134-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L277)

<a id="type-adf1370b3a0134-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L278)

<a id="type-d33f27366ae19f"></a> **`::operator()`**。

<a id="type-d33f27366ae19f-b7161d"></a> 元素或操作数表示 `ElementScale` 随 `IteratorScale` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L93)

<a id="type-d33f27366ae19f-d08a64"></a> 坐标到存储偏移的映射 `LayoutScale` 随 `IteratorScale` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L94)

<a id="type-d33f27366ae19f-9f8e0c"></a> 每线程片段类型 `FragmentScale` 随 `IteratorScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L116)

<a id="type-d33f27366ae19f-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L141)

<a id="type-d33f27366ae19f-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L142)

<a id="type-d33f27366ae19f-9bf50d"></a> 坐标到存储偏移的映射 `LayoutDetailsForB` 在此特化采用 `kernel::LayoutDetailsB<ElementA, ElementB, ArchTag>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L147)

<a id="type-d33f27366ae19f-408668"></a> 缩放表示 `TransformScale` 在此特化采用 `NumericArrayConverter<typename SmemIteratorScale::Fragment::Element, typename FragmentScale::Element, FragmentScale::kElements>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L225)

<a id="type-d33f27366ae19f-55a338"></a> 每线程片段类型 `WarpFragmentScale` 随 `Dequantizer` 的关联类型 `FragmentScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_percol.h#L241)

<a id="type-f7a30d611a5e18"></a> **`::operator()`**。

<a id="type-f7a30d611a5e18-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L443)

<a id="type-f7a30d611a5e18-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L444)

<a id="type-f7a30d611a5e18-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L445)

<a id="type-f7a30d611a5e18-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L731)

<a id="type-f7a30d611a5e18-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L732)

<a id="type-eba24a9980f059"></a> **`::operator()`**。

<a id="type-eba24a9980f059-7c2170"></a> 每线程片段类型 `FragmentOperandB` 在此特化采用 `Array<ElementA, Operator::FragmentB::kElements>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L516)

<a id="type-819f394e6b6d08"></a> **`::operator()`**。

<a id="type-819f394e6b6d08-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L276)

<a id="type-819f394e6b6d08-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L277)

<a id="type-819f394e6b6d08-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L278)

<a id="type-46e63fac7411d5"></a> **`::operator()`**。

<a id="type-46e63fac7411d5-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L276)

<a id="type-46e63fac7411d5-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L277)

<a id="type-46e63fac7411d5-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op.h#L278)

<a id="type-b58979163f4134"></a> **`::operator()`**。

<a id="type-b58979163f4134-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L443)

<a id="type-b58979163f4134-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L444)

<a id="type-b58979163f4134-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L445)

<a id="type-b58979163f4134-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L731)

<a id="type-b58979163f4134-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L732)

<a id="type-52b41b951c45e2"></a> **`::operator()`**。

<a id="type-52b41b951c45e2-7c2170"></a> 每线程片段类型 `FragmentOperandB` 在此特化采用 `Array<ElementA, Operator::FragmentB::kElements>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L557)

<a id="type-f5ffa682ad18b3"></a> **`::operator()`**。

<a id="type-f5ffa682ad18b3-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L443)

<a id="type-f5ffa682ad18b3-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L444)

<a id="type-f5ffa682ad18b3-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L445)

<a id="type-f5ffa682ad18b3-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L731)

<a id="type-f5ffa682ad18b3-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L732)

<a id="type-7b51b1d5b0071b"></a> **`::operator()`**。

<a id="type-7b51b1d5b0071b-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L443)

<a id="type-7b51b1d5b0071b-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L444)

<a id="type-7b51b1d5b0071b-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L445)

<a id="type-7b51b1d5b0071b-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L731)

<a id="type-7b51b1d5b0071b-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L732)

<a id="type-b09e21eb1cd4eb"></a> **`::operator--`**。

<a id="type-b09e21eb1cd4eb-6d2197"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<32, 32>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L523)

<a id="type-b09e21eb1cd4eb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L539)

<a id="type-b09e21eb1cd4eb-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L548)

<a id="type-d40ace2850d403"></a> **`::operator--`**。

<a id="type-d40ace2850d403-6d2197"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<32, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L523)

<a id="type-d40ace2850d403-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L539)

<a id="type-d40ace2850d403-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L548)

<a id="type-c8cf5cab74c73e"></a> **`::operator--`**。

<a id="type-c8cf5cab74c73e-6d2197"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<32, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L523)

<a id="type-c8cf5cab74c73e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L539)

<a id="type-c8cf5cab74c73e-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L548)

<a id="type-8179e935e27da4"></a> **`::ordered_sequence_device`**。

<a id="type-8179e935e27da4-a01db2"></a> 同步对象 `SequenceBarrier` 在此特化采用 `typename OrderedSequenceBarrier<Stages, GroupCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L73)

<a id="type-2847a6b8c0939c"></a> **`::permute_host`**。

<a id="type-2847a6b8c0939c-946083"></a> 坐标到存储偏移的映射 `TensorLayout` 随 `Info` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/gemm_permute.cu#L325)

<a id="type-db0544d085d2bf"></a> **`::permute_host`**。

<a id="type-db0544d085d2bf-946083"></a> 坐标到存储偏移的映射 `TensorLayout` 随 `Info` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/gemm_permute.cu#L325)

<a id="type-3c555fc6528364"></a> **`::pipeline_async_basic_device`**。

<a id="type-3c555fc6528364-25aeab"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineAsync<NumStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L76)

<a id="type-eea90dc6f98f26"></a> **`::pipeline_device`**。

<a id="type-eea90dc6f98f26-e47394"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<NumStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async.cu#L76)

<a id="type-c167a34dd37640"></a> **`::reorder_tensor`**。

<a id="type-c167a34dd37640-a55df4"></a> `TileShape` 的形状在该实例绑定为 16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L436)

<a id="type-3825ef554b388f"></a> **`::reorder_tensor`**。

<a id="type-3825ef554b388f-a55df4"></a> `TileShape` 的形状在该实例绑定为 16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L444)

<a id="type-1b0a84067f13cd"></a> **`::runKernel`**。

<a id="type-1b0a84067f13cd-9c946e"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `typename DefaultKernel<Arch, Element, kMaxK>::Kernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L158)

<a id="type-a4e96040b5e8a5"></a> **`::run_fp4_gemv_device`**。

<a id="type-a4e96040b5e8a5-9ceec1"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L793)

<a id="type-a4e96040b5e8a5-621370"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L797)

<a id="type-a4e96040b5e8a5-6a3344"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L804)

<a id="type-a4e96040b5e8a5-44136b"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L806)

<a id="type-a4e96040b5e8a5-3ec5c1"></a> 元素或操作数表示 `ElementAccumulatorMainloop` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L808)

<a id="type-a4e96040b5e8a5-661255"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 16×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L822)

<a id="type-c85ad5d4cd5b96"></a> **`::run_grouped`**。

<a id="type-c85ad5d4cd5b96-da1038"></a> 最终 kernel 类型 `AttentionKernel` 在此特化采用 `typename gemm::kernel::DefaultFMHAGrouped< half_t, arch::Sm80, true, kQueriesPerBlock, kKeysPerBlock, kMaxK, GroupScheduleMode_ >::FMHAKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L1068)

<a id="type-0f3fc3ee8f6b20"></a> **`::run_grouped`**。

<a id="type-0f3fc3ee8f6b20-da1038"></a> 最终 kernel 类型 `AttentionKernel` 在此特化采用 `typename gemm::kernel::DefaultFMHAGrouped< half_t, arch::Sm80, true, kQueriesPerBlock, kKeysPerBlock, kMaxK, GroupScheduleMode_ >::FMHAKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L1068)

<a id="type-e4cf939cb9a626"></a> **`::run_kernel_`**。

<a id="type-e4cf939cb9a626-14bd37"></a> 坐标到存储偏移的映射 `LayoutScaleZero` 在此特化采用 `typename use_dq_gemm<Mma>::LayoutScaleZero`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cutlass_kernel.h#L460)

<a id="type-43d50fc61d7af0"></a> **`::sm90_dispatch_moe_mixed_dtype_gemm_to_cutlass`**。

<a id="type-43d50fc61d7af0-8bc495"></a> `_Ntile` 的编译期表示在该实例绑定为 `Int<Ntile>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws_mixed_dtype.h#L175)

<a id="type-43d50fc61d7af0-f57c06"></a> `_Ktile` 的编译期表示在该实例绑定为 `Int<Ktile>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws_mixed_dtype.h#L176)

<a id="type-9ee78c352ae668"></a> **`::sm90_generic_mixed_moe_gemm_kernelLauncher`**。

<a id="type-9ee78c352ae668-94f32d"></a> 元素或操作数表示 `ElementB_` 在此特化采用 `typename TllmToCutlassTypeAdapter<WeightType>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L88)

<a id="type-9ee78c352ae668-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L97)

<a id="type-9ee78c352ae668-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L98)

<a id="type-9ee78c352ae668-6ed70b"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `std::conditional_t<use_wfp4a16, float_ue8m0_t, TmaWarpSpecializedGroupedGemmInput::INT4GroupwiseParams::SFA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L109)

<a id="type-9ee78c352ae668-aa18d2"></a> 元素或操作数表示 `ElementScalePacked` 在此特化采用 `Array<ElementScale, PackedScalesNum>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L112)

<a id="type-9ee78c352ae668-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L113)

<a id="type-9ee78c352ae668-179fa0"></a> tile 几何 `TileShape` 在此特化采用 `CTAShape`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L132)

<a id="type-9ee78c352ae668-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L133)

<a id="type-9ee78c352ae668-98c0be"></a> GEMM kernel 在此以问题形状 `gemm::GroupProblemShape<Shape<int, int, int>>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L163)

<a id="type-9ee78c352ae668-478bb3"></a> 坐标步长 `StrideS` 随 `CollectiveMainloop` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_mixed_input_launcher.inl#L170)

<a id="type-95a61f299baab2"></a> **`::stride_to_layout_tag_A`**。

<a id="type-95a61f299baab2-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L214)

<a id="type-80a62a70e822a3"></a> **`::stride_to_layout_tag_A`**。

<a id="type-80a62a70e822a3-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L214)

<a id="type-4b2e80336f8e67"></a> **`::stride_to_layout_tag_B`**。

<a id="type-4b2e80336f8e67-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L238)

<a id="type-f0dccec4b9bb7b"></a> **`::stride_to_layout_tag_B`**。

<a id="type-f0dccec4b9bb7b-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L238)

<a id="type-8e9adb5e30aa18"></a> **`::stride_to_layout_tag_C`**。

<a id="type-8e9adb5e30aa18-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/layout.hpp#L256)

<a id="type-8e8b138c57426f"></a> **`::stride_to_layout_tag_C`**。

<a id="type-8e8b138c57426f-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/layout.hpp#L256)

<a id="type-9ad1c648efb454"></a> **`::strided_batch_gemm_dispatch_sm89`**。

<a id="type-9ad1c648efb454-02d6c5"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1601)

<a id="type-9ad1c648efb454-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1603)

<a id="type-9ad1c648efb454-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1604)

<a id="type-9ad1c648efb454-34d5a3"></a> `TileShape` 的M/N/K 形状在该实例绑定为 32×128×128。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1606)

<a id="type-9ad1c648efb454-bffcc4"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `ada_blockwise_gemm::AdaBlockwiseGemmKernel<KT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1610)

<a id="type-1850fad2ff0506"></a> **`::transform`**。

<a id="type-1850fad2ff0506-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L813)

<a id="type-1850fad2ff0506-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L814)

<a id="type-8cffc5c97dc11c"></a> **`::transform`**。

<a id="type-8cffc5c97dc11c-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L813)

<a id="type-8cffc5c97dc11c-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L814)

<a id="type-769e8ff5683d09"></a> **`::transform`**。

<a id="type-769e8ff5683d09-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L813)

<a id="type-769e8ff5683d09-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L814)

<a id="type-3637fed24843fd"></a> **`::transform`**。

<a id="type-3637fed24843fd-df423c"></a> 矩阵乘加路径 `InstMmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L813)

<a id="type-3637fed24843fd-ac4977"></a> 矩阵乘加路径 `InstMmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L814)

<a id="type-9ff46de33073e2"></a> **`::transform_test`**。

<a id="type-9ff46de33073e2-258e9a"></a> 最终 kernel 类型 `TransformKernel` 在此特化采用 `transform::kernel::ConvFilterFormatTransformer<SrcFormat, DstFormat, 4, Element, Alignment>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/kernel/filter_format_transformer.cu#L116)

<a id="type-890cfb216db392"></a> **`AccumLambdaIteratorSm70`**。

<a id="type-890cfb216db392-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L139)

<a id="type-8bb24a9b352d21"></a> **`AccumLambdaIteratorSm70`**。

<a id="type-8bb24a9b352d21-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L139)

<a id="type-3b73a4f76423f0"></a> **`AccumulatorSharedStorage`**。

<a id="type-3b73a4f76423f0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L90)

<a id="type-0c937104f8713c"></a> **`AccumulatorSharedStorage`**。

<a id="type-0c937104f8713c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L90)

<a id="type-54cfc8f2834042"></a> **`AccumulatorSharedStorage`**。

<a id="type-54cfc8f2834042-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L90)

<a id="type-be327975430e2e"></a> **`AffineRank2ColumnMajor`**。

<a id="type-be327975430e2e-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L748)

<a id="type-53f63ea95dfa5e"></a> **`AffineRank2ColumnMajor`**。

<a id="type-53f63ea95dfa5e-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/matrix.h#L758)

<a id="type-593bebddbcfeda"></a> **`AffineRank2RowMajor`**。

<a id="type-593bebddbcfeda-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/matrix.h#L856)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
