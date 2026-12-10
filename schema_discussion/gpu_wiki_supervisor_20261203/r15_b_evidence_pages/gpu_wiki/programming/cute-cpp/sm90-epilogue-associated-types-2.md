# SM90 epilogue · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-6276da55b023d7"></a> **`Sm90AuxLoad::ConsumerStoreCallbacks::previsit`**。

<a id="type-6276da55b023d7-f08321"></a> 坐标到存储偏移的映射 `RLayoutS2R` 在此特化采用 `decltype(layout(TiledS2R{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L398)

<a id="type-892f0093e80bac"></a> **`Sm90AuxLoad::ConsumerStoreCallbacks::previsit`**。

<a id="type-892f0093e80bac-f08321"></a> 坐标到存储偏移的映射 `RLayoutS2R` 在此特化采用 `decltype(layout(TiledS2R{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L398)

<a id="type-6b50a60131d6c5"></a> **`Sm90AuxLoad::ConsumerStoreCallbacks::previsit`**。

<a id="type-6b50a60131d6c5-f08321"></a> 坐标到存储偏移的映射 `RLayoutS2R` 在此特化采用 `decltype(layout(TiledS2R{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L310)

<a id="type-7dee8833c995ec"></a> **`Sm90AuxLoad::ConsumerStoreCallbacks::previsit`**。

<a id="type-7dee8833c995ec-f08321"></a> 坐标到存储偏移的映射 `RLayoutS2R` 在此特化采用 `decltype(layout(TiledS2R{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L398)

<a id="type-99526ab62c3d1c"></a> **`Sm90AuxLoad::ConsumerStoreCallbacks::previsit`**。

<a id="type-99526ab62c3d1c-f08321"></a> 坐标到存储偏移的映射 `RLayoutS2R` 在此特化采用 `decltype(layout(TiledS2R{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L398)

<a id="type-7a88d6b1734c9e"></a> **`Sm90AuxLoad< 0, EpilogueTile, Element, LayoutOrStrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >`**。

<a id="type-7a88d6b1734c9e-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L455)

<a id="type-7a88d6b1734c9e-ff77f0"></a> 坐标步长 `StrideMNL` 在此特化采用 `gemm::TagToStrideC_t<LayoutOrStrideMNL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L456)

<a id="type-a5448275d74b19"></a> **`Sm90AuxLoad< 0, EpilogueTile, Element, LayoutOrStrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >`**。

<a id="type-a5448275d74b19-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L455)

<a id="type-a5448275d74b19-ff77f0"></a> 坐标步长 `StrideMNL` 在此特化采用 `gemm::TagToStrideC_t<LayoutOrStrideMNL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L456)

<a id="type-3289c4be249375"></a> **`Sm90AuxLoad< 0, EpilogueTile, Element, LayoutOrStrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >`**。

<a id="type-3289c4be249375-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L455)

<a id="type-3289c4be249375-ff77f0"></a> 坐标步长 `StrideMNL` 在此特化采用 `gemm::TagToStrideC_t<LayoutOrStrideMNL>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L456)

<a id="type-7322e17def3e35"></a> **`Sm90AuxLoad< 0, EpilogueTile, Element, LayoutOrStrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >`**。

<a id="type-7322e17def3e35-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L455)

<a id="type-7322e17def3e35-ff77f0"></a> 坐标步长 `StrideMNL` 在此特化采用 `gemm::TagToStrideC_t<LayoutOrStrideMNL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L456)

<a id="type-f17a2d7e5e6813"></a> **`Sm90AuxLoad< Stages, EpilogueTile, cutlass::uint1b_t, StrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >::ConsumerStoreCallbacks::visit`**。

<a id="type-f17a2d7e5e6813-9e2391"></a> 元素或操作数表示 `ElementRegister` 在此特化采用 `typename remove_cvref_t<RTensor>::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L749)

<a id="type-2485da61bc2568"></a> **`Sm90AuxLoad< Stages, EpilogueTile, cutlass::uint1b_t, StrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >::ConsumerStoreCallbacks::visit`**。

<a id="type-2485da61bc2568-9e2391"></a> 元素或操作数表示 `ElementRegister` 在此特化采用 `typename remove_cvref_t<RTensor>::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L749)

<a id="type-152cdade561848"></a> **`Sm90AuxLoad< Stages, EpilogueTile, cutlass::uint1b_t, StrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >::ConsumerStoreCallbacks::visit`**。

<a id="type-152cdade561848-9e2391"></a> 元素或操作数表示 `ElementRegister` 在此特化采用 `typename remove_cvref_t<RTensor>::value_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L749)

