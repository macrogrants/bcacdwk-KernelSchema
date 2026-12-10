# PORTABLE · 类型如何绑定到实现（31）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-235135dea1c3ba"></a> `MmaMainloopFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L88)

<a id="body-37f3760035f827"></a> `MmaMainloopFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_layernorm_mainloop_fusion_multistage.h#L105)

<a id="body-9d2f9c1c36a29d"></a> `MmaMainloopFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L88)

<a id="body-72b67f5588a439"></a> `MmaMainloopFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_softmax_mainloop_fusion_multistage.h#L88)

<a id="body-31e18af0cef814"></a> `MmaPlanarComplexBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L81)

<a id="body-8217e777a6dbf3"></a> `MmaPlanarComplexBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L81)

<a id="body-71f28df151b4b3"></a> `MmaPlanarComplexBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_planar_complex_base.h#L81)

<a id="body-a09fb0b8a470b9"></a> `MmaTensorOpFastF32`。`MmaFastF32` 通过 `FastF32` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `FloatRoundStyle::round_toward_zero`, `FloatRoundStyle::round_half_ulp_truncate`, `FloatRoundStyle::round_toward_zero`, `FloatRoundStyle::round_half_ulp_truncate`, `TensorFloat32Op::k3xTF32`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L260)

<a id="body-93fb53a0c3e5b6"></a> `MmaTensorOpFastF32`。`MmaFastF32` 通过 `FastF32` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `FloatRoundStyle::round_toward_zero`, `FloatRoundStyle::round_half_ulp_truncate`, `FloatRoundStyle::round_toward_zero`, `FloatRoundStyle::round_half_ulp_truncate`, `TensorFloat32Op::k3xTF32`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L260)

<a id="body-d2ec68db1d7b63"></a> `MmaTensorOpFastF32`。`MmaFastF32` 通过 `FastF32` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `FloatRoundStyle::round_toward_zero`, `FloatRoundStyle::round_half_ulp_truncate`, `FloatRoundStyle::round_toward_zero`, `FloatRoundStyle::round_half_ulp_truncate`, `TensorFloat32Op::k3xTF32`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L260)

<a id="body-b67a70b05c4928"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kM`, `Policy::Operator::Shape::kN`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L649)

<a id="body-5f05aacbe076aa"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kM`, `Policy::Operator::Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L649)

<a id="body-6b354758d611a5"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kM`, `Policy::Operator::Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L649)

<a id="body-ac66a387dcedbb"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kK`, `Policy::Operator::Shape::kN`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L394)

<a id="body-93c1a1c29f9bb5"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kK`, `Policy::Operator::Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L394)

<a id="body-c1e4136be11216"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kK`, `Policy::Operator::Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L394)

<a id="body-4212d36382e63f"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kM`, `Policy::Operator::Shape::kK`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L146)

<a id="body-83b59a416aeb6c"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kM`, `Policy::Operator::Shape::kK`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L146)

<a id="body-6ef60854225fa9"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。`WmmaShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Policy::Operator::Shape::kM`, `Policy::Operator::Shape::kK`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L146)

<a id="body-43ad45fa9747cf"></a> `MmaWgradFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L121)

<a id="body-c2ec84b1a6c529"></a> `MmaWgradFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L121)

<a id="body-aed82e13dd1fbd"></a> `MmaWgradFusionBase`。`WarpGemm` 在编译时由 `Policy::Operator` 的 `Shape` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L121)

<a id="body-c5ec653a0a5055"></a> `OperandSharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L120)

<a id="body-65b3edbb7a0645"></a> `OperandSharedStorage`。`ShapeA` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Policy::SmemPaddingA::kRow`, `Shape::kK * kStages + Policy::SmemPaddingA::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L120)

<a id="body-3b02fe56a4e7d8"></a> `OperandSharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L125)

<a id="body-9572f5a991bfd2"></a> `OperandSharedStorage`。`ShapeB` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kK * kStages + Policy::SmemPaddingB::kRow`, `Shape::kN + Policy::SmemPaddingB::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/custom_mma_base.h#L125)

<a id="body-71a53e4f6d4869"></a> `OperationVector`。运算类型 `OperationVector` 在此特化采用 `std::vector<std::unique_ptr<Operation>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/manifest.h#L66)

<a id="body-f378199de859a0"></a> `OperationVector`。运算类型 `OperationVector` 在此特化采用 `std::vector<std::unique_ptr<Operation>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/manifest.h#L66)

<a id="body-1c80d1d9033c1d"></a> `Operator`。运算类型 `Operator` 在此特化采用 `OpMultiplyAddDequantizeInterleavedBToA`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/mma.h#L83)

<a id="body-1ec070860d22b4"></a> `Operator`。运算类型 `Operator` 在此特化采用 `OpMultiplyAddDequantizeInterleavedBToA`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/mma.h#L89)

<a id="body-bd12b272ff2b81"></a> `Operator`。运算类型 `Operator` 在此特化采用 `OpMultiplyAddDequantizeInterleavedBToA`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/mma.h#L95)

