# SM100 · 内核配置如何取值（42）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7c1c9e4fb84e9"></a> `Sm100MlaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L801)

<a id="rule-c88ab67241c98"></a> `Sm100MlaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L801)

<a id="rule-818af1a6a530e"></a> `Sm100MlaFwdMainloopTmaWarpspecialized::correction_epilogue`。尺寸 `kCorrectionTileSize` 取 `32 / sizeof(ElementOut)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L801)

<a id="rule-f5d3006cab5db"></a> `Sm100MlaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L886)

<a id="rule-8f84375f4494a"></a> `Sm100MlaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L888)

<a id="rule-52aab8649ff2f"></a> `Sm100MlaFwdMainloopTmaWarpspecialized::correction_rescale`。尺寸 `kCorrectionTileSize` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L888)

<a id="rule-3223fe442ee4e"></a> `Sm100SparseGemmTmaUmmaCarveout`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L90)

<a id="rule-8adb8e2dd7b73"></a> `Sm100SparseGemmTmaUmmaCarveout`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L90)

<a id="rule-9a180a29dbc3b"></a> `Sm100SparseGemmTmaUmmaCarveout`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L81)

<a id="rule-053df1589aab4"></a> `Sm100SparseGemmTmaUmmaCarveout`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L81)

<a id="rule-6ad9e6edec515"></a> `Sm100SparseGemmTmaUmmaCarveout`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L94)

<a id="rule-f1135a0295aad"></a> `Sm100SparseGemmTmaUmmaCarveout`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L94)

<a id="rule-8d95c05c1e192"></a> `Sm100SparseGemmTmaUmmaCarveout`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L85)

<a id="rule-c0d80e8d4d83c"></a> `Sm100SparseGemmTmaUmmaCarveout`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L85)

<a id="rule-d965f16cbdc2b"></a> `Sm100SsdBuilder`。流水级数 `StagesInput` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L101)

<a id="rule-12886d9f42b9b"></a> `Sm100SsdBuilder`。流水级数 `StagesOutput` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_builder.hpp#L102)

<a id="rule-7a1ac903fd008"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<TmaWarpSpecialized1Sm, Schedule>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1171)

<a id="rule-4b191f1ce919f"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<TmaWarpSpecialized1Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1154)

<a id="rule-638a776fef8dd"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<TmaWarpSpecialized1Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1153)

<a id="rule-9e1681a655457"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<TmaWarpSpecialized1Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L465)

<a id="rule-6846d527a8437"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<TmaWarpSpecialized1Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1154)

<a id="rule-25d6cad604996"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is1SmMma` 取 `is_base_of_v<TmaWarpSpecialized1Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1171)

<a id="rule-6998440e3531f"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1172)

<a id="rule-1a59abca17056"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1155)

<a id="rule-8bb0cc5e44be8"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1154)

<a id="rule-4f1098bacb092"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L466)

<a id="rule-485633de14710"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1155)

<a id="rule-3ad1ee7714902"></a> `Sm100TmaBuilderImpl`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1172)

<a id="rule-d77dd0a58dcdf"></a> `Sm100TmaBuilderImpl`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1233)

<a id="rule-a536c0967d506"></a> `Sm100TmaBuilderImpl`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1216)

<a id="rule-8c7c3517aa916"></a> `Sm100TmaBuilderImpl`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1215)

<a id="rule-ad1aa1479f17e"></a> `Sm100TmaBuilderImpl`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L598)

<a id="rule-7fda6e3492e69"></a> `Sm100TmaBuilderImpl`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1216)

<a id="rule-fedbb75970cff"></a> `Sm100TmaBuilderImpl`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1254)

<a id="rule-cf9674307c472"></a> `Sm100TmaBuilderImpl::dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L612)

<a id="rule-ae5a88a89a55f"></a> `Sm100TmaBuilderImpl::epilogue_tile`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L519)

<a id="rule-b00329471a9f2"></a> `Sm100TmaBuilderImpl::epilogue_tile`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L530)

<a id="rule-88c7a96388412"></a> `Sm100TmaBuilderImpl::epilogue_tile`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L531)

<a id="rule-cd74ac6a2865e"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{}) / cute::size<0>(tl_vmnk)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L132)

<a id="rule-afe9c9ba9d62d"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{}) / cute::size<0>(tl_vmnk)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L142)

<a id="rule-caa49b36c6029"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{}) / cute::size<0>(tl_vmnk)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L132)

<a id="rule-c0d6beaee97aa"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`。MMA 组织 `MMA_NSF` 取 `TiledMma::K / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L111)

<a id="rule-5e5310076b899"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`。MMA 组织 `MMA_NSF` 取 `TiledMma::K / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L121)

<a id="rule-83efc6199240e"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFA`。MMA 组织 `MMA_NSF` 取 `TiledMma::K / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L111)

<a id="rule-4d8f006f8edce"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_NSF` 取 `TiledMma::K / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L146)

<a id="rule-e590b2887751c"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_NSF` 取 `TiledMma::K / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L156)

<a id="rule-1db0c4080067e"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_NSF` 取 `TiledMma::K / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L146)

<a id="rule-61b28f08f23f1"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_N_SFB` 取 `cutlass::ceil_div(MMA_N, Blk_MN{}) * Blk_MN{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L170)

<a id="rule-69e1f1c5d56ed"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_N_SFB` 取 `cutlass::ceil_div(MMA_N, Blk_MN{}) * Blk_MN{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L180)

<a id="rule-d9ede8d94321e"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_N_SFB` 取 `cutlass::ceil_div(MMA_N, Blk_MN{}) * Blk_MN{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L170)

<a id="rule-51b0ed1cff4e0"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L167)

<a id="rule-c4e18b486cb3d"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L177)

<a id="rule-8721c31ba73ec"></a> `Sm1xxBlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L167)