<a id="type-c2cd18e1ba8e76"></a> **`Sm90AuxLoad< Stages, EpilogueTile, cutlass::uint1b_t, StrideMNL, SmemLayoutAtom, CopyOpS2R, Alignment, EnableNullptr >::ConsumerStoreCallbacks::visit`**。

<a id="type-c2cd18e1ba8e76-9e2391"></a> 元素或操作数表示 `ElementRegister` 在此特化采用 `typename remove_cvref_t<RTensor>::value_type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L685)

<a id="type-2f02c7f3df4007"></a> **`Sm90AuxStore`**。

<a id="type-2f02c7f3df4007-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L71)

<a id="type-2f02c7f3df4007-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L79)

<a id="type-b760d96f7440bb"></a> **`Sm90AuxStore`**。

<a id="type-b760d96f7440bb-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L71)

<a id="type-b760d96f7440bb-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L79)

<a id="type-f9ba61a4f448c7"></a> **`Sm90AuxStore`**。

<a id="type-f9ba61a4f448c7-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L71)

<a id="type-f9ba61a4f448c7-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L79)

<a id="type-8027986c7d3ad3"></a> **`Sm90AuxStore`**。

<a id="type-8027986c7d3ad3-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L71)

<a id="type-8027986c7d3ad3-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L79)

<a id="type-181cc7f2cebf18"></a> **`Sm90AuxStore`**。

<a id="type-181cc7f2cebf18-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L71)

<a id="type-181cc7f2cebf18-f5d4e4"></a> 共享内存映射 `SmemLayoutTma` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, SmemShapeTma{}, conditional_t<is_m_major, Step<_2,_1>, Step<_1,_2>>{} ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L79)

<a id="type-2ae5b4b57b327e"></a> **`Sm90AuxStore::ConsumerStoreCallbacks::postreduce`**。

<a id="type-2ae5b4b57b327e-dcdc04"></a> 坐标到存储偏移的映射 `RLayoutR2S` 在此特化采用 `decltype(layout(TiledR2S{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L224)

<a id="type-580dee0f02b296"></a> **`Sm90AuxStore::ConsumerStoreCallbacks::postreduce`**。

<a id="type-580dee0f02b296-dcdc04"></a> 坐标到存储偏移的映射 `RLayoutR2S` 在此特化采用 `decltype(layout(TiledR2S{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L224)

<a id="type-eeebb2c153c0df"></a> **`Sm90AuxStore::ConsumerStoreCallbacks::postreduce`**。

<a id="type-eeebb2c153c0df-dcdc04"></a> 坐标到存储偏移的映射 `RLayoutR2S` 在此特化采用 `decltype(layout(TiledR2S{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L257)

<a id="type-2d1042657b8646"></a> **`Sm90AuxStore::ConsumerStoreCallbacks::postreduce`**。

<a id="type-2d1042657b8646-dcdc04"></a> 坐标到存储偏移的映射 `RLayoutR2S` 在此特化采用 `decltype(layout(TiledR2S{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L224)

<a id="type-83cabc1e49c682"></a> **`Sm90AuxStore::ConsumerStoreCallbacks::postvisit`**。

<a id="type-83cabc1e49c682-dcdc04"></a> 坐标到存储偏移的映射 `RLayoutR2S` 在此特化采用 `decltype(layout(TiledR2S{}.get_slice(0).retile_S(RTensor{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L217)

<a id="type-cf07e04e875aa0"></a> **`Sm90AuxStore< 0, EpilogueTile, Element, RoundStyle, LayoutOrStrideMNL, SmemLayoutAtom, CopyOpR2S, Alignment, EnableNullptr >`**。

<a id="type-cf07e04e875aa0-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L303)

<a id="type-cf07e04e875aa0-ff77f0"></a> 坐标步长 `StrideMNL` 在此特化采用 `gemm::TagToStrideC_t<LayoutOrStrideMNL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L304)

<a id="type-0fff2d04a07544"></a> **`Sm90AuxStore< 0, EpilogueTile, Element, RoundStyle, LayoutOrStrideMNL, SmemLayoutAtom, CopyOpR2S, Alignment, EnableNullptr >`**。

<a id="type-0fff2d04a07544-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L303)

<a id="type-0fff2d04a07544-ff77f0"></a> 坐标步长 `StrideMNL` 在此特化采用 `gemm::TagToStrideC_t<LayoutOrStrideMNL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L304)

<a id="type-80947d151db257"></a> **`Sm90AuxStore< 0, EpilogueTile, Element, RoundStyle, LayoutOrStrideMNL, SmemLayoutAtom, CopyOpR2S, Alignment, EnableNullptr >`**。

<a id="type-80947d151db257-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L336)

<a id="type-80947d151db257-ff77f0"></a> 坐标步长 `StrideMNL` 在此特化采用 `gemm::TagToStrideC_t<LayoutOrStrideMNL>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L337)

<a id="type-23795706ef294e"></a> **`Sm90AuxStore< 0, EpilogueTile, Element, RoundStyle, LayoutOrStrideMNL, SmemLayoutAtom, CopyOpR2S, Alignment, EnableNullptr >`**。

<a id="type-23795706ef294e-486e36"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `Element`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L303)

<a id="type-23795706ef294e-ff77f0"></a> 坐标步长 `StrideMNL` 在此特化采用 `gemm::TagToStrideC_t<LayoutOrStrideMNL>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L304)

<a id="type-3ae636457f1e27"></a> **`Sm90ColBroadcast`**。

<a id="type-3ae636457f1e27-7250e4"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `remove_pointer_t<ElementInput_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1240)

<a id="type-e7953bbe2a04a1"></a> **`Sm90ColBroadcast`**。

<a id="type-e7953bbe2a04a1-7250e4"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `remove_pointer_t<ElementInput_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1630)

<a id="type-c7fd9d5056f351"></a> **`Sm90ColBroadcast`**。

<a id="type-c7fd9d5056f351-7250e4"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `remove_pointer_t<ElementInput_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1240)

<a id="type-580b2dca049b41"></a> **`Sm90ColBroadcast`**。

<a id="type-580b2dca049b41-7250e4"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `remove_pointer_t<ElementInput_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1246)

<a id="type-c234d9a8a46c89"></a> **`Sm90ColReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)`。

<a id="type-c234d9a8a46c89-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1511)

<a id="type-0a8339340aa96e"></a> **`Sm90ColReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)`。

<a id="type-0a8339340aa96e-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L916)

<a id="type-9d5e246e4821d4"></a> **`Sm90ColReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)`。

<a id="type-9d5e246e4821d4-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1514)

<a id="type-3d1e16f7e83501"></a> **`Sm90ColReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)`。

<a id="type-3d1e16f7e83501-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1924)

<a id="type-093b18efc78836"></a> **`Sm90ColReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<1>(warp_layout_MN))::value <= 1)`。

<a id="type-093b18efc78836-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1511)

<a id="type-a19331f46f0768"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-a19331f46f0768-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L177)

<a id="type-87e8fa78034624"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-87e8fa78034624-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L177)

<a id="type-60a24755eb087f"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-60a24755eb087f-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L177)

