# PORTABLE gemm · 构建器与关联类型（20）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-4bde51214b8bd5"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-4bde51214b8bd5-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3184)

<a id="type-4bde51214b8bd5-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3185)

<a id="type-f8c68bffc049a5"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::float_e4m3_t, Round>`**。

<a id="type-f8c68bffc049a5-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3184)

<a id="type-f8c68bffc049a5-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3185)

<a id="type-842763d1e5b381"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::half_t, Round>`**。

<a id="type-842763d1e5b381-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2898)

<a id="type-842763d1e5b381-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2899)

<a id="type-54e264bf76d485"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, cutlass::half_t, Round>`**。

<a id="type-54e264bf76d485-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2898)

<a id="type-54e264bf76d485-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2899)

<a id="type-b38c8004fc8c99"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, float, Round>`**。

<a id="type-b38c8004fc8c99-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1669)

<a id="type-b38c8004fc8c99-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1670)

<a id="type-b84658cfa7d0b4"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, float, Round>`**。

<a id="type-b84658cfa7d0b4-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2699)

<a id="type-b84658cfa7d0b4-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2700)

<a id="type-201aad6ec732c2"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, float, Round>`**。

<a id="type-201aad6ec732c2-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2699)

<a id="type-201aad6ec732c2-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2700)

<a id="type-c66d338972ac05"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, float_e4m3_t, Round>`**。

<a id="type-c66d338972ac05-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2154)

<a id="type-c66d338972ac05-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2155)

<a id="type-6ea58247a42bf6"></a> **`NumericArrayConverterPacked4Element<float_e5m2_t, half_t, Round>`**。

<a id="type-6ea58247a42bf6-9e4d53"></a> 元素表示 `result_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1868)

<a id="type-6ea58247a42bf6-3ddff8"></a> 元素表示 `source_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1869)

<a id="type-c4799b7af63cd0"></a> **`NumericArrayConverterPacked4Element<float_ue4m3_t, float, Round>`**。

<a id="type-c4799b7af63cd0-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2194)

<a id="type-c4799b7af63cd0-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2195)

<a id="type-4670aa6ed04d8d"></a> **`NumericArrayConverterPacked4Element<float_ue4m3_t, float, Round>`**。

<a id="type-4670aa6ed04d8d-65f6f6"></a> 元素表示 `result_element` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2194)

<a id="type-4670aa6ed04d8d-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2195)

<a id="type-210b4fa0049800"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-210b4fa0049800-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2303)

<a id="type-210b4fa0049800-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2304)

<a id="type-e5fb89b8f718fb"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_infinity>`**。

<a id="type-e5fb89b8f718fb-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2303)

<a id="type-e5fb89b8f718fb-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2304)

<a id="type-00763f57bd155e"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_zero>`**。

<a id="type-00763f57bd155e-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2347)

<a id="type-00763f57bd155e-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2348)

<a id="type-b866ce13f5e189"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, FloatRoundStyle::round_toward_zero>`**。

<a id="type-b866ce13f5e189-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2347)

<a id="type-b866ce13f5e189-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2348)

<a id="type-bacfbf9b8e7ae7"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, Round>`**。

<a id="type-bacfbf9b8e7ae7-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2393)

<a id="type-bacfbf9b8e7ae7-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L2394)

<a id="type-00165f08ac3347"></a> **`NumericArrayConverterPacked4Element<float_ue8m0_t, float, Round>`**。

<a id="type-00165f08ac3347-39d56f"></a> 元素表示 `result_element` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2393)

<a id="type-00165f08ac3347-fb420a"></a> 元素表示 `source_element` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L2394)

<a id="type-6e58e99a8faf26"></a> **`NumericArrayConverterPacked4Element<half_t, float_e4m3_t, Round>`**。

<a id="type-6e58e99a8faf26-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1723)

<a id="type-6e58e99a8faf26-2324c3"></a> 元素表示 `source_element` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1724)

<a id="type-ce239cd3006cb6"></a> **`NumericArrayConverterPacked4Element<half_t, float_e5m2_t, Round>`**。

<a id="type-ce239cd3006cb6-606098"></a> 元素表示 `result_element` 在此特化采用 `half_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1823)

