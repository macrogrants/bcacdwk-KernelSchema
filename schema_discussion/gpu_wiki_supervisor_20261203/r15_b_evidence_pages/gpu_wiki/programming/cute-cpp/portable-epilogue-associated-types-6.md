# PORTABLE epilogue · 构建器与关联类型（6）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-7c427797f499ac"></a> **`LinearCombinationDGelu`**。

<a id="type-7c427797f499ac-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L84)

<a id="type-7c427797f499ac-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L86)

<a id="type-f41163ffc1cfa3"></a> **`LinearCombinationDGelu`**。

<a id="type-f41163ffc1cfa3-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L84)

<a id="type-f41163ffc1cfa3-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_dgelu.h#L86)

<a id="type-1bc680a2701cde"></a> **`LinearCombinationDRelu`**。

<a id="type-1bc680a2701cde-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_drelu.h#L79)

<a id="type-1bc680a2701cde-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_drelu.h#L81)

<a id="type-f0361e95c934af"></a> **`LinearCombinationDRelu`**。

<a id="type-f0361e95c934af-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_drelu.h#L79)

<a id="type-f0361e95c934af-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_drelu.h#L81)

<a id="type-cbdcd4dc974a35"></a> **`LinearCombinationDRelu`**。

<a id="type-cbdcd4dc974a35-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_drelu.h#L79)

<a id="type-cbdcd4dc974a35-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_drelu.h#L81)

<a id="type-4e06dca2bbddd3"></a> **`LinearCombinationDReluConditionalBits`**。

<a id="type-4e06dca2bbddd3-4493b0"></a> 元素或操作数表示 `ElementTensor` 在此特化采用 `uint1b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_drelu.h#L261)

<a id="type-4e06dca2bbddd3-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_drelu.h#L268)

<a id="type-4e06dca2bbddd3-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_drelu.h#L270)

<a id="type-e94193d68458ec"></a> **`LinearCombinationDReluConditionalBits`**。

<a id="type-e94193d68458ec-4493b0"></a> 元素或操作数表示 `ElementTensor` 在此特化采用 `uint1b_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_drelu.h#L261)

<a id="type-e94193d68458ec-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_drelu.h#L268)

<a id="type-e94193d68458ec-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_drelu.h#L270)

<a id="type-e55ca02b205aad"></a> **`LinearCombinationDReluConditionalBits`**。

<a id="type-e55ca02b205aad-4493b0"></a> 元素或操作数表示 `ElementTensor` 在此特化采用 `uint1b_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_drelu.h#L261)

<a id="type-e55ca02b205aad-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_drelu.h#L268)

<a id="type-e55ca02b205aad-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_drelu.h#L270)

<a id="type-29bfab376406f1"></a> **`LinearCombinationGenericParams::LinearCombinationGeneric`**。

<a id="type-29bfab376406f1-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_generic.h#L125)

<a id="type-902e20195a2a8e"></a> **`LinearCombinationGenericParams::LinearCombinationGeneric`**。

<a id="type-902e20195a2a8e-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_generic.h#L125)

<a id="type-cbfae404e3fb1b"></a> **`LinearCombinationGenericParams::LinearCombinationGeneric`**。

<a id="type-cbfae404e3fb1b-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_generic.h#L125)

<a id="type-ac15d4787673c6"></a> **`LinearCombinationGenericWithScalingAndAbsMax`**。

<a id="type-ac15d4787673c6-d518e4"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_generic_with_scaling.h#L81)

<a id="type-ac15d4787673c6-638b54"></a> 元素或操作数表示 `ElementAbsmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_generic_with_scaling.h#L84)

<a id="type-ac15d4787673c6-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_generic_with_scaling.h#L97)

<a id="type-ebdc477e3ce5c4"></a> **`LinearCombinationGenericWithScalingAndAbsMax`**。

<a id="type-ebdc477e3ce5c4-d518e4"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_generic_with_scaling.h#L81)