<a id="type-8bb6337737f66f"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-8bb6337737f66f-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L168)

<a id="type-96bb84037dd427"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (cute::is_same_v<Arguments, EmptyArguments>)`。

<a id="type-96bb84037dd427-584add"></a> 元素或操作数表示 `ElementComputeOutput` 在此特化采用 `typename remove_cvref_t<decltype(compute_output(cvt_frg_inputs...))>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L188)

<a id="type-aec7c9e1860394"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (cute::is_same_v<Arguments, EmptyArguments>)`。

<a id="type-aec7c9e1860394-584add"></a> 元素或操作数表示 `ElementComputeOutput` 在此特化采用 `typename remove_cvref_t<decltype(compute_output(cvt_frg_inputs...))>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L188)

<a id="type-ce838af88ba369"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (cute::is_same_v<Arguments, EmptyArguments>)`。

<a id="type-ce838af88ba369-584add"></a> 元素或操作数表示 `ElementComputeOutput` 在此特化采用 `typename remove_cvref_t<decltype(compute_output(cvt_frg_inputs...))>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L188)

<a id="type-504af3a247335b"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (cute::is_same_v<Arguments, EmptyArguments>)，前项的 else 分支`。

<a id="type-504af3a247335b-0beee0"></a> 元素或操作数表示 `ElementComputeOutput` 在此特化采用 `typename remove_cvref_t<decltype(compute_output(cvt_frg_inputs..., params))>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L195)

