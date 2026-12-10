# SM90 copy · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-2a9d7446227fd33"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L148)

<a id="pred-d0512e8e3ba1f4d"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 152 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L152)

<a id="pred-d4319caad828fd4"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 152 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/atom/copy_traits_sm90_tma.hpp#L152)

<a id="pred-503fa95d3864b7c"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L148)

<a id="pred-936adb052deef63"></a> `Copy_Traits<SM90_TMA_LOAD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L153)

<a id="pred-4cb46aed8b8a439"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 304 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L304)

<a id="pred-63b2826d4e90413"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 308 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L308)

<a id="pred-83d4844245c79a3"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 308 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/atom/copy_traits_sm90_tma.hpp#L308)

<a id="pred-2ad15d125adc576"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 304 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L304)

<a id="pred-f44030e8d45449a"></a> `Copy_Traits<SM90_TMA_LOAD_MULTICAST, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 309 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L309)

<a id="pred-22711f8b00bb9ed"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 498 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L498)

<a id="pred-247216f8984a651"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 502 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L502)

<a id="pred-9193adcd6551f12"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 502 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/atom/copy_traits_sm90_tma.hpp#L502)

<a id="pred-8569122004d212c"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 498 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L498)

<a id="pred-3457f781b9f064f"></a> `Copy_Traits<SM90_TMA_REDUCE_ADD, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 503 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L503)

<a id="pred-91c307d372babd4"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 385 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/atom/copy_traits_sm90_tma.hpp#L385)

<a id="pred-c310f2d615c1a87"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 389 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/atom/copy_traits_sm90_tma.hpp#L389)

<a id="pred-9b00ea272296bfa"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 389 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cute/atom/copy_traits_sm90_tma.hpp#L389)

<a id="pred-a2217aa1bf46f47"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 385 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cute/atom/copy_traits_sm90_tma.hpp#L385)

<a id="pred-87ec916e4755bd3"></a> `Copy_Traits<SM90_TMA_STORE, NumBitsPerTMA, AuxParams_>::get_tma_tensor`。两个层级形状的 mode 必须相容；实际模板参数 `decltype(g_shape), decltype(aux_params_.g_stride_)`。 [原特化第 390 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/copy_traits_sm90_tma.hpp#L390)

[返回SM90 copy 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-767a0c528)
