# PORTABLE gemm · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-846d0f9ebf42b9"></a> **`::TEST`**。

<a id="type-846d0f9ebf42b9-1e9963"></a> 元素或操作数表示 `ElementWorkspace` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L249)

<a id="type-846d0f9ebf42b9-548296"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, ElementWorkspace, kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L262)

<a id="type-846d0f9ebf42b9-25b9fe"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< Shape, OutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L268)

<a id="type-9d7a560a5f0b52"></a> **`::TEST`**。

<a id="type-9d7a560a5f0b52-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L100)

<a id="type-9d7a560a5f0b52-76d4c7"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap<Shape, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L104)

<a id="type-9d7a560a5f0b52-f026be"></a> tile 几何 `ThreadTileShape` 在此特化采用 `layout::PitchLinearShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L172)

<a id="type-9d7a560a5f0b52-3a9b0b"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap<Shape, kThreads, ThreadTileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L177)

<a id="type-8658eef4ab1979"></a> **`::TEST`**。

<a id="type-8658eef4ab1979-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L156)

<a id="type-01efb23ec0da44"></a> **`::TEST`**。

<a id="type-01efb23ec0da44-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L169)

<a id="type-01efb23ec0da44-2c20d4"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L171)

<a id="type-01efb23ec0da44-4709af"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L197)

<a id="type-01efb23ec0da44-286000"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L379)

<a id="type-4fe7a1d1a66ec5"></a> **`::TEST`**。

<a id="type-4fe7a1d1a66ec5-8cab96"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleave>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L166)

<a id="type-4fe7a1d1a66ec5-40e185"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleave>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tensor_ref.cu#L199)

<a id="type-7913fcfa1e4d28"></a> **`::TEST`**。

<a id="type-7913fcfa1e4d28-4709af"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L178)

<a id="type-7913fcfa1e4d28-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L180)

<a id="type-7913fcfa1e4d28-6a727c"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `complex<float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L272)

<a id="type-7913fcfa1e4d28-2c20d4"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L298)

<a id="type-7913fcfa1e4d28-286000"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L348)

<a id="type-7913fcfa1e4d28-37e2c8"></a> 元素或操作数表示 `ElementSource` 在此特化采用 `unsigned`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L374)

<a id="type-ee7900c55025bc"></a> **`::TEST`**。

<a id="type-ee7900c55025bc-35773d"></a> `GenericLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_8, _4>, Stride<_1, _8>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L84)

<a id="type-ee7900c55025bc-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L85)

<a id="type-ee7900c55025bc-2fc431"></a> `GenericLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_8, _4>, Stride<_4, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L94)

<a id="type-ee7900c55025bc-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L95)

<a id="type-ee7900c55025bc-d4694f"></a> 坐标到存储偏移的映射 `GenericLayout` 在此特化采用 `decltype( composition( Swizzle<3,3,3>{}, Layout<Shape<_128, _64>, Stride<_64, _1>>{}) )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L108)

<a id="type-ee7900c55025bc-3f01e8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<half_t>::value, 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L114)

<a id="type-ee7900c55025bc-76b247"></a> 坐标到存储偏移的映射 `GenericLayout` 在此特化采用 `decltype( composition( Swizzle<3,3,4>{}, Layout<Shape<_128, _64>>{}) )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L125)

<a id="type-ee7900c55025bc-ae5d4f"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<half_t>::value, 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L131)

<a id="type-338dd9ce823bfb"></a> **`::TEST`**。

<a id="type-338dd9ce823bfb-977f30"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L407)

<a id="type-338dd9ce823bfb-e83b5c"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 1, ElementAccumulator, ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L413)

<a id="type-338dd9ce823bfb-a4f816"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L438)

<a id="type-338dd9ce823bfb-76b111"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L469)

<a id="type-2b2e3c2401f1be"></a> **`::TensorScaleBiasGemm`**。

