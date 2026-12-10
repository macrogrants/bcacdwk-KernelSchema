# SM90 epilogue · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-d153bbd3abde85"></a> **`::store`**。

<a id="type-d153bbd3abde85-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L550)

<a id="type-d153bbd3abde85-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L639)

<a id="type-d153bbd3abde85-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L705)

<a id="type-fcac3655f7148c"></a> **`::store`**。

<a id="type-fcac3655f7148c-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L550)

<a id="type-fcac3655f7148c-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L639)

<a id="type-fcac3655f7148c-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L705)

<a id="type-4c265255c50869"></a> **`::store`**。

<a id="type-4c265255c50869-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L643)

<a id="type-4c265255c50869-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L732)

<a id="type-4c265255c50869-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L787)

<a id="type-17a796223173cf"></a> **`::store`**。

<a id="type-17a796223173cf-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L679)

<a id="type-17a796223173cf-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L768)

<a id="type-17a796223173cf-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L823)

<a id="type-3ecd99896dd667"></a> **`::store`**。

<a id="type-3ecd99896dd667-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L550)

<a id="type-3ecd99896dd667-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L639)

<a id="type-3ecd99896dd667-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L705)

<a id="type-a96fb722f9dbbf"></a> **`::store`**。

<a id="type-a96fb722f9dbbf-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L643)

<a id="type-a96fb722f9dbbf-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L732)

<a id="type-a96fb722f9dbbf-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L787)

<a id="type-ef32bb4ba8cb71"></a> **`::store`**。

<a id="type-ef32bb4ba8cb71-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L549)

<a id="type-ef32bb4ba8cb71-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L638)

<a id="type-ef32bb4ba8cb71-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L697)

<a id="type-2ba11399e67588"></a> **`::store`**。

<a id="type-2ba11399e67588-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L496)

<a id="type-2ba11399e67588-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L577)

<a id="type-bbd4d9b2dc058b"></a> **`::store`**。

<a id="type-bbd4d9b2dc058b-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L550)

<a id="type-bbd4d9b2dc058b-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L639)

<a id="type-bbd4d9b2dc058b-660b43"></a> 元素或操作数表示 `RegisterElementD` 在此特化采用 `conditional_t<!IsDirectR2S, ElementCompute, SmemElementD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L705)

<a id="type-43518f98e266aa"></a> **`::store`**。

<a id="type-43518f98e266aa-9d7e09"></a> 元素或操作数表示 `ElementCompute_` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L650)

<a id="type-43518f98e266aa-1029a6"></a> 元素或操作数表示 `RegisterElementC` 在此特化采用 `conditional_t<IsDirectS2R, ElementCompute, SmemElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L739)

<a id="type-fa999f5c2b16f0"></a> **`Arguments`**。

<a id="type-fa999f5c2b16f0-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L97)

<a id="type-fa999f5c2b16f0-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L167)

<a id="type-fa999f5c2b16f0-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L499)

<a id="type-fa999f5c2b16f0-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L588)

<a id="type-fa999f5c2b16f0-f94fd3"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagAux>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L903)

<a id="type-fa999f5c2b16f0-3fc505"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<bool,_0,int64_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1141)

<a id="type-fa999f5c2b16f0-5d58d4"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<bool,_0,int64_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1142)

<a id="type-fa999f5c2b16f0-edaf27"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,bool,int64_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1272)

<a id="type-fa999f5c2b16f0-ebad93"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,bool,int64_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1273)

<a id="type-0530369eeb7061"></a> **`Arguments`**。

<a id="type-0530369eeb7061-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L97)

<a id="type-0530369eeb7061-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L167)

<a id="type-0530369eeb7061-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L499)

<a id="type-0530369eeb7061-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L588)

<a id="type-0530369eeb7061-f94fd3"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L903)

<a id="type-0530369eeb7061-3fc505"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<bool,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1141)

<a id="type-0530369eeb7061-5d58d4"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<bool,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1142)

<a id="type-0530369eeb7061-edaf27"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,bool,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1272)

<a id="type-0530369eeb7061-ebad93"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,bool,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1273)

<a id="type-7bec23fae3abea"></a> **`Arguments`**。

<a id="type-7bec23fae3abea-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L97)

