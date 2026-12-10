# PORTABLE epilogue · 构建器与关联类型（4）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-0a941b8677aec0"></a> **`EpiloguePlanarComplex::operator()`**。

<a id="type-0a941b8677aec0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L96)

<a id="type-0a941b8677aec0-95d1dd"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `ArrayPlanarComplex< typename WarpMmaOperator::FragmentC::Element, WarpMmaOperator::FragmentC::kElements >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L100)

<a id="type-0a941b8677aec0-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L118)

<a id="type-0a941b8677aec0-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L128)

<a id="type-0a941b8677aec0-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L134)

<a id="type-f3cc6250f93e96"></a> **`EpiloguePlanarComplex::operator()`**。

<a id="type-f3cc6250f93e96-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L96)

<a id="type-f3cc6250f93e96-95d1dd"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `ArrayPlanarComplex< typename WarpMmaOperator::FragmentC::Element, WarpMmaOperator::FragmentC::kElements >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L100)

<a id="type-f3cc6250f93e96-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L118)

<a id="type-f3cc6250f93e96-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L128)

<a id="type-f3cc6250f93e96-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L134)

<a id="type-cd773fd6fd9511"></a> **`EpiloguePlanarComplex::operator()`**。

<a id="type-cd773fd6fd9511-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L96)

<a id="type-cd773fd6fd9511-95d1dd"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `ArrayPlanarComplex< typename WarpMmaOperator::FragmentC::Element, WarpMmaOperator::FragmentC::kElements >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L100)

<a id="type-cd773fd6fd9511-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L118)

<a id="type-cd773fd6fd9511-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L128)

<a id="type-cd773fd6fd9511-a2e010"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, kPartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_planar_complex.h#L134)

<a id="type-2f67b7f77bf4f7"></a> **`EpiloguePlanarComplexTestbed`**。

<a id="type-2f67b7f77bf4f7-e1944e"></a> 元素或操作数表示 `ComplexElementOutput` 在此特化采用 `complex<ElementOutput>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed_planar_complex.h#L179)

<a id="type-2f67b7f77bf4f7-3fed0f"></a> 元素或操作数表示 `ComplexElementAccumulator` 在此特化采用 `complex<ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed_planar_complex.h#L180)

<a id="type-2f67b7f77bf4f7-ae3dc6"></a> 元素或操作数表示 `ComplexElementCompute` 在此特化采用 `complex<ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/testbed_planar_complex.h#L181)

<a id="type-485c37b257e8bd"></a> **`EpiloguePlanarComplexTestbed`**。

<a id="type-485c37b257e8bd-e1944e"></a> 元素或操作数表示 `ComplexElementOutput` 在此特化采用 `complex<ElementOutput>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed_planar_complex.h#L179)

<a id="type-485c37b257e8bd-3fed0f"></a> 元素或操作数表示 `ComplexElementAccumulator` 在此特化采用 `complex<ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed_planar_complex.h#L180)

<a id="type-485c37b257e8bd-ae3dc6"></a> 元素或操作数表示 `ComplexElementCompute` 在此特化采用 `complex<ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/testbed_planar_complex.h#L181)

<a id="type-7f0a5ea67482e5"></a> **`EpilogueSmemAccumulator`**。

<a id="type-7f0a5ea67482e5-de4324"></a> 每线程片段类型 `FragmentAccumulator` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L86)

<a id="type-7f0a5ea67482e5-64e180"></a> 每线程片段类型 `FragmentScaleBias` 随 `ScaleBiasIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L92)

<a id="type-e0dc9903af05b0"></a> **`EpilogueSmemAccumulator`**。

<a id="type-e0dc9903af05b0-de4324"></a> 每线程片段类型 `FragmentAccumulator` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L80)