<a id="type-dd88e003538c93"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (cute::is_same_v<Arguments, EmptyArguments>)，前项的 else 分支`。

<a id="type-dd88e003538c93-0beee0"></a> 元素或操作数表示 `ElementComputeOutput` 在此特化采用 `typename remove_cvref_t<decltype(compute_output(cvt_frg_inputs..., params))>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L195)

<a id="type-74c78a3d8c39ff"></a> **`Sm90Compute::ConsumerStoreCallbacks::Array<ElementOutput, FragmentSize> visit`**。条件 `条件分支 (cute::is_same_v<Arguments, EmptyArguments>)，前项的 else 分支`。

<a id="type-74c78a3d8c39ff-0beee0"></a> 元素或操作数表示 `ElementComputeOutput` 在此特化采用 `typename remove_cvref_t<decltype(compute_output(cvt_frg_inputs..., params))>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_compute_tma_warpspecialized.hpp#L195)

<a id="type-7d76d857a10bbb"></a> **`Sm90EpilogueTmaWarpSpecializedBiasElementwise`**。

<a id="type-7d76d857a10bbb-cadf88"></a> 元素或操作数表示 `ElementT` 随 `Impl::ThreadEpilogueOp` 的关联类型 `ElementAux` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp#L111)

<a id="type-1ae4ac4d2ff49c"></a> **`Sm90EpilogueTmaWarpSpecializedBiasElementwise`**。

<a id="type-1ae4ac4d2ff49c-cadf88"></a> 元素或操作数表示 `ElementT` 随 `Impl::ThreadEpilogueOp` 的关联类型 `ElementAux` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp#L105)

<a id="type-447e9145ce3a25"></a> **`Sm90EpilogueTmaWarpSpecializedBiasElementwise`**。

<a id="type-447e9145ce3a25-cadf88"></a> 元素或操作数表示 `ElementT` 随 `Impl::ThreadEpilogueOp` 的关联类型 `ElementAux` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm90_epilogue_tma_warpspecialized_bias_elementwise.hpp#L111)

<a id="type-96bee544d62ef7"></a> **`Sm90RowBroadcast`**。

<a id="type-96bee544d62ef7-7250e4"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `remove_pointer_t<ElementInput_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L976)

<a id="type-127c2a42565d91"></a> **`Sm90RowBroadcast`**。

<a id="type-127c2a42565d91-7250e4"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `remove_pointer_t<ElementInput_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L1366)

<a id="type-7f86b2de689454"></a> **`Sm90RowBroadcast`**。

<a id="type-7f86b2de689454-7250e4"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `remove_pointer_t<ElementInput_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L976)

