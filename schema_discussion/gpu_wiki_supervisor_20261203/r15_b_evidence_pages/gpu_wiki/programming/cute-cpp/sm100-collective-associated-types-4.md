# SM100 collective · 构建器与关联类型（4）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-810e20ed5e917c"></a> **`CollectiveMma`**。

<a id="type-810e20ed5e917c-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L108)

<a id="type-810e20ed5e917c-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L117)

<a id="type-810e20ed5e917c-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L128)

<a id="type-810e20ed5e917c-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L132)

<a id="type-810e20ed5e917c-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L133)

<a id="type-810e20ed5e917c-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L140)

<a id="type-810e20ed5e917c-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L150)

<a id="type-810e20ed5e917c-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L151)

<a id="type-810e20ed5e917c-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L165)

<a id="type-810e20ed5e917c-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L166)

<a id="type-810e20ed5e917c-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L171)

<a id="type-810e20ed5e917c-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L172)

<a id="type-810e20ed5e917c-407806"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L173)

<a id="type-810e20ed5e917c-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L178)

<a id="type-810e20ed5e917c-62fc0f"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<2>(LayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L192)

<a id="type-810e20ed5e917c-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L193)

<a id="type-810e20ed5e917c-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L198)

<a id="type-810e20ed5e917c-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L199)

<a id="type-810e20ed5e917c-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L200)

<a id="type-810e20ed5e917c-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L201)

<a id="type-810e20ed5e917c-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L205)

<a id="type-810e20ed5e917c-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L206)

<a id="type-810e20ed5e917c-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L207)

<a id="type-810e20ed5e917c-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L208)

<a id="type-810e20ed5e917c-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L228)

<a id="type-810e20ed5e917c-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L229)

<a id="type-810e20ed5e917c-88447f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaSparseUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L236)

<a id="type-810e20ed5e917c-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L240)

<a id="type-810e20ed5e917c-856c0d"></a> tile 几何 `TileShapeE` 在此特化采用 `decltype(replace<2>(TileShape{}, lcm(size<2>(TileShape{}), typename SparseConfig::TensorEAtomK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L246)

<a id="type-810e20ed5e917c-2a052b"></a> MMA 几何 `MmaShapeE_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShapeE{}), size<2>(TileShapeE{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L247)

<a id="type-810e20ed5e917c-390143"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomE{}, append(MmaShapeE_MK{}, Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L272)

<a id="type-810e20ed5e917c-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L283)

<a id="type-810e20ed5e917c-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L287)

<a id="type-810e20ed5e917c-75afef"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementASparsity, conditional_t<IsF8F6F4, ElementAMmaRaw, ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L313)

<a id="type-810e20ed5e917c-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L315)

<a id="type-810e20ed5e917c-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L324)

<a id="type-810e20ed5e917c-69a0dd"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, uint_bit_t<sizeof_bits_v<ElementB>>, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L327)

<a id="type-f599118426eadd"></a> **`CollectiveMma`**。

<a id="type-f599118426eadd-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L117)

<a id="type-f599118426eadd-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L131)

<a id="type-f599118426eadd-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L134)

<a id="type-f599118426eadd-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L135)

<a id="type-f599118426eadd-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L138)

<a id="type-f599118426eadd-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L140)

<a id="type-f599118426eadd-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L141)

<a id="type-f599118426eadd-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L142)

<a id="type-f599118426eadd-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L144)

<a id="type-f599118426eadd-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L146)

<a id="type-f599118426eadd-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L147)

<a id="type-f599118426eadd-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L148)

<a id="type-f599118426eadd-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L170)

<a id="type-f599118426eadd-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L173)

<a id="type-f599118426eadd-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L175)

<a id="type-f599118426eadd-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L178)

<a id="type-f599118426eadd-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L200)

<a id="type-f599118426eadd-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L201)

<a id="type-f599118426eadd-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L202)

<a id="type-f599118426eadd-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L203)

<a id="type-33c2428abe88c5"></a> **`CollectiveMma`**。

<a id="type-33c2428abe88c5-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L135)

<a id="type-33c2428abe88c5-94f102"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L136)

<a id="type-33c2428abe88c5-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L137)

