# PORTABLE gemm · 构建器与关联类型（9）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-1652c53f763db5"></a> **`DefaultMmaWithReduction`**。

<a id="type-1652c53f763db5-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_with_reduction.h#L112)

<a id="type-1652c53f763db5-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_with_reduction.h#L120)

<a id="type-ba1b2fb00f9d6e"></a> **`DefaultMmaWithReduction`**。

<a id="type-ba1b2fb00f9d6e-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_with_reduction.h#L112)

<a id="type-ba1b2fb00f9d6e-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_with_reduction.h#L120)

<a id="type-de75b945b542f6"></a> **`DefaultMmaWithReduction`**。

<a id="type-de75b945b542f6-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_with_reduction.h#L112)

<a id="type-de75b945b542f6-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_with_reduction.h#L120)

<a id="type-f87b9219317006"></a> **`DefaultMmaWithReduction`**。

<a id="type-f87b9219317006-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_with_reduction.h#L112)

<a id="type-f87b9219317006-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_with_reduction.h#L120)

<a id="type-6463a0f0a78229"></a> **`DefaultMmaWithReductionCore`**。

<a id="type-6463a0f0a78229-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_reduction.h#L159)

<a id="type-9fce107b645044"></a> **`DefaultMmaWithReductionCore`**。

<a id="type-9fce107b645044-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_reduction.h#L159)

<a id="type-7d25d881737f97"></a> **`DefaultMmaWithReductionCore`**。

<a id="type-7d25d881737f97-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_reduction.h#L159)

<a id="type-6b24dd0b5e1a9e"></a> **`DefaultMultistageMmaComplex`**。

<a id="type-6b24dd0b5e1a9e-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex.h#L132)

<a id="type-6b24dd0b5e1a9e-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex.h#L140)

<a id="type-8d2165a379ef17"></a> **`DefaultMultistageMmaComplex`**。

<a id="type-8d2165a379ef17-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex.h#L132)

<a id="type-8d2165a379ef17-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex.h#L140)

<a id="type-710ed509e9c793"></a> **`DefaultMultistageMmaComplex`**。

<a id="type-710ed509e9c793-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex.h#L132)

<a id="type-710ed509e9c793-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex.h#L140)

<a id="type-8c60c3e8658509"></a> **`DefaultMultistageTrmmComplex`**。

<a id="type-8c60c3e8658509-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_trmm_complex.h#L148)

<a id="type-8c60c3e8658509-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_trmm_complex.h#L158)

<a id="type-5f05b74a9dd06c"></a> **`DefaultMultistageTrmmComplex`**。

<a id="type-5f05b74a9dd06c-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_trmm_complex.h#L148)

<a id="type-5f05b74a9dd06c-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_trmm_complex.h#L158)

<a id="type-8d7982b36eca4b"></a> **`DefaultMultistageTrmmComplex`**。

<a id="type-8d7982b36eca4b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_trmm_complex.h#L148)

<a id="type-8d7982b36eca4b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_trmm_complex.h#L158)

<a id="type-b8018f544b1043"></a> **`DefaultScaleIteratorsMultistage<MmaShape, Element, Layout, QuantOp, Alignment, std::enable_if_t<!isFinegrained(QuantOp)>>`**。

<a id="type-b8018f544b1043-382d2a"></a> 线程到元素的映射 `IteratorScaleThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap<layout::PitchLinearShape<MmaShape::kN, 1>, MmaShape::kN / Alignment, Alignment>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L58)

<a id="type-b8018f544b1043-a75541"></a> 访问器类型与遍历方向 `IteratorScale` 在此特化采用 `transform::threadblock::PredicatedTileIterator< MatrixShape<1, MmaShape::kN>, Element, Layout, 0, IteratorScaleThreadMap, Alignment>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L64)

<a id="type-b8018f544b1043-74ab81"></a> 访问器类型与遍历方向 `SmemIteratorScale` 在此特化采用 `IteratorScale`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L67)

