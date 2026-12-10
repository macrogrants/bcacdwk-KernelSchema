# PORTABLE conv · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-f7ec376ba5eb0e"></a> **`DefaultConv3dDgrad`**。

<a id="type-f7ec376ba5eb0e-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L127)

<a id="type-f7ec376ba5eb0e-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L139)

<a id="type-f7ec376ba5eb0e-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L150)

<a id="type-f7ec376ba5eb0e-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L167)

<a id="type-f7ec376ba5eb0e-b29d15"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDgrad, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L176)

<a id="type-f7ec376ba5eb0e-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L368)

<a id="type-f7ec376ba5eb0e-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L385)

<a id="type-f7ec376ba5eb0e-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_dgrad.h#L589)

<a id="type-15bb1f5d13c8ac"></a> **`DefaultConv3dFprop`**。

<a id="type-15bb1f5d13c8ac-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop.h#L128)

<a id="type-15bb1f5d13c8ac-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop.h#L141)

<a id="type-15bb1f5d13c8ac-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop.h#L154)

<a id="type-15bb1f5d13c8ac-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop.h#L158)

<a id="type-15bb1f5d13c8ac-c6199e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop.h#L170)

<a id="type-15bb1f5d13c8ac-be8b67"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop.h#L179)

<a id="type-15bb1f5d13c8ac-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop.h#L277)

<a id="type-15bb1f5d13c8ac-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop.h#L594)

<a id="type-8ca515286f5302"></a> **`DefaultConv3dFpropFusion`**。

<a id="type-8ca515286f5302-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L137)

<a id="type-8ca515286f5302-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L148)

<a id="type-8ca515286f5302-237ae1"></a> 访问器类型与遍历方向 `IteratorScaleBias` 在此特化采用 `conv::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L159)

<a id="type-8ca515286f5302-44f990"></a> 访问器类型与遍历方向 `SmemIteratorScaleBias` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L164)

<a id="type-8ca515286f5302-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L170)

<a id="type-8ca515286f5302-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L200)

<a id="type-8ca515286f5302-d571e4"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionFusion< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_fprop_fusion.h#L209)

<a id="type-e3749f68f22dbe"></a> **`DefaultConv3dWgrad`**。

<a id="type-e3749f68f22dbe-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L127)

<a id="type-e3749f68f22dbe-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L138)

<a id="type-e3749f68f22dbe-b04bad"></a> MMA warp 级运算 `WarpMmaTensorOp` 随 `MmaCore` 的关联类型 `MmaTensorOp` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L149)

<a id="type-e3749f68f22dbe-800e00"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L166)

<a id="type-e3749f68f22dbe-2b22ac"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kWgrad, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L175)

<a id="type-e3749f68f22dbe-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L261)

<a id="type-e3749f68f22dbe-c6199e"></a> 回写路径 `Epilogue` 在此特化采用 `typename detail::DefaultConvEpilogue< ArchTag, ThreadblockShape, WarpMmaTensorOp, 1, EpilogueOutputOp >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L273)

<a id="type-e3749f68f22dbe-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L577)

<a id="type-e3749f68f22dbe-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv3d_wgrad.h#L594)

<a id="type-005aa662f91cdb"></a> **`DefaultConvEpilogue`**。

<a id="type-005aa662f91cdb-0db7bb"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d.h#L76)

<a id="type-89a354be87c037"></a> **`DefaultConvEpilogue< arch::Sm70, Shape, WarpMmaTensorOp, PartitionsK, OutputOp >`**。

<a id="type-89a354be87c037-9e93b9"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueVoltaTensorOp< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d.h#L99)

<a id="type-4ed454c95355a9"></a> **`DefaultConvEpilogueStridedDgrad`**。

<a id="type-4ed454c95355a9-8d0dda"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOpStridedDgrad< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d.h#L282)

<a id="type-dcf04857f9292a"></a> **`DefaultConvEpilogueStridedDgrad< arch::Sm70, Shape, WarpMmaTensorOp, PartitionsK, OutputOp >`**。

<a id="type-dcf04857f9292a-a542fb"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueVoltaTensorOpStridedDgrad< Shape, WarpMmaTensorOp, PartitionsK, OutputOp, OutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_conv2d.h#L305)

<a id="type-911e1cb2d386d3"></a> **`DefaultDeconv2d`**。