<a id="type-2b2e3c2401f1be-7a8d18"></a> tile 的表示 `OutputTile` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/reference/device/tensor_scale_bias.h#L258)

<a id="type-93048fe34f8e9c"></a> **`::TestAll`**。

<a id="type-93048fe34f8e9c-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3832)

<a id="type-115b3a66606c28"></a> **`::TestAll`**。

<a id="type-115b3a66606c28-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2203)

<a id="type-4e0ecb9965c61e"></a> **`::TestAll`**。

<a id="type-4e0ecb9965c61e-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2129)

<a id="type-3f14672aeba43e"></a> **`::TestAll`**。

<a id="type-3f14672aeba43e-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3832)

<a id="type-b24e90315bf35e"></a> **`::TestAll`**。

<a id="type-b24e90315bf35e-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3830)

<a id="type-59b59a2d982178"></a> **`::TestAll`**。

<a id="type-59b59a2d982178-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2205)

<a id="type-7a0d4a2406ea92"></a> **`::TestAll`**。

<a id="type-7a0d4a2406ea92-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2205)

<a id="type-e0da2c3e124560"></a> **`::TestAll`**。

<a id="type-e0da2c3e124560-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L3307)

<a id="type-436b22fd62a9b8"></a> **`::TestAllEVT`**。

<a id="type-436b22fd62a9b8-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1683)

<a id="type-1c3985539638af"></a> **`::TestAllEVT`**。

<a id="type-1c3985539638af-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1691)

<a id="type-3abedc7d9d4639"></a> **`::TestAllEVT`**。

<a id="type-3abedc7d9d4639-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_evt.hpp#L1683)

<a id="type-261604258942c1"></a> **`::TestAllGemm`**。条件 `编译分支 0`。

<a id="type-261604258942c1-c7ab74"></a> GEMM kernel 在此以问题形状 `Gemm::GemmKernel::Mma`、主循环 `Gemm::GemmKernel::Epilogue` 和 epilogue `cutlass::gemm::threadblock::GemmIdentityThreadblockSwizzle<>` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L544)

<a id="type-89215d69f9585d"></a> **`::TestAllGemm`**。条件 `编译分支 0`。

<a id="type-89215d69f9585d-c7ab74"></a> GEMM kernel 在此以问题形状 `Gemm::GemmKernel::Mma`、主循环 `Gemm::GemmKernel::Epilogue` 和 epilogue `cutlass::gemm::threadblock::GemmIdentityThreadblockSwizzle<>` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed.h#L544)

<a id="type-07f71b19124414"></a> **`::TestAllGemm`**。条件 `编译分支 0`。

<a id="type-07f71b19124414-c7ab74"></a> GEMM kernel 在此以问题形状 `Gemm::GemmKernel::Mma`、主循环 `Gemm::GemmKernel::Epilogue` 和 epilogue `cutlass::gemm::threadblock::GemmIdentityThreadblockSwizzle<>` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed.h#L544)

<a id="type-682c691c9eb1f7"></a> **`::TestAllGemm`**。条件 `编译分支 0，前项的 else 分支`。

<a id="type-682c691c9eb1f7-28413e"></a> 最终 kernel 类型 `UniversalKernel` 在此特化采用 `gemm::kernel::GemmUniversalStreamk< typename Gemm::GemmKernel::Mma, typename Gemm::GemmKernel::Epilogue, gemm::threadblock::ThreadblockSwizzleStreamK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/testbed.h#L551)

<a id="type-0cf3fcafbf6daf"></a> **`::TestAllGemm`**。条件 `编译分支 0，前项的 else 分支`。

<a id="type-0cf3fcafbf6daf-28413e"></a> 最终 kernel 类型 `UniversalKernel` 在此特化采用 `gemm::kernel::GemmUniversalStreamk< typename Gemm::GemmKernel::Mma, typename Gemm::GemmKernel::Epilogue, gemm::threadblock::ThreadblockSwizzleStreamK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/testbed.h#L551)