<a id="type-a1f4f92bc38cd9"></a> **`DefaultScaleIteratorsMultistage<MmaShape, Element, Layout, QuantOp, Alignment, std::enable_if_t<isFinegrained(QuantOp)>>`**。

<a id="type-a1f4f92bc38cd9-c880c9"></a> 访问器类型与遍历方向 `IteratorScale` 在此特化采用 `transform::threadblock::FineGrainedScaleZeroIterator< MatrixShape<1, MmaShape::kN>, Element, Layout, 0, Alignment>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L43)

<a id="type-a1f4f92bc38cd9-74ab81"></a> 访问器类型与遍历方向 `SmemIteratorScale` 在此特化采用 `IteratorScale`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h#L46)

<a id="type-8eb399efb802e9"></a> **`DefaultScaleIteratorsPipelined<MmaShape, Element, Layout, QuantOp, Alignment, std::enable_if_t<!isFinegrained(QuantOp)>>`**。

<a id="type-8eb399efb802e9-382d2a"></a> 线程到元素的映射 `IteratorScaleThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap<layout::PitchLinearShape<MmaShape::kN, 1>, MmaShape::kN / Alignment, Alignment>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L63)

<a id="type-8eb399efb802e9-bca112"></a> 共享内存侧类型 `SmemScaleType` 在此特化采用 `half_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L66)

<a id="type-8eb399efb802e9-a75541"></a> 访问器类型与遍历方向 `IteratorScale` 在此特化采用 `transform::threadblock::PredicatedTileIterator< MatrixShape<1, MmaShape::kN>, Element, Layout, 0, IteratorScaleThreadMap, Alignment>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L70)

<a id="type-8eb399efb802e9-99e77d"></a> 访问器类型与遍历方向 `SmemIteratorScale` 在此特化采用 `transform::threadblock::PredicatedTileIterator<MatrixShape<1, MmaShape::kN>, SmemScaleType, Layout, 0, IteratorScaleThreadMap, Alignment>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L73)

<a id="type-80d98eaf7f2b73"></a> **`DefaultScaleIteratorsPipelined<MmaShape, Element, Layout, QuantOp, Alignment, std::enable_if_t<isFinegrained(QuantOp)>>`**。

<a id="type-80d98eaf7f2b73-bca112"></a> 共享内存侧类型 `SmemScaleType` 在此特化采用 `half_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L44)

<a id="type-80d98eaf7f2b73-c880c9"></a> 访问器类型与遍历方向 `IteratorScale` 在此特化采用 `transform::threadblock::FineGrainedScaleZeroIterator< MatrixShape<1, MmaShape::kN>, Element, Layout, 0, Alignment>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L47)

<a id="type-80d98eaf7f2b73-a1f0f5"></a> 访问器类型与遍历方向 `SmemIteratorScale` 在此特化采用 `transform::threadblock::FineGrainedScaleZeroIterator< MatrixShape<1, MmaShape::kN>, SmemScaleType, Layout, 0, Alignment>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h#L50)

<a id="type-9e48c906385612"></a> **`DefaultSparseGemm`**。

<a id="type-9e48c906385612-119c2a"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::SparseGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_sparse.h#L183)

<a id="type-5dd6c9d226bbd3"></a> **`DefaultSparseGemm`**。

<a id="type-5dd6c9d226bbd3-119c2a"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::SparseGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_sparse.h#L183)

<a id="type-1418510cb9ad6a"></a> **`DefaultSparseGemm`**。

<a id="type-1418510cb9ad6a-119c2a"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::SparseGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_sparse.h#L183)

<a id="type-d3110d03d26c26"></a> **`DefaultSparseGemmWithAbsmax`**。

<a id="type-d3110d03d26c26-5ac553"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::SparseGemmWithAbsmax<typename GemmBase::Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_sparse_with_absmax.h#L150)