<a id="type-7bec23fae3abea-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L167)

<a id="type-7bec23fae3abea-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L499)

<a id="type-7bec23fae3abea-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L588)

<a id="type-7bec23fae3abea-f94fd3"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L903)

<a id="type-7bec23fae3abea-3fc505"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<bool,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1141)

<a id="type-7bec23fae3abea-5d58d4"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<bool,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1142)

<a id="type-7bec23fae3abea-edaf27"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,bool,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1272)

<a id="type-7bec23fae3abea-ebad93"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,bool,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1273)

<a id="type-bc99a2a3ec24c7"></a> **`Arguments`**。

<a id="type-bc99a2a3ec24c7-6d9ca2"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0, _0, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L360)

<a id="type-bc99a2a3ec24c7-42a582"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0, _0, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L361)

<a id="type-51ba9a6f4b2e68"></a> **`Arguments`**。

<a id="type-51ba9a6f4b2e68-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L97)

<a id="type-51ba9a6f4b2e68-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L223)

<a id="type-51ba9a6f4b2e68-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L555)

<a id="type-51ba9a6f4b2e68-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L644)

<a id="type-51ba9a6f4b2e68-f94fd3"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L959)

<a id="type-51ba9a6f4b2e68-3fc505"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<bool,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1197)

<a id="type-51ba9a6f4b2e68-5d58d4"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<bool,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1198)

<a id="type-51ba9a6f4b2e68-edaf27"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,bool,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1328)

<a id="type-51ba9a6f4b2e68-ebad93"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,bool,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L1329)

<a id="type-c8533156a89633"></a> **`Arguments`**。

<a id="type-c8533156a89633-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L583)

<a id="type-c8533156a89633-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L589)

<a id="type-c8533156a89633-e72f14"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L593)

<a id="type-c8533156a89633-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L712)

<a id="type-c8533156a89633-cb8b42"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L716)

<a id="type-85400fa1581cc5"></a> **`Arguments`**。

<a id="type-85400fa1581cc5-955306"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L306)

<a id="type-85400fa1581cc5-f94fd3"></a> 坐标步长 `StrideAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagAux>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_callbacks_tma_warpspecialized.hpp#L510)

<a id="type-3b31bddfbfd8d2"></a> **`AuxLoadDescriptor`**。

<a id="type-3b31bddfbfd8d2-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L359)

<a id="type-3b31bddfbfd8d2-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L360)

<a id="type-fc96c22ac86311"></a> **`AuxLoadDescriptor`**。

<a id="type-fc96c22ac86311-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L413)

<a id="type-fc96c22ac86311-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L414)

<a id="type-4739410a18adcf"></a> **`AuxLoadDescriptor`**。

<a id="type-4739410a18adcf-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L413)

<a id="type-4739410a18adcf-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L414)

<a id="type-e76689e20151b2"></a> **`AuxLoadDescriptor`**。

<a id="type-e76689e20151b2-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L413)

<a id="type-e76689e20151b2-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L414)

<a id="type-a6424752676994"></a> **`AuxLoadDescriptor`**。

<a id="type-a6424752676994-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L355)

<a id="type-a6424752676994-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L356)

<a id="type-212e7e29dc169b"></a> **`AuxStoreDescriptor`**。

<a id="type-212e7e29dc169b-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L380)

<a id="type-212e7e29dc169b-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L381)

<a id="type-67071e05c264d8"></a> **`AuxStoreDescriptor`**。

<a id="type-67071e05c264d8-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L434)

<a id="type-67071e05c264d8-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L435)

<a id="type-bfbbeb1d4aa11d"></a> **`AuxStoreDescriptor`**。

<a id="type-bfbbeb1d4aa11d-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L434)

<a id="type-bfbbeb1d4aa11d-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L435)

<a id="type-31f2233c27a80d"></a> **`AuxStoreDescriptor`**。

<a id="type-31f2233c27a80d-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L434)

<a id="type-31f2233c27a80d-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L435)

<a id="type-2e546e57c3c8d1"></a> **`AuxStoreDescriptor`**。

<a id="type-2e546e57c3c8d1-02624b"></a> 坐标步长 `Stride` 在此特化采用 `detail::TagToStrideC_t<StrideOrLayoutTag>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L376)