<a id="type-6b317f9bcb5296"></a> **`::TestAllGemm`**。条件 `编译分支 0，前项的 else 分支`。

<a id="type-6b317f9bcb5296-28413e"></a> 最终 kernel 类型 `UniversalKernel` 在此特化采用 `gemm::kernel::GemmUniversalStreamk< typename Gemm::GemmKernel::Mma, typename Gemm::GemmKernel::Epilogue, gemm::threadblock::ThreadblockSwizzleStreamK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/testbed.h#L551)

<a id="type-2517a8a77d31a6"></a> **`::TestAllTensorBroadcast`**。

<a id="type-2517a8a77d31a6-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L444)

<a id="type-35df81c2ee4ed4"></a> **`::TestAllTensorBroadcast`**。

<a id="type-35df81c2ee4ed4-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_tensor_broadcast.hpp#L444)

<a id="type-461627cc03ddea"></a> **`::TestGemmPerf3x`**。

<a id="type-461627cc03ddea-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3154)

<a id="type-461627cc03ddea-1d8b8e"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3156)

<a id="type-bd4afbc53ce919"></a> **`::TestGemmPerf3x`**。

<a id="type-bd4afbc53ce919-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3154)

<a id="type-bd4afbc53ce919-1d8b8e"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3156)

<a id="type-09f004fa9c78fc"></a> **`::TestGemmPerf3x`**。

<a id="type-09f004fa9c78fc-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3152)

<a id="type-09f004fa9c78fc-1d8b8e"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3154)

<a id="type-dc905814545669"></a> **`::TestGemmPerf3x`**。

<a id="type-dc905814545669-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2641)

<a id="type-dc905814545669-1d8b8e"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2643)

<a id="type-0d75bf7d6e174b"></a> **`::TestRuntimeDataTypeSmall`**。

<a id="type-0d75bf7d6e174b-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3209)

<a id="type-0d75bf7d6e174b-badebf"></a> 元素或操作数表示 `InternalElementA` 随 `Gemm::GemmKernel` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3214)

<a id="type-0d75bf7d6e174b-32ad1c"></a> 元素或操作数表示 `InternalElementB` 随 `Gemm::GemmKernel` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3215)

<a id="type-e068dffe8c283e"></a> **`::TestRuntimeDataTypeSmall`**。

<a id="type-e068dffe8c283e-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3209)

<a id="type-e068dffe8c283e-badebf"></a> 元素或操作数表示 `InternalElementA` 随 `Gemm::GemmKernel` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3214)

<a id="type-e068dffe8c283e-32ad1c"></a> 元素或操作数表示 `InternalElementB` 随 `Gemm::GemmKernel` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3215)

<a id="type-a0b1ec123f48c1"></a> **`::TestRuntimeDataTypeSmall`**。

<a id="type-a0b1ec123f48c1-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3207)

<a id="type-a0b1ec123f48c1-badebf"></a> 元素或操作数表示 `InternalElementA` 随 `Gemm::GemmKernel` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3212)

<a id="type-a0b1ec123f48c1-32ad1c"></a> 元素或操作数表示 `InternalElementB` 随 `Gemm::GemmKernel` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3213)

<a id="type-5d9e81b59e6305"></a> **`::TestRuntimeDataTypeSmall`**。

<a id="type-5d9e81b59e6305-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2696)

<a id="type-5d9e81b59e6305-badebf"></a> 元素或操作数表示 `InternalElementA` 随 `Gemm::GemmKernel` 的关联类型 `ElementA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2701)

