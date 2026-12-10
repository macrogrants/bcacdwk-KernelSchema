# PORTABLE · 类型如何绑定到实现（30）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-a03708757627c2"></a> `GemmLayernorm`。`EpilogueVisitor` 通过 `EpilogueVisitorLayerNorm` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape`, `DefaultGemmKernel::kThreadCount`, `DefaultGemmKernel::Epilogue::OutputTileIterator`, `DefaultGemmKernel::Epilogue::AccumulatorFragmentIterator::AccumulatorTile`, `ElementCompute`, `ElementVariance`, `ElementMean`, `ElementLayernormCompute`, `EpilogueFunctorOp`, `kIsShiftedVariance`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L793)

<a id="body-1f2321a6386bc7"></a> `GemmLayernorm`。`EpilogueVisitor` 通过 `EpilogueVisitorLayerNorm` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape`, `DefaultGemmKernel::kThreadCount`, `DefaultGemmKernel::Epilogue::OutputTileIterator`, `DefaultGemmKernel::Epilogue::AccumulatorFragmentIterator::AccumulatorTile`, `ElementCompute`, `ElementVariance`, `ElementMean`, `ElementLayernormCompute`, `EpilogueFunctorOp`, `kIsShiftedVariance`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L793)

<a id="body-9cdf4d4bc10def"></a> `GemmLayernorm`。`GemmMainloopFusion` 通过 `GemmLayernormMainloopFusion` 控制乘加主循环，模板实参按此版声明的顺序为 `ElementInputA1`, `LayoutInputA1`, `ElementInputB1`, `LayoutInputB1`, `ElementInputScaleBias`, `LayoutInputScaleBias`, `ElementOutputC1`, `LayoutOutputC1`, `ElementCompute`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueFunctorOp`, `SwizzleThreadBlock`, `kStages1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L828)

<a id="body-2048cb403d00fe"></a> `GemmLayernorm`。`GemmMainloopFusion` 通过 `GemmLayernormMainloopFusion` 控制乘加主循环，模板实参按此版声明的顺序为 `ElementInputA1`, `LayoutInputA1`, `ElementInputB1`, `LayoutInputB1`, `ElementInputScaleBias`, `LayoutInputScaleBias`, `ElementOutputC1`, `LayoutOutputC1`, `ElementCompute`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueFunctorOp`, `SwizzleThreadBlock`, `kStages1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L828)

<a id="body-e65889526a6ece"></a> `GemmLayernorm`。`GemmMainloopFusion` 通过 `GemmLayernormMainloopFusion` 控制乘加主循环，模板实参按此版声明的顺序为 `ElementInputA1`, `LayoutInputA1`, `ElementInputB1`, `LayoutInputB1`, `ElementInputScaleBias`, `LayoutInputScaleBias`, `ElementOutputC1`, `LayoutOutputC1`, `ElementCompute`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `EpilogueFunctorOp`, `SwizzleThreadBlock`, `kStages1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/37_gemm_layernorm_gemm_fusion/gemm_with_layernorm.h#L828)

<a id="body-4bbe1095978fbd"></a> `GemmSimt`。`MmaWarp` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 32, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/20_simt_canonical/simt_canonical.cu#L99)

<a id="body-3e414e2a3b642d"></a> `GemmSimt`。`MmaWarp` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 32, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/20_simt_canonical/simt_canonical.cu#L99)

<a id="body-d2eb5b8cf5eaa3"></a> `GemmSimt`。`MmaWarp` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 32, 8>`, `float`, `cutlass::layout::RowMajor`, `float`, `cutlass::layout::ColumnMajor`, `float`, `cutlass::layout::RowMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/20_simt_canonical/simt_canonical.cu#L99)

<a id="body-de1c8c6ccc803e"></a> `GemmSoftmax`。`EpilogueVisitor` 通过 `EpilogueVisitorSoftmax` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape`, `DefaultGemmKernel::kThreadCount`, `DefaultGemmKernel::Epilogue::OutputTileIterator`, `ElementCompute`, `ElementNorm`, `ElementSum`, `ElementSoftmaxCompute`, `EpilogueFunctorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L399)

