# SM120 attention · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-17adbd683ab76f"></a> **`::attention_kernel_ws`**。

<a id="type-17adbd683ab76f-b1b10e"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `CollectiveMainloopFwd<Ktraits, Is_causal>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/attention_kernel.h#L75)

<a id="type-17adbd683ab76f-e65e62"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `CollectiveEpilogueFwd<Ktraits>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/attention_kernel.h#L76)

<a id="type-e52f739997c90f"></a> **`::run_flash_fwd`**。

<a id="type-e52f739997c90f-4d9b4c"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `nvfp4_attention::CollectiveMainloopFwd<Kernel_traits, Is_causal>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L46)

<a id="type-e52f739997c90f-8a1941"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `nvfp4_attention::CollectiveEpilogueFwd<Kernel_traits>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/api/launcher.h#L47)

<a id="type-8eabc9a2ade060"></a> **`::thrfrg_SFA`**。

<a id="type-8eabc9a2ade060-3ce396"></a> 坐标到存储偏移的映射 `AtomLayoutSFA_TV` 随 `Atom::Traits` 的关联类型 `SFALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L402)

<a id="type-3dcbfd68181c5a"></a> **`::thrfrg_SFB`**。

<a id="type-3dcbfd68181c5a-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L429)

<a id="type-a71781dc18f8ee"></a> **`BlockScaledConfig`**。

<a id="type-a71781dc18f8ee-1b67ab"></a> 缩放表示 `BlkScaledChunk` 在此特化采用 `BlockScaledBasicChunk<SFVecSize>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L42)

<a id="type-a71781dc18f8ee-6d9562"></a> `mnBasicBlockShape` 的形状在该实例绑定为 16×4。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L46)

<a id="type-a71781dc18f8ee-b5d85e"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16, _4>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L47)

<a id="type-a71781dc18f8ee-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L49)

<a id="type-a71781dc18f8ee-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L50)

<a id="type-a71781dc18f8ee-3f6a71"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `decltype(blocked_product( SfAtom{}, make_layout(make_shape(int32_t(0), int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0), int32_t(0)))))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L55)

<a id="type-79d0b88b337092"></a> **`BlockScaledConfig::deduce_smem_layoutSFKV`**。

<a id="type-79d0b88b337092-886681"></a> 共享内存映射 `SmemLayoutAtomSFK` 在此特化采用 `decltype(make_layout(sSFK_shape{}, sSFK_stride{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L114)

<a id="type-f3e278b956737c"></a> **`BlockScaledConfig::deduce_smem_layoutSFQ`**。

<a id="type-f3e278b956737c-811378"></a> 共享内存映射 `SmemLayoutAtomSFQ` 在此特化采用 `decltype(make_layout(sSFQ_shape{}, sSFQ_stride{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L92)

<a id="type-18ed2e312a243c"></a> **`BlockScaledConfig::deduce_smem_layoutSFVt`**。

<a id="type-18ed2e312a243c-f77d66"></a> 共享内存映射 `SmemLayoutAtomSFVt` 在此特化采用 `decltype(make_layout(sSFVt_shape{}, sSFVt_stride{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L137)

<a id="type-3b66cc7e28636d"></a> **`CollectiveMainloopFwd`**。

<a id="type-3b66cc7e28636d-9838c6"></a> `ShapeQKV` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L59)

<a id="type-3b66cc7e28636d-310f09"></a> `StrideQKV` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L60)

<a id="type-3b66cc7e28636d-5073e2"></a> `ShapeSF` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L61)

<a id="type-254581b616b15f"></a> **`CollectiveMainloopFwd::mma`**。条件 `条件分支 (std::is_same_v<ElementDS, float>)，前项的 else 分支`。

<a id="type-254581b616b15f-194241"></a> 元素或操作数表示 `ElementDSVec` 在此特化采用 `Array<ElementDS, 4>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L638)

<a id="type-ef732d2c138b71"></a> **`CollectiveMainloopFwd::thrfrg_SFA`**。

<a id="type-ef732d2c138b71-3ce396"></a> 坐标到存储偏移的映射 `AtomLayoutSFA_TV` 随 `Atom::Traits` 的关联类型 `SFALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L252)