<a id="type-5d9e81b59e6305-32ad1c"></a> 元素或操作数表示 `InternalElementB` 随 `Gemm::GemmKernel` 的关联类型 `ElementB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L2702)

<a id="type-82b57580bb88f2"></a> **`::TestSmall`**。

<a id="type-82b57580bb88f2-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x.hpp#L3651)

<a id="type-8596cde1b81a46"></a> **`::TestSmall`**。

<a id="type-8596cde1b81a46-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2272)

<a id="type-4089257cbf53a1"></a> **`::TestSmall`**。

<a id="type-4089257cbf53a1-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2198)

<a id="type-ede240f03830d5"></a> **`::TestSmall`**。

<a id="type-ede240f03830d5-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x.hpp#L3651)

<a id="type-110d7d557d90d0"></a> **`::TestSmall`**。

<a id="type-110d7d557d90d0-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_testbed_3x.hpp#L3649)

<a id="type-0e8dc55e89dd5f"></a> **`::TestSmall`**。

<a id="type-0e8dc55e89dd5f-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2274)

<a id="type-14ff1fb860710a"></a> **`::TestSmall`**。

<a id="type-14ff1fb860710a-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_testbed_3x_ptr_array.hpp#L2274)

<a id="type-4c253962c6ae3c"></a> **`::TestSmall`**。

<a id="type-4c253962c6ae3c-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_testbed_3x.hpp#L3138)

<a id="type-26db0addaff04a"></a> **`::TestTileIterator`**。

<a id="type-26db0addaff04a-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/04_tile_iterator/tile_iterator.cu#L130)

<a id="type-26db0addaff04a-76d4c7"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap<Shape, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/04_tile_iterator/tile_iterator.cu#L137)

<a id="type-0f165b7b5b9408"></a> **`::TestTileIterator`**。

<a id="type-0f165b7b5b9408-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/04_tile_iterator/tile_iterator.cu#L130)

<a id="type-0f165b7b5b9408-76d4c7"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap<Shape, kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/04_tile_iterator/tile_iterator.cu#L137)

<a id="type-88c3879249f1b1"></a> **`::add_pointer_offset`**。

<a id="type-88c3879249f1b1-63d2d3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1352)

<a id="type-88c3879249f1b1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1369)

<a id="type-88c3879249f1b1-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1378)

<a id="type-88c3879249f1b1-cb17f0"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<InterleavedN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3583)

<a id="type-f80ed96c47d7d3"></a> **`::add_pointer_offset`**。

<a id="type-f80ed96c47d7d3-4d4a66"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L891)

<a id="type-f80ed96c47d7d3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L907)

<a id="type-f80ed96c47d7d3-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L916)

<a id="type-f80ed96c47d7d3-63d2d3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2172)

<a id="type-f80ed96c47d7d3-cb17f0"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4412)

<a id="type-44dd0246f23c3a"></a> **`::add_pointer_offset`**。

<a id="type-44dd0246f23c3a-4d4a66"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L891)

<a id="type-44dd0246f23c3a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L907)

<a id="type-44dd0246f23c3a-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L916)

<a id="type-44dd0246f23c3a-63d2d3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2172)

<a id="type-44dd0246f23c3a-cb17f0"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNCxHWx<InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4412)

<a id="type-36b54618b1cb94"></a> **`::batched_gemv_kernel_test`**。

<a id="type-36b54618b1cb94-aff851"></a> 最终 kernel 类型 `GemvKernel` 在此特化采用 `gemm::kernel::DefaultGemv<ThreadBlockShape, ThreadShape, ElementA, LayoutA, ElementB, LayoutB, ElementCD, LayoutCD, ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/testbed_gemv.h#L82)

<a id="type-85314e14076e0f"></a> **`::batched_gemv_kernel_test`**。

<a id="type-85314e14076e0f-aff851"></a> 最终 kernel 类型 `GemvKernel` 在此特化采用 `gemm::kernel::DefaultGemv<ThreadBlockShape, ThreadShape, ElementA, LayoutA, ElementB, LayoutB, ElementCD, LayoutCD, ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/testbed_gemv.h#L82)

<a id="type-76f47018f25063"></a> **`::batched_gemv_threadblock_test`**。

<a id="type-76f47018f25063-9c8845"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<1, THREAD_N, THREAD_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L123)

<a id="type-76f47018f25063-598f17"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::threadblock::Gemv<Core>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L141)

<a id="type-6ff8d700c63edb"></a> **`::batched_gemv_threadblock_test`**。

<a id="type-6ff8d700c63edb-9c8845"></a> `ThreadShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<1, THREAD_N, THREAD_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L123)