<a id="type-ebdc477e3ce5c4-638b54"></a> 元素或操作数表示 `ElementAbsmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_generic_with_scaling.h#L84)

<a id="type-ebdc477e3ce5c4-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_generic_with_scaling.h#L97)

<a id="type-d77ba2c307c59b"></a> **`LinearCombinationLeakyRelu`**。

<a id="type-d77ba2c307c59b-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_leaky_relu.h#L73)

<a id="type-823724b664ecf6"></a> **`LinearCombinationLeakyRelu`**。

<a id="type-823724b664ecf6-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_leaky_relu.h#L73)

<a id="type-f2d366aecda1fd"></a> **`LinearCombinationLeakyRelu`**。

<a id="type-f2d366aecda1fd-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_leaky_relu.h#L73)

<a id="type-56473ab5608312"></a> **`LinearCombinationPerChannelScalingBiasElementwise`**。

<a id="type-56473ab5608312-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L526)

<a id="type-56473ab5608312-61d6e6"></a> 元素或操作数表示 `ElementwiseOpDispatcher` 在此特化采用 `detail::ElementwiseOpDispatcher<ElementwiseOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L540)

<a id="type-56473ab5608312-0eb4ed"></a> 元素或操作数表示 `ElementwiseArguments` 随 `ElementwiseOpDispatcher` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L541)

<a id="type-56473ab5608312-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L547)

<a id="type-95b4bd1675ab74"></a> **`LinearCombinationPerChannelScalingBiasElementwise`**。

<a id="type-95b4bd1675ab74-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L541)

<a id="type-95b4bd1675ab74-61d6e6"></a> 元素或操作数表示 `ElementwiseOpDispatcher` 在此特化采用 `detail::ElementwiseOpDispatcher<ElementwiseOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L555)

<a id="type-95b4bd1675ab74-0eb4ed"></a> 元素或操作数表示 `ElementwiseArguments` 随 `ElementwiseOpDispatcher` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L556)

<a id="type-95b4bd1675ab74-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L562)

<a id="type-fefa913b6ff847"></a> **`LinearCombinationPerChannelScalingBiasElementwise`**。

<a id="type-fefa913b6ff847-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L526)

<a id="type-fefa913b6ff847-61d6e6"></a> 元素或操作数表示 `ElementwiseOpDispatcher` 在此特化采用 `detail::ElementwiseOpDispatcher<ElementwiseOp>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L540)

<a id="type-fefa913b6ff847-0eb4ed"></a> 元素或操作数表示 `ElementwiseArguments` 随 `ElementwiseOpDispatcher` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L541)

<a id="type-fefa913b6ff847-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_bias_elementwise.h#L547)

<a id="type-da2dac29139341"></a> **`LinearCombinationPlanarComplex`**。

<a id="type-da2dac29139341-91110b"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `complex<ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_planar_complex.h#L75)

<a id="type-da2dac29139341-85b1d0"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `ArrayPlanarComplex<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_planar_complex.h#L81)

<a id="type-4b23791f20c719"></a> **`LinearCombinationPlanarComplex`**。

<a id="type-4b23791f20c719-85b1d0"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `ArrayPlanarComplex<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_planar_complex.h#L77)

<a id="type-8dca3b129e1730"></a> **`LinearCombinationPlanarComplex`**。

<a id="type-8dca3b129e1730-91110b"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `complex<ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_planar_complex.h#L75)

