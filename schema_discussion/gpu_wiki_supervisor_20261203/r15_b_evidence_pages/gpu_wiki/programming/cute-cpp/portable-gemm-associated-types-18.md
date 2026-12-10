# PORTABLE gemm · 构建器与关联类型（18）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-5378d34a4e3605"></a> **`MoEProblemShape`**。

<a id="type-5378d34a4e3605-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/group_array_problem_shape.hpp#L87)

<a id="type-8ae0633550d81d"></a> **`MoeFCGemm`**。

<a id="type-8ae0633550d81d-adea10"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `ElementC`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cutlass_kernel.h#L101)

<a id="type-a8586704eb2742"></a> **`MultiplicandTileIteratorTestbed`**。

<a id="type-a8586704eb2742-7bc5b5"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous< sizeof_bits<Element>::value, 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L111)

<a id="type-a8586704eb2742-df9185"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `transform::PitchLinearWarpRakedThreadMap< Shape, kThreads, layout::PitchLinearShape<8, 4>, 128 / sizeof_bits<Element>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/regular_tile_iterator_tensor_op.cu#L116)

<a id="type-cd95e1e0d40502"></a> **`NamedBarrierManager`**。

<a id="type-cd95e1e0d40502-f8bbd9"></a> 同步对象 `BarrierSync` 在此特化采用 `GenericBarrier<detail::NamedBarrierSync<ThreadCount, BarrierId>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/barrier.h#L238)

<a id="type-5f477b5ed2c77b"></a> **`NamedBarrierManager`**。

<a id="type-5f477b5ed2c77b-f8bbd9"></a> 同步对象 `BarrierSync` 在此特化采用 `GenericBarrier<detail::NamedBarrierSync<ThreadCount, BarrierId>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/barrier.h#L238)

<a id="type-6d2cef3f5b1363"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-6d2cef3f5b1363-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1810)

<a id="type-6d2cef3f5b1363-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1811)

<a id="type-38c31be4b6376d"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-38c31be4b6376d-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1810)

<a id="type-38c31be4b6376d-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1811)

<a id="type-4b6d248e8bac5f"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-4b6d248e8bac5f-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1901)

<a id="type-4b6d248e8bac5f-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1902)

<a id="type-2e72919de13bc8"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-2e72919de13bc8-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1901)

<a id="type-2e72919de13bc8-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1902)

<a id="type-65af59c60da4a2"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-65af59c60da4a2-d4f1a5"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6209)

<a id="type-ad175177397185"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-ad175177397185-d4f1a5"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6325)

<a id="type-a5840b91bb1a07"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-a5840b91bb1a07-882b83"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int4b_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3323)

<a id="type-e41a44032b89d3"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-e41a44032b89d3-882b83"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6463)

<a id="type-6d284b2b747dbc"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-6d284b2b747dbc-882b83"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6579)

<a id="type-cd461a49e23f7a"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-cd461a49e23f7a-395543"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6343)

<a id="type-5b1c46ac3275e6"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-5b1c46ac3275e6-395543"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6459)

<a id="type-5db7cf60f4eb40"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-5db7cf60f4eb40-cde43a"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6587)

<a id="type-ffad2348ffba4d"></a> **`NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint4b_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-ffad2348ffba4d-cde43a"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6703)

<a id="type-2a3c625d59c45d"></a> **`NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-2a3c625d59c45d-2d0514"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int8_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3447)

<a id="type-5e1f6b4a7fca74"></a> **`NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-5e1f6b4a7fca74-2d0514"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6711)

<a id="type-f6e8562ed4b799"></a> **`NumericArrayConverter<cutlass::bfloat16_t, int8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-f6e8562ed4b799-2d0514"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6827)

<a id="type-927f2a22f723c9"></a> **`NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-927f2a22f723c9-e8ff70"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint8_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3510)

<a id="type-4284a6e9d1b8bb"></a> **`NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-4284a6e9d1b8bb-e8ff70"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6774)

<a id="type-e223d197c7847c"></a> **`NumericArrayConverter<cutlass::bfloat16_t, uint8_t, N, Round>`**。条件 `编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800)`。

<a id="type-e223d197c7847c-e8ff70"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<bfloat16_t, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6890)

<a id="type-cf9d7a18a8bf98"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int2b_t, N, Round>`**。