<a id="type-2e19c304f3165d"></a> **`DefaultSparseGemmWithAbsmax`**。

<a id="type-2e19c304f3165d-5ac553"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::SparseGemmWithAbsmax<typename GemmBase::Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_sparse_with_absmax.h#L150)

<a id="type-af66a348bd1b8f"></a> **`DefaultSparseGemmWithVisitor`**。

<a id="type-af66a348bd1b8f-551cc1"></a> 元素或操作数表示 `ElementEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_sparse_with_visitor.h#L171)

<a id="type-af66a348bd1b8f-6090fd"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::EpilogueWithVisitorCallbacks< BaseEpilogue, FusionCallbacks, EpilogueStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_sparse_with_visitor.h#L184)

<a id="type-af66a348bd1b8f-266acd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::SparseGemmWithEpilogueVisitor<Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_sparse_with_visitor.h#L190)

<a id="type-4996731e580823"></a> **`DefaultSparseGemmWithVisitor`**。

<a id="type-4996731e580823-551cc1"></a> 元素或操作数表示 `ElementEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_sparse_with_visitor.h#L171)

<a id="type-4996731e580823-6090fd"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::EpilogueWithVisitorCallbacks< BaseEpilogue, FusionCallbacks, EpilogueStages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_sparse_with_visitor.h#L184)

<a id="type-4996731e580823-266acd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::SparseGemmWithEpilogueVisitor<Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_sparse_with_visitor.h#L190)

<a id="type-47a041f960d93d"></a> **`DefaultSparseMma`**。

<a id="type-47a041f960d93d-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_sparse_mma.h#L153)

<a id="type-47a041f960d93d-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_sparse_mma.h#L161)

<a id="type-47a041f960d93d-b65d0a"></a> 坐标到存储偏移的映射 `LayoutE` 随 `MmaCore` 的关联类型 `GmemLayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_sparse_mma.h#L170)

<a id="type-47a041f960d93d-a42603"></a> 线程到元素的映射 `ThreadMapE` 随 `MmaCore` 的关联类型 `IteratorThreadMapE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_sparse_mma.h#L171)

<a id="type-7b789ac7b5994e"></a> **`DefaultSparseMma`**。

<a id="type-7b789ac7b5994e-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_sparse_mma.h#L153)

<a id="type-7b789ac7b5994e-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_sparse_mma.h#L161)

<a id="type-7b789ac7b5994e-b65d0a"></a> 坐标到存储偏移的映射 `LayoutE` 随 `MmaCore` 的关联类型 `GmemLayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_sparse_mma.h#L170)

<a id="type-7b789ac7b5994e-a42603"></a> 线程到元素的映射 `ThreadMapE` 随 `MmaCore` 的关联类型 `IteratorThreadMapE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_sparse_mma.h#L171)

<a id="type-07d3ca3492a37f"></a> **`DefaultSparseMma`**。

<a id="type-07d3ca3492a37f-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_sparse_mma.h#L153)

<a id="type-07d3ca3492a37f-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_sparse_mma.h#L161)

<a id="type-07d3ca3492a37f-b65d0a"></a> 坐标到存储偏移的映射 `LayoutE` 随 `MmaCore` 的关联类型 `GmemLayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_sparse_mma.h#L170)

<a id="type-07d3ca3492a37f-a42603"></a> 线程到元素的映射 `ThreadMapE` 随 `MmaCore` 的关联类型 `IteratorThreadMapE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_sparse_mma.h#L171)

<a id="type-ba77f5b7a6f542"></a> **`DefaultSparseMma`**。

<a id="type-ba77f5b7a6f542-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_sparse_mma.h#L153)

<a id="type-ba77f5b7a6f542-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_sparse_mma.h#L161)

<a id="type-ba77f5b7a6f542-b65d0a"></a> 坐标到存储偏移的映射 `LayoutE` 随 `MmaCore` 的关联类型 `GmemLayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_sparse_mma.h#L170)

<a id="type-ba77f5b7a6f542-a42603"></a> 线程到元素的映射 `ThreadMapE` 随 `MmaCore` 的关联类型 `IteratorThreadMapE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_sparse_mma.h#L171)

