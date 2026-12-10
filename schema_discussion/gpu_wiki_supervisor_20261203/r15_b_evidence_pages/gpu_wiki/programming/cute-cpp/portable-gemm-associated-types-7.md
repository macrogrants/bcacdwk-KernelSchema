# PORTABLE gemm · 构建器与关联类型（7）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-30ee8eed15d67b"></a> **`DefaultConv2dWgradFusion`**。

<a id="type-30ee8eed15d67b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L138)

<a id="type-30ee8eed15d67b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L149)

<a id="type-30ee8eed15d67b-74224c"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorIterator< MatrixShape<1, WarpShape::kN>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L160)

<a id="type-30ee8eed15d67b-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L167)

<a id="type-30ee8eed15d67b-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L185)

<a id="type-30ee8eed15d67b-47d9e7"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L194)

<a id="type-306341a76f2156"></a> **`DefaultConv2dWgradFusion`**。

<a id="type-306341a76f2156-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L138)

<a id="type-306341a76f2156-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L149)

<a id="type-306341a76f2156-74224c"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorIterator< MatrixShape<1, WarpShape::kN>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L160)

<a id="type-306341a76f2156-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L167)

<a id="type-306341a76f2156-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L185)

<a id="type-306341a76f2156-47d9e7"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d_wgrad_fusion.h#L194)

<a id="type-1a946b7cf0054c"></a> **`DefaultConv3dDgrad`**。

<a id="type-1a946b7cf0054c-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L127)

<a id="type-1a946b7cf0054c-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L139)

<a id="type-1a946b7cf0054c-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L150)

<a id="type-1a946b7cf0054c-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L167)

<a id="type-1a946b7cf0054c-b29d15"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L176)

<a id="type-1a946b7cf0054c-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L368)

<a id="type-1a946b7cf0054c-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L385)

<a id="type-1a946b7cf0054c-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L589)

<a id="type-de37fdb5488f6c"></a> **`DefaultConv3dDgrad`**。

<a id="type-de37fdb5488f6c-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L127)

<a id="type-de37fdb5488f6c-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L139)

<a id="type-de37fdb5488f6c-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L150)

<a id="type-de37fdb5488f6c-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L167)

<a id="type-de37fdb5488f6c-b29d15"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad, Conv3dProblemSize >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L176)

<a id="type-ed2fff2947fdd1"></a> **`DefaultConv3dFprop`**。

<a id="type-ed2fff2947fdd1-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop.h#L128)

<a id="type-ed2fff2947fdd1-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop.h#L141)

<a id="type-ed2fff2947fdd1-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop.h#L154)

<a id="type-ed2fff2947fdd1-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop.h#L158)

<a id="type-ed2fff2947fdd1-c6199e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop.h#L170)

<a id="type-ed2fff2947fdd1-be8b67"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop.h#L179)

<a id="type-ed2fff2947fdd1-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop.h#L277)

<a id="type-ed2fff2947fdd1-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop.h#L594)

<a id="type-19d9dd632acf6b"></a> **`DefaultConv3dFprop`**。

<a id="type-19d9dd632acf6b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop.h#L126)

<a id="type-19d9dd632acf6b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop.h#L139)

<a id="type-19d9dd632acf6b-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop.h#L152)

<a id="type-19d9dd632acf6b-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop.h#L156)

<a id="type-19d9dd632acf6b-c6199e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop.h#L168)

<a id="type-19d9dd632acf6b-be8b67"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv3dProblemSize >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop.h#L177)

<a id="type-19d9dd632acf6b-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop.h#L273)

<a id="type-35f456e05cf1de"></a> **`DefaultConv3dFpropFusion`**。

<a id="type-35f456e05cf1de-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L137)

<a id="type-35f456e05cf1de-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L148)

<a id="type-35f456e05cf1de-237ae1"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L159)

<a id="type-35f456e05cf1de-44f990"></a> 访问器类型与遍历方向 `SmemIteratorScaleBias` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L164)

<a id="type-35f456e05cf1de-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L170)

<a id="type-35f456e05cf1de-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L200)

<a id="type-35f456e05cf1de-d571e4"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L209)

<a id="type-32d0772e2792c8"></a> **`DefaultConv3dFpropFusion`**。

<a id="type-32d0772e2792c8-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L137)

<a id="type-32d0772e2792c8-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L148)

<a id="type-32d0772e2792c8-237ae1"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L159)

<a id="type-32d0772e2792c8-44f990"></a> 访问器类型与遍历方向 `SmemIteratorScaleBias` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L164)

<a id="type-32d0772e2792c8-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L170)

<a id="type-32d0772e2792c8-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L200)

<a id="type-32d0772e2792c8-d571e4"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv3dProblemSize >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L209)

<a id="type-a693725468ad92"></a> **`DefaultConv3dFpropFusion`**。

<a id="type-a693725468ad92-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L137)

<a id="type-a693725468ad92-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L148)

<a id="type-a693725468ad92-237ae1"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L159)

<a id="type-a693725468ad92-44f990"></a> 访问器类型与遍历方向 `SmemIteratorScaleBias` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L164)

<a id="type-a693725468ad92-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L170)

<a id="type-a693725468ad92-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L200)

<a id="type-a693725468ad92-d571e4"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L209)

<a id="type-9d5eed31c53529"></a> **`DefaultConv3dWgrad`**。

<a id="type-9d5eed31c53529-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L127)

<a id="type-9d5eed31c53529-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L138)

<a id="type-9d5eed31c53529-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L149)

<a id="type-9d5eed31c53529-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L166)