<a id="type-e0dc9903af05b0-64e180"></a> 每线程片段类型 `FragmentScaleBias` 随 `ScaleBiasIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L86)

<a id="type-f843d7d85696d5"></a> **`EpilogueSmemAccumulator`**。

<a id="type-f843d7d85696d5-de4324"></a> 每线程片段类型 `FragmentAccumulator` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L80)

<a id="type-f843d7d85696d5-64e180"></a> 每线程片段类型 `FragmentScaleBias` 随 `ScaleBiasIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L86)

<a id="type-e54fcc2a98635a"></a> **`EpilogueSmemAccumulator`**。

<a id="type-e54fcc2a98635a-de4324"></a> 每线程片段类型 `FragmentAccumulator` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L82)

<a id="type-e54fcc2a98635a-64e180"></a> 每线程片段类型 `FragmentScaleBias` 随 `ScaleBiasIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L88)

<a id="type-e3929a34cf9044"></a> **`EpilogueSmemAccumulator::operator()`**。

<a id="type-e3929a34cf9044-e0c182"></a> 单次访问类型 `AccumulatorAccessType` 随 `OutputOp` 的关联类型 `FragmentAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L136)

<a id="type-e3929a34cf9044-674996"></a> 单次访问类型 `ScaleBiasAccessType` 随 `OutputOp` 的关联类型 `FragmentScaleBias` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L137)

<a id="type-5b0b9c10fd0d26"></a> **`EpilogueSmemAccumulator::operator()`**。

<a id="type-5b0b9c10fd0d26-e0c182"></a> 单次访问类型 `AccumulatorAccessType` 随 `OutputOp` 的关联类型 `FragmentAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L130)

<a id="type-5b0b9c10fd0d26-674996"></a> 单次访问类型 `ScaleBiasAccessType` 随 `OutputOp` 的关联类型 `FragmentScaleBias` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L131)

<a id="type-036099696d5874"></a> **`EpilogueSmemAccumulator::operator()`**。

<a id="type-036099696d5874-e0c182"></a> 单次访问类型 `AccumulatorAccessType` 随 `OutputOp` 的关联类型 `FragmentAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L130)

<a id="type-036099696d5874-674996"></a> 单次访问类型 `ScaleBiasAccessType` 随 `OutputOp` 的关联类型 `FragmentScaleBias` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L131)

<a id="type-d77ebcbdf98d3e"></a> **`EpilogueSmemAccumulator::operator()`**。

<a id="type-d77ebcbdf98d3e-e0c182"></a> 单次访问类型 `AccumulatorAccessType` 随 `OutputOp` 的关联类型 `FragmentAccumulator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L132)

<a id="type-d77ebcbdf98d3e-674996"></a> 单次访问类型 `ScaleBiasAccessType` 随 `OutputOp` 的关联类型 `FragmentScaleBias` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_smem_accumulator.h#L133)

<a id="type-4c076c3c3a49e6"></a> **`EpilogueStreamkWithBroadcast`**。

<a id="type-4c076c3c3a49e6-0dd336"></a> 每线程片段类型 `AccumulatorFragment` 随 `Base::AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_streamk_with_broadcast.h#L242)

<a id="type-ff23ce577ec74f"></a> **`EpilogueStreamkWithBroadcast`**。

<a id="type-ff23ce577ec74f-0dd336"></a> 每线程片段类型 `AccumulatorFragment` 随 `Base::AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_streamk_with_broadcast.h#L242)

<a id="type-28eac33ea4e1b2"></a> **`EpilogueStreamkWithBroadcast`**。

<a id="type-28eac33ea4e1b2-0dd336"></a> 每线程片段类型 `AccumulatorFragment` 随 `Base::AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_streamk_with_broadcast.h#L242)

<a id="type-8249c361720821"></a> **`EpilogueStreamkWithBroadcast`**。

