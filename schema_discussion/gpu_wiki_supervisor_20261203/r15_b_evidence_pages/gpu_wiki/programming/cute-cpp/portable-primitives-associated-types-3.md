# PORTABLE primitives · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-0e32e383673f96"></a> **`Matrix<Element_, 4, 2>`**。

<a id="type-0e32e383673f96-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L9958)

<a id="type-81a5c0702ea75b"></a> **`Matrix<Element_, 4, 3>`**。

<a id="type-81a5c0702ea75b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L10998)

<a id="type-c9c7cbd42e0b46"></a> **`Matrix<Element_, 4, 4>`**。

<a id="type-c9c7cbd42e0b46-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/matrix.h#L12331)

<a id="type-8e8395ba6b7dbc"></a> **`MultiplicandTileIteratorTestbed`**。

<a id="type-8e8395ba6b7dbc-7bc5b5"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L111)

<a id="type-8e8395ba6b7dbc-df9185"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinearWarpRakedThreadMap< Shape, kThreads, layout::PitchLinearShape<8, 4>, 128 / sizeof_bits<Element>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L116)

<a id="type-59f9999917c938"></a> **`NamedBarrierManager`**。

<a id="type-59f9999917c938-f8bbd9"></a> 同步对象 `BarrierSync` 在此特化采用 `GenericBarrier<detail::NamedBarrierSync<ThreadCount, BarrierId>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L238)

<a id="type-9627942931ae56"></a> **`OperationProfiler`**。

<a id="type-9627942931ae56-dab6ee"></a> 运算类型 `OperationProfilerVector` 在此特化采用 `std::vector<std::unique_ptr<OperationProfiler>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/operation_profiler.h#L280)

<a id="type-3bb1bb4b6db312"></a> **`Options`**。

<a id="type-3bb1bb4b6db312-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L172)

<a id="type-3bb1bb4b6db312-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L173)

<a id="type-3bb1bb4b6db312-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L174)

<a id="type-3bb1bb4b6db312-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L182)

<a id="type-3bb1bb4b6db312-6cb67c"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L188)

<a id="type-3bb1bb4b6db312-44cf7e"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L191)

<a id="type-3bb1bb4b6db312-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L193)

<a id="type-3bb1bb4b6db312-98576b"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< float, 128 / sizeof_bits<float>::value, float, float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L199)

<a id="type-4be192fbd7a4f1"></a> **`Options`**。

<a id="type-4be192fbd7a4f1-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L189)

<a id="type-4be192fbd7a4f1-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L190)

<a id="type-4be192fbd7a4f1-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L191)

<a id="type-4be192fbd7a4f1-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L197)

<a id="type-4be192fbd7a4f1-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L198)

<a id="type-4be192fbd7a4f1-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L199)

<a id="type-4be192fbd7a4f1-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L202)

<a id="type-4be192fbd7a4f1-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L208)

<a id="type-4be192fbd7a4f1-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L211)

<a id="type-4be192fbd7a4f1-4231a6"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L213)

<a id="type-4be192fbd7a4f1-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L224)

<a id="type-478660cab177a4"></a> **`PackedVectorLayout`**。

<a id="type-478660cab177a4-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/vector.h#L61)

<a id="type-24f85414fbb103"></a> **`PitchLinear`**。

<a id="type-24f85414fbb103-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/pitch_linear.h#L69)

<a id="type-456748dbd41078"></a> **`PitchLinear2DThreadTileStripminedThreadMap <Shape_, Threads, cutlass::layout::PitchLinearShape<4, 4>>`**。

<a id="type-456748dbd41078-17f884"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L797)

<a id="type-d954f39b0ed475"></a> **`PitchLinearStridedWarpRakedThreadMap`**。

