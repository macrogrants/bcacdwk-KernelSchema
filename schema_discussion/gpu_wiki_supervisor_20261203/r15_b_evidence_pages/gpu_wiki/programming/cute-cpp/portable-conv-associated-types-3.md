# PORTABLE conv · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-8640c3bfe145ac"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-8640c3bfe145ac-5fd5a8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5520)

<a id="type-27953af0b0da94"></a> **`NumericArrayConverter<cutlass::float_e5m2_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-27953af0b0da94-5fd5a8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float_e5m2_t, uint2b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5501)

<a id="type-94dcbbdb1c8343"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-94dcbbdb1c8343-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4385)

<a id="type-94dcbbdb1c8343-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4386)

<a id="type-94dcbbdb1c8343-14f6d8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4399)

<a id="type-bd8d75597f7d27"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-bd8d75597f7d27-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4947)

<a id="type-bd8d75597f7d27-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4948)

<a id="type-bd8d75597f7d27-14f6d8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4961)

<a id="type-45b6cfe1dc8837"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-45b6cfe1dc8837-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4928)

<a id="type-45b6cfe1dc8837-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4929)

<a id="type-45b6cfe1dc8837-14f6d8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, float_e2m1_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4942)

<a id="type-e04810ce2fe09b"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-e04810ce2fe09b-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1626)

<a id="type-e04810ce2fe09b-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1627)

<a id="type-c3ec23bc24c128"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-c3ec23bc24c128-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1626)

<a id="type-c3ec23bc24c128-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1627)

<a id="type-a633fd4cd80403"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-a633fd4cd80403-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1626)

<a id="type-a633fd4cd80403-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1627)

<a id="type-2feb3d2e20a735"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-2feb3d2e20a735-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1715)

<a id="type-2feb3d2e20a735-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1716)

<a id="type-43118704dd5b49"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-43118704dd5b49-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1715)

<a id="type-43118704dd5b49-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1716)

<a id="type-667fa9c8833d5c"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-667fa9c8833d5c-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1715)

<a id="type-667fa9c8833d5c-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1716)

<a id="type-50126bebf91a3c"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>`**。

<a id="type-50126bebf91a3c-a952d9"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5584)

<a id="type-667e2356ffe705"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>`**。

<a id="type-667e2356ffe705-a952d9"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6534)

<a id="type-51b1568edd28f9"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int2b_t, N, Round>`**。

<a id="type-51b1568edd28f9-a952d9"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int2b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6515)

<a id="type-6daa56853a37e8"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>`**。

<a id="type-6daa56853a37e8-3efbe8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5858)

<a id="type-31e2330c23791c"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>`**。

<a id="type-31e2330c23791c-3efbe8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6808)

<a id="type-96bcb1adb70c1d"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::int4b_t, N, Round>`**。

<a id="type-96bcb1adb70c1d-3efbe8"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int4b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6789)

<a id="type-4f237e98a1af0f"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-4f237e98a1af0f-d07353"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5722)

<a id="type-26d13dddecd270"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-26d13dddecd270-d07353"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint2b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6672)

<a id="type-c8eefd5a195950"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint2b_t, N, Round>`**。

<a id="type-c8eefd5a195950-d07353"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint2b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6653)

<a id="type-489248f2d5beaf"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-489248f2d5beaf-34b0da"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6001)

<a id="type-44a1393bda01de"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-44a1393bda01de-34b0da"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6951)

<a id="type-b9131ad30567c6"></a> **`NumericArrayConverter<cutlass::half_t, cutlass::uint4b_t, N, Round>`**。

<a id="type-b9131ad30567c6-34b0da"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint4b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6932)

<a id="type-7726c7af33f733"></a> **`NumericArrayConverter<cutlass::half_t, int8_t, N, Round>`**。

<a id="type-7726c7af33f733-7768ee"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6126)

<a id="type-1618188b21d304"></a> **`NumericArrayConverter<cutlass::half_t, int8_t, N, Round>`**。

<a id="type-1618188b21d304-7768ee"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7076)

<a id="type-8e9bfd1319c598"></a> **`NumericArrayConverter<cutlass::half_t, int8_t, N, Round>`**。

<a id="type-8e9bfd1319c598-7768ee"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, int8_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7057)

<a id="type-be07a23fe2bce8"></a> **`NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>`**。

<a id="type-be07a23fe2bce8-ef7b0d"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6239)

<a id="type-5252edce7ba252"></a> **`NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>`**。

<a id="type-5252edce7ba252-ef7b0d"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7189)

<a id="type-2ea7ae40bdb1a7"></a> **`NumericArrayConverter<cutlass::half_t, uint8_t, N, Round>`**。

<a id="type-2ea7ae40bdb1a7-ef7b0d"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<half_t, uint8_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7170)

<a id="type-423e6085f89e75"></a> **`NumericArrayConverter<float, cutlass::float_e2m1_t, 8, Round>`**。

