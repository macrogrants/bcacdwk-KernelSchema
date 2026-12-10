# SM120 epilogue · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-81a0e69a65bf0f"></a> **`::sm120_get_epilogue_smem_swizzle_layout_atom`**。

<a id="type-81a0e69a65bf0f-65d794"></a> 元素或操作数表示 `Element` 在此特化采用 `conditional_t< is_same_v<Element_, float_e3m2_t> &#124;&#124; is_same_v<Element_, float_e2m3_t>, uint8_t, Element_ >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L123)

<a id="type-57ddc3db051495"></a> **`::sm120_get_epilogue_smem_swizzle_layout_atom`**。

<a id="type-57ddc3db051495-65d794"></a> 元素或操作数表示 `Element` 在此特化采用 `conditional_t< is_same_v<Element_, float_e3m2_t> &#124;&#124; is_same_v<Element_, float_e2m3_t>, uint8_t, Element_ >`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L123)

<a id="type-5cb9bc2ead4c6a"></a> **`::sm120_get_epilogue_smem_swizzle_layout_atom`**。

<a id="type-5cb9bc2ead4c6a-65d794"></a> 元素或操作数表示 `Element` 在此特化采用 `conditional_t< is_same_v<Element_, float_e3m2_t> &#124;&#124; is_same_v<Element_, float_e2m3_t>, uint8_t, Element_ >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L123)

<a id="type-00ce0df5af236b"></a> **`::sm120_get_tma_dispatch_policy`**。

<a id="type-00ce0df5af236b-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L85)

<a id="type-b19822808cfa96"></a> **`::sm120_get_tma_dispatch_policy`**。

<a id="type-b19822808cfa96-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L85)

<a id="type-46b56ac1b8ca33"></a> **`::sm120_get_tma_dispatch_policy`**。

<a id="type-46b56ac1b8ca33-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L85)

<a id="type-8b1784ae609c15"></a> **`Arguments`**。

<a id="type-8b1784ae609c15-b0695e"></a> `StrideNormConst` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L153)

<a id="type-8b1784ae609c15-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L157)

<a id="type-8b1784ae609c15-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L158)

<a id="type-8b1784ae609c15-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L281)

<a id="type-8b1784ae609c15-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L538)

<a id="type-15e63e4e573ab8"></a> **`Arguments`**。

<a id="type-15e63e4e573ab8-b0695e"></a> `StrideNormConst` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L153)

<a id="type-15e63e4e573ab8-7e8e47"></a> `StrideAlpha` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L157)

<a id="type-15e63e4e573ab8-d2f57d"></a> `StrideBeta` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L158)

<a id="type-15e63e4e573ab8-d52380"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_1,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L281)

<a id="type-15e63e4e573ab8-05550b"></a> `StrideBias` 的步幅描述在该实例绑定为 `Stride<_0,_1,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_callbacks_tma_warpspecialized.hpp#L538)

<a id="type-465e0d8171afdd"></a> **`CallbacksBuilder`**。

<a id="type-465e0d8171afdd-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L272)

<a id="type-465e0d8171afdd-86f630"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L273)

<a id="type-a3ab842685113f"></a> **`CallbacksBuilder`**。

<a id="type-a3ab842685113f-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L270)

<a id="type-a3ab842685113f-86f630"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L271)

<a id="type-5f2464444f82c9"></a> **`CallbacksBuilder`**。

<a id="type-5f2464444f82c9-d89f7f"></a> 坐标步长 `GmemStrideTypeAux` 在此特化采用 `gemm::TagToStrideC_t<typename FusionOp::GmemLayoutTagAux>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L270)

<a id="type-5f2464444f82c9-86f630"></a> 共享内存映射 `SmemLayoutAtomAux` 在此特化采用 `decltype(detail::sm90_get_epilogue_smem_swizzle_layout_atom< GmemStrideTypeAux, typename FusionOp::ElementAux, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L271)

<a id="type-e50c52b9e3bf09"></a> **`CollectiveEpilogueFwd`**。