<a id="type-d954f39b0ed475-c0a9b9"></a> 线程到元素的映射 `BaseThreadMap` 在此特化采用 `PitchLinearWarpRakedThreadMap< Shape, kThreads, WarpThreadArrangement, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L379)

<a id="type-d954f39b0ed475-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L422)

<a id="type-d9d9b509144e9a"></a> **`PitchLinearStripminedThreadMap`**。

<a id="type-d9d9b509144e9a-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L84)

<a id="type-bd7729033acce2"></a> **`PitchLinearTilePolicyStripminedThreadContiguous`**。

<a id="type-bd7729033acce2-2c3cba"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / (kThreads * kElementsPerAccess), Shape::kStrided>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L164)

<a id="type-dbe58a58911264"></a> **`PitchLinearTilePolicyStripminedThreadStrided`**。

<a id="type-dbe58a58911264-75085d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L192)

<a id="type-ebf17b37806311"></a> **`PitchLinearWarpRakedThreadMap`**。

<a id="type-ebf17b37806311-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L236)

<a id="type-ebf17b37806311-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L293)

<a id="type-9b2bf6a1650edf"></a> **`PitchLinearWarpRakedThreadMap::Detail`**。

<a id="type-9b2bf6a1650edf-871e4f"></a> 单次访问类型 `ShapeInAccesses` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L255)

<a id="type-9b2bf6a1650edf-1d91d6"></a> 迭代计数配置 `WarpAccessIterations` 在此特化采用 `layout::PitchLinearShape< ShapeInAccesses::kContiguous / WarpThreadArrangement::kContiguous, ShapeInAccesses::kStrided / WarpThreadArrangement::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L269)

<a id="type-34267031cc3a98"></a> **`PitchLinearWarpStripedThreadMap`**。

<a id="type-34267031cc3a98-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L664)

<a id="type-34267031cc3a98-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L711)

<a id="type-49b3cd93865e9a"></a> **`PitchLinearWarpStripedThreadMap::Detail`**。

<a id="type-49b3cd93865e9a-871e4f"></a> 单次访问类型 `ShapeInAccesses` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L683)

<a id="type-49b3cd93865e9a-1d91d6"></a> 迭代计数配置 `WarpAccessIterations` 在此特化采用 `layout::PitchLinearShape< ShapeInAccesses::kContiguous / WarpThreadArrangement::kContiguous, ShapeInAccesses::kStrided / WarpThreadArrangement::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/pitch_linear_thread_map.h#L689)

<a id="type-c3b7bafb90c1a9"></a> **`PlanarComplexReference`**。

<a id="type-c3b7bafb90c1a9-6904f9"></a> 元素或操作数表示 `ComplexElement` 在此特化采用 `complex<Element>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/tensor_ref_planar_complex.h#L55)

<a id="type-9483f9d8130f6f"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`**。

<a id="type-9483f9d8130f6f-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L84)

<a id="type-9483f9d8130f6f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L89)

<a id="type-79abb4c8933cdc"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`**。

<a id="type-79abb4c8933cdc-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L258)

<a id="type-79abb4c8933cdc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_access_iterator.h#L263)

<a id="type-fe1b2ea2ff2803"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`**。

<a id="type-fe1b2ea2ff2803-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L83)

<a id="type-fe1b2ea2ff2803-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L88)

<a id="type-de6cd6c54896d6"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`**。

<a id="type-de6cd6c54896d6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L236)

<a id="type-de6cd6c54896d6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_scale_bias_vector_iterator.h#L241)

<a id="type-97143d1c3d5956"></a> **`PredicatedTileAccessIterator`**。

<a id="type-97143d1c3d5956-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L697)

<a id="type-97143d1c3d5956-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L705)

<a id="type-97143d1c3d5956-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1384)

<a id="type-97143d1c3d5956-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1567)

<a id="type-97143d1c3d5956-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1754)

<a id="type-97143d1c3d5956-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L1945)

<a id="type-bf2ab3af857fb1"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-bf2ab3af857fb1-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L489)

<a id="type-bf2ab3af857fb1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L497)

