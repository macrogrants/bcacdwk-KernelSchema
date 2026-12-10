# PORTABLE gemm · 构建器与关联类型（19）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-5e78f1c6060971"></a> **`NumericArrayConverter<float, int8_t, N, Round>`**。

<a id="type-5e78f1c6060971-d8e4eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5290)

<a id="type-12ceca8d85b4f2"></a> **`NumericArrayConverter<float, int8_t, N, Round>`**。

<a id="type-12ceca8d85b4f2-d8e4eb"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, int8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5406)

<a id="type-dda6abad8734d3"></a> **`NumericArrayConverter<float, uint8_t, N, Round>`**。

<a id="type-dda6abad8734d3-1ceb50"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, uint8_t, Round>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2904)

<a id="type-aba338a6c9744e"></a> **`NumericArrayConverter<float, uint8_t, N, Round>`**。

<a id="type-aba338a6c9744e-1ceb50"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L5391)

<a id="type-eb72772aa43b0b"></a> **`NumericArrayConverter<float, uint8_t, N, Round>`**。

<a id="type-eb72772aa43b0b-1ceb50"></a> 标量转换 `ScalarConverter` 在此特化采用 `NumericConverter<float, uint8_t, Round>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L5507)

<a id="type-bce9bebcd6840e"></a> **`NumericArrayConverter<float_e2m1_t, float, 2, Round>`**。

<a id="type-bce9bebcd6840e-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3792)

<a id="type-bce9bebcd6840e-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3793)

<a id="type-e0ed95a250a131"></a> **`NumericArrayConverter<float_e2m1_t, float, 2, Round>`**。

<a id="type-e0ed95a250a131-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3792)

<a id="type-e0ed95a250a131-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3793)

<a id="type-f11cfe86e49859"></a> **`NumericArrayConverter<float_e2m1_t, float, 4, Round>`**。

<a id="type-f11cfe86e49859-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3893)

<a id="type-f11cfe86e49859-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3894)

<a id="type-95d4f1c4ce4036"></a> **`NumericArrayConverter<float_e2m1_t, float, 4, Round>`**。

<a id="type-95d4f1c4ce4036-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3893)

<a id="type-95d4f1c4ce4036-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3894)

<a id="type-be1124a3de9bdf"></a> **`NumericArrayConverter<float_e2m1_t, float, 8, Round>`**。

<a id="type-be1124a3de9bdf-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3841)

<a id="type-be1124a3de9bdf-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3842)

<a id="type-33182dce88c6ce"></a> **`NumericArrayConverter<float_e2m1_t, float, 8, Round>`**。

<a id="type-33182dce88c6ce-36bf3d"></a> 元素表示 `result_element` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3841)

<a id="type-33182dce88c6ce-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3842)

<a id="type-fe837d3ede4cca"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-fe837d3ede4cca-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1855)

<a id="type-fe837d3ede4cca-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1856)

<a id="type-fa9b17eaee5523"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-fa9b17eaee5523-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1855)

<a id="type-fa9b17eaee5523-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1856)

<a id="type-c3773393079f4d"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::half_t, 2, Round>`**。

<a id="type-c3773393079f4d-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1671)

<a id="type-c3773393079f4d-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1672)

<a id="type-fe3567b7574885"></a> **`NumericArrayConverter<float_e4m3_t, cutlass::half_t, 2, Round>`**。

<a id="type-fe3567b7574885-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1671)

<a id="type-fe3567b7574885-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1672)

<a id="type-aa5f731bb994e2"></a> **`NumericArrayConverter<float_e4m3_t, float, 2, Round>`**。

<a id="type-aa5f731bb994e2-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1370)

<a id="type-aa5f731bb994e2-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1371)

<a id="type-74c9185ff9edf6"></a> **`NumericArrayConverter<float_e4m3_t, float, 2, Round>`**。

<a id="type-74c9185ff9edf6-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1483)

<a id="type-74c9185ff9edf6-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1484)

<a id="type-9abdd905f879d5"></a> **`NumericArrayConverter<float_e4m3_t, float, 2, Round>`**。

