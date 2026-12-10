# SM100 primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bf300aaac74145"></a> **`::run_fwd_for_small_topk_phase1_kernel`**。

<a id="type-bf300aaac74145-14b000"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `KernelTemplate<FWD_MODE, D_QK>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/phase1.cuh#L1103)

<a id="type-5ffd1a722fe823"></a> **`::run_fwd_phase1_kernel`**。

<a id="type-5ffd1a722fe823-e84dc2"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `KernelTemplate<D_QK>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/phase1.cuh#L625)

<a id="type-fc437a2a7c50e5"></a> **`::run_kda_fwd_intra_sm100_impl`**。

<a id="type-fc437a2a7c50e5-951218"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `KdaChunkFwdIntraKernelSm100< KdaChunkFwdIntraMainloopSm100<kUseTF32Inverse, /*RoundingTF32=*/false, kUnifiedGRef, BetaType>>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_kernel_sm100.hpp#L376)

<a id="type-bba9ae869d6df4"></a> **`::run_kda_fwd_recomp_w_u_sm100_impl`**。

<a id="type-bba9ae869d6df4-f50cf6"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `KdaChunkFwdRecompWUKernelSm100<KdaChunkFwdRecompWUMainloopSm100<kStoreQG, BetaType>>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_kernel_sm100.hpp#L505)

<a id="type-9eab3d4673e3ee"></a> **`KDA_fwd_intra_params`**。

<a id="type-9eab3d4673e3ee-bd004b"></a> `GmemShapeAkk` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_config.hpp#L22)

<a id="type-9eab3d4673e3ee-3ba39d"></a> `GmemStrideAkk` 的步幅描述在该实例绑定为 `Stride<int32_t, _1, int32_t>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_config.hpp#L23)

<a id="type-366927c2872e84"></a> **`KDA_fwd_recomp_w_u_params`**。

<a id="type-366927c2872e84-7a2e85"></a> `GmemShapeWUKg` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_config.hpp#L58)

<a id="type-366927c2872e84-b32043"></a> `GmemStrideWUKg` 的步幅描述在该实例绑定为 `Stride<int32_t, _1, int32_t>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_config.hpp#L59)

<a id="type-08059ec4ccf62c"></a> **`KdaChunkFwdIntraMainloopSm100`**。