<a id="type-8dca3b129e1730-85b1d0"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `ArrayPlanarComplex<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_planar_complex.h#L81)

<a id="type-8ddcfd1408bbc9"></a> **`LinearCombinationRelu`**。

<a id="type-8ddcfd1408bbc9-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu.h#L90)

<a id="type-8ddcfd1408bbc9-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu.h#L92)

<a id="type-4928b3445e9a88"></a> **`LinearCombinationRelu`**。

<a id="type-4928b3445e9a88-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu.h#L90)

<a id="type-4928b3445e9a88-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu.h#L92)

<a id="type-42e7fba2eeec2f"></a> **`LinearCombinationRelu`**。

<a id="type-42e7fba2eeec2f-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu.h#L90)

<a id="type-42e7fba2eeec2f-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu.h#L92)

<a id="type-2da8c69f31a2d9"></a> **`LinearCombinationRelu <ElementOutput_, Count, int, float, Scale, Round>`**。

<a id="type-2da8c69f31a2d9-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu.h#L322)

<a id="type-2da8c69f31a2d9-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu.h#L324)

<a id="type-67850cf3df37ea"></a> **`LinearCombinationRelu <ElementOutput_, Count, int, float, Scale, Round>`**。

<a id="type-67850cf3df37ea-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu.h#L322)

<a id="type-67850cf3df37ea-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu.h#L324)

<a id="type-d6a034ef16c4be"></a> **`LinearCombinationRelu <ElementOutput_, Count, int, float, Scale, Round>`**。

<a id="type-d6a034ef16c4be-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu.h#L322)

<a id="type-d6a034ef16c4be-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu.h#L324)

<a id="type-15243a46761a9a"></a> **`LinearCombinationRelu0`**。

<a id="type-15243a46761a9a-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu0.h#L93)

<a id="type-15243a46761a9a-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu0.h#L95)

<a id="type-b6e9a461f497aa"></a> **`LinearCombinationRelu0`**。

<a id="type-b6e9a461f497aa-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu0.h#L93)

<a id="type-b6e9a461f497aa-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu0.h#L95)

<a id="type-015ca683817d69"></a> **`LinearCombinationRelu0`**。

<a id="type-015ca683817d69-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu0.h#L93)

<a id="type-015ca683817d69-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu0.h#L95)

<a id="type-7b5978464a69c1"></a> **`LinearCombinationRelu0 <ElementOutput_, Count, int, float, Scale, Round>`**。

<a id="type-7b5978464a69c1-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu0.h#L309)

<a id="type-7b5978464a69c1-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_relu0.h#L311)

<a id="type-92dbe064d1e5d4"></a> **`LinearCombinationRelu0 <ElementOutput_, Count, int, float, Scale, Round>`**。

<a id="type-92dbe064d1e5d4-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu0.h#L309)

<a id="type-92dbe064d1e5d4-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_relu0.h#L311)

<a id="type-0da64f2e925049"></a> **`LinearCombinationRelu0 <ElementOutput_, Count, int, float, Scale, Round>`**。

<a id="type-0da64f2e925049-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu0.h#L309)

<a id="type-0da64f2e925049-25f1f2"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `Array<ElementCompute, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_relu0.h#L311)

<a id="type-1a99171d23fa6e"></a> **`LinearCombinationResidualBlock`**。

<a id="type-1a99171d23fa6e-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L75)

<a id="type-1a99171d23fa6e-1dbc0c"></a> 元素或操作数表示 `ElementZ` 在此特化采用 `ElementOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L80)

<a id="type-1a99171d23fa6e-1b66a3"></a> 元素或操作数表示 `ElementT` 在此特化采用 `ElementZ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L81)

<a id="type-1ffed2cf0b488e"></a> **`LinearCombinationResidualBlock`**。

<a id="type-1ffed2cf0b488e-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L75)

<a id="type-1ffed2cf0b488e-1dbc0c"></a> 元素或操作数表示 `ElementZ` 在此特化采用 `ElementOutput_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L80)

<a id="type-1ffed2cf0b488e-1b66a3"></a> 元素或操作数表示 `ElementT` 在此特化采用 `ElementZ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L81)

<a id="type-b95886091dbd5c"></a> **`LinearCombinationResidualBlock`**。

<a id="type-b95886091dbd5c-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L75)

<a id="type-b95886091dbd5c-1dbc0c"></a> 元素或操作数表示 `ElementZ` 在此特化采用 `ElementOutput_`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L80)

<a id="type-b95886091dbd5c-1b66a3"></a> 元素或操作数表示 `ElementT` 在此特化采用 `ElementZ`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_residual_block.h#L81)

<a id="type-ee24244b1c0232"></a> **`LinearCombinationTensorBroadcast`**。

<a id="type-ee24244b1c0232-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L122)

<a id="type-ee24244b1c0232-d518e4"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L126)

<a id="type-ee24244b1c0232-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L137)

<a id="type-c70e85c2f30d11"></a> **`LinearCombinationTensorBroadcast`**。

<a id="type-c70e85c2f30d11-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L122)

<a id="type-c70e85c2f30d11-d518e4"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L126)

<a id="type-c70e85c2f30d11-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L137)

<a id="type-b815a442171da2"></a> **`LinearCombinationTensorBroadcast`**。

<a id="type-b815a442171da2-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L122)

<a id="type-b815a442171da2-d518e4"></a> 元素或操作数表示 `ElementScalingFactor` 在此特化采用 `ElementAccumulator_`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L126)

<a id="type-b815a442171da2-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_tensor_broadcast.hpp#L137)

