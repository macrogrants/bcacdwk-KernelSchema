# cute.copy · 调用时的参数与作用域（2）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-810ce3ec4f3966"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`smem_tiled_copy`，`rP_copy_view`，`sP_copy_view`。 [mla_decode_fp16.py 第 2849 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2849)

<a id="args-87e899ff7b7e05"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tmem_red_tiled_copy`，`tTR_tAcc_red`，`(tTR_rAcc_red, tTR_rMax)`。 [mla_decode_fp16.py 第 2736 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2736)

<a id="args-9e2a2df7bc3922"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tmem_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_decode_fp16.py 第 2697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2697)

<a id="args-7d67d03fb00cc6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：`tmem_load_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_decode_fp8.py 第 3600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3600)

<a id="args-23c5b4b6cf2dc6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`corr_tmem_store_tiled_copy`，`rCor`，`tCor_for_copy[None, None, None, p_cor_producer_state.index]`。 [mla_decode_fp8.py 第 2758 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2758)

<a id="args-b744aaa1573ad5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`corr_tmem_load_tiled_copy`，`tCor_for_copy[None, None, None, p_cor_consumer_state.index]`，`rCor`。 [mla_decode_fp8.py 第 3480 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3480)

<a id="args-6966a180f25302"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`init_tiled_copy`，`init_rCor`，`init_tCor_part[None, None, None, p_cor_producer_state.index]`。 [mla_decode_fp8.py 第 2828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2828)

<a id="args-637e43c904bdf2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`load_tiled_copy`，`tCor_part[None, None, None, other_stage]`，`rCor`。 [mla_decode_fp8.py 第 2885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2885)

<a id="args-f388fcbe0a2922"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk_one_k_tile`：`qk_params.tma_atom_c_latent`，`qk_params.tCLgCL[None, i, k_idx[k]]`，`qk_params.tKCsKC[None, k, 0, (i, load_k_producer_state.index)]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp8.py 第 2085 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2085)

<a id="args-6eb5bb5fdb3fb0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk_one_k_tile`：`qk_params.tma_atom_c_rope`，`qk_params.tKRgKR[None, i, k_idx[k]]`，`qk_params.tKCsKC_rope[None, k, 0, load_k_producer_state.index]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp8.py 第 2095 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2095)

<a id="args-61c8facec3839c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk_one_k_tile`：`qk_params.tma_atom_q_latent`，`qk_params.tQLgQL[None, 0, i]`，`qk_params.tQsQ[None, (i, 0)]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp8.py 第 2062 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2062)

<a id="args-439bc3638e3371"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk_one_k_tile`：`qk_params.tma_atom_q_rope`，`qk_params.tQRgQR[None, 0, i]`，`qk_params.tQsQ_rope[None, i]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp8.py 第 2070 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2070)

<a id="args-43ee2d6643d6ef"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v_one_k_tile`：`v_params.tma_atom_c_latent_transpose`，`v_params.tCLTgCLT[None, j, 0, k_idx_i]`，`v_params.tVCsVC[None, 0, k, ((j, i), load_v_producer_state.index)]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp8.py 第 2146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2146)

<a id="args-1f45bdcccd7972"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v_one_k_tile`：`v_params.tma_atom_c_latent_transpose`，`v_params.tCLTgCLT[None, j, i, k_idx[0]]`，`v_params.tVCsVC[None, 0, 0, ((j, i), load_v_producer_state.index)]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp8.py 第 2155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2155)

<a id="args-091829a2279b31"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`：`tmem_load_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_decode_fp8.py 第 3534 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3534)

<a id="args-cc4b8d84509b9e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`：`tmem_store_tiled_copy`，`tTR_rAcc`，`tTR_tAcc`。 [mla_decode_fp8.py 第 3542 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3542)

<a id="args-1f270888950676"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`smem_tiled_copy`，`rP_copy_view`，`sP_copy_view`。 [mla_decode_fp8.py 第 3252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3252)

<a id="args-952716fb4f6be3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tmem_red_tiled_copy`，`tTR_tAcc_red`，`(tTR_rAcc_red, tTR_rMax)`。 [mla_decode_fp8.py 第 3087 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3087)