<a id="type-8249c361720821-0dd336"></a> 每线程片段类型 `AccumulatorFragment` 随 `Base::AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_streamk_with_broadcast.h#L242)

<a id="type-226020da070f85"></a> **`EpilogueTensorBroadcast`**。

<a id="type-226020da070f85-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L87)

<a id="type-226020da070f85-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L99)

<a id="type-226020da070f85-171bf9"></a> 坐标步长 `BiasStride` 在此特化采用 `typename conditional_t<PerColumnBias, Stride<_0, _1, _0>, Stride<_1, _0, _0>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L106)

<a id="type-97435480b42726"></a> **`EpilogueTensorBroadcast`**。

<a id="type-97435480b42726-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L88)

<a id="type-97435480b42726-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L100)

<a id="type-97435480b42726-171bf9"></a> 坐标步长 `BiasStride` 在此特化采用 `typename conditional_t<PerColumnBias, Stride<_0, _1, _0>, Stride<_1, _0, _0>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L107)

<a id="type-51fd1edaa8c0c1"></a> **`EpilogueTensorBroadcast`**。

<a id="type-51fd1edaa8c0c1-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L88)

<a id="type-51fd1edaa8c0c1-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L100)

<a id="type-51fd1edaa8c0c1-171bf9"></a> 坐标步长 `BiasStride` 在此特化采用 `typename conditional_t<PerColumnBias, Stride<_0, _1, _0>, Stride<_1, _0, _0>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/epilogue_tensor_broadcast.hpp#L107)

<a id="type-29220aeb3c9565"></a> **`EpilogueVisitorSoftmax`**。

<a id="type-29220aeb3c9565-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L78)

<a id="type-29220aeb3c9565-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L85)

<a id="type-29220aeb3c9565-bf4f5d"></a> 张量引用将元素 `ElementOutput` 与实际布局 `LayoutOutput` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L88)

<a id="type-5803b0f59ad850"></a> **`EpilogueVisitorSoftmax`**。

<a id="type-5803b0f59ad850-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L78)

<a id="type-5803b0f59ad850-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L85)

<a id="type-5803b0f59ad850-bf4f5d"></a> 张量引用将元素 `ElementOutput` 与实际布局 `LayoutOutput` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L88)

<a id="type-542bfa50ab962b"></a> **`EpilogueVisitorSoftmax`**。

<a id="type-542bfa50ab962b-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L78)

<a id="type-542bfa50ab962b-c3c707"></a> 每线程片段类型 `AccumulatorFragment` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L85)

<a id="type-542bfa50ab962b-bf4f5d"></a> 张量引用将元素 `ElementOutput` 与实际布局 `LayoutOutput` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_visitor_with_softmax.h#L88)

<a id="type-49e3cb30c9c6ee"></a> **`EpilogueWithAbsMax`**。

<a id="type-49e3cb30c9c6ee-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L254)

<a id="type-49e3cb30c9c6ee-c14cef"></a> 缩放表示 `OutputScaler` 在此特化采用 `detail::ScalingAndAmaxHelper<OutputTileIterator, FragmentCompute, OutputOp::kIsScalingAndAmaxOutputNeeded>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L273)

<a id="type-49e3cb30c9c6ee-6b7a3c"></a> 缩放表示 `AuxOutputScaler` 在此特化采用 `detail::ScalingAndAmaxHelper<AuxOutputTileIterator, FragmentCompute, OutputOp::kIsScalingAndAmaxAuxOutputNeeded>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L277)

<a id="type-49e3cb30c9c6ee-5c5ddf"></a> 每线程片段类型 `BroadcastFragment` 在此特化采用 `Array< ElementCompute, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L285)

<a id="type-49e3cb30c9c6ee-183290"></a> 元素或操作数表示 `ElementAuxOutput` 随 `AuxOutputTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L293)

<a id="type-49e3cb30c9c6ee-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L302)

<a id="type-49e3cb30c9c6ee-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L312)

<a id="type-01b3a581c4ccf3"></a> **`EpilogueWithAbsMax`**。

<a id="type-01b3a581c4ccf3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L255)