<a id="body-ee6e3b9563626b"></a> `GemmSoftmax`。`EpilogueVisitor` 通过 `EpilogueVisitorSoftmax` 控制回写和归约，模板实参按此版声明的顺序为 `ThreadblockShape`, `DefaultGemmKernel::kThreadCount`, `DefaultGemmKernel::Epilogue::OutputTileIterator`, `ElementCompute`, `ElementNorm`, `ElementSum`, `ElementSoftmaxCompute`, `EpilogueFunctorOp`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L399)

<a id="body-37a83f6e669db1"></a> `GemmSoftmax`。`ThreadblockSwizzle` 在编译时由 `cutlass::gemm::threadblock` 的 `GemmBatchedIdentityThreadblockSwizzle` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/35_gemm_softmax/gemm_with_softmax.h#L367)

<a id="body-cb09246883b52d"></a> `GemmSoftmax`。`ThreadblockSwizzle` 在编译时由 `cutlass::gemm::threadblock` 的 `GemmBatchedIdentityThreadblockSwizzle` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/35_gemm_softmax/gemm_with_softmax.h#L367)

<a id="body-e26a9f0a97500d"></a> `GemmSplitKParallel`。`GemmKernel` 通过 `DefaultGemmSplitKParallel` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ConvertScaledOp`, `ThreadblockSwizzle`, `kStages`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_splitk_parallel.h#L154)

<a id="body-fe110f83c43f87"></a> `GemmSplitKParallel`。`GemmKernel` 通过 `DefaultGemmSplitKParallel` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ConvertScaledOp`, `ThreadblockSwizzle`, `kStages`, `Operator`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_splitk_parallel.h#L154)

<a id="body-00c44d7079b532"></a> `GemmSplitKParallel`。`GemmKernel` 通过 `DefaultGemmSplitKParallel` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ConvertScaledOp`, `ThreadblockSwizzle`, `kStages`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_splitk_parallel.h#L154)

<a id="body-74cc5cd54e2f62"></a> `GemmSplitKParallel`。`GemmKernel` 通过 `DefaultGemmSplitKParallel` 封装可发射的 kernel 类型，模板实参按此版声明的顺序为 `ElementA`, `LayoutA`, `kAlignmentA`, `ElementB`, `LayoutB`, `kAlignmentB`, `ElementAccumulator`, `LayoutC`, `ElementAccumulator`, `OperatorClass`, `ArchTag`, `ThreadblockShape`, `WarpShape`, `InstructionShape`, `ConvertScaledOp`, `ThreadblockSwizzle`, `kStages`, `Operator`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_splitk_parallel.h#L154)

<a id="body-6a92e42df83342"></a> `GemmTensorOp`。`GemmTensorOp` 通过 `GemmTensorOp` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<kM, kN, kK>`, `cutlass::gemm::GemmShape<8, 8, 4>`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/19_tensorop_canonical/tensorop_canonical.cu#L268)

<a id="body-1067f3328739f3"></a> `GemmTensorOp`。`GemmTensorOp` 通过 `GemmTensorOp` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<kM, kN, kK>`, `cutlass::gemm::GemmShape<8, 8, 4>`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/19_tensorop_canonical/tensorop_canonical.cu#L268)

<a id="body-86a3dd35925b4b"></a> `GemmTensorOp`。`GemmTensorOp` 通过 `GemmTensorOp` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<kM, kN, kK>`, `cutlass::gemm::GemmShape<8, 8, 4>`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`, `double`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L268)

<a id="body-ee2047a5c91001"></a> `GemmTensorOp`。`MmaWarp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/19_tensorop_canonical/tensorop_canonical.cu#L95)

<a id="body-83119444bf7730"></a> `GemmTensorOp`。`MmaWarp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/19_tensorop_canonical/tensorop_canonical.cu#L95)

<a id="body-0e53a24659f335"></a> `GemmTensorOp`。`MmaWarp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `double`, `cutlass::layout::RowMajor`, `double`, `cutlass::layout::ColumnMajor`, `double`, `cutlass::layout::RowMajor`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/19_tensorop_canonical/tensorop_canonical.cu#L95)