<a id="type-9abdd905f879d5-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1483)

<a id="type-9abdd905f879d5-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1484)

<a id="type-1404a955a2dfaa"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-1404a955a2dfaa-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1946)

<a id="type-1404a955a2dfaa-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1947)

<a id="type-e2b5f7e49f7f6f"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::bfloat16_t, 2, Round>`**。

<a id="type-e2b5f7e49f7f6f-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1946)

<a id="type-e2b5f7e49f7f6f-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1947)

<a id="type-ee5215ed3d8b86"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::half_t, 2, Round>`**。

<a id="type-ee5215ed3d8b86-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1760)

<a id="type-ee5215ed3d8b86-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1761)

<a id="type-228462fc889067"></a> **`NumericArrayConverter<float_e5m2_t, cutlass::half_t, 2, Round>`**。

<a id="type-228462fc889067-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1760)

<a id="type-228462fc889067-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1761)

<a id="type-0b63d3fc9c5e3b"></a> **`NumericArrayConverter<float_e5m2_t, float, 2, Round>`**。

<a id="type-0b63d3fc9c5e3b-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1576)

<a id="type-0b63d3fc9c5e3b-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L1577)

<a id="type-70e39639090163"></a> **`NumericArrayConverter<float_e5m2_t, float, 2, Round>`**。

<a id="type-70e39639090163-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1576)

<a id="type-70e39639090163-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L1577)

<a id="type-9da31492d7fa3d"></a> **`NumericArrayConverter<float_ue4m3_t, float, 2, Round>`**。

<a id="type-9da31492d7fa3d-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3562)

<a id="type-9da31492d7fa3d-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3563)

<a id="type-4b140598dff3dc"></a> **`NumericArrayConverter<float_ue4m3_t, float, 2, Round>`**。

<a id="type-4b140598dff3dc-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3562)

<a id="type-4b140598dff3dc-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3563)

<a id="type-cc6bdf24028c27"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-cc6bdf24028c27-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3393)

<a id="type-cc6bdf24028c27-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3394)

<a id="type-04a66b3db83df9"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-04a66b3db83df9-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3393)

<a id="type-04a66b3db83df9-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3394)

<a id="type-8fa8ea2c660fd3"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_zero>`**。

<a id="type-8fa8ea2c660fd3-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3434)

<a id="type-8fa8ea2c660fd3-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3435)

<a id="type-e4087d9b656aa0"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, FloatRoundStyle::round_toward_zero>`**。

<a id="type-e4087d9b656aa0-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3434)

<a id="type-e4087d9b656aa0-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3435)

<a id="type-7cd8048091f834"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, Round>`**。

<a id="type-7cd8048091f834-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3476)

<a id="type-7cd8048091f834-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3477)

<a id="type-55cfb692d16d1f"></a> **`NumericArrayConverter<float_ue8m0_t, float, 2, Round>`**。

<a id="type-55cfb692d16d1f-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3476)

<a id="type-55cfb692d16d1f-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3477)

<a id="type-1bda6ed3b277a4"></a> **`NumericArrayConverterPacked4Element<bfloat16_t, float_e4m3_t, Round>`**。

<a id="type-1bda6ed3b277a4-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1923)

<a id="type-1bda6ed3b277a4-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1924)

<a id="type-97d891ba256d06"></a> **`NumericArrayConverterPacked4Element<bfloat16_t, float_e5m2_t, Round>`**。

<a id="type-97d891ba256d06-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2023)

<a id="type-97d891ba256d06-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2024)

<a id="type-a3bbde9ab5f0f5"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-a3bbde9ab5f0f5-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2953)

<a id="type-a3bbde9ab5f0f5-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2954)

<a id="type-f7ccd2a2441b7e"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-f7ccd2a2441b7e-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2953)

<a id="type-f7ccd2a2441b7e-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2954)

<a id="type-ad72afa0b9c11f"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-ad72afa0b9c11f-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3053)

<a id="type-ad72afa0b9c11f-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3054)

<a id="type-228474423efffa"></a> **`NumericArrayConverterPacked4Element<cutlass::bfloat16_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-228474423efffa-43d385"></a> 元素表示 `result_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3053)