<a id="type-6ff8d700c63edb-598f17"></a> 矩阵乘加路径 `Mma` 在此特化采用 `gemm::threadblock::Gemv<Core>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L141)

<a id="type-bc37cc24b6d166"></a> **`::calcMaxWorkspaceSizeTmaWarpSpecializedMixedInput`**。

<a id="type-bc37cc24b6d166-f57c06"></a> `_Ktile` 的编译期表示在该实例绑定为 `Int<Ktile>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws_mixed_dtype.h#L260)

<a id="type-087579c13f9521"></a> **`::compute_1d_scaling_factor_and_quantized_output`**。

<a id="type-087579c13f9521-e3d54b"></a> 元素或操作数表示 `ElementSfD` 在此特化采用 `typename ElementTraits<typename EpilogueParams::EngineSfD::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/gett.hpp#L374)

<a id="type-c610c66198edb9"></a> **`::compute_1d_scaling_factor_and_quantized_output`**。

<a id="type-c610c66198edb9-e3d54b"></a> 元素或操作数表示 `ElementSfD` 在此特化采用 `typename ElementTraits<typename EpilogueParams::EngineSfD::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/gett.hpp#L374)

<a id="type-e167aeb87d2502"></a> **`::compute_gemm`**。

<a id="type-e167aeb87d2502-7a8d18"></a> tile 的表示 `OutputTile` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/gemm.h#L92)

<a id="type-fdc04a28e0234a"></a> **`::compute_gemm`**。

<a id="type-fdc04a28e0234a-7a8d18"></a> tile 的表示 `OutputTile` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/gemm.h#L92)

<a id="type-ba5c2aefeb0a4a"></a> **`::compute_memory_reordering_atom`**。

<a id="type-ba5c2aefeb0a4a-ae6868"></a> 矩阵乘加路径 `MmaAtom` 在此特化采用 `decltype(SM90::GMMA::rs_op_selector<ElementMma, ElementMma, float, Shape<_64,_16,_32>>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L363)

<a id="type-ba5c2aefeb0a4a-a73883"></a> 矩阵乘加路径 `MmaTraits` 在此特化采用 `MMA_Traits<MmaAtom>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L364)

<a id="type-123da60a84d81b"></a> **`::compute_memory_reordering_atom`**。

<a id="type-123da60a84d81b-ae6868"></a> 矩阵乘加路径 `MmaAtom` 在此特化采用 `decltype(SM90::GMMA::rs_op_selector<ElementMma, ElementMma, float, Shape<_64,_16,_32>>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L371)

<a id="type-123da60a84d81b-a73883"></a> 矩阵乘加路径 `MmaTraits` 在此特化采用 `MMA_Traits<MmaAtom>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L372)

<a id="type-957b82bdc1714b"></a> **`::cooperative_1x128_by_128x128_fp8_gemm_kernel`**。条件 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 900))`。

<a id="type-957b82bdc1714b-5d6d14"></a> 同步对象 `Barrier` 在此特化采用 `cuda::barrier<cuda::thread_scope_block>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L272)

<a id="type-2a52fb3f5ab7b1"></a> **`::copy_scales_and_advance`**。

<a id="type-2a52fb3f5ab7b1-b7161d"></a> 元素或操作数表示 `ElementScale` 随 `IteratorScale` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L106)

<a id="type-2a52fb3f5ab7b1-d08a64"></a> 坐标到存储偏移的映射 `LayoutScale` 随 `IteratorScale` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L107)

<a id="type-2a52fb3f5ab7b1-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L169)

