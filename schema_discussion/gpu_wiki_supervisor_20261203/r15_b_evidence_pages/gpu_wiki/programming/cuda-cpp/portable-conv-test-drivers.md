# PORTABLE conv · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-3d8c9ce4191a39"></a> **`FastNumericConversion, s32_to_f32`**。数值转换从 `int` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kN`=`4`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L145)

<a id="test-f732d55ae2446c"></a> **`FastNumericConversion, s4_to_s8_array`**。数值转换从 `int4b_t` 到 `int8_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int8_t`；固定的参数 `kN`=`16`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L194)

<a id="test-5ed2d12d6ff14b"></a> **`FastNumericConversion, s8_to_bf16_array`**。数值转换从 `int8_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int8_t`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L187)

<a id="test-7bd66ac198c0a3"></a> **`FastNumericConversion, s8_to_f16_array`**。数值转换从 `int8_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int8_t`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L166)

<a id="test-3157fc3e5319e3"></a> **`FastNumericConversion, s8_to_f32_array`**。数值转换从 `int8_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int8_t`, `float`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L152)

<a id="test-4a49e8bb1d4a65"></a> **`FastNumericConversion, u8_to_bf16_array`**。数值转换从 `uint8_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `uint8_t`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L180)

<a id="test-edfc0af358d2d8"></a> **`FastNumericConversion, u8_to_f16_array`**。数值转换从 `uint8_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `uint8_t`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L173)

<a id="test-d56dc2a00fecb0"></a> **`FastNumericConversion, u8_to_f32_array`**。数值转换从 `uint8_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `uint8_t`, `float`；固定的参数 `kN`=`256`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/fast_numeric_conversion.cu#L159)

<a id="test-47d5edfc28bc6b"></a> **`NumericArrayConversion, Subbyte_int8_int4`**。测试体实际使用的元素/中间表示为 `int8_t`；以 `test::core::host::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion_subbyte.cu#L66)

<a id="test-ab5f570b4a6c73"></a> **`NumericArrayConversion, Subbyte_int8_int8`**。测试体实际使用的元素/中间表示为 `int8_t`；以 `test::core::host::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion_subbyte.cu#L62)

<a id="test-40beddb9600c7f"></a> **`NumericConversion, bf16_to_fe4m3_rn`**。数值转换从 `bfloat16_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e4m3_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L319)

<a id="test-4374cd436a5d48"></a> **`NumericConversion, bf16_to_fe4m3_rn_2_elements`**。数值转换从 `bfloat16_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L328)

<a id="test-092c54ccfdcb8f"></a> **`NumericConversion, bf16_to_fe4m3_rn_array`**。数值转换从 `bfloat16_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L337)

<a id="test-26983940378ec9"></a> **`NumericConversion, bf16_to_fe5m2_rn`**。数值转换从 `bfloat16_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e5m2_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L346)

<a id="test-20b6258edbe381"></a> **`NumericConversion, bf16_to_fe5m2_rn_2_elements`**。数值转换从 `bfloat16_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L355)

<a id="test-64f60c2124386c"></a> **`NumericConversion, bf16_to_fe5m2_rn_array`**。数值转换从 `bfloat16_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `bfloat16_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L364)

<a id="test-cf7458f21bcc82"></a> **`NumericConversion, f16_to_f32_rn`**。数值转换从 `half_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L191)

<a id="test-7020e2e1115d66"></a> **`NumericConversion, f16_to_fe4m3_rn`**。数值转换从 `half_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e4m3_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L265)

<a id="test-7919b66cedec83"></a> **`NumericConversion, f16_to_fe4m3_rn_2_elements`**。数值转换从 `half_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e4m3_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L274)

<a id="test-20481fcde758c5"></a> **`NumericConversion, f16_to_fe4m3_rn_array`**。数值转换从 `half_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L283)

<a id="test-3f1116218ff6c2"></a> **`NumericConversion, f16_to_fe5m2_rn`**。数值转换从 `half_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e5m2_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L292)

<a id="test-451c07cd062fc2"></a> **`NumericConversion, f16_to_fe5m2_rn_2_elements`**。数值转换从 `half_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L301)

<a id="test-e01b8aa09cf18b"></a> **`NumericConversion, f16_to_fe5m2_rn_array`**。数值转换从 `half_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L310)

<a id="test-3b8f99505467c1"></a> **`NumericConversion, f16x8_to_f32x8_rn`**。数值转换从 `half_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `half_t`, `float`；固定的参数 `kN`=`8`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L200)

<a id="test-ca732a5bf0010f"></a> **`NumericConversion, f32_to_f16_rn`**。数值转换从 `float` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `half_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L162)

<a id="test-21745ed428bfcf"></a> **`NumericConversion, f32_to_fe4m3_rn`**。数值转换从 `float` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e4m3_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L211)

<a id="test-1f4b1005838c49"></a> **`NumericConversion, f32_to_fe4m3_rn_2_elements`**。数值转换从 `float` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e4m3_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L220)

<a id="test-9710db2d061d2d"></a> **`NumericConversion, f32_to_fe4m3_rn_array`**。数值转换从 `float` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L229)

<a id="test-b1187bb7cc0234"></a> **`NumericConversion, f32_to_fe5m2_rn`**。数值转换从 `float` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e5m2_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L238)

<a id="test-4360410f568510"></a> **`NumericConversion, f32_to_fe5m2_rn_2_elements`**。数值转换从 `float` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e5m2_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L247)

<a id="test-a2230b84a22ce3"></a> **`NumericConversion, f32_to_fe5m2_rn_array`**。数值转换从 `float` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L256)

<a id="test-a84a1035b196bd"></a> **`NumericConversion, f32x2_to_f16x2_rn`**。数值转换从 `float` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `half_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L171)