<a id="type-228474423efffa-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3054)

<a id="type-e9173972584be3"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e2m3_unpack8bits_t, float, Round>`**。

<a id="type-e9173972584be3-6c2b92"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2424)

<a id="type-e9173972584be3-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2425)

<a id="type-379e6f6f04bcde"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e2m3_unpack8bits_t, float, Round>`**。

<a id="type-379e6f6f04bcde-6c2b92"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2424)

<a id="type-379e6f6f04bcde-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2425)

<a id="type-9b184e1792a5c3"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e3m2_unpack8bits_t, float, Round>`**。

<a id="type-9b184e1792a5c3-4ede26"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2533)

<a id="type-9b184e1792a5c3-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2534)

<a id="type-a03314a9076a0b"></a> **`NumericArrayConverterPacked4Element<cutlass::detail::float_e3m2_unpack8bits_t, float, Round>`**。

<a id="type-a03314a9076a0b-4ede26"></a> 元素表示 `result_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2533)

<a id="type-a03314a9076a0b-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2534)

<a id="type-3ed55048534746"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-3ed55048534746-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2753)

<a id="type-3ed55048534746-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2754)

<a id="type-4eeb34ec87fe49"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-4eeb34ec87fe49-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2753)

<a id="type-4eeb34ec87fe49-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2754)

<a id="type-596145611a5621"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-596145611a5621-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2853)

<a id="type-596145611a5621-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2854)

<a id="type-745407ab76a680"></a> **`NumericArrayConverterPacked4Element<cutlass::half_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-745407ab76a680-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2853)

<a id="type-745407ab76a680-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2854)

<a id="type-1df5801ae91b6d"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e2m3_unpack8bits_t, Round>`**。

<a id="type-1df5801ae91b6d-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2472)

<a id="type-1df5801ae91b6d-79bebd"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2473)

<a id="type-da5c32a531b4a3"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e2m3_unpack8bits_t, Round>`**。

<a id="type-da5c32a531b4a3-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2472)

<a id="type-da5c32a531b4a3-79bebd"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e2m3_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2473)

<a id="type-709814f370c4fe"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e3m2_unpack8bits_t, Round>`**。

<a id="type-709814f370c4fe-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2582)

<a id="type-709814f370c4fe-9b46ba"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2583)

<a id="type-601cc848ea157e"></a> **`NumericArrayConverterPacked4Element<float, cutlass::detail::float_e3m2_unpack8bits_t, Round>`**。

<a id="type-601cc848ea157e-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2582)

<a id="type-601cc848ea157e-9b46ba"></a> 元素表示 `source_element` 在此特化采用 `detail::float_e3m2_unpack8bits_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2583)

<a id="type-b23834e79e48a7"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e4m3_t, Round>`**。

<a id="type-b23834e79e48a7-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2035)

<a id="type-b23834e79e48a7-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2036)

<a id="type-83914d17a14b8d"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e4m3_t, Round>`**。

<a id="type-83914d17a14b8d-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2035)

<a id="type-83914d17a14b8d-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2036)

<a id="type-2d28143eadf690"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e5m2_t, Round>`**。

<a id="type-2d28143eadf690-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2644)

<a id="type-2d28143eadf690-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2645)

<a id="type-387dad6d1e9d94"></a> **`NumericArrayConverterPacked4Element<float, cutlass::float_e5m2_t, Round>`**。

<a id="type-387dad6d1e9d94-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2644)

<a id="type-387dad6d1e9d94-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2645)

<a id="type-8ae7f882174bb8"></a> **`NumericArrayConverterPacked4Element<float, float_e4m3_t, Round>`**。

<a id="type-8ae7f882174bb8-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1505)

<a id="type-8ae7f882174bb8-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1506)

<a id="type-faae8625b6dc34"></a> **`NumericArrayConverterPacked4Element<float, float_e5m2_t, Round>`**。

<a id="type-faae8625b6dc34-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1614)