<a id="type-bfafeef97d4cfb"></a> **`Sm90RowBroadcast`**。

<a id="type-bfafeef97d4cfb-7250e4"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `remove_pointer_t<ElementInput_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_load_tma_warpspecialized.hpp#L984)

<a id="type-4819a0f9b369fd"></a> **`Sm90RowReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<0>(warp_layout_MN))::value <= 1)`。

<a id="type-4819a0f9b369fd-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1007)

<a id="type-3fff1bdc415299"></a> **`Sm90RowReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<0>(warp_layout_MN))::value <= 1)`。

<a id="type-3fff1bdc415299-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1011)

<a id="type-ecc31a9ce76178"></a> **`Sm90RowReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<0>(warp_layout_MN))::value <= 1)`。

<a id="type-ecc31a9ce76178-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1420)

<a id="type-69490ff4cd185f"></a> **`Sm90RowReduction::ConsumerStoreCallbacks::reduce`**。条件 `条件分支 (IsAtomic)，前项的 else 分支，条件分支 (decltype(size<0>(warp_layout_MN))::value <= 1)`。

<a id="type-69490ff4cd185f-77a698"></a> 元素或操作数表示 `ElementGmem` 在此特化采用 `conditional_t<FinalReduction, ElementCompute volatile, ElementCompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1007)

<a id="type-874f040042fa98"></a> **`Sm90RowReduction::ConsumerStoreCallbacks::visit`**。条件 `条件分支 (VisitCheckOOB)，前项的 else 分支`。

<a id="type-874f040042fa98-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L859)

<a id="type-0f2ffbfbc7c568"></a> **`Sm90RowReduction::ConsumerStoreCallbacks::visit`**。条件 `条件分支 (VisitCheckOOB)，前项的 else 分支`。

<a id="type-0f2ffbfbc7c568-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L863)

<a id="type-ac78a4fd543d7a"></a> **`Sm90RowReduction::ConsumerStoreCallbacks::visit`**。条件 `条件分支 (VisitCheckOOB)，前项的 else 分支`。

<a id="type-ac78a4fd543d7a-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L1272)

<a id="type-3fa3aab8bed02e"></a> **`Sm90RowReduction::ConsumerStoreCallbacks::visit`**。条件 `条件分支 (VisitCheckOOB)，前项的 else 分支`。

<a id="type-3fa3aab8bed02e-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/fusion/sm90_visitor_store_tma_warpspecialized.hpp#L859)

<a id="type-b813d3eacbbbad"></a> **`Sm90ScatterPtrArray`**。

<a id="type-b813d3eacbbbad-0d2fce"></a> 共享内存侧类型 `SmemShape` 在此特化采用 `decltype(make_shape(size(make_layout(get<0>(EpilogueTile{}))), size(make_layout(get<1>(EpilogueTile{})))))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L64)

<a id="type-b813d3eacbbbad-26a56a"></a> 共享内存映射 `SmemLayout` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtom{}, SmemShape{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L65)

<a id="type-b813d3eacbbbad-2209db"></a> 元素或操作数表示 `ElementIndex` 在此特化采用 `int32_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L67)

<a id="type-b813d3eacbbbad-c922e0"></a> 坐标步长 `StrideIndex` 在此特化采用 `decltype(replace<1-MajorMode>(Stride<_0,_0,_0>{}, Int<1>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L71)

<a id="type-5a541170c44988"></a> **`Sm90ScatterPtrArray::get_consumer_store_callbacks`**。

<a id="type-5a541170c44988-f312a9"></a> tile 的表示 `TiledR2GRed` 在此特化采用 `decltype(tiled_r2g_red)`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L324)

<a id="type-5a541170c44988-8ebacd"></a> tile 的表示 `TiledR2GStg` 在此特化采用 `decltype(tiled_r2g_stg)`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/epilogue/fusion/sm90_visitor_scatter.hpp#L325)

<a id="type-497748adfc799c"></a> **`Sm90TmaBuilderImpl`**。

<a id="type-497748adfc799c-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L261)

<a id="type-497748adfc799c-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L263)

<a id="type-497748adfc799c-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L264)

<a id="type-497748adfc799c-1e02ad"></a> 坐标步长 `UnderlyingGmemStrideTypeC` 在此特化采用 `remove_pointer_t<GmemStrideTypeC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L266)