<a id="type-2e546e57c3c8d1-9f1389"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( detail::sm90_get_epilogue_smem_swizzle_layout_atom< Stride, ElementAux, typename EpilogueDescriptor::EpilogueTile >() )`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L377)

<a id="type-417c7753605a93"></a> **`CallbacksBuilder`**。

<a id="type-417c7753605a93-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L193)

<a id="type-417c7753605a93-86f630"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L194)

<a id="type-32bb0a65a6ff80"></a> **`CallbacksBuilder`**。

<a id="type-32bb0a65a6ff80-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L194)

<a id="type-32bb0a65a6ff80-86f630"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L195)

<a id="type-93d89baad20d92"></a> **`CallbacksBuilder`**。

<a id="type-93d89baad20d92-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L194)

<a id="type-93d89baad20d92-86f630"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L195)

<a id="type-7597dc51849140"></a> **`CallbacksBuilder`**。

<a id="type-7597dc51849140-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L194)

<a id="type-7597dc51849140-86f630"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L195)

<a id="type-7597dc51849140-e89a82"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `remove_pointer_t<gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L234)

<a id="type-071691dc6ec08b"></a> **`CallbacksBuilder`**。

<a id="type-071691dc6ec08b-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L205)

<a id="type-071691dc6ec08b-86f630"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L206)

<a id="type-e543dee3a18f2a"></a> **`CollectiveBuilder`**。

<a id="type-e543dee3a18f2a-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L435)

<a id="type-e543dee3a18f2a-350813"></a> 运算类型 `ThreadOp` 在此特化采用 `thread::LinearCombination< ElementD, FragmentSize, ElementAccumulator, ElementCompute, ScaleType, RoundStyle, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L441)

<a id="type-e543dee3a18f2a-cfa341"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override<ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L504)

<a id="type-cfbd628245905f"></a> **`CollectiveBuilder`**。

<a id="type-cfbd628245905f-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L489)

<a id="type-cfbd628245905f-350813"></a> 运算类型 `ThreadOp` 在此特化采用 `thread::LinearCombination< ElementD, FragmentSize, ElementAccumulator, ElementCompute, ScaleType, RoundStyle, ElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L495)

<a id="type-cfbd628245905f-cfa341"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override<ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L558)

<a id="type-cfbd628245905f-18ba49"></a> 运算类型 `ThreadOp` 在此特化采用 `thread::LinearCombination< ElementD, FragmentSize, ElementAccumulator, ElementCompute, ScaleType, FloatRoundStyle::round_to_nearest, ElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L871)

<a id="type-255e7a0c3bb59d"></a> **`CollectiveBuilder`**。

<a id="type-255e7a0c3bb59d-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L489)

<a id="type-255e7a0c3bb59d-350813"></a> 运算类型 `ThreadOp` 在此特化采用 `thread::LinearCombination< ElementD, FragmentSize, ElementAccumulator, ElementCompute, ScaleType, RoundStyle, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L495)

<a id="type-255e7a0c3bb59d-cfa341"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override<ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L558)

<a id="type-255e7a0c3bb59d-18ba49"></a> 运算类型 `ThreadOp` 在此特化采用 `thread::LinearCombination< ElementD, FragmentSize, ElementAccumulator, ElementCompute, ScaleType, FloatRoundStyle::round_to_nearest, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L871)

<a id="type-22854e924f9072"></a> **`CollectiveBuilder`**。

<a id="type-22854e924f9072-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L489)

<a id="type-22854e924f9072-350813"></a> 运算类型 `ThreadOp` 在此特化采用 `thread::LinearCombination< ElementD, FragmentSize, ElementAccumulator, ElementCompute, ScaleType, RoundStyle, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L495)

<a id="type-22854e924f9072-cfa341"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override<ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L558)

<a id="type-22854e924f9072-18ba49"></a> 运算类型 `ThreadOp` 在此特化采用 `thread::LinearCombination< ElementD, FragmentSize, ElementAccumulator, ElementCompute, ScaleType, FloatRoundStyle::round_to_nearest, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L871)

<a id="type-d7238895b412a9"></a> **`CollectiveBuilder`**。

<a id="type-d7238895b412a9-aeeec2"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>, GmemLayoutTagD, GmemLayoutTagC_>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L442)

<a id="type-d7238895b412a9-350813"></a> 运算类型 `ThreadOp` 在此特化采用 `thread::LinearCombination< ElementD, FragmentSize, ElementAccumulator, ElementCompute, ScaleType, RoundStyle, ElementC>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L448)