<a id="type-5016eb978f3f36"></a> **`LinearCombinationWithElementwise`**。

<a id="type-5016eb978f3f36-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L84)

<a id="type-5016eb978f3f36-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L86)

<a id="type-d5f8a7403b0546"></a> **`LinearCombinationWithElementwise`**。

<a id="type-d5f8a7403b0546-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L84)

<a id="type-d5f8a7403b0546-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L86)

<a id="type-f130ed1c26f643"></a> **`LinearCombinationWithElementwise`**。

<a id="type-f130ed1c26f643-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L84)

<a id="type-f130ed1c26f643-c2eb98"></a> 每线程片段类型 `FragmentTensor` 在此特化采用 `Array<ElementTensor, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/linear_combination_with_elementwise.h#L86)

<a id="type-676d2012d6fb88"></a> **`MemoryEfficientAttentionNormalize`**。

<a id="type-676d2012d6fb88-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_rescale_output.h#L107)

<a id="type-abc7a126e6eec6"></a> **`MemoryEfficientAttentionNormalize`**。

<a id="type-abc7a126e6eec6-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/epilogue/epilogue_rescale_output.h#L109)

<a id="type-e2e30ce2889871"></a> **`MemoryEfficientAttentionNormalize`**。

<a id="type-e2e30ce2889871-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_rescale_output.h#L107)

<a id="type-3a78f23dde8383"></a> **`OutputTileOptimalThreadMap`**。

<a id="type-3a78f23dde8383-564078"></a> 迭代计数配置 `Iterations` 在此特化采用 `OutputTileShape< Detail::RowArrangement::kIterationsColumn, Detail::RowArrangement::kIterationsRow, Detail::kIterationsGroup, Detail::kIterationsCluster, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L379)

<a id="type-07f406323c0bbe"></a> **`OutputTileOptimalThreadMap`**。

<a id="type-07f406323c0bbe-564078"></a> 迭代计数配置 `Iterations` 在此特化采用 `OutputTileShape< Detail::RowArrangement::kIterationsColumn, Detail::RowArrangement::kIterationsRow, Detail::kIterationsGroup, Detail::kIterationsCluster, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L379)

<a id="type-337014b9733f06"></a> **`OutputTileOptimalThreadMap`**。

<a id="type-337014b9733f06-564078"></a> 迭代计数配置 `Iterations` 在此特化采用 `OutputTileShape< Detail::RowArrangement::kIterationsColumn, Detail::RowArrangement::kIterationsRow, Detail::kIterationsGroup, Detail::kIterationsCluster, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L379)

<a id="type-6519d95cd22c4b"></a> **`OutputTileOptimalThreadMap::CompactedThreadMap`**。

<a id="type-6519d95cd22c4b-df5553"></a> tile 几何 `TileShape` 在此特化采用 `MatrixShape< Shape::kTile * Shape::kCluster * Shape::kGroup * Shape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L439)

<a id="type-6519d95cd22c4b-564078"></a> 迭代计数配置 `Iterations` 在此特化采用 `OutputTileShape< Detail::RowArrangement::kIterationsColumn, Detail::RowArrangement::kIterationsRow, Detail::kIterationsGroup, Detail::kIterationsCluster, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L444)

<a id="type-7489cc87f1c32f"></a> **`OutputTileOptimalThreadMap::CompactedThreadMap`**。

<a id="type-7489cc87f1c32f-df5553"></a> tile 几何 `TileShape` 在此特化采用 `MatrixShape< Shape::kTile * Shape::kCluster * Shape::kGroup * Shape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L439)

<a id="type-7489cc87f1c32f-564078"></a> 迭代计数配置 `Iterations` 在此特化采用 `OutputTileShape< Detail::RowArrangement::kIterationsColumn, Detail::RowArrangement::kIterationsRow, Detail::kIterationsGroup, Detail::kIterationsCluster, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L444)

<a id="type-c225122e802db9"></a> **`OutputTileOptimalThreadMap::CompactedThreadMap`**。

