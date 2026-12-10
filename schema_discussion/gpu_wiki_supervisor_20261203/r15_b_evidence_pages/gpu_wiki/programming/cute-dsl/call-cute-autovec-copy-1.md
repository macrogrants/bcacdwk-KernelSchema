# cute.autovec_copy · 调用时的参数与作用域（1）

根据两侧视图可证明的连续性和对齐选择向量搬运。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a58d2ad4307b9b"></a> `AddRMSNormFP4QuantKernel.kernel`：`tRsR`，`tRrR`。 [add_rmsnorm_fp4quant.py 第 516 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L516)

<a id="args-e698accf958948"></a> `AddRMSNormFP4QuantKernel.kernel`：`tXsX`，`tXrX`。 [add_rmsnorm_fp4quant.py 第 515 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L515)

<a id="args-80f48fdb006c59"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`：`regs_copy`，`smem_copy_slice`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2417 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2417)

<a id="args-bc2b37dadfe914"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`：`regs_copy`，`smem_copy_slice`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2453 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2453)

<a id="args-90a68d1e32d871"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma64x64`：`regs_copy`，`smem_copy_slice`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2363 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2363)

<a id="args-761ea0baccdea3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tSMrdQ`，`tTMEM_LOADgdQ_i`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2287 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2287)

<a id="args-d097116007e62a"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：`tSMrO`，`tTMEM_LOADgO_i`。 [sm100_hd256_2cta_fmha_forward.py 第 1846 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1846)

<a id="args-751637cedff02e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：`tR2G_rO_src`，`tR2G_rO_dst`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.NO_ALLOCATE`。 [mla_decode_fp16.py 第 3198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3198)

<a id="args-8cc88b0926e5bb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：`tR2G_rO_src`，`tR2G_rO_dst`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.NO_ALLOCATE`。 [mla_decode_fp8.py 第 3624 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3624)

<a id="args-e26376ca625376"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCrSFC`，`tCgSFC`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2795 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2795)

<a id="args-3b8d192b69ee3f"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`tSMgInitialState`，`tSMrState_cv`。 [delta_rule_cp_sm90.py 第 1960 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1960)

<a id="args-bb81dc5449a10e"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`tSMsN[None, None, None, n_consumer_state.index]`，`tSMrState_cv`。 [delta_rule_cp_sm90.py 第 1945 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1945)

<a id="args-97b42a02d54dfd"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_gmem`：`tCrC_cv`，`tCgC`。 [delta_rule_cp_sm90.py 第 674 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L674)

<a id="args-e88d966469685b"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：`tTrT_store`，`tTgT`。 [delta_rule_cp_sm90.py 第 200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L200)

<a id="args-5c0ee1b5271b96"></a> `ChunkDeltaRuleFwdH.kernel`：`tOsVnew`，`tOrVnew`。 [chunk_delta_h_sm100.py 第 1596 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1596)

<a id="args-99cea0a77b21ad"></a> `ChunkGlaFwdO.kernel`：`tOrO[None, m1, None]`，`tOgO[None, m1, None]`。 [fwd_o_sm100.py 第 1031 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1031)

<a id="args-b550889e96eae0"></a> `ChunkGlaFwdO.kernel`：`tOsO`，`tOrO`。 [fwd_o_sm100.py 第 1006 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1006)

<a id="args-9caea38566fcd0"></a> `CollectiveInverse.compute_diagonal_inverse_NxN`：`mat[tid_in_group, None]`，`row`。 [collective_inverse_hmma.py 第 39 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L39)

<a id="args-a6113a92e59587"></a> `CollectiveInverse.compute_diagonal_inverse_NxN`：`row_out`，`mat[tid_in_group, None]`。 [collective_inverse_hmma.py 第 72 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L72)

<a id="args-49b521e0e6f3cf"></a> `CrossEntropy.kernel`：`tXsX`，`tXrX`。 [cross_entropy.py 第 180 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L180)

<a id="args-f9be9424248b1e"></a> `CrossEntropyBackward.kernel`：`tXsX`，`tXrX`。 [cross_entropy.py 第 523 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L523)

<a id="args-035859e841199b"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`tOsO`，`tOrO`。 [_fwd_generic_sm80.py 第 965 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L965)

<a id="args-5f1f975e02f18d"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`tOsO`，`tOrO`。 [_fwd_generic_sm80.py 第 1836 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1836)