<a id="type-7e9692124f7b96"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessType_>::CUTLASS_HOST_DEVICE PredicatedTileAccessIterator2dThreadTile`**。

<a id="type-7e9692124f7b96-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L89)

<a id="type-7e9692124f7b96-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L96)

<a id="type-7e9692124f7b96-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L98)

<a id="type-47c29d82017338"></a> **`PredicatedTileAccessIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_>`**。

<a id="type-47c29d82017338-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L668)

<a id="type-47c29d82017338-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_2dthreadtile.h#L676)

<a id="type-7606e5b3f5bfea"></a> **`PredicatedTileAccessIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessType_, Gather, PermuteLayout>`**。

<a id="type-7606e5b3f5bfea-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L887)

<a id="type-7606e5b3f5bfea-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator.h#L895)

<a id="type-af1568f347bffd"></a> **`PredicatedTileAccessIteratorTriangularMatrix`**。

<a id="type-af1568f347bffd-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L90)

<a id="type-af1568f347bffd-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L97)

<a id="type-af1568f347bffd-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L99)

<a id="type-af1568f347bffd-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L534)

<a id="type-af1568f347bffd-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_triangular_matrix.h#L721)

<a id="type-23134b7ddb03e0"></a> **`PredicatedTileIterator`**。

<a id="type-23134b7ddb03e0-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1520)

<a id="type-23134b7ddb03e0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1527)

<a id="type-23134b7ddb03e0-68c1c7"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1713)

<a id="type-4137a40169348a"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-4137a40169348a-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L412)

<a id="type-4137a40169348a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L420)

<a id="type-b9257389ed3192"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-b9257389ed3192-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L160)

<a id="type-b9257389ed3192-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L167)

<a id="type-b9257389ed3192-bd34c1"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator2dThreadTile<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L189)

<a id="type-545c711a2f5a2d"></a> **`PredicatedTileIterator2dThreadTile<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Transpose_>`**。

<a id="type-545c711a2f5a2d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L609)

<a id="type-545c711a2f5a2d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_2dthreadtile.h#L617)

<a id="type-46a09ef970d640"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRank2ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-46a09ef970d640-c61f59"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2ColumnMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1104)

<a id="type-46a09ef970d640-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1111)

<a id="type-6b7e21b4462385"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRank2RowMajor, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-6b7e21b4462385-80acfc"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRank2RowMajor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1312)

<a id="type-6b7e21b4462385-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L1319)

<a id="type-be891f5dc5378c"></a> **`PredicatedTileIterator<Shape_, Element_, layout::AffineRankN<2>, AdvanceRank, ThreadMap_, AccessSize, false>`**。

<a id="type-be891f5dc5378c-decd3e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L853)

<a id="type-be891f5dc5378c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L860)

<a id="type-be891f5dc5378c-95b4de"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L871)

<a id="type-f2994f98d35dfc"></a> **`PredicatedTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-f2994f98d35dfc-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L425)

<a id="type-f2994f98d35dfc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L432)

<a id="type-c8b405a96fd3c3"></a> **`PredicatedTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-c8b405a96fd3c3-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L166)

<a id="type-c8b405a96fd3c3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L173)

<a id="type-c8b405a96fd3c3-a69275"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIterator<Shape, Element, Layout, kAdvanceRank, ThreadMap, AccessType, Gather, PermuteLayout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L184)

<a id="type-378c73cadb9475"></a> **`PredicatedTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, AccessSize, Gather, PermuteLayout>`**。

<a id="type-378c73cadb9475-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L643)

<a id="type-378c73cadb9475-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator.h#L650)

<a id="type-4ade58f7c958af"></a> **`PredicatedTileIteratorTriangularMatrix`**。

<a id="type-4ade58f7c958af-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L167)

<a id="type-4ade58f7c958af-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L174)

<a id="type-4ade58f7c958af-6eda05"></a> 访问器类型与遍历方向 `TileAccessIterator` 在此特化采用 `PredicatedTileAccessIteratorTriangularMatrix<Shape, Element, Layout, kAdvanceRank, ThreadMap, kSideMode, kFillMode, kDiagType, AccessType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L185)

<a id="type-4ade58f7c958af-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L416)

<a id="type-4ade58f7c958af-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_iterator_triangular_matrix.h#L629)

<a id="type-8b5a912348b0df"></a> **`PredicatedVectorAccessIterator < Shape_, WarpShape_, Element_, layout::PitchLinear, ElementsPerAccess, EnableResidualAccess >::CUTLASS_HOST_DEVICE PredicatedVectorAccessIterator`**。

<a id="type-8b5a912348b0df-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L100)

<a id="type-8b5a912348b0df-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L105)

<a id="type-c5de11fd1f1c9e"></a> **`PredicatedVectorAccessIterator< Shape_, WarpShape_, Element_, layout::RowMajor, ElementsPerAccess, EnableResidualAccess >`**。

