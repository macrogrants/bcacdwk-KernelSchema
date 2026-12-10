# PORTABLE · 类型如何绑定到实现（33）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-518c12e8671549"></a> `SharedStorageAfterMM0`。`EpilogueOutputOp` 通过 `MemoryEfficientAttentionNormalize` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `output_t`, `output_accum_t`, `DefaultOp::kCount`, `DefaultOp::ElementAccumulator`, `output_accum_t`, `kIsFirst`, `kIsLast`, `cutlass::Array<ElementCompute, kQueriesPerBlock>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L1099)

<a id="body-ae504f00a80f16"></a> `SharedStorageAfterMM0`。`EpilogueOutputOp` 通过 `MemoryEfficientAttentionNormalize` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `output_t`, `output_accum_t`, `DefaultOp::kCount`, `DefaultOp::ElementAccumulator`, `output_accum_t`, `kIsFirst`, `kIsLast`, `cutlass::Array<ElementCompute, kQueriesPerBlock>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L1099)

<a id="body-fecb4d538bb7e8"></a> `SharedStorageAfterMM0`。`Epilogue` 通过 `EpiloguePipelined` 控制回写和归约，模板实参按此版声明的顺序为 `DefaultEpilogue::Shape`, `MM1::Mma::Operator`, `DefaultEpilogue::kPartitionsK`, `MM1::OutputTileIterator`, `DefaultEpilogue::AccumulatorFragmentIterator`, `DefaultEpilogue::WarpTileIterator`, `DefaultEpilogue::SharedLoadIterator`, `EpilogueOutputOp`, `DefaultEpilogue::Padding`, `DefaultEpilogue::kFragmentsPerIteration`, `true`, `MM1::OutputTileIteratorAccum`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L1109)

<a id="body-198a7a7000523f"></a> `SharedStorageAfterMM0`。`Epilogue` 通过 `EpiloguePipelined` 控制回写和归约，模板实参按此版声明的顺序为 `DefaultEpilogue::Shape`, `MM1::Mma::Operator`, `DefaultEpilogue::kPartitionsK`, `MM1::OutputTileIterator`, `DefaultEpilogue::AccumulatorFragmentIterator`, `DefaultEpilogue::WarpTileIterator`, `DefaultEpilogue::SharedLoadIterator`, `EpilogueOutputOp`, `DefaultEpilogue::Padding`, `DefaultEpilogue::kFragmentsPerIteration`, `true`, `MM1::OutputTileIteratorAccum`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L1109)

<a id="body-ce3697e07e7550"></a> `Sm100TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L566)

<a id="body-4ebf990b1a9f81"></a> `Sm100TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/detail.hpp#L570)

<a id="body-bf8cc39f288d4d"></a> `Sm100TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/detail.hpp#L498)

<a id="body-770130845e21db"></a> `Sm100TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/detail.hpp#L566)

<a id="body-f59eccbf2fb1cf"></a> `Sm100TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/detail.hpp#L566)

<a id="body-cb3b44aefb0d6e"></a> `Sm100TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/detail.hpp#L535)

<a id="body-15afcd655fe204"></a> `Sm90TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/detail.hpp#L283)

<a id="body-8e8e6d3773b1c5"></a> `Sm90TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/detail.hpp#L283)

<a id="body-4547ac51bfed55"></a> `Sm90TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/detail.hpp#L245)

<a id="body-86003c318ba8a0"></a> `Sm90TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/detail.hpp#L283)

<a id="body-216f745f527318"></a> `Sm90TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/detail.hpp#L283)

<a id="body-3372488607e230"></a> `Sm90TmaWarpSpecializedAdapter`。`TensorMapStorage` 在编译时由 `EpilogueOp` 的 `SharedStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/detail.hpp#L282)

<a id="body-fdda28b638a426"></a> `SparseGemm`。`GemmKernel` 通过 `DefaultSparseGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_sparse.h#L255)

<a id="body-a468a8d9f1f1e6"></a> `SparseGemm`。`GemmKernel` 通过 `DefaultSparseGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse.h#L255)

<a id="body-3aca3f26173fa1"></a> `SparseGemm`。`GemmKernel` 通过 `DefaultSparseGemm` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse.h#L255)

<a id="body-79c757ccba6210"></a> `SparseGemmWithAbsmax`。`GemmKernel` 通过 `DefaultSparseGemmWithAbsmax` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L146)

<a id="body-02460f295ac6ee"></a> `SparseGemmWithAbsmax`。`GemmKernel` 通过 `DefaultSparseGemmWithAbsmax` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L146)

<a id="body-ff07cd1f9f8216"></a> `SparseGemmWithVisitor`。`GemmKernel` 通过 `DefaultSparseGemmWithVisitor` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `FusionCallbacks`, `ThreadblockSwizzle`, `kStages`, `Operator`, `EpilogueStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L141)