<a id="type-01b3a581c4ccf3-c14cef"></a> 缩放表示 `OutputScaler` 在此特化采用 `detail::ScalingAndAmaxHelper<OutputTileIterator, FragmentCompute, OutputOp::kIsScalingAndAmaxOutputNeeded>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L274)

<a id="type-01b3a581c4ccf3-6b7a3c"></a> 缩放表示 `AuxOutputScaler` 在此特化采用 `detail::ScalingAndAmaxHelper<AuxOutputTileIterator, FragmentCompute, OutputOp::kIsScalingAndAmaxAuxOutputNeeded>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L278)

<a id="type-01b3a581c4ccf3-5c5ddf"></a> 每线程片段类型 `BroadcastFragment` 在此特化采用 `Array< ElementCompute, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L286)

<a id="type-01b3a581c4ccf3-183290"></a> 元素或操作数表示 `ElementAuxOutput` 随 `AuxOutputTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L294)

<a id="type-01b3a581c4ccf3-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L303)

<a id="type-01b3a581c4ccf3-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L313)

<a id="type-45138cf978f1f2"></a> **`EpilogueWithAbsMax`**。

<a id="type-45138cf978f1f2-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L254)

<a id="type-45138cf978f1f2-c14cef"></a> 缩放表示 `OutputScaler` 在此特化采用 `detail::ScalingAndAmaxHelper<OutputTileIterator, FragmentCompute, OutputOp::kIsScalingAndAmaxOutputNeeded>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L273)

<a id="type-45138cf978f1f2-6b7a3c"></a> 缩放表示 `AuxOutputScaler` 在此特化采用 `detail::ScalingAndAmaxHelper<AuxOutputTileIterator, FragmentCompute, OutputOp::kIsScalingAndAmaxAuxOutputNeeded>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L277)

<a id="type-45138cf978f1f2-5c5ddf"></a> 每线程片段类型 `BroadcastFragment` 在此特化采用 `Array< ElementCompute, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L285)

<a id="type-45138cf978f1f2-183290"></a> 元素或操作数表示 `ElementAuxOutput` 随 `AuxOutputTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L293)

<a id="type-45138cf978f1f2-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L302)

<a id="type-45138cf978f1f2-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L312)

<a id="type-91a13b99dc9e58"></a> **`EpilogueWithAbsMax::apply_output_operator_`**。

<a id="type-91a13b99dc9e58-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L851)

<a id="type-81469915881f28"></a> **`EpilogueWithAbsMax::apply_output_operator_`**。

<a id="type-81469915881f28-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L852)

<a id="type-026a6dd0442986"></a> **`EpilogueWithAbsMax::apply_output_operator_`**。

<a id="type-026a6dd0442986-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L851)

<a id="type-4427c80201c9a9"></a> **`EpilogueWithAbsMax::apply_output_operator_source_not_needed_`**。

<a id="type-4427c80201c9a9-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L890)

<a id="type-4b3ff91d091e8e"></a> **`EpilogueWithAbsMax::apply_output_operator_source_not_needed_`**。

<a id="type-4b3ff91d091e8e-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L891)

<a id="type-0a97d924fe75de"></a> **`EpilogueWithAbsMax::apply_output_operator_source_not_needed_`**。

<a id="type-0a97d924fe75de-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_absmax.h#L890)

<a id="type-1f160c1685eca9"></a> **`EpilogueWithBroadcast`**。

<a id="type-1f160c1685eca9-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L253)

<a id="type-1f160c1685eca9-5c5ddf"></a> 每线程片段类型 `BroadcastFragment` 在此特化采用 `Array< ElementCompute, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L272)

<a id="type-1f160c1685eca9-5b7e84"></a> 元素或操作数表示 `ElementTensor` 随 `TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L280)

<a id="type-1f160c1685eca9-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L289)

<a id="type-1f160c1685eca9-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L299)