<a id="type-fd30a7a3d369bb"></a> **`DefaultSymm`**。

<a id="type-fd30a7a3d369bb-2ef2fc"></a> 坐标到存储偏移的映射 `LayoutAMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), typename layout::LayoutTranspose<LayoutA>::type, LayoutA >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_symm.h#L191)

<a id="type-fd30a7a3d369bb-b24473"></a> 坐标到存储偏移的映射 `LayoutBMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), LayoutB, typename layout::LayoutTranspose<LayoutB>::type >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_symm.h#L196)

<a id="type-fd30a7a3d369bb-fa6d57"></a> 最终 kernel 类型 `SymmKernel` 在此特化采用 `kernel::SymmUniversal<Mma1, Mma2, Epilogue, ThreadblockSwizzle, kSideModeA, kFillModeA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_symm.h#L219)

<a id="type-26e40d01f53252"></a> **`DefaultSymm`**。

<a id="type-26e40d01f53252-2ef2fc"></a> 坐标到存储偏移的映射 `LayoutAMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), typename layout::LayoutTranspose<LayoutA>::type, LayoutA >::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_symm.h#L191)

<a id="type-26e40d01f53252-b24473"></a> 坐标到存储偏移的映射 `LayoutBMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), LayoutB, typename layout::LayoutTranspose<LayoutB>::type >::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_symm.h#L196)

<a id="type-26e40d01f53252-fa6d57"></a> 最终 kernel 类型 `SymmKernel` 在此特化采用 `kernel::SymmUniversal<Mma1, Mma2, Epilogue, ThreadblockSwizzle, kSideModeA, kFillModeA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_symm.h#L219)

<a id="type-743436d5a87454"></a> **`DefaultSymm`**。

<a id="type-743436d5a87454-2ef2fc"></a> 坐标到存储偏移的映射 `LayoutAMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), typename layout::LayoutTranspose<LayoutA>::type, LayoutA >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_symm.h#L191)

<a id="type-743436d5a87454-b24473"></a> 坐标到存储偏移的映射 `LayoutBMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), LayoutB, typename layout::LayoutTranspose<LayoutB>::type >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_symm.h#L196)

<a id="type-743436d5a87454-fa6d57"></a> 最终 kernel 类型 `SymmKernel` 在此特化采用 `kernel::SymmUniversal<Mma1, Mma2, Epilogue, ThreadblockSwizzle, kSideModeA, kFillModeA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_symm.h#L219)

<a id="type-538e2fac36581f"></a> **`DefaultSymmComplex`**。

<a id="type-538e2fac36581f-2ef2fc"></a> 坐标到存储偏移的映射 `LayoutAMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), typename layout::LayoutTranspose<LayoutA>::type, LayoutA >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/default_symm_complex.h#L182)

<a id="type-538e2fac36581f-b24473"></a> 坐标到存储偏移的映射 `LayoutBMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), LayoutB, typename layout::LayoutTranspose<LayoutB>::type >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/default_symm_complex.h#L187)

<a id="type-538e2fac36581f-fa6d57"></a> 最终 kernel 类型 `SymmKernel` 在此特化采用 `kernel::SymmUniversal<Mma1, Mma2, Epilogue, ThreadblockSwizzle, kSideModeA, kFillModeA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/default_symm_complex.h#L208)

<a id="type-f8e574be6b6ede"></a> **`DefaultSymmComplex`**。

<a id="type-f8e574be6b6ede-2ef2fc"></a> 坐标到存储偏移的映射 `LayoutAMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), typename layout::LayoutTranspose<LayoutA>::type, LayoutA >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_symm_complex.h#L182)

<a id="type-f8e574be6b6ede-b24473"></a> 坐标到存储偏移的映射 `LayoutBMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), LayoutB, typename layout::LayoutTranspose<LayoutB>::type >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_symm_complex.h#L187)