<a id="body-84766946a91e84"></a> `SparseGemmWithVisitor`。`GemmKernel` 通过 `DefaultSparseGemmWithVisitor` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `FusionCallbacks`, `ThreadblockSwizzle`, `kStages`, `Operator`, `EpilogueStages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_sparse_with_visitor.h#L141)

<a id="body-0d7ac0e189f416"></a> `SparseMmaBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_sparse_base.h#L112)

<a id="body-c73ce5add77afc"></a> `SparseMmaBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_sparse_base.h#L112)

<a id="body-1852209922642c"></a> `SparseMmaBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_sparse_base.h#L112)

<a id="body-d61a5a744a8480"></a> `SparseTestbed`。`Mma` 通过 `SparseMmaMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `CacheOpA`, `IteratorB`, `MmaCore::SmemIteratorB`, `CacheOpB`, `ElementC`, `LayoutC`, `IteratorE`, `MmaCore::SmemIteratorE`, `CacheOpE`, `MmaCore::MmaPolicy`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L200)

<a id="body-b1c5695edb7fc6"></a> `SparseTestbed`。`Mma` 通过 `SparseMmaMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `CacheOpA`, `IteratorB`, `MmaCore::SmemIteratorB`, `CacheOpB`, `ElementC`, `LayoutC`, `IteratorE`, `MmaCore::SmemIteratorE`, `CacheOpE`, `MmaCore::MmaPolicy`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_sparse_testbed.h#L200)

<a id="body-6168fca16ad7bf"></a> `Symm`。`SymmKernel` 通过 `DefaultSymmUniversal` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementAKernel`, `LayoutAKernel`, `kSideModeA`, `kFillModeA`, `kAlignmentAKernel`, `ElementBKernel`, `LayoutBKernel`, `kAlignmentBKernel`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `kBlasMode`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/symm.h#L160)

<a id="body-163c9a9cec37c5"></a> `Symm`。`SymmKernel` 通过 `DefaultSymmUniversal` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementAKernel`, `LayoutAKernel`, `kSideModeA`, `kFillModeA`, `kAlignmentAKernel`, `ElementBKernel`, `LayoutBKernel`, `kAlignmentBKernel`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `kBlasMode`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/symm.h#L160)

<a id="body-ad49bf8d0bc769"></a> `Symm`。`SymmKernel` 通过 `DefaultSymmUniversal` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementAKernel`, `LayoutAKernel`, `kSideModeA`, `kFillModeA`, `kAlignmentAKernel`, `ElementBKernel`, `LayoutBKernel`, `kAlignmentBKernel`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `kBlasMode`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/symm.h#L160)

<a id="body-97e2f9d1603a55"></a> `Symm`。`SymmKernel` 通过 `DefaultSymmUniversal` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementAKernel`, `LayoutAKernel`, `kSideModeA`, `kFillModeA`, `kAlignmentAKernel`, `ElementBKernel`, `LayoutBKernel`, `kAlignmentBKernel`, `ElementC`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueOutputOp`, `ThreadblockSwizzle`, `kStages`, `kSplitKSerial`, `Operator`, `kBlasMode`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L160)

<a id="body-107e9ebf3e1d50"></a> `T`。`T` 在编译时由 `Buffer` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/conversion.cu#L29)

<a id="body-550008bc2e4e29"></a> `TOptionData`。运算类型 `TOptionData` 在此特化采用 `struct { float S; float X; float T; float R; float V; }`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarlo_common.cuh#L50)

<a id="body-81f7d1ad922a01"></a> `TOptionValue`。运算类型 `TOptionValue` 在此特化采用 `struct // #if _CCCL_CUDA_COMPILATION() //__align__(8) // #endif // _CCCL_CUDA_COMPILATION() { float Expected; float Confidence; }`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarlo_common.cuh#L59)

<a id="body-11874dabec1bab"></a> `TaggedOperator`。运算类型 `TaggedOperator` 在此特化采用 `MmaOp`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/mma.h#L50)

<a id="body-f036188ae0ff9b"></a> `TaggedOperator`。运算类型 `TaggedOperator` 在此特化采用 `OpMultiplyAddDequantizeInterleavedBToA_fine_scale`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/mma.h#L63)