<a id="type-cf9d7a18a8bf98-911a9e"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4395)

<a id="type-b8e7f237bcd784"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int2b_t, N, Round>`**。

<a id="type-b8e7f237bcd784-911a9e"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4511)

<a id="type-2166e4a87707ba"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>`**。

<a id="type-2166e4a87707ba-6f2f22"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int4b_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2599)

<a id="type-622e622c2b5f43"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>`**。

<a id="type-622e622c2b5f43-6f2f22"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4850)

<a id="type-916663f3ebc81e"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::int4b_t, N, Round>`**。

<a id="type-916663f3ebc81e-6f2f22"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4966)

<a id="type-59ddbbd8ab678e"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-59ddbbd8ab678e-c515c1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4488)

<a id="type-0725a0b18eaeee"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-0725a0b18eaeee-c515c1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4604)

<a id="type-44be4df848733a"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-44be4df848733a-7d31eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5064)

<a id="type-8f2d13c91c1e22"></a> **`NumericArrayConverter<cutlass::float_e4m3_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-8f2d13c91c1e22-7d31eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e4m3_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5180)

<a id="type-a00797900fef24"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int2b_t, N, Round>`**。

<a id="type-a00797900fef24-d36fe0"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4581)

<a id="type-85d8f421c38e1a"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int2b_t, N, Round>`**。

<a id="type-85d8f421c38e1a-d36fe0"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4697)

<a id="type-2f383bab8789f6"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int4b_t, N, Round>`**。

<a id="type-2f383bab8789f6-0a0da1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4957)

<a id="type-a838ae32ffafce"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::int4b_t, N, Round>`**。

<a id="type-a838ae32ffafce-0a0da1"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5073)

<a id="type-283cc04095dec5"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-283cc04095dec5-5fd5a8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4674)

<a id="type-5d655bab66b9ba"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-5d655bab66b9ba-5fd5a8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4790)

<a id="type-b020980953b8fd"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-b020980953b8fd-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4385)

<a id="type-b020980953b8fd-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4386)

<a id="type-b020980953b8fd-14f6d8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4399)

<a id="type-273a0dd62e280e"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-273a0dd62e280e-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1626)

<a id="type-273a0dd62e280e-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1627)

<a id="type-9c3bcdf0ec8533"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-9c3bcdf0ec8533-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1626)

<a id="type-9c3bcdf0ec8533-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1627)

<a id="type-45c6ac10bc37de"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-45c6ac10bc37de-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1715)

<a id="type-45c6ac10bc37de-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1716)

<a id="type-fecf21dcdcf7d3"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-fecf21dcdcf7d3-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1715)

<a id="type-fecf21dcdcf7d3-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1716)

<a id="type-9d352664a6347d"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>`**。

<a id="type-9d352664a6347d-a952d9"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5468)

<a id="type-b565903ba0b162"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>`**。

<a id="type-b565903ba0b162-a952d9"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5584)

<a id="type-cd580827821e29"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>`**。

<a id="type-cd580827821e29-3efbe8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int4b_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2981)

<a id="type-cc7036b4164f20"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>`**。

<a id="type-cc7036b4164f20-3efbe8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5742)

<a id="type-fa9ed0341c4453"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>`**。

<a id="type-fa9ed0341c4453-3efbe8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5858)

<a id="type-10649cac978eaa"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-10649cac978eaa-d07353"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5606)

<a id="type-4b3802e31efb25"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-4b3802e31efb25-d07353"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5722)

<a id="type-c95a2646c143f6"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-c95a2646c143f6-34b0da"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5885)

<a id="type-de3b7ee5b3a43b"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-de3b7ee5b3a43b-34b0da"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6001)

<a id="type-2479d3d66e6532"></a> **`NumericArrayConverter<cutlass::half_t, int8_t, N, Round>`**。

<a id="type-2479d3d66e6532-7768ee"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int8_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3124)

<a id="type-6dc2a8a577c0d9"></a> **`NumericArrayConverter<cutlass::half_t, int8_t, N, Round>`**。

<a id="type-6dc2a8a577c0d9-7768ee"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6010)