<a id="type-e50c52b9e3bf09-db5924"></a> `TileShape_MNK` 的形状在该实例绑定为 `Shape<Int<kBlockM>, Int<kBlockN>, Int<kHeadDim>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L71)

<a id="type-e50c52b9e3bf09-99b02a"></a> `TileShape_O` 的形状在该实例绑定为 `Shape<Int<kStoreBlockM>, Int<kHeadDim>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L72)

<a id="type-e50c52b9e3bf09-20102d"></a> 全局搬运的 tile 映射 `GmemTiledCopyOTMA` 在此特化采用 `SM90_TMA_STORE`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L77)

<a id="type-e50c52b9e3bf09-7db3e0"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape<Int<NumMmaThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L85)

<a id="type-e50c52b9e3bf09-6ba056"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<DefaultCopy, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L88)

<a id="type-e50c52b9e3bf09-c1aee5"></a> `ShapeO` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L97)

<a id="type-e50c52b9e3bf09-cc0562"></a> `StrideO` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L98)

<a id="type-e50c52b9e3bf09-2fc37d"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue.cuh#L99)

<a id="type-797f4acea7801f"></a> **`LSEWriter`**。

<a id="type-797f4acea7801f-db24b1"></a> `ShapeLSE` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L37)

<a id="type-797f4acea7801f-2fc37d"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L38)

<a id="type-027d19003e47e8"></a> **`OutputWriter`**。

<a id="type-027d19003e47e8-20102d"></a> 全局搬运的 tile 映射 `GmemTiledCopyOTMA` 在此特化采用 `SM90_TMA_STORE`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L34)

<a id="type-027d19003e47e8-c1aee5"></a> `ShapeO` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L43)

<a id="type-027d19003e47e8-cc0562"></a> `StrideO` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L44)

<a id="type-4b4aa2a5f7cd35"></a> **`OutputWriter::store_zero`**。

<a id="type-4b4aa2a5f7cd35-538bcb"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout< Shape<Int<NumMmaThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L129)

<a id="type-4b4aa2a5f7cd35-6ba056"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<DefaultCopy, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L132)

<a id="type-085cfd3c2712f2"></a> **`Sm120BlockScaleFactorColStore`**。

<a id="type-085cfd3c2712f2-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L540)

<a id="type-085cfd3c2712f2-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L551)

<a id="type-8cb5f88ec4ac82"></a> **`Sm120BlockScaleFactorColStore`**。

<a id="type-8cb5f88ec4ac82-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L540)

<a id="type-8cb5f88ec4ac82-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L551)

<a id="type-c0c44e18002425"></a> **`Sm120BlockScaleFactorColStore::get_consumer_store_callbacks`**。

<a id="type-c0c44e18002425-ed4ab4"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFVecSize, UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L844)

<a id="type-ca6de5e66dc04f"></a> **`Sm120BlockScaleFactorColStore::get_consumer_store_callbacks`**。

<a id="type-ca6de5e66dc04f-ed4ab4"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFVecSize, UMMA::Major::MN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L844)

<a id="type-75623fa9a8e6c5"></a> **`Sm120BlockScaleFactorRowStore`**。

<a id="type-75623fa9a8e6c5-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L86)

<a id="type-75623fa9a8e6c5-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L97)

<a id="type-6fff205db85b23"></a> **`Sm120BlockScaleFactorRowStore`**。

<a id="type-6fff205db85b23-ca945a"></a> `NormalConstStrideMNL` 的步幅描述在该实例绑定为 `Stride<_0,_0,int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L86)

<a id="type-6fff205db85b23-0b2e51"></a> 元素或操作数表示 `UnderlyingElementBlockScaleFactor` 在此特化采用 `remove_pointer_t<ElementBlockScaleFactor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L97)

<a id="type-bd0c26d7587b89"></a> **`Sm120BlockScaleFactorRowStore::get_consumer_store_callbacks`**。

<a id="type-bd0c26d7587b89-3d7b04"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L462)

<a id="type-47ca50a6614dfe"></a> **`Sm120BlockScaleFactorRowStore::get_consumer_store_callbacks`**。