<a id="type-1f160c1685eca9-7798d4"></a> 单次访问类型 `TensorAccessType` 在此特化采用 `Array<ElementTensor, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L305)

<a id="type-5a50ac2d0b960d"></a> **`EpilogueWithBroadcast`**。

<a id="type-5a50ac2d0b960d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L253)

<a id="type-5a50ac2d0b960d-5c5ddf"></a> 每线程片段类型 `BroadcastFragment` 在此特化采用 `Array< ElementCompute, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L272)

<a id="type-5a50ac2d0b960d-5b7e84"></a> 元素或操作数表示 `ElementTensor` 随 `TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L280)

<a id="type-5a50ac2d0b960d-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L289)

<a id="type-5a50ac2d0b960d-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L299)

<a id="type-5a50ac2d0b960d-7798d4"></a> 单次访问类型 `TensorAccessType` 在此特化采用 `Array<ElementTensor, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L305)

<a id="type-3e2830249c1d0d"></a> **`EpilogueWithBroadcast`**。

<a id="type-3e2830249c1d0d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L252)

<a id="type-3e2830249c1d0d-5c5ddf"></a> 每线程片段类型 `BroadcastFragment` 在此特化采用 `Array< ElementCompute, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L271)

<a id="type-3e2830249c1d0d-5b7e84"></a> 元素或操作数表示 `ElementTensor` 随 `TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L279)

<a id="type-3e2830249c1d0d-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L288)

<a id="type-3e2830249c1d0d-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L298)

<a id="type-3e2830249c1d0d-7798d4"></a> 单次访问类型 `TensorAccessType` 在此特化采用 `Array<ElementTensor, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L304)

<a id="type-2125fec306e5b8"></a> **`EpilogueWithBroadcast`**。

<a id="type-2125fec306e5b8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L252)

<a id="type-2125fec306e5b8-5c5ddf"></a> 每线程片段类型 `BroadcastFragment` 在此特化采用 `Array< ElementCompute, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L271)

<a id="type-2125fec306e5b8-5b7e84"></a> 元素或操作数表示 `ElementTensor` 随 `TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L279)

<a id="type-2125fec306e5b8-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L288)

<a id="type-2125fec306e5b8-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L298)

<a id="type-2125fec306e5b8-7798d4"></a> 单次访问类型 `TensorAccessType` 在此特化采用 `Array<ElementTensor, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L304)

<a id="type-12ef1bca4ed955"></a> **`EpilogueWithBroadcastOpBase`**。

<a id="type-12ef1bca4ed955-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L100)

<a id="type-c9f006a9937746"></a> **`EpilogueWithBroadcastOpBase`**。

<a id="type-c9f006a9937746-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L100)

<a id="type-5514e481c8bd05"></a> **`EpilogueWithBroadcastOpBase`**。

<a id="type-5514e481c8bd05-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L99)

<a id="type-c6a5f3a77e67f4"></a> **`EpilogueWithBroadcastOpBase`**。

<a id="type-c6a5f3a77e67f4-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L99)

<a id="type-01fa8ea9e8a133"></a> **`EpilogueWithReduction`**。

<a id="type-01fa8ea9e8a133-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L124)

<a id="type-01fa8ea9e8a133-57c4ba"></a> 每线程片段类型 `ReductionFragment` 在此特化采用 `Array< ElementAccumulator, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L145)

<a id="type-01fa8ea9e8a133-5b7e84"></a> 元素或操作数表示 `ElementTensor` 随 `TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L153)

<a id="type-01fa8ea9e8a133-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L162)

<a id="type-01fa8ea9e8a133-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L172)

<a id="type-01fa8ea9e8a133-7798d4"></a> 单次访问类型 `TensorAccessType` 在此特化采用 `Array<ElementTensor, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L178)

<a id="type-2cee46690535a3"></a> **`EpilogueWithReduction`**。

<a id="type-2cee46690535a3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L120)

<a id="type-2cee46690535a3-57c4ba"></a> 每线程片段类型 `ReductionFragment` 在此特化采用 `Array< ElementAccumulator, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L141)