<a id="body-a6a31c0856b6f1"></a> `GemmUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_adapter.h#L183)

<a id="body-be6042ce5eeebf"></a> `GemmUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_adapter.h#L183)

<a id="body-7ecd54fcc817e8"></a> `GemmUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_adapter.h#L190)

<a id="body-6024125739e8ba"></a> `GemmUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_adapter.h#L155)

<a id="body-1e8ee801b8383b"></a> `GemmUniversalAdapter`。`WarpShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< CUTE_STATIC_V(tile_size<0>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaM, CUTE_STATIC_V(tile_size<1>(typename CollectiveMainloop::TiledMma{})) / WarpsInMmaN, CUTE_STATIC_V(tile_size<2>(typename CollectiveMainloop::TiledMma{}))>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/device/gemm_universal_adapter.h#L190)

<a id="body-47e64de7dfd96b"></a> `GemvBatchedStridedEpilogueScaling`。`CDType` 在编译时由 `FragmentCD` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/gemv_batched_strided.h#L70)

<a id="body-ad1140b3ccf05b"></a> `GemvBatchedStridedEpilogueScaling`。`CDType` 在编译时由 `FragmentCD` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemv_batched_strided.h#L70)

<a id="body-d28fa6dc034758"></a> `GemvBatchedStridedEpilogueScaling`。`CDType` 在编译时由 `FragmentCD` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemv_batched_strided.h#L70)

<a id="body-256ac38587c8ad"></a> `GemvBatchedStridedEpilogueScaling`。`CDType` 在编译时由 `FragmentCD` 的 `value_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemv_batched_strided.h#L70)

<a id="body-d70b3601a8dace"></a> `GmmaFP8Accumulation`。`TensorAccum` 通过 `Tensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `EngineAccum`, `LayoutAccum`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/fp8_accumulation.hpp#L52)

<a id="body-e8ac43d3b8270b"></a> `GmmaFP8Accumulation`。`TensorAccum` 通过 `Tensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `EngineAccum`, `LayoutAccum`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L52)

<a id="body-52478914b425b8"></a> `GmmaFP8Accumulation`。`TensorAccum` 通过 `Tensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `EngineAccum`, `LayoutAccum`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L52)

<a id="body-fa075afad9728b"></a> `GmmaFP8Accumulation`。`TensorAccum` 通过 `Tensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `EngineAccum`, `LayoutAccum`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L52)

<a id="body-f82540eaaee7b1"></a> `HostCollectiveDefaultEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1614)

<a id="body-f7186e02a22e78"></a> `HostCollectiveDefaultEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L868)

<a id="body-1e0123ad1d17a2"></a> `HostCollectiveDefaultEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L798)

<a id="body-9f3603d3c366b1"></a> `HostCollectiveDefaultEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1614)

<a id="body-04e77cbeced049"></a> `HostCollectiveDefaultEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1614)

<a id="body-a76f9dee374eb4"></a> `HostCollectiveDefaultEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L868)

<a id="body-5e01893a0ec6c5"></a> `HostCollectiveDefaultEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L868)

<a id="body-05904baab7f4df"></a> `HostCollectiveDefaultEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1109)

<a id="body-a5b77ec9ca8489"></a> `HostCollectiveEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L1854)

<a id="body-a819ec5ce2c54f"></a> `HostCollectiveEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1131)

<a id="body-0406a4574c4343"></a> `HostCollectiveEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1061)

<a id="body-981f19d3108ead"></a> `HostCollectiveEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L1854)

<a id="body-da063400d514de"></a> `HostCollectiveEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L1854)

<a id="body-63a8b547556bf0"></a> `HostCollectiveEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1131)

<a id="body-2deeeac9c5737f"></a> `HostCollectiveEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L1131)

<a id="body-0555dc8ffe1353"></a> `HostCollectiveEpilogue`。`kernel` 在编译时由 `Gemm` 的 `GemmKernel` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L1349)

<a id="body-77080a45985c10"></a> `InputType`。`InputType` 通过 `iter_value_t` 绑定消费的输入表示，模板实参按此版声明的顺序为 `Input`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/array_utils.cuh#L47)

<a id="body-70d0e1957dc338"></a> `Iterator`。访问器类型与遍历方向 `Iterator` 在此特化采用 `PredicatedTileAccessIteratorResidualLast< Shape, Element, Layout, AdvanceRank, ThreadMap, AccessType, Gather>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/make_residual_last.h#L86)