<a id="args-23a90702cb40f4"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQsdQ`，`tdQrdQ`。 [flash_bwd_postprocess.py 第 575 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L575)

<a id="args-34581a0976da55"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQsdQaccum`，`tdQrdQaccum`。 [flash_bwd_postprocess.py 第 529 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L529)

<a id="args-81e68174811377"></a> `FlashAttentionBackwardSm100.compute_loop`：`tSrS_t2r`，`tSrS_pre`。 [flash_bwd_sm100.py 第 3074 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3074)

<a id="args-bf5d760125306c"></a> `FlashAttentionBackwardSm100.compute_loop`：`tSsLSE[None, 0, 0, 0, consumer_state_LSE.index]`，`tSrLSE_s2r`。 [flash_bwd_sm100.py 第 3049 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3049)

<a id="args-7b4d20267ec718"></a> `FlashAttentionBackwardSm100.compute_loop`：`tSsLSE_cur`，`tSrLSE_s2r`。 [flash_bwd_sm100.py 第 3112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3112)

<a id="args-e9042a876b29a9"></a> `FlashAttentionBackwardSm100.compute_loop`：`tSsdPsum_cur`，`tSrdPsum`。 [flash_bwd_sm100.py 第 3176 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3176)

<a id="args-aadb5e88bbe86e"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPrdS_cvt`，`tRS_sdS[None, stage]`。 [flash_bwd_sm100.py 第 3242 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3242)

<a id="args-d0d1484a8f2d50"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPrdS_cvt`，`tdPrdS_xchg`。 [flash_bwd_sm100.py 第 3240 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3240)

<a id="args-e22f08b0f148b2"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPrdS_xchg`，`tRS_sdS_xchg[None, 0]`。 [flash_bwd_sm100.py 第 3262 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3262)

<a id="args-f4b4321d9ede8e"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`smem_copy_params.tSsLSEMma[None, smem_pipe_read_q if cutlass.const_expr(self.num_stages_Q > 1) else 0]`，`tLSErLSE`。 [flash_bwd.py 第 908 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L908)

<a id="args-2300fa45357f08"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`smem_copy_params.tSsdPsumMma[None, smem_pipe_read_do if cutlass.const_expr(self.num_stages_dO > 1) else 0]`，`tLSErdPsum`。 [flash_bwd.py 第 951 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L951)

<a id="args-a6c2f38900578b"></a> `FlashAttentionBackwardSm80.epilogue`：`tdKsdK`，`tdKrdK`。 [flash_bwd.py 第 1117 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1117)

<a id="args-04bca00d968d84"></a> `FlashAttentionBackwardSm80.epilogue`：`tdVsdV`，`tdVrdV`。 [flash_bwd.py 第 1118 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1118)

<a id="args-8601f4ca613743"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`tdKrdKaccum_flat`，`tdKsdKaccum`。 [flash_bwd_sm90.py 第 1737 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1737)

<a id="args-19822707bef173"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`tdVrdVaccum_flat`，`tdVsdVaccum`。 [flash_bwd_sm90.py 第 1756 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1756)

<a id="args-38b6b4437195ce"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`acc_S`，`acc_S_pre`。 [flash_bwd_sm90.py 第 1507 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1507)

<a id="args-6cc99af5a74075"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`tdQrdQaccum_flat`，`tdQsdQaccum`。 [flash_bwd_sm90.py 第 1595 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1595)

<a id="args-9e721e7da753db"></a> `FlashAttentionForwardBase.epilogue`：`tOsO`，`tOrO`。 [flash_fwd.py 第 427 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L427)

<a id="args-eaf03f3edb3fea"></a> `FlashAttentionForwardCombine.kernel`：`tOsO_partial[None, None, None, stage_compute]`，`tOrO_partial`。 [flash_fwd_combine.py 第 630 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L630)

<a id="args-1011d5f13a52c1"></a> `FlashAttentionForwardSm100._store_O_to_gmem`：`tOsO`，`tOrO`。 [flash_fwd_sm100.py 第 3017 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3017)

<a id="args-d9d08b73cd78d2"></a> `FlashAttentionForwardSm100Simple._store_O_to_gmem`：`tOsO`，`tOrO`。 [flash_fwd_sm100_trace.py 第 2335 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2335)

<a id="args-6b3c753a70ada8"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tPsScaleP_cur`，`tPrScaleP_cur_f32`。 [flash_bwd_mla_sm100.py 第 1876 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1876)

