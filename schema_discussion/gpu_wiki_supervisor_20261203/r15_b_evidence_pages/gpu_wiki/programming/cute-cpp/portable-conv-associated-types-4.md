# PORTABLE conv · 构建器与关联类型（4）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bb825cc52d960b"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::half_t, 2, Round>`**。

<a id="type-bb825cc52d960b-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1760)

<a id="type-bb825cc52d960b-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1761)

<a id="type-8e1c79a9123834"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::half_t, 2, Round>`**。

<a id="type-8e1c79a9123834-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1760)

<a id="type-8e1c79a9123834-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1761)

<a id="type-c75c4cf6869693"></a> **`NumericArrayConverter<float_e5m2_t, float, 2, Round>`**。

<a id="type-c75c4cf6869693-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1576)

<a id="type-c75c4cf6869693-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L1577)

<a id="type-1954486893bc4a"></a> **`NumericArrayConverter<float_e5m2_t, float, 2, Round>`**。

<a id="type-1954486893bc4a-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1576)

<a id="type-1954486893bc4a-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L1577)

<a id="type-8a8d252e20a667"></a> **`NumericArrayConverter<float_e5m2_t, float, 2, Round>`**。

<a id="type-8a8d252e20a667-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1576)

<a id="type-8a8d252e20a667-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L1577)

<a id="type-12f8a7da477c5d"></a> **`NumericArrayConverter<float_ue4m3_t, float, 2, Round>`**。

<a id="type-12f8a7da477c5d-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3562)

<a id="type-12f8a7da477c5d-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3563)

<a id="type-4cf1c6ad85330e"></a> **`NumericArrayConverter<float_ue4m3_t, float, 2, Round>`**。

<a id="type-4cf1c6ad85330e-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3581)

<a id="type-4cf1c6ad85330e-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3582)

<a id="type-bbeecaa471fdaa"></a> **`NumericArrayConverter<float_ue4m3_t, float, 2, Round>`**。

<a id="type-bbeecaa471fdaa-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3562)

<a id="type-bbeecaa471fdaa-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3563)

<a id="type-fe577efa710b9f"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-fe577efa710b9f-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3393)

<a id="type-fe577efa710b9f-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3394)

<a id="type-3d12cae8b3c17a"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-3d12cae8b3c17a-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3412)

<a id="type-3d12cae8b3c17a-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3413)

<a id="type-d6e2d17764b02d"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-d6e2d17764b02d-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3393)

<a id="type-d6e2d17764b02d-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3394)

<a id="type-5c01b5ba20e1b1"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_zero>`**。

<a id="type-5c01b5ba20e1b1-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3434)

<a id="type-5c01b5ba20e1b1-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3435)

<a id="type-e45e7782f3ab20"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_zero>`**。

<a id="type-e45e7782f3ab20-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3453)

<a id="type-e45e7782f3ab20-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3454)

<a id="type-a07e16129cf153"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_zero>`**。

<a id="type-a07e16129cf153-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3434)

<a id="type-a07e16129cf153-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3435)

<a id="type-191d1d6840809f"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, Round>`**。

<a id="type-191d1d6840809f-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3476)

<a id="type-191d1d6840809f-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3477)

<a id="type-1de215c8117100"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, Round>`**。

<a id="type-1de215c8117100-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3495)

<a id="type-1de215c8117100-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3496)

<a id="type-c766695fa1f1a6"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, Round>`**。

<a id="type-c766695fa1f1a6-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3476)

<a id="type-c766695fa1f1a6-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3477)

<a id="type-fbaa2b78e0ba03"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-fbaa2b78e0ba03-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2953)

<a id="type-fbaa2b78e0ba03-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2954)

<a id="type-dac423c036f593"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-dac423c036f593-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2960)

<a id="type-dac423c036f593-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2961)

<a id="type-dec98f1e53510d"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-dec98f1e53510d-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2953)

<a id="type-dec98f1e53510d-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2954)

<a id="type-495708f3692ab7"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-495708f3692ab7-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3053)

<a id="type-495708f3692ab7-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3054)

<a id="type-f6cb8bc1d225f2"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-f6cb8bc1d225f2-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3072)

<a id="type-f6cb8bc1d225f2-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3073)

<a id="type-90cf326bd65166"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-90cf326bd65166-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3053)

<a id="type-90cf326bd65166-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3054)

<a id="type-3f10f183c82e16"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e2m3_unpack8bits_t, float, Round>`**。

<a id="type-3f10f183c82e16-6c2b92"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2424)

<a id="type-3f10f183c82e16-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2425)