<a id="body-96cf40638354b0"></a> `Iterator`。访问器类型与遍历方向 `Iterator` 在此特化采用 `PredicatedTileAccessIteratorResidualLast< Shape, Element, Layout, AdvanceRank, ThreadMap, AccessType, Gather>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/make_residual_last.h#L86)

<a id="body-42e53bf268a406"></a> `Iterator`。访问器类型与遍历方向 `Iterator` 在此特化采用 `PredicatedTileIteratorResidualLast< Shape, Element, Layout, AdvanceRank, ThreadMap, AccessSize, Gather>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/make_residual_last.h#L60)

<a id="body-aa6c1333dc90a1"></a> `Iterator`。访问器类型与遍历方向 `Iterator` 在此特化采用 `PredicatedTileIteratorResidualLast< Shape, Element, Layout, AdvanceRank, ThreadMap, AccessSize, Gather>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/make_residual_last.h#L60)

<a id="body-dc2c772f42e1e6"></a> `KernelTraits`。`DTypeQ_` 在编译时由 `KTraits` 的 `DTypeQ` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L961)

<a id="body-ffdb555c9278d6"></a> `KernelTraits`。`DTypeQ_` 在编译时由 `KTraits` 的 `DTypeQ` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L1348)

<a id="body-47a9e8681d10e6"></a> `KernelTraits`。`DType` 在编译时由 `KTraits` 的 `DTypeKV` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L427)

<a id="body-c759cc498ce42c"></a> `LongIndex`。`LongIndex` 在编译时由 `Base` 的 `LongIndex` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pitch_linear_coord.h#L67)

<a id="body-ebd4bb17cca70f"></a> `LongIndex`。`LongIndex` 在编译时由 `Base` 的 `LongIndex` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pitch_linear_coord.h#L67)

<a id="body-e4f3f9530ec890"></a> `LongIndex`。`LongIndex` 在编译时由 `Base` 的 `LongIndex` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pitch_linear_coord.h#L67)

<a id="body-688c16aed67038"></a> `LongIndex`。`LongIndex` 在编译时由 `Base` 的 `LongIndex` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/matrix_coord.h#L56)

<a id="body-ada1d56acc8ec6"></a> `LongIndex`。`LongIndex` 在编译时由 `Base` 的 `LongIndex` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/matrix_coord.h#L56)

<a id="body-09f5913de51057"></a> `LongIndex`。`LongIndex` 在编译时由 `Base` 的 `LongIndex` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix_coord.h#L56)

<a id="body-db6a5b1bd27f1f"></a> `MakeCustomMma`。`Mma` 通过 `CustomMmaMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `IteratorA`, `SmemIteratorA`, `CacheOpA`, `IteratorB`, `SmemIteratorB`, `CacheOpB`, `ElementC`, `LayoutC`, `Policy`, `kStages`, `SharedMemoryClear`, `kMaxK`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma.h#L78)

<a id="body-4d278d1823c30e"></a> `MakeCustomMma`。`Mma` 通过 `CustomMmaMultistage` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `Shape`, `IteratorA`, `SmemIteratorA`, `CacheOpA`, `IteratorB`, `SmemIteratorB`, `CacheOpB`, `ElementC`, `LayoutC`, `Policy`, `kStages`, `SharedMemoryClear`, `kMaxK`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma.h#L78)

<a id="body-314f42f8e15c91"></a> `MatmulDOIVJ`。`BiasGradEpilogueOutputOp` 通过 `LinearCombination` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `ElementC`, `DefaultConfig::EpilogueOutputOp::kCount`, `DefaultConfig::EpilogueOutputOp::ElementAccumulator`, `DefaultConfig::EpilogueOutputOp::ElementCompute`, `cutlass::epilogue::thread::ScaleType::Nothing`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L467)