<a id="type-2cee46690535a3-5b7e84"></a> 元素或操作数表示 `ElementTensor` 随 `TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L149)

<a id="type-2cee46690535a3-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L158)

<a id="type-2cee46690535a3-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L168)

<a id="type-2cee46690535a3-7798d4"></a> 单次访问类型 `TensorAccessType` 在此特化采用 `Array<ElementTensor, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L174)

<a id="type-b0b57094aed7dd"></a> **`EpilogueWithReduction`**。

<a id="type-b0b57094aed7dd-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L120)

<a id="type-b0b57094aed7dd-57c4ba"></a> 每线程片段类型 `ReductionFragment` 在此特化采用 `Array< ElementAccumulator, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L141)

<a id="type-b0b57094aed7dd-5b7e84"></a> 元素或操作数表示 `ElementTensor` 随 `TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L149)

<a id="type-b0b57094aed7dd-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L158)

<a id="type-b0b57094aed7dd-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L168)

<a id="type-b0b57094aed7dd-7798d4"></a> 单次访问类型 `TensorAccessType` 在此特化采用 `Array<ElementTensor, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L174)

<a id="type-d48451ba353322"></a> **`EpilogueWithReduction`**。

<a id="type-d48451ba353322-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L120)

<a id="type-d48451ba353322-57c4ba"></a> 每线程片段类型 `ReductionFragment` 在此特化采用 `Array< ElementAccumulator, ThreadMap::Iterations::kColumn * ThreadMap::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L141)

<a id="type-d48451ba353322-5b7e84"></a> 元素或操作数表示 `ElementTensor` 随 `TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L149)

<a id="type-d48451ba353322-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L158)

<a id="type-d48451ba353322-eaf2d8"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<typename WarpTileIterator::Element, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L168)

<a id="type-d48451ba353322-7798d4"></a> 单次访问类型 `TensorAccessType` 在此特化采用 `Array<ElementTensor, OutputTileIterator::kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_reduction.h#L174)

<a id="type-d01ff173984930"></a> **`EpilogueWithReductionTestbed`**。

<a id="type-d01ff173984930-1e31b2"></a> 元素或操作数表示 `ElementTensor` 随 `Epilogue::TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L172)

<a id="type-e38ee3c85a73e8"></a> **`EpilogueWithReductionTestbed`**。

<a id="type-e38ee3c85a73e8-1e31b2"></a> 元素或操作数表示 `ElementTensor` 随 `Epilogue::TensorTileIterator` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_testbed.h#L172)

<a id="type-502a6bb7889e81"></a> **`EpilogueWithVisitor`**。

<a id="type-502a6bb7889e81-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L199)

<a id="type-502a6bb7889e81-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L212)

<a id="type-502a6bb7889e81-49f733"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L215)

<a id="type-cc923e7311903c"></a> **`EpilogueWithVisitor`**。

<a id="type-cc923e7311903c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L199)

<a id="type-cc923e7311903c-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L212)

<a id="type-cc923e7311903c-49f733"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L215)

<a id="type-4bfc5facfaa862"></a> **`EpilogueWithVisitor`**。

<a id="type-4bfc5facfaa862-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L199)

<a id="type-4bfc5facfaa862-93604f"></a> 张量引用将元素 `int` 与实际布局 `layout::PackedVectorLayout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L212)

<a id="type-4bfc5facfaa862-49f733"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor.h#L215)

<a id="type-2e130a7b7603b1"></a> **`EpilogueWithVisitorCallbacks`**。

<a id="type-2e130a7b7603b1-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L129)

<a id="type-2e130a7b7603b1-49f733"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L135)

<a id="type-db58f968e57242"></a> **`EpilogueWithVisitorCallbacks`**。

<a id="type-db58f968e57242-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L129)

<a id="type-db58f968e57242-49f733"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L135)