<a id="type-08059ec4ccf62c-01e584"></a> 共享内存映射 `SmemLayoutInputBF16` 在此特化采用 `decltype(coalesce( tile_to_shape(UMMA::Layout_K_SW64_Atom<ku::bf16>{}, Shape<Int<TileT>, Int<TileK>>{}, Step<_1, _2>{}), Shape<_1, _1>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L98)

<a id="type-08059ec4ccf62c-1bdefc"></a> 共享内存映射 `SmemLayoutInputFP32` 在此特化采用 `decltype(coalesce( tile_to_shape(UMMA::Layout_K_SW128_Atom<float>{}, Shape<Int<TileT>, Int<TileK>>{}, Step<_1, _2>{}), Shape<_1, _1>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L103)

<a id="type-08059ec4ccf62c-833fac"></a> 共享内存映射 `SmemLayoutMatBTF32` 在此特化采用 `decltype(coalesce( tile_to_shape( UMMA::Layout_K_SW128_Atom<ku::tf32>{}, Shape<Int<SubTileT * NumTiles>, Int<TileK>>{}, Step<_1, _2>{}), Shape<_1, _1>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L108)

<a id="type-08059ec4ccf62c-16a4b4"></a> 共享内存映射 `SmemLayoutOutputBF16` 在此特化采用 `decltype(tile_to_shape(UMMA::Layout_K_INTER_Atom<ku::bf16>{}, Shape<Int<TileT>, Int<TileT>>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L114)

<a id="type-08059ec4ccf62c-49802e"></a> 共享内存映射 `SmemLayoutOutputFP16` 在此特化采用 `decltype(tile_to_shape(UMMA::Layout_K_INTER_Atom<ku::fp16>{}, Shape<Int<TileT>, Int<TileT>>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L118)

<a id="type-08059ec4ccf62c-75b0cf"></a> `SmemLayoutInvKK_TF32_Padded` 的坐标映射在该实例绑定为 `Layout<Shape<Int<TileT>, Int<TileT>>, Stride<Int<TileT + 4>, _1>>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L129)

<a id="type-08059ec4ccf62c-4f5e35"></a> 共享内存映射 `SmemLayoutInvKK` 在此特化采用 `std::conditional_t<!UseTF32Inverse, SmemLayoutOutputFP16, SmemLayoutInvKK_TF32_Padded>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L131)

<a id="type-08059ec4ccf62c-4ebb0b"></a> 矩阵原子类型 `TiledMMA_KDAqk_N16_MASK02` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_TF32_TS_MASK02<ku::tf32, ku::tf32, float, TileT, SubTileT, UMMA::Major::K, UMMA::Major::K>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L133)

<a id="type-08059ec4ccf62c-6e2d27"></a> 矩阵原子类型 `TiledMMA_KDAqk_N16_MASK13` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_TF32_TS_MASK13<ku::tf32, ku::tf32, float, TileT, SubTileT, UMMA::Major::K, UMMA::Major::K>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L136)

<a id="type-08059ec4ccf62c-4ae49f"></a> 矩阵原子类型 `TiledMMA_KDAqk_N32_MASK02` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_TF32_TS_MASK02<ku::tf32, ku::tf32, float, TileT, SubTileT * 2, UMMA::Major::K, UMMA::Major::K>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L139)

<a id="type-08059ec4ccf62c-2c2678"></a> 矩阵原子类型 `TiledMMA_KDAqk_N32_MASK13` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_TF32_TS_MASK13<ku::tf32, ku::tf32, float, TileT, SubTileT * 2, UMMA::Major::K, UMMA::Major::K>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L142)

<a id="type-08059ec4ccf62c-85df0d"></a> 矩阵原子类型 `TiledMMA_KDAqk_N48_MASK02` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_TF32_TS_MASK02<ku::tf32, ku::tf32, float, TileT, SubTileT * 3, UMMA::Major::K, UMMA::Major::K>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L145)

<a id="type-08059ec4ccf62c-7a9be2"></a> 矩阵原子类型 `TiledMMA_KDAqk_N48_MASK13` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_TF32_TS_MASK13<ku::tf32, ku::tf32, float, TileT, SubTileT * 3, UMMA::Major::K, UMMA::Major::K>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L148)

<a id="type-08059ec4ccf62c-bbec91"></a> tile 几何 `TileShapeKK` 在此特化采用 `decltype(make_shape(_64{}, _64{}, _128{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L173)

<a id="type-08059ec4ccf62c-52a9ad"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout< Shape<Int<NumEpilogueThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L188)

<a id="type-08059ec4ccf62c-5ce2a7"></a> 拷贝操作或分片 `GmemTileCopyAtomO` 在此特化采用 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L191)

<a id="type-08059ec4ccf62c-5f55eb"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `decltype(make_tiled_copy( GmemTileCopyAtomO{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerStore>>>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L192)

<a id="type-a2e9521285fd4f"></a> **`KdaChunkFwdIntraMainloopSm100::inverse_loop`**。

<a id="type-a2e9521285fd4f-da4ddc"></a> 拷贝操作或分片 `GmemTileCopyAtomInv` 在此特化采用 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, InverseOutputType>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L830)

<a id="type-a2e9521285fd4f-e38f34"></a> 全局搬运的 tile 映射 `GmemTiledCopyInv` 在此特化采用 `decltype(make_tiled_copy( GmemTileCopyAtomInv{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerStore>>>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_intra_mainloop_sm100.hpp#L831)

<a id="type-ad35cda0345dc9"></a> **`KdaChunkFwdRecompWUMainloopSm100`**。

<a id="type-ad35cda0345dc9-0655ed"></a> 共享内存映射 `SmemLayoutInputBF16` 在此特化采用 `decltype(coalesce( tile_to_shape(UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<TileT>, Int<TileK>>{}, Step<_1, _2>{}), Shape<_1, _1>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L64)

<a id="type-ad35cda0345dc9-41dd59"></a> 共享内存映射 `SmemLayoutInputAkkBF16` 在此特化采用 `decltype(coalesce( tile_to_shape(UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<TileT>, Int<TileT>>{}, Step<_1, _2>{}), Shape<_1, _1>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L69)

<a id="type-ad35cda0345dc9-1bdefc"></a> 共享内存映射 `SmemLayoutInputFP32` 在此特化采用 `decltype(coalesce( tile_to_shape(UMMA::Layout_K_SW128_Atom<float>{}, Shape<Int<TileT>, Int<TileK>>{}, Step<_1, _2>{}), Shape<_1, _1>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L74)

<a id="type-ad35cda0345dc9-91ac69"></a> 共享内存映射 `SmemLayoutMatBBF16` 在此特化采用 `decltype(coalesce( tile_to_shape(UMMA::Layout_MN_SW128_Atom<bf16>{}, Shape<Int<TileK>, Int<TileT>>{}, Step<_1, _2>{}), Shape<_1, _1>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L85)

<a id="type-ad35cda0345dc9-58c4ad"></a> 共享内存映射 `SmemLayoutOutputBF16` 在此特化采用 `decltype(coalesce( tile_to_shape(UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<TileT>, Int<TileK>>{}, Step<_1, _2>{}), Shape<_1, _1>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L90)

<a id="type-ad35cda0345dc9-73a9aa"></a> 矩阵原子类型 `TiledMMA_KDAak` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_F16BF16_SS<bf16, bf16, float, TileT, TileK, UMMA::Major::K, UMMA::Major::MN>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L94)

<a id="type-ad35cda0345dc9-31bf47"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout< Shape<Int<NumThreadsPerWarpGroup / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L137)

<a id="type-ad35cda0345dc9-5ce2a7"></a> 拷贝操作或分片 `GmemTileCopyAtomO` 在此特化采用 `Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L140)

<a id="type-ad35cda0345dc9-5f55eb"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `decltype(make_tiled_copy( GmemTileCopyAtomO{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerStore>>>{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L141)

<a id="type-ad35cda0345dc9-d96eb5"></a> 矩阵原子类型 `MMA` 在此特化采用 `SM80_16x8x16_F32BF16BF16F32_TN`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L147)

<a id="type-ad35cda0345dc9-9beb81"></a> `TileShape_S2R` 的形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L149)

<a id="type-ad35cda0345dc9-aad493"></a> 矩阵乘加路径 `TiledMma_S2R` 在此特化采用 `decltype(make_tiled_mma(MMA{}, Layout<Shape<_4, _1, _1>>{}, TileShape_S2R{}))`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm100/kda_fwd_recomp_w_u_mainloop_sm100.hpp#L150)

<a id="type-7825b0b5a97f30"></a> **`KernelTemplate`**。

<a id="type-7825b0b5a97f30-1803e9"></a> 共享内存映射 `SmemLayoutQTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<NUM_TILES*64>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L83)

<a id="type-7825b0b5a97f30-a8f2d3"></a> 共享内存映射 `SmemLayoutQ_SW128` 在此特化采用 `SmemLayoutQTiles<D_Q_SW128/64>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L89)

<a id="type-7825b0b5a97f30-10ffa3"></a> 共享内存映射 `SmemLayoutOBuf` 在此特化采用 `decltype(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<D_V>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L91)

<a id="type-7825b0b5a97f30-2df3f1"></a> 共享内存映射 `SmemLayoutOBuf_TMA` 在此特化采用 `decltype(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<64>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L96)

<a id="type-7825b0b5a97f30-c62d82"></a> `SmemLayoutOAccumBuf` 的坐标映射在该实例绑定为 `Layout< Shape<Int<B_H>, Int<D_V>>, Stride<Int<520>, _1> >`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L102)

<a id="type-7825b0b5a97f30-4ba610"></a> 共享内存映射 `SmemLayoutS` 在此特化采用 `decltype(tile_to_shape( UMMA::Layout_K_INTER_Atom<bf16>{}, Shape<Int<B_H>, Int<B_TOPK>>{}, Step<_1, _2>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L107)

<a id="type-7825b0b5a97f30-ffdc50"></a> 共享内存映射 `SmemLayoutKTiles_SW128` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L114)

<a id="type-7825b0b5a97f30-50b393"></a> 共享内存映射 `SmemLayoutKTiles_DualGemm_SW128` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H*2>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L121)

<a id="type-7825b0b5a97f30-dce75e"></a> 共享内存映射 `SmemLayoutKTilesTransposed_SW128` 在此特化采用 `decltype(composition( SmemLayoutKTiles_SW128<NUM_TILES>{}, Layout< Shape<Int<64*NUM_TILES>, Int<B_TOPK>>, Stride<Int<B_TOPK>, _1> >{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L128)

<a id="type-7825b0b5a97f30-cec347"></a> 共享内存映射 `SmemLayoutKTiles_SW64` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW64_Atom<bf16>{}, Shape<Int<B_H>, Int<32*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L137)

<a id="type-7825b0b5a97f30-f9dc69"></a> 共享内存映射 `SmemLayoutKTiles_DualGemm_SW64` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW64_Atom<bf16>{}, Shape<Int<B_H*2>, Int<32*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L144)

<a id="type-7825b0b5a97f30-d4f742"></a> 共享内存映射 `SmemLayoutKTilesTransposed_SW64` 在此特化采用 `decltype(composition( SmemLayoutKTiles_SW64<NUM_TILES>{}, Layout< Shape<Int<32*NUM_TILES>, Int<B_TOPK>>, Stride<Int<B_TOPK>, _1> >{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L151)

<a id="type-7825b0b5a97f30-49f5bb"></a> 矩阵原子类型 `TiledMMA_P` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_F16BF16_WS_TS_NOELECT<bf16, bf16, float, B_H, B_TOPK*2, UMMA::Major::K, UMMA::Major::K>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L196)

<a id="type-7825b0b5a97f30-fcf5ee"></a> 矩阵原子类型 `TiledMMA_O` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_F16BF16_WS_SS_NOELECT<bf16, bf16, float, B_H, 256, UMMA::Major::K, UMMA::Major::MN>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/decode/head64/config.h#L200)

<a id="type-e0458db05cae55"></a> **`KernelTemplate`**。

<a id="type-e0458db05cae55-077e11"></a> 共享内存映射 `SmemLayoutQTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H/2>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L58)

<a id="type-e0458db05cae55-310225"></a> 共享内存映射 `SmemLayoutOTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H/2>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L65)

<a id="type-e0458db05cae55-ae2213"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `SmemLayoutOTiles<8>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L71)

<a id="type-e0458db05cae55-3189eb"></a> 共享内存映射 `SmemLayoutKTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_TOPK/2>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L74)

<a id="type-e0458db05cae55-3eb162"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_MN_SW128_Atom<bf16>{}, Shape<Int<256>, Int<B_TOPK>>{}, Step<_2, _1>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L80)

<a id="type-e0458db05cae55-748bad"></a> 共享内存映射 `SmemLayoutSTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_INTER_Atom<bf16>{}, Shape<Int<B_H/2>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L87)

<a id="type-e0458db05cae55-c80df3"></a> 矩阵原子类型 `TiledMMA_P_tQ` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_F16BF16_2x1SM_TS_NOELECT<bf16, bf16, float, B_H, B_TOPK, UMMA::Major::K, UMMA::Major::K>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L120)

<a id="type-e0458db05cae55-41f25d"></a> 矩阵原子类型 `TiledMMA_P_sQ` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_F16BF16_2x1SM_SS_NOELECT<bf16, bf16, float, B_H, B_TOPK, UMMA::Major::K, UMMA::Major::K>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L124)

<a id="type-7013604848e8d5"></a> **`KernelTemplate`**。

<a id="type-7013604848e8d5-4137dd"></a> 矩阵原子类型 `TiledMMA_P` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_F16BF16_2x1SM_TS_NOELECT<bf16, bf16, float, H_Q, B_TOPK*2, UMMA::Major::K, UMMA::Major::K>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L116)

<a id="type-ce2883a56b509e"></a> **`RuntimeMixedInputBlockwiseScaleConfig`**。

<a id="type-ce2883a56b509e-807f09"></a> `ShapeScale` 的形状在该实例绑定为 `Shape<Shape<int32_t, int32_t>, Shape<int32_t, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L135)