<a id="type-40b07cc3707808"></a> **`NumericArrayConverter<cutlass::half_t, int8_t, N, Round>`**。

<a id="type-40b07cc3707808-7768ee"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6126)

<a id="type-9908117659f8e7"></a> **`NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>`**。

<a id="type-9908117659f8e7-ef7b0d"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint8_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L3237)

<a id="type-9228a28d4c5453"></a> **`NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>`**。

<a id="type-9228a28d4c5453-ef7b0d"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L6123)

<a id="type-6825093e8eeede"></a> **`NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>`**。

<a id="type-6825093e8eeede-ef7b0d"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L6239)

<a id="type-59a24168e83051"></a> **`NumericArrayConverter<float, cutlass::float_e2m1_t, 8, Round>`**。

<a id="type-59a24168e83051-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3692)

<a id="type-59a24168e83051-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3693)

<a id="type-1024c660a94366"></a> **`NumericArrayConverter<float, cutlass::float_e2m1_t, 8, Round>`**。

<a id="type-1024c660a94366-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3692)

<a id="type-1024c660a94366-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3693)

<a id="type-b487f95f054a67"></a> **`NumericArrayConverter<float, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-b487f95f054a67-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1434)

<a id="type-b487f95f054a67-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1435)

<a id="type-c0448f53debd13"></a> **`NumericArrayConverter<float, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-c0448f53debd13-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1434)

<a id="type-c0448f53debd13-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1435)

<a id="type-5d84f9d1ea162b"></a> **`NumericArrayConverter<float, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-5d84f9d1ea162b-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1527)

<a id="type-5d84f9d1ea162b-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1528)

<a id="type-8bc31972578e0e"></a> **`NumericArrayConverter<float, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-8bc31972578e0e-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1527)

<a id="type-8bc31972578e0e-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1528)

<a id="type-9283b9fc1ca8d9"></a> **`NumericArrayConverter<float, cutlass::int4b_t, N, Round>`**。

<a id="type-9283b9fc1ca8d9-487080"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int4b_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2708)

<a id="type-91a5210033b1b7"></a> **`NumericArrayConverter<float, cutlass::int4b_t, N, Round>`**。

<a id="type-91a5210033b1b7-487080"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5173)

<a id="type-9b7c7ffcdf81bc"></a> **`NumericArrayConverter<float, cutlass::int4b_t, N, Round>`**。

<a id="type-9b7c7ffcdf81bc-487080"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5289)

<a id="type-5360817c0b6ea6"></a> **`NumericArrayConverter<float, float_e4m3_t, 2, Round>`**。

<a id="type-5360817c0b6ea6-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1321)

<a id="type-5360817c0b6ea6-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1322)

<a id="type-7c24bfbbef5dc9"></a> **`NumericArrayConverter<float, float_e5m2_t, 2, Round>`**。

<a id="type-7c24bfbbef5dc9-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1414)

<a id="type-7c24bfbbef5dc9-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1415)

<a id="type-4f494d3616e55e"></a> **`NumericArrayConverter<float, float_ue4m3_t, 2, Round>`**。

<a id="type-4f494d3616e55e-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3513)

<a id="type-4f494d3616e55e-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3514)

<a id="type-096f698ddb3f13"></a> **`NumericArrayConverter<float, float_ue4m3_t, 2, Round>`**。

<a id="type-096f698ddb3f13-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3513)

<a id="type-096f698ddb3f13-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3514)

<a id="type-6a3ecfb0c36599"></a> **`NumericArrayConverter<float, float_ue8m0_t, 2, Round>`**。

<a id="type-6a3ecfb0c36599-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3345)

<a id="type-6a3ecfb0c36599-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3346)

<a id="type-5dc4b5f9bb7e4c"></a> **`NumericArrayConverter<float, float_ue8m0_t, 2, Round>`**。

<a id="type-5dc4b5f9bb7e4c-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3345)

<a id="type-5dc4b5f9bb7e4c-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3346)

<a id="type-bc4d9dfe957f24"></a> **`NumericArrayConverter<float, int8_t, N, Round>`**。

<a id="type-bc4d9dfe957f24-d8e4eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int8_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2825)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