<a id="type-c8e20e2e489384"></a> **`CollectiveMainloopFwd::thrfrg_SFB`**。

<a id="type-c8e20e2e489384-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L279)

<a id="type-66191bf60e9a9e"></a> **`Flash_fwd_kernel_traits`**。

<a id="type-66191bf60e9a9e-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L96)

<a id="type-66191bf60e9a9e-db5924"></a> `TileShape_MNK` 的形状在该实例绑定为 `Shape<Int<kBlockM>, Int<kBlockN>, Int<kHeadDim>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L101)

<a id="type-66191bf60e9a9e-3ee973"></a> `PermTileM` 的编译期表示在该实例绑定为 `Int<kBlockMPerWG>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L104)

<a id="type-66191bf60e9a9e-a19a0b"></a> tile 的表示 `PermTileN` 在此特化采用 `_32`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L105)

<a id="type-66191bf60e9a9e-04fe4f"></a> `PermTileK` 的编译期表示在该实例绑定为 `Int<kHeadDim>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L106)

<a id="type-66191bf60e9a9e-9ee4cb"></a> 元素或操作数表示 `ElementQMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element< Element>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L108)

<a id="type-66191bf60e9a9e-efd34f"></a> 元素或操作数表示 `ElementKMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element< Element>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L111)

<a id="type-66191bf60e9a9e-1ff464"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_4, _1, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L115)

<a id="type-66191bf60e9a9e-24810a"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma(SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}, AtomLayoutMNK{}, Tile<PermTileM, PermTileN, PermTileK>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L117)

<a id="type-66191bf60e9a9e-3396e0"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(make_tiled_mma(SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}, AtomLayoutMNK{}, Tile<PermTileM, _32, PermTileK>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L121)

<a id="type-66191bf60e9a9e-04a065"></a> `AtomLayoutMNK_Full` 的坐标映射在该实例绑定为 `Layout<Shape<_8, _1, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L125)

<a id="type-66191bf60e9a9e-90c11a"></a> 矩阵乘加路径 `TiledMmaQK_Full` 在此特化采用 `decltype(make_tiled_mma( SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}, AtomLayoutMNK_Full{}, Tile<Int<kBlockM>, PermTileN, PermTileK>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L126)

<a id="type-66191bf60e9a9e-f43323"></a> 矩阵乘加路径 `TiledMmaPV_Full` 在此特化采用 `decltype(make_tiled_mma(SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}, AtomLayoutMNK_Full{}, Tile<Int<kBlockM>, _32, PermTileK>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L129)

<a id="type-66191bf60e9a9e-49b141"></a> `AtomLayoutMNK_Store` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kStoreBlockM / 16>, _1, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L132)

<a id="type-66191bf60e9a9e-80e441"></a> 矩阵乘加路径 `TiledMmaPV_Store` 在此特化采用 `decltype(make_tiled_mma( SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4{}, AtomLayoutMNK_Store{}, Tile<Int<kStoreBlockM>, _32, PermTileK>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L133)

<a id="type-66191bf60e9a9e-bf725d"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L139)

<a id="type-66191bf60e9a9e-786651"></a> 全局搬运的 tile 映射 `GmemTiledCopySF` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L140)

<a id="type-66191bf60e9a9e-e8b6a3"></a> 共享内存映射 `SmemLayoutAtomQ` 在此特化采用 `decltype(gemm::collective::detail::sm120_rr_smem_selector< Element, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L142)

<a id="type-66191bf60e9a9e-6e7352"></a> 共享内存映射 `SmemLayoutAtomK` 在此特化采用 `decltype(gemm::collective::detail::sm120_rr_smem_selector< Element, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L144)

<a id="type-66191bf60e9a9e-4893fc"></a> 共享内存映射 `SmemLayoutAtomV` 在此特化采用 `decltype(gemm::collective::detail::sm120_rr_smem_selector< Element, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L146)

