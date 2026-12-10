# CuTe C++ 的张量视图、atom 和流水 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[具名 API 的实参](#category-6317310cf) · [BLACKWELL 算法的实际操作数](#category-9a9112e5e) · [PORTABLE 算法的实际操作数](#category-48e870b2a) · [PORTABLE 调用与架构选择](#category-827dc408d) · [SM100 调用与架构选择](#category-97edc64ec)

<a id="category-6317310cf"></a>

## 具名 API 的实参

- [cp_async_wait](call-cp-async-wait.md)　`调用未传显式数据参数 … SM80_CP_ASYNC_CACHEGLOBAL_ZFILL：Int〈N〉`

- [local_partition](call-local-partition.md)　`tensor为 tile_D，tiler为 ThreadLayout{}，线程坐标为 threadIdx.x … ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_：tensor为 smem_q_pe_128b`

- [local_tile（1）](call-local-tile-1.md)　`原 tensor为 A，tile为 make_shape(Int〈BlockM〉{}, Int〈BlockK〉{})，ti … Arguments：原 tensor为 B，tile为 make_tile(Int〈kCTAN〉{}, Int〈kCTA`

- [local_tile（2）](call-local-tile-2.md)　`Arguments：原 tensor为 C，tile为 make_tile(Int〈kCTAM〉{}, Int〈kCTA … Gather：原 tensor为 mQL，tile为 TileShapeQK{}，tile 坐标为 make_coo`

- [local_tile（3）](call-local-tile-3.md)　`Gather：原 tensor为 mQR，tile为 TileShapeQK{}，tile 坐标为 make_coo … Params：原 tensor为 domain_offset(make_coord(seqlen_info.offset_k`

- [local_tile（4）](call-local-tile-4.md)　`Params：原 tensor为 domain_offset(make_coord(seqlen_info.offset_p … Params：原 tensor为 mQ(_, _, bidh, bidb)，tile为 select〈0，tile 坐`

- [local_tile（5）](call-local-tile-5.md)　`Params：原 tensor为 mQ_qdl，tile为 TileShapeQK{}，tile 坐标为 make_ … TensorMaps：原 tensor为 mA_mkl，tile为 TileShape{}，tile 坐标为 mak`

- [local_tile（6）](call-local-tile-6.md)　`TensorMaps：原 tensor为 mB_nkl，tile为 TileShape{}，tile 坐标为 mak … ifndef FLASHINFER_ATTENTION_HOPPER_UTILS_CUH_：原 tensor为 m_tens`

- [local_tile（7）](call-local-tile-7.md)　`ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_：原 tensor为 smem_ckv_chu … ifndef SRC_ATTENTION_PREFILL_KERNELS_CUH_：原 tensor为 sVT，tile为`

- [logical_divide（1）](call-logical-divide-1.md)　`原布局或 tensor为 CLayout{}，tiler为 tiler … Sm120BlockScaledSFConfig：原布局或 tensor为 sfatensor，tiler为 t_til`

- [logical_divide（2）](call-logical-divide-2.md)　`Sm120BlockScaledSFConfig：原布局或 tensor为 sfbtensor，tiler为 t_til … is_zip_layout：原布局或 tensor为 t，tiler为 tiler`

- [make_tiled_copy（1）](call-make-tiled-copy-1.md)　`copy atom为 Atom{}，目标分片/映射为 thr_layout，值或线程布局为 val_layout … DefaultGemmConfigurationToCutlass3Types：copy atom为 Copy_Atom〈U`

- [make_tiled_copy（2）](call-make-tiled-copy-2.md)　`DefaultGemmConfigurationToCutlass3Types：copy atom为 Copy_Atom〈U … Rotary：copy atom为 Copy_Atom〈AutoVectorizingCopyWithAssumedAlig`

- [make_tiled_copy（3）](call-make-tiled-copy-3.md)　`SM75_CuTe_Turing, Movm：copy atom为 Copy_Atom〈SM75_U32x1_MOVM_T … traits_vec_t：copy atom为 Copy_Atom〈SM90_U32x4_STSM_N，目标分片/映射为`