<a id="type-f8e574be6b6ede-fa6d57"></a> 最终 kernel 类型 `SymmKernel` 在此特化采用 `kernel::SymmUniversal<Mma1, Mma2, Epilogue, ThreadblockSwizzle, kSideModeA, kFillModeA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_symm_complex.h#L208)

<a id="type-8a7be554cf4913"></a> **`DefaultSymmComplex`**。

<a id="type-8a7be554cf4913-2ef2fc"></a> 坐标到存储偏移的映射 `LayoutAMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), typename layout::LayoutTranspose<LayoutA>::type, LayoutA >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_symm_complex.h#L182)

<a id="type-8a7be554cf4913-b24473"></a> 坐标到存储偏移的映射 `LayoutBMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), LayoutB, typename layout::LayoutTranspose<LayoutB>::type >::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_symm_complex.h#L187)

<a id="type-8a7be554cf4913-fa6d57"></a> 最终 kernel 类型 `SymmKernel` 在此特化采用 `kernel::SymmUniversal<Mma1, Mma2, Epilogue, ThreadblockSwizzle, kSideModeA, kFillModeA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_symm_complex.h#L208)

<a id="type-ae59df64299420"></a> **`DefaultSymmComplex`**。

<a id="type-ae59df64299420-2ef2fc"></a> 坐标到存储偏移的映射 `LayoutAMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), typename layout::LayoutTranspose<LayoutA>::type, LayoutA >::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_symm_complex.h#L182)

<a id="type-ae59df64299420-b24473"></a> 坐标到存储偏移的映射 `LayoutBMma2` 在此特化采用 `typename platform::conditional< (kSideModeA == SideMode::kLeft), LayoutB, typename layout::LayoutTranspose<LayoutB>::type >::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_symm_complex.h#L187)

<a id="type-ae59df64299420-fa6d57"></a> 最终 kernel 类型 `SymmKernel` 在此特化采用 `kernel::SymmUniversal<Mma1, Mma2, Epilogue, ThreadblockSwizzle, kSideModeA, kFillModeA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_symm_complex.h#L208)

<a id="type-e02bef62598c14"></a> **`DefaultTrmm`**。

<a id="type-e02bef62598c14-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_trmm.h#L167)

<a id="type-e02bef62598c14-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_trmm.h#L176)

<a id="type-15a1e94fdc93cc"></a> **`DefaultTrmm`**。

<a id="type-15a1e94fdc93cc-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_trmm.h#L167)

<a id="type-15a1e94fdc93cc-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_trmm.h#L176)

<a id="type-68d6d1a7b71788"></a> **`DefaultTrmm`**。

<a id="type-68d6d1a7b71788-b231ac"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal<Mma, Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_trmm.h#L192)

<a id="type-84e2f9e93a888d"></a> **`DefaultTrmm`**。

<a id="type-84e2f9e93a888d-b231ac"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal<Mma, Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_trmm.h#L192)

<a id="type-e2080a115027df"></a> **`DefaultTrmm`**。

<a id="type-e2080a115027df-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_trmm.h#L167)

<a id="type-e2080a115027df-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_trmm.h#L176)

<a id="type-e2bbbd56f89e3b"></a> **`DefaultTrmm`**。

<a id="type-e2bbbd56f89e3b-b231ac"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal<Mma, Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_trmm.h#L192)

<a id="type-2710c0ebe6d224"></a> **`DefaultTrmm`**。

<a id="type-2710c0ebe6d224-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_trmm.h#L167)

<a id="type-2710c0ebe6d224-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_trmm.h#L176)

<a id="type-17413046bbeeeb"></a> **`DefaultTrmmComplex`**。

<a id="type-17413046bbeeeb-b231ac"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal<Mma, Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_trmm_complex.h#L188)

<a id="type-a1c22c9086a2b9"></a> **`DefaultTrmmComplex`**。

<a id="type-a1c22c9086a2b9-b231ac"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal<Mma, Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_trmm_complex.h#L188)

<a id="type-7133c7dd53f146"></a> **`DefaultTrmmComplex`**。

<a id="type-7133c7dd53f146-b231ac"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal<Mma, Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_trmm_complex.h#L188)

<a id="type-8069882988b4be"></a> **`DefaultTrmmUniversal`**。

<a id="type-8069882988b4be-8ab4e5"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal< typename DefaultTrmmKernel::Mma, typename DefaultTrmmKernel::Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_trmm_universal.h#L222)

<a id="type-da922810ad5934"></a> **`DefaultTrmmUniversal`**。

<a id="type-da922810ad5934-8ab4e5"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal< typename DefaultTrmmKernel::Mma, typename DefaultTrmmKernel::Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_trmm_universal.h#L222)

<a id="type-cf368481e6a049"></a> **`DefaultTrmmUniversal`**。

<a id="type-cf368481e6a049-8ab4e5"></a> 最终 kernel 类型 `TrmmKernel` 在此特化采用 `kernel::TrmmUniversal< typename DefaultTrmmKernel::Mma, typename DefaultTrmmKernel::Epilogue, ThreadblockSwizzle, kSideMode, kFillMode, kDiagType >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_trmm_universal.h#L222)