<a id="type-c4e6d54843c063"></a> **`EpilogueWithVisitorCallbacks`**。

<a id="type-c4e6d54843c063-225631"></a> 每线程片段类型 `AccumulatorFragment` 随 `AccumulatorFragmentIterator` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L129)

<a id="type-c4e6d54843c063-49f733"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array< typename WarpTileIterator::Element, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_visitor_callbacks.h#L135)

<a id="type-734fcf140fe187"></a> **`FastLinearCombinationClamp`**。

<a id="type-734fcf140fe187-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_clamp.h#L507)

<a id="type-d7957648befc9c"></a> **`FastLinearCombinationClamp`**。

<a id="type-d7957648befc9c-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_clamp.h#L507)

<a id="type-bdf11b9b9b45b5"></a> **`FastLinearCombinationClamp`**。

<a id="type-bdf11b9b9b45b5-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_clamp.h#L518)

<a id="type-e891c2c6b27cf4"></a> **`Fp4GemmSm100`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e891c2c6b27cf4-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L65)

<a id="type-e891c2c6b27cf4-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L70)

<a id="type-e891c2c6b27cf4-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L76)

<a id="type-e891c2c6b27cf4-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L77)

<a id="type-e891c2c6b27cf4-a6e4f7"></a> tile 几何 `PerSmTileShape_MNK` 在此特化采用 `typename KernelTraits<T>::PerSmTileShape_MNK`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L88)

<a id="type-e891c2c6b27cf4-d7f086"></a> GEMM kernel 在此以问题形状 `Shape<int, int, int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L107)

<a id="type-7f93fb6368c33a"></a> **`FragmentIteratorComplexTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-7f93fb6368c33a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L86)

<a id="type-7f93fb6368c33a-8e589d"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, 2 * kImaginaryIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L102)

<a id="type-7f93fb6368c33a-47f13b"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `Array<complex<OperatorElementC>, kImaginaryIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L105)

<a id="type-0790ac4843d1e3"></a> **`FragmentIteratorComplexTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-0790ac4843d1e3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L86)

<a id="type-0790ac4843d1e3-8e589d"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, 2 * kImaginaryIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L102)

<a id="type-0790ac4843d1e3-47f13b"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `Array<complex<OperatorElementC>, kImaginaryIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L105)

<a id="type-eb0eac040231d0"></a> **`FragmentIteratorComplexTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-eb0eac040231d0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L86)

<a id="type-eb0eac040231d0-8e589d"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, 2 * kImaginaryIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L102)

<a id="type-eb0eac040231d0-47f13b"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `Array<complex<OperatorElementC>, kImaginaryIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_complex_tensor_op.h#L105)

<a id="type-06a1d89b34f1b0"></a> **`FragmentIteratorGaussianComplexTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-06a1d89b34f1b0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L86)

<a id="type-06a1d89b34f1b0-b2bc02"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, kElementsAccumulatorPerPart * 3>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L109)

<a id="type-06a1d89b34f1b0-8b7da9"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `Array<complex<OperatorElementC>, kElementsAccumulatorPerPart>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L112)

<a id="type-071aff946c85c8"></a> **`FragmentIteratorGaussianComplexTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-071aff946c85c8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L86)

<a id="type-071aff946c85c8-b2bc02"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, kElementsAccumulatorPerPart * 3>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L109)

<a id="type-071aff946c85c8-8b7da9"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `Array<complex<OperatorElementC>, kElementsAccumulatorPerPart>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L112)

<a id="type-43aa944545bc8f"></a> **`FragmentIteratorGaussianComplexTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-43aa944545bc8f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L86)

<a id="type-43aa944545bc8f-b2bc02"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, kElementsAccumulatorPerPart * 3>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L109)