<a id="type-9d5eed31c53529-2b22ac"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L175)

<a id="type-9d5eed31c53529-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L261)

<a id="type-9d5eed31c53529-c6199e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L273)

<a id="type-9d5eed31c53529-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L577)

<a id="type-9d5eed31c53529-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L594)

<a id="type-dcddbe6a68c3ad"></a> **`DefaultConv3dWgrad`**。

<a id="type-dcddbe6a68c3ad-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L127)

<a id="type-dcddbe6a68c3ad-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L138)

<a id="type-dcddbe6a68c3ad-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L149)

<a id="type-dcddbe6a68c3ad-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L166)

<a id="type-dcddbe6a68c3ad-2b22ac"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad, Conv3dProblemSize >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L175)

<a id="type-dcddbe6a68c3ad-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L261)

<a id="type-dcddbe6a68c3ad-c6199e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L273)

<a id="type-bb0c9032d989cc"></a> **`DefaultConvEpilogue`**。

<a id="type-bb0c9032d989cc-0db7bb"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d.h#L76)

<a id="type-ff66aac42f64fd"></a> **`DefaultConvEpilogue`**。

<a id="type-ff66aac42f64fd-0db7bb"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d.h#L76)

<a id="type-b5940f00e4d3e9"></a> **`DefaultConvEpilogue< arch::Sm70, Shape, WarpMmaTensorOp, PartitionsK, OutputOp >`**。

<a id="type-b5940f00e4d3e9-9e93b9"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueVoltaTensorOp< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d.h#L99)

<a id="type-afd5037f0b01f5"></a> **`DefaultConvEpilogue< arch::Sm70, Shape, WarpMmaTensorOp, PartitionsK, OutputOp >`**。

<a id="type-afd5037f0b01f5-9e93b9"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueVoltaTensorOp< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d.h#L99)

<a id="type-14ee23c5d4e5a2"></a> **`DefaultConvEpilogueStridedDgrad`**。

<a id="type-14ee23c5d4e5a2-8d0dda"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOpStridedDgrad< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d.h#L232)

<a id="type-31bb76510b8c99"></a> **`DefaultConvEpilogueStridedDgrad`**。

<a id="type-31bb76510b8c99-8d0dda"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOpStridedDgrad< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d.h#L282)

<a id="type-85ab6a7a49bd19"></a> **`DefaultConvEpilogueStridedDgrad< arch::Sm70, Shape, WarpMmaTensorOp, PartitionsK, OutputOp >`**。

<a id="type-85ab6a7a49bd19-a542fb"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueVoltaTensorOpStridedDgrad< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_conv2d.h#L255)

<a id="type-6e20125486922c"></a> **`DefaultConvEpilogueStridedDgrad< arch::Sm70, Shape, WarpMmaTensorOp, PartitionsK, OutputOp >`**。

<a id="type-6e20125486922c-a542fb"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueVoltaTensorOpStridedDgrad< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_conv2d.h#L305)

<a id="type-6467812b7f4d30"></a> **`DefaultDeconv2d`**。

<a id="type-6467812b7f4d30-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv2d.h#L137)

<a id="type-6467812b7f4d30-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv2d.h#L149)

<a id="type-6467812b7f4d30-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv2d.h#L163)

<a id="type-6467812b7f4d30-1b3e79"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDeconv >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv2d.h#L192)

<a id="type-6467812b7f4d30-9d22bc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimtStridedDgrad< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv2d.h#L295)

<a id="type-6467812b7f4d30-eae8fd"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionStridedDgrad< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDeconv >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv2d.h#L303)

<a id="type-6467812b7f4d30-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv2d.h#L622)

<a id="type-e1e4b0a1bd95ff"></a> **`DefaultDeconv2dWithBroadcast`**。

<a id="type-e1e4b0a1bd95ff-5a6225"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithFusedEpilogue< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDeconv >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv2d_with_broadcast.h#L116)

<a id="type-a6572fb2dc197f"></a> **`DefaultDeconv3d`**。

<a id="type-a6572fb2dc197f-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv3d.h#L128)

<a id="type-a6572fb2dc197f-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv3d.h#L140)

<a id="type-a6572fb2dc197f-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv3d.h#L152)

<a id="type-a6572fb2dc197f-c1cbdb"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDeconv, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv3d.h#L181)

<a id="type-a6572fb2dc197f-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_deconv3d.h#L384)

<a id="type-5d676a8147102c"></a> **`DefaultDepthwiseDirect2dConvFprop`**。

<a id="type-5d676a8147102c-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L332)

<a id="type-5d676a8147102c-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L344)

<a id="type-5d676a8147102c-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L356)

<a id="type-63acec58d70ec1"></a> **`DefaultDepthwiseDirect2dConvFprop`**。

<a id="type-63acec58d70ec1-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L332)

<a id="type-63acec58d70ec1-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L344)

<a id="type-63acec58d70ec1-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L356)

<a id="type-52103164ed2b58"></a> **`DefaultDepthwiseFprop`**。

<a id="type-52103164ed2b58-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L187)

<a id="type-52103164ed2b58-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L200)

<a id="type-52103164ed2b58-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L216)

<a id="type-52103164ed2b58-51be4a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::DepthwiseFpropPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L220)

<a id="type-52103164ed2b58-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L232)

<a id="type-52103164ed2b58-2791ca"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, conv::GroupMode::kDepthwise >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/default_depthwise_fprop.h#L240)

<a id="type-7ddebc1454ba75"></a> **`DefaultDepthwiseFprop`**。

<a id="type-7ddebc1454ba75-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L187)