<a id="type-faae8625b6dc34-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1615)

<a id="type-de1b8177dee206"></a> **`NumericArrayConverterPacked4Element<float, float_ue4m3_t, Round>`**。

<a id="type-de1b8177dee206-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2139)

<a id="type-de1b8177dee206-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2140)

<a id="type-91cf23df87354f"></a> **`NumericArrayConverterPacked4Element<float, float_ue4m3_t, Round>`**。

<a id="type-91cf23df87354f-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2139)

<a id="type-91cf23df87354f-415714"></a> 元素表示 `source_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2140)

<a id="type-9a6b3f7bc3b843"></a> **`NumericArrayConverterPacked4Element<float, float_ue8m0_t, Round>`**。

<a id="type-9a6b3f7bc3b843-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2248)

<a id="type-9a6b3f7bc3b843-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2249)

<a id="type-c389cca674daeb"></a> **`NumericArrayConverterPacked4Element<float, float_ue8m0_t, Round>`**。

<a id="type-c389cca674daeb-a4bed3"></a> 元素表示 `result_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2248)

<a id="type-c389cca674daeb-cd268c"></a> 元素表示 `source_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2249)

<a id="type-18027a16424000"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, bfloat16_t, Round>`**。

<a id="type-18027a16424000-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1971)

<a id="type-18027a16424000-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1972)

<a id="type-22be582be007c1"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::bfloat16_t, Round>`**。

<a id="type-22be582be007c1-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3001)

<a id="type-22be582be007c1-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3002)

<a id="type-072df63bb2ecab"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::bfloat16_t, Round>`**。

<a id="type-072df63bb2ecab-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3001)

<a id="type-072df63bb2ecab-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3002)

<a id="type-2a256042b1d061"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-2a256042b1d061-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3153)

<a id="type-2a256042b1d061-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3154)

<a id="type-5c3db85c17cfe8"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::float_e5m2_t, Round>`**。

<a id="type-5c3db85c17cfe8-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3153)

<a id="type-5c3db85c17cfe8-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3154)

<a id="type-2a07204b2efd63"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::half_t, Round>`**。

<a id="type-2a07204b2efd63-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2798)

<a id="type-2a07204b2efd63-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2799)

<a id="type-cc514b3cd65eeb"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, cutlass::half_t, Round>`**。

<a id="type-cc514b3cd65eeb-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2798)

<a id="type-cc514b3cd65eeb-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2799)

<a id="type-b5dd9c14282ace"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, float, Round>`**。

<a id="type-b5dd9c14282ace-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1560)

<a id="type-b5dd9c14282ace-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1561)

<a id="type-c6b6836007fc04"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, float, Round>`**。

<a id="type-c6b6836007fc04-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2090)

<a id="type-c6b6836007fc04-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2091)

<a id="type-21a504b8734eac"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, float, Round>`**。

<a id="type-21a504b8734eac-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2090)

<a id="type-21a504b8734eac-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2091)

<a id="type-3cb9ba39722732"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, float_e5m2_t, Round>`**。

<a id="type-3cb9ba39722732-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2123)

<a id="type-3cb9ba39722732-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2124)

<a id="type-c8e707c5282ce7"></a> **`NumericArrayConverterPacked4Element<float_e4m3_t, half_t, Round>`**。

<a id="type-c8e707c5282ce7-ca5eb3"></a> 元素表示 `result_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1768)

<a id="type-c8e707c5282ce7-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1769)

<a id="type-ba8728eba7acc9"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, bfloat16_t, Round>`**。

<a id="type-ba8728eba7acc9-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2071)

<a id="type-ba8728eba7acc9-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2072)

<a id="type-1868937f0bff33"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::bfloat16_t, Round>`**。

<a id="type-1868937f0bff33-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3101)

<a id="type-1868937f0bff33-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3102)

<a id="type-7be9a45972a1e7"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::bfloat16_t, Round>`**。

<a id="type-7be9a45972a1e7-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3101)

<a id="type-7be9a45972a1e7-8fa099"></a> 元素表示 `source_element` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3102)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