<a id="type-c225122e802db9-df5553"></a> tile 几何 `TileShape` 在此特化采用 `MatrixShape< Shape::kTile * Shape::kCluster * Shape::kGroup * Shape::kRow, Shape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L439)

<a id="type-c225122e802db9-564078"></a> 迭代计数配置 `Iterations` 在此特化采用 `OutputTileShape< Detail::RowArrangement::kIterationsColumn, Detail::RowArrangement::kIterationsRow, Detail::kIterationsGroup, Detail::kIterationsCluster, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/output_tile_thread_map.h#L444)

<a id="type-8118c71c74c60c"></a> **`OutputTileOptimalThreadMapBiasAct`**。

<a id="type-8118c71c74c60c-564078"></a> 迭代计数配置 `Iterations` 在此特化采用 `OutputTileShape< Detail::RowArrangement::kIterationsColumn, Detail::RowArrangement::kIterationsRow, Detail::kIterationsGroup, Detail::kIterationsCluster, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/output_tile_thread_map_for_fused_bias.h#L257)

<a id="type-d493422fb927cc"></a> **`OutputTileOptimalThreadMapBiasAct`**。

<a id="type-d493422fb927cc-564078"></a> 迭代计数配置 `Iterations` 在此特化采用 `OutputTileShape< Detail::RowArrangement::kIterationsColumn, Detail::RowArrangement::kIterationsRow, Detail::kIterationsGroup, Detail::kIterationsCluster, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/epilogue/threadblock/output_tile_thread_map_for_fused_bias.h#L257)

<a id="type-705b71b7218118"></a> **`OutputTileThreadLayout`**。

<a id="type-705b71b7218118-102b0d"></a> `ThreadShape` 的形状在该实例绑定为 `Shape< Int<Base::Detail::kAccessWidth>, Int<Base::Detail::kAccessRows>, Int<Base::Detail::kWarpsRemainingForRows>, Int<Base::Shape::kGroup>, Int<Base::Shape::kCluster> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L359)

<a id="type-705b71b7218118-b4cf39"></a> `CtaShapeMNL` 的形状在该实例绑定为 `Shape< Int< Shape::kRow * Count::kRow * Shape::kGroup * Count::kGroup * Shape::kCluster * Count::kCluster >, Int<Shape::kColumn * Count::kColumn>, _1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L387)

<a id="type-802a1f514a2869"></a> **`OutputTileThreadLayout`**。

<a id="type-802a1f514a2869-102b0d"></a> `ThreadShape` 的形状在该实例绑定为 `Shape< Int<Base::Detail::kAccessWidth>, Int<Base::Detail::kAccessRows>, Int<Base::Detail::kWarpsRemainingForRows>, Int<Base::Shape::kGroup>, Int<Base::Shape::kCluster> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L359)

<a id="type-802a1f514a2869-b4cf39"></a> `CtaShapeMNL` 的形状在该实例绑定为 `Shape< Int< Shape::kRow * Count::kRow * Shape::kGroup * Count::kGroup * Shape::kCluster * Count::kCluster >, Int<Shape::kColumn * Count::kColumn>, _1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L387)

<a id="type-1cb959fd9fce8c"></a> **`OutputTileThreadLayout`**。

<a id="type-1cb959fd9fce8c-102b0d"></a> `ThreadShape` 的形状在该实例绑定为 `Shape< Int<Base::Detail::kAccessWidth>, Int<Base::Detail::kAccessRows>, Int<Base::Detail::kWarpsRemainingForRows>, Int<Base::Shape::kGroup>, Int<Base::Shape::kCluster> >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L359)

<a id="type-1cb959fd9fce8c-b4cf39"></a> `CtaShapeMNL` 的形状在该实例绑定为 `Shape< Int< Shape::kRow * Count::kRow * Shape::kGroup * Count::kGroup * Shape::kCluster * Count::kCluster >, Int<Shape::kColumn * Count::kColumn>, _1 >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_2x.hpp#L387)

<a id="type-b499c1f60d5920"></a> **`PredicatedTileIterator`**。

<a id="type-b499c1f60d5920-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L86)

<a id="type-b499c1f60d5920-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L87)

<a id="type-364a9b741e632e"></a> **`PredicatedTileIterator`**。

<a id="type-364a9b741e632e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L86)

<a id="type-364a9b741e632e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L87)

<a id="type-dffabdae853fa3"></a> **`PredicatedTileIterator`**。

<a id="type-dffabdae853fa3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L84)

<a id="type-dffabdae853fa3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator.h#L85)