<a id="type-5e3c86aeba12df"></a> **`DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`**。

<a id="type-5e3c86aeba12df-6dbe7a"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `RegularWarpIterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L137)

<a id="type-b842aa77ea05cc"></a> **`DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`**。

<a id="type-b842aa77ea05cc-6dbe7a"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `RegularWarpIterator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L137)

<a id="type-306d0fe10da2ba"></a> **`Depthwise2dFpropDirectConvActivationIteratorFixedStrideDilationParams<layout::TensorNHWC>`**。

<a id="type-306d0fe10da2ba-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L159)

<a id="type-7757b6bf7cbb8a"></a> **`Depthwise2dFpropDirectConvActivationIteratorFixedStrideDilationParams<layout::TensorNHWC>`**。

<a id="type-7757b6bf7cbb8a-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L159)

<a id="type-f7efbaf2ce9add"></a> **`Depthwise2dFpropDirectConvFilterIteratorParams<layout::TensorNHWC>`**。

<a id="type-f7efbaf2ce9add-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L201)

<a id="type-c943272632e7f0"></a> **`Depthwise2dFpropDirectConvFilterIteratorParams<layout::TensorNHWC>`**。

<a id="type-c943272632e7f0-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L201)

<a id="type-30388772e95737"></a> **`Depthwise2dFpropDirectConvParams<layout::TensorNHWC>`**。

<a id="type-30388772e95737-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L78)

<a id="type-554c9375b4b4b3"></a> **`Depthwise2dFpropDirectConvParams<layout::TensorNHWC>`**。

<a id="type-554c9375b4b4b3-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L78)

<a id="type-a5392b06f6741b"></a> **`DepthwiseDirect2dConvSimtTileIterator`**。

<a id="type-a5392b06f6741b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L347)

<a id="type-a5392b06f6741b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L353)

<a id="type-a5392b06f6741b-49682a"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< ThreadOutputShape::kNHW, ThreadOutputShape::kC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L377)

<a id="type-a5392b06f6741b-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L386)

<a id="type-a5392b06f6741b-e271b5"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape< ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L391)

<a id="type-a5392b06f6741b-11d374"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape<ThreadOutputShape::kNHW, ThreadOutputShape::kC>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L688)

<a id="type-a5392b06f6741b-dcb04d"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L696)

<a id="type-a5392b06f6741b-21f2a7"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape<ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L699)

<a id="type-1164a1bb45d9d0"></a> **`DepthwiseDirect2dConvSimtTileIterator`**。

<a id="type-1164a1bb45d9d0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L347)

