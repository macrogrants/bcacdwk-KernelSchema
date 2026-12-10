# SM100 copy · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-7cb444eb41d545e"></a> `Copy_Traits<SM100_TMA_2SM_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm100_tma.hpp#L106)

<a id="pred-a512bbd0993080f"></a> `Copy_Traits<SM100_TMA_2SM_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 106 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm100_tma.hpp#L106)

<a id="pred-b3a5525aec4fa55"></a> `Copy_Traits<SM100_TMA_2SM_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 106 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm100_tma.hpp#L106)

<a id="pred-039d648a55d6552"></a> `Copy_Traits<SM100_TMA_2SM_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 106 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm100_tma.hpp#L106)

<a id="pred-0db68f7253e432e"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 201 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm100_tma.hpp#L201)

<a id="pred-32355aeb9bb5493"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 201 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm100_tma.hpp#L201)

<a id="pred-a3e1d9c3021fd9b"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 201 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm100_tma.hpp#L201)

<a id="pred-6c9a9c57bb00c9f"></a> `Copy_Traits<SM100_TMA_2SM_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 201 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm100_tma.hpp#L201)

<a id="pred-25fb695de0a96fc"></a> `Copy_Traits<SM100_TMA_LOAD_2D_GATHER4, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 336 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm100_tma.hpp#L336)

<a id="pred-af29f098358b2d3"></a> `Copy_Traits<SM100_TMA_LOAD_MULTICAST_2D_GATHER4, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 467 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm100_tma.hpp#L467)

<a id="pred-6a49ca45b2bbd91"></a> `Copy_Traits<SM100_TMA_STORE_2D_SCATTER4, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 531 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm100_tma.hpp#L531)

[返回SM100 copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-b41b573db)