<a id="type-d7238895b412a9-cfa341"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override<ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L507)

<a id="type-c74dcd8672a746"></a> **`CollectiveEpilogue`**。

<a id="type-c74dcd8672a746-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L122)

<a id="type-c74dcd8672a746-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L123)

<a id="type-c74dcd8672a746-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L124)

<a id="type-c74dcd8672a746-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L137)

<a id="type-c74dcd8672a746-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L139)

<a id="type-c74dcd8672a746-c2d4ef"></a> 元素或操作数表示 `TmaElementD` 在此特化采用 `conditional_t<is_same_v<NonVoidElementD, complex<float>>, uint64_t, NonVoidElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L141)

<a id="type-c74dcd8672a746-fe6224"></a> 元素或操作数表示 `TmaElementC` 在此特化采用 `conditional_t<is_same_v<NonVoidElementC, complex<float>>, uint64_t, NonVoidElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L142)

<a id="type-c74dcd8672a746-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L144)

<a id="type-c74dcd8672a746-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L145)

<a id="type-abeee76b3b0a42"></a> **`CollectiveEpilogue`**。

<a id="type-abeee76b3b0a42-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L122)

<a id="type-abeee76b3b0a42-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L123)

<a id="type-abeee76b3b0a42-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L124)

<a id="type-abeee76b3b0a42-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L137)

<a id="type-abeee76b3b0a42-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L139)

<a id="type-abeee76b3b0a42-c2d4ef"></a> 元素或操作数表示 `TmaElementD` 在此特化采用 `conditional_t<is_same_v<NonVoidElementD, complex<float>>, uint64_t, NonVoidElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L141)

<a id="type-abeee76b3b0a42-fe6224"></a> 元素或操作数表示 `TmaElementC` 在此特化采用 `conditional_t<is_same_v<NonVoidElementC, complex<float>>, uint64_t, NonVoidElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L142)

<a id="type-abeee76b3b0a42-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L144)

<a id="type-abeee76b3b0a42-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L145)

<a id="type-d50d6c62b3ee87"></a> **`CollectiveEpilogue`**。

<a id="type-d50d6c62b3ee87-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-d50d6c62b3ee87-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L127)

<a id="type-d50d6c62b3ee87-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L137)

<a id="type-d50d6c62b3ee87-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L138)

<a id="type-d50d6c62b3ee87-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="type-d50d6c62b3ee87-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L152)

<a id="type-d50d6c62b3ee87-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L154)

<a id="type-d50d6c62b3ee87-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L156)

<a id="type-d50d6c62b3ee87-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L157)

<a id="type-dbec4ef2ebf39b"></a> **`CollectiveEpilogue`**。

<a id="type-dbec4ef2ebf39b-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-dbec4ef2ebf39b-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L127)

<a id="type-dbec4ef2ebf39b-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L137)

<a id="type-dbec4ef2ebf39b-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L138)

<a id="type-dbec4ef2ebf39b-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="type-dbec4ef2ebf39b-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L152)

<a id="type-dbec4ef2ebf39b-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L154)

<a id="type-dbec4ef2ebf39b-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L156)

<a id="type-dbec4ef2ebf39b-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L157)

<a id="type-2a5d7aa227bc63"></a> **`CollectiveEpilogue`**。

<a id="type-2a5d7aa227bc63-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L122)

<a id="type-2a5d7aa227bc63-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L123)

<a id="type-2a5d7aa227bc63-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L124)

<a id="type-2a5d7aa227bc63-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L137)

<a id="type-2a5d7aa227bc63-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L139)

<a id="type-2a5d7aa227bc63-c2d4ef"></a> 元素或操作数表示 `TmaElementD` 在此特化采用 `conditional_t<is_same_v<NonVoidElementD, complex<float>>, uint64_t, NonVoidElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L141)

<a id="type-2a5d7aa227bc63-fe6224"></a> 元素或操作数表示 `TmaElementC` 在此特化采用 `conditional_t<is_same_v<NonVoidElementC, complex<float>>, uint64_t, NonVoidElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L142)