<a id="type-1164a1bb45d9d0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L353)

<a id="type-1164a1bb45d9d0-49682a"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape< ThreadOutputShape::kNHW, ThreadOutputShape::kC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L377)

<a id="type-1164a1bb45d9d0-f9ddb8"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L386)

<a id="type-1164a1bb45d9d0-e271b5"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape< ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L391)

<a id="type-1164a1bb45d9d0-11d374"></a> 线程 tile `ThreadShape` 在此特化采用 `MatrixShape<ThreadOutputShape::kNHW, ThreadOutputShape::kC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L688)

<a id="type-1164a1bb45d9d0-dcb04d"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<ThreadShape::kRow, ThreadShape::kColumn / Policy::LaneMmaShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L696)

<a id="type-1164a1bb45d9d0-21f2a7"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape<ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/mma_depthwise_simt_tile_iterator.h#L699)

<a id="type-5e97e03a68b9c1"></a> **`DepthwiseDirectConvElementwiseInnerProduct< Shape_, ElementA_, ElementB_, ElementC_, arch::OpMultiplyAdd >`**。

<a id="type-5e97e03a68b9c1-0410b7"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `DepthwiseDirectConvElementwiseInnerProductGeneric<Shape, ElementA, ElementB, ElementC, Operator>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/thread/depthwise_mma.h#L298)

<a id="type-0cb1fe319db64d"></a> **`DepthwiseDirectConvElementwiseInnerProduct< Shape_, ElementA_, ElementB_, ElementC_, arch::OpMultiplyAdd >`**。

<a id="type-0cb1fe319db64d-0410b7"></a> 矩阵乘加路径 `ArchMmaOperator` 在此特化采用 `DepthwiseDirectConvElementwiseInnerProductGeneric<Shape, ElementA, ElementB, ElementC, Operator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/thread/depthwise_mma.h#L298)

<a id="type-9a265fc964f54c"></a> **`DepthwiseDirectConvElementwiseInnerProductGeneric`**。

<a id="type-9a265fc964f54c-e37d51"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `conv::thread::ElementwiseInnerProduct< gemm::GemmShape<Shape::kN, Shape::kN, 1>, 1, ElementA, ElementB, ElementC, Operator>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/thread/depthwise_mma.h#L200)

<a id="type-0626dbe4dd01c9"></a> **`DepthwiseDirectConvElementwiseInnerProductGeneric`**。

<a id="type-0626dbe4dd01c9-e37d51"></a> 矩阵乘加路径 `MmaOp` 在此特化采用 `conv::thread::ElementwiseInnerProduct< gemm::GemmShape<Shape::kN, Shape::kN, 1>, 1, ElementA, ElementB, ElementC, Operator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/thread/depthwise_mma.h#L200)

<a id="type-8ced6c41edf3a7"></a> **`DepthwiseDirectConvMmaBase`**。

<a id="type-8ced6c41edf3a7-37bf04"></a> warp 分解 `WarpCount` 在此特化采用 `gemm:: GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_base.h#L117)

<a id="type-8ced6c41edf3a7-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_base.h#L128)

<a id="type-8ced6c41edf3a7-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_base.h#L131)

<a id="type-c3681db792aa05"></a> **`DepthwiseDirectConvMmaBase`**。

<a id="type-c3681db792aa05-37bf04"></a> warp 分解 `WarpCount` 在此特化采用 `gemm:: GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_base.h#L117)

<a id="type-c3681db792aa05-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_base.h#L128)

<a id="type-c3681db792aa05-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_base.h#L131)

<a id="type-a20cb58597e270"></a> **`DepthwiseDirectConvMmaCoreWithLaneAccessSize`**。

<a id="type-a20cb58597e270-5f78d1"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L569)

<a id="type-a20cb58597e270-a52a6e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L596)

<a id="type-a20cb58597e270-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L597)

<a id="type-a20cb58597e270-d4b4d4"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, 1>, kThreads, kElementsPerAccessA >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L605)

<a id="type-a20cb58597e270-14a1c6"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `IteratorThreadMapA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L612)