<a id="type-7e15039f229ac8"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e2m3_unpack8bits_t, float, Round>`**。

<a id="type-7e15039f229ac8-6c2b92"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2431)

<a id="type-7e15039f229ac8-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2432)

<a id="type-bf7f7e4fbc5096"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e2m3_unpack8bits_t, float, Round>`**。

<a id="type-bf7f7e4fbc5096-6c2b92"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2424)

<a id="type-bf7f7e4fbc5096-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2425)

<a id="type-3220ecd778642c"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e3m2_unpack8bits_t, float, Round>`**。

<a id="type-3220ecd778642c-4ede26"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2533)

<a id="type-3220ecd778642c-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2534)

<a id="type-acd24930a9b023"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e3m2_unpack8bits_t, float, Round>`**。

<a id="type-acd24930a9b023-4ede26"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2540)

<a id="type-acd24930a9b023-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2541)

<a id="type-dd0735c65c919c"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e3m2_unpack8bits_t, float, Round>`**。

<a id="type-dd0735c65c919c-4ede26"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2533)

<a id="type-dd0735c65c919c-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2534)

<a id="type-095cdc008638be"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-095cdc008638be-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2753)

<a id="type-095cdc008638be-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2754)

<a id="type-902dcdee78e496"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-902dcdee78e496-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2760)

<a id="type-902dcdee78e496-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2761)

<a id="type-8eef13f6eb1fda"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-8eef13f6eb1fda-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2753)

<a id="type-8eef13f6eb1fda-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2754)

<a id="type-4f7cddf53d17b5"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-4f7cddf53d17b5-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2853)

<a id="type-4f7cddf53d17b5-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2854)

<a id="type-04cb679fa42396"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-04cb679fa42396-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2860)

<a id="type-04cb679fa42396-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2861)

<a id="type-4f0583f5e4d05b"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-4f0583f5e4d05b-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2853)

<a id="type-4f0583f5e4d05b-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2854)

<a id="type-b95b60c0ed9595"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e2m3_unpack8bits_t, Round>`**。

<a id="type-b95b60c0ed9595-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2472)

<a id="type-b95b60c0ed9595-79bebd"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2473)

<a id="type-f321985a21e027"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e2m3_unpack8bits_t, Round>`**。

<a id="type-f321985a21e027-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2479)

<a id="type-f321985a21e027-79bebd"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2480)

<a id="type-d3cae342f7deed"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e2m3_unpack8bits_t, Round>`**。

<a id="type-d3cae342f7deed-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2472)

<a id="type-d3cae342f7deed-79bebd"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2473)

<a id="type-aae68012a148bd"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e3m2_unpack8bits_t, Round>`**。

<a id="type-aae68012a148bd-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2582)

<a id="type-aae68012a148bd-9b46ba"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2583)

<a id="type-79cedd9041ef37"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e3m2_unpack8bits_t, Round>`**。

<a id="type-79cedd9041ef37-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2589)

<a id="type-79cedd9041ef37-9b46ba"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2590)

<a id="type-7899aaef86c86b"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e3m2_unpack8bits_t, Round>`**。

<a id="type-7899aaef86c86b-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2582)

<a id="type-7899aaef86c86b-9b46ba"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2583)

<a id="type-430ac21a23dfeb"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e4m3_t, Round>`**。

<a id="type-430ac21a23dfeb-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2035)

<a id="type-430ac21a23dfeb-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2036)

<a id="type-45964f56e081d4"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e4m3_t, Round>`**。

<a id="type-45964f56e081d4-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2042)

<a id="type-45964f56e081d4-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2043)

<a id="type-d1713a4631e62f"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e4m3_t, Round>`**。

<a id="type-d1713a4631e62f-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2035)

<a id="type-d1713a4631e62f-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2036)

<a id="type-4cc0ff060ada8a"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e5m2_t, Round>`**。

<a id="type-4cc0ff060ada8a-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2644)

<a id="type-4cc0ff060ada8a-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2645)

<a id="type-d931865071a084"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e5m2_t, Round>`**。

<a id="type-d931865071a084-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2651)

<a id="type-d931865071a084-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2652)