<a id="args-644efd1d47767a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tmem_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_decode_fp8.py 第 3045 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3045)

<a id="args-9655da3cbc21fc"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`：`tiled_copy`，`rCor`，`tCor_for_copy[None, None, None, saved_stage_idx]`。 [mla_decode_fp8.py 第 2930 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2930)

<a id="args-f6c673f85d7374"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, None, c_buffer]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2852 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2852)

<a id="args-d7c8c200705b08"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tiled_copy_s2t_sfa`，`tCsSFA_compact_s2t_staged`，`tCtSFA_compact_s2t`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2288 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2288)

<a id="args-e4bb40d7081a5c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tiled_copy_s2t_sfb`，`tCsSFB_compact_s2t_staged`，`tCtSFB_compact_s2t`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2293)

<a id="args-82805763ee3b58"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc_up`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2604 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2604)

<a id="args-b3dba0e53d07ef"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tiled_copy_t2r`，`tTR_tAcc_mn_gate`，`tTR_rAcc_gate`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2601 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2601)

<a id="args-f98a27b2ab477b"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tiled_copy_t2r`，`tTR_tAcc_mn_up`，`tTR_rAcc_up`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2600)

<a id="args-66af925f02b839"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tma_atom_b`，`tBgB_k`，`tBsB_pipe`，`tma_bar_ptr=tma_bar`，`mcast_mask=b_full_mcast_mask`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2030 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2030)

<a id="args-77e956654cb44d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tma_atom_c`，`bSG_sC[None, c_buffer]`，`bSG_gC[None, real_subtile_idx]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2867 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2867)

<a id="args-0caf7b7407e4fa"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tma_atom_sfb`，`tBgSFB_k`，`tBsSFB_pipe`，`tma_bar_ptr=tma_bar`，`mcast_mask=sfb_full_mcast_mask`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2039)

<a id="args-c7f4d9f139724c"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：`tma_atom`，`tTgT`，`tTsT`，`tma_bar_ptr=tensor_pipeline.producer_get_barrier(tensor_producer_state)`。 [delta_rule_cp_sm90.py 第 1847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1847)

<a id="args-61e4c439e57519"></a> `CPDeltaRuleFixupSm90.store_fixed_state`：`tiled_store_C`，`tSMrState_store`，`tSMgFixedState_stage`。 [delta_rule_cp_sm90.py 第 1870 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1870)

<a id="args-e647463f82da2a"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：`tma_atom`，`tTgT`，`tTsT`，`tma_bar_ptr=tensor_pipeline.producer_get_barrier(tensor_producer_state)`。 [delta_rule_cp_sm90.py 第 715 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L715)

<a id="args-1eb28c87def6ce"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_smem`：`tiled_copy`，`tCrC_cvt_cv`，`tCsC_align`。 [delta_rule_cp_sm90.py 第 659 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L659)

<a id="args-eec4f87e992b50"></a> `CPDeltaRulePrefillSm90.cp_qk_and_t_epi`：`tiled_store`，`tKKrT`，`tKKsKK`。 [delta_rule_cp_sm90.py 第 2532 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2532)

<a id="args-ed9fa2594e2eb8"></a> `CPDeltaRulePrefillSm90.load_t_tma`：`tma_atom_t`，`tTgT`，`tTsT`，`tma_bar_ptr=t_pipeline.producer_get_barrier(t_producer_state)`。 [delta_rule_cp_sm90.py 第 2446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2446)

<a id="args-162c77867bb9ac"></a> `CPDeltaRuleTPrecomputeSm90.load_k_tile_tma`：`tma_atom_k`，`tKgK`，`tKsK`，`tma_bar_ptr=k_pipeline.producer_get_barrier(k_producer_state)`。 [delta_rule_cp_sm90.py 第 85 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L85)

<a id="args-b8de47d59fb4a2"></a> `CPDeltaRuleTPrecomputeSm90.store_ikk_to_smem`：`tiled_store`，`tKKrIKK`，`tKKsKK`。 [delta_rule_cp_sm90.py 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L142)