<a id="type-47ca50a6614dfe-3d7b04"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 在此特化采用 `detail::Sm1xxBlockScaledOutputConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm120_visitor_store_tma_warpspecialized.hpp#L462)

<a id="type-6964218fd1baab"></a> **`Sm120TmaBuilderImpl`**。

<a id="type-6964218fd1baab-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L353)

<a id="type-6964218fd1baab-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L355)

<a id="type-6964218fd1baab-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L356)

<a id="type-6964218fd1baab-1e02ad"></a> 坐标步长 `UnderlyingGmemStrideTypeC` 在此特化采用 `remove_pointer_t<GmemStrideTypeC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L358)

<a id="type-6964218fd1baab-27cc9d"></a> 坐标步长 `UnderlyingGmemStrideTypeD` 在此特化采用 `remove_pointer_t<GmemStrideTypeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L359)

<a id="type-6964218fd1baab-1199d0"></a> 共享内存映射 `SmemLayoutAtomC` 在此特化采用 `decltype(detail::sm120_get_epilogue_smem_swizzle_layout_atom<UnderlyingGmemStrideTypeC, ElementC, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L376)

<a id="type-6964218fd1baab-f50e54"></a> 共享内存映射 `SmemLayoutAtomD` 在此特化采用 `decltype(detail::sm120_get_epilogue_smem_swizzle_layout_atom<UnderlyingGmemStrideTypeD, ElementD, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L377)

<a id="type-14d2c6475cba39"></a> **`Sm120TmaBuilderImpl`**。

<a id="type-14d2c6475cba39-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L351)

<a id="type-14d2c6475cba39-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L353)

<a id="type-14d2c6475cba39-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L354)

<a id="type-14d2c6475cba39-1e02ad"></a> 坐标步长 `UnderlyingGmemStrideTypeC` 在此特化采用 `remove_pointer_t<GmemStrideTypeC>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L356)

<a id="type-14d2c6475cba39-27cc9d"></a> 坐标步长 `UnderlyingGmemStrideTypeD` 在此特化采用 `remove_pointer_t<GmemStrideTypeD>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L357)

<a id="type-14d2c6475cba39-1199d0"></a> 共享内存映射 `SmemLayoutAtomC` 在此特化采用 `decltype(detail::sm120_get_epilogue_smem_swizzle_layout_atom<UnderlyingGmemStrideTypeC, ElementC, EpilogueTile_MN>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L374)

<a id="type-14d2c6475cba39-f50e54"></a> 共享内存映射 `SmemLayoutAtomD` 在此特化采用 `decltype(detail::sm120_get_epilogue_smem_swizzle_layout_atom<UnderlyingGmemStrideTypeD, ElementD, EpilogueTile_MN>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L375)

<a id="type-0970afde191d8c"></a> **`Sm120TmaBuilderImpl`**。

<a id="type-0970afde191d8c-316d87"></a> 全局内存映射 `GmemLayoutTagC` 在此特化采用 `conditional_t<is_void_v<ElementC_>,GmemLayoutTagD,GmemLayoutTagC_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L351)

<a id="type-0970afde191d8c-3ae128"></a> 坐标步长 `GmemStrideTypeC` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L353)

<a id="type-0970afde191d8c-2108ab"></a> 坐标步长 `GmemStrideTypeD` 在此特化采用 `detail::TagToStrideC_t<GmemLayoutTagD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L354)

<a id="type-0970afde191d8c-1e02ad"></a> 坐标步长 `UnderlyingGmemStrideTypeC` 在此特化采用 `remove_pointer_t<GmemStrideTypeC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L356)

<a id="type-0970afde191d8c-27cc9d"></a> 坐标步长 `UnderlyingGmemStrideTypeD` 在此特化采用 `remove_pointer_t<GmemStrideTypeD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L357)

<a id="type-0970afde191d8c-1199d0"></a> 共享内存映射 `SmemLayoutAtomC` 在此特化采用 `decltype(detail::sm120_get_epilogue_smem_swizzle_layout_atom<UnderlyingGmemStrideTypeC, ElementC, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L374)

