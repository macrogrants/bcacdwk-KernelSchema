# SM90 epilogue · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-116d3d3a80c5e0"></a> **`UnusedFusionOp`**。

<a id="type-116d3d3a80c5e0-e4c256"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L744)

<a id="type-116d3d3a80c5e0-d3aa5d"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L758)

<a id="type-116d3d3a80c5e0-736e39"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename Schedule::ElementT, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L759)

<a id="type-116d3d3a80c5e0-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L780)

<a id="type-116d3d3a80c5e0-abaa7b"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L782)

<a id="type-116d3d3a80c5e0-43ee41"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L783)

<a id="type-af7f3289addfc7"></a> **`UnusedFusionOp`**。

<a id="type-af7f3289addfc7-e4c256"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L690)

<a id="type-af7f3289addfc7-d3aa5d"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L703)

<a id="type-af7f3289addfc7-736e39"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename Schedule::ElementT, EpilogueTile_MN>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L704)

<a id="type-af7f3289addfc7-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L725)

<a id="type-af7f3289addfc7-abaa7b"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L727)

<a id="type-af7f3289addfc7-43ee41"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L728)

<a id="type-e0fcc620a24042"></a> **`get_element_aux`**。

<a id="type-e0fcc620a24042-d05528"></a> 元素表示 `get_element_aux_t` 在此特化采用 `typename detail::get_element_aux<Callbacks>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L2785)

<a id="type-a60cf5849b63ed"></a> **`get_element_aux`**。

<a id="type-a60cf5849b63ed-d05528"></a> 元素表示 `get_element_aux_t` 在此特化采用 `typename detail::get_element_aux<Callbacks>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L2677)

<a id="type-a664c639fc4d79"></a> **`get_element_aux`**。

<a id="type-a664c639fc4d79-d05528"></a> 元素表示 `get_element_aux_t` 在此特化采用 `typename detail::get_element_aux<Callbacks>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L2785)

<a id="type-f6884466e8cd11"></a> **`get_element_aux`**。

<a id="type-f6884466e8cd11-d05528"></a> 元素表示 `get_element_aux_t` 在此特化采用 `typename detail::get_element_aux<Callbacks>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L2841)

<a id="type-21f7a84859be95"></a> **`get_element_aux`**。

<a id="type-21f7a84859be95-d05528"></a> 元素表示 `get_element_aux_t` 在此特化采用 `typename detail::get_element_aux<Callbacks>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1277)

[返回SM90 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