<a id="type-ce239cd3006cb6-d6ddf4"></a> 元素表示 `source_element` 在此特化采用 `float_e5m2_t`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L1824)

<a id="type-597195b3564622"></a> **`OperationProfiler`**。

<a id="type-597195b3564622-dab6ee"></a> 运算类型 `OperationProfilerVector` 在此特化采用 `std::vector<std::unique_ptr<OperationProfiler>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/operation_profiler.h#L280)

<a id="type-3c58c63c57ada4"></a> **`Options`**。

<a id="type-3c58c63c57ada4-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L189)

<a id="type-3c58c63c57ada4-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L190)

<a id="type-3c58c63c57ada4-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L191)

<a id="type-3c58c63c57ada4-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L197)

<a id="type-3c58c63c57ada4-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L198)

<a id="type-3c58c63c57ada4-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L199)

<a id="type-3c58c63c57ada4-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L202)

<a id="type-3c58c63c57ada4-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L208)

<a id="type-3c58c63c57ada4-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L211)

<a id="type-3c58c63c57ada4-4231a6"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L213)

<a id="type-3c58c63c57ada4-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L224)

<a id="type-d879fca31fec75"></a> **`Options`**。

<a id="type-d879fca31fec75-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L171)

<a id="type-d879fca31fec75-c0d3ba"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L172)

<a id="type-d879fca31fec75-1c7ae1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L173)

<a id="type-d879fca31fec75-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L178)

<a id="type-d879fca31fec75-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L179)

<a id="type-d879fca31fec75-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L180)

<a id="type-d879fca31fec75-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L183)

<a id="type-d879fca31fec75-ec2d71"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L189)

<a id="type-d879fca31fec75-d9c580"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L192)

<a id="type-d879fca31fec75-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L194)

<a id="type-d879fca31fec75-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L200)

<a id="type-2bc24313dda09d"></a> **`Options`**。

<a id="type-2bc24313dda09d-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L205)

<a id="type-2bc24313dda09d-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L206)

<a id="type-2bc24313dda09d-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L207)

<a id="type-2bc24313dda09d-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L210)

<a id="type-2bc24313dda09d-24bbc8"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 64×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L216)

<a id="type-2bc24313dda09d-195c66"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 32×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L219)

<a id="type-2bc24313dda09d-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L221)

<a id="type-2bc24313dda09d-bf6982"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< complex<float>, 1, complex<float>, complex<float>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L227)

<a id="type-5d63db77990a32"></a> **`Options`**。

<a id="type-5d63db77990a32-574de7"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L171)

<a id="type-5d63db77990a32-503a25"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L173)

<a id="type-5d63db77990a32-67113a"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L174)

<a id="type-5d63db77990a32-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L179)

<a id="type-5d63db77990a32-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L180)

<a id="type-5d63db77990a32-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L181)

<a id="type-5d63db77990a32-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L184)

<a id="type-5d63db77990a32-bb3c29"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 64×64×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L190)

<a id="type-5d63db77990a32-85be54"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 32×16×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L193)

<a id="type-5d63db77990a32-24e3ae"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L195)

<a id="type-5d63db77990a32-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/21_quaternion_gemm/quaternion_gemm.cu#L201)

<a id="type-2c4a1c32079672"></a> **`Options`**。

<a id="type-2c4a1c32079672-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L205)

<a id="type-2c4a1c32079672-65c1cc"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L206)

<a id="type-2c4a1c32079672-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L207)

<a id="type-2c4a1c32079672-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L210)

<a id="type-2c4a1c32079672-24bbc8"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 64×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L216)

<a id="type-2c4a1c32079672-195c66"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 32×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L219)

<a id="type-2c4a1c32079672-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L221)

<a id="type-2c4a1c32079672-bf6982"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< complex<float>, 1, complex<float>, complex<float>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/29_ampere_3xtf32_fast_accurate_tensorop_complex_gemm/29_3xtf32_complex_gemm.cu#L227)

<a id="type-e8863d8a46def2"></a> **`Options`**。

<a id="type-e8863d8a46def2-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L172)

<a id="type-e8863d8a46def2-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L173)

<a id="type-e8863d8a46def2-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L174)

<a id="type-e8863d8a46def2-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L182)

<a id="type-e8863d8a46def2-6cb67c"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L188)

<a id="type-e8863d8a46def2-44cf7e"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L191)

<a id="type-e8863d8a46def2-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L193)

<a id="type-e8863d8a46def2-98576b"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< float, 128 / sizeof_bits<float>::value, float, float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/33_ampere_3xtf32_tensorop_symm/ampere_3xtf32_tensorop_symm.cu#L199)

<a id="type-3b31f88b60f034"></a> **`Options`**。

<a id="type-3b31f88b60f034-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L171)

<a id="type-3b31f88b60f034-c0d3ba"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L172)

<a id="type-3b31f88b60f034-1c7ae1"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L173)

<a id="type-3b31f88b60f034-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L178)

<a id="type-3b31f88b60f034-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L179)

<a id="type-3b31f88b60f034-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L180)

<a id="type-3b31f88b60f034-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L183)

<a id="type-3b31f88b60f034-ec2d71"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L189)

<a id="type-3b31f88b60f034-d9c580"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L192)

<a id="type-3b31f88b60f034-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L194)

<a id="type-3b31f88b60f034-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/14_ampere_tf32_tensorop_gemm/ampere_tf32_tensorop_gemm.cu#L200)

<a id="type-946b258c356ca8"></a> **`Options`**。

<a id="type-946b258c356ca8-fb5dc5"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L189)

<a id="type-946b258c356ca8-574890"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L190)

<a id="type-946b258c356ca8-668695"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L191)

<a id="type-946b258c356ca8-1ddf87"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L197)

<a id="type-946b258c356ca8-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L198)

<a id="type-946b258c356ca8-7c4768"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L199)

<a id="type-946b258c356ca8-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L202)

<a id="type-946b258c356ca8-a5942f"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L208)

<a id="type-946b258c356ca8-d0be5b"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×64×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L211)

<a id="type-946b258c356ca8-4231a6"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L213)

<a id="type-946b258c356ca8-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/36_gather_scatter_fusion/gather_scatter_fusion.cu#L224)

<a id="type-953ed923582830"></a> **`Options`**。

<a id="type-953ed923582830-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L242)

<a id="type-953ed923582830-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L243)

<a id="type-953ed923582830-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L244)

<a id="type-953ed923582830-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L247)

<a id="type-953ed923582830-6cb67c"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L253)

<a id="type-953ed923582830-44cf7e"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L256)

<a id="type-953ed923582830-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L258)

<a id="type-953ed923582830-98576b"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< float, 128 / sizeof_bits<float>::value, float, float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L264)

<a id="type-d519968c2f1a9e"></a> **`Options`**。

<a id="type-d519968c2f1a9e-574de7"></a> 元素或操作数表示 `ElementComputeEpilogue` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L171)

<a id="type-d519968c2f1a9e-503a25"></a> 元素或操作数表示 `ElementInputA` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L173)

<a id="type-d519968c2f1a9e-67113a"></a> 元素或操作数表示 `ElementInputB` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L174)

<a id="type-d519968c2f1a9e-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L179)

<a id="type-d519968c2f1a9e-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L180)

<a id="type-d519968c2f1a9e-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L181)

<a id="type-d519968c2f1a9e-9bf842"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassSimt`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L184)

