# PORTABLE gemm · 测试驱动与形状（1）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-47db8c3190c365"></a> **`Array, Float32x4`**。测试体实际使用的元素/中间表示为 `float`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L245)

<a id="test-08bb39fde67055"></a> **`Array, Int8x16`**。测试体实际使用的元素/中间表示为 `int8_t`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L223)

<a id="test-4f6d86f95762d7"></a> **`CuTe_algorithm, TensorTransform`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tensor_algs.cpp#L38)

<a id="test-e9bda35487fa53"></a> **`CuTe_core, ArraySubbyte`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L42)

<a id="test-da1c3625d52c8c"></a> **`CuTe_core, ArraySubbyte`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L42)

<a id="test-dc45632e909b95"></a> **`CuTe_core, Bitfield`**。测试体实际使用的元素/中间表示为 `uint64_t`, `float`；固定的参数 `num_bits`=`remove_cvref_t<decltype(NumBits)>::value`, `bit_start`=`remove_cvref_t<decltype(BitStart)>::value`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/bitfield.cpp#L47)

<a id="test-c2fcf4ad8aedb2"></a> **`CuTe_core, Const_subbyte_iterator`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L203)

<a id="test-1c824ce9f46c89"></a> **`CuTe_core, Const_subbyte_iterator`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L190)

<a id="test-832d4018a5a6ac"></a> **`CuTe_core, Divides`**。以 `test_evenly_divides` 驱动比较；检查方式为 `EXPECT_TRUE`, `EXPECT_FALSE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L102)

<a id="test-925fd15ae05b21"></a> **`CuTe_core, Logical_divide`**。以 `test_logical_divide` 驱动比较；检查方式为 `ASSERT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L58)

<a id="test-72cc5825e5ebd0"></a> **`CuTe_core, Logical_divide`**。以 `test_logical_divide` 驱动比较；检查方式为 `ASSERT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L56)

<a id="test-e75a32b2227a57"></a> **`CuTe_core, MakeIntegerSequence`**。测试体实际使用的元素/中间表示为 `uint32_t`, `int64_t`；固定的参数 `c_value`=`c_type::value`, `c_value`=`c_type::value`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/constants.cpp#L38)

<a id="test-daf988846424bc"></a> **`CuTe_core, MixedBits`**。测试体实际使用的元素/中间表示为 `uint32_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/mixedbits.cpp#L37)

<a id="test-9156a4566b97ba"></a> **`CuTe_core, PackedTuple2Get`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L525)

<a id="test-dc2a890815f507"></a> **`CuTe_core, PackedTupleConvertingConstruction`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L755)

<a id="test-5662bbccd84e8a"></a> **`CuTe_core, PackedTupleConvertingConstruction`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L719)

<a id="test-454dda00ca2d3c"></a> **`CuTe_core, PackedTupleGet`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L525)

<a id="test-bdede54b91e4c4"></a> **`CuTe_core, Reverse_Array`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/reverse.cpp#L90)

<a id="test-28ae538506f083"></a> **`CuTe_core, Subbyte_iterator`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/array_subbyte.cpp#L134)

<a id="test-9fbca315d47848"></a> **`CuTe_core, Subbyte_iterator`**。测试体实际使用的元素/中间表示为 `uint8_t`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/array_subbyte.cpp#L134)

<a id="test-a4cd589e90a1b5"></a> **`CuTe_core, Transform`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/transform.cpp#L38)

<a id="test-4fd0c55361f276"></a> **`CuTe_core, Tuple`**。测试体实际使用的元素/中间表示为 `int32_t`；检查方式为 `ASSERT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L44)

<a id="test-b504b6f5b8fa21"></a> **`CuTe_core, Tuple`**。测试体实际使用的元素/中间表示为 `int32_t`；检查方式为 `ASSERT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L44)

<a id="test-95649d9bcee38d"></a> **`FUnction, maximum_half_device`**。参与的存储布局包括 `RowMajor`；以 `cutlass_test::test_cutlass_maximum` 驱动比较；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/functional.cu#L544)

<a id="test-173683f92fb8a1"></a> **`FastNumericConversion, s32_to_f32`**。数值转换从 `int` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kN`=`4`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L145)

<a id="test-8c1d17f8dd0805"></a> **`FastNumericConversion, s4_to_s8_array`**。数值转换从 `int4b_t` 到 `int8_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int8_t`；固定的参数 `kN`=`16`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L194)

<a id="test-50f8ce5199a766"></a> **`FastNumericConversion, s8_to_bf16_array`**。数值转换从 `int8_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int8_t`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L187)

<a id="test-ce4456efb2634c"></a> **`FastNumericConversion, s8_to_f16_array`**。数值转换从 `int8_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int8_t`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L166)

<a id="test-a992b929dc78ba"></a> **`FastNumericConversion, s8_to_f32_array`**。数值转换从 `int8_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int8_t`, `float`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L152)

<a id="test-4053476fcde83c"></a> **`FastNumericConversion, u8_to_bf16_array`**。数值转换从 `uint8_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `uint8_t`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L180)