<a id="type-33c2428abe88c5-c26888"></a> 元素或操作数表示 `ElementBMmaRaw` 随 `ElementBMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L138)

<a id="type-33c2428abe88c5-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L153)

<a id="type-33c2428abe88c5-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L163)

<a id="type-33c2428abe88c5-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L166)

<a id="type-33c2428abe88c5-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L167)

<a id="type-33c2428abe88c5-d50e36"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::TransformationPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L176)

<a id="type-33c2428abe88c5-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L179)

<a id="type-33c2428abe88c5-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L181)

<a id="type-33c2428abe88c5-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L184)

<a id="type-33c2428abe88c5-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L203)

<a id="type-33c2428abe88c5-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L204)

<a id="type-33c2428abe88c5-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L205)

<a id="type-33c2428abe88c5-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L206)

<a id="type-33c2428abe88c5-ee72a5"></a> 共享内存映射 `SmemLayoutBCompute` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomBCompute{}, append(CtaShapeB_NK{}, Int<DispatchPolicy::TransformationPipelineStageCount>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L235)

<a id="type-911c61da0ee7ba"></a> **`CollectiveMma`**。

<a id="type-911c61da0ee7ba-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L102)

<a id="type-911c61da0ee7ba-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L122)

<a id="type-911c61da0ee7ba-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L123)

<a id="type-911c61da0ee7ba-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L128)

<a id="type-911c61da0ee7ba-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L131)

<a id="type-911c61da0ee7ba-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L134)

<a id="type-911c61da0ee7ba-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L157)

<a id="type-911c61da0ee7ba-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L158)

<a id="type-911c61da0ee7ba-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L160)

<a id="type-911c61da0ee7ba-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="type-911c61da0ee7ba-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-911c61da0ee7ba-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L211)

<a id="type-911c61da0ee7ba-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L212)

<a id="type-911c61da0ee7ba-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="type-911c61da0ee7ba-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L215)

<a id="type-12c1ccc000c70d"></a> **`CollectiveMma`**。

<a id="type-12c1ccc000c70d-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L108)

<a id="type-12c1ccc000c70d-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L123)

<a id="type-12c1ccc000c70d-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L126)

<a id="type-12c1ccc000c70d-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L127)

<a id="type-12c1ccc000c70d-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L130)

<a id="type-12c1ccc000c70d-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L132)

<a id="type-12c1ccc000c70d-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L134)

<a id="type-12c1ccc000c70d-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L136)

<a id="type-12c1ccc000c70d-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L159)

<a id="type-12c1ccc000c70d-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L163)

<a id="type-12c1ccc000c70d-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L211)

<a id="type-12c1ccc000c70d-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L212)

<a id="type-12c1ccc000c70d-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L217)

<a id="type-12c1ccc000c70d-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L218)

<a id="type-12c1ccc000c70d-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L220)

<a id="type-12c1ccc000c70d-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L221)

<a id="type-b63aa63c2e65b9"></a> **`CollectiveMma`**。

<a id="type-b63aa63c2e65b9-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L107)

<a id="type-b63aa63c2e65b9-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L116)

<a id="type-b63aa63c2e65b9-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L127)

<a id="type-b63aa63c2e65b9-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L132)

<a id="type-b63aa63c2e65b9-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L133)

<a id="type-b63aa63c2e65b9-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L140)

<a id="type-b63aa63c2e65b9-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L145)

<a id="type-b63aa63c2e65b9-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L146)

<a id="type-b63aa63c2e65b9-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L150)

<a id="type-b63aa63c2e65b9-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L151)

<a id="type-b63aa63c2e65b9-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L177)

<a id="type-b63aa63c2e65b9-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L178)

<a id="type-b63aa63c2e65b9-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L183)

<a id="type-b63aa63c2e65b9-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L184)

<a id="type-b63aa63c2e65b9-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L185)

<a id="type-b63aa63c2e65b9-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L186)

<a id="type-b63aa63c2e65b9-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L188)

<a id="type-b63aa63c2e65b9-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L189)

<a id="type-b63aa63c2e65b9-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L190)

<a id="type-b63aa63c2e65b9-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L191)

<a id="type-b63aa63c2e65b9-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L199)

<a id="type-b63aa63c2e65b9-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L203)

<a id="type-b63aa63c2e65b9-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L232)

<a id="type-b63aa63c2e65b9-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L236)

<a id="type-b63aa63c2e65b9-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L259)

<a id="type-b63aa63c2e65b9-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L260)

<a id="type-b63aa63c2e65b9-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L265)

<a id="type-b63aa63c2e65b9-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L266)

<a id="type-b63aa63c2e65b9-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L268)

<a id="type-b63aa63c2e65b9-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L269)

<a id="type-689204fc64470f"></a> **`CollectiveMma`**。

<a id="type-689204fc64470f-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L102)

<a id="type-689204fc64470f-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L122)

<a id="type-689204fc64470f-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L123)

<a id="type-689204fc64470f-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L128)

<a id="type-689204fc64470f-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L131)

<a id="type-689204fc64470f-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L134)

<a id="type-689204fc64470f-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L157)

<a id="type-689204fc64470f-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L158)

<a id="type-689204fc64470f-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L160)

<a id="type-689204fc64470f-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="type-689204fc64470f-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-689204fc64470f-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L211)

<a id="type-689204fc64470f-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L212)

<a id="type-689204fc64470f-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="type-689204fc64470f-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L215)

<a id="type-e43ad6ebed90bf"></a> **`CollectiveMma`**。

<a id="type-e43ad6ebed90bf-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L104)

<a id="type-e43ad6ebed90bf-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L119)

<a id="type-e43ad6ebed90bf-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L122)

<a id="type-e43ad6ebed90bf-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L123)

<a id="type-e43ad6ebed90bf-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L129)

<a id="type-e43ad6ebed90bf-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L130)

<a id="type-e43ad6ebed90bf-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L137)

<a id="type-e43ad6ebed90bf-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L143)

<a id="type-e43ad6ebed90bf-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L144)

<a id="type-e43ad6ebed90bf-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L145)

<a id="type-e43ad6ebed90bf-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L172)

<a id="type-e43ad6ebed90bf-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L173)

<a id="type-e43ad6ebed90bf-88447f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaSparseUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L180)

<a id="type-e43ad6ebed90bf-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L184)

<a id="type-e43ad6ebed90bf-856c0d"></a> tile 几何 `TileShapeE` 在此特化采用 `decltype(replace<2>(TileShape{}, lcm(size<2>(TileShape{}), typename SparseConfig::TensorEAtomK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L190)

<a id="type-e43ad6ebed90bf-2a052b"></a> MMA 几何 `MmaShapeE_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShapeE{}), size<2>(TileShapeE{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L191)

<a id="type-e43ad6ebed90bf-390143"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomE{}, append(MmaShapeE_MK{}, Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L216)

<a id="type-e43ad6ebed90bf-994a85"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L246)

<a id="type-e43ad6ebed90bf-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L250)

<a id="type-e43ad6ebed90bf-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L259)

<a id="type-e43ad6ebed90bf-69a0dd"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, uint_bit_t<sizeof_bits_v<ElementB>>, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L262)

<a id="type-00ba41311d759b"></a> **`CollectiveMma`**。

<a id="type-00ba41311d759b-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L106)

<a id="type-00ba41311d759b-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L120)

<a id="type-00ba41311d759b-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L123)

<a id="type-00ba41311d759b-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L124)

<a id="type-00ba41311d759b-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L127)

<a id="type-00ba41311d759b-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L129)

<a id="type-00ba41311d759b-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L131)

<a id="type-00ba41311d759b-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L133)

<a id="type-00ba41311d759b-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L156)

<a id="type-00ba41311d759b-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L160)

<a id="type-00ba41311d759b-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L208)

<a id="type-00ba41311d759b-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L209)

<a id="type-00ba41311d759b-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L214)

<a id="type-00ba41311d759b-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L215)

<a id="type-00ba41311d759b-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L217)

<a id="type-00ba41311d759b-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L218)

<a id="type-be93177ef8d7c4"></a> **`CollectiveMma`**。

<a id="type-be93177ef8d7c4-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L116)

<a id="type-be93177ef8d7c4-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L119)

<a id="type-be93177ef8d7c4-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L124)

<a id="type-be93177ef8d7c4-94f102"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L125)

<a id="type-be93177ef8d7c4-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L126)

<a id="type-be93177ef8d7c4-c26888"></a> 元素或操作数表示 `ElementBMmaRaw` 随 `ElementBMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L127)

<a id="type-be93177ef8d7c4-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L142)

<a id="type-be93177ef8d7c4-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L152)

<a id="type-be93177ef8d7c4-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L155)

<a id="type-be93177ef8d7c4-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L156)

<a id="type-be93177ef8d7c4-d50e36"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::TransformationPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L165)