<a id="type-911e1cb2d386d3-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv2d.h#L137)

<a id="type-911e1cb2d386d3-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv2d.h#L149)

<a id="type-911e1cb2d386d3-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv2d.h#L163)

<a id="type-911e1cb2d386d3-1b3e79"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDeconv >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv2d.h#L192)

<a id="type-911e1cb2d386d3-9d22bc"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimtStridedDgrad< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv2d.h#L295)

<a id="type-911e1cb2d386d3-eae8fd"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionStridedDgrad< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDeconv >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv2d.h#L303)

<a id="type-911e1cb2d386d3-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv2d.h#L622)

<a id="type-f8404a84093f8a"></a> **`DefaultDeconv2dWithBroadcast`**。

<a id="type-f8404a84093f8a-5a6225"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolutionWithFusedEpilogue< typename ImplicitGemmBase::Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDeconv >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv2d_with_broadcast.h#L116)

<a id="type-4041d1baee066f"></a> **`DefaultDeconv3d`**。

<a id="type-4041d1baee066f-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv3d.h#L128)

<a id="type-4041d1baee066f-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv3d.h#L140)

<a id="type-4041d1baee066f-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv3d.h#L152)

<a id="type-4041d1baee066f-c1cbdb"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kDeconv, Conv3dProblemSize >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv3d.h#L181)

<a id="type-4041d1baee066f-ba0c1a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::ImplicitGemmPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_deconv3d.h#L384)

<a id="type-4fb280981be58d"></a> **`DefaultDepthwiseDirect2dConvFprop`**。

<a id="type-4fb280981be58d-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L332)

<a id="type-4fb280981be58d-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L344)

<a id="type-4fb280981be58d-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L356)

<a id="type-161ec5b5e13250"></a> **`DefaultDepthwiseFprop`**。

<a id="type-161ec5b5e13250-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L187)

<a id="type-161ec5b5e13250-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L200)

<a id="type-161ec5b5e13250-1d0d0c"></a> 矩阵乘加路径 `WarpMmaSimtOp` 随 `MmaCore` 的关联类型 `MmaWarpSimt` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L216)

<a id="type-161ec5b5e13250-51be4a"></a> 矩阵乘加路径 `Mma` 在此特化采用 `threadblock::DepthwiseFpropPipelined< ThreadblockShape, IteratorA, SmemIteratorA, IteratorB, SmemIteratorB, ElementC, LayoutC, MmaPolicy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L220)

<a id="type-161ec5b5e13250-4a21df"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< ThreadblockShape, WarpMmaSimtOp, EpilogueOutputOp, EpilogueOutputOp::kCount >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L232)

<a id="type-161ec5b5e13250-2791ca"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `conv::kernel::ImplicitGemmConvolution< Mma, Epilogue, ThreadblockSwizzle, conv::Operator::kFprop, Conv2dProblemSize, conv::GroupMode::kDepthwise >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/default_depthwise_fprop.h#L240)

<a id="type-a811d44059a62d"></a> **`Depthwise2dFpropDirectConvActivationIteratorFixedStrideDilationParams<layout::TensorNHWC>`**。

<a id="type-a811d44059a62d-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L159)

<a id="type-cc6b51811e6ab0"></a> **`Depthwise2dFpropDirectConvFilterIteratorParams<layout::TensorNHWC>`**。

<a id="type-cc6b51811e6ab0-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L201)

<a id="type-887156efc562dd"></a> **`Depthwise2dFpropDirectConvParams<layout::TensorNHWC>`**。

<a id="type-887156efc562dd-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_direct_conv_params.h#L78)

<a id="type-c1f677aa9fcd90"></a> **`DepthwiseFpropActivationDirect2dConvTileAccessIteratorFixedStrideDilation::set_activation_coord`**。

<a id="type-c1f677aa9fcd90-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_fixed_stride_dilation.h#L84)

<a id="type-d542c92c28c355"></a> **`DepthwiseFpropActivationDirect2dConvTileAccessIteratorOptimized::set_activation_coord`**。

<a id="type-d542c92c28c355-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_activation_tile_access_iterator_direct_conv_optimized.h#L81)

<a id="type-3370aac7573185"></a> **`DepthwiseFpropDirectConvMultipleStage::copy_tiles_and_advance`**。

<a id="type-3370aac7573185-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L145)

<a id="type-3370aac7573185-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L146)