<a id="type-6624e64c9e862e"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e5m2_t, Round>`**。

<a id="type-6624e64c9e862e-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2644)

<a id="type-6624e64c9e862e-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2645)

<a id="type-6a141cc83a862b"></a> **`NumericArrayConverterPacked4Element<float, float_ue4m3_t, Round>`**。

<a id="type-6a141cc83a862b-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2139)

<a id="type-6a141cc83a862b-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2140)

<a id="type-15ca6f8de9f15e"></a> **`NumericArrayConverterPacked4Element<float, float_ue4m3_t, Round>`**。

<a id="type-15ca6f8de9f15e-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2146)

<a id="type-15ca6f8de9f15e-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2147)

<a id="type-c875b63c5a83b7"></a> **`NumericArrayConverterPacked4Element<float, float_ue4m3_t, Round>`**。

<a id="type-c875b63c5a83b7-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2139)

<a id="type-c875b63c5a83b7-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2140)

<a id="type-6005044bdc108c"></a> **`NumericArrayConverterPacked4Element<float, float_ue8m0_t, Round>`**。

<a id="type-6005044bdc108c-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2248)

<a id="type-6005044bdc108c-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2249)

<a id="type-5403a2ed560503"></a> **`NumericArrayConverterPacked4Element<float, float_ue8m0_t, Round>`**。

<a id="type-5403a2ed560503-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2255)

<a id="type-5403a2ed560503-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2256)

<a id="type-fb82785476b50a"></a> **`NumericArrayConverterPacked4Element<float, float_ue8m0_t, Round>`**。

<a id="type-fb82785476b50a-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2248)

<a id="type-fb82785476b50a-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2249)

<a id="type-89bde8dc173945"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::bfloat16_t, Round>`**。

<a id="type-89bde8dc173945-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3001)

<a id="type-89bde8dc173945-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3002)

<a id="type-fac39b723f53b2"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::bfloat16_t, Round>`**。

<a id="type-fac39b723f53b2-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3020)

<a id="type-fac39b723f53b2-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3021)

<a id="type-a3f69a74004c67"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::bfloat16_t, Round>`**。

<a id="type-a3f69a74004c67-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3001)

<a id="type-a3f69a74004c67-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3002)

<a id="type-fc3436163b79df"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-fc3436163b79df-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3153)

<a id="type-fc3436163b79df-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3154)

<a id="type-8c04eacfd50b65"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-8c04eacfd50b65-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3172)

<a id="type-8c04eacfd50b65-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3173)

<a id="type-af3364e593a6a3"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-af3364e593a6a3-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3153)

<a id="type-af3364e593a6a3-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3154)

<a id="type-34487d5130d51c"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::half_t, Round>`**。

<a id="type-34487d5130d51c-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2798)

<a id="type-34487d5130d51c-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2799)

<a id="type-f04ec37079ad59"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::half_t, Round>`**。

<a id="type-f04ec37079ad59-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2805)

<a id="type-f04ec37079ad59-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2806)

<a id="type-1abf89196a8f6d"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::half_t, Round>`**。

<a id="type-1abf89196a8f6d-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2798)

<a id="type-1abf89196a8f6d-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2799)

<a id="type-4574c20df356e6"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, float, Round>`**。

<a id="type-4574c20df356e6-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2090)

<a id="type-4574c20df356e6-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2091)

<a id="type-9d157e79c88588"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, float, Round>`**。

<a id="type-9d157e79c88588-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2097)

<a id="type-9d157e79c88588-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2098)

<a id="type-ff1c617593c07e"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, float, Round>`**。

<a id="type-ff1c617593c07e-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2090)

<a id="type-ff1c617593c07e-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2091)

<a id="type-8f214dec041381"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::bfloat16_t, Round>`**。

<a id="type-8f214dec041381-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3101)

<a id="type-8f214dec041381-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3102)

<a id="type-28df5d026dc93b"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::bfloat16_t, Round>`**。

<a id="type-28df5d026dc93b-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3120)

<a id="type-28df5d026dc93b-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3121)

<a id="type-2104448b0d2fef"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::bfloat16_t, Round>`**。

<a id="type-2104448b0d2fef-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3101)

<a id="type-2104448b0d2fef-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3102)

<a id="type-070193db7d5e79"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-070193db7d5e79-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3184)

<a id="type-070193db7d5e79-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L3185)

<a id="type-ae6d7cb1a13eb6"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-ae6d7cb1a13eb6-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3203)

<a id="type-ae6d7cb1a13eb6-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L3204)

<a id="type-8305a09e34b113"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-8305a09e34b113-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3184)

<a id="type-8305a09e34b113-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L3185)

<a id="type-1e71157fb3d055"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::half_t, Round>`**。

<a id="type-1e71157fb3d055-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2898)

<a id="type-1e71157fb3d055-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2899)

<a id="type-f06dfb0ad184f2"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::half_t, Round>`**。

<a id="type-f06dfb0ad184f2-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2905)

<a id="type-f06dfb0ad184f2-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L2906)

<a id="type-0e98d569678f25"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::half_t, Round>`**。

<a id="type-0e98d569678f25-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2898)

<a id="type-0e98d569678f25-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L2899)

<a id="type-95dc7626fe4a81"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, float, Round>`**。

<a id="type-95dc7626fe4a81-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2699)

<a id="type-95dc7626fe4a81-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L2700)

[返回PORTABLE conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