<a id="type-40998922a75365"></a> **`PredicatedTileIteratorAffineLayoutRankNParams`**。

<a id="type-40998922a75365-6a0b5b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<Rank>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine_layout_params.h#L53)

<a id="type-4f5e9d839780a5"></a> **`PredicatedTileIteratorAffineLayoutRankNParams`**。

<a id="type-4f5e9d839780a5-6a0b5b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<Rank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine_layout_params.h#L53)

<a id="type-cd8703e1982962"></a> **`PredicatedTileIteratorAffineLayoutRankNParams`**。

<a id="type-cd8703e1982962-6a0b5b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<Rank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine_layout_params.h#L53)

<a id="type-0e0b50f978a2a1"></a> **`PredicatedTileIteratorAffineRankN`**。

<a id="type-0e0b50f978a2a1-6a0b5b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<Rank>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L85)

<a id="type-0e0b50f978a2a1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L86)

<a id="type-331162f2a7d9eb"></a> **`PredicatedTileIteratorAffineRankN`**。

<a id="type-331162f2a7d9eb-6a0b5b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<Rank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L85)

<a id="type-331162f2a7d9eb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L86)

<a id="type-15ac2d12832fe9"></a> **`PredicatedTileIteratorAffineRankN`**。

<a id="type-15ac2d12832fe9-6a0b5b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::AffineRankN<Rank>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L85)

<a id="type-15ac2d12832fe9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_affine.h#L86)

<a id="type-c2f7b668e26c0a"></a> **`PredicatedTileIteratorBlas3`**。

<a id="type-c2f7b668e26c0a-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L82)

<a id="type-c2f7b668e26c0a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L83)

<a id="type-c06d3f14da0280"></a> **`PredicatedTileIteratorBlas3`**。

<a id="type-c06d3f14da0280-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L82)

<a id="type-c06d3f14da0280-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L83)

<a id="type-8a5223b6ec934b"></a> **`PredicatedTileIteratorBlas3`**。

<a id="type-8a5223b6ec934b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L82)

<a id="type-8a5223b6ec934b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_blas3.h#L83)

<a id="type-71ba68a549c84d"></a> **`PredicatedTileIteratorConv`**。

<a id="type-71ba68a549c84d-7c7c2b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `typename platform::conditional<kRank == 4, layout::TensorNHWC, layout::TensorNDHWC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L88)

<a id="type-71ba68a549c84d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L95)

<a id="type-71ba68a549c84d-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L98)

<a id="type-a1ad71ff17f43c"></a> **`PredicatedTileIteratorConv`**。

<a id="type-a1ad71ff17f43c-7c7c2b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `typename platform::conditional<kRank == 4, layout::TensorNHWC, layout::TensorNDHWC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L88)

<a id="type-a1ad71ff17f43c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L95)

<a id="type-a1ad71ff17f43c-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_conv.h#L98)

<a id="type-453ddd8ee3db86"></a> **`PredicatedTileIteratorDirectConv::set_tile_index`**。

<a id="type-453ddd8ee3db86-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L86)

<a id="type-453ddd8ee3db86-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L87)

<a id="type-453ddd8ee3db86-e271b5"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape< ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L107)

<a id="type-d2f1864866c726"></a> **`PredicatedTileIteratorDirectConv::set_tile_index`**。

<a id="type-d2f1864866c726-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L86)

<a id="type-d2f1864866c726-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L87)

<a id="type-d2f1864866c726-e271b5"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape< ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L107)

<a id="type-d5e9c4be31365d"></a> **`PredicatedTileIteratorDirectConv::set_tile_index`**。

<a id="type-d5e9c4be31365d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L86)

<a id="type-d5e9c4be31365d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L87)

<a id="type-d5e9c4be31365d-e271b5"></a> tile 的表示 `ThreadTileCount` 在此特化采用 `MatrixShape< ThreadBlockOutputShape::kH / ThreadOutputShape::kH, ThreadBlockOutputShape::kW / ThreadOutputShape::kW >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_direct_conv.h#L107)

<a id="type-5581bf02e73a95"></a> **`PredicatedTileIteratorPredicates`**。

<a id="type-5581bf02e73a95-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L79)

<a id="type-5581bf02e73a95-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/predicated_tile_iterator_predicates.h#L80)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
