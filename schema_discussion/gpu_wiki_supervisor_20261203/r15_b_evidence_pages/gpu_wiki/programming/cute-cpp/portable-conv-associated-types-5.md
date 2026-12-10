# PORTABLE conv · 构建器与关联类型（5）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-54c9a7ba9497f7"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, float, Round>`**。

<a id="type-54c9a7ba9497f7-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2706)

<a id="type-54c9a7ba9497f7-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2707)

<a id="type-7ead6ddd59b607"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, float, Round>`**。

<a id="type-7ead6ddd59b607-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2699)

<a id="type-7ead6ddd59b607-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2700)

<a id="type-3f5630b41fd085"></a> **`NumericArrayConverterPacked4Element<float_ue4m3_t, float, Round>`**。

<a id="type-3f5630b41fd085-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2194)

<a id="type-3f5630b41fd085-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2195)

<a id="type-9802110d8ccaf7"></a> **`NumericArrayConverterPacked4Element<float_ue4m3_t, float, Round>`**。

<a id="type-9802110d8ccaf7-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2201)

<a id="type-9802110d8ccaf7-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2202)

<a id="type-1d308480f59ed6"></a> **`NumericArrayConverterPacked4Element<float_ue4m3_t, float, Round>`**。

<a id="type-1d308480f59ed6-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2194)

<a id="type-1d308480f59ed6-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2195)

<a id="type-e09986621b4965"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-e09986621b4965-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2303)

<a id="type-e09986621b4965-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2304)

<a id="type-a4f4a5a4e95055"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-a4f4a5a4e95055-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2310)

<a id="type-a4f4a5a4e95055-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2311)

<a id="type-b9b9564c5a1b03"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-b9b9564c5a1b03-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2303)

<a id="type-b9b9564c5a1b03-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2304)

<a id="type-ea6474d1144b64"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_zero>`**。

<a id="type-ea6474d1144b64-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2347)

<a id="type-ea6474d1144b64-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2348)

<a id="type-e3775245f8e26c"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_zero>`**。

<a id="type-e3775245f8e26c-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2354)

<a id="type-e3775245f8e26c-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2355)

<a id="type-1a65d2c2f01790"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_zero>`**。

<a id="type-1a65d2c2f01790-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2347)

<a id="type-1a65d2c2f01790-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2348)

<a id="type-9de1ee3cbd88cf"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, Round>`**。

<a id="type-9de1ee3cbd88cf-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2393)

<a id="type-9de1ee3cbd88cf-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2394)

<a id="type-975e920cf9e11b"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, Round>`**。

<a id="type-975e920cf9e11b-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2400)

<a id="type-975e920cf9e11b-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2401)

<a id="type-fc944c83763112"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, Round>`**。

<a id="type-fc944c83763112-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2393)

<a id="type-fc944c83763112-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2394)

<a id="type-23c5558f2a96ae"></a> **`PackedNumericArrayConverter`**。

<a id="type-23c5558f2a96ae-5f0ea5"></a> 元素表示 `result_element` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3228)

<a id="type-23c5558f2a96ae-cda99a"></a> 元素表示 `source_element` 在此特化采用 `S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3229)

<a id="type-c3d6980aea77e0"></a> **`PackedNumericArrayConverter`**。

<a id="type-c3d6980aea77e0-5f0ea5"></a> 元素表示 `result_element` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3247)

<a id="type-c3d6980aea77e0-cda99a"></a> 元素表示 `source_element` 在此特化采用 `S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3248)

<a id="type-45ad5e376bf4cf"></a> **`PackedNumericArrayConverter`**。

<a id="type-45ad5e376bf4cf-5f0ea5"></a> 元素表示 `result_element` 在此特化采用 `T`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3228)

<a id="type-45ad5e376bf4cf-cda99a"></a> 元素表示 `source_element` 在此特化采用 `S`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3229)

<a id="type-aa6ebb0e873b97"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::PitchLinear>`**。

<a id="type-aa6ebb0e873b97-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L82)

<a id="type-aa6ebb0e873b97-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L87)

<a id="type-2cc071f9a41a32"></a> **`PredicatedScaleBiasVectorAccessIterator<ThreadblockShape_, Element_, layout::RowMajor>`**。

<a id="type-2cc071f9a41a32-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L313)

<a id="type-2cc071f9a41a32-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/predicated_scale_bias_vector_access_iterator.h#L318)