<a id="type-d519968c2f1a9e-bb3c29"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 64×64×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L190)

<a id="type-d519968c2f1a9e-85be54"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 32×16×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L193)

<a id="type-d519968c2f1a9e-24e3ae"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L195)

<a id="type-d519968c2f1a9e-f33acb"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< ElementOutput, 128 / sizeof_bits<ElementOutput>::value, ElementAccumulator, ElementComputeEpilogue>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/21_quaternion_gemm/quaternion_gemm.cu#L201)

<a id="type-7ae8bd4d1c83fe"></a> **`Options`**。

<a id="type-7ae8bd4d1c83fe-792a40"></a> 坐标到存储偏移的映射 `LayoutInputA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L242)

<a id="type-7ae8bd4d1c83fe-3378e1"></a> 坐标到存储偏移的映射 `LayoutInputB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L243)

<a id="type-7ae8bd4d1c83fe-5ea50a"></a> 坐标到存储偏移的映射 `LayoutOutput` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L244)

<a id="type-7ae8bd4d1c83fe-3d5a8f"></a> 矩阵原子类型 `MMAOp` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L247)

<a id="type-7ae8bd4d1c83fe-6cb67c"></a> `ShapeMMAThreadBlock` 的M/N/K 形状在该实例绑定为 128×64×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L253)