<a id="type-7ddebc1454ba75-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L200)

<a id="type-7ddebc1454ba75-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L216)

<a id="type-7ddebc1454ba75-51be4a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::DepthwiseFpropPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L220)

<a id="type-7ddebc1454ba75-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L232)

<a id="type-7ddebc1454ba75-2791ca"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, conv::GroupMode::kDepthwise >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/kernel/default_depthwise_fprop.h#L240)

<a id="type-1c1d29d3710039"></a> **`DefaultEllGemm`**。

<a id="type-1c1d29d3710039-a932dd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial, IsASparse>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_ell_gemm.h#L185)

<a id="type-1c1d29d3710039-5def47"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, kEpilogueElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_ell_gemm.h#L575)

<a id="type-1c1d29d3710039-1563ad"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial,IsASparse>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_ell_gemm.h#L663)

<a id="type-f63aa709be2636"></a> **`DefaultEllGemm`**。

<a id="type-f63aa709be2636-a932dd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial, IsASparse>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_ell_gemm.h#L185)

<a id="type-f63aa709be2636-5def47"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, kEpilogueElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_ell_gemm.h#L575)

<a id="type-f63aa709be2636-1563ad"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial,IsASparse>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_ell_gemm.h#L663)

<a id="type-18be444a9a75b5"></a> **`DefaultEllGemm`**。

<a id="type-18be444a9a75b5-a932dd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial, IsASparse>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_ell_gemm.h#L185)

<a id="type-18be444a9a75b5-5def47"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, kEpilogueElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_ell_gemm.h#L575)

<a id="type-18be444a9a75b5-1563ad"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial,IsASparse>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_ell_gemm.h#L663)

<a id="type-ee823dc9ac37e6"></a> **`DefaultEllGemm`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-ee823dc9ac37e6-a932dd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial, IsASparse>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_ell_gemm.h#L828)

<a id="type-862b3929d7de57"></a> **`DefaultEllGemm`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-862b3929d7de57-a932dd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial, IsASparse>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_ell_gemm.h#L828)

<a id="type-8e193bd5b762a9"></a> **`DefaultEllGemm`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-8e193bd5b762a9-a932dd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::EllGemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial, IsASparse>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_ell_gemm.h#L828)

<a id="type-d6175b06d1a48b"></a> **`DefaultEllMma`**。

<a id="type-d6175b06d1a48b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_ell_mma.h#L381)

<a id="type-d6175b06d1a48b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_ell_mma.h#L389)

<a id="type-02360951c4daeb"></a> **`DefaultEllMma`**。

<a id="type-02360951c4daeb-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_ell_mma.h#L381)

<a id="type-02360951c4daeb-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_ell_mma.h#L389)

<a id="type-4ec8ba49dd76a5"></a> **`DefaultEllMma`**。

<a id="type-4ec8ba49dd76a5-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_ell_mma.h#L381)

<a id="type-4ec8ba49dd76a5-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_ell_mma.h#L389)

<a id="type-4b29f9dd8e2a8c"></a> **`DefaultEllMma`**。

<a id="type-4b29f9dd8e2a8c-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_ell_mma.h#L381)

<a id="type-4b29f9dd8e2a8c-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_ell_mma.h#L389)

<a id="type-6d6d3253a8c573"></a> **`DefaultFMHAGrouped`**。

<a id="type-6d6d3253a8c573-97c819"></a> 最终 kernel 类型 `FMHAKernel` 在此特化采用 `kernel::FMHAGrouped< MM0, MM1, scalar_t, accum_t, output_t, output_accum_t, kSingleValueIteration, GroupScheduleMode_ >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L281)

<a id="type-367ebc0d77a454"></a> **`DefaultFMHAGrouped::MM0`**。

<a id="type-367ebc0d77a454-6d60e4"></a> 矩阵乘加路径 `DefaultThreadblockMma` 随 `DefaultMma` 的关联类型 `ThreadblockMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L160)

<a id="type-367ebc0d77a454-a0578c"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename platform::conditional< kSingleValueIteration, typename MakeCustomMma<DefaultThreadblockMma, kMaxK>::Mma, DefaultThreadblockMma>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L161)

<a id="type-bb02dd43306712"></a> **`DefaultFMHAGrouped::MM1`**。

<a id="type-bb02dd43306712-3e7a01"></a> 矩阵乘加路径 `DefaultMmaFromSmem` 在此特化采用 `typename gemm::threadblock::DefaultMmaFromSharedMemory< typename DefaultGemm::Mma, MM0::AccumulatorSharedStorage::Shape::kN, WarpIteratorA, false>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L257)

<a id="type-bb02dd43306712-fcb8c4"></a> 回写路径 `DefaultEpilogue` 随 `DefaultGemm` 的关联类型 `Epilogue` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L269)

<a id="type-bb02dd43306712-fbcdf2"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `typename epilogue::threadblock::PredicatedTileIterator< typename DefaultEpilogue::OutputTileIterator::ThreadMap, output_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L270)

<a id="type-bb02dd43306712-261b7a"></a> 访问器类型与遍历方向 `OutputTileIteratorAccum` 在此特化采用 `typename epilogue::threadblock::PredicatedTileIterator< typename DefaultEpilogue::OutputTileIterator::ThreadMap, output_accum_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/default_fmha_grouped.h#L274)

<a id="type-809f31590aaadb"></a> **`DefaultGemm`**。

<a id="type-809f31590aaadb-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L216)

<a id="type-809f31590aaadb-4737e7"></a> 回写路径 `Epilogue` 在此特化采用 `typename platform::conditional<platform::is_same<LayoutC, layout::RowMajor>::value, RegularEpilogue, Affine2Epilogue>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L305)

