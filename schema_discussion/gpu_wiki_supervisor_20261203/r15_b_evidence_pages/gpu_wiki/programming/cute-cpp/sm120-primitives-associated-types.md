# SM120 primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-6fec82c5110156"></a> **`::launch_bmm`**。

<a id="type-6fec82c5110156-edbeef"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `SM120BlockScaledGemmKernel<KT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/launch.cuh#L112)

<a id="type-483539f3122dea"></a> **`::launch_gemm`**。

<a id="type-483539f3122dea-edbeef"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `SM120BlockScaledGemmKernel<KT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/launch.cuh#L99)

<a id="type-2059666033ffd4"></a> **`::launch_masked_gemm`**。

<a id="type-2059666033ffd4-edbeef"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `SM120BlockScaledGemmKernel<KT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/launch.cuh#L127)

<a id="type-accc93a5527a71"></a> **`::launch_moe_gemm`**。

<a id="type-accc93a5527a71-edbeef"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `SM120BlockScaledGemmKernel<KT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/launch.cuh#L86)

<a id="type-e1e7a1ee76e13b"></a> **`Consumer`**。

<a id="type-e1e7a1ee76e13b-da6e1c"></a> tile 的表示 `WarpOutputTile` 在此特化采用 `Array2D<uint32_t, InstAcc::rows * Consumer::WarpAcc::rows, Consumer::WarpAcc::cols>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L1158)

<a id="type-57354ee7f5c60e"></a> **`SM120BlockScaledBuilder`**。

<a id="type-57354ee7f5c60e-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L524)

<a id="type-57354ee7f5c60e-e8bc22"></a> `TileShape` 的形状在该实例绑定为 `Shape<Int<kTileM>, Int<kTileN>, Int<kTileK>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L541)

<a id="type-57354ee7f5c60e-b6cfac"></a> 矩阵原子类型 `MMAConfig` 在此特化采用 `Sm120BlockScaledMMAConfig<kTileM, kTileN, kUseTmaStore, kSwapAB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L547)

<a id="type-57354ee7f5c60e-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L570)

<a id="type-57354ee7f5c60e-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L571)

<a id="type-57354ee7f5c60e-b0558b"></a> 同步对象 `ProducerBarrierType` 在此特化采用 `FullBarrier::ValueType`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L572)

<a id="type-57354ee7f5c60e-c0de6c"></a> 同步对象 `ConsumerBarrierType` 在此特化采用 `EmptyBarrier::ValueType`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L573)

<a id="type-ee8971b94b93c1"></a> **`SM120BlockScaledGemmKernel`**。

<a id="type-ee8971b94b93c1-602d12"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<KT::kUseTmaStore, typename KT::TensorStorageSplit, typename KT::TensorStorageUnion>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L94)

<a id="type-ee8971b94b93c1-c3d106"></a> 同步对象 `ProducerBarrierType` 随 `FullBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L105)

<a id="type-ee8971b94b93c1-ed41e8"></a> 同步对象 `ConsumerBarrierType` 随 `EmptyBarrier` 的关联类型 `ValueType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/kernel_impl.cuh#L106)

<a id="type-2365bd3427d6e2"></a> **`Sm120BlockScaledABLoadConfig`**。

<a id="type-2365bd3427d6e2-e8bc22"></a> `TileShape` 的形状在该实例绑定为 `Shape<Int<kTileM>, Int<kTileN>, Int<kTileK>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L361)

<a id="type-2365bd3427d6e2-7b6a1b"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(utils::SelectSmemLayoutAtomK<kTileK, ElementA>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L369)

<a id="type-2365bd3427d6e2-1283b0"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(utils::SelectSmemLayoutAtomK<kTileK, ElementB>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L370)

<a id="type-2365bd3427d6e2-ee2f85"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<kStages>{}), Step<_1, _2, _3>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L372)

<a id="type-2365bd3427d6e2-f3542c"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<kStages>{}), Step<_1, _2, _3>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L376)

<a id="type-a5d6f1d28d0d72"></a> **`Sm120BlockScaledMMAConfig`**。

<a id="type-a5d6f1d28d0d72-40a604"></a> 矩阵原子类型 `MMA_Atom` 在此特化采用 `MMA_Atom<SM120::BLOCKSCALED::SM120_16x8x32_TN_VS<float_e4m3_t, float_e4m3_t, float, float_ue8m0_t, 32>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L332)

<a id="type-a5d6f1d28d0d72-ddaf19"></a> 矩阵乘加路径 `PermMmaTileM` 在此特化采用 `Int<(kUseTmaStore && !kSwapAB) ? ((kTileM < 32) ? kTileM : 32) : kTileM>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L347)