<a id="args-299994858668eb"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：`tiled_load`，`tTsT`，`tTrInv_cv`。 [delta_rule_cp_sm90.py 第 179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L179)

<a id="args-c3203cdb279d7a"></a> `ChunkDeltaRuleFwdH.kernel`：`atom=tma_atom_gk`，`src=bSG_gGK[None, 0, gk_t_idx]`，`dst=bSG_sGK[None, gk_h.index]`，`tma_bar_ptr=gk_h.barrier`。 [chunk_delta_h_sm100.py 第 1044 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1044)

<a id="args-176ab4a853512a"></a> `ChunkDeltaRuleFwdH.kernel`：`atom=tma_atom_h0`，`src=bSG_gH0[None, 0, v_tile_idx]`，`dst=bSG_sH0_ld[None, h0_h.index]`，`tma_bar_ptr=h0_h.barrier`。 [chunk_delta_h_sm100.py 第 1001 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1001)

<a id="args-c7080c7d2ecd3d"></a> `ChunkDeltaRuleFwdH.kernel`：`atom=tma_atom_kt`，`src=tKgK[None, 0, chunk_idx]`，`dst=tKsK[None, kt_h.index]`，`tma_bar_ptr=kt_h.barrier`。 [chunk_delta_h_sm100.py 第 1024 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1024)

<a id="args-b806b82ab7daa8"></a> `ChunkDeltaRuleFwdH.kernel`：`atom=tma_atom_u`，`src=bSG_gU[None, v_tile_idx, chunk_idx]`，`dst=bSG_sU[None, u_h.index]`，`tma_bar_ptr=u_h.barrier`。 [chunk_delta_h_sm100.py 第 1029 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1029)

<a id="args-5ac887d82d5fa0"></a> `ChunkDeltaRuleFwdH.kernel`：`atom=tma_atom_w`，`src=tWgW[None, chunk_idx, 0]`，`dst=tWsW[None, w_h.index]`，`tma_bar_ptr=w_h.barrier`。 [chunk_delta_h_sm100.py 第 1019 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1019)

<a id="args-b51ff3045a6e21"></a> `ChunkDeltaRuleFwdH.kernel`：`gmem_tiled_copy_vnew`，`tOrVnew[None, None, rest_bt]`，`tOgVnew[None, None, rest_bt]`。 [chunk_delta_h_sm100.py 第 1630 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1630)

<a id="args-2b97060a207769"></a> `ChunkDeltaRuleFwdH.kernel`：`tiled_r2s_h`，`tRS_rH`，`tRS_sH[None, None, None, h_handle.index]`。 [chunk_delta_h_sm100.py 第 1351 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1351)

<a id="args-83507475fce17a"></a> `ChunkDeltaRuleFwdH.kernel`：`tiled_r2s_vnew`，`tRS_rVnew_st`，`tRS_sVnew_store[None, None, None, vnew_st_h.index]`。 [chunk_delta_h_sm100.py 第 1405 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1405)

<a id="args-3f564409703985"></a> `ChunkDeltaRuleFwdH.kernel`：`tiled_r2t_state`，`tRT_rState`，`tRT_tState[None, None, None, None, 0]`。 [chunk_delta_h_sm100.py 第 1344 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1344)

<a id="args-c38b317d28d8ad"></a> `ChunkDeltaRuleFwdH.kernel`：`tiled_r2t_vnew`，`tRT_rVnew`，`tRT_tVnew[None, None, None, None, 0]`。 [chunk_delta_h_sm100.py 第 1397 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1397)

<a id="args-04fad40d3bd56c"></a> `ChunkDeltaRuleFwdH.kernel`：`tiled_t2r_kv`，`tTR_tKV[None, None, None, 0]`，`tTR_rUpdate`。 [chunk_delta_h_sm100.py 第 1440 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1440)

<a id="args-8d67caaa8fef60"></a> `ChunkDeltaRuleFwdH.kernel`：`tiled_t2r_wh`，`tTR_tWH[None, None, None, wh_h.index]`，`tTR_rWH`。 [chunk_delta_h_sm100.py 第 1371 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1371)