<a id="args-40c7ee1742366c"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tdPsdPsum_cur`，`tdPrdPsum_cur_f32`。 [flash_bwd_mla_sm100.py 第 1852 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1852)

<a id="args-aeae58fefc3065"></a> `FusedAddRMSNormKernel.kernel`：`tRsR`，`tRrR`。 [fused_add_rmsnorm.py 第 371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L371)

<a id="args-617f2c6cff5049"></a> `FusedAddRMSNormKernel.kernel`：`tXsX`，`tXrX`。 [fused_add_rmsnorm.py 第 370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L370)

<a id="args-c64fbba3eaf4c8"></a> `FusedAddRMSNormQuantKernel.kernel`：`tRsR`，`tRrR`。 [fused_add_rmsnorm.py 第 693 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L693)

<a id="args-fd9365ee62382f"></a> `FusedAddRMSNormQuantKernel.kernel`：`tXsX`，`tXrX`。 [fused_add_rmsnorm.py 第 692 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L692)

<a id="args-130c1c05245f95"></a> `GatedDeltaNetChunkedKernel._invert_diagonal_NxN`：`mat_NxN[tidx_in_group, None]`，`row_f16`。 [gated_delta_net_chunked.py 第 2621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2621)

<a id="args-37c904d0f58ba3"></a> `GatedDeltaNetChunkedKernel._invert_diagonal_NxN`：`row_f16`，`mat_NxN[tidx_in_group, None]`。 [gated_delta_net_chunked.py 第 2638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2638)

<a id="args-930067956bc2ef"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`tGR_tCgState[None, 0, sub]`，`tGR_tCrState[None, 0, sub]`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.NO_ALLOCATE`。 [gated_delta_net_chunked.py 第 2987 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2987)

<a id="args-7417dbaf813a6d"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`tRG_rState`，`tRG_tCgState`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.NO_ALLOCATE`。 [gated_delta_net_chunked.py 第 3104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3104)

<a id="args-581d84d7bfa109"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`tRG_rState[None, 0, sub]`，`tSgCheckpoints[None, 0, sub]`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.NO_ALLOCATE`。 [gated_delta_net_chunked.py 第 3093 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3093)

<a id="args-cdb2c7d2125334"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tRG_rState[None, 0, sub]`，`tSgCheckpoints[None, 0, sub]`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.NO_ALLOCATE`。 [gated_delta_net_chunked.py 第 3374 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3374)

<a id="args-6685343308efb6"></a> `GemmBase.epi_load_acc_subtile`：`tRS_rAcc[None, None, None, epi_coord]`，`tRS_rD`。 [gemm_base.py 第 360 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L360)

<a id="args-ac2cfec5537825"></a> `HadamardTransform.kernel`：`tXsX`，`tXrX`。 [hadamard.py 第 743 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L743)

<a id="args-bd0c1398c4e827"></a> `LinearAttentionChunkwiseDecay.kernel`：`g_vec`，`s_vec`。 [lightning_attn_sm100.py 第 1744 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1744)

<a id="args-c1b89a774e10f0"></a> `LinearAttentionChunkwiseDecay.kernel`：`out_flat`，`s_row`。 [lightning_attn_sm100.py 第 1953 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1953)

<a id="args-23189d878641c5"></a> `LinearAttentionChunkwiseDecay.kernel`：`s_row`，`init_flat`。 [lightning_attn_sm100.py 第 1755 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1755)

<a id="args-38fc7f60434726"></a> `LinearAttentionChunkwiseDecay.kernel`：`s_vec`，`g_vec`。 [lightning_attn_sm100.py 第 1966 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1966)

<a id="args-9c45645d7a7c30"></a> `LinearAttentionChunkwiseDecay.kernel`：`tOsO`，`tOrO`。 [lightning_attn_sm100.py 第 2082 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2082)

<a id="args-66dd360a1377ee"></a> `MLACorrectionRole._epilogue_one_iter`：`tR2G_rO_src`，`tR2G_rO_dst`，`l1c_evict_priority=cute.nvgpu.CacheEvictionPriority.NO_ALLOCATE`。 [mla_correction.py 第 384 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L384)

<a id="args-032138c82e6b78"></a> `QKRMSNormKernel.kernel`：`tXsX`，`tXrX`。 [rmsnorm.py 第 639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L639)

[返回cute.autovec_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