<a id="body-506a5e4384ff35"></a> `MatmulDOIVJ`。`BiasGradEpilogueOutputOp` 通过 `LinearCombination` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `ElementC`, `DefaultConfig::EpilogueOutputOp::kCount`, `DefaultConfig::EpilogueOutputOp::ElementAccumulator`, `DefaultConfig::EpilogueOutputOp::ElementCompute`, `cutlass::epilogue::thread::ScaleType::Nothing`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L467)

<a id="body-4d99e4c7858d01"></a> `MatmulGradK`。`DefaultMmaFromSmemT` 通过 `DefaultMmaFromSharedMemory` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `DefaultGemm::Mma`, `MatmulDOIVJ::AccumulatorSharedStorage::Shape::kM`, `WarpIteratorA`, `false`, `kPreload`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L614)

<a id="body-e2db64a7405884"></a> `MatmulGradK`。`DefaultMmaFromSmemT` 通过 `DefaultMmaFromSharedMemory` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `DefaultGemm::Mma`, `MatmulDOIVJ::AccumulatorSharedStorage::Shape::kM`, `WarpIteratorA`, `false`, `kPreload`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L614)

<a id="body-2c29fdc8c20327"></a> `MaxPolicy`。`block_offset_t` 在编译时由 `cuda::std` 的 `uint32_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_batch_memcpy_custom_policy_hub.cu#L58)

<a id="body-0936bc04cc9c11"></a> `MaxPolicy`。`sample_t` 在编译时由 `cuda::std` 的 `uint8_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram_custom_policy_hub.cu#L32)

<a id="body-3df30b94043af4"></a> `MaxPolicy`。策略类型 `MaxPolicy` 在此特化采用 `Policy500`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_adjacent_difference.cuh#L39)

<a id="body-e85e7273193569"></a> `MaxPolicy`。策略类型 `MaxPolicy` 在此特化采用 `Policy600`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_merge_sort.cuh#L96)

<a id="body-f5125cd22fbe64"></a> `MaxPolicy`。策略类型 `MaxPolicy` 在此特化采用 `policy_500_t`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_for.cuh#L30)

<a id="body-6e61c01aeaada7"></a> `MergeSortPolicy`。策略类型 `MergeSortPolicy` 在此特化采用 `AgentMergeSortPolicy<256, Nominal4BItemsToItems<KeyT>(11), BLOCK_LOAD_WARP_TRANSPOSE, LOAD_LDG, BLOCK_STORE_WARP_TRANSPOSE>`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_merge_sort.cuh#L63)

<a id="body-640c172c7ac8c6"></a> `MergeSortPolicy`。策略类型 `MergeSortPolicy` 在此特化采用 `AgentMergeSortPolicy<256, Nominal4BItemsToItems<KeyT>(17), BLOCK_LOAD_WARP_TRANSPOSE, LOAD_DEFAULT, BLOCK_STORE_WARP_TRANSPOSE>`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_merge_sort.cuh#L88)

<a id="body-8eb44f8db47fb4"></a> `MergeSortPolicy`。策略类型 `MergeSortPolicy` 在此特化采用 `AgentMergeSortPolicy<512, Nominal4BItemsToItems<KeyT>(15), BLOCK_LOAD_WARP_TRANSPOSE, LOAD_LDG, BLOCK_STORE_WARP_TRANSPOSE>`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_merge_sort.cuh#L77)

<a id="body-5b7636ada4b85f"></a> `MmaBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_base.h#L108)

<a id="body-9920ad05dd8d61"></a> `MmaBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_base.h#L108)

<a id="body-6f74422fd6a674"></a> `MmaBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_base.h#L108)

<a id="body-6bbe3b488c8d7f"></a> `MmaBaseFromSharedMemory`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L161)

<a id="body-f855b8effc18c9"></a> `MmaBaseFromSharedMemory`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L161)

<a id="body-fa2f51bf83c938"></a> `MmaBaseFromSharedMemory`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L161)

<a id="body-0c79c327b6d960"></a> `MmaFpropFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L119)

<a id="body-c322b9671223cd"></a> `MmaFpropFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L119)

<a id="body-53563f08ef7aae"></a> `MmaFpropFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_fprop_fusion_multistage.h#L119)

<a id="body-f6f110ae93e443"></a> `MmaMainloopFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L105)

<a id="body-715297d478ac47"></a> `MmaMainloopFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L105)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