- [make_tiled_copy_A](call-make-tiled-copy-a.md)　`copy atom为 Copy_Atom〈SM75_U32x4_LDSM_N，目标分片/映射为 typename T::In … ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_：copy atom为 Copy_Atom〈S`

- [make_tiled_copy_B](call-make-tiled-copy-b.md)　`copy atom为 S2RCopyAtomB{}，目标分片/映射为 tiled_mma … ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_：copy atom为 Copy_Atom〈S`

- [make_tiled_copy_B_warpcontiguousN](call-make-tiled-copy-b-warpcontiguousn.md)　`TiledMMA：copy atom为 Copy_Atom〈Args...〉 const& copy_atom，目标分片/ … TiledMMA：copy atom为 typename Kernel_traits::SmemCopyAtom{}，目标`

- [make_tiled_copy_C](call-make-tiled-copy-c.md)　`copy atom为 Copy_Atom〈SM90_U32x4_STSM_N，目标分片/映射为 InputT〉{}，值或线 … ifndef SRC_STEM_STEM_KERNELS_CUH_：copy atom为 R2SCopyAtomC{}，目`

- [make_tiled_copy_C_atom](call-make-tiled-copy-c-atom.md)　`copy atom为 typename KT::TmaStoreConfig::CopyAtomC{}，目标分片/映射为 m … Tiler：copy atom为 Copy_Atom〈CArgs...〉 const& copy_atom，目标分片/映射`

- [make_tiled_copy_C_warpcontiguousN](call-make-tiled-copy-c-warpcontiguousn.md)　`TiledMMA：copy atom为 Copy_Atom〈Args...〉 const& copy_atom，目标分片/ … TiledMMA：copy atom为 typename Kernel_traits::SmemCopyAtomPdS{}`

- [make_tiled_copy_D](call-make-tiled-copy-d.md)　`AccEngine：copy atom为 Copy_Atom〈SM100_LOAD_256bit_CACHE_NOALLOC … TiledMma：copy atom为 Copy_Atom〈CopyOpR2S，目标分片/映射为 SmemElement`

- [make_tiled_copy_E](call-make-tiled-copy-e.md)　`ETensor：copy atom为 Copy_Atom〈CArgs...〉 const& copy_atom，目标分片/ … FrgTensorC：copy atom为 copy_atom_E，目标分片/映射为 tiled_mma`

- [make_tiled_copy_impl](call-make-tiled-copy-impl.md)　`AdaBlockwiseGemmTraits：copy atom为 GmemCopyAtomScale{}，目标分片/映射 … traits_vec_t：copy atom为 copy_atom，目标分片/映射为 layout_tv，值或线程布局`

- [make_tiled_copy_P_interleave](call-make-tiled-copy-p-interleave.md)　`调用未传显式数据参数`

- [make_tiled_copy_S](call-make-tiled-copy-s.md)　`copy atom为 cute::Copy_Atom〈typename KT::TmaStoreConfig::CopyOpR2 … TiledMma：copy atom为 Copy_Atom〈CopyOpS2R，目标分片/映射为 SmemElement`

- [make_tiled_copy_V_interleave_trans](call-make-tiled-copy-v-interleave-trans.md)　`调用未传显式数据参数`

- [make_tiled_copy_Y_interleave](call-make-tiled-copy-y-interleave.md)　`alignas：copy atom为 R2SCopyAtom const& copy_atom … ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_FP8_QPERTOKEN_PER`

- [make_tiled_mma（1）](call-make-tiled-mma-1.md)　`atom为 MMA_ATOM{} … ClusterShape_MNK：atom为 cute::SM100_MMA_TF32_SS_SPARSE〈ElementA`

- [make_tiled_mma（2）](call-make-tiled-mma-2.md)　`ClusterShape_MNK：atom为 cute::SM100_MMA_TF32_TS〈ElementAMma，线程 … KernelScheduleType：atom为 cute::SM100_MMA_F16BF16_TS_SCALED〈Ele`

