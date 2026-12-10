# cute.slice_ · 调用时的参数与作用域（1）

固定给定 mode 的坐标获得较低秩的视图。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ef76834589da9b"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_grid`：`tile_shape_mnk`，`(None, None, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1219)

<a id="args-362fd767a70cc8"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`：`tile_shape_mnk`，`(None, 0, None)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1108)

<a id="args-0e937aae86a8f3"></a> `BlackwellDenseGemmBf16Fp4Kernel._make_tma_atoms_and_tensors`：`smem_layout_staged`，`(None, None, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1261 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1261)

<a id="args-c37d48d9e23554"></a> `BlackwellDenseGemmBf16Fp4Kernel._make_tma_store_atoms_and_tensors`：`epi_smem_layout_staged`，`(None, None, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1240)

<a id="args-83ca1e679239c3"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`a_smem_layout_staged`，`(None, None, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 511 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L511)

<a id="args-19cecc6644de26"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`b_packed_smem_layout_staged`，`(None, None, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 512 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L512)

<a id="args-b95212424f493e"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`b_sf_smem_layout_staged`，`(None, None, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 513 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L513)

<a id="args-e1e057ac1ca69b"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cta_layout_mnk`，`(0, None, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L589)

<a id="args-e5962d45920855"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cta_layout_mnk`，`(None, 0, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L600)

<a id="args-bcfcf34aadbdb8"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`self.tile_shape_mnk`，`(None, 0, None)`。 [dense_gemm_bf16_fp4_blackwell.py 第 559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L559)

<a id="args-6fa4fcd673d7e9"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`self.tile_shape_mnk`，`(None, None, 0)`。 [dense_gemm_bf16_fp4_blackwell.py 第 582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L582)

<a id="args-03377f9c4e4f51"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 995 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L995)

<a id="args-8a59c2007ce34e"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1008 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1008)

<a id="args-dfd3b8ed41e747"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [sm100_hd256_2cta_fmha_forward.py 第 852 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L852)

<a id="args-f10a5fb0a6f2a7"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [sm100_hd256_2cta_fmha_forward.py 第 865 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L865)

<a id="args-e9201947658878"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`self.b_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 861 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L861)

<a id="args-de2d9f5f87aa1b"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`self.c_smem_layout_staged`，`(None, None, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L918)

<a id="args-60fba729fdb623"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`self.sfb_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L875)

<a id="args-93e7f5c112f5f8"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_grid`：`cta_tile_shape_mnk`，`(None, None, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3210)

<a id="args-2df0b25a70820f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cluster_layout_sfb_vmnk`，`(0, None, 0, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1418)

<a id="args-697008c2eee7ce"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1404)

<a id="args-58b12ea48b528c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`self.cta_tile_shape_mnk`，`(None, 0, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1377 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1377)

<a id="args-6cf126f4bfdd1f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`self.cta_tile_shape_mnk`，`(None, 0, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1353)

<a id="args-af1b9c778be27c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`self.cta_tile_shape_mnk_sfa`，`(None, 0, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1364)

<a id="args-389a301cdff1b1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`self.mma_tiler`，`(0, None, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1358)

<a id="args-c677d4bdb4025a"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`self.mma_tiler_c`，`(None, None, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1383 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1383)

<a id="args-13d3554456d3fa"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`self.mma_tiler_sfb`，`(0, None, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1371)

<a id="args-0e21a9fa12bbae"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`sfa_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2101)

<a id="args-f6c4de4e5f33ab"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`sfb_smem_layout_staged`，`(None, None, None, 0)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2115)

<a id="args-f8fbbed83ece50"></a> `CPDeltaRuleFixupSm90.__call__`：`state_layout`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 2031 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2031)

<a id="args-ffd322a094494b"></a> `CPDeltaRuleFixupSm90.__call__`：`transfer_layout`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 2030 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2030)

<a id="args-ba9ba1bc699611"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`k_storage_layout_ds`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 1199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1199)

<a id="args-1d50f3071f2843"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`t_storage_layout`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 1219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1219)

<a id="args-2d00be1503098e"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`v_storage_layout_ds`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 1206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1206)

<a id="args-b23b2c0e5e2cfb"></a> `CPDeltaRulePrefillSm90.__call__`：`k_storage_layout_ds`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 3074 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3074)

<a id="args-1775e86c20d7fc"></a> `CPDeltaRulePrefillSm90.__call__`：`o_storage_layout`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 3085 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3085)

<a id="args-221421350dbb69"></a> `CPDeltaRulePrefillSm90.__call__`：`q_storage_layout`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 3055 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3055)

<a id="args-5d00556348a80f"></a> `CPDeltaRulePrefillSm90.__call__`：`t_storage_layout`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 3091 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3091)

<a id="args-f66d56d3b6b22b"></a> `CPDeltaRulePrefillSm90.__call__`：`v_storage_layout_ds`，`(None, None, 0)`。 [delta_rule_cp_sm90.py 第 3075 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3075)