<a id="type-423e6085f89e75-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3692)

<a id="type-423e6085f89e75-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3693)

<a id="type-2b30e28664b798"></a> **`NumericArrayConverter<float, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-2b30e28664b798-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4205)

<a id="type-2b30e28664b798-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4206)

<a id="type-2b30e28664b798-aa9886"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, float_e2m1_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4219)

<a id="type-7f8a93759e712c"></a> **`NumericArrayConverter<float, cutlass::float_e2m1_t, N, Round>`**。

<a id="type-7f8a93759e712c-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4186)

<a id="type-7f8a93759e712c-81705d"></a> 元素表示 `source_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4187)

<a id="type-7f8a93759e712c-aa9886"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, float_e2m1_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4200)

<a id="type-cabf2640032a96"></a> **`NumericArrayConverter<float, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-cabf2640032a96-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1434)

<a id="type-cabf2640032a96-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1435)

<a id="type-02e806bf2a64b9"></a> **`NumericArrayConverter<float, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-02e806bf2a64b9-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1434)

<a id="type-02e806bf2a64b9-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1435)

<a id="type-d56d9a26669c47"></a> **`NumericArrayConverter<float, cutlass::float_e4m3_t, 2, Round>`**。

<a id="type-d56d9a26669c47-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1434)

<a id="type-d56d9a26669c47-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1435)

<a id="type-00a94ef823ef01"></a> **`NumericArrayConverter<float, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-00a94ef823ef01-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1527)

<a id="type-00a94ef823ef01-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1528)

<a id="type-735f42419387ee"></a> **`NumericArrayConverter<float, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-735f42419387ee-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1527)

<a id="type-735f42419387ee-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1528)

<a id="type-ea0207dc2b3302"></a> **`NumericArrayConverter<float, cutlass::float_e5m2_t, 2, Round>`**。

<a id="type-ea0207dc2b3302-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1527)

<a id="type-ea0207dc2b3302-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1528)

<a id="type-8d075ed4f94d11"></a> **`NumericArrayConverter<float, cutlass::int4b_t, N, Round>`**。

<a id="type-8d075ed4f94d11-487080"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5289)

<a id="type-a692f6a883b2b5"></a> **`NumericArrayConverter<float, cutlass::int4b_t, N, Round>`**。

<a id="type-a692f6a883b2b5-487080"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int4b_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6239)

<a id="type-76cf945cec793c"></a> **`NumericArrayConverter<float, cutlass::int4b_t, N, Round>`**。

<a id="type-76cf945cec793c-487080"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int4b_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6220)

<a id="type-334879fc709a92"></a> **`NumericArrayConverter<float, float_ue4m3_t, 2, Round>`**。

<a id="type-334879fc709a92-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3513)

<a id="type-334879fc709a92-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3514)

<a id="type-75d474f5622008"></a> **`NumericArrayConverter<float, float_ue4m3_t, 2, Round>`**。

<a id="type-75d474f5622008-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3532)

<a id="type-75d474f5622008-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3533)

<a id="type-07aa0f70d9545c"></a> **`NumericArrayConverter<float, float_ue4m3_t, 2, Round>`**。

<a id="type-07aa0f70d9545c-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3513)

<a id="type-07aa0f70d9545c-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3514)

<a id="type-16a5095d7d5180"></a> **`NumericArrayConverter<float, float_ue8m0_t, 2, Round>`**。

<a id="type-16a5095d7d5180-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3345)

<a id="type-16a5095d7d5180-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3346)

<a id="type-9bc50bcc4a6612"></a> **`NumericArrayConverter<float, float_ue8m0_t, 2, Round>`**。

<a id="type-9bc50bcc4a6612-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3364)

<a id="type-9bc50bcc4a6612-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3365)

<a id="type-6ae40011027919"></a> **`NumericArrayConverter<float, float_ue8m0_t, 2, Round>`**。

<a id="type-6ae40011027919-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3345)

<a id="type-6ae40011027919-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3346)

<a id="type-d1a78ffcc95105"></a> **`NumericArrayConverter<float, int8_t, N, Round>`**。

<a id="type-d1a78ffcc95105-d8e4eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5406)

<a id="type-36b4daff223d0b"></a> **`NumericArrayConverter<float, int8_t, N, Round>`**。

<a id="type-36b4daff223d0b-d8e4eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6356)

<a id="type-6a76a6bad544fe"></a> **`NumericArrayConverter<float, int8_t, N, Round>`**。

<a id="type-6a76a6bad544fe-d8e4eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int8_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6337)

<a id="type-e3f6f584854bbd"></a> **`NumericArrayConverter<float, uint8_t, N, Round>`**。

<a id="type-e3f6f584854bbd-1ceb50"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L5507)

<a id="type-8ad96d0f3c3792"></a> **`NumericArrayConverter<float, uint8_t, N, Round>`**。