- [make_tiled_mma（3）](call-make-tiled-mma-3.md)　`KernelScheduleType：atom为 cute::SM100_MMA_F8F6F4_2x1SM_TS〈Eleme … ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_：atom为 MMA_Atom〈MMA_Tra`

- [make_tma_atom](call-make-tma-atom.md)　`Alpha：操作为 SM90_TMA_LOAD_MULTICAST{}，global tensor为 mA，share … TypeQKV：操作为 SM90_TMA_LOAD{}，global tensor为 mV，shared 布局为 t`

- [partition_A（1）](call-partition-a-1.md)　`A tensor为 gA … ThrMMA：A tensor为 atensor`

- [partition_A（2）](call-partition-a-2.md)　`TiledBMM2：A tensor为 gK … ifndef SRC_STEM_STEM_KERNELS_CUH_：A tensor为 sQ`

- [partition_B（1）](call-partition-b-1.md)　`B tensor为 gABPre … ThrMMA：B tensor为 BTensor&& btensor`

- [partition_B（2）](call-partition-b-2.md)　`ThrMMA：B tensor为 btensor … ifndef SRC_STEM_STEM_KERNELS_CUH_：B tensor为 sK`

- [partition_C（1）](call-partition-c-1.md)　`C/D tensor为 cC … SharedStorage：C/D tensor为 cC`

- [partition_C（2）](call-partition-c-2.md)　`SharedStorage：C/D tensor为 gBias … ifndef SRC_STEM_STEM_KERNELS_CUH_：C/D tensor为 gI`

- [partition_D（1）](call-partition-d-1.md)　`目标 tensor为 cD … AdaBlockwiseGemmKernel：目标 tensor为 sB`

- [partition_D（2）](call-partition-d-2.md)　`AdaBlockwiseGemmKernel：目标 tensor为 sO … GTensorB：目标 tensor为 tensor_compute_ind_sw`

- [partition_D（3）](call-partition-d-3.md)　`Gather：目标 tensor为 cS … Params：目标 tensor为 gD_mc_red`

- [partition_D（4）](call-partition-d-4.md)　`Params：目标 tensor为 gK … ProblemShape：目标 tensor为 tStS_P`

- [partition_D（5）](call-partition-d-5.md)　`ProblemShape：目标 tensor为 tStS_v … ThrCopy：目标 tensor为 DTensor&& dtensor`

- [partition_D（6）](call-partition-d-6.md)　`TiledBMM2：目标 tensor为 tCsAcc1 … ifndef SRC_ATTENTION_DECODE_SM90_DYNAMIC_SMALLM_FP8_QPERTOKEN_PE`

- [partition_D（7）](call-partition-d-7.md)　`ifndef SRC_ATTENTION_DECODE_SM90_STATIC_SMALLM_BF16_DIM128_STATI … traits_vec_t：目标 tensor为 sVt_tile`

- [partition_S（1）](call-partition-s-1.md)　`源 tensor为 cKV … AccLayout：源 tensor为 sD_imag_epi`

- [partition_S（2）](call-partition-s-2.md)　`AccLayout：源 tensor为 sD_real_epi … ConsumerStoreCallbacks：源 tensor为 sInvStddev`

- [partition_S（3）](call-partition-s-3.md)　`ConsumerStoreCallbacks：源 tensor为 sMean … KTileIterator：源 tensor为 gSFB_k_compact`

- [partition_S（4）](call-partition-s-4.md)　`KTileIterator：源 tensor为 gScaleA … Params：源 tensor为 make_tensor〈ElementPartial〉(TileShape_MK{})`

- [partition_S（5）](call-partition-s-5.md)　`Params：源 tensor为 pD_red … ProblemShape_MNKL：源 tensor为 as_position_independent_swizzle_te`

- [partition_S（6）](call-partition-s-6.md)　`ProblemShape_MNKL：源 tensor为 as_position_independent_swizzle_te … TensorStorage：源 tensor为 gX`

- [partition_S（7）](call-partition-s-7.md)　`TensorStorage：源 tensor为 gZ … if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ 〉= 1000 && __CUDA_A`