<a id="type-be93177ef8d7c4-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L168)

<a id="type-be93177ef8d7c4-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L170)

<a id="type-be93177ef8d7c4-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L173)

<a id="type-be93177ef8d7c4-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L192)

<a id="type-be93177ef8d7c4-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L193)

<a id="type-be93177ef8d7c4-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L194)

<a id="type-be93177ef8d7c4-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L195)

<a id="type-be93177ef8d7c4-ee72a5"></a> 共享内存映射 `SmemLayoutBCompute` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomBCompute{}, append(CtaShapeB_NK{}, Int<DispatchPolicy::TransformationPipelineStageCount>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L224)

<a id="type-aa2d7d1132146b"></a> **`CollectiveMma`**。

<a id="type-aa2d7d1132146b-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L106)

<a id="type-aa2d7d1132146b-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L114)

<a id="type-aa2d7d1132146b-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L125)

<a id="type-aa2d7d1132146b-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L129)

<a id="type-aa2d7d1132146b-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L130)

<a id="type-aa2d7d1132146b-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L137)

<a id="type-aa2d7d1132146b-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L147)

<a id="type-aa2d7d1132146b-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L148)

<a id="type-aa2d7d1132146b-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L162)

<a id="type-aa2d7d1132146b-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L163)

<a id="type-aa2d7d1132146b-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L168)

<a id="type-aa2d7d1132146b-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L169)

<a id="type-aa2d7d1132146b-407806"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L170)

<a id="type-aa2d7d1132146b-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L175)

<a id="type-aa2d7d1132146b-62fc0f"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<2>(LayoutPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L189)

<a id="type-aa2d7d1132146b-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L190)

<a id="type-aa2d7d1132146b-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L195)

<a id="type-aa2d7d1132146b-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L196)

<a id="type-aa2d7d1132146b-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L197)

<a id="type-aa2d7d1132146b-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L198)

<a id="type-aa2d7d1132146b-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L202)

<a id="type-aa2d7d1132146b-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L203)

<a id="type-aa2d7d1132146b-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L204)