<a id="type-0970afde191d8c-f50e54"></a> 共享内存映射 `SmemLayoutAtomD` 在此特化采用 `decltype(detail::sm120_get_epilogue_smem_swizzle_layout_atom<UnderlyingGmemStrideTypeD, ElementD, EpilogueTile_MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm120_builder.inl#L375)

<a id="type-a9f92f769bf50d"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-a9f92f769bf50d-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L116)

<a id="type-a9f92f769bf50d-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L122)

<a id="type-f80b44cce8bec9"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-f80b44cce8bec9-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L123)

<a id="type-f80b44cce8bec9-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L129)

<a id="type-020d1003572a89"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-020d1003572a89-d3a672"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::PersistentScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L117)

<a id="type-020d1003572a89-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L124)

<a id="type-d89912ffed6740"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d89912ffed6740-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L112)

<a id="type-d89912ffed6740-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L120)

<a id="type-b2002248e00c07"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-b2002248e00c07-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L115)

<a id="type-b2002248e00c07-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L123)

<a id="type-4a997a63309292"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-4a997a63309292-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L112)

<a id="type-4a997a63309292-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L120)

<a id="type-667fab1f8cb437"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-667fab1f8cb437-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L116)

<a id="type-667fab1f8cb437-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L122)

<a id="type-4a1ca0a33522a1"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-4a1ca0a33522a1-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L116)

<a id="type-4a1ca0a33522a1-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L122)

<a id="type-c2c9dc007a3220"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-c2c9dc007a3220-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L123)

<a id="type-c2c9dc007a3220-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L129)

<a id="type-44c34bf3384ec1"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-44c34bf3384ec1-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L115)

<a id="type-44c34bf3384ec1-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L123)

<a id="type-d50c050c3bea8a"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d50c050c3bea8a-d3a672"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::PersistentScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L117)

<a id="type-d50c050c3bea8a-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L124)

<a id="type-a1f51aaa729485"></a> **`dummy`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-a1f51aaa729485-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L116)

<a id="type-a1f51aaa729485-1778a5"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `typename dummy<void>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L122)

<a id="type-0730cecbb3eb87"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-0730cecbb3eb87-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L79)

<a id="type-0730cecbb3eb87-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L80)

<a id="type-0730cecbb3eb87-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L87)

<a id="type-8b12fa6adb463e"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-8b12fa6adb463e-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L78)

<a id="type-8b12fa6adb463e-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L80)

<a id="type-8b12fa6adb463e-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L81)

<a id="type-8b12fa6adb463e-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L88)

<a id="type-12d438c9e35259"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-12d438c9e35259-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L72)

<a id="type-12d438c9e35259-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L74)

<a id="type-12d438c9e35259-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L75)

<a id="type-12d438c9e35259-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L82)

<a id="type-5547e010798ddf"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-5547e010798ddf-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L65)

<a id="type-5547e010798ddf-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L66)

<a id="type-5547e010798ddf-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L67)

<a id="type-5547e010798ddf-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L68)

<a id="type-5547e010798ddf-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L70)

<a id="type-994b52eee40a52"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-994b52eee40a52-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L73)

<a id="type-994b52eee40a52-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L74)

<a id="type-994b52eee40a52-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L75)

<a id="type-994b52eee40a52-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L76)

<a id="type-994b52eee40a52-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L78)

<a id="type-994b52eee40a52-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L79)

<a id="type-994b52eee40a52-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L89)

<a id="type-b750a1d1c986db"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-b750a1d1c986db-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L65)

<a id="type-b750a1d1c986db-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L66)

<a id="type-b750a1d1c986db-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L67)

<a id="type-b750a1d1c986db-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L68)

<a id="type-b750a1d1c986db-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L70)

<a id="type-8fab1fd68bd457"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-8fab1fd68bd457-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L79)

<a id="type-8fab1fd68bd457-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L80)

<a id="type-8fab1fd68bd457-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L87)

<a id="type-160c87a097b39b"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-160c87a097b39b-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L79)

<a id="type-160c87a097b39b-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L80)

<a id="type-160c87a097b39b-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L87)

<a id="type-52f1697a2e0650"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-52f1697a2e0650-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L78)

<a id="type-52f1697a2e0650-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L80)

<a id="type-52f1697a2e0650-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L81)

<a id="type-52f1697a2e0650-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L88)

<a id="type-b8c26a6418b81a"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-b8c26a6418b81a-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L73)

<a id="type-b8c26a6418b81a-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L74)

<a id="type-b8c26a6418b81a-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L75)