<a id="type-29e8cc0bd97b06"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::PitchLinear>::CUTLASS_HOST_DEVICE PredicatedScaleBiasVectorIterator`**。

<a id="type-29e8cc0bd97b06-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L81)

<a id="type-29e8cc0bd97b06-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L86)

<a id="type-1c69456d4c4a66"></a> **`PredicatedScaleBiasVectorIterator<WarpShape_, Element_, layout::RowMajor>`**。

<a id="type-1c69456d4c4a66-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L257)

<a id="type-1c69456d4c4a66-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/predicated_scale_bias_vector_iterator.h#L262)

<a id="type-6fe29449f42a70"></a> **`RegularTileAccessIteratorDirectConv`**。

<a id="type-6fe29449f42a70-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L397)

<a id="type-6fe29449f42a70-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L404)

<a id="type-6fe29449f42a70-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L501)

<a id="type-1742d8fbf03889"></a> **`RegularTileAccessIteratorDirectConv< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_, false, Alignment>::set_iteration_index`**。

<a id="type-1742d8fbf03889-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L88)

<a id="type-1742d8fbf03889-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L94)

<a id="type-1742d8fbf03889-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L96)

<a id="type-94042eb5b98824"></a> **`RegularTileAccessIteratorDirectConv< Shape_, Element_, layout::PitchLinear, AdvanceRank, ThreadMap_,true, Alignment>::set_iteration_index`**。

<a id="type-94042eb5b98824-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L241)

<a id="type-94042eb5b98824-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L247)

<a id="type-94042eb5b98824-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_pitch_linear_direct_conv.h#L249)

<a id="type-d6d1191bf084f8"></a> **`TestbedConv2d`**。

<a id="type-d6d1191bf084f8-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_testbed.h#L81)

<a id="type-d6d1191bf084f8-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_testbed.h#L87)

<a id="type-d6d1191bf084f8-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_testbed.h#L94)

<a id="type-fe94d6244d1ac4"></a> **`TestbedConv2d`**。

<a id="type-fe94d6244d1ac4-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed.h#L81)

<a id="type-fe94d6244d1ac4-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed.h#L87)

<a id="type-fe94d6244d1ac4-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_testbed.h#L94)

<a id="type-3755af34b5288e"></a> **`TestbedConv2dWithReduction`**。

<a id="type-3755af34b5288e-53343b"></a> 元素或操作数表示 `ElementT` 随 `EpilogueOutputOp` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_with_reduction_testbed.h#L78)

<a id="type-00f896fe1879f5"></a> **`TestbedConv2dWithReduction`**。

<a id="type-00f896fe1879f5-53343b"></a> 元素或操作数表示 `ElementT` 随 `EpilogueOutputOp` 的关联类型 `ElementTensor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_with_reduction_testbed.h#L78)

<a id="type-2da23e2a46ef24"></a> **`TestbedConv3d`**。

<a id="type-2da23e2a46ef24-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv3d_testbed.h#L81)

<a id="type-2da23e2a46ef24-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv3d_testbed.h#L87)

<a id="type-2da23e2a46ef24-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv3d_testbed.h#L94)

<a id="type-504b90e29c3718"></a> **`TestbedConv3d`**。

<a id="type-504b90e29c3718-d771f5"></a> 运算类型 `ReductionOp` 在此特化采用 `reduction::thread::ReduceAdd< ElementAccumulator, typename EpilogueOutputOp::ElementAccumulator, EpilogueOutputOp::kCount >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_testbed.h#L81)

<a id="type-504b90e29c3718-2dc563"></a> 最终 kernel 类型 `ReductionKernel` 在此特化采用 `reduction::kernel::ReduceSplitK< MatrixShape<4, 32 * EpilogueOutputOp::kCount>, EpilogueOutputOp, ReductionOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_testbed.h#L87)

<a id="type-504b90e29c3718-411676"></a> 坐标步长 `ReductionStrideIndex` 随 `ReductionDevice` 的关联类型 `StrideIndex` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_testbed.h#L94)

<a id="type-2a05894daaecc1"></a> **`VectorizedConverter::convert_helper`**。

<a id="type-2a05894daaecc1-de7758"></a> 元素或操作数表示 `ElementRes` 随 `ArrayConverter::result_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4308)

<a id="type-2a05894daaecc1-5b8158"></a> 元素或操作数表示 `ElementSrc` 随 `ArrayConverter::source_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4309)

<a id="type-00612577964e19"></a> **`VectorizedConverter::convert_helper`**。

<a id="type-00612577964e19-de7758"></a> 元素或操作数表示 `ElementRes` 随 `ArrayConverter::result_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4122)

<a id="type-00612577964e19-5b8158"></a> 元素或操作数表示 `ElementSrc` 随 `ArrayConverter::source_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4123)

<a id="type-dbc566649c6012"></a> **`VectorizedConverter::convert_helper`**。

<a id="type-dbc566649c6012-de7758"></a> 元素或操作数表示 `ElementRes` 随 `ArrayConverter::result_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4103)

<a id="type-dbc566649c6012-5b8158"></a> 元素或操作数表示 `ElementSrc` 随 `ArrayConverter::source_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4104)

<a id="type-ef285e6126458e"></a> **`WgradScaleBiasReluTransform`**。

<a id="type-ef285e6126458e-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/scale_bias_relu_transform.h#L139)

<a id="type-ef285e6126458e-9f7b0d"></a> 缩放表示 `ScaleBiasOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/warp/scale_bias_relu_transform.h#L140)

[返回PORTABLE conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