<a id="type-809f31590aaadb-5def47"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, kEpilogueElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L1001)

<a id="type-5d5471a4058857"></a> **`DefaultGemm`**。

<a id="type-5d5471a4058857-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L216)

<a id="type-5d5471a4058857-4737e7"></a> 回写路径 `Epilogue` 在此特化采用 `typename platform::conditional<platform::is_same<LayoutC, layout::RowMajor>::value, RegularEpilogue, Affine2Epilogue>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L383)

<a id="type-5d5471a4058857-5def47"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, kEpilogueElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L1079)

<a id="type-cad226be3f4b38"></a> **`DefaultGemm`**。

<a id="type-cad226be3f4b38-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L216)

<a id="type-cad226be3f4b38-4737e7"></a> 回写路径 `Epilogue` 在此特化采用 `typename platform::conditional<platform::is_same<LayoutC, layout::RowMajor>::value, RegularEpilogue, Affine2Epilogue>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L383)

<a id="type-cad226be3f4b38-5def47"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, kEpilogueElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L1079)

<a id="type-2e146e9bb33021"></a> **`DefaultGemm`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-2e146e9bb33021-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm.h#L1101)

<a id="type-09ff7553df107d"></a> **`DefaultGemm`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-09ff7553df107d-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm.h#L1179)

<a id="type-2624185a39c67f"></a> **`DefaultGemm`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-2624185a39c67f-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm.h#L1179)

<a id="type-2f5dc2b00dd676"></a> **`DefaultGemmComplex`**。

<a id="type-2f5dc2b00dd676-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_complex.h#L177)

<a id="type-2f5dc2b00dd676-d2b1a5"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_complex.h#L263)

<a id="type-a94b0b725a0e32"></a> **`DefaultGemmComplex`**。

<a id="type-a94b0b725a0e32-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_complex.h#L177)

<a id="type-a94b0b725a0e32-d2b1a5"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_complex.h#L263)

<a id="type-7798dbd7ea5faa"></a> **`DefaultGemmComplex`**。

<a id="type-7798dbd7ea5faa-0467d1"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::Gemm<Mma, Epilogue, ThreadblockSwizzle, SplitKSerial>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_complex.h#L177)

<a id="type-7798dbd7ea5faa-d2b1a5"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, typename Mma::Operator, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_complex.h#L263)

<a id="type-d4bc87dd41b662"></a> **`DefaultGemmConfigurationToCutlass3Types`**。

<a id="type-d4bc87dd41b662-d5d275"></a> `TileShape` 的形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L166)

<a id="type-d4bc87dd41b662-c22fad"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_16x8x16_F32F16F16F32_TN>, Layout<Shape<_2,_2,_1>>, Tile<_32,_32,_16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L169)

<a id="type-d4bc87dd41b662-ccd439"></a> 运算类型 `DefaultOperandA` 在此特化采用 `detail::DefaultGemm_TensorOpSm80_OperandA< half_t, LayoutA, kAlignmentA, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L176)

<a id="type-d4bc87dd41b662-7a3b33"></a> 共享内存映射 `SmemLayoutAtomA` 随 `DefaultOperandA` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L178)

<a id="type-d4bc87dd41b662-927124"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `DefaultOperandA` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L180)

<a id="type-d4bc87dd41b662-80d5a4"></a> 运算类型 `DefaultOperandB` 在此特化采用 `detail::DefaultGemm_TensorOpSm80_OperandB< half_t, LayoutB, kAlignmentB, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L184)

<a id="type-d4bc87dd41b662-fb1fee"></a> 共享内存映射 `SmemLayoutAtomB` 随 `DefaultOperandB` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L186)

<a id="type-d4bc87dd41b662-6bab4a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `DefaultOperandB` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L188)

<a id="type-d4bc87dd41b662-978e49"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_16x8x8_F32TF32TF32F32_TN>, Layout<Shape<_2,_2,_1>, Stride<_2, _1, _1>>, Tile<_32,_32,_8>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L302)

<a id="type-d4bc87dd41b662-69305a"></a> 运算类型 `DefaultOperandA` 在此特化采用 `detail::DefaultGemm_TensorOpSm80_OperandA< tfloat32_t, LayoutA, kAlignmentA, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L309)

<a id="type-d4bc87dd41b662-f8e382"></a> 运算类型 `DefaultOperandB` 在此特化采用 `detail::DefaultGemm_TensorOpSm80_OperandB< tfloat32_t, LayoutB, kAlignmentB, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L317)

<a id="type-d4bc87dd41b662-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L351)

<a id="type-d4bc87dd41b662-365992"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_16x8x32_S32S8S8S32_TN>, Layout<Shape<_2,_2,_1>>, Tile<_32,_32,_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L354)

<a id="type-d4bc87dd41b662-7f65c3"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype( composition( Swizzle<2,4,3>{}, Layout<Shape <_16,_64>, Stride<_64, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L360)

<a id="type-d4bc87dd41b662-cb2023"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype( composition( Swizzle<2,4,3>{}, Layout<Shape <_16,_64>, Stride<_64, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L376)

<a id="type-d4bc87dd41b662-113b9a"></a> `TileShape` 的形状在该实例绑定为 128×128×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L479)

<a id="type-d4bc87dd41b662-924c5b"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<UniversalFMA<ElementAccumulator, ElementA, ElementB, ElementC>>, Layout<Shape<_16, _16, _1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L482)