<a id="test-9f28d16cdcfa0e"></a> **`FastNumericConversion, u8_to_f16_array`**。数值转换从 `uint8_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `uint8_t`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L173)

<a id="test-9d98db2e525311"></a> **`FastNumericConversion, u8_to_f32_array`**。数值转换从 `uint8_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `uint8_t`, `float`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/fast_numeric_conversion.cu#L159)

<a id="test-8c99c5a6eb7654"></a> **`Layout_Matrix, column_major_32_53`**。固定的参数 `row_size`=`32`, `column_size`=`53`, `ldm`=`55`；以 `test::layout::test_column_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L114)

<a id="test-57a69376eed495"></a> **`Layout_Matrix, row_major_32_53`**。固定的参数 `row_size`=`32`, `column_size`=`53`, `ldm`=`55`；以 `test::layout::test_row_major_layout` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/matrix.cu#L105)

<a id="test-2cbd151488e81d"></a> **`Matrix, elementwise_add`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L45)

<a id="test-a7e45046321a51"></a> **`Matrix, elementwise_multiply`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L77)

<a id="test-bfe5d83a69c58f"></a> **`Matrix, product_4x4`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L153)

<a id="test-9e2351188d18b5"></a> **`Matrix, product_4x4_overloads`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L109)

<a id="test-d8c5316b2f46cf"></a> **`NumericArrayConversion, Subbyte_int8_int4`**。测试体实际使用的元素/中间表示为 `int8_t`；以 `test::core::host::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion_subbyte.cu#L66)

<a id="test-9af009abb2e955"></a> **`NumericArrayConversion, Subbyte_int8_int8`**。测试体实际使用的元素/中间表示为 `int8_t`；以 `test::core::host::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion_subbyte.cu#L62)

<a id="test-d00f168c4cac55"></a> **`NumericConversion, bf16_to_fe4m3_rn`**。数值转换从 `bfloat16_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e4m3_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L319)

<a id="test-aa517f94735731"></a> **`NumericConversion, bf16_to_fe4m3_rn_2_elements`**。数值转换从 `bfloat16_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L328)

<a id="test-3a36391ce42c1a"></a> **`NumericConversion, bf16_to_fe4m3_rn_array`**。数值转换从 `bfloat16_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L337)

<a id="test-0618cb1313388b"></a> **`NumericConversion, bf16_to_fe5m2_rn`**。数值转换从 `bfloat16_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e5m2_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L346)

<a id="test-9a255ded057fc0"></a> **`NumericConversion, bf16_to_fe5m2_rn_2_elements`**。数值转换从 `bfloat16_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L355)

<a id="test-4b673812d41dc5"></a> **`NumericConversion, bf16_to_fe5m2_rn_array`**。数值转换从 `bfloat16_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L364)

<a id="test-60fac3f6738b2b"></a> **`NumericConversion, f16_to_f32_rn`**。数值转换从 `half_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L191)

<a id="test-9527edb03b5454"></a> **`NumericConversion, f16_to_fe4m3_rn`**。数值转换从 `half_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e4m3_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L265)

<a id="test-6bad1ab1c6407e"></a> **`NumericConversion, f16_to_fe4m3_rn_2_elements`**。数值转换从 `half_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e4m3_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L274)

<a id="test-2df66f8775769b"></a> **`NumericConversion, f16_to_fe4m3_rn_array`**。数值转换从 `half_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L283)

<a id="test-1bda8c8e650841"></a> **`NumericConversion, f16_to_fe5m2_rn`**。数值转换从 `half_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e5m2_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L292)

<a id="test-f324804f0092a0"></a> **`NumericConversion, f16_to_fe5m2_rn_2_elements`**。数值转换从 `half_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L301)

<a id="test-ab15cc847e7a8c"></a> **`NumericConversion, f16_to_fe5m2_rn_array`**。数值转换从 `half_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L310)

<a id="test-f0c8e26d1fa0ce"></a> **`NumericConversion, f16x8_to_f32x8_rn`**。数值转换从 `half_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float`；固定的参数 `kN`=`8`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L200)