<a id="type-3370aac7573185-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L147)

<a id="type-3370aac7573185-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_direct_conv_multistage.h#L148)

<a id="type-d5d56370b22a79"></a> **`DepthwiseFpropFilterDirectConvTileAccessIteratorOptimized`**。

<a id="type-d5d56370b22a79-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_filter_tile_access_iterator_direct_conv_optimized.h#L76)

<a id="type-b5c728b9e321c4"></a> **`DepthwiseFpropPipelined::operator()`**。

<a id="type-b5c728b9e321c4-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L141)

<a id="type-b5c728b9e321c4-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_fprop_pipelined.h#L142)

<a id="type-eae80568155b6d"></a> **`DirectConvolution`**。

<a id="type-eae80568155b6d-a26cd4"></a> 最终 kernel 类型 `UnderlyingKernel` 在此特化采用 `DirectConvolutionKernel_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/direct_convolution.h#L55)

<a id="type-cdfcc3e4305a1b"></a> **`DirectConvolution`**。

<a id="type-cdfcc3e4305a1b-f74ba8"></a> 矩阵乘加路径 `WarpMmaOperator` 随 `Mma::Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/direct_convolution.h#L245)

<a id="type-cdfcc3e4305a1b-e3feb3"></a> 所引用的元素和地址布局 `TensorRefA` 随 `Mma::IteratorA` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/direct_convolution.h#L265)

<a id="type-cdfcc3e4305a1b-aa737d"></a> 所引用的元素和地址布局 `TensorRefB` 随 `Mma::IteratorB` 的关联类型 `TensorRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/direct_convolution.h#L266)

<a id="type-cdfcc3e4305a1b-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/direct_convolution.h#L267)

<a id="type-af6b636fdb3d3c"></a> **`DirectConvolution::Arguments`**。

<a id="type-af6b636fdb3d3c-ea186e"></a> 最终 kernel 类型 `ReorderKernel` 在此特化采用 `typename conv::kernel::ReorderKernel<Params, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/direct_convolution.h#L359)

<a id="type-af1a20c918765f"></a> **`FpropScaleBiasReluTransform`**。

<a id="type-af1a20c918765f-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/scale_bias_relu_transform.h#L79)

<a id="type-af1a20c918765f-d691d3"></a> 缩放表示 `ScaleBiasOperand` 在此特化采用 `Array<T, MmaElements * MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/scale_bias_relu_transform.h#L80)

<a id="type-6b50462760004d"></a> **`InterleavedTestbedConv2d`**。

<a id="type-6b50462760004d-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L82)

<a id="type-6b50462760004d-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L88)

<a id="type-6b50462760004d-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed_interleaved.h#L95)

<a id="type-6207fad807bd62"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-6207fad807bd62-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5121)

<a id="type-6207fad807bd62-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5122)

<a id="type-6207fad807bd62-ca1584"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5135)

<a id="type-8c615a5887b49f"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-8c615a5887b49f-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5102)

<a id="type-8c615a5887b49f-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5103)

<a id="type-8c615a5887b49f-ca1584"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5116)

<a id="type-8707c95d00623d"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-8707c95d00623d-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1810)

<a id="type-8707c95d00623d-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1811)

<a id="type-e468cff80c4acd"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-e468cff80c4acd-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1810)

<a id="type-e468cff80c4acd-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1811)

<a id="type-63e3b8faebce31"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-63e3b8faebce31-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1810)

<a id="type-63e3b8faebce31-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1811)

<a id="type-0827f7e742f96a"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-0827f7e742f96a-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1901)

<a id="type-0827f7e742f96a-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1902)

<a id="type-2c9934b16b8b1c"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-2c9934b16b8b1c-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1908)

<a id="type-2c9934b16b8b1c-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1909)

<a id="type-69c32a1789f31e"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-69c32a1789f31e-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1901)

<a id="type-69c32a1789f31e-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1902)

<a id="type-7dcafecef4a487"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-7dcafecef4a487-d4f1a5"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6325)

<a id="type-ebcefafe5c8edc"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-ebcefafe5c8edc-d4f1a5"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7275)

<a id="type-76588770b1db52"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-76588770b1db52-d4f1a5"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int2b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7256)

<a id="type-a22f3d738322dc"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-a22f3d738322dc-882b83"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6579)

<a id="type-0cd47497ce8ff2"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-0cd47497ce8ff2-882b83"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7529)

<a id="type-765ca6f445f8ad"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-765ca6f445f8ad-882b83"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int4b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7510)

<a id="type-8cb735edacb16d"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-8cb735edacb16d-395543"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6459)

<a id="type-33cc31955f1d22"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-33cc31955f1d22-395543"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7409)

<a id="type-52649a7c0778d8"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-52649a7c0778d8-395543"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint2b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7390)

<a id="type-0174da3233c851"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-0174da3233c851-cde43a"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6703)

<a id="type-3e32fc3e39c016"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-3e32fc3e39c016-cde43a"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7653)

<a id="type-b8a0c19cc35d8b"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-b8a0c19cc35d8b-cde43a"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint4b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7634)

<a id="type-4d732617ebc052"></a> **`NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-4d732617ebc052-2d0514"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6827)