<a id="type-d4bc87dd41b662-7b257b"></a> 运算类型 `DefaultOperandA` 在此特化采用 `detail::DefaultGemm_Simt_OperandA<ElementA, LayoutA, ThreadCount, 128, 8>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L488)

<a id="type-d4bc87dd41b662-8d37b4"></a> 运算类型 `DefaultOperandB` 在此特化采用 `detail::DefaultGemm_Simt_OperandB<ElementB, LayoutB, ThreadCount, 128, 8>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L495)

<a id="type-d4bc87dd41b662-ecaf97"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM61_DP4A>, Layout<Shape<_16,_16,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L539)

<a id="type-d4bc87dd41b662-80a7c1"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape <_128, Shape <_4, _8>>, Stride< _4, Stride<_1,_512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L549)

<a id="type-d4bc87dd41b662-2f23c7"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint32_t>, ElementA>{}, Layout<Shape <_32,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L554)

<a id="type-d4bc87dd41b662-be9084"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape <_128, Shape <_4, _8>>, Stride< _4, Stride<_1,_512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L566)

<a id="type-d4bc87dd41b662-630a29"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint32_t>, ElementB>{}, Layout<Shape <_32,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L571)

<a id="type-d4bc87dd41b662-1bb5e5"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM61_DP4A>, Layout<Shape<_16, _16, _1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L614)

<a id="type-d4bc87dd41b662-fb6a15"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint8_t>, ElementA>{}, Layout<Shape <_32, _8>, Stride< _1,_32>>{}, Layout<Shape < _1, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L624)

<a id="type-d4bc87dd41b662-6b960d"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint8_t>, ElementB>{}, Layout<Shape <_32, _8>, Stride< _1,_32>>{}, Layout<Shape < _1, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L699)

<a id="type-d4bc87dd41b662-349184"></a> `TileShape` 的形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L804)

<a id="type-d4bc87dd41b662-1ad701"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape<_128,_16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L814)

<a id="type-d4bc87dd41b662-7bf9fd"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * kAlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L817)

<a id="type-d4bc87dd41b662-37cdc8"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<AlignmentTypeA>, ElementA>{}, Layout<Shape<_32,_8>>{}, Layout<Shape< _2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L818)

<a id="type-d4bc87dd41b662-277769"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape<_128,_16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L824)

<a id="type-d4bc87dd41b662-0b21d4"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * kAlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L827)

<a id="type-d4bc87dd41b662-c991b9"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<AlignmentTypeB>, ElementB>{}, Layout<Shape<_32,_8>>{}, Layout<Shape< _2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L828)

<a id="type-d4bc87dd41b662-88294b"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape <_128, _16>, Stride< _1, Int<128 + 1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L875)

<a id="type-d4bc87dd41b662-c7345c"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementA>, ElementA>{}, Layout<Shape <_16,_16>, Stride<_16, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L879)

<a id="type-d4bc87dd41b662-e79a73"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape <_128, _16>, Stride< _1, Int<128 + 1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L885)

<a id="type-d4bc87dd41b662-a069e0"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementB>, ElementB>{}, Layout<Shape <_16,_16>, Stride<_16, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L889)

<a id="type-d4bc87dd41b662-da6af0"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape <_128,_16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1009)

<a id="type-d4bc87dd41b662-0a13dd"></a> `TileShape` 的形状在该实例绑定为 128×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1048)

<a id="type-d4bc87dd41b662-84880d"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_8x8x4_F64F64F64F64_TN>, Layout<Shape<_2,_2,_1>>, Tile<Layout<Shape<_16,_2>,Stride<_2,_1>>, Layout<Shape<_16,_2>,Stride<_2,_1>>, Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1051)

<a id="type-d4bc87dd41b662-61f3a0"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype( composition(Swizzle<2,0,4>{}, Layout<Shape <_4,_16>, Stride<_1, _4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1059)

<a id="type-d4bc87dd41b662-e9e839"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<double>, double>{}, Layout<Shape < _8,_16>, Stride<_16, _1>>{}, Layout<Shape<_1,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1065)

<a id="type-d4bc87dd41b662-c391aa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype( composition(Swizzle<2,0,4>{}, Layout<Shape <_4,_16>, Stride<_1, _4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1072)

<a id="type-d4bc87dd41b662-1f5a7d"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<double>, double>{}, Layout<Shape < _8,_16>, Stride<_16, _1>>{}, Layout<Shape<_1,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1078)

<a id="type-d4bc87dd41b662-eded7a"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype( composition(Swizzle<2,2,2>{}, Layout<Shape <_16, _4>, Stride< _1,_16>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1139)

<a id="type-d4bc87dd41b662-1864eb"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, double>{}, Layout<Shape <_16, _8>, Stride< _1,_16>>{}, Layout<Shape<_2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1145)

<a id="type-d4bc87dd41b662-81a072"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype( composition(Swizzle<2,2,2>{}, Layout<Shape <_16, _4>, Stride< _1,_16>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1218)

<a id="type-d4bc87dd41b662-210a01"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, double>{}, Layout<Shape <_16, _8>, Stride< _1,_16>>{}, Layout<Shape<_2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1224)

<a id="type-d4bc87dd41b662-936ac8"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM90_16x8x16_F64F64F64F64_TN>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1329)

<a id="type-d4bc87dd41b662-678484"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype( make_ordered_layout(Shape<_128,_16>{}, Step < _2, _1>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1334)

<a id="type-d4bc87dd41b662-1f7f01"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, double>{}, Layout<Shape <_16,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_2>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1339)