<a id="body-c912c42dff00be"></a> `TaggedOperator`。运算类型 `TaggedOperator` 在此特化采用 `OpMultiplyAddDequantizeInterleavedBToA_fine_scalebias`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/mma.h#L69)

<a id="body-d3caadca4212fd"></a> `TaggedOperator`。运算类型 `TaggedOperator` 在此特化采用 `OpMultiplyAddDequantizeInterleavedBToA_percol_scale`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/mma.h#L57)

<a id="body-37246e4c133704"></a> `Testbed`。`ApplyShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `1024`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/35_gemm_softmax/gemm_softmax.cu#L227)

<a id="body-c715ffdc3351cf"></a> `Testbed`。`ApplyShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `1024`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L227)

<a id="body-fc0f4a8e81dcec"></a> `Testbed`。`ApplyShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `1024`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_softmax.cu#L227)

<a id="body-5e5444cfe7a7e0"></a> `Testbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/35_gemm_softmax/gemm_softmax.cu#L259)

<a id="body-fab1a917e04bbe"></a> `Testbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L231)

<a id="body-2044fb3b60f086"></a> `Testbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_softmax.cu#L259)

<a id="body-0c6c5e409051f8"></a> `Testbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L231)

<a id="body-e03ae0865fcc17"></a> `Testbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_softmax.cu#L259)

<a id="body-b7055b0966af81"></a> `Testbed`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/43_ell_block_sparse_gemm/ell_block_sparse_gemm.cu#L231)

<a id="body-4e573ff0d19b56"></a> `Testbed`。`MmaPipelineSingleStage` 通过 `MmaSingleStage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `IteratorB`, `MmaCore::SmemIteratorB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L182)

<a id="body-51396f8cc3eca7"></a> `Testbed`。`MmaPipelineSingleStage` 通过 `MmaSingleStage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `IteratorB`, `MmaCore::SmemIteratorB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L182)

<a id="body-69399f8548c764"></a> `Testbed`。`MmaPipelineTwoStages` 通过 `MmaPipelined` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `IteratorB`, `MmaCore::SmemIteratorB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L188)

<a id="body-6d575e7c0041e6"></a> `Testbed`。`MmaPipelineTwoStages` 通过 `MmaPipelined` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `IteratorB`, `MmaCore::SmemIteratorB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed.h#L188)

<a id="body-90bc28bb725f1e"></a> `Testbed`。`Mma` 通过 `MmaMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `CacheOpA`, `IteratorB`, `MmaCore::SmemIteratorB`, `CacheOpB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L178)

<a id="body-7e1b8829f456a6"></a> `Testbed`。`Mma` 通过 `MmaMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `CacheOpA`, `IteratorB`, `MmaCore::SmemIteratorB`, `CacheOpB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage_testbed.h#L166)

<a id="body-0d1b8a43ba1724"></a> `Testbed`。`Mma` 通过 `MmaMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `CacheOpA`, `IteratorB`, `MmaCore::SmemIteratorB`, `CacheOpB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed.h#L166)

<a id="body-be315dce14171a"></a> `Testbed`。`Mma` 通过 `MmaMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `CacheOpA`, `IteratorB`, `MmaCore::SmemIteratorB`, `CacheOpB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`, `Stages`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage_testbed_slicedk.h#L178)

<a id="body-a2f8f3c41ef20b"></a> `Testbed`。`Mma` 通过 `MmaPipelined` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `IteratorB`, `MmaCore::SmemIteratorB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_testbed_slicedk.h#L184)