<a id="type-497748adfc799c-27cc9d"></a> 坐标步长 `UnderlyingGmemStrideTypeD` 在此特化采用 `remove_pointer_t<GmemStrideTypeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L267)

<a id="type-4fe3d7e8fecea6"></a> **`Sm90TmaBuilderImpl`**。

<a id="type-4fe3d7e8fecea6-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L305)

<a id="type-4fe3d7e8fecea6-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L307)

<a id="type-4fe3d7e8fecea6-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L308)

<a id="type-4fe3d7e8fecea6-1e02ad"></a> 坐标步长 `UnderlyingGmemStrideTypeC` 在此特化采用 `remove_pointer_t<GmemStrideTypeC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L310)

<a id="type-4fe3d7e8fecea6-27cc9d"></a> 坐标步长 `UnderlyingGmemStrideTypeD` 在此特化采用 `remove_pointer_t<GmemStrideTypeD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L311)

<a id="type-7ac9fbc04976d5"></a> **`Sm90TmaBuilderImpl`**。

<a id="type-7ac9fbc04976d5-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L305)

<a id="type-7ac9fbc04976d5-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L307)

<a id="type-7ac9fbc04976d5-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L308)

<a id="type-7ac9fbc04976d5-1e02ad"></a> 坐标步长 `UnderlyingGmemStrideTypeC` 在此特化采用 `remove_pointer_t<GmemStrideTypeC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L310)

<a id="type-7ac9fbc04976d5-27cc9d"></a> 坐标步长 `UnderlyingGmemStrideTypeD` 在此特化采用 `remove_pointer_t<GmemStrideTypeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L311)

<a id="type-f4f023cadc6c27"></a> **`Sm90TmaBuilderImpl`**。

<a id="type-f4f023cadc6c27-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L305)

<a id="type-f4f023cadc6c27-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L307)

<a id="type-f4f023cadc6c27-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L308)

<a id="type-f4f023cadc6c27-1e02ad"></a> 坐标步长 `UnderlyingGmemStrideTypeC` 在此特化采用 `remove_pointer_t<GmemStrideTypeC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L310)

<a id="type-f4f023cadc6c27-27cc9d"></a> 坐标步长 `UnderlyingGmemStrideTypeD` 在此特化采用 `remove_pointer_t<GmemStrideTypeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L311)

<a id="type-9383c227ca020d"></a> **`Sm90TmaBuilderImpl`**。

<a id="type-9383c227ca020d-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L270)

<a id="type-9383c227ca020d-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L272)

<a id="type-9383c227ca020d-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L273)

<a id="type-dd274980566626"></a> **`SsdEpilogue`**。

<a id="type-dd274980566626-248896"></a> 元素或操作数表示 `ElementY` 在此特化采用 `Element_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L62)

<a id="type-dd274980566626-ed634c"></a> 元素或操作数表示 `ElementP` 在此特化采用 `Element_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L63)

<a id="type-dd274980566626-a4e865"></a> 元素或操作数表示 `ElementX` 在此特化采用 `Element_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L65)

<a id="type-dd274980566626-02427f"></a> 元素或操作数表示 `ElementZ` 在此特化采用 `Element_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L66)

<a id="type-dd274980566626-afafb0"></a> 坐标步长 `StrideY` 在此特化采用 `tuple<_1, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L116)

<a id="type-dd274980566626-2bcdd5"></a> 坐标步长 `StrideP` 在此特化采用 `tuple<int, _1, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L117)

<a id="type-dd274980566626-16d581"></a> 坐标步长 `StrideZ` 在此特化采用 `tuple<_1, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L118)