<a id="type-aa2d7d1132146b-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L205)

<a id="type-aa2d7d1132146b-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L225)

<a id="type-aa2d7d1132146b-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L226)

<a id="type-aa2d7d1132146b-88447f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaSparseUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L233)

<a id="type-aa2d7d1132146b-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L237)

<a id="type-aa2d7d1132146b-856c0d"></a> tile 几何 `TileShapeE` 在此特化采用 `decltype(replace<2>(TileShape{}, lcm(size<2>(TileShape{}), typename SparseConfig::TensorEAtomK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L243)

<a id="type-aa2d7d1132146b-2a052b"></a> MMA 几何 `MmaShapeE_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShapeE{}), size<2>(TileShapeE{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L244)

<a id="type-aa2d7d1132146b-390143"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomE{}, append(MmaShapeE_MK{}, Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L269)

<a id="type-aa2d7d1132146b-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L280)

<a id="type-aa2d7d1132146b-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L284)

<a id="type-aa2d7d1132146b-75afef"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementASparsity, conditional_t<IsF8F6F4, ElementAMmaRaw, ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L310)

<a id="type-aa2d7d1132146b-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L312)

<a id="type-aa2d7d1132146b-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L321)

<a id="type-aa2d7d1132146b-69a0dd"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, uint_bit_t<sizeof_bits_v<ElementB>>, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L324)

<a id="type-7ac70faa55684e"></a> **`CollectiveMma`**。

<a id="type-7ac70faa55684e-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L122)

<a id="type-7ac70faa55684e-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L125)

<a id="type-7ac70faa55684e-b4a11f"></a> 元素或操作数表示 `ElementAccumulatorRaw` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L129)

<a id="type-7ac70faa55684e-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L134)

<a id="type-7ac70faa55684e-94f102"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L135)

<a id="type-7ac70faa55684e-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L136)

<a id="type-7ac70faa55684e-c26888"></a> 元素或操作数表示 `ElementBMmaRaw` 随 `ElementBMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L137)

<a id="type-7ac70faa55684e-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L155)

<a id="type-7ac70faa55684e-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L168)

<a id="type-7ac70faa55684e-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L171)

<a id="type-7ac70faa55684e-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L172)

<a id="type-7ac70faa55684e-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L181)

<a id="type-7ac70faa55684e-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L184)

<a id="type-7ac70faa55684e-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L186)

<a id="type-7ac70faa55684e-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L189)

<a id="type-7ac70faa55684e-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L218)

<a id="type-7ac70faa55684e-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L219)

<a id="type-7ac70faa55684e-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L220)

<a id="type-7ac70faa55684e-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L221)

<a id="type-f03f80ff21f7ea"></a> **`CollectiveMma`**。

<a id="type-f03f80ff21f7ea-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L100)

<a id="type-f03f80ff21f7ea-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L118)

<a id="type-f03f80ff21f7ea-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L119)

<a id="type-f03f80ff21f7ea-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L124)

<a id="type-f03f80ff21f7ea-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L127)

<a id="type-f03f80ff21f7ea-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L130)

<a id="type-f03f80ff21f7ea-37b30c"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L153)

<a id="type-f03f80ff21f7ea-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L154)

<a id="type-f03f80ff21f7ea-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L206)

<a id="type-f03f80ff21f7ea-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L207)

<a id="type-f03f80ff21f7ea-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L209)

<a id="type-f03f80ff21f7ea-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L210)

<a id="type-64baad97f2600f"></a> **`CollectiveMma`**。

<a id="type-64baad97f2600f-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L106)

<a id="type-64baad97f2600f-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L120)

<a id="type-64baad97f2600f-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L123)

<a id="type-64baad97f2600f-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L124)

<a id="type-64baad97f2600f-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L132)

<a id="type-64baad97f2600f-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L134)

<a id="type-64baad97f2600f-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L136)

<a id="type-64baad97f2600f-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L138)

<a id="type-64baad97f2600f-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L161)

<a id="type-64baad97f2600f-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L165)

<a id="type-64baad97f2600f-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L213)

<a id="type-64baad97f2600f-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L214)

<a id="type-64baad97f2600f-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L219)

<a id="type-64baad97f2600f-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L220)

<a id="type-64baad97f2600f-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L222)

<a id="type-64baad97f2600f-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L223)

<a id="type-1061f7dc9e79e0"></a> **`CollectiveMma`**。

<a id="type-1061f7dc9e79e0-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L105)

<a id="type-1061f7dc9e79e0-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L113)

<a id="type-1061f7dc9e79e0-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L124)

<a id="type-1061f7dc9e79e0-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L129)

<a id="type-1061f7dc9e79e0-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L130)

<a id="type-1061f7dc9e79e0-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L137)

<a id="type-1061f7dc9e79e0-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L142)

<a id="type-1061f7dc9e79e0-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L143)

<a id="type-1061f7dc9e79e0-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L147)

<a id="type-1061f7dc9e79e0-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L148)

<a id="type-1061f7dc9e79e0-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L174)

<a id="type-1061f7dc9e79e0-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L175)

<a id="type-1061f7dc9e79e0-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L180)

<a id="type-1061f7dc9e79e0-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L181)

<a id="type-1061f7dc9e79e0-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L182)

<a id="type-1061f7dc9e79e0-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L183)

<a id="type-1061f7dc9e79e0-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L185)

<a id="type-1061f7dc9e79e0-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L186)

<a id="type-1061f7dc9e79e0-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L187)

<a id="type-1061f7dc9e79e0-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L188)

<a id="type-1061f7dc9e79e0-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L196)

<a id="type-1061f7dc9e79e0-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L200)

<a id="type-1061f7dc9e79e0-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L229)

<a id="type-1061f7dc9e79e0-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L233)

<a id="type-1061f7dc9e79e0-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L256)

<a id="type-1061f7dc9e79e0-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L257)

<a id="type-1061f7dc9e79e0-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L262)

<a id="type-1061f7dc9e79e0-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L263)

<a id="type-1061f7dc9e79e0-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L265)

<a id="type-1061f7dc9e79e0-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L266)

<a id="type-d178ea387a70ad"></a> **`CollectiveMma`**。

<a id="type-d178ea387a70ad-0f5a83"></a> 矩阵乘加路径 `TiledMma` 随 `TiledMmaPair` 的关联类型 `TiledMmaAPosAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L117)