<a id="type-ce2883a56b509e-c04397"></a> 坐标步长 `StrideScale` 在此特化采用 `conditional_t<majorScale == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L137)

<a id="type-ce2883a56b509e-07938b"></a> `LayoutScale` 的坐标映射在该实例绑定为 `Layout<ShapeScale, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L141)

<a id="type-1207c442c99853"></a> **`SharedMemoryPlan`**。

<a id="type-1207c442c99853-95a516"></a> 矩阵原子类型 `TiledMMA_P` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_F16BF16_WS_TS_NOELECT<bf16, bf16, float, B_H, 128, UMMA::Major::K, UMMA::Major::K>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L141)

<a id="type-1207c442c99853-fcf5ee"></a> 矩阵原子类型 `TiledMMA_O` 在此特化采用 `decltype(make_tiled_mma( SM100_MMA_F16BF16_WS_SS_NOELECT<bf16, bf16, float, B_H, 256, UMMA::Major::K, UMMA::Major::MN>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L145)

<a id="type-96af4f0ccf5988"></a> **`Sm100MixedInputBlockwiseScaleConfig`**。

<a id="type-96af4f0ccf5988-43a22d"></a> `ShapeScale` 的形状在该实例绑定为 `Shape<Shape<Int<SFVecSizeMN>, int32_t>, Shape<Int<SFVecSizeK>, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L51)