<a id="test-5f15f4cdd00ba6"></a> **`NumericConversion, f32x8_to_f16x8_rn`**。数值转换从 `float` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `half_t`；固定的参数 `kN`=`8`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L180)

<a id="test-f561e69cc13728"></a> **`NumericConversion, f32x8_to_s8x8_rn`**。数值转换从 `float` 到 `int8_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float`, `int8_t`；固定的参数 `kN`=`8`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L440)

<a id="test-df11a9ce7da23d"></a> **`NumericConversion, fe4m3_to_bf16_2_elements`**。数值转换从 `float_e4m3_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `bfloat16_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L549)

<a id="test-cd4f35dd8457ab"></a> **`NumericConversion, fe4m3_to_bf16_array`**。数值转换从 `float_e4m3_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `bfloat16_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L558)

<a id="test-79f897f3871ba3"></a> **`NumericConversion, fe4m3_to_bf16_rn`**。数值转换从 `float_e4m3_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `bfloat16_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L540)

<a id="test-7e723b676cc5cf"></a> **`NumericConversion, fe4m3_to_f16_2_elements`**。数值转换从 `float_e4m3_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `half_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L495)

<a id="test-4fbda2e3d0b30a"></a> **`NumericConversion, fe4m3_to_f16_array`**。数值转换从 `float_e4m3_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `half_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L504)

<a id="test-b9a8f9eb61f725"></a> **`NumericConversion, fe4m3_to_f16_rn`**。数值转换从 `float_e4m3_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `half_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L486)

<a id="test-b1246ef1c45513"></a> **`NumericConversion, fe4m3_to_f32_2_elements`**。数值转换从 `float_e4m3_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L450)

<a id="test-f65dcf1203a582"></a> **`NumericConversion, fe4m3_to_f32_array`**。数值转换从 `float_e4m3_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L459)

<a id="test-2211fa17798e21"></a> **`NumericConversion, fe4m3_to_f32_rn`**。数值转换从 `float_e4m3_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L429)

<a id="test-f934d8c609b18b"></a> **`NumericConversion, fe4m3_to_fe5m2_2_elements`**。数值转换从 `float_e4m3_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L384)

<a id="test-ce8cb7ba3f8715"></a> **`NumericConversion, fe4m3_to_fe5m2_array`**。数值转换从 `float_e4m3_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float_e5m2_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L393)

<a id="test-1526a267a1a0c3"></a> **`NumericConversion, fe4m3_to_fe5m2_rn`**。数值转换从 `float_e4m3_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float_e5m2_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L375)

<a id="test-0e792cbd004c9f"></a> **`NumericConversion, fe5m2_t_to_double_array_4`**。数值转换从 `float_e5m2_t` 到 `double`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `double`；固定的参数 `kN`=`4`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L622)

<a id="test-254489b38b7963"></a> **`NumericConversion, fe5m2_to_bf16_2_elements`**。数值转换从 `float_e5m2_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `bfloat16_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L576)

<a id="test-5709e3c7b2fe9a"></a> **`NumericConversion, fe5m2_to_bf16_array`**。数值转换从 `float_e5m2_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `bfloat16_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L585)

<a id="test-6a4d17a8b697b7"></a> **`NumericConversion, fe5m2_to_bf16_rn`**。数值转换从 `float_e5m2_t` 到 `bfloat16_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `bfloat16_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L567)

<a id="test-a977620063187e"></a> **`NumericConversion, fe5m2_to_f16_2_elements`**。数值转换从 `float_e5m2_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `half_t`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L522)

<a id="test-24985f6b7fb22b"></a> **`NumericConversion, fe5m2_to_f16_array`**。数值转换从 `float_e5m2_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `half_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L531)

<a id="test-6eb1793cf7e09d"></a> **`NumericConversion, fe5m2_to_f16_rn`**。数值转换从 `float_e5m2_t` 到 `half_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `half_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L513)

<a id="test-9d38169741ecd4"></a> **`NumericConversion, fe5m2_to_f32_2_elements`**。数值转换从 `float_e5m2_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float`；固定的参数 `kN`=`2`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L468)

<a id="test-0e7cf2787dc2e0"></a> **`NumericConversion, fe5m2_to_f32_array`**。数值转换从 `float_e5m2_t` 到 `float`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L477)

<a id="test-c8b88a95e2f8cc"></a> **`NumericConversion, fe5m2_to_fe4m3_2_elements`**。数值转换从 `float_e5m2_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L411)

<a id="test-07412ae79f86e6"></a> **`NumericConversion, fe5m2_to_fe4m3_array`**。数值转换从 `float_e5m2_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L420)

<a id="test-65f9997a57c2a1"></a> **`NumericConversion, fe5m2_to_fe4m3_rn`**。数值转换从 `float_e5m2_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float_e4m3_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L402)

<a id="test-6288ad41afbca4"></a> **`NumericConversion, int2b_t_to_fe4m3_t_array_4`**。数值转换从 `int2b_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`；固定的参数 `kN`=`4`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L613)

<a id="test-6e0682bbf960c3"></a> **`NumericConversion, int4b_t_to_fe5m2_t_array_4`**。数值转换从 `int4b_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int4b_t`, `float_e5m2_t`；固定的参数 `kN`=`4`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L595)

<a id="test-ca68a32099346f"></a> **`NumericConversion, int_to_fe4m3_t_array_32`**。数值转换从 `int` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`；固定的参数 `kN`=`32`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L631)

<a id="test-0741edbee907be"></a> **`NumericConversion, int_to_fe4m3_t_array_4`**。数值转换从 `int` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`；固定的参数 `kN`=`4`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/numeric_conversion.cu#L604)

[返回PORTABLE conv 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