<a id="type-2a5d7aa227bc63-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L144)

<a id="type-2a5d7aa227bc63-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L145)

<a id="type-39538bade9623c"></a> **`CollectiveEpilogue`**。

<a id="type-39538bade9623c-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L124)

<a id="type-39538bade9623c-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L127)

<a id="type-39538bade9623c-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L137)

<a id="type-39538bade9623c-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L138)

<a id="type-39538bade9623c-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L139)

<a id="type-39538bade9623c-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L152)

<a id="type-39538bade9623c-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L154)

<a id="type-39538bade9623c-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L156)

<a id="type-39538bade9623c-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L157)

<a id="type-250917c20cf065"></a> **`CollectiveEpilogue`**。

<a id="type-250917c20cf065-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L121)

<a id="type-250917c20cf065-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L122)

<a id="type-250917c20cf065-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L123)

<a id="type-250917c20cf065-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L136)

<a id="type-250917c20cf065-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L138)

<a id="type-250917c20cf065-c2d4ef"></a> 元素或操作数表示 `TmaElementD` 在此特化采用 `conditional_t<is_same_v<NonVoidElementD, complex<float>>, uint64_t, NonVoidElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L140)

<a id="type-250917c20cf065-fe6224"></a> 元素或操作数表示 `TmaElementC` 在此特化采用 `conditional_t<is_same_v<NonVoidElementC, complex<float>>, uint64_t, NonVoidElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L141)

<a id="type-250917c20cf065-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L143)

<a id="type-250917c20cf065-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L144)

<a id="type-c0cc52ecf3d421"></a> **`CollectiveEpilogue`**。

<a id="type-c0cc52ecf3d421-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L111)

<a id="type-c0cc52ecf3d421-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L112)

<a id="type-c0cc52ecf3d421-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L113)

<a id="type-c0cc52ecf3d421-6bf74f"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L126)

<a id="type-c0cc52ecf3d421-92313d"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `conditional_t<not is_source_supported,SmemElementD,ElementC>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L128)

<a id="type-170965703fb698"></a> **`CollectiveEpilogue`**。

<a id="type-170965703fb698-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L122)

<a id="type-170965703fb698-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L123)

<a id="type-170965703fb698-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L124)

<a id="type-170965703fb698-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L137)

<a id="type-170965703fb698-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L139)

<a id="type-170965703fb698-c2d4ef"></a> 元素或操作数表示 `TmaElementD` 在此特化采用 `conditional_t<is_same_v<NonVoidElementD, complex<float>>, uint64_t, NonVoidElementD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L141)

<a id="type-170965703fb698-fe6224"></a> 元素或操作数表示 `TmaElementC` 在此特化采用 `conditional_t<is_same_v<NonVoidElementC, complex<float>>, uint64_t, NonVoidElementC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L142)

<a id="type-170965703fb698-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L144)

<a id="type-170965703fb698-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L145)

<a id="type-c2acb5a943e24c"></a> **`CollectiveEpilogue`**。

<a id="type-c2acb5a943e24c-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L123)

<a id="type-c2acb5a943e24c-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L126)

<a id="type-c2acb5a943e24c-5c2119"></a> 回写路径 `ThreadEpilogueOp` 在此特化采用 `typename epilogue::fusion::FusionCallbacksTraits<FusionCallbacks>::Operation`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L136)

<a id="type-c2acb5a943e24c-34e41d"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `CopyOpG2S`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L137)

<a id="type-c2acb5a943e24c-12fa19"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyOpS2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L138)

<a id="type-c2acb5a943e24c-6a67ea"></a> 元素或操作数表示 `NonVoidElementD` 在此特化采用 `conditional_t<not is_destination_supported,fusion::get_element_aux_t<FusionCallbacks>, ElementD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L151)

<a id="type-c2acb5a943e24c-6b3b2a"></a> 元素或操作数表示 `NonVoidElementC` 在此特化采用 `conditional_t<not is_source_supported,NonVoidElementD,ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L153)

<a id="type-c2acb5a943e24c-e0c96f"></a> 元素或操作数表示 `SmemElementC` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementC>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L155)

<a id="type-c2acb5a943e24c-47eb98"></a> 元素或操作数表示 `SmemElementD` 在此特化采用 `typename detail::get_unpacked_element_type<NonVoidElementD>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm90_epilogue_array_tma_warpspecialized.hpp#L156)