<a id="body-4d68ea5b21e6a6"></a> `Testbed`。`Mma` 通过 `MmaPipelined` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `MmaCore::Shape`, `IteratorA`, `MmaCore::SmemIteratorA`, `IteratorB`, `MmaCore::SmemIteratorB`, `ElementC`, `LayoutC`, `MmaCore::MmaPolicy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_testbed_slicedk.h#L184)

<a id="body-7e39b1cf7612df"></a> `TestbedAttention`。`MatrixCoord` 在编译时由 `LayoutP` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L345)

<a id="body-d5d70d2a42ff5d"></a> `TestbedAttention`。`MatrixCoord` 在编译时由 `LayoutP` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L406)

<a id="body-c412d612829f52"></a> `TestbedAttention`。`MatrixCoord` 在编译时由 `LayoutP` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L345)

<a id="body-56b47f4c085314"></a> `TestbedAttention`。`MatrixCoord` 在编译时由 `LayoutP` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L406)

<a id="body-e79eb94f5dd07d"></a> `TestbedAttention`。`MatrixCoord` 在编译时由 `LayoutP` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fused_multihead_attention_variable_seqlen.cu#L406)

<a id="body-3780ef5e71c376"></a> `TestbedAttention`。`MatrixCoord` 在编译时由 `LayoutP` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/fused_multihead_attention_fixed_seqlen.cu#L345)

<a id="body-33bd56f7c2675b"></a> `TestbedConv2dWithReduction`。`TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `ElementAccumulator`, `LayoutC`, `Functor`, `8`, `ElementAccumulator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_with_reduction_testbed.h#L294)

<a id="body-c651b991fb1ba4"></a> `TestbedConv2dWithReduction`。`TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `ElementAccumulator`, `LayoutC`, `Functor`, `8`, `ElementAccumulator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_with_reduction_testbed.h#L294)

<a id="body-5d63258643eb08"></a> `TestbedConv2dWithReduction`。`TensorReduction` 通过 `TensorReduction` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `ElementAccumulator`, `LayoutC`, `Functor`, `8`, `ElementAccumulator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_with_reduction_testbed.h#L294)

<a id="body-9ce62f52a0d9af"></a> `TestbedGrouped`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped.h#L84)

<a id="body-2f8302fa69b096"></a> `TestbedGrouped`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped.h#L84)

<a id="body-8bf96665d7e5b5"></a> `TestbedGrouped`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed_grouped_rank_2k.h#L85)

<a id="body-70acfd3420b85e"></a> `TestbedGrouped`。`MatrixCoord` 在编译时由 `LayoutC` 的 `TensorCoord` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed_grouped_rank_2k.h#L85)

<a id="body-e1aaadcfbeb2ff"></a> `TestbedImpl`。`CollectiveEpilogue` 通过 `conditional_t` 控制回写和归约，模板实参按此版声明的顺序为 `IsDefaultEpilogue<Gemm::GemmKernel::CollectiveEpilogue>::value &#124;&#124; force_legacy_epilogue`, `HostCollectiveDefaultEpilogue<Gemm>`, `HostCollectiveEpilogue<Gemm>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L2676)

<a id="body-96e23ef5ad6c6c"></a> `TestbedImpl`。`CollectiveEpilogue` 通过 `conditional_t` 控制回写和归约，模板实参按此版声明的顺序为 `IsDefaultEpilogue<Gemm::GemmKernel::CollectiveEpilogue>::value &#124;&#124; force_legacy_epilogue`, `HostCollectiveDefaultEpilogue<Gemm>`, `HostCollectiveEpilogue<Gemm>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1881)

<a id="body-ac36b428bf4735"></a> `TestbedImpl`。`CollectiveEpilogue` 通过 `conditional_t` 控制回写和归约，模板实参按此版声明的顺序为 `IsDefaultEpilogue<Gemm::GemmKernel::CollectiveEpilogue>::value &#124;&#124; force_legacy_epilogue`, `HostCollectiveDefaultEpilogue<Gemm>`, `HostCollectiveEpilogue<Gemm>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1805)

<a id="body-090d656408ff96"></a> `TestbedImpl`。`CollectiveEpilogue` 通过 `conditional_t` 控制回写和归约，模板实参按此版声明的顺序为 `IsDefaultEpilogue<Gemm::GemmKernel::CollectiveEpilogue>::value &#124;&#124; force_legacy_epilogue`, `HostCollectiveDefaultEpilogue<Gemm>`, `HostCollectiveEpilogue<Gemm>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L2676)

<a id="body-8dac9c4ed2fa5d"></a> `TestbedImpl`。`CollectiveEpilogue` 通过 `conditional_t` 控制回写和归约，模板实参按此版声明的顺序为 `IsDefaultEpilogue<Gemm::GemmKernel::CollectiveEpilogue>::value &#124;&#124; force_legacy_epilogue`, `HostCollectiveDefaultEpilogue<Gemm>`, `HostCollectiveEpilogue<Gemm>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L2676)

<a id="body-d307aa2d3c7266"></a> `TestbedImpl`。`CollectiveEpilogue` 通过 `conditional_t` 控制回写和归约，模板实参按此版声明的顺序为 `IsDefaultEpilogue<Gemm::GemmKernel::CollectiveEpilogue>::value &#124;&#124; force_legacy_epilogue`, `HostCollectiveDefaultEpilogue<Gemm>`, `HostCollectiveEpilogue<Gemm>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1881)