<a id="type-d178ea387a70ad-01d01e"></a> 矩阵乘加路径 `TiledMmaANeg` 随 `TiledMmaPair` 的关联类型 `TiledMmaANegAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L118)

<a id="type-d178ea387a70ad-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L119)

<a id="type-d178ea387a70ad-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L134)

<a id="type-d178ea387a70ad-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L137)

<a id="type-d178ea387a70ad-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L138)

<a id="type-d178ea387a70ad-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L141)

<a id="type-d178ea387a70ad-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L144)

<a id="type-d178ea387a70ad-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L157)

<a id="type-d178ea387a70ad-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L161)

<a id="type-76cb6580ea63a2"></a> **`CollectiveMma`**。

<a id="type-76cb6580ea63a2-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L105)

<a id="type-76cb6580ea63a2-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L114)

<a id="type-76cb6580ea63a2-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L125)

<a id="type-76cb6580ea63a2-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L130)

<a id="type-76cb6580ea63a2-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L131)

<a id="type-76cb6580ea63a2-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L138)

<a id="type-76cb6580ea63a2-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L143)

<a id="type-76cb6580ea63a2-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L144)

<a id="type-76cb6580ea63a2-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L153)

<a id="type-76cb6580ea63a2-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L154)

<a id="type-76cb6580ea63a2-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L165)

<a id="type-76cb6580ea63a2-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L169)

<a id="type-76cb6580ea63a2-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L182)

<a id="type-76cb6580ea63a2-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L183)

<a id="type-76cb6580ea63a2-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L184)

<a id="type-76cb6580ea63a2-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L185)

<a id="type-76cb6580ea63a2-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L190)

<a id="type-76cb6580ea63a2-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L191)

<a id="type-76cb6580ea63a2-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L192)

<a id="type-76cb6580ea63a2-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L193)

<a id="type-76cb6580ea63a2-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L195)

<a id="type-76cb6580ea63a2-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L196)

<a id="type-76cb6580ea63a2-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L197)

<a id="type-76cb6580ea63a2-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L198)

<a id="type-76cb6580ea63a2-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L206)

<a id="type-76cb6580ea63a2-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L210)

<a id="type-76cb6580ea63a2-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L239)

<a id="type-76cb6580ea63a2-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L243)

<a id="type-76cb6580ea63a2-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L267)

<a id="type-76cb6580ea63a2-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L268)

<a id="type-76cb6580ea63a2-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L273)

<a id="type-76cb6580ea63a2-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L274)

<a id="type-76cb6580ea63a2-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L276)

<a id="type-76cb6580ea63a2-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L277)

<a id="type-61267054d1832b"></a> **`CollectiveMma`**。

<a id="type-61267054d1832b-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L107)

<a id="type-61267054d1832b-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L121)

<a id="type-61267054d1832b-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L124)

<a id="type-61267054d1832b-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L125)

<a id="type-61267054d1832b-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L128)

<a id="type-61267054d1832b-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L131)

<a id="type-61267054d1832b-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L155)

<a id="type-61267054d1832b-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L159)

<a id="type-61267054d1832b-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L207)

<a id="type-61267054d1832b-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L208)

<a id="type-61267054d1832b-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L213)

<a id="type-61267054d1832b-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L214)

<a id="type-61267054d1832b-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L216)

<a id="type-61267054d1832b-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L217)

<a id="type-31ff5d4ee55e8e"></a> **`CollectiveMma`**。

<a id="type-31ff5d4ee55e8e-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L100)

<a id="type-31ff5d4ee55e8e-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L118)

<a id="type-31ff5d4ee55e8e-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L119)

<a id="type-31ff5d4ee55e8e-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L124)

<a id="type-31ff5d4ee55e8e-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L127)

<a id="type-31ff5d4ee55e8e-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L130)

<a id="type-31ff5d4ee55e8e-37b30c"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L153)

<a id="type-31ff5d4ee55e8e-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L154)

<a id="type-31ff5d4ee55e8e-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L206)

<a id="type-31ff5d4ee55e8e-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L207)

<a id="type-31ff5d4ee55e8e-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L209)

<a id="type-31ff5d4ee55e8e-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L210)

<a id="type-a95f9804251d6b"></a> **`CollectiveMma`**。

<a id="type-a95f9804251d6b-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L104)

<a id="type-a95f9804251d6b-15b2ea"></a> 矩阵乘加路径 `TiledMma_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L115)