<a id="body-80021ab57f8da8"></a> `Operator`。运算类型 `Operator` 在此特化采用 `TaggedMmaOp`。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/mma.h#L77)

<a id="body-3c367c540cd742"></a> `Options`。`EpilogueOp` 通过 `GemvEpilogueWithScalingFactor` 控制回写和归约，模板实参按此版声明的顺序为 `kVectorSize`, `ThreadShape`, `ElementCompute`, `ElementAccumulator`, `ElementC`, `ElementD`, `ElementSFD`, `LayoutD`, `LayoutSFD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/91_fp4_gemv/91_fp4_gemv.cu#L826)

<a id="body-b9b45da64aedf7"></a> `Options`。`EpilogueOp` 通过 `GemvEpilogueWithScalingFactor` 控制回写和归约，模板实参按此版声明的顺序为 `kVectorSize`, `ThreadShape`, `ElementCompute`, `ElementAccumulator`, `ElementC`, `ElementD`, `ElementSFD`, `LayoutD`, `LayoutSFD`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/91_fp4_gemv/91_fp4_gemv.cu#L826)

<a id="body-790ea7c6ab535c"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm50` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L187)

<a id="body-020b1cb64e5085"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm50` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L187)

<a id="body-d10533a46a58cc"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L205)

<a id="body-4de9dc417a3d97"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L186)

<a id="body-3685587d42ba37"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L185)

<a id="body-0369668258c84c"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L213)

<a id="body-2bb041661ee74e"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L213)

<a id="body-86b2a7caac8598"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L185)

<a id="body-cd19b9b8ac9f92"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L186)

<a id="body-a7b963a4bcc6df"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L205)

<a id="body-d57cf89fbd00ac"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L205)

<a id="body-9182aa4be956d4"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L250)

<a id="body-8baf311ce27c61"></a> `Options`。`SmArch` 在编译时由 `cutlass::arch` 的 `Sm80` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L250)

<a id="body-4124bfe37b8d29"></a> `OutputFragments`。`EpilogueOutputOp` 通过 `LinearCombination` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `DefaultOutputOp::ElementOutput`, `DefaultOutputOp::kCount`, `DefaultOutputOp::ElementAccumulator`, `DefaultOutputOp::ElementCompute`, `ScaleType`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L2413)

<a id="body-68a11ea833879a"></a> `OutputFragments`。`EpilogueOutputOp` 通过 `LinearCombination` 选择回写表示和访问方式，模板实参按此版声明的顺序为 `DefaultOutputOp::ElementOutput`, `DefaultOutputOp::kCount`, `DefaultOutputOp::ElementAccumulator`, `DefaultOutputOp::ElementCompute`, `ScaleType`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L2413)

<a id="body-6f25c08b42dd9b"></a> `OutputFragments`。`Epilogue` 通过 `EpiloguePipelined` 控制回写和归约，模板实参按此版声明的顺序为 `DefaultEpilogue::Shape`, `Mma::Operator`, `DefaultEpilogue::kPartitionsK`, `MatmulT::OutputTileIterator`, `DefaultEpilogue::AccumulatorFragmentIterator`, `DefaultEpilogue::WarpTileIterator`, `DefaultEpilogue::SharedLoadIterator`, `EpilogueOutputOp`, `DefaultEpilogue::Padding`, `DefaultEpilogue::kFragmentsPerIteration`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L2420)

<a id="body-79d60f52b3b2b0"></a> `OutputFragments`。`Epilogue` 通过 `EpiloguePipelined` 控制回写和归约，模板实参按此版声明的顺序为 `DefaultEpilogue::Shape`, `Mma::Operator`, `DefaultEpilogue::kPartitionsK`, `MatmulT::OutputTileIterator`, `DefaultEpilogue::AccumulatorFragmentIterator`, `DefaultEpilogue::WarpTileIterator`, `DefaultEpilogue::SharedLoadIterator`, `EpilogueOutputOp`, `DefaultEpilogue::Padding`, `DefaultEpilogue::kFragmentsPerIteration`, `true`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L2420)

<a id="body-6364ad69a602b6"></a> `OutputTileThreadLayout`。`ThreadMapShape` 的形状在该实例绑定为 `Shape< Int<Base::kElementsPerAccess>, Int<Base::Detail::kAccessWidth>, Int<Base::Iterations::kColumn>, Int<Base::Detail::kAccessRows>, Int<Base::Iterations::kRow>, Int<Base::Detail::kWarpsRemainingForRows>, Int<Count::kRow>, Int<Count::kGroup>, Int<Shape::kGroup>, Int<Count::kCluster>, Int<Shape::kCluster> >`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L370)

<a id="body-0b560d43a369c7"></a> `OutputTileThreadLayout`。`ThreadMapShape` 的形状在该实例绑定为 `Shape< Int<Base::kElementsPerAccess>, Int<Base::Detail::kAccessWidth>, Int<Base::Iterations::kColumn>, Int<Base::Detail::kAccessRows>, Int<Base::Iterations::kRow>, Int<Base::Detail::kWarpsRemainingForRows>, Int<Count::kRow>, Int<Count::kGroup>, Int<Shape::kGroup>, Int<Count::kCluster>, Int<Shape::kCluster> >`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L370)

<a id="body-b0769c59715400"></a> `OutputTileThreadLayout`。`ThreadMapShape` 的形状在该实例绑定为 `Shape< Int<Base::kElementsPerAccess>, Int<Base::Detail::kAccessWidth>, Int<Base::Iterations::kColumn>, Int<Base::Detail::kAccessRows>, Int<Base::Iterations::kRow>, Int<Base::Detail::kWarpsRemainingForRows>, Int<Count::kRow>, Int<Count::kGroup>, Int<Shape::kGroup>, Int<Count::kCluster>, Int<Shape::kCluster> >`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L370)

<a id="body-7fb950834c3241"></a> `Params`。`TensorDst` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `Element`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L99)

<a id="body-ef87ffe517d818"></a> `Params`。`TensorDst` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `Element`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L99)

<a id="body-9b0484b9678554"></a> `Params`。`TensorSrc` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `Element`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/filter_format_transformer.hpp#L98)

<a id="body-7a3fe69e2b7c23"></a> `Params`。`TensorSrc` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `Element`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/filter_format_transformer.hpp#L98)

<a id="body-b41299b504c3f5"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsShapeContiguous`, `LdsShapeStrided`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L580)