<a id="test-a147f1135aaa9e"></a> **`NumericConversion, f32_to_f16_rn`**。数值转换从 `float` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `half_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L162)

<a id="test-6d117d9a5a0f1d"></a> **`NumericConversion, f32_to_fe4m3_rn`**。数值转换从 `float` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e4m3_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L211)

<a id="test-d456fb550c509e"></a> **`NumericConversion, f32_to_fe4m3_rn_2_elements`**。数值转换从 `float` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e4m3_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L220)

<a id="test-d5c844a9121b93"></a> **`NumericConversion, f32_to_fe4m3_rn_array`**。数值转换从 `float` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L229)

<a id="test-ea432d02610963"></a> **`NumericConversion, f32_to_fe5m2_rn`**。数值转换从 `float` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e5m2_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L238)

<a id="test-a4babf6f72feee"></a> **`NumericConversion, f32_to_fe5m2_rn_2_elements`**。数值转换从 `float` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e5m2_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L247)

<a id="test-6aa05d23048c2b"></a> **`NumericConversion, f32_to_fe5m2_rn_array`**。数值转换从 `float` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L256)

<a id="test-58a4b69d05db75"></a> **`NumericConversion, f32x2_to_f16x2_rn`**。数值转换从 `float` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `half_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L171)

<a id="test-cbae84a9b2cbdd"></a> **`NumericConversion, f32x8_to_f16x8_rn`**。数值转换从 `float` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `half_t`；固定的参数 `kN`=`8`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L180)

<a id="test-fc0cb5bf4c5a07"></a> **`NumericConversion, f32x8_to_s8x8_rn`**。数值转换从 `float` 到 `int8_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `int8_t`；固定的参数 `kN`=`8`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L440)

<a id="test-4130513317e270"></a> **`NumericConversion, fe4m3_to_bf16_2_elements`**。数值转换从 `float_e4m3_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `bfloat16_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L549)

<a id="test-42905e1e31ca56"></a> **`NumericConversion, fe4m3_to_bf16_array`**。数值转换从 `float_e4m3_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `bfloat16_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L558)

<a id="test-c3547fc9831d02"></a> **`NumericConversion, fe4m3_to_bf16_rn`**。数值转换从 `float_e4m3_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `bfloat16_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L540)

<a id="test-3d96e79efcfc72"></a> **`NumericConversion, fe4m3_to_f16_2_elements`**。数值转换从 `float_e4m3_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `half_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L495)

<a id="test-72d6fdb360a3b9"></a> **`NumericConversion, fe4m3_to_f16_array`**。数值转换从 `float_e4m3_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `half_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L504)

<a id="test-ea4a1004833749"></a> **`NumericConversion, fe4m3_to_f16_rn`**。数值转换从 `float_e4m3_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `half_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L486)

<a id="test-3a83c481c9a6ad"></a> **`NumericConversion, fe4m3_to_f32_2_elements`**。数值转换从 `float_e4m3_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L450)

<a id="test-3d90de0b2355bf"></a> **`NumericConversion, fe4m3_to_f32_array`**。数值转换从 `float_e4m3_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L459)

<a id="test-722c244531c01e"></a> **`NumericConversion, fe4m3_to_f32_rn`**。数值转换从 `float_e4m3_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L429)

<a id="test-0df95de6a11217"></a> **`NumericConversion, fe4m3_to_fe5m2_2_elements`**。数值转换从 `float_e4m3_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L384)

<a id="test-8d3eb355662a39"></a> **`NumericConversion, fe4m3_to_fe5m2_array`**。数值转换从 `float_e4m3_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L393)

<a id="test-af9d9023e913fa"></a> **`NumericConversion, fe4m3_to_fe5m2_rn`**。数值转换从 `float_e4m3_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float_e5m2_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L375)

<a id="test-4ef485f4dac8a0"></a> **`NumericConversion, fe5m2_t_to_double_array_4`**。数值转换从 `float_e5m2_t` 到 `double`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `double`；固定的参数 `kN`=`4`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L622)

<a id="test-7f77781354dc4a"></a> **`NumericConversion, fe5m2_to_bf16_2_elements`**。数值转换从 `float_e5m2_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `bfloat16_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L576)

<a id="test-fa80d1e1fd0860"></a> **`NumericConversion, fe5m2_to_bf16_array`**。数值转换从 `float_e5m2_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `bfloat16_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L585)

<a id="test-8dea453e114fe6"></a> **`NumericConversion, fe5m2_to_bf16_rn`**。数值转换从 `float_e5m2_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `bfloat16_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L567)

<a id="test-b0ed139a055e0e"></a> **`NumericConversion, fe5m2_to_f16_2_elements`**。数值转换从 `float_e5m2_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `half_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L522)

<a id="test-a0110af41b9fdb"></a> **`NumericConversion, fe5m2_to_f16_array`**。数值转换从 `float_e5m2_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `half_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L531)

<a id="test-f7901f1e4c7484"></a> **`NumericConversion, fe5m2_to_f16_rn`**。数值转换从 `float_e5m2_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `half_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L513)

<a id="test-087e3199c4629b"></a> **`NumericConversion, fe5m2_to_f32_2_elements`**。数值转换从 `float_e5m2_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L468)

<a id="test-d05739429d30dc"></a> **`NumericConversion, fe5m2_to_f32_array`**。数值转换从 `float_e5m2_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L477)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