<a id="type-57f1bb662d9092"></a> **`ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-57f1bb662d9092-880e48"></a> 元素或操作数表示 `ElementZ` 在此特化采用 `typename decltype(frg_added)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L300)

<a id="type-57f1bb662d9092-2ac343"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename decltype(frg_input)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L493)

<a id="type-3b4fd98a70489f"></a> **`ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-3b4fd98a70489f-880e48"></a> 元素或操作数表示 `ElementZ` 在此特化采用 `typename decltype(frg_added)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L300)

<a id="type-3b4fd98a70489f-2ac343"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename decltype(frg_input)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L493)

<a id="type-eb1e5d1f299f81"></a> **`ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-eb1e5d1f299f81-880e48"></a> 元素或操作数表示 `ElementZ` 在此特化采用 `typename decltype(frg_added)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L300)

<a id="type-eb1e5d1f299f81-2ac343"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename decltype(frg_input)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L493)

<a id="type-5fcab1b59ff280"></a> **`ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-5fcab1b59ff280-880e48"></a> 元素或操作数表示 `ElementZ` 在此特化采用 `typename decltype(frg_added)::Element`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L281)

<a id="type-5fcab1b59ff280-2ac343"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename decltype(frg_input)::Element`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L462)

<a id="type-31c8c9e6660dba"></a> **`ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (!is_void_v<ElementSource>)`。

<a id="type-31c8c9e6660dba-3de60d"></a> 元素或操作数表示 `ElementX` 在此特化采用 `typename decltype(frg_scalar)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L312)

<a id="type-31c8c9e6660dba-7e28e0"></a> 元素或操作数表示 `ElementY` 在此特化采用 `typename decltype(frg_source)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L313)

<a id="type-1048f790f01a62"></a> **`ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (!is_void_v<ElementSource>)`。

<a id="type-1048f790f01a62-3de60d"></a> 元素或操作数表示 `ElementX` 在此特化采用 `typename decltype(frg_scalar)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L312)

<a id="type-1048f790f01a62-7e28e0"></a> 元素或操作数表示 `ElementY` 在此特化采用 `typename decltype(frg_source)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L313)

<a id="type-c5c5c86271eb26"></a> **`ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (!is_void_v<ElementSource>)`。

<a id="type-c5c5c86271eb26-3de60d"></a> 元素或操作数表示 `ElementX` 在此特化采用 `typename decltype(frg_scalar)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L312)

<a id="type-c5c5c86271eb26-7e28e0"></a> 元素或操作数表示 `ElementY` 在此特化采用 `typename decltype(frg_source)::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L313)

<a id="type-dbb3aa87396010"></a> **`ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (is_C_load_needed)`。

<a id="type-dbb3aa87396010-3de60d"></a> 元素或操作数表示 `ElementX` 在此特化采用 `typename decltype(frg_scalar)::Element`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L293)

<a id="type-dbb3aa87396010-7e28e0"></a> 元素或操作数表示 `ElementY` 在此特化采用 `typename decltype(frg_source)::Element`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L294)

<a id="type-78c3fad0456054"></a> **`EpilogueDescriptor`**。

<a id="type-78c3fad0456054-c515d5"></a> tile 几何 `TileShape` 在此特化采用 `TileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L331)

<a id="type-95c829ae4ec012"></a> **`EpilogueDescriptor`**。

<a id="type-95c829ae4ec012-c515d5"></a> tile 几何 `TileShape` 在此特化采用 `TileShape_MNK`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L385)

<a id="type-bb18ad97318f51"></a> **`EpilogueDescriptor`**。

<a id="type-bb18ad97318f51-c515d5"></a> tile 几何 `TileShape` 在此特化采用 `TileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L385)

<a id="type-50323bfebe9b09"></a> **`EpilogueDescriptor`**。