<a id="type-66191bf60e9a9e-53da42"></a> 共享内存映射 `SmemLayoutAtomVt` 在此特化采用 `decltype(gemm::collective::detail::sm120_rr_smem_selector< Element, decltype(size<1>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L148)

<a id="type-66191bf60e9a9e-949bae"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQ{}, select<0, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L151)

<a id="type-66191bf60e9a9e-fa498f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomK{}, make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L153)

<a id="type-66191bf60e9a9e-3954ad"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomV{}, make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L157)

<a id="type-66191bf60e9a9e-3f2f33"></a> 共享内存映射 `SmemLayoutVt` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomVt{}, make_shape(shape<2>(TileShape_MNK{}), shape<1>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L161)

<a id="type-66191bf60e9a9e-b0f06a"></a> `SmemLayoutAtomDS` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockM>, Int<kBlockN>>, Stride<_0, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L165)

<a id="type-66191bf60e9a9e-239708"></a> 共享内存映射 `SmemLayoutDS` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomDS{}, make_shape(shape<0>(TileShape_MNK{}), shape<1>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L166)

<a id="type-66191bf60e9a9e-a4efec"></a> 缩放表示 `BlkScaledConfig` 在此特化采用 `nvfp4_attention::BlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L175)

<a id="type-66191bf60e9a9e-c55ae2"></a> 共享内存映射 `SmemLayoutAtomSFQ` 在此特化采用 `decltype(BlkScaledConfig::deduce_smem_layoutSFQ(TiledMmaQK{}, TileShape_MNK{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L179)

<a id="type-66191bf60e9a9e-5ba33e"></a> 共享内存映射 `SmemLayoutAtomSFK` 在此特化采用 `decltype(BlkScaledConfig::deduce_smem_layoutSFKV(TiledMmaQK{}, TileShape_MNK{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L182)

<a id="type-66191bf60e9a9e-df97d5"></a> 共享内存映射 `SmemLayoutAtomSFV` 在此特化采用 `decltype(BlkScaledConfig::deduce_smem_layoutSFKV(TiledMmaPV{}, TileShape_MNK{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L185)

<a id="type-66191bf60e9a9e-776c3d"></a> 共享内存映射 `SmemLayoutAtomSFVt` 在此特化采用 `decltype(BlkScaledConfig::deduce_smem_layoutSFVt( TiledMmaPV{}, Shape<Int<kBlockM>, Int<kHeadDim>, Int<kBlockN>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L188)

<a id="type-66191bf60e9a9e-396d0a"></a> 坐标到存储偏移的映射 `LayoutSFP` 在此特化采用 `decltype(make_layout(make_shape(make_shape(_16{}, _4{}), _1{}, Int<kBlockN / 64>{}), make_stride(make_stride(_0{}, _1{}), _0{}, _4{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L191)

<a id="type-66191bf60e9a9e-0068bf"></a> 坐标到存储偏移的映射 `LayoutP` 在此特化采用 `decltype(make_layout(make_shape(make_shape(_8{}, _2{}, _2{}), _1{}, Int<kBlockN / 64>{}), make_stride(make_stride(_1{}, _8{}, _16{}), _0{}, _32{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L195)

<a id="type-66191bf60e9a9e-e58d7d"></a> 共享内存映射 `SmemLayoutSFQ` 在此特化采用 `decltype(make_layout(shape(SmemLayoutAtomSFQ{}), stride(SmemLayoutAtomSFQ{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L199)

<a id="type-66191bf60e9a9e-1ed1a7"></a> 共享内存映射 `SmemLayoutSFK` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFK{}), Int<kStages>{}), append(stride(SmemLayoutAtomSFK{}), size(filter_zeros(SmemLayoutAtomSFK{})))))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L202)

<a id="type-66191bf60e9a9e-ad78b2"></a> 共享内存映射 `SmemLayoutSFV` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFV{}), Int<kStages>{}), append(stride(SmemLayoutAtomSFV{}), size(filter_zeros(SmemLayoutAtomSFV{})))))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L206)

<a id="type-66191bf60e9a9e-04f75f"></a> 共享内存映射 `SmemLayoutSFVt` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFVt{}), Int<kStages>{}), append(stride(SmemLayoutAtomSFVt{}), size(filter_zeros(SmemLayoutAtomSFVt{})))))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L210)

<a id="type-66191bf60e9a9e-53d583"></a> 共享内存映射 `SmemLayoutAtomO` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GMMA::Major::K, ElementOut, Int<kStoreBlockM>, decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L214)

<a id="type-66191bf60e9a9e-d807e8"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomO{}, make_shape(Int<kStoreBlockM>{}, Int<kHeadDim>{}), Step<_1, _2>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L217)

<a id="type-66191bf60e9a9e-043fac"></a> 共享内存映射 `SmemLayoutO_Half` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomO{}, make_shape(Int<kBlockMPerWG>{}, Int<kHeadDim>{}), Step<_1, _2>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L220)

<a id="type-66191bf60e9a9e-37d8ed"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<kStages>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L228)

<a id="type-66191bf60e9a9e-25fe11"></a> 主循环路径 `MainloopPipelineQ` 在此特化采用 `PipelineTmaAsync<1>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L231)

<a id="type-66191bf60e9a9e-43250c"></a> 回写路径 `EpilogueBarrier` 在此特化采用 `typename nvfp4_attention::OrderedSequenceBarrierVarGroupSize<EpiStages, 2>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L235)

<a id="type-66191bf60e9a9e-d2b048"></a> 同步对象 `MathOrderBarrier` 在此特化采用 `nvfp4_attention::OrderedSequenceBarrier<2, 2>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L238)

<a id="type-7b34fb141fde8d"></a> **`MMA_Traits<SM120::BLOCKSCALED::SM120_16x32x64_TN_VS_NVFP4>`**。

<a id="type-7b34fb141fde8d-62c29a"></a> `SFALayout` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_2, _2, _8>, _64>, Stride<Stride<_8, _0, _1>, _16>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L362)

<a id="type-7b34fb141fde8d-7499ce"></a> `SFBLayout` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_4, _8>, _64>, Stride<Stride<_8, _1>, _32>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L364)

<a id="type-5b012161f17cab"></a> **`MMA_Traits<SM120::BLOCKSCALED::SM120_16x64x64_TN_VS_NVFP4>`**。

<a id="type-5b012161f17cab-62c29a"></a> `SFALayout` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_2, _2, _8>, _64>, Stride<Stride<_8, _0, _1>, _16>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L388)

<a id="type-5b012161f17cab-6881fc"></a> `SFBLayout` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_4, _8>, _64>, Stride<Stride<_0, _1>, _8>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L390)