<a id="body-31601fd63ffec1"></a> `TestbedImpl`。`CollectiveEpilogue` 通过 `conditional_t` 控制回写和归约，模板实参按此版声明的顺序为 `IsDefaultEpilogue<Gemm::GemmKernel::CollectiveEpilogue>::value &#124;&#124; force_legacy_epilogue`, `HostCollectiveDefaultEpilogue<Gemm>`, `HostCollectiveEpilogue<Gemm>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1881)

<a id="body-4d736a7afe6f75"></a> `TestbedImpl`。`CollectiveEpilogue` 通过 `conditional_t` 控制回写和归约，模板实参按此版声明的顺序为 `IsDefaultEpilogue<Gemm::GemmKernel::CollectiveEpilogue>::value &#124;&#124; force_legacy_epilogue`, `HostCollectiveDefaultEpilogue<Gemm>`, `HostCollectiveEpilogue<Gemm>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2163)

<a id="body-8a975f5adf7046"></a> `ThreadMapTestbed`。`CompactThreadmap` 在编译时由 `ThreadMap` 的 `CompactedThreadMap` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L238)

<a id="body-4258421e8edbca"></a> `ThreadMapTestbed`。`CompactThreadmap` 在编译时由 `ThreadMap` 的 `CompactedThreadMap` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L238)

<a id="body-af85d7e212dddf"></a> `TileParams`。`EpilogueOutputOp` 通过 `MemoryEfficientAttentionNormalize` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `output_t`, `output_accum_t`, `DefaultOp::kCount`, `DefaultOp::ElementAccumulator`, `output_accum_t`, `kIsFirst`, `kIsLast`, `cutlass::Array<ElementCompute, kQueriesPerBlock>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L825)

<a id="body-99217c99f47536"></a> `TileParams`。`EpilogueOutputOp` 通过 `MemoryEfficientAttentionNormalize` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `output_t`, `output_accum_t`, `DefaultOp::kCount`, `DefaultOp::ElementAccumulator`, `output_accum_t`, `kIsFirst`, `kIsLast`, `cutlass::Array<ElementCompute, kQueriesPerBlock>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L825)

<a id="body-0c6a3ecc0b408a"></a> `TileParams`。`Epilogue` 通过 `EpiloguePipelined` 控制回写和归约，模板实参按此版声明的顺序为 `DefaultEpilogue::Shape`, `MM1::Mma::Operator`, `DefaultEpilogue::kPartitionsK`, `MM1::OutputTileIterator`, `DefaultEpilogue::AccumulatorFragmentIterator`, `DefaultEpilogue::WarpTileIterator`, `DefaultEpilogue::SharedLoadIterator`, `EpilogueOutputOp`, `DefaultEpilogue::Padding`, `DefaultEpilogue::kFragmentsPerIteration`, `true`, `MM1::OutputTileIteratorAccum`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped.h#L835)

<a id="body-0e422e1406a569"></a> `TileParams`。`Epilogue` 通过 `EpiloguePipelined` 控制回写和归约，模板实参按此版声明的顺序为 `DefaultEpilogue::Shape`, `MM1::Mma::Operator`, `DefaultEpilogue::kPartitionsK`, `MM1::OutputTileIterator`, `DefaultEpilogue::AccumulatorFragmentIterator`, `DefaultEpilogue::WarpTileIterator`, `DefaultEpilogue::SharedLoadIterator`, `EpilogueOutputOp`, `DefaultEpilogue::Padding`, `DefaultEpilogue::kFragmentsPerIteration`, `true`, `MM1::OutputTileIteratorAccum`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped.h#L835)

<a id="body-43e8a80a712ec9"></a> `TileSmemLoader`。`ThreadMap` 通过 `PitchLinearStripminedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::layout::PitchLinearShape< ThreadblockTileShape::kColumn, ThreadblockTileShape::kRow>`, `Threads`, `ElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L54)

<a id="body-698e22adf67b6e"></a> `TileSmemLoader`。`ThreadMap` 通过 `PitchLinearStripminedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::layout::PitchLinearShape< ThreadblockTileShape::kColumn, ThreadblockTileShape::kRow>`, `Threads`, `ElementsPerAccess`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/transform/tile_smem_loader.h#L54)

<a id="body-56b5774f72caaa"></a> `Transpose`。`TransposeShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `4`, `4`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/thread/transpose.h#L54)

<a id="body-201149433bb198"></a> `Transpose`。`TransposeShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `4`, `4`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/thread/transpose.h#L54)

<a id="body-5db3f905c5db6e"></a> `Transpose`。`TransposeShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `4`, `4`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/thread/transpose.h#L54)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