<a id="args-4be144cf75a67c"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_h_st`，`bSG_sH[None, h_handle.index]`，`bSG_gH[None, v_tile_idx, 0, chunk_idx]`。 [chunk_delta_h_sm100.py 第 1559 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1559)

<a id="args-886ffd16ec9e88"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_vnew_st_local`，`bSG_sVnew_st[None, vnew_handle.index]`，`bSG_gVnew_st[None, v_tile_idx, chunk_idx]`。 [chunk_delta_h_sm100.py 第 1572 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1572)

<a id="args-08d0b3e4402b2b"></a> `ChunkDeltaRuleMerge.kernel`：`tiled_copy`，`tAgH`，`tAsH`。 [merge.py 第 265 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L265)

<a id="args-28deb6140d8754"></a> `ChunkDeltaRuleMerge.kernel`：`tiled_copy`，`tAgHe`，`tAsHe`。 [merge.py 第 297 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L297)

<a id="args-dc5b31dd6da4c4"></a> `ChunkDeltaRuleMerge.kernel`：`tiled_copy`，`tAgM`，`tAsM`。 [merge.py 第 314 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L314)

<a id="args-be8cc570265ac2"></a> `ChunkDeltaRuleMerge.kernel`：`tiled_store`，`tSsH`，`tSgO`。 [merge.py 第 424 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L424)

<a id="args-26a772d6e32f57"></a> `ChunkDeltaRulePreScanFused.kernel`：`atom=tma_atom_gk`，`src=bSG_gGK[None, 0, gk_t_idx]`，`dst=bSG_sGK[None, gk_h.index]`，`tma_bar_ptr=gk_h.barrier`。 [pre_scan.py 第 729 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L729)

<a id="args-9cc52cdb23619b"></a> `ChunkDeltaRulePreScanFused.kernel`：`atom=tma_atom_kt`，`src=tKgK[None, 0, chunk_idx]`，`dst=tKsK[None, kt_h.index]`，`tma_bar_ptr=kt_h.barrier`。 [pre_scan.py 第 705 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L705)

<a id="args-83f81582488526"></a> `ChunkDeltaRulePreScanFused.kernel`：`atom=tma_atom_u`，`src=bSG_gU[None, tile_idx, chunk_idx]`，`dst=bSG_sU[None, u_h.index]`，`tma_bar_ptr=u_h.barrier`。 [pre_scan.py 第 715 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L715)

<a id="args-5bcdf4af463c2e"></a> `ChunkDeltaRulePreScanFused.kernel`：`atom=tma_atom_w`，`src=tWgW[None, chunk_idx, 0]`，`dst=tWsW[None, w_h.index]`，`tma_bar_ptr=w_h.barrier`。 [pre_scan.py 第 697 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L697)

<a id="args-ddfcce5b70fb4c"></a> `ChunkDeltaRulePreScanFused.kernel`：`tiled_r2t_state`，`tRT_rState`，`tRT_tState[None, None, None, None, 0]`。 [pre_scan.py 第 871 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L871)

<a id="args-9541d29ee43b4c"></a> `ChunkDeltaRulePreScanFused.kernel`：`tiled_r2t_vnew`，`tRT_rVnew`，`tRT_tVnew[None, None, None, None, 0]`。 [pre_scan.py 第 912 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L912)

<a id="args-ed508ffc53ab44"></a> `ChunkDeltaRulePreScanFused.kernel`：`tiled_t2r_kv`，`tTR_tKV[None, None, None, 0]`，`tTR_rUpdate`。 [pre_scan.py 第 934 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L934)

<a id="args-83080ff5899533"></a> `ChunkDeltaRulePreScanFused.kernel`：`tiled_t2r_wh`，`tTR_tWH[None, None, None, wh_h.index]`，`tTR_rWH`。 [pre_scan.py 第 889 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L889)

<a id="args-58e7fe773232df"></a> `ChunkGlaFwdO.kernel`：`atom=tma_atom_a`，`src=bSG_gA[None, epi_tile_t, 0]`，`dst=bSG_sA[None, a_h.index]`，`tma_bar_ptr=a_h.barrier`。 [fwd_o_sm100.py 第 964 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L964)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