<a id="type-c5de11fd1f1c9e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L291)

<a id="type-c5de11fd1f1c9e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_vector_access_iterator.h#L296)

<a id="type-b400638a5b81db"></a> **`ReduceAdd`**。

<a id="type-b400638a5b81db-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/thread/reduction_operators.h#L68)

<a id="type-b400638a5b81db-571a55"></a> 每线程片段类型 `FragmentElement` 在此特化采用 `Array<Element, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/thread/reduction_operators.h#L69)

<a id="type-2687adb62d71cf"></a> **`ReductionFunctionalKeyHasher`**。

<a id="type-2687adb62d71cf-e2d283"></a> 运算类型 `ReductionOperationFunctionalMap` 在此特化采用 `std::unordered_map< ReductionFunctionalKey, library::Operation const *, ReductionFunctionalKeyHasher >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/operation_table.h#L858)

<a id="type-ab8f0f90140b07"></a> **`RegularScaleBiasVectorAccessIterator< Shape_, Element_, layout::RowMajor>`**。

<a id="type-ab8f0f90140b07-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L177)

<a id="type-ab8f0f90140b07-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L182)

<a id="type-269b6337851a55"></a> **`RegularScaleBiasVectorAccessIterator<Shape_, Element_, layout::PitchLinear>`**。

<a id="type-269b6337851a55-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L75)

<a id="type-269b6337851a55-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_scale_bias_vector_access_iterator.h#L80)

<a id="type-271a193124af6a"></a> **`RegularTileAccessIterator`**。

<a id="type-271a193124af6a-358df8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L77)

<a id="type-271a193124af6a-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L86)

<a id="type-271a193124af6a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L88)

<a id="type-271a193124af6a-74a79e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L254)

<a id="type-271a193124af6a-ba4e85"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L351)

<a id="type-271a193124af6a-71d89d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L447)

<a id="type-271a193124af6a-78145d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L646)

<a id="type-271a193124af6a-24406e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op.h#L742)

<a id="type-b06ad619aa7542"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-b06ad619aa7542-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L232)

<a id="type-b06ad619aa7542-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L239)

<a id="type-2028426ed95881"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-2028426ed95881-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L77)

<a id="type-2028426ed95881-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L83)

<a id="type-2028426ed95881-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L85)

<a id="type-1ac0520ddf809f"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-1ac0520ddf809f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L329)

<a id="type-1ac0520ddf809f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear.h#L336)

<a id="type-d3ed82e4c182a6"></a> **`RegularTileIterator`**。

<a id="type-d3ed82e4c182a6-358df8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L70)

<a id="type-d3ed82e4c182a6-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L79)

<a id="type-d3ed82e4c182a6-74a79e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L245)

<a id="type-d3ed82e4c182a6-ba4e85"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L366)

<a id="type-d3ed82e4c182a6-71d89d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L488)

<a id="type-d3ed82e4c182a6-78145d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L646)

<a id="type-d3ed82e4c182a6-24406e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Crosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L754)

<a id="type-d3ed82e4c182a6-33ba6c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandRowMajorInterleaved<sizeof_bits<Element_>::value, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L862)

<a id="type-d3ed82e4c182a6-74be9e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandColumnMajorInterleaved<sizeof_bits<Element_>::value, InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op.h#L1012)

<a id="type-8cc1646560d727"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::ColumnMajorInterleaved<4>, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-8cc1646560d727-b5b490"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L395)

<a id="type-8cc1646560d727-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L403)

<a id="type-8cc1646560d727-4fcf29"></a> 线程到元素的映射 `PitchLinearThreadMap` 在此特化采用 `PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kRow, Shape::kColumn>, ThreadMap::kThreads, ThreadMap::ThreadAccessShape::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L407)

<a id="type-653d7e0ccccce2"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-653d7e0ccccce2-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L81)

<a id="type-653d7e0ccccce2-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L88)

<a id="type-653d7e0ccccce2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L90)

<a id="type-c31a5aa4e852b8"></a> **`RegularTileIterator2dThreadTile<Shape_, Element_, layout::RowMajorInterleaved<4>, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-c31a5aa4e852b8-e89c43"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L273)

<a id="type-c31a5aa4e852b8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear_2dthreadtile.h#L281)