<a id="type-d4bc87dd41b662-fbdb0f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype( make_ordered_layout(Shape<_64,_16>{}, Step < _2, _1>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1346)

<a id="type-d4bc87dd41b662-9d2bdf"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, double>{}, Layout<Shape <_16,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_2>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L1351)

<a id="type-022ca10b55e03d"></a> **`DefaultGemmConfigurationToCutlass3Types`**。

<a id="type-022ca10b55e03d-d5d275"></a> `TileShape` 的形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L166)

<a id="type-022ca10b55e03d-c22fad"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_16x8x16_F32F16F16F32_TN>, Layout<Shape<_2,_2,_1>>, Tile<_32,_32,_16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L169)

<a id="type-022ca10b55e03d-ccd439"></a> 运算类型 `DefaultOperandA` 在此特化采用 `detail::DefaultGemm_TensorOpSm80_OperandA< half_t, LayoutA, kAlignmentA, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L176)

<a id="type-022ca10b55e03d-7a3b33"></a> 共享内存映射 `SmemLayoutAtomA` 随 `DefaultOperandA` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L178)

<a id="type-022ca10b55e03d-927124"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `DefaultOperandA` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L180)

<a id="type-022ca10b55e03d-80d5a4"></a> 运算类型 `DefaultOperandB` 在此特化采用 `detail::DefaultGemm_TensorOpSm80_OperandB< half_t, LayoutB, kAlignmentB, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L184)

<a id="type-022ca10b55e03d-fb1fee"></a> 共享内存映射 `SmemLayoutAtomB` 随 `DefaultOperandB` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L186)

<a id="type-022ca10b55e03d-6bab4a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `DefaultOperandB` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L188)

<a id="type-022ca10b55e03d-978e49"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_16x8x8_F32TF32TF32F32_TN>, Layout<Shape<_2,_2,_1>, Stride<_2, _1, _1>>, Tile<_32,_32,_8>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L302)

<a id="type-022ca10b55e03d-69305a"></a> 运算类型 `DefaultOperandA` 在此特化采用 `detail::DefaultGemm_TensorOpSm80_OperandA< tfloat32_t, LayoutA, kAlignmentA, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L309)

<a id="type-022ca10b55e03d-f8e382"></a> 运算类型 `DefaultOperandB` 在此特化采用 `detail::DefaultGemm_TensorOpSm80_OperandB< tfloat32_t, LayoutB, kAlignmentB, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L317)

<a id="type-022ca10b55e03d-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L351)

<a id="type-022ca10b55e03d-365992"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_16x8x32_S32S8S8S32_TN>, Layout<Shape<_2,_2,_1>>, Tile<_32,_32,_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L354)

<a id="type-022ca10b55e03d-7f65c3"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype( composition( Swizzle<2,4,3>{}, Layout<Shape <_16,_64>, Stride<_64, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L360)

<a id="type-022ca10b55e03d-cb2023"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype( composition( Swizzle<2,4,3>{}, Layout<Shape <_16,_64>, Stride<_64, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L376)

<a id="type-022ca10b55e03d-113b9a"></a> `TileShape` 的形状在该实例绑定为 128×128×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L479)

<a id="type-022ca10b55e03d-924c5b"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<UniversalFMA<ElementAccumulator, ElementA, ElementB, ElementC>>, Layout<Shape<_16, _16, _1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L482)

<a id="type-022ca10b55e03d-7b257b"></a> 运算类型 `DefaultOperandA` 在此特化采用 `detail::DefaultGemm_Simt_OperandA<ElementA, LayoutA, ThreadCount, 128, 8>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L488)

<a id="type-022ca10b55e03d-8d37b4"></a> 运算类型 `DefaultOperandB` 在此特化采用 `detail::DefaultGemm_Simt_OperandB<ElementB, LayoutB, ThreadCount, 128, 8>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L495)

<a id="type-022ca10b55e03d-ecaf97"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM61_DP4A>, Layout<Shape<_16,_16,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L539)

<a id="type-022ca10b55e03d-80a7c1"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape <_128, Shape <_4, _8>>, Stride< _4, Stride<_1,_512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L549)

<a id="type-022ca10b55e03d-2f23c7"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint32_t>, ElementA>{}, Layout<Shape <_32,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L554)

<a id="type-022ca10b55e03d-be9084"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape <_128, Shape <_4, _8>>, Stride< _4, Stride<_1,_512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L566)

<a id="type-022ca10b55e03d-630a29"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint32_t>, ElementB>{}, Layout<Shape <_32,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L571)

<a id="type-022ca10b55e03d-1bb5e5"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM61_DP4A>, Layout<Shape<_16, _16, _1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L614)

<a id="type-022ca10b55e03d-fb6a15"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint8_t>, ElementA>{}, Layout<Shape <_32, _8>, Stride< _1,_32>>{}, Layout<Shape < _1, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L624)

<a id="type-022ca10b55e03d-6b960d"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<uint8_t>, ElementB>{}, Layout<Shape <_32, _8>, Stride< _1,_32>>{}, Layout<Shape < _1, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L699)

<a id="type-022ca10b55e03d-349184"></a> `TileShape` 的形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L804)

<a id="type-022ca10b55e03d-1ad701"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape<_128,_16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L814)

<a id="type-022ca10b55e03d-7bf9fd"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * kAlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L817)

<a id="type-022ca10b55e03d-37cdc8"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<AlignmentTypeA>, ElementA>{}, Layout<Shape<_32,_8>>{}, Layout<Shape< _2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L818)