<a id="type-96af4f0ccf5988-bd52b1"></a> 坐标步长 `StrideScale` 在此特化采用 `conditional_t<majorSFA == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L53)

<a id="type-96af4f0ccf5988-07938b"></a> `LayoutScale` 的坐标映射在该实例绑定为 `Layout<ShapeScale, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L57)

<a id="type-7807b5ba72c2e7"></a> **`Sm100SsdBuilder`**。

<a id="type-7807b5ba72c2e7-732973"></a> tile 几何 `TileShapeIntraBMM1` 在此特化采用 `decltype(make_shape(get<0>(TileShape{}), get<0>(TileShape{}), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L104)

<a id="type-7807b5ba72c2e7-2ef6ab"></a> tile 几何 `TileShapeIntraBMM2` 在此特化采用 `decltype(make_shape(get<0>(TileShape{}), get<1>(TileShape{}), get<0>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L105)

<a id="type-7807b5ba72c2e7-3e6e9b"></a> tile 几何 `TileShapeInterBMM1` 在此特化采用 `decltype(make_shape(get<2>(TileShape{}), get<1>(TileShape{}), get<0>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L106)

<a id="type-7807b5ba72c2e7-ab6e70"></a> tile 几何 `TileShapeInterBMM2` 在此特化采用 `decltype(make_shape(get<0>(TileShape{}), get<1>(TileShape{}), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L107)

<a id="type-7807b5ba72c2e7-610ac8"></a> 矩阵乘加路径 `TiledMmaIntra1` 在此特化采用 `decltype(detail::sm100_make_ss_tiled_mma<Element, Element, ElementAcc, TileShapeIntraBMM1, ClusterShape, UMMA::Major::MN, UMMA::Major::MN>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L110)

<a id="type-7807b5ba72c2e7-3404e5"></a> 矩阵乘加路径 `TiledMmaIntra2` 在此特化采用 `decltype(detail::sm100_make_ts_tiled_mma<Element, Element, ElementAcc, TileShapeIntraBMM2, ClusterShape, UMMA::Major::K, UMMA::Major::K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L114)

<a id="type-7807b5ba72c2e7-98c368"></a> 矩阵乘加路径 `TiledMmaInter1` 在此特化采用 `decltype(detail::sm100_make_ts_tiled_mma<Element, Element, ElementAcc, TileShapeInterBMM1, ClusterShape, UMMA::Major::K, UMMA::Major::K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L118)

<a id="type-7807b5ba72c2e7-378832"></a> 矩阵乘加路径 `TiledMmaInter2` 在此特化采用 `decltype(detail::sm100_make_ss_tiled_mma<Element, Element, ElementAcc, TileShapeInterBMM2, ClusterShape, UMMA::Major::MN, UMMA::Major::K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L122)

<a id="type-7807b5ba72c2e7-c0eaea"></a> MMA 几何 `MmaShapeC_MK` 在此特化采用 `decltype(partition_shape_A(TiledMmaIntra1{}, make_shape(size<0>(TileShapeIntraBMM1{}), size<2>(TileShapeIntraBMM1{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L127)

<a id="type-7807b5ba72c2e7-934ed5"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMmaIntra1{}, make_shape(size<1>(TileShapeIntraBMM1{}), size<2>(TileShapeIntraBMM1{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L129)

<a id="type-7807b5ba72c2e7-b9a61e"></a> MMA 几何 `MmaShapeQ_MK` 在此特化采用 `decltype(partition_shape_A(TiledMmaIntra2{}, make_shape(size<0>(TileShapeIntraBMM2{}), size<2>(TileShapeIntraBMM2{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L131)

<a id="type-7807b5ba72c2e7-aafa1b"></a> MMA 几何 `MmaShapeX_NK` 在此特化采用 `decltype(partition_shape_B(TiledMmaIntra2{}, make_shape(size<1>(TileShapeIntraBMM2{}), size<2>(TileShapeIntraBMM2{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L133)

<a id="type-7807b5ba72c2e7-a7ff9e"></a> MMA 几何 `MmaShapeB_MK` 在此特化采用 `decltype(partition_shape_A(TiledMmaInter1{}, make_shape(size<0>(TileShapeInterBMM1{}), size<2>(TileShapeInterBMM1{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L136)

<a id="type-7807b5ba72c2e7-354999"></a> MMA 几何 `MmaShapeP_NK` 在此特化采用 `decltype(partition_shape_B(TiledMmaInter2{}, make_shape(size<1>(TileShapeInterBMM2{}), size<2>(TileShapeInterBMM2{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L138)

<a id="type-7807b5ba72c2e7-ecee9d"></a> 全局搬运的 tile 映射 `GmemTiledCopyX` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L141)

<a id="type-7807b5ba72c2e7-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L142)

<a id="type-7807b5ba72c2e7-f085d1"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L143)

<a id="type-7807b5ba72c2e7-51e60e"></a> tile 的表示 `BlockTileX_N` 在此特化采用 `decltype(size<0,0>(MmaShapeX_NK{}) * size<1>(MmaShapeX_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L145)

<a id="type-7807b5ba72c2e7-35fd4d"></a> tile 的表示 `BlockTileX_K` 在此特化采用 `decltype(size<0,1>(MmaShapeX_NK{}) * size<2>(MmaShapeX_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L146)

<a id="type-7807b5ba72c2e7-739763"></a> 共享内存映射 `SmemLayoutAtomX` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, BlockTileX_N, BlockTileX_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L147)

<a id="type-7807b5ba72c2e7-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L150)

<a id="type-7807b5ba72c2e7-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L151)

<a id="type-7807b5ba72c2e7-7e2208"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::MN, Element, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L152)

<a id="type-7807b5ba72c2e7-2babc7"></a> tile 的表示 `BlockTileBT_M` 在此特化采用 `decltype(size<0,0>(MmaShapeB_MK{}) * size<1>(MmaShapeB_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L155)

<a id="type-7807b5ba72c2e7-df6e69"></a> tile 的表示 `BlockTileBT_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_MK{}) * size<2>(MmaShapeB_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L156)

<a id="type-7807b5ba72c2e7-1d3a7d"></a> 共享内存映射 `SmemLayoutAtomBT` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, BlockTileBT_M, BlockTileBT_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L157)

<a id="type-7807b5ba72c2e7-ee38bd"></a> 坐标到存储偏移的映射 `TmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, BlockTileBT_M, BlockTileBT_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L159)

<a id="type-7807b5ba72c2e7-fc9896"></a> tile 的表示 `BlockTileC_M` 在此特化采用 `decltype(size<0,0>(MmaShapeC_MK{}) * size<1>(MmaShapeC_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L162)

<a id="type-7807b5ba72c2e7-198cfa"></a> tile 的表示 `BlockTileC_K` 在此特化采用 `decltype(size<0,1>(MmaShapeC_MK{}) * size<2>(MmaShapeC_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L163)

<a id="type-7807b5ba72c2e7-cb5d9c"></a> 共享内存映射 `SmemLayoutAtomC` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::MN, Element, BlockTileC_M, BlockTileC_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L164)

<a id="type-7807b5ba72c2e7-7933dd"></a> tile 的表示 `BlockTileP_N` 在此特化采用 `decltype(size<0,0>(MmaShapeP_NK{}) * size<1>(MmaShapeP_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L167)

<a id="type-7807b5ba72c2e7-a9de86"></a> tile 的表示 `BlockTileP_K` 在此特化采用 `decltype(size<0,1>(MmaShapeP_NK{}) * size<2>(MmaShapeP_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L168)

<a id="type-7807b5ba72c2e7-7e7a80"></a> 共享内存映射 `SmemLayoutAtomP` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, BlockTileP_N, BlockTileP_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L169)

<a id="type-7807b5ba72c2e7-70c49d"></a> 共享内存映射 `SmemLayoutAtomPT` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::MN, Element, BlockTileP_K, BlockTileP_N>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L172)

<a id="type-7807b5ba72c2e7-9c083d"></a> tile 的表示 `BlockTileQ_M` 在此特化采用 `decltype(size<0,0>(MmaShapeQ_MK{}) * size<1>(MmaShapeQ_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L175)

<a id="type-7807b5ba72c2e7-fd6afa"></a> tile 的表示 `BlockTileQ_K` 在此特化采用 `decltype(size<0,1>(MmaShapeQ_MK{}) * size<2>(MmaShapeQ_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L176)

<a id="type-7807b5ba72c2e7-647d2d"></a> 共享内存映射 `SmemLayoutAtomQ` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, BlockTileP_N, BlockTileP_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L177)

<a id="type-7807b5ba72c2e7-067551"></a> 坐标到存储偏移的映射 `TmemLayoutAtomQ` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UMMA::Major::K, Element, BlockTileQ_M, BlockTileQ_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L179)

<a id="type-7807b5ba72c2e7-b1a83a"></a> 共享内存映射 `SmemLayoutX` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomX{}, append(MmaShapeX_NK{}, Int<StagesInput>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L182)

<a id="type-7807b5ba72c2e7-2a7d91"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomB{}, append(MmaShapeB_NK{}, Int<StagesInput>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L186)

<a id="type-7807b5ba72c2e7-4733e3"></a> 共享内存映射 `SmemLayoutBT` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomBT{}, append(MmaShapeB_MK{}, Int<StagesInput>{}), Step<_1,_2,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L191)

<a id="type-7807b5ba72c2e7-274dc8"></a> 坐标到存储偏移的映射 `TmemLayoutB` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( TmemLayoutAtomB{}, append(MmaShapeB_MK{}, Int<1>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L195)

<a id="type-7807b5ba72c2e7-40be1c"></a> 共享内存映射 `SmemLayoutC` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomC{}, append(MmaShapeC_MK{}, Int<StagesInput>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L199)

<a id="type-7807b5ba72c2e7-3657b4"></a> 共享内存映射 `SmemLayoutPT` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomPT{}, append(make_shape(get<2>(TileShape{}), get<1>(TileShape{})), Int<1>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L204)

<a id="type-7807b5ba72c2e7-f36d89"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomP{}, append(MmaShapeP_NK{}, Int<1>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L207)

<a id="type-7807b5ba72c2e7-8dc6af"></a> 坐标到存储偏移的映射 `TmemLayoutQ` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( TmemLayoutAtomQ{}, append(MmaShapeQ_MK{}, Int<1>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L211)

<a id="type-7807b5ba72c2e7-66b925"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomQ{}, append(MmaShapeQ_MK{}, Int<2>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L215)

<a id="type-7807b5ba72c2e7-778c64"></a> 共享内存映射 `SmemLayoutAtomXT` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GMMA::Major::MN, Element, decltype(get<0>(TileShape{})), decltype(get<1>(TileShape{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L220)

<a id="type-7807b5ba72c2e7-c01724"></a> 共享内存映射 `SmemLayoutXT` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomXT{}, make_shape(size<0>(TileShape{}), size<1>(TileShape{}), Int<StagesInput>{}), Step<_1,_2,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L222)

<a id="type-7807b5ba72c2e7-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L227)

<a id="type-7807b5ba72c2e7-bba409"></a> 共享内存映射 `SmemLayoutAtomY` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GMMA::Major::MN, ElementY, decltype(get<0>(EpilogueTile{})), decltype(get<1>(EpilogueTile{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L231)

<a id="type-7807b5ba72c2e7-153d8a"></a> 共享内存映射 `SmemLayoutY` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomY{}, make_shape(size<0>(EpilogueTile{}), size<1>(EpilogueTile{}), Int<StagesOutput>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L233)

<a id="type-7807b5ba72c2e7-c168cd"></a> 共享内存映射 `SmemLayoutStoreP` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomP{}, append(make_shape(get<1>(TileShape{}), get<2>(TileShape{})), Int<1>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L237)

<a id="type-7807b5ba72c2e7-325345"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `ssd::kernel::SsdKernelTmaWarpSpecialized<CollectiveMainloop, CollectiveEpilogue, TileScheduler>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L255)

<a id="type-040684d204cfc0"></a> **`Sm1xxBlockScaledConfig`**。

<a id="type-040684d204cfc0-085974"></a> 缩放表示 `Sm1xxBlkScaledChunk` 在此特化采用 `Sm1xxBlockScaledBasicChunk<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L66)

<a id="type-040684d204cfc0-93705c"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout( make_shape(int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L71)

<a id="type-37c5a624573345"></a> **`Sm1xxBlockScaledConfig`**。

<a id="type-37c5a624573345-085974"></a> 缩放表示 `Sm1xxBlkScaledChunk` 在此特化采用 `Sm1xxBlockScaledBasicChunk<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L66)

<a id="type-37c5a624573345-93705c"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout( make_shape(int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L71)

<a id="type-d806a195cdb529"></a> **`Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`**。

<a id="type-d806a195cdb529-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L113)

<a id="type-d806a195cdb529-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L114)

<a id="type-d806a195cdb529-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L115)

<a id="type-d806a195cdb529-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L116)

<a id="type-d806a195cdb529-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L119)

<a id="type-d806a195cdb529-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L122)

<a id="type-d806a195cdb529-8fcb12"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout(sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L137)

<a id="type-7e00d0c9d1fd89"></a> **`Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`**。

<a id="type-7e00d0c9d1fd89-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L123)

<a id="type-7e00d0c9d1fd89-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L124)

<a id="type-7e00d0c9d1fd89-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L125)

<a id="type-7e00d0c9d1fd89-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L126)

<a id="type-7e00d0c9d1fd89-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L129)

<a id="type-7e00d0c9d1fd89-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L132)

<a id="type-7e00d0c9d1fd89-8fcb12"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout(sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L147)

<a id="type-712588ec382f4c"></a> **`Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`**。

<a id="type-712588ec382f4c-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L148)

<a id="type-712588ec382f4c-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L149)

<a id="type-712588ec382f4c-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L150)

<a id="type-712588ec382f4c-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L151)

<a id="type-712588ec382f4c-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L154)

<a id="type-712588ec382f4c-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L157)

<a id="type-712588ec382f4c-82b1a8"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout(sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L175)

<a id="type-3914ac027a80fc"></a> **`Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`**。

<a id="type-3914ac027a80fc-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L158)

<a id="type-3914ac027a80fc-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L159)

<a id="type-3914ac027a80fc-29a51f"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVecSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L160)

<a id="type-3914ac027a80fc-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L161)

<a id="type-3914ac027a80fc-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L164)

<a id="type-3914ac027a80fc-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L167)

<a id="type-3914ac027a80fc-82b1a8"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout(sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L185)

<a id="type-7adbadcb1bc6b5"></a> **`Sm1xxBlockScaledOutputConfig`**。

<a id="type-7adbadcb1bc6b5-615b38"></a> 缩放表示 `Sm1xxBlkScaledChunk` 在此特化采用 `detail::Sm1xxBlockScaledBasicChunk<SFVecSize, major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L186)

<a id="type-7adbadcb1bc6b5-901b40"></a> 坐标到存储偏移的映射 `LayoutKMajorSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout(make_shape (int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L191)

<a id="type-7adbadcb1bc6b5-405e11"></a> 坐标到存储偏移的映射 `LayoutMNMajorSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout(make_shape (int32_t(0), int32_t(0), int32_t(0)), make_stride( _1{}, int32_t(0), int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L194)

<a id="type-7adbadcb1bc6b5-8b82ed"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `conditional_t<major == UMMA::Major::K, LayoutKMajorSF, LayoutMNMajorSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L197)

<a id="type-b934924478838a"></a> **`Sm1xxBlockScaledOutputConfig`**。

<a id="type-b934924478838a-615b38"></a> 缩放表示 `Sm1xxBlkScaledChunk` 在此特化采用 `detail::Sm1xxBlockScaledBasicChunk<SFVecSize, major>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L196)

<a id="type-b934924478838a-901b40"></a> 坐标到存储偏移的映射 `LayoutKMajorSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout(make_shape (int32_t(0), int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L201)

<a id="type-b934924478838a-405e11"></a> 坐标到存储偏移的映射 `LayoutMNMajorSF` 在此特化采用 `decltype(blocked_product(SfAtom{}, make_layout(make_shape (int32_t(0), int32_t(0), int32_t(0)), make_stride( _1{}, int32_t(0), int32_t(0)))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L204)

<a id="type-b934924478838a-8b82ed"></a> 坐标到存储偏移的映射 `LayoutSF` 在此特化采用 `conditional_t<major == UMMA::Major::K, LayoutKMajorSF, LayoutMNMajorSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L207)

<a id="type-310b01183117a5"></a> **`SsdKernelTmaWarpSpecialized::SharedStorage::TensorStorage`**。

<a id="type-310b01183117a5-fad1b6"></a> 回写路径 `EpilogueTensorStorage` 随 `CollectiveEpilogue` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_tma_warpspecialized.hpp#L132)

<a id="type-310b01183117a5-051542"></a> 主循环路径 `MainloopTensorStorage` 随 `CollectiveMainloop` 的关联类型 `TensorStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_tma_warpspecialized.hpp#L133)

<a id="type-6dff4f0ca54f30"></a> **`tmem_cols`**。

<a id="type-6dff4f0ca54f30-1bc2d6"></a> 共享内存映射 `SmemLayoutQNoPE` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<D_V>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L50)

<a id="type-6dff4f0ca54f30-1435f1"></a> 共享内存映射 `SmemLayoutQRoPE` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW64_Atom<bf16>{}, Shape<Int<B_H>, Int<D_Q-D_V>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L56)

<a id="type-6dff4f0ca54f30-0a779c"></a> 共享内存映射 `SmemLayoutOTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L63)

<a id="type-6dff4f0ca54f30-ae2213"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `SmemLayoutOTiles<8>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L69)

<a id="type-6dff4f0ca54f30-9e0a89"></a> 共享内存映射 `SmemLayoutKTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_TOPK>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L72)

<a id="type-6dff4f0ca54f30-c32736"></a> 共享内存映射 `SmemLayoutKNoPE` 在此特化采用 `SmemLayoutKTiles<8>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L78)

<a id="type-6dff4f0ca54f30-08c140"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(coalesce( composition( SmemLayoutKNoPE{}, Layout<Shape<Int<D_V>, Int<B_TOPK>>, Stride<Int<B_TOPK>, _1>>{} ) , Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L79)

<a id="type-6dff4f0ca54f30-84544e"></a> 共享内存映射 `SmemLayoutKRoPE` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW64_Atom<bf16>{}, Shape<Int<B_TOPK>, Int<64>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L86)

<a id="type-6dff4f0ca54f30-f05d36"></a> 共享内存映射 `SmemLayoutKNoPE_TiledMMA` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_TOPK*2>, Int<D_V/2>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L92)

<a id="type-6dff4f0ca54f30-4fc228"></a> 共享内存映射 `SmemLayoutKRoPE_TiledMMA` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_SW64_Atom<bf16>{}, Shape<Int<B_TOPK*2>, Int<64/2>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L98)

<a id="type-6dff4f0ca54f30-49b041"></a> 共享内存映射 `SmemLayoutS` 在此特化采用 `decltype(coalesce(tile_to_shape( UMMA::Layout_K_INTER_Atom<bf16>{}, Shape<Int<B_H>, Int<B_TOPK>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head64/config.h#L104)

[返回SM100 primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