<a id="type-ac24781ddf54e0"></a> **`RegularTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-ac24781ddf54e0-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L428)

<a id="type-ac24781ddf54e0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L436)

<a id="type-876206546be972"></a> **`RegularTileIterator<Shape_, Element_, layout::ColumnMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-876206546be972-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L428)

<a id="type-876206546be972-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L436)

<a id="type-3fa278661f6277"></a> **`RegularTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-3fa278661f6277-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L72)

<a id="type-3fa278661f6277-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L79)

<a id="type-3fa278661f6277-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L81)

<a id="type-a829225d55c932"></a> **`RegularTileIterator<Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-a829225d55c932-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L72)

<a id="type-a829225d55c932-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L79)

<a id="type-a829225d55c932-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L81)

<a id="type-7d5a6a5324435f"></a> **`RegularTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-7d5a6a5324435f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L293)

<a id="type-7d5a6a5324435f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L301)

<a id="type-a28b788a587219"></a> **`RegularTileIterator<Shape_, Element_, layout::RowMajor, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-a28b788a587219-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L293)

<a id="type-a28b788a587219-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_pitch_linear.h#L301)

<a id="type-c32f4edf5ca840"></a> **`RowMajor`**。

<a id="type-c32f4edf5ca840-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L76)

<a id="type-4d341976aca36c"></a> **`RowMajorBlockLinear`**。

<a id="type-4d341976aca36c-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L1111)

<a id="type-37467290582b18"></a> **`RowMajorInterleaved`**。

<a id="type-37467290582b18-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/matrix.h#L263)

<a id="type-126276b9b91774"></a> **`RuntimeBlockwiseScaleConfig`**。

<a id="type-126276b9b91774-44cb19"></a> `ShapeSFA` 的形状在该实例绑定为 `Shape<Shape<int32_t, int32_t>, Shape<int32_t, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L186)

<a id="type-126276b9b91774-d2c577"></a> `ShapeSFB` 的形状在该实例绑定为 `Shape<Shape<int32_t, int32_t>, Shape<int32_t, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L187)

<a id="type-126276b9b91774-9ee8dd"></a> 坐标步长 `StrideSFA` 在此特化采用 `conditional_t<majorSFA == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L189)

<a id="type-126276b9b91774-3b7088"></a> 坐标步长 `StrideSFB` 在此特化采用 `conditional_t<majorSFB == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L193)

<a id="type-126276b9b91774-bcfe11"></a> `LayoutSFA` 的坐标映射在该实例绑定为 `Layout<ShapeSFA, StrideSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L197)

<a id="type-126276b9b91774-c3e324"></a> `LayoutSFB` 的坐标映射在该实例绑定为 `Layout<ShapeSFB, StrideSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L198)

<a id="type-126276b9b91774-b78ef0"></a> 缩放表示 `Sm100BlockwiseScaleConfig` 在此特化采用 `Sm1xxBlockwiseScaleConfig<SFVecSizeM, SFVecSizeN, SFVecSizeK, majorSFA, majorSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L283)

<a id="type-126276b9b91774-228188"></a> 缩放表示 `Sm120BlockwiseScaleConfig` 在此特化采用 `Sm1xxBlockwiseScaleConfig<SFVecSizeM, SFVecSizeN, SFVecSizeK, majorSFA, majorSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L286)

<a id="type-c4dbfbfb210f1a"></a> **`SharedMem`**。

<a id="type-c4dbfbfb210f1a-a901e3"></a> 同步对象 `Barrier` 在此特化采用 `CtaBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L375)

<a id="type-b1e61bda423fed"></a> **`Sm1xxBlockwiseScaleConfig`**。

<a id="type-b1e61bda423fed-7a1fab"></a> `ShapeSFA` 的形状在该实例绑定为 `Shape<Shape<Int<SFVecSizeM>, int32_t>, Shape<Int<SFVecSizeK>, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L54)

<a id="type-b1e61bda423fed-d3d21d"></a> `ShapeSFB` 的形状在该实例绑定为 `Shape<Shape<Int<SFVecSizeN>, int32_t>, Shape<Int<SFVecSizeK>, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L55)

<a id="type-b1e61bda423fed-9ee8dd"></a> 坐标步长 `StrideSFA` 在此特化采用 `conditional_t<majorSFA == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L57)