<a id="type-2a52fb3f5ab7b1-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L170)

<a id="type-2a52fb3f5ab7b1-9bf50d"></a> 坐标到存储偏移的映射 `LayoutDetailsForB` 在此特化采用 `kernel::LayoutDetailsB<ElementA, ElementB, ArchTag>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_finegrained.h#L175)

<a id="type-16ce8784c09c7a"></a> **`::copy_scales_and_advance`**。

<a id="type-16ce8784c09c7a-b7161d"></a> 元素或操作数表示 `ElementScale` 随 `IteratorScale` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L93)

<a id="type-16ce8784c09c7a-d08a64"></a> 坐标到存储偏移的映射 `LayoutScale` 随 `IteratorScale` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L94)

<a id="type-16ce8784c09c7a-9f8e0c"></a> 每线程片段类型 `FragmentScale` 随 `IteratorScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L116)

<a id="type-16ce8784c09c7a-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L144)

<a id="type-16ce8784c09c7a-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L145)

<a id="type-16ce8784c09c7a-55a338"></a> 每线程片段类型 `WarpFragmentScale` 随 `Dequantizer` 的关联类型 `FragmentScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L148)

<a id="type-16ce8784c09c7a-e2fd9e"></a> 每线程片段类型 `WarpFragmentZero` 随 `Dequantizer` 的关联类型 `FragmentZero` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L149)

<a id="type-16ce8784c09c7a-9bf50d"></a> 坐标到存储偏移的映射 `LayoutDetailsForB` 在此特化采用 `kernel::LayoutDetailsB<ElementA, ElementB, ArchTag>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L153)

<a id="type-16ce8784c09c7a-3d0c78"></a> 缩放表示 `TransformScale` 在此特化采用 `NumericArrayConverter<typename SmemIteratorScale::Element, typename FragmentScale::Element, FragmentScale::kElements>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L214)

<a id="type-16ce8784c09c7a-1925a8"></a> 每线程片段类型 `FragmentElement` 随 `FragmentScale` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_pipelined_finegrained.h#L225)

<a id="type-ae2a34b4ca44d0"></a> **`::copy_tiles_and_advance`**。

<a id="type-ae2a34b4ca44d0-b7161d"></a> 元素或操作数表示 `ElementScale` 随 `IteratorScale` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L106)

<a id="type-ae2a34b4ca44d0-d08a64"></a> 坐标到存储偏移的映射 `LayoutScale` 随 `IteratorScale` 的关联类型 `Layout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L107)

<a id="type-ae2a34b4ca44d0-9f8e0c"></a> 每线程片段类型 `FragmentScale` 随 `IteratorScale` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L125)

<a id="type-ae2a34b4ca44d0-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L170)

<a id="type-ae2a34b4ca44d0-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L171)

<a id="type-ae2a34b4ca44d0-9bf50d"></a> 坐标到存储偏移的映射 `LayoutDetailsForB` 在此特化采用 `kernel::LayoutDetailsB<ElementA, ElementB, ArchTag>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/dq_mma_multistage_percol.h#L176)

<a id="type-daf44753bc6638"></a> **`::dequantize`**。

<a id="type-daf44753bc6638-c53aad"></a> 矩阵乘加路径 `_MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L330)

<a id="type-daf44753bc6638-310f1a"></a> 矩阵乘加路径 `ExpandedMmaOperandB` 在此特化采用 `Array<typename FragmentDequantizedOperand::Element, kExpansionFactor * _MmaOperandB::kElements>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L331)

<a id="type-45b6fe7f5ca4a2"></a> **`::dequantize`**。条件 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) && defined(ENABLE_BF16))`。

<a id="type-45b6fe7f5ca4a2-c53aad"></a> 矩阵乘加路径 `_MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L147)

<a id="type-45b6fe7f5ca4a2-5708b4"></a> 矩阵乘加路径 `ExpandedMmaOperandB` 在此特化采用 `Array<typename _MmaOperandB::Element, kExpansionFactor * _MmaOperandB::kElements>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L148)