<a id="body-8cc91e98b89095"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsShapeContiguous`, `LdsShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L580)

<a id="body-7baebd100a1332"></a> `Policy`。`LdsShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsShapeContiguous`, `LdsShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L580)

<a id="body-73323acb15b83c"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L175)

<a id="body-8d47c57355021a"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1408)

<a id="body-f26964af62e3b8"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L175)

<a id="body-ea6bb55398ca48"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L941)

<a id="body-abdcdb719e7df3"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1345)

<a id="body-7f8a39a25f02b4"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2228)

<a id="body-b892b906fa5818"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L175)

<a id="body-4d0993075f2821"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L941)

<a id="body-37e6e00206345c"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1345)

<a id="body-dbf80c6094b2ef"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeContiguous`, `LdsmShapeStrided`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2228)

<a id="body-24a1b1f166c015"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeRow`, `LdsmShapeColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L145)

<a id="body-0a7995c884af92"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeRow`, `LdsmShapeColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L145)

<a id="body-8e9bc41f83703c"></a> `Policy`。`LdsmShape` 通过 `PitchLinearShape` 构造层级的形状，模板实参按此版声明的顺序为 `LdsmShapeRow`, `LdsmShapeColumn`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sparse.h#L145)

<a id="body-f616d5e56bc843"></a> `Policy`。策略类型 `Policy` 在此特化采用 `::cuda::std::decay_t<DerivedPolicy>`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/nvtx_policy.h#L35)

<a id="body-f8acc239d21c54"></a> `Policy520`。策略类型 `Policy520` 在此特化采用 `Policy500`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_merge_sort.cuh#L73)

<a id="body-14f5e5a68ab1cb"></a> `Read`。`async` 在编译时由 `cuda::std` 的 `false_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/pair.pass.cpp#L42)

<a id="body-3b04e7201da1fa"></a> `Read`。`async` 在编译时由 `cuda::std` 的 `false_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/tuple.pass.cpp#L43)

<a id="body-3a4145939a2750"></a> `ReductionDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L215)

<a id="body-61621caf59e224"></a> `ReductionDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L211)

<a id="body-d39c340663144a"></a> `ReductionDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L211)

<a id="body-07bc25618fdb53"></a> `ReductionDetail`。`StorageShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `kThreadRows`, `Shape::kN`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L211)

<a id="body-7f00fe9a1d46f0"></a> `Result`。`DistGemmArguments` 在编译时由 `DistGemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L479)

<a id="body-82c06f451c74e6"></a> `Result`。`DistGemmArguments` 在编译时由 `DistGemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L480)

<a id="body-fa635f0da4f2d1"></a> `Result`。`DistGemmArguments` 在编译时由 `DistGemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L480)

<a id="body-4041b835c629e4"></a> `Result`。`DistGemmArguments` 在编译时由 `DistGemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L479)

<a id="body-8112ddcbdc23f1"></a> `Result`。`GemmArguments` 在编译时由 `Gemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L463)

<a id="body-c696576c34567f"></a> `Result`。`GemmArguments` 在编译时由 `Gemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/65_distributed_gemm.cu#L464)

<a id="body-addbe16db7b045"></a> `Result`。`GemmArguments` 在编译时由 `Gemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/65_distributed_gemm/65_distributed_gemm.cu#L464)

<a id="body-62c94e09d4eb05"></a> `Result`。`GemmArguments` 在编译时由 `Gemm` 的 `Arguments` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/65_distributed_gemm/65_distributed_gemm.cu#L463)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