<a id="type-a20cb58597e270-4c4fef"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, FilterShape::kCount>, kThreads, kElementsPerAccessB >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L625)

<a id="type-a20cb58597e270-79f946"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `IteratorThreadMapB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L632)

<a id="type-a20cb58597e270-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L680)

<a id="type-a20cb58597e270-adbc70"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<ActivationShape::kC, ActivationShape::kNHW>, kThreads, kElementsPerAccessA >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L837)

<a id="type-14cfa28bf77028"></a> **`DepthwiseDirectConvMmaCoreWithLaneAccessSize`**。

<a id="type-14cfa28bf77028-5f78d1"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, 1 >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L569)

<a id="type-14cfa28bf77028-a52a6e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L596)

<a id="type-14cfa28bf77028-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L597)

<a id="type-14cfa28bf77028-d4b4d4"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, 1>, kThreads, kElementsPerAccessA >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L605)

<a id="type-14cfa28bf77028-14a1c6"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `IteratorThreadMapA`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L612)

<a id="type-14cfa28bf77028-4c4fef"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, FilterShape::kCount>, kThreads, kElementsPerAccessB >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L625)

<a id="type-14cfa28bf77028-79f946"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `IteratorThreadMapB`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L632)

<a id="type-14cfa28bf77028-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L680)

<a id="type-14cfa28bf77028-adbc70"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<ActivationShape::kC, ActivationShape::kNHW>, kThreads, kElementsPerAccessA >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L837)

<a id="type-bbe7a07be88946"></a> **`DepthwiseFpropActivationDirect2dConvTileAccessIteratorFixedStrideDilation::set_activation_coord`**。

<a id="type-bbe7a07be88946-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L84)

<a id="type-2679d0dcb274e1"></a> **`DepthwiseFpropActivationDirect2dConvTileAccessIteratorFixedStrideDilation::set_activation_coord`**。

<a id="type-2679d0dcb274e1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L84)

<a id="type-7ee58a041cc2a9"></a> **`DepthwiseFpropActivationDirect2dConvTileAccessIteratorOptimized::set_activation_coord`**。

<a id="type-7ee58a041cc2a9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L81)

<a id="type-5a30c232803800"></a> **`DepthwiseFpropActivationDirect2dConvTileAccessIteratorOptimized::set_activation_coord`**。

<a id="type-5a30c232803800-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L81)

<a id="type-48162a49aa5042"></a> **`DepthwiseFpropDirectConvMultipleStage::copy_tiles_and_advance`**。

<a id="type-48162a49aa5042-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L145)

<a id="type-48162a49aa5042-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L146)

<a id="type-48162a49aa5042-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L147)

<a id="type-48162a49aa5042-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L148)

<a id="type-7cd1638a9527b3"></a> **`DepthwiseFpropDirectConvMultipleStage::copy_tiles_and_advance`**。

<a id="type-7cd1638a9527b3-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L145)

<a id="type-7cd1638a9527b3-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L146)

<a id="type-7cd1638a9527b3-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L147)

<a id="type-7cd1638a9527b3-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L148)

<a id="type-3d1efd3d3069d3"></a> **`DepthwiseFpropFilterDirectConvTileAccessIteratorOptimized`**。

<a id="type-3d1efd3d3069d3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_filter_tile_access_iterator_direct_conv_optimized.h#L76)

<a id="type-67584eb3b63163"></a> **`DepthwiseFpropFilterDirectConvTileAccessIteratorOptimized`**。

<a id="type-67584eb3b63163-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_fprop_filter_tile_access_iterator_direct_conv_optimized.h#L76)

<a id="type-da702b26280eaa"></a> **`DepthwiseFpropPipelined::operator()`**。

<a id="type-da702b26280eaa-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L141)

<a id="type-da702b26280eaa-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L142)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