<a id="type-50323bfebe9b09-c515d5"></a> tile 几何 `TileShape` 在此特化采用 `TileShape_MNK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L385)

<a id="type-6c1e335a9972d1"></a> **`EpilogueDescriptor`**。

<a id="type-6c1e335a9972d1-c515d5"></a> tile 几何 `TileShape` 在此特化采用 `TileShape_MNK`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L327)

<a id="type-a73d5d5e164623"></a> **`FusionCallbacks`**。

<a id="type-a73d5d5e164623-b2b7a6"></a> 坐标步长 `StrideOutput` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagOut>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L560)

<a id="type-a91f65dd2b0d14"></a> **`ScaledAccPerColBiasPerRowScaleScatter`**。

<a id="type-a91f65dd2b0d14-1a1063"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L424)

<a id="type-a91f65dd2b0d14-2efd54"></a> 全局内存映射 `GmemLayoutTagAux` 在此特化采用 `GmemLayoutTagOut`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L425)

<a id="type-5790f07c2dfa08"></a> **`ScaledAccPerRowBiasPerColScaleScatter`**。

<a id="type-5790f07c2dfa08-1a1063"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementOutput`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L404)

<a id="type-5790f07c2dfa08-2efd54"></a> 全局内存映射 `GmemLayoutTagAux` 在此特化采用 `GmemLayoutTagOut`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L405)

<a id="type-9dcda0fa849dc7"></a> **`SharedStorage`**。

<a id="type-9dcda0fa849dc7-deee34"></a> 张量存储类型 `TensorStorage` 在此特化采用 `TensorStorageImpl`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized.hpp#L191)

<a id="type-cabbf6f78015be"></a> **`Sm90AuxAllReduce`**。

<a id="type-cabbf6f78015be-c3bd09"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementT`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L38)

<a id="type-cabbf6f78015be-1ca63a"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2, _1>, Step<_1, _2>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L48)

<a id="type-2f5e2dac53dbb1"></a> **`Sm90AuxAllReduce::ConsumerStoreCallbacks::postreduce`**。

<a id="type-2f5e2dac53dbb1-dcdc04"></a> 坐标到存储偏移的映射 `RLayoutR2S` 在此特化采用 `decltype(layout(TiledR2S{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_allreduce_tma_warpspecialized.hpp#L205)

<a id="type-3ba63a0098962b"></a> **`Sm90AuxArrayLoad`**。

<a id="type-3ba63a0098962b-3dba7a"></a> 坐标步长 `InternalStrideMNL` 在此特化采用 `remove_pointer_t<StrideMNL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L620)

<a id="type-3ba63a0098962b-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L628)

<a id="type-c5b9aebd266645"></a> **`Sm90AuxArrayLoad::ConsumerStoreCallbacks::previsit`**。

<a id="type-c5b9aebd266645-f08321"></a> 坐标到存储偏移的映射 `RLayoutS2R` 在此特化采用 `decltype(layout(TiledS2R{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L844)

<a id="type-d8fcdd5f0ef374"></a> **`Sm90AuxArrayStore`**。

<a id="type-d8fcdd5f0ef374-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L510)

<a id="type-d8fcdd5f0ef374-3dba7a"></a> 坐标步长 `InternalStrideMNL` 在此特化采用 `remove_pointer_t<StrideMNL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L513)

<a id="type-d8fcdd5f0ef374-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L521)

<a id="type-10b79465742467"></a> **`Sm90AuxArrayStore::ConsumerStoreCallbacks::postreduce`**。

<a id="type-10b79465742467-dcdc04"></a> 坐标到存储偏移的映射 `RLayoutR2S` 在此特化采用 `decltype(layout(TiledR2S{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L705)

<a id="type-7c2a1a5f849624"></a> **`Sm90AuxLoad`**。

<a id="type-7c2a1a5f849624-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L221)

<a id="type-ee0dfdab9ea822"></a> **`Sm90AuxLoad`**。

<a id="type-ee0dfdab9ea822-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L221)

<a id="type-9c6dca0762b375"></a> **`Sm90AuxLoad`**。

<a id="type-9c6dca0762b375-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L154)

<a id="type-11de1fb8cd7608"></a> **`Sm90AuxLoad`**。

<a id="type-11de1fb8cd7608-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L221)

<a id="type-b45230f4ac82b6"></a> **`Sm90AuxLoad`**。

<a id="type-b45230f4ac82b6-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L221)

[返回SM90 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