<a id="type-a95f9804251d6b-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L127)

<a id="type-a95f9804251d6b-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L128)

<a id="type-a95f9804251d6b-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L135)

<a id="type-a95f9804251d6b-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L141)

<a id="type-a95f9804251d6b-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L142)

<a id="type-a95f9804251d6b-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L149)

<a id="type-a95f9804251d6b-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="type-a95f9804251d6b-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L167)

<a id="type-a95f9804251d6b-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L180)

<a id="type-a95f9804251d6b-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L181)

<a id="type-a95f9804251d6b-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L187)

<a id="type-a95f9804251d6b-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L188)

<a id="type-a95f9804251d6b-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L189)

<a id="type-a95f9804251d6b-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L190)

<a id="type-a95f9804251d6b-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L192)

<a id="type-a95f9804251d6b-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L193)

<a id="type-a95f9804251d6b-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L194)

<a id="type-a95f9804251d6b-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L195)

<a id="type-a95f9804251d6b-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L203)

<a id="type-a95f9804251d6b-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L204)

<a id="type-a95f9804251d6b-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-a95f9804251d6b-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L207)

<a id="type-a95f9804251d6b-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L244)

<a id="type-a95f9804251d6b-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L248)

<a id="type-a95f9804251d6b-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L260)

<a id="type-a95f9804251d6b-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L265)

<a id="type-a95f9804251d6b-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L266)

<a id="type-a95f9804251d6b-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L268)

<a id="type-a95f9804251d6b-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L269)

<a id="type-5dd16988141645"></a> **`CollectiveMma`**。

<a id="type-5dd16988141645-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L105)

<a id="type-5dd16988141645-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L119)

<a id="type-5dd16988141645-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L122)

<a id="type-5dd16988141645-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L123)

<a id="type-5dd16988141645-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L126)

<a id="type-5dd16988141645-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L129)

<a id="type-5dd16988141645-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L153)

<a id="type-5dd16988141645-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L157)

<a id="type-5dd16988141645-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L205)

<a id="type-5dd16988141645-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L206)

<a id="type-5dd16988141645-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L211)

<a id="type-5dd16988141645-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L212)

<a id="type-5dd16988141645-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L214)

<a id="type-5dd16988141645-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L215)

<a id="type-d18b66f09cc147"></a> **`CollectiveMma`**。

<a id="type-d18b66f09cc147-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L108)

<a id="type-d18b66f09cc147-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L116)

<a id="type-d18b66f09cc147-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L127)

<a id="type-d18b66f09cc147-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L131)