<a id="type-dd274980566626-609ad5"></a> 坐标到存储偏移的映射 `LayoutY` 在此特化采用 `decltype(make_layout(make_shape(L, D, int32_t(0), int32_t(0)), make_stride(_1{}, int32_t(0), L, int32_t(0))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L120)

<a id="type-dd274980566626-893de2"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 `decltype(make_layout(make_shape(D, N, int32_t(0)), make_stride(N, _1{}, D*N)))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L122)

<a id="type-dd274980566626-6d8f77"></a> 坐标到存储偏移的映射 `LayoutD_2D` 在此特化采用 `decltype(make_layout(make_shape(D, int32_t(0)), make_stride(_1{}, D)))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L124)

<a id="type-dd274980566626-0bb16f"></a> 坐标到存储偏移的映射 `LayoutD_1D` 在此特化采用 `decltype(make_layout(make_shape(_1{}, int32_t(0)), make_stride(_0{}, _1{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L125)

<a id="type-dd274980566626-44d2b4"></a> 坐标到存储偏移的映射 `LayoutZ` 在此特化采用 `decltype(make_layout(make_shape(L, D, int32_t(0), int32_t(0)), make_stride(_1{}, int32_t(0), L, int32_t(0))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L131)

<a id="type-5d62a6bffb9cb9"></a> **`SsdEpilogue::SharedStorage`**。

<a id="type-5d62a6bffb9cb9-66b0f7"></a> 张量存储类型 `TensorStorage` 在此特化采用 `CollectiveStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L111)

<a id="type-276c939a1cc80c"></a> **`SsdEpilogue::load_d`**。条件 `条件分支 (D_HAS_HDIM)，条件分支 (lane_predicate)`。

<a id="type-276c939a1cc80c-641042"></a> 同步对象 `BarrierType` 随 `EpiloadPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L238)

<a id="type-23eb182189494e"></a> **`SsdEpilogue::load_z`**。条件 `条件分支 (HAS_Z)，条件分支 (lane_predicate)`。

<a id="type-23eb182189494e-a05af6"></a> 同步对象 `BarrierType` 随 `EpiLoadPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/collective/sm90_ssd_epilogue.hpp#L323)

<a id="type-9bc6ead424dcb3"></a> **`UnusedFusionOp`**。

<a id="type-9bc6ead424dcb3-e4c256"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L690)

<a id="type-9bc6ead424dcb3-d3aa5d"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L704)

<a id="type-9bc6ead424dcb3-736e39"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename Schedule::ElementT, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L705)

<a id="type-9bc6ead424dcb3-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L726)

<a id="type-9bc6ead424dcb3-abaa7b"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L728)

<a id="type-9bc6ead424dcb3-43ee41"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L729)

<a id="type-17644c85cf9137"></a> **`UnusedFusionOp`**。

<a id="type-17644c85cf9137-e4c256"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L744)

<a id="type-17644c85cf9137-d3aa5d"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L758)

<a id="type-17644c85cf9137-736e39"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename Schedule::ElementT, EpilogueTile_MN>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L759)

<a id="type-17644c85cf9137-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L780)

<a id="type-17644c85cf9137-abaa7b"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L782)

<a id="type-17644c85cf9137-43ee41"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L783)

<a id="type-8fc6ee1aa6af23"></a> **`UnusedFusionOp`**。

<a id="type-8fc6ee1aa6af23-e4c256"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(detail::sm90_compute_tile_shape_or_override< ElementD, EpilogueTileType, Schedule, TileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L744)

<a id="type-8fc6ee1aa6af23-d3aa5d"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L758)

<a id="type-8fc6ee1aa6af23-736e39"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename Schedule::ElementT, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L759)

<a id="type-8fc6ee1aa6af23-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L780)

<a id="type-8fc6ee1aa6af23-abaa7b"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L782)

<a id="type-8fc6ee1aa6af23-43ee41"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `gemm::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm90_builder.inl#L783)

[返回SM90 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