<a id="type-7ae8bd4d1c83fe-44cf7e"></a> `ShapeMMAWarp` 的M/N/K 形状在该实例绑定为 64×32×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L256)

<a id="type-7ae8bd4d1c83fe-1f01c9"></a> `ShapeMMAOp` 的M/N/K 形状在该实例绑定为 16×8×8。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L258)

<a id="type-7ae8bd4d1c83fe-98576b"></a> 回写路径 `EpilogueOp` 在此特化采用 `epilogue::thread::LinearCombination< float, 128 / sizeof_bits<float>::value, float, float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/27_ampere_3xtf32_fast_accurate_tensorop_gemm/27_ampere_3xtf32_fast_accurate_tensorop_gemm.cu#L264)

<a id="type-6db113c1ffde83"></a> **`PackedNumericArrayConverter`**。

<a id="type-6db113c1ffde83-5f0ea5"></a> 元素表示 `result_element` 在此特化采用 `T`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2198)

<a id="type-6db113c1ffde83-cda99a"></a> 元素表示 `source_element` 在此特化采用 `S`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2199)

<a id="type-c6173ef3beba0c"></a> **`PackedNumericArrayConverter`**。

<a id="type-c6173ef3beba0c-5f0ea5"></a> 元素表示 `result_element` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3228)

<a id="type-c6173ef3beba0c-cda99a"></a> 元素表示 `source_element` 在此特化采用 `S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L3229)

<a id="type-e6681a8417ec4d"></a> **`PackedNumericArrayConverter`**。

<a id="type-e6681a8417ec4d-5f0ea5"></a> 元素表示 `result_element` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3228)

<a id="type-e6681a8417ec4d-cda99a"></a> 元素表示 `source_element` 在此特化采用 `S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L3229)

<a id="type-28c4636a8128f8"></a> **`PackedVectorLayout`**。

<a id="type-28c4636a8128f8-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/vector.h#L61)

<a id="type-fdb90c43bc6533"></a> **`PackedVectorLayout`**。

<a id="type-fdb90c43bc6533-c83777"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/vector.h#L61)

<a id="type-4f67e524651b3f"></a> **`PermuteInfo<cutlass::layout::NoPermute>`**。

<a id="type-4f67e524651b3f-4a8e46"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/permute_info.h#L59)

<a id="type-c5c316c7fffbf2"></a> **`PermuteInfo<cutlass::layout::NoPermute>`**。

<a id="type-c5c316c7fffbf2-4a8e46"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/permute_info.h#L59)

<a id="type-d9a3ee9c2f8b4b"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermute0213ColumnMajor<D1, D2>>`**。

<a id="type-d9a3ee9c2f8b4b-556a6b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCWHN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/permute_info.h#L235)

<a id="type-5b7c3d89c0b55e"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermute0213ColumnMajor<D1, D2>>`**。

<a id="type-5b7c3d89c0b55e-556a6b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCWHN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/permute_info.h#L235)

<a id="type-c9172d921f43c1"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermute0213ColumnMajorInverse<D1, D2>>`**。

<a id="type-c9172d921f43c1-556a6b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCWHN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/permute_info.h#L241)