<a id="type-a5d6f1d28d0d72-45e425"></a> `PermMmaTileN` 的编译期表示在该实例绑定为 `Int<kTileN>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L348)

<a id="type-a5d6f1d28d0d72-a87702"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA< MMA_Atom, Layout<Shape<Int<kNumMathWarpM>, Int<kNumMathWarpN>, _1>, Stride<_1, Int<kNumMathWarpM>, _0>>, Tile<PermMmaTileM, PermMmaTileN, Underscore>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L350)

<a id="type-0fbec6760ee8f0"></a> **`Sm120BlockScaledR2GStoreConfig`**。

<a id="type-0fbec6760ee8f0-bad4b9"></a> 坐标到存储偏移的映射 `SmemAtomLayoutO` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, Layout<Shape<_8, Shape<_8, _8>>, Stride<_8, Stride<_1, _64>>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L442)

<a id="type-0fbec6760ee8f0-aef165"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemAtomLayoutO{}, Shape<Int<kTileM>, Int<kSmemON>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L444)

<a id="type-0fbec6760ee8f0-9043e1"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `decltype(make_tiled_copy( SmemCopyAtomS2R{}, Layout<Shape<_32, _8>, Stride<_8, _1>>{}, Layout<Shape<_1, _8>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L449)

<a id="type-fc2a6d9e984363"></a> **`Sm120BlockScaledSFConfig`**。

<a id="type-fc2a6d9e984363-39022a"></a> `ScaleTileShape` 的形状在该实例绑定为 `Shape<Int<kTileM>, Int<kTileN>, Int<kTileSF>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L115)

<a id="type-fc2a6d9e984363-ef0f13"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_ordered_layout(select<0, 2>(ScaleTileShape{}), Step<_1, _2>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L282)

<a id="type-fc2a6d9e984363-34959d"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_ordered_layout(select<1, 2>(ScaleTileShape{}), Step<_1, _2>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L285)

<a id="type-fc2a6d9e984363-523b46"></a> `SmemLayoutSFA` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(ScaleTileShape{})), decltype(shape<2>(ScaleTileShape{})), Int<SF_Stages>>, Stride<_1, _0, Int<kSfaStageElems>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L298)

<a id="type-fc2a6d9e984363-ad58d9"></a> `SmemLayoutSFB` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<1>(ScaleTileShape{})), decltype(shape<2>(ScaleTileShape{})), Int<SF_Stages>>, Stride<_1, _0, Int<kSfbStageElems>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L302)

<a id="type-fc2a6d9e984363-5d556c"></a> `StrideSFA` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L306)

<a id="type-fc2a6d9e984363-ee3f7a"></a> `StrideSFB` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L307)

<a id="type-4af918d27dd1f4"></a> **`Sm120BlockScaledSFConfig::thrfrg_SFA`**。

<a id="type-4af918d27dd1f4-90c295"></a> `AtomLayoutSFA_TV` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_2, _2, _8>, _1>, Stride<Stride<_8, _0, _1>, _16>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L171)

<a id="type-363fb7068d4de0"></a> **`Sm120BlockScaledSFConfig::thrfrg_SFB`**。

<a id="type-363fb7068d4de0-65cd1e"></a> `AtomLayoutSFB_TV` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_4, _8>, _1>, Stride<Stride<_0, _1>, _8>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L221)

<a id="type-c2a897208f1db1"></a> **`Sm120BlockScaledSwapABR2GStoreConfig`**。

<a id="type-c2a897208f1db1-b7a4e1"></a> 坐标到存储偏移的映射 `SmemAtomLayoutO` 在此特化采用 `GMMA::Layout_MN_SW128_Atom<ElementD>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L503)

<a id="type-c2a897208f1db1-e5dab6"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemAtomLayoutO{}, Shape<Int<kTileM>, Int<kTileN>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L504)

<a id="type-c2a897208f1db1-303e74"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `decltype(make_tiled_copy(SmemCopyAtomS2R{}, Layout<Shape<_32, _8>, Stride<_1, _32>>{}, Layout<Shape<_4, Int<kTileN / 8>>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L510)

<a id="type-e8df61c13f7369"></a> **`Sm120BlockScaledSwapABTmaStoreConfig`**。

<a id="type-e8df61c13f7369-46e651"></a> `EpilogueTile_MN` 的形状在该实例绑定为 `Shape<Int<kEpiTileM>, Int<kEpiTileN>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L466)

<a id="type-e8df61c13f7369-0e8d61"></a> 共享内存映射 `SmemLayoutAtomD` 在此特化采用 `GMMA::Layout_MN_SW128_Atom<ElementD>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L473)

<a id="type-e8df61c13f7369-908913"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomD{}, make_shape(Int<kEpiTileM>{}, Int<kEpiTileN>{}, Int<StagesD>{}), Step<_1, _2, _3>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L474)

<a id="type-dcafcda9c9b4e8"></a> **`Sm120BlockScaledTmaStoreConfig`**。

<a id="type-dcafcda9c9b4e8-46e651"></a> `EpilogueTile_MN` 的形状在该实例绑定为 `Shape<Int<kEpiTileM>, Int<kEpiTileN>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L409)

<a id="type-dcafcda9c9b4e8-610aee"></a> 共享内存映射 `SmemLayoutAtomD` 在此特化采用 `GMMA::Layout_K_SW128_Atom<ElementD>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L414)

<a id="type-dcafcda9c9b4e8-908913"></a> 共享内存映射 `SmemLayoutD` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomD{}, make_shape(Int<kEpiTileM>{}, Int<kEpiTileN>{}, Int<StagesD>{}), Step<_1, _2, _3>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L415)

[返回SM120 primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