<a id="type-d18b66f09cc147-716e40"></a> 缩放表示 `Sm100BlkScaledConfig` 在此特化采用 `detail::Sm100BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L132)

<a id="type-d18b66f09cc147-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L138)

<a id="type-d18b66f09cc147-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L143)

<a id="type-d18b66f09cc147-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L144)

<a id="type-d18b66f09cc147-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L148)

<a id="type-d18b66f09cc147-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L149)

<a id="type-d18b66f09cc147-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L176)

<a id="type-d18b66f09cc147-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L177)

<a id="type-d18b66f09cc147-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L182)

<a id="type-d18b66f09cc147-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L183)

<a id="type-d18b66f09cc147-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L184)

<a id="type-d18b66f09cc147-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L185)

<a id="type-d18b66f09cc147-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L187)

<a id="type-d18b66f09cc147-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L188)

<a id="type-d18b66f09cc147-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L189)

<a id="type-d18b66f09cc147-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L190)

<a id="type-d18b66f09cc147-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L198)

<a id="type-d18b66f09cc147-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L202)

<a id="type-d18b66f09cc147-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L231)

<a id="type-d18b66f09cc147-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L235)

<a id="type-d18b66f09cc147-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L258)

<a id="type-d18b66f09cc147-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L259)

<a id="type-d18b66f09cc147-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L264)

<a id="type-d18b66f09cc147-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L265)

<a id="type-d18b66f09cc147-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L267)

<a id="type-d18b66f09cc147-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L268)

<a id="type-166589977f57e1"></a> **`LoadParams::MmaParams::load`**。

<a id="type-166589977f57e1-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L903)

<a id="type-de69f5e4b670c6"></a> **`LoadParams::MmaParams::load`**。

<a id="type-de69f5e4b670c6-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L791)

<a id="type-0c8800bce75d62"></a> **`LoadParams::MmaParams::load`**。

<a id="type-0c8800bce75d62-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L612)

<a id="type-081709bd0f9b82"></a> **`LoadParams::MmaParams::load`**。

<a id="type-081709bd0f9b82-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L674)

<a id="type-58025b042c58ea"></a> **`LoadParams::MmaParams::load`**。

<a id="type-58025b042c58ea-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L609)

<a id="type-a97db020c556b6"></a> **`LoadParams::MmaParams::load`**。

<a id="type-a97db020c556b6-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L903)

<a id="type-b7bad60d965ed4"></a> **`LoadParams::MmaParams::load`**。

<a id="type-b7bad60d965ed4-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1112)

<a id="type-f1ce5cf3728ade"></a> **`LoadParams::MmaParams::load`**。

<a id="type-f1ce5cf3728ade-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L794)

<a id="type-e518c7454fad48"></a> **`LoadParams::MmaParams::load`**。

<a id="type-e518c7454fad48-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1112)

<a id="type-c4a9fa49d69891"></a> **`LoadParams::MmaParams::load`**。

<a id="type-c4a9fa49d69891-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1115)

<a id="type-c51df0202fbe89"></a> **`LoadParams::MmaParams::load`**。

<a id="type-c51df0202fbe89-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L907)

<a id="type-c63e5b225533a3"></a> **`LoadParams::MmaParams::load`**。

<a id="type-c63e5b225533a3-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L791)

<a id="type-971cb145455345"></a> **`LoadParams::MmaParams::load`**。

<a id="type-971cb145455345-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L1112)

<a id="type-5934f69b6372ef"></a> **`LoadParams::MmaParams::load`**。

<a id="type-5934f69b6372ef-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L904)

<a id="type-fab3c6b9643e5d"></a> **`LoadParams::MmaParams::load`**。

<a id="type-fab3c6b9643e5d-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L677)

<a id="type-e7f15b429f3729"></a> **`LoadParams::MmaParams::load`**。

<a id="type-e7f15b429f3729-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L610)

<a id="type-9f08e2c6af5bb1"></a> **`LoadParams::MmaParams::load`**。

<a id="type-9f08e2c6af5bb1-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L609)

<a id="type-54ecdfb6518158"></a> **`LoadParams::MmaParams::load`**。

<a id="type-54ecdfb6518158-5d4997"></a> 同步对象 `BarrierType` 随 `MainloopPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L898)

<a id="type-727563ec8e30ae"></a> **`MmaParams::AccumTransformParams::load_ab`**。

<a id="type-727563ec8e30ae-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L856)

<a id="type-abbe7628be3039"></a> **`MmaParams::AccumTransformParams::load_ab`**。

<a id="type-abbe7628be3039-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L856)

<a id="type-a45eae31a0da4d"></a> **`MmaParams::AccumTransformParams::load_ab`**。

<a id="type-a45eae31a0da4d-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L859)

<a id="type-f7e12077c5a04c"></a> **`Params`**。

<a id="type-f7e12077c5a04c-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L320)

<a id="type-f7e12077c5a04c-d96fcc"></a> 坐标到存储偏移的映射 `ClusterLayoutSfb_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma_SF::AtomThrID{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L322)

<a id="type-9e6526d4254134"></a> **`Params`**。

<a id="type-9e6526d4254134-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L257)

<a id="type-54a4d3bfb34239"></a> **`Params`**。

<a id="type-54a4d3bfb34239-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L324)

<a id="type-54a4d3bfb34239-d96fcc"></a> 坐标到存储偏移的映射 `ClusterLayoutSfb_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma_SF::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L326)

<a id="type-a73aa583cc55ca"></a> **`Params`**。

<a id="type-a73aa583cc55ca-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L320)

<a id="type-a73aa583cc55ca-d96fcc"></a> 坐标到存储偏移的映射 `ClusterLayoutSfb_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma_SF::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L322)

<a id="type-e3c26cbd373875"></a> **`Params`**。

<a id="type-e3c26cbd373875-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L260)

<a id="type-a44286eb80cb8f"></a> **`Params`**。

<a id="type-a44286eb80cb8f-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L258)

<a id="type-2ccf1ff5ef1ad8"></a> **`Params`**。

<a id="type-2ccf1ff5ef1ad8-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L323)

<a id="type-2ccf1ff5ef1ad8-d96fcc"></a> 坐标到存储偏移的映射 `ClusterLayoutSfb_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma_SF::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L325)

<a id="type-b4422cd5077bb2"></a> **`Params`**。

<a id="type-b4422cd5077bb2-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L259)

<a id="type-b9712c4d592f06"></a> **`Params`**。

<a id="type-b9712c4d592f06-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L257)

<a id="type-d7c03c20064647"></a> **`Params`**。

<a id="type-d7c03c20064647-5df3ea"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L322)