<a id="type-43aa944545bc8f-8b7da9"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `Array<complex<OperatorElementC>, kElementsAccumulatorPerPart>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_gaussian_complex_tensor_op.h#L112)

<a id="type-58a206bbfbbcf6"></a> **`FragmentIteratorSimt<WarpShape_, Operator_, layout::RowMajor, MmaSimtPolicy_>`**。

<a id="type-58a206bbfbbcf6-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L81)

<a id="type-58a206bbfbbcf6-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L92)

<a id="type-58a206bbfbbcf6-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L96)

<a id="type-e1ca17697e67f1"></a> **`FragmentIteratorSimt<WarpShape_, Operator_, layout::RowMajor, MmaSimtPolicy_>`**。

<a id="type-e1ca17697e67f1-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L81)

<a id="type-e1ca17697e67f1-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L92)

<a id="type-e1ca17697e67f1-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L96)

<a id="type-03b74517abaa4f"></a> **`FragmentIteratorSimt<WarpShape_, Operator_, layout::RowMajor, MmaSimtPolicy_>`**。

<a id="type-03b74517abaa4f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L81)

<a id="type-03b74517abaa4f-dad643"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< typename Operator::ElementC, Policy::kAccumulatorElementCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L92)

<a id="type-03b74517abaa4f-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_simt.h#L96)

<a id="type-300f65fd0f7d59"></a> **`FragmentIteratorTensorOp`**。

<a id="type-300f65fd0f7d59-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L187)

<a id="type-300f65fd0f7d59-bce299"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L197)

<a id="type-2ed8af91ae8053"></a> **`FragmentIteratorTensorOp`**。

<a id="type-2ed8af91ae8053-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L288)

<a id="type-2ed8af91ae8053-bce299"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L298)

<a id="type-a460c21eb222c2"></a> **`FragmentIteratorTensorOp`**。

<a id="type-a460c21eb222c2-432cad"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L288)

<a id="type-a460c21eb222c2-bce299"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array<OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L298)

<a id="type-80f2d55faf0b75"></a> **`FragmentIteratorTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::ColumnMajor>`**。

<a id="type-80f2d55faf0b75-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L182)

<a id="type-80f2d55faf0b75-88f103"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L192)

<a id="type-80f2d55faf0b75-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L196)

<a id="type-27f5d17dec8123"></a> **`FragmentIteratorTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::ColumnMajor>`**。

<a id="type-27f5d17dec8123-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L182)

<a id="type-27f5d17dec8123-88f103"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L192)

<a id="type-27f5d17dec8123-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L196)

<a id="type-8b36b8e546e4c4"></a> **`FragmentIteratorTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-8b36b8e546e4c4-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L85)

<a id="type-8b36b8e546e4c4-88f103"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L95)

<a id="type-8b36b8e546e4c4-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L99)

<a id="type-095211ad65674d"></a> **`FragmentIteratorTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-095211ad65674d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L85)

<a id="type-095211ad65674d-88f103"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L95)

<a id="type-095211ad65674d-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L99)

<a id="type-5e4285639baa89"></a> **`FragmentIteratorTensorOp<WarpShape_, OperatorShape_, OperatorElementC_, OperatorFragmentC_, layout::RowMajor>`**。

<a id="type-5e4285639baa89-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L85)

<a id="type-5e4285639baa89-88f103"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< OperatorElementC, OperatorFragmentC::kElements * Policy::OperatorCount::kRow * Policy::OperatorCount::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L95)

<a id="type-5e4285639baa89-9c3805"></a> 累加器表示 `OutputAccumulatorTile` 在此特化采用 `AccumulatorTile`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_tensor_op.h#L99)

<a id="type-ed622d6f486512"></a> **`FragmentIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>`**。

<a id="type-ed622d6f486512-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L174)

<a id="type-ed622d6f486512-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L176)

<a id="type-7e3b4c4e6ca5da"></a> **`FragmentIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>`**。

<a id="type-7e3b4c4e6ca5da-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L174)

<a id="type-7e3b4c4e6ca5da-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/fragment_iterator_volta_tensor_op.h#L176)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