<a id="args-235b27f9d34ba8"></a> `ChunkDeltaRuleFwdH._tma_partition_B`：`tile_shape`，`coord`。 [chunk_delta_h_sm100.py 第 1699 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1699)

<a id="args-05f7d427890bac"></a> `ChunkDeltaRuleFwdH.kernel`：`thr_r2t_state.partition_S(tCrState).shape`，`(None, None, None, None, 0)`。 [chunk_delta_h_sm100.py 第 1231 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1231)

<a id="args-ddba937987190c"></a> `ChunkDeltaRuleFwdH.kernel`：`thr_r2t_vnew.partition_S(tCrVnew).shape`，`(None, None, None, None, 0)`。 [chunk_delta_h_sm100.py 第 1264 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1264)

<a id="args-bd90187893326a"></a> `ChunkDeltaRulePreScanFused._tma_partition_B`：`tile_shape`，`coord`。 [pre_scan.py 第 158 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L158)

<a id="args-6b1a303a7f17c5"></a> `ChunkDeltaRulePreScanFused.kernel`：`thr_r2t_state.partition_S(tCrState).shape`，`(None, None, None, None, 0)`。 [pre_scan.py 第 823 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L823)

<a id="args-503b75791b9448"></a> `ChunkDeltaRulePreScanFused.kernel`：`thr_r2t_vnew.partition_S(tCrVnew).shape`，`(None, None, None, None, 0)`。 [pre_scan.py 第 833 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L833)

<a id="args-e8f095a4717731"></a> `ChunkGlaFwdO._tma_partition_B`：`tile_shape`，`coord`。 [fwd_o_sm100.py 第 1342 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1342)

<a id="args-22426d3ee46ca8"></a> `ChunkGlaFwdO.kernel`：`tRS_cM_am_full`，`(None, None, None, None, 0)`。 [fwd_o_sm100.py 第 1200 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1200)

<a id="args-45c391d6ebb7e2"></a> `ChunkGlaFwdO.kernel`：`thr_r2t_am.partition_S(tCrAM_tmem).shape`，`(None, None, None, None, 0)`。 [fwd_o_sm100.py 第 1193 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1193)

<a id="args-abd24f066e3d19"></a> `ChunkGlaFwdO.kernel`：`thr_r2t_qg.partition_S(tCrQG_tmem).shape`，`(None, None, None, None, 0)`。 [fwd_o_sm100.py 第 1176 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1176)

<a id="args-9ed17e77c83461"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_A`：`tile_shape`，`coord`。 [chunk_wy_dqkg_sm100.py 第 2812 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2812)

<a id="args-a27b0885299b0a"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_B`：`tile_shape`，`coord`。 [chunk_wy_dqkg_sm100.py 第 2838 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2838)

<a id="args-4f520220a923ec"></a> `DenseGemmKernel.__call__`：`self.a_smem_layout_staged`，`(None, None, None, 0)`。 [dense_gemm.py 第 383 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L383)

<a id="args-903835da35f7c2"></a> `DenseGemmKernel.__call__`：`self.b_smem_layout_staged`，`(None, None, None, 0)`。 [dense_gemm.py 第 400 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L400)

<a id="args-a85596868e047c"></a> `DenseGemmKernel.__call__`：`self.c_smem_layout_staged`，`(None, None, 0)`。 [dense_gemm.py 第 421 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L421)

<a id="args-9914501279d60f"></a> `DenseGemmKernel._compute_grid`：`tile_shape_mnk`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2306 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2306)

<a id="args-4c2ebe86895827"></a> `DenseGemmKernel._compute_stages`：`tile_shape_mnk`，`(0, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2189)

<a id="args-3f645be040a5f8"></a> `DenseGemmKernel._compute_stages`：`tile_shape_mnk`，`(None, 0, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2188)

<a id="args-110a16846600dd"></a> `DenseGemmKernel._make_smem_layouts`：`tile_shape_mnk`，`(0, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2245)

<a id="args-352b81d17460f0"></a> `DenseGemmKernel._make_smem_layouts`：`tile_shape_mnk`，`(None, 0, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2225)

<a id="args-68aab5800d40cc"></a> `DenseGemmKernel._make_tma_atoms_and_tensors`：`smem_layout_staged`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2349 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2349)

<a id="args-a302dab10ebc19"></a> `DenseGemmKernel._make_tma_store_atoms_and_tensors`：`epi_smem_layout_staged`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2327)

<a id="args-b278f5d86415e9"></a> `DenseGemmKernel.kernel`：`a_smem_layout_staged`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 870 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L870)

<a id="args-0634fabdc0d24d"></a> `DenseGemmKernel.kernel`：`b_smem_layout_staged`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 871 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L871)

<a id="args-21bb0bc1c3b2e5"></a> `DenseGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [dense_gemm.py 第 652 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L652)

<a id="args-8b789df38a7e75"></a> `DenseGemmKernel.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [dense_gemm.py 第 665 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L665)

[返回cute.slice_ 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