<a id="type-8ad96d0f3c3792-1ceb50"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L6457)

<a id="type-30356b6e010582"></a> **`NumericArrayConverter<float, uint8_t, N, Round>`**。

<a id="type-30356b6e010582-1ceb50"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, uint8_t, Round>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L6438)

<a id="type-86d63a8d5a0711"></a> **`NumericArrayConverter<float_e2m1_t, float, 2, Round>`**。

<a id="type-86d63a8d5a0711-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3792)

<a id="type-86d63a8d5a0711-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3793)

<a id="type-56dd4312df9bbd"></a> **`NumericArrayConverter<float_e2m1_t, float, 2, Round>`**。

<a id="type-56dd4312df9bbd-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4440)

<a id="type-56dd4312df9bbd-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4441)

<a id="type-2f83c7e82f8f5a"></a> **`NumericArrayConverter<float_e2m1_t, float, 2, Round>`**。

<a id="type-2f83c7e82f8f5a-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4421)

<a id="type-2f83c7e82f8f5a-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4422)

<a id="type-c9f71584dd05b9"></a> **`NumericArrayConverter<float_e2m1_t, float, 4, Round>`**。

<a id="type-c9f71584dd05b9-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3893)

<a id="type-c9f71584dd05b9-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3894)

<a id="type-0b0ad93195de19"></a> **`NumericArrayConverter<float_e2m1_t, float, 4, Round>`**。

<a id="type-0b0ad93195de19-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4541)

<a id="type-0b0ad93195de19-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4542)

<a id="type-a0773bd44fdb2e"></a> **`NumericArrayConverter<float_e2m1_t, float, 4, Round>`**。

<a id="type-a0773bd44fdb2e-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4522)

<a id="type-a0773bd44fdb2e-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4523)

<a id="type-925de203d2a8be"></a> **`NumericArrayConverter<float_e2m1_t, float, 8, Round>`**。

<a id="type-925de203d2a8be-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3841)

<a id="type-925de203d2a8be-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3842)

<a id="type-046aaa8caecd4b"></a> **`NumericArrayConverter<float_e2m1_t, float, 8, Round>`**。

<a id="type-046aaa8caecd4b-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4489)

<a id="type-046aaa8caecd4b-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4490)

<a id="type-a12a04ef734c0e"></a> **`NumericArrayConverter<float_e2m1_t, float, 8, Round>`**。

<a id="type-a12a04ef734c0e-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4470)

<a id="type-a12a04ef734c0e-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4471)

<a id="type-240d53c6cf3e9f"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-240d53c6cf3e9f-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1855)

<a id="type-240d53c6cf3e9f-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1856)

<a id="type-3d62aa214e6a41"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-3d62aa214e6a41-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1862)

<a id="type-3d62aa214e6a41-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1863)

<a id="type-03fa9a93079d83"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-03fa9a93079d83-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1855)

<a id="type-03fa9a93079d83-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1856)

<a id="type-d770e72573910f"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::half_t, 2, Round>`**。

<a id="type-d770e72573910f-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1671)

<a id="type-d770e72573910f-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1672)

<a id="type-60f31089d01c41"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::half_t, 2, Round>`**。

<a id="type-60f31089d01c41-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1671)

<a id="type-60f31089d01c41-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1672)

<a id="type-4b35c0a794fa89"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::half_t, 2, Round>`**。

<a id="type-4b35c0a794fa89-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1671)

<a id="type-4b35c0a794fa89-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1672)

<a id="type-9d5224ed9947b4"></a> **`NumericArrayConverter<float_e4m3_t, float, 2, Round>`**。

<a id="type-9d5224ed9947b4-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1483)

<a id="type-9d5224ed9947b4-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1484)

<a id="type-99c1a246d18154"></a> **`NumericArrayConverter<float_e4m3_t, float, 2, Round>`**。

<a id="type-99c1a246d18154-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1483)

<a id="type-99c1a246d18154-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1484)

<a id="type-9c56cf289ae61d"></a> **`NumericArrayConverter<float_e4m3_t, float, 2, Round>`**。

<a id="type-9c56cf289ae61d-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1483)

<a id="type-9c56cf289ae61d-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1484)

<a id="type-14b070fe9d6974"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-14b070fe9d6974-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1946)

<a id="type-14b070fe9d6974-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1947)

<a id="type-d81e25b2c547ee"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-d81e25b2c547ee-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1953)

<a id="type-d81e25b2c547ee-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1954)

<a id="type-8a8f9566d9b7f6"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-8a8f9566d9b7f6-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1946)

<a id="type-8a8f9566d9b7f6-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1947)

<a id="type-31b9e0a40257b7"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::half_t, 2, Round>`**。

<a id="type-31b9e0a40257b7-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1760)

<a id="type-31b9e0a40257b7-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1761)

[返回PORTABLE conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