<a id="type-5b92190bca22c2"></a> **`OrderedSequenceBarrier`**。

<a id="type-5b92190bca22c2-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/barrier.cuh#L40)

<a id="type-8a19e20e4c1939"></a> **`OrderedSequenceBarrierStart`**。

<a id="type-8a19e20e4c1939-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/barrier.cuh#L111)

<a id="type-9a29994342570d"></a> **`OrderedSequenceBarrierVarGroupSize`**。

<a id="type-9a29994342570d-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/barrier.cuh#L185)

<a id="type-45f5886d153db6"></a> **`OrderedSequenceBarrierVarGroupSizeSharedStorage`**。

<a id="type-45f5886d153db6-1abe41"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/primitives/barrier.cuh#L176)

<a id="type-0503457492fb2d"></a> **`SM120_16x32x64_TN_VS_NVFP4`**。

<a id="type-0503457492fb2d-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L97)

<a id="type-0503457492fb2d-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L98)

<a id="type-99dfc483fa6690"></a> **`SM120_16x64x64_TN_VS_NVFP4`**。

<a id="type-99dfc483fa6690-cad2db"></a> `SFARegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L232)

<a id="type-99dfc483fa6690-f1a855"></a> `SFBRegisters` 需要 1 份 `RegTypeSF`，即该操作数接口的数组长度。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L233)

[返回SM120 attention 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