<a id="type-022ca10b55e03d-277769"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape<_128,_16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L824)

<a id="type-022ca10b55e03d-0b21d4"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * kAlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L827)

<a id="type-022ca10b55e03d-c991b9"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<AlignmentTypeB>, ElementB>{}, Layout<Shape<_32,_8>>{}, Layout<Shape< _2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L828)

<a id="type-022ca10b55e03d-88294b"></a> `SmemLayoutAtomA` 的坐标映射在该实例绑定为 `Layout<Shape <_128, _16>, Stride< _1, Int<128 + 1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L875)

<a id="type-022ca10b55e03d-c7345c"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementA>, ElementA>{}, Layout<Shape <_16,_16>, Stride<_16, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L879)

<a id="type-022ca10b55e03d-e79a73"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape <_128, _16>, Stride< _1, Int<128 + 1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L885)

<a id="type-022ca10b55e03d-a069e0"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementB>, ElementB>{}, Layout<Shape <_16,_16>, Stride<_16, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L889)

<a id="type-022ca10b55e03d-da6af0"></a> `SmemLayoutAtomB` 的坐标映射在该实例绑定为 `Layout<Shape <_128,_16>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1009)

<a id="type-022ca10b55e03d-0a13dd"></a> `TileShape` 的形状在该实例绑定为 128×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1048)

<a id="type-022ca10b55e03d-84880d"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM80_8x8x4_F64F64F64F64_TN>, Layout<Shape<_2,_2,_1>>, Tile<Layout<Shape<_16,_2>,Stride<_2,_1>>, Layout<Shape<_16,_2>,Stride<_2,_1>>, Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1051)

<a id="type-022ca10b55e03d-61f3a0"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype( composition(Swizzle<2,0,4>{}, Layout<Shape <_4,_16>, Stride<_1, _4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1059)

<a id="type-022ca10b55e03d-e9e839"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<double>, double>{}, Layout<Shape < _8,_16>, Stride<_16, _1>>{}, Layout<Shape<_1,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1065)

<a id="type-022ca10b55e03d-c391aa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype( composition(Swizzle<2,0,4>{}, Layout<Shape <_4,_16>, Stride<_1, _4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1072)

<a id="type-022ca10b55e03d-1f5a7d"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<double>, double>{}, Layout<Shape < _8,_16>, Stride<_16, _1>>{}, Layout<Shape<_1,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1078)

<a id="type-022ca10b55e03d-eded7a"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype( composition(Swizzle<2,2,2>{}, Layout<Shape <_16, _4>, Stride< _1,_16>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1139)

<a id="type-022ca10b55e03d-1864eb"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, double>{}, Layout<Shape <_16, _8>, Stride< _1,_16>>{}, Layout<Shape<_2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1145)

<a id="type-022ca10b55e03d-81a072"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype( composition(Swizzle<2,2,2>{}, Layout<Shape <_16, _4>, Stride< _1,_16>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1218)

<a id="type-022ca10b55e03d-210a01"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, double>{}, Layout<Shape <_16, _8>, Stride< _1,_16>>{}, Layout<Shape<_2,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1224)

<a id="type-022ca10b55e03d-936ac8"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom<SM90_16x8x16_F64F64F64F64_TN>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1329)

<a id="type-022ca10b55e03d-678484"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype( make_ordered_layout(Shape<_128,_16>{}, Step < _2, _1>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1334)

<a id="type-022ca10b55e03d-1f7f01"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, double>{}, Layout<Shape <_16,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_2>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1339)

<a id="type-022ca10b55e03d-fbdb0f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype( make_ordered_layout(Shape<_64,_16>{}, Step < _2, _1>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1346)

<a id="type-022ca10b55e03d-9d2bdf"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, double>{}, Layout<Shape <_16,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_2>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L1351)

<a id="type-9de96a86f194e9"></a> **`DefaultGemmGrouped`**。

<a id="type-9de96a86f194e9-7397d7"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmGrouped< typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle, GroupScheduleMode_, kInternalTranspose >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_grouped.h#L242)

<a id="type-d0c9b6d85a02d1"></a> **`DefaultGemmGrouped`**。

<a id="type-d0c9b6d85a02d1-7397d7"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmGrouped< typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle, GroupScheduleMode_, kInternalTranspose >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_grouped.h#L242)

<a id="type-d8ae1355362315"></a> **`DefaultGemmGrouped`**。

<a id="type-d8ae1355362315-7397d7"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmGrouped< typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle, GroupScheduleMode_, kInternalTranspose >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_grouped.h#L242)

<a id="type-9e8d2416ee9854"></a> **`DefaultGemmGroupedPerGroupScale`**。

<a id="type-9e8d2416ee9854-de95df"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmGroupedPerGroupScale< typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle, GroupScheduleMode_, kInternalTranspose >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_grouped_per_group_scale.h#L242)

<a id="type-85922c6f7aa07e"></a> **`DefaultGemmGroupedPerGroupScale`**。

<a id="type-85922c6f7aa07e-de95df"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmGroupedPerGroupScale< typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle, GroupScheduleMode_, kInternalTranspose >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_grouped_per_group_scale.h#L242)

<a id="type-6faa7647c28395"></a> **`DefaultGemmGroupedSoftmaxMainloopFusion`**。

<a id="type-6faa7647c28395-5e33ad"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmGroupedSoftmaxMainloopFusion< Mma, Epilogue, ThreadblockSwizzle, GroupScheduleMode_, kInternalTranspose >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_grouped_softmax_mainloop_fusion.h#L149)