<a id="rule-ee8906aaabc0b"></a> `SsdEpilogue`。缩放项 `HasBlockScaleD` 取 `HasBlockScaleD_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L68)

<a id="rule-2f3f0db100f7b"></a> `SsdEpilogue`。缩放项 `HasScaleD` 取 `HasScaleD_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_epilogue.hpp#L67)

<a id="rule-5db1f7f1a0fc2"></a> `SsdKernelTmaWarpSpecialized`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_tma_warpspecialized.hpp#L62)

<a id="rule-b13ff87360997"></a> `SsdKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_tma_warpspecialized.hpp#L158)

<a id="rule-b54375cc909a3"></a> `SsdKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `384`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_tma_warpspecialized.hpp#L159)

<a id="rule-426f4c39131d9"></a> `SsdKernelTmaWarpSpecialized`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_tma_warpspecialized.hpp#L61)

<a id="rule-26a045702671b"></a> `SsdKernelTmaWarpSpecialized`。线程数 `NumMmaThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/kernel/sm100_ssd_kernel_tma_warpspecialized.hpp#L60)

<a id="rule-d053b178c04a4"></a> `SsdMainloopTmaWarpSpecialized`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L92)

<a id="rule-454b86d9f6e62"></a> `SsdMainloopTmaWarpSpecialized`。流水级数 `StagesInput` 取 `StagesInput_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L76)

<a id="rule-1c5bcdf1c0900"></a> `SsdMainloopTmaWarpSpecialized`。流水级数 `StagesOutput` 取 `StagesOutput_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L77)

<a id="rule-9449fe9145596"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L249)

<a id="rule-96edee91fb48f"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L242)

<a id="rule-66122f74b59c4"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L242)

<a id="rule-39d54c036c8a3"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L223)

<a id="rule-e857bfdd97370"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L237)

<a id="rule-3eaecfa00047b"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L233)

<a id="rule-0e19235d6b00a"></a> `TensorMapStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/sm100_epilogue_array_tma_warpspecialized.hpp#L242)

<a id="rule-8c763f4add46c"></a> `chunk_kda_bwd_wy_dqkg_fused`。分支 `scale is None`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L3031)

<a id="rule-2c2d1fffd35b8"></a> `cute`。掩码或有效范围 `Sm100MmaPeerBitMask` 取 `0xFEFFFFFF`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/copy_sm100_tma.hpp#L45)

<a id="rule-9f86a31f72d4f"></a> `cute`。掩码或有效范围 `Sm100MmaPeerBitMask` 取 `0xFEFFFFFF`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/arch/copy_sm100_tma.hpp#L45)

<a id="rule-01a1ab83eecef"></a> `cute`。掩码或有效范围 `Sm100MmaPeerBitMask` 取 `0xFEFFFFFF`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/copy_sm100_tma.hpp#L45)

<a id="rule-6242dc2036a8d"></a> `cute`。掩码或有效范围 `Sm100MmaPeerBitMask` 取 `0xFEFFFFFF`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/copy_sm100_tma.hpp#L43)

<a id="rule-f7e664dc81302"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L71)

<a id="rule-48a5806eace03"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L71)

<a id="rule-5c4979d26baa0"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L72)

<a id="rule-77f19a8ce5984"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L72)

<a id="rule-b136f37cb47a3"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L74)

<a id="rule-a771ec94aa912"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L74)

<a id="rule-39301c5f386f2"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L73)

<a id="rule-26199d7cff20a"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x128x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L73)

<a id="rule-cdced9a19eae1"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L147)

<a id="rule-9a09f646a3eb7"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L147)

<a id="rule-cb52ccd4798f4"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L148)

<a id="rule-840754a7344c9"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L148)

<a id="rule-6ac5c8d589d96"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L150)

<a id="rule-c4be210d04628"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L150)

<a id="rule-e264ec14a8511"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L149)

<a id="rule-27841da158501"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x192x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L149)

<a id="rule-99219926bd6f2"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L223)

<a id="rule-ca003260967fc"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L223)

<a id="rule-733d30699cf5e"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L224)

<a id="rule-c37f339c8172a"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 的对齐常量 `kAlignmentB` 取 `32`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L224)

<a id="rule-a5463190afcb0"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L226)

<a id="rule-519708464e39c"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L226)

<a id="rule-069432dcfefb0"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L225)

<a id="rule-2397141aca3ad"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_128x256x256_0_vs32_tnt_align64_o_1sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。D 以元素计的对齐数等于 128 除以 `ElementD` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L225)

<a id="rule-ab13000e0d3f5"></a> `cutlass3x_sm100_bssptensorop_bsspgemm_ue4m3xe2m1_ue4m3xe2m1_f32_f16_e2m1_256x128x256_0_vs32_tnt_align64_o_2sm`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 的对齐常量 `kAlignmentA` 取 `64`；单位以该 builder 的元素约定核对。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_blockscaled_sparse_tensorop_gemm/sm100_bssp_gemm_nvf4_nvf4_f32_f16_nvf4_o_tnt_streamk.cu#L299)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