<a id="type-d7c03c20064647-d96fcc"></a> 坐标到存储偏移的映射 `ClusterLayoutSfb_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout(ClusterShape{}), make_tile(typename TiledMma_SF::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L324)

<a id="type-6b46e8df0df7e2"></a> **`PipelineStorage`**。

<a id="type-6b46e8df0df7e2-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L252)

<a id="type-6b46e8df0df7e2-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L254)

<a id="type-bbe70a4f9339f4"></a> **`PipelineStorage`**。

<a id="type-bbe70a4f9339f4-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L257)

<a id="type-bbe70a4f9339f4-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L259)

<a id="type-436803ea724d27"></a> **`PipelineStorage`**。

<a id="type-436803ea724d27-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L271)

<a id="type-436803ea724d27-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L273)

<a id="type-82f49923f91443"></a> **`PipelineStorage`**。

<a id="type-82f49923f91443-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L268)

<a id="type-82f49923f91443-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L270)

<a id="type-dc8e988ff4d2b4"></a> **`PipelineStorage`**。

<a id="type-dc8e988ff4d2b4-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L238)

<a id="type-dc8e988ff4d2b4-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L240)

<a id="type-e2c4084d591cae"></a> **`PipelineStorage`**。

<a id="type-e2c4084d591cae-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L267)

<a id="type-e2c4084d591cae-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L269)

<a id="type-abecce32908ee1"></a> **`PipelineStorage`**。

<a id="type-abecce32908ee1-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L263)

<a id="type-abecce32908ee1-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L265)

<a id="type-32bd2f95705a0e"></a> **`PipelineStorage`**。

<a id="type-32bd2f95705a0e-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L263)

<a id="type-32bd2f95705a0e-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L265)

<a id="type-22d8ac1058d990"></a> **`PipelineStorage`**。

<a id="type-22d8ac1058d990-e6d14e"></a> 矩阵乘加路径 `Load2MmaPipelineStorage` 随 `Load2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L373)

<a id="type-22d8ac1058d990-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L375)

<a id="type-22d8ac1058d990-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L377)

<a id="type-baf6997cc6ef80"></a> **`PipelineStorage`**。

<a id="type-baf6997cc6ef80-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L264)

<a id="type-baf6997cc6ef80-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L266)

<a id="type-767d7d6f7b9441"></a> **`PipelineStorage`**。

<a id="type-767d7d6f7b9441-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L260)

<a id="type-767d7d6f7b9441-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L262)

<a id="type-d0c665ef161b4d"></a> **`PipelineStorage`**。

<a id="type-d0c665ef161b4d-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L266)

<a id="type-d0c665ef161b4d-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L268)

<a id="type-6c7ed9f23e58e8"></a> **`PipelineStorage`**。

<a id="type-6c7ed9f23e58e8-e6d14e"></a> 矩阵乘加路径 `Load2MmaPipelineStorage` 随 `Load2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L374)

<a id="type-6c7ed9f23e58e8-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L376)

<a id="type-6c7ed9f23e58e8-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L378)

<a id="type-342920dad3b8ac"></a> **`PipelineStorage`**。

<a id="type-342920dad3b8ac-e6d14e"></a> 矩阵乘加路径 `Load2MmaPipelineStorage` 随 `Load2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L371)

<a id="type-342920dad3b8ac-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L373)

<a id="type-342920dad3b8ac-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L375)

<a id="type-05f2a0f08c688e"></a> **`PipelineStorage`**。

<a id="type-05f2a0f08c688e-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L249)

<a id="type-05f2a0f08c688e-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L251)

<a id="type-2105d053118ddc"></a> **`PipelineStorage`**。

<a id="type-2105d053118ddc-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L263)

<a id="type-2105d053118ddc-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L265)

<a id="type-e2fafd06adaaaa"></a> **`PipelineStorage`**。

<a id="type-e2fafd06adaaaa-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L253)

<a id="type-e2fafd06adaaaa-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L255)

<a id="type-b615fdf7428083"></a> **`PipelineStorage`**。

<a id="type-b615fdf7428083-e6d14e"></a> 矩阵乘加路径 `Load2MmaPipelineStorage` 随 `Load2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L371)

<a id="type-b615fdf7428083-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L373)

<a id="type-b615fdf7428083-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L375)

<a id="type-8a239865983497"></a> **`PipelineStorage`**。

<a id="type-8a239865983497-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L252)

<a id="type-8a239865983497-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L254)

<a id="type-a9bbd50a28e2f7"></a> **`PipelineStorage`**。

<a id="type-a9bbd50a28e2f7-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L252)

<a id="type-a9bbd50a28e2f7-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L254)

<a id="type-a1cb41e5c9e52a"></a> **`PipelineStorage`**。

<a id="type-a1cb41e5c9e52a-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L241)

<a id="type-a1cb41e5c9e52a-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L243)

<a id="type-3f261652b7a672"></a> **`PipelineStorage`**。

<a id="type-3f261652b7a672-694b15"></a> 矩阵乘加路径 `Transform2MmaPipelineStorage` 随 `Transform2MmaPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L270)

<a id="type-3f261652b7a672-f5c96a"></a> 矩阵乘加路径 `Mma2AccumPipelineStorage` 随 `Mma2AccumPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L272)

[返回SM100 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