- [partition_S（8）](call-partition-s-8.md)　`if (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ 〉= 1000 && __CUDA_A … traits_vec_t：源 tensor为 sVt_tile`

- [tile_to_shape（1）](call-tile-to-shape-1.md)　`原布局为 GMMA::Layout_K_SW128_Atom〈InputT〉{}，目标形状为 Layout〈 Shape〈I … AttentionKVCachePrefillQKTokenVTensorFp8Config：原布局为 SLayoutVAt`

- [tile_to_shape（2）](call-tile-to-shape-2.md)　`AttentionKVCachePrefillQKTokenVTensorFp8Config：原布局为 SLayoutVAt … CollectiveMma：原布局为 SmemLayoutAtomA{}，目标形状为 make_shape(shape〈`

- [tile_to_shape（3）](call-tile-to-shape-3.md)　`CollectiveMma：原布局为 SmemLayoutAtomA{}，目标形状为 make_shape(shape〈 … GroupGEMMFp8Config：原布局为 SLayoutXAtom{}，目标形状为 make_shape(Int〈`

- [tile_to_shape（4）](call-tile-to-shape-4.md)　`GroupGEMMFp8Config：原布局为 SLayoutYAtom{}，目标形状为 make_shape(Int〈 … Sm120BlockScaledABLoadConfig：原布局为 SmemLayoutAtomA{}，目标形状为 ma`

- [tile_to_shape（5）](call-tile-to-shape-5.md)　`Sm120BlockScaledABLoadConfig：原布局为 SmemLayoutAtomB{}，目标形状为 ma … ifndef FLASHINFER_DECODE_CUTE_SM80_CUH_：原布局为 LayoutSwizzleAtom`

- [tma_partition（1）](call-tma-partition-1.md)　`Alpha：TMA 或 CTA 坐标为 tma_a，CTA 布局或分片为 Int〈0〉{}，其余操作数为 Layou … TensorMaps：TMA 或 CTA 坐标为 *observed_tma_load_sfa_，CTA 布局或分片为`

- [tma_partition（2）](call-tma-partition-2.md)　`TensorMaps：TMA 或 CTA 坐标为 *observed_tma_load_sfb_，CTA 布局或分片为  … TmaAtomV：TMA 或 CTA 坐标为 *tma_atom_V，CTA 布局或分片为 Int〈0〉{}，其余操作`

- [tma_store_wait](call-tma-store-wait.md)　`调用未传显式数据参数`

- [warpgroup_arrive](call-warpgroup-arrive.md)　`调用未传显式数据参数`

- [warpgroup_wait](call-warpgroup-wait.md)　`调用未传显式数据参数`

- [zipped_divide（1）](call-zipped-divide-1.md)　`原布局或 tensor为 mOutput，tiler为 typename AmpereUnpredicatedFprop:: … TileShape：原布局或 tensor为 cute::make_layout(problem)，tiler为 Til`

- [zipped_divide（2）](call-zipped-divide-2.md)　`TiledBMM2：原布局或 tensor为 sAcc1(_,_,0)，tiler为 Int〈CTA_qHLocal * … select_packing：原布局或 tensor为 zeros，tiler为 pack`

<a id="category-9a9112e5e"></a>

## BLACKWELL 算法的实际操作数

- [BLACKWELL api · cute-cpp](blackwell-api-additional-operands.md)　`initialize_tensor`

<a id="category-48e870b2a"></a>

## PORTABLE 算法的实际操作数

- [PORTABLE api · cute-cpp](portable-api-additional-operands.md)　`transform`

<a id="category-827dc408d"></a>

## PORTABLE 调用与架构选择

- [PORTABLE contracts 源码用法](portable-contracts-source-usage.md)　`algorithm/prefer.hpp`

<a id="category-97edc64ec"></a>

## SM100 调用与架构选择

- [SM100 contracts 源码用法](sm100-contracts-source-usage.md)　`initialize_preferred_cluster_launch`

[返回CuTe C++ 的张量视图、atom 和流水 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