<a id="type-45a276f08dca44"></a> **`DefaultGemmGroupedSoftmaxMainloopFusion`**。

<a id="type-45a276f08dca44-5e33ad"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmGroupedSoftmaxMainloopFusion< Mma, Epilogue, ThreadblockSwizzle, GroupScheduleMode_, kInternalTranspose >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_grouped_softmax_mainloop_fusion.h#L149)

<a id="type-798037c53076aa"></a> **`DefaultGemmGroupedSoftmaxMainloopFusion`**。

<a id="type-798037c53076aa-5e33ad"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmGroupedSoftmaxMainloopFusion< Mma, Epilogue, ThreadblockSwizzle, GroupScheduleMode_, kInternalTranspose >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_grouped_softmax_mainloop_fusion.h#L149)

<a id="type-35b697510e33d9"></a> **`DefaultGemmLayernormMainloopFusion`**。

<a id="type-35b697510e33d9-dbb587"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmLayernormMainloopFusion<Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_layernorm_mainloop_fusion.h#L128)

<a id="type-285327004317aa"></a> **`DefaultGemmLayernormMainloopFusion`**。

<a id="type-285327004317aa-dbb587"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmLayernormMainloopFusion<Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_layernorm_mainloop_fusion.h#L128)

<a id="type-81fd33a3c88559"></a> **`DefaultGemmLayernormMainloopFusion`**。

<a id="type-81fd33a3c88559-dbb587"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmLayernormMainloopFusion<Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_layernorm_mainloop_fusion.h#L128)

<a id="type-0ce30cd3976951"></a> **`DefaultGemmPlanarComplexUniversal`**。

<a id="type-0ce30cd3976951-9fbbf5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmPlanarComplex< Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_planar_complex_universal.h#L216)

<a id="type-0ce30cd3976951-8bfbcc"></a> 最终 kernel 类型 `GemmArrayKernel` 在此特化采用 `kernel::GemmPlanarComplexArray< Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_planar_complex_universal.h#L223)

<a id="type-6d9dc05be0890c"></a> **`DefaultGemmPlanarComplexUniversal`**。

<a id="type-6d9dc05be0890c-9fbbf5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmPlanarComplex< Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_planar_complex_universal.h#L216)

<a id="type-6d9dc05be0890c-8bfbcc"></a> 最终 kernel 类型 `GemmArrayKernel` 在此特化采用 `kernel::GemmPlanarComplexArray< Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_planar_complex_universal.h#L223)

<a id="type-ed09a7abdd3b9f"></a> **`DefaultGemmPlanarComplexUniversal`**。

<a id="type-ed09a7abdd3b9f-9fbbf5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmPlanarComplex< Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_planar_complex_universal.h#L216)

<a id="type-ed09a7abdd3b9f-8bfbcc"></a> 最终 kernel 类型 `GemmArrayKernel` 在此特化采用 `kernel::GemmPlanarComplexArray< Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_planar_complex_universal.h#L223)

<a id="type-1b7b29d1972d6b"></a> **`DefaultGemmSparseUniversal`**。

<a id="type-1b7b29d1972d6b-ec4248"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmSparseUniversal< typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_sparse_universal.h#L129)

<a id="type-c9a9ea726c2cbf"></a> **`DefaultGemmSparseUniversal`**。

<a id="type-c9a9ea726c2cbf-ec4248"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmSparseUniversal< typename DefaultGemmKernel::Mma, typename DefaultGemmKernel::Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_sparse_universal.h#L129)

<a id="type-9ca15f21453cac"></a> **`DefaultGemmSparseUniversalWithAbsmax`**。

<a id="type-9ca15f21453cac-4dcadf"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmSparseUniversalWithAbsmax< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_sparse_universal_with_absmax.h#L134)

<a id="type-2532bc2d232740"></a> **`DefaultGemmSparseUniversalWithAbsmax`**。

<a id="type-2532bc2d232740-4dcadf"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmSparseUniversalWithAbsmax< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_sparse_universal_with_absmax.h#L134)

<a id="type-cbc9f56babf947"></a> **`DefaultGemmSplitKParallel`**。

<a id="type-cbc9f56babf947-782781"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmSplitKParallel<Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_splitk_parallel.h#L127)

<a id="type-f845f79f79cd94"></a> **`DefaultGemmSplitKParallel`**。

<a id="type-f845f79f79cd94-782781"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmSplitKParallel<Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_splitk_parallel.h#L127)

<a id="type-ea083e71110eb7"></a> **`DefaultGemmSplitKParallel`**。

<a id="type-ea083e71110eb7-782781"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmSplitKParallel<Mma, Epilogue, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_splitk_parallel.h#L127)

<a id="type-bd47f64ed3f54d"></a> **`DefaultGemmStreamkWithBroadcast`**。

<a id="type-bd47f64ed3f54d-42f544"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmStreamkWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_streamk_with_broadcast.h#L133)

<a id="type-9ad56fcc6cd874"></a> **`DefaultGemmStreamkWithBroadcast`**。

<a id="type-9ad56fcc6cd874-42f544"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmStreamkWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_streamk_with_broadcast.h#L133)

<a id="type-6f60544a07f856"></a> **`DefaultGemmStreamkWithBroadcast`**。

<a id="type-6f60544a07f856-42f544"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmStreamkWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_streamk_with_broadcast.h#L133)

<a id="type-4a84bba5c944f0"></a> **`DefaultGemmWithAbsMax`**。

<a id="type-4a84bba5c944f0-5a18fc"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmWithAbsMax< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_with_absmax.h#L129)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