<a id="type-b1e61bda423fed-3b7088"></a> 坐标步长 `StrideSFB` 在此特化采用 `conditional_t<majorSFB == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L61)

<a id="type-b1e61bda423fed-bcfe11"></a> `LayoutSFA` 的坐标映射在该实例绑定为 `Layout<ShapeSFA, StrideSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L65)

<a id="type-b1e61bda423fed-c3e324"></a> `LayoutSFB` 的坐标映射在该实例绑定为 `Layout<ShapeSFB, StrideSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/blockwise_scale_layout.hpp#L66)

<a id="type-4180e242c00fab"></a> **`StrideToLayoutTagC`**。

<a id="type-4180e242c00fab-ff0efd"></a> 坐标到存储偏移的映射 `StrideToLayoutTagA_t` 在此特化采用 `typename StrideToLayoutTagA<S>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L288)

<a id="type-4180e242c00fab-366af1"></a> 坐标到存储偏移的映射 `StrideToLayoutTagB_t` 在此特化采用 `typename StrideToLayoutTagB<S>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L291)

<a id="type-4180e242c00fab-fa1a9a"></a> 坐标到存储偏移的映射 `StrideToLayoutTagC_t` 在此特化采用 `typename StrideToLayoutTagC<S>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L294)

<a id="type-7bd393cf387b1a"></a> **`StrideToLayoutTagC`**。

<a id="type-7bd393cf387b1a-ff0efd"></a> 坐标到存储偏移的映射 `StrideToLayoutTagA_t` 在此特化采用 `typename StrideToLayoutTagA<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L288)

<a id="type-7bd393cf387b1a-366af1"></a> 坐标到存储偏移的映射 `StrideToLayoutTagB_t` 在此特化采用 `typename StrideToLayoutTagB<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L291)

<a id="type-7bd393cf387b1a-fa1a9a"></a> 坐标到存储偏移的映射 `StrideToLayoutTagC_t` 在此特化采用 `typename StrideToLayoutTagC<S>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L294)

<a id="type-76b3d9c9b2a8c3"></a> **`SyncManager`**。

<a id="type-76b3d9c9b2a8c3-d56e8b"></a> 同步对象 `BarrierSync` 在此特化采用 `GenericBarrier<Synchronizer>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/barrier.h#L337)

<a id="type-985438dcf89e10"></a> **`TV_Tiler`**。

<a id="type-985438dcf89e10-9c7a4c"></a> 坐标到存储偏移的映射 `TiledLayout_TV` 在此特化采用 `Layout_TV_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/partitioner.hpp#L55)

<a id="type-8512ededd3df66"></a> **`TagToStrideC`**。

<a id="type-8512ededd3df66-752277"></a> 坐标步长 `TagToStrideA_t` 在此特化采用 `typename TagToStrideA<LayoutTag>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L185)

<a id="type-8512ededd3df66-7e51d1"></a> 坐标步长 `TagToStrideB_t` 在此特化采用 `typename TagToStrideB<LayoutTag>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L188)

<a id="type-8512ededd3df66-ea813d"></a> 坐标步长 `TagToStrideC_t` 在此特化采用 `typename TagToStrideC<LayoutTag>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/detail/layout.hpp#L191)

<a id="type-2d03a0ada0bfdf"></a> **`TagToStrideC`**。

<a id="type-2d03a0ada0bfdf-752277"></a> 坐标步长 `TagToStrideA_t` 在此特化采用 `typename TagToStrideA<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L185)

<a id="type-2d03a0ada0bfdf-7e51d1"></a> 坐标步长 `TagToStrideB_t` 在此特化采用 `typename TagToStrideB<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L188)

<a id="type-2d03a0ada0bfdf-ea813d"></a> 坐标步长 `TagToStrideC_t` 在此特化采用 `typename TagToStrideC<LayoutTag>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/layout.hpp#L191)

<a id="type-d330363d0da9a3"></a> **`TensorClearPartialFunc`**。

<a id="type-d330363d0da9a3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1242)

<a id="type-8026bc9a9f6239"></a> **`TensorClearPartialFunc`**。

<a id="type-8026bc9a9f6239-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_fill.h#L1360)

[返回PORTABLE primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