<a id="type-b8c26a6418b81a-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L76)

<a id="type-b8c26a6418b81a-240c10"></a> `ElementPairA` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L78)

<a id="type-b8c26a6418b81a-39f8db"></a> `ElementPairB` 的编码对象选择 `mx_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L79)

<a id="type-b8c26a6418b81a-684260"></a> `TileShape` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L89)

<a id="type-96ed3671441246"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-96ed3671441246-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L72)

<a id="type-96ed3671441246-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L74)

<a id="type-96ed3671441246-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L75)

<a id="type-96ed3671441246-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L82)

<a id="type-a436a047694a09"></a> **`kernel_1`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-a436a047694a09-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L79)

<a id="type-a436a047694a09-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L80)

<a id="type-a436a047694a09-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L87)

<a id="type-f0e09e4fdd3e69"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-f0e09e4fdd3e69-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L149)

<a id="type-f0e09e4fdd3e69-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L150)

<a id="type-f0e09e4fdd3e69-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L157)

<a id="type-17e9afb8fd9d3e"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-17e9afb8fd9d3e-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L155)

<a id="type-17e9afb8fd9d3e-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L157)

<a id="type-17e9afb8fd9d3e-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L158)

<a id="type-17e9afb8fd9d3e-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L165)

<a id="type-4d82362eef4a08"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-4d82362eef4a08-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L143)

<a id="type-4d82362eef4a08-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L145)

<a id="type-4d82362eef4a08-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L146)

<a id="type-4d82362eef4a08-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L153)

<a id="type-17b1b0ece1d42e"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-17b1b0ece1d42e-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L133)

<a id="type-17b1b0ece1d42e-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L134)

<a id="type-17b1b0ece1d42e-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L135)

<a id="type-17b1b0ece1d42e-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L136)

<a id="type-17b1b0ece1d42e-cadb62"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L137)

<a id="type-17b1b0ece1d42e-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L165)

<a id="type-41356073882fe5"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-41356073882fe5-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L134)

<a id="type-41356073882fe5-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L135)

<a id="type-41356073882fe5-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L136)

<a id="type-41356073882fe5-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L137)

<a id="type-41356073882fe5-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L139)

<a id="type-41356073882fe5-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L158)

<a id="type-41356073882fe5-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L159)

<a id="type-3a228db44994a5"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-3a228db44994a5-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L133)

<a id="type-3a228db44994a5-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L134)

<a id="type-3a228db44994a5-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L135)

<a id="type-3a228db44994a5-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L136)

<a id="type-3a228db44994a5-cadb62"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L137)

<a id="type-3a228db44994a5-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L165)

<a id="type-624ac7b06e12f4"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-624ac7b06e12f4-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L149)

<a id="type-624ac7b06e12f4-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L150)

<a id="type-624ac7b06e12f4-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L157)

<a id="type-e7561ce0b8f6e2"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-e7561ce0b8f6e2-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L149)

<a id="type-e7561ce0b8f6e2-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L150)

<a id="type-e7561ce0b8f6e2-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L157)

<a id="type-686461de8f6854"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-686461de8f6854-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L155)

<a id="type-686461de8f6854-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L157)

<a id="type-686461de8f6854-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L158)

<a id="type-686461de8f6854-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L165)

<a id="type-ec40241298d037"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-ec40241298d037-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L134)

<a id="type-ec40241298d037-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L135)

<a id="type-ec40241298d037-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L136)

<a id="type-ec40241298d037-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L137)

<a id="type-ec40241298d037-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L139)

<a id="type-ec40241298d037-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L158)

<a id="type-ec40241298d037-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L159)

<a id="type-3dd266e8eea513"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-3dd266e8eea513-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L143)

<a id="type-3dd266e8eea513-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L145)

<a id="type-3dd266e8eea513-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L146)

<a id="type-3dd266e8eea513-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L153)

<a id="type-e59a8f08662ff0"></a> **`kernel_2`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-e59a8f08662ff0-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L149)

<a id="type-e59a8f08662ff0-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L150)

<a id="type-e59a8f08662ff0-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L157)

<a id="type-c04f04c33bc2b5"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-c04f04c33bc2b5-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L219)

<a id="type-c04f04c33bc2b5-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L220)

<a id="type-c04f04c33bc2b5-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L227)

<a id="type-df04ca55533718"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-df04ca55533718-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L233)

<a id="type-df04ca55533718-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L235)

<a id="type-df04ca55533718-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L236)

<a id="type-df04ca55533718-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L243)

<a id="type-d070bca94150fc"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d070bca94150fc-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L214)

<a id="type-d070bca94150fc-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L216)

<a id="type-d070bca94150fc-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L217)

<a id="type-d070bca94150fc-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L224)

<a id="type-0d872b243f2c85"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-0d872b243f2c85-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L211)

<a id="type-0d872b243f2c85-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L212)

<a id="type-0d872b243f2c85-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L213)

<a id="type-0d872b243f2c85-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L214)

<a id="type-0d872b243f2c85-cadb62"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L215)

<a id="type-0d872b243f2c85-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L244)

<a id="type-4a5a09131ad0c9"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-4a5a09131ad0c9-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L205)

<a id="type-4a5a09131ad0c9-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L206)

<a id="type-4a5a09131ad0c9-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L207)

<a id="type-4a5a09131ad0c9-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L208)

<a id="type-4a5a09131ad0c9-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L210)

<a id="type-4a5a09131ad0c9-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L226)

<a id="type-4a5a09131ad0c9-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L227)

<a id="type-21351f78bac26e"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-21351f78bac26e-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L211)

<a id="type-21351f78bac26e-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L212)

<a id="type-21351f78bac26e-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L213)

<a id="type-21351f78bac26e-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L214)

<a id="type-21351f78bac26e-cadb62"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L215)

<a id="type-21351f78bac26e-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_sparse_tensorop_gemm/sm120_sparse_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L244)

<a id="type-969839b5b69163"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-969839b5b69163-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L219)

<a id="type-969839b5b69163-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L220)

<a id="type-969839b5b69163-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L227)

<a id="type-82a51a32a18ce3"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-82a51a32a18ce3-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L219)

<a id="type-82a51a32a18ce3-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L220)

<a id="type-82a51a32a18ce3-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L227)

<a id="type-c70b3d1db96f80"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-c70b3d1db96f80-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L233)

<a id="type-c70b3d1db96f80-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L235)

<a id="type-c70b3d1db96f80-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L236)

<a id="type-c70b3d1db96f80-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_nvf4_epilogue_fusion.cu#L243)

<a id="type-a7699cebd99a9e"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-a7699cebd99a9e-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L205)

<a id="type-a7699cebd99a9e-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L206)

<a id="type-a7699cebd99a9e-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L207)

<a id="type-a7699cebd99a9e-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L208)

<a id="type-a7699cebd99a9e-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L210)

<a id="type-a7699cebd99a9e-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L226)

<a id="type-a7699cebd99a9e-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_sparse_tensorop_gemm/sm120_bssp_gemm_f4_f4_f32_tensor_op_epilogue_fusion.cu#L227)

<a id="type-d2302f7bba597c"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-d2302f7bba597c-5ba9c9"></a> 坐标到存储偏移的映射 `LayoutSFD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L214)

<a id="type-d2302f7bba597c-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L216)

<a id="type-d2302f7bba597c-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L217)

<a id="type-d2302f7bba597c-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_epilogue.cu#L224)

<a id="type-3bc82ede5243e6"></a> **`kernel_3`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-3bc82ede5243e6-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L219)

<a id="type-3bc82ede5243e6-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L220)

<a id="type-3bc82ede5243e6-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_bf16_epilogue_fusion.cu#L227)

<a id="type-83d18545fb49a6"></a> **`kernel_4`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED))`。

<a id="type-83d18545fb49a6-a6c9ec"></a> `ElementPairA` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L289)

<a id="type-83d18545fb49a6-bfe442"></a> `ElementPairB` 的编码对象选择 `nv_float4_t`，其底层数据是 `float_e2m1_t`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L290)

<a id="type-83d18545fb49a6-d31708"></a> `TileShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm120_blockscaled_tensorop_gemm/sm120_bs_gemm_nvf4_nvf4_f32_f32_epilogue_fusion.cu#L297)

[返回SM120 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