<a id="type-bfca60f8f49588"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermute0213ColumnMajorInverse<D1, D2>>`**。

<a id="type-bfca60f8f49588-556a6b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCWHN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/permute_info.h#L241)

<a id="type-e2da29de24f9e4"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermute0213RowMajor<D1, D2>>`**。

<a id="type-e2da29de24f9e4-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/permute_info.h#L192)

<a id="type-7e6a7cec487f55"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermute0213RowMajor<D1, D2>>`**。

<a id="type-7e6a7cec487f55-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/permute_info.h#L192)

<a id="type-9711c183046d4d"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermuteBMM0213RowMajor<D1>>`**。

<a id="type-9711c183046d4d-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/permute_info.h#L92)

<a id="type-d1cd6d4a0d8947"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermuteBMM0213RowMajor<D1>>`**。

<a id="type-d1cd6d4a0d8947-8335bb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/permute_info.h#L92)

<a id="type-d004f388b98844"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermuteBMM0321ColumnMajor<D1>>`**。

<a id="type-d004f388b98844-e5140c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHCW`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/permute_info.h#L142)

<a id="type-65e5d69b90de63"></a> **`PermuteInfo<cutlass::layout::Tensor4DPermuteBMM0321ColumnMajor<D1>>`**。

<a id="type-65e5d69b90de63-e5140c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNHCW`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/permute_info.h#L142)

<a id="type-f3c3fd5669782b"></a> **`PermuteInfo<cutlass::layout::Tensor5DPermute02413ColumnMajor<T1, T2, T3>>`**。

<a id="type-f3c3fd5669782b-5f7f08"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCWHDN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/permute_info.h#L302)

<a id="type-a5b3fd951fe7df"></a> **`PermuteInfo<cutlass::layout::Tensor5DPermute02413ColumnMajor<T1, T2, T3>>`**。

<a id="type-a5b3fd951fe7df-5f7f08"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorCWHDN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/permute_info.h#L302)

<a id="type-213624088d717f"></a> **`PermuteInfo<cutlass::layout::Tensor5DPermute20314RowMajor<T1, T2, T3>>`**。

<a id="type-213624088d717f-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/39_gemm_permute/permute_info.h#L252)

<a id="type-0d14703e49ff00"></a> **`PermuteInfo<cutlass::layout::Tensor5DPermute20314RowMajor<T1, T2, T3>>`**。

<a id="type-0d14703e49ff00-dbe1b1"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/39_gemm_permute/permute_info.h#L252)

<a id="type-4b51d211323e81"></a> **`PipelineTest`**。

<a id="type-4b51d211323e81-a01db2"></a> 同步对象 `SequenceBarrier` 在此特化采用 `typename OrderedSequenceBarrier<Stages, GroupCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/sequence_barrier.cu#L138)

<a id="type-470ca5f7bbb9ed"></a> **`PipelineTest::run`**。

<a id="type-470ca5f7bbb9ed-3fe658"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_async.cu#L168)

<a id="type-4070e3220ecd16"></a> **`PipelineTest::run`**。

<a id="type-4070e3220ecd16-70abe0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_tma_async_warp_specialized.cu#L295)

<a id="type-3207858cccc14d"></a> **`PitchLinear`**。

<a id="type-3207858cccc14d-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/pitch_linear.h#L79)

<a id="type-878af29baabf5f"></a> **`PitchLinear`**。

<a id="type-878af29baabf5f-740b02"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/pitch_linear.h#L69)

<a id="type-056ea376961c2c"></a> **`PitchLinear2DThreadTileStripminedThreadMap <Shape_, Threads, cutlass::layout::PitchLinearShape<4, 4>>`**。

<a id="type-056ea376961c2c-17f884"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<4, 4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L797)

<a id="type-a0884fc0a4ef1f"></a> **`PitchLinear2DThreadTileStripminedThreadMap <Shape_, Threads, cutlass::layout::PitchLinearShape<4, 4>>`**。

<a id="type-a0884fc0a4ef1f-17f884"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L797)

<a id="type-800a2f6e01b25a"></a> **`PitchLinear2DThreadTileStripminedThreadMap <Shape_, Threads, cutlass::layout::PitchLinearShape<4, 4>>`**。

<a id="type-800a2f6e01b25a-17f884"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L797)

<a id="type-e6df05b6ecc12e"></a> **`PitchLinearStridedWarpRakedThreadMap`**。

<a id="type-e6df05b6ecc12e-c0a9b9"></a> 线程到元素的映射 `BaseThreadMap` 在此特化采用 `PitchLinearWarpRakedThreadMap< Shape, kThreads, WarpThreadArrangement, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L379)