<a id="type-dcd5186d899756"></a> **`::device_copy_kernel`**。

<a id="type-dcd5186d899756-65644c"></a> 元素或操作数表示 `ElementSrc` 随 `TensorSource` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/util/device_copy.h#L60)

<a id="type-dcd5186d899756-135779"></a> 元素或操作数表示 `ElementDst` 随 `TensorDestination` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/65_distributed_gemm/util/device_copy.h#L61)

<a id="type-33bb81e539d0f9"></a> **`::device_copy_kernel`**。

<a id="type-33bb81e539d0f9-65644c"></a> 元素或操作数表示 `ElementSrc` 随 `TensorSource` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/common/dist_gemm_helpers.h#L140)

<a id="type-33bb81e539d0f9-135779"></a> 元素或操作数表示 `ElementDst` 随 `TensorDestination` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/common/dist_gemm_helpers.h#L141)

<a id="type-30b95b89c18d08"></a> **`::device_copy_kernel`**。

<a id="type-30b95b89c18d08-65644c"></a> 元素或操作数表示 `ElementSrc` 随 `TensorSource` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L140)

<a id="type-30b95b89c18d08-135779"></a> 元素或操作数表示 `ElementDst` 随 `TensorDestination` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/dist_gemm_helpers.h#L141)

<a id="type-cc82f386d0fe55"></a> **`::dispatchMoeGemmSelectTileShapeTmaWarpSpecialized`**。

<a id="type-cc82f386d0fe55-960332"></a> `KTileDim` 的编译期表示在该实例绑定为 `Int<KtileBytes>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L419)

<a id="type-cc82f386d0fe55-572844"></a> `TileShape` 的形状在该实例绑定为 `Shape<_##M, _##N, KTileDim>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L420)

<a id="type-33a873a947a6a8"></a> **`::fp8_gemm_kernel`**。条件 `编译分支 (defined(__CUDA_ARCH__) and (__CUDA_ARCH__ == 900))`。

<a id="type-33a873a947a6a8-a6755e"></a> 矩阵原子类型 `WGMMA` 在此特化采用 `typename FP8MMASelector<BLOCK_N>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L81)

<a id="type-33a873a947a6a8-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L82)

<a id="type-d7ebea97a5074f"></a> **`::fp8_gemm_kernel_swapAB`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-d7ebea97a5074f-a6755e"></a> 矩阵原子类型 `WGMMA` 在此特化采用 `typename FP8MMASelector<BLOCK_N>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L458)

<a id="type-d7ebea97a5074f-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/fp8_gemm_impl.cuh#L459)

<a id="type-846c7a0399ce75"></a> **`::gemm_dispatch_sm89`**。

<a id="type-846c7a0399ce75-02d6c5"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1383)

<a id="type-846c7a0399ce75-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1385)

<a id="type-846c7a0399ce75-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1386)

<a id="type-846c7a0399ce75-34d5a3"></a> `TileShape` 的M/N/K 形状在该实例绑定为 32×128×128。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1388)

<a id="type-846c7a0399ce75-bffcc4"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `ada_blockwise_gemm::AdaBlockwiseGemmKernel<KT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fp8_blockscale_gemm/fp8_blockscale_gemm_kernel.cuh#L1392)

<a id="type-b80e020b919d4d"></a> **`::gemm_iters`**。

<a id="type-b80e020b919d4d-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_pipelined.h#L290)

<a id="type-b80e020b919d4d-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_pipelined.h#L291)

<a id="type-9e1ee6aeb96354"></a> **`::gemm_iters`**。

<a id="type-9e1ee6aeb96354-5dfb5a"></a> 每线程片段类型 `WarpFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_pipelined.h#L290)

<a id="type-9e1ee6aeb96354-938135"></a> 每线程片段类型 `WarpFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_pipelined.h#L291)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