<a id="type-0ddecd0aace65a"></a> **`NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-0ddecd0aace65a-2d0514"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7777)

<a id="type-3a224cd6a2f85c"></a> **`NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-3a224cd6a2f85c-2d0514"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int8_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7758)

<a id="type-70a83a642656f8"></a> **`NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-70a83a642656f8-e8ff70"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6890)

<a id="type-88cedba757d74a"></a> **`NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-88cedba757d74a-e8ff70"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7840)

<a id="type-7255ca03a1bda3"></a> **`NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-7255ca03a1bda3-e8ff70"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint8_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7821)

<a id="type-f7a14a952decdc"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-f7a14a952decdc-21a7ec"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5699)

<a id="type-e6489c7bf6d384"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-e6489c7bf6d384-21a7ec"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5680)

<a id="type-3c754538a2effd"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int2b_t, N, Round>`**。

<a id="type-3c754538a2effd-911a9e"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4511)

<a id="type-98d0e38c10c4d7"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int2b_t, N, Round>`**。

<a id="type-98d0e38c10c4d7-911a9e"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5241)

<a id="type-e919743065d61f"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int2b_t, N, Round>`**。

<a id="type-e919743065d61f-911a9e"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int2b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5222)

<a id="type-75b7ba4213d4f8"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>`**。

<a id="type-75b7ba4213d4f8-6f2f22"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4966)

<a id="type-df0f231a6932ec"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>`**。

<a id="type-df0f231a6932ec-6f2f22"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5892)

<a id="type-d069bfa1317b0c"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>`**。

<a id="type-d069bfa1317b0c-6f2f22"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int4b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5873)

<a id="type-fc7f36f7008f26"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-fc7f36f7008f26-c515c1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4604)

<a id="type-cad85ed79ca893"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-cad85ed79ca893-c515c1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5334)

<a id="type-49c34fa80a37b3"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-49c34fa80a37b3-c515c1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint2b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5315)

<a id="type-731558ecf7d1d1"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-731558ecf7d1d1-7d31eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5180)

<a id="type-452aec9dc93dd1"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-452aec9dc93dd1-7d31eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6130)

<a id="type-3050dfa1111952"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-3050dfa1111952-7d31eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint4b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6111)

<a id="type-2f9da723c51e3c"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-2f9da723c51e3c-e09b7d"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5795)

<a id="type-64ad0b129f2854"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-64ad0b129f2854-e09b7d"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5776)

<a id="type-ad0624227b6be0"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int2b_t, N, Round>`**。

<a id="type-ad0624227b6be0-d36fe0"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4697)

<a id="type-efc4239c30e6b7"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int2b_t, N, Round>`**。

<a id="type-efc4239c30e6b7-d36fe0"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5427)

<a id="type-dfdee44a47d1c9"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int2b_t, N, Round>`**。

<a id="type-dfdee44a47d1c9-d36fe0"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int2b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5408)

<a id="type-36345cfb9dee3d"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int4b_t, N, Round>`**。

<a id="type-36345cfb9dee3d-0a0da1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5073)

<a id="type-66894e85b6c9d7"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int4b_t, N, Round>`**。

<a id="type-66894e85b6c9d7-0a0da1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6011)

<a id="type-fbc791535c811a"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int4b_t, N, Round>`**。

<a id="type-fbc791535c811a-0a0da1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int4b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5992)

<a id="type-2d8631962017dd"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-2d8631962017dd-5fd5a8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4790)

[返回PORTABLE conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