<a id="type-e6df05b6ecc12e-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L422)

<a id="type-6147ac6d040417"></a> **`PitchLinearStridedWarpRakedThreadMap`**。

<a id="type-6147ac6d040417-c0a9b9"></a> 线程到元素的映射 `BaseThreadMap` 在此特化采用 `PitchLinearWarpRakedThreadMap< Shape, kThreads, WarpThreadArrangement, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L379)

<a id="type-6147ac6d040417-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L422)

<a id="type-b4ab478e4d3f8a"></a> **`PitchLinearStridedWarpRakedThreadMap`**。

<a id="type-b4ab478e4d3f8a-c0a9b9"></a> 线程到元素的映射 `BaseThreadMap` 在此特化采用 `PitchLinearWarpRakedThreadMap< Shape, kThreads, WarpThreadArrangement, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L379)

<a id="type-b4ab478e4d3f8a-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L422)

<a id="type-d12948e5bb99aa"></a> **`PitchLinearStripminedThreadMap`**。

<a id="type-d12948e5bb99aa-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L84)

<a id="type-fa73680a4a7344"></a> **`PitchLinearStripminedThreadMap`**。

<a id="type-fa73680a4a7344-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L84)

<a id="type-5d2dbf2bcf9b70"></a> **`PitchLinearStripminedThreadMap`**。

<a id="type-5d2dbf2bcf9b70-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L84)

<a id="type-a2b402f710bf93"></a> **`PitchLinearTilePolicyStripminedThreadContiguous`**。

<a id="type-a2b402f710bf93-2c3cba"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / (kThreads * kElementsPerAccess), Shape::kStrided>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L164)

<a id="type-efa7d8aed39c72"></a> **`PitchLinearTilePolicyStripminedThreadContiguous`**。

<a id="type-efa7d8aed39c72-2c3cba"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / (kThreads * kElementsPerAccess), Shape::kStrided>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L164)

<a id="type-4d87f1539bf20f"></a> **`PitchLinearTilePolicyStripminedThreadContiguous`**。

<a id="type-4d87f1539bf20f-2c3cba"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / (kThreads * kElementsPerAccess), Shape::kStrided>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L164)

<a id="type-0b7b5d88b6b6f9"></a> **`PitchLinearTilePolicyStripminedThreadStrided`**。

<a id="type-0b7b5d88b6b6f9-75085d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided / kThreads>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L192)

<a id="type-9bdce56af11ff6"></a> **`PitchLinearTilePolicyStripminedThreadStrided`**。

<a id="type-9bdce56af11ff6-75085d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L192)

<a id="type-48c0a562eeb4cf"></a> **`PitchLinearTilePolicyStripminedThreadStrided`**。

<a id="type-48c0a562eeb4cf-75085d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess, Shape::kStrided / kThreads>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L192)

<a id="type-446263bf9284d4"></a> **`PitchLinearWarpRakedThreadMap`**。

<a id="type-446263bf9284d4-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L236)

<a id="type-446263bf9284d4-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L293)

<a id="type-b424988357eafc"></a> **`PitchLinearWarpRakedThreadMap`**。

<a id="type-b424988357eafc-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L236)

<a id="type-b424988357eafc-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L293)

<a id="type-7f9d2d5c944142"></a> **`PitchLinearWarpRakedThreadMap`**。

<a id="type-7f9d2d5c944142-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L236)

<a id="type-7f9d2d5c944142-18bcf0"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Detail::WarpAccessIterations::kContiguous / Detail::kWarpsContiguous, Detail::WarpAccessIterations::kStrided / Detail::kWarpsStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L293)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
