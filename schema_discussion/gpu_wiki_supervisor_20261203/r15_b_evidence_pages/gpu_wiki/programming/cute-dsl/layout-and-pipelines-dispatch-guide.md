# CuTe DSL 的视图、stage 与分发 · 专题分册

按所选目标和手头的问题进入分册。每个分册列出实际模板、操作数、测法或测试输入；可用页内搜索找完整函数、特化或事件名。

[BLACKWELL 源码中的配置、输入和验收](#category-2797aa103) · [HOPPER 源码中的配置、输入和验收](#category-c81fd6164) · [PORTABLE 源码中的配置、输入和验收](#category-ad8ee0625) · [SM100 源码中的配置、输入和验收](#category-d9935fe34) · [SM120 源码中的配置、输入和验收](#category-261ba1053) · [SM80 源码中的配置、输入和验收](#category-4df04178c) · [SM90 源码中的配置、输入和验收](#category-907c823e8) · [HOPPER 调用与架构选择](#category-6dde68c7a) · [PORTABLE 调用与架构选择](#category-827dc408d) · [SM100 调用与架构选择](#category-97edc64ec)

<a id="category-2797aa103"></a>

## BLACKWELL 源码中的配置、输入和验收

- [BLACKWELL configuration 条件（1）](blackwell-configuration-source-conditions-1.md)　`moe_w4a16_kernel … BlockScaledContiguousGatherGroupedGemmKernel.kernel`

- [BLACKWELL configuration 条件（2）](blackwell-configuration-source-conditions-2.md)　`BlockScaledContiguousGatherGroupedGemmKernel.kernel … MoEMicroKernel.kernel`

- [BLACKWELL configuration 条件（3）](blackwell-configuration-source-conditions-3.md)　`MoEMicroKernel.kernel … PersistentDenseGemmKernel.__init__`

- [BLACKWELL configuration 条件（4）](blackwell-configuration-source-conditions-4.md)　`PersistentDenseGemmKernel.__init__ … _compact_static_get_work_tile`

- [BLACKWELL configuration 条件（5）](blackwell-configuration-source-conditions-5.md)　`_compact_static_get_work_tile … quantize_grouped_nvfp4_torch`

- [BLACKWELL validation 条件（1）](blackwell-validation-source-conditions-1.md)　`BlackwellDenseGemmBf16Fp4Kernel.__call__ … gemm_ptx_partial`

- [BLACKWELL validation 条件（2）](blackwell-validation-source-conditions-2.md)　`gemm_ptx_partial … swizzle_block_scale`

<a id="category-c81fd6164"></a>

## HOPPER 源码中的配置、输入和验收

- [HOPPER validation 条件](hopper-validation-source-conditions.md)　`test_l0_cluster_shapes … test_l1_tile_shapes_fp16`

<a id="category-ad8ee0625"></a>

## PORTABLE 源码中的配置、输入和验收

- [PORTABLE configuration 条件（1）](portable-configuration-source-conditions-1.md)　`gqa_decode … AddRMSNormFP4QuantKernel.kernel`

- [PORTABLE configuration 条件（2）](portable-configuration-source-conditions-2.md)　`AddRMSNormFP4QuantKernel.kernel … BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`

- [PORTABLE configuration 条件（3）](portable-configuration-source-conditions-3.md)　`BlackwellMultiHeadLatentAttentionForwardFP8.__call__ … CrossEntropy._set_cluster_n`

- [PORTABLE configuration 条件（4）](portable-configuration-source-conditions-4.md)　`CrossEntropy.kernel … FlashAttentionForwardCombine.__call__`

- [PORTABLE configuration 条件（5）](portable-configuration-source-conditions-5.md)　`FlashAttentionForwardCombine._setup_attributes … GroupedQueryAttentionDecodePaged.decode`

- [PORTABLE configuration 条件（6）](portable-configuration-source-conditions-6.md)　`GroupedQueryAttentionDecodePaged.decode … RMSNormFP4QuantKernel._estimate_smem_bytes`

- [PORTABLE configuration 条件（7）](portable-configuration-source-conditions-7.md)　`RMSNormFP4QuantKernel._estimate_smem_bytes … SingleTileVarlenScheduler._varlen_coord_map`

- [PORTABLE configuration 条件（8）](portable-configuration-source-conditions-8.md)　`SingleTileVarlenScheduler.advance_to_next_work … TestAutoAllocation.test_auto_allocation_2d_nvfp4`

- [PORTABLE configuration 条件（9）](portable-configuration-source-conditions-9.md)　`TestAutoAllocation.test_auto_allocation_3d_nvfp4 … VarlenMTileScheduler.Params.create`

- [PORTABLE configuration 条件（10）](portable-configuration-source-conditions-10.md)　`VarlenMTileScheduler._delinearize_work_idx … _flash_attn_bwd`

- [PORTABLE configuration 条件（11）](portable-configuration-source-conditions-11.md)　`_flash_attn_bwd … _flash_attn_fwd_combine`

- [PORTABLE configuration 条件（12）](portable-configuration-source-conditions-12.md)　`_for_blackwell_bwd … _run_mask_test`

- [PORTABLE configuration 条件（13）](portable-configuration-source-conditions-13.md)　`_run_varlen_global_mask_test … compute_sm100_fmha_grid_clc`

- [PORTABLE configuration 条件（14）](portable-configuration-source-conditions-14.md)　`concat_to_interleave … gemm_dact`

- [PORTABLE configuration 条件（15）](portable-configuration-source-conditions-15.md)　`gemm_dact … make_aux_tensors_for_bwd`

- [PORTABLE configuration 条件（16）](portable-configuration-source-conditions-16.md)　`make_mla_fp8_topology … score_mod_block_diagonal`

- [PORTABLE configuration 条件（17）](portable-configuration-source-conditions-17.md)　`score_mod_block_diagonal … test_cute_dsl_mla_decode_via_api`

- [PORTABLE configuration 条件（18）](portable-configuration-source-conditions-18.md)　`test_cute_dsl_vs_trtllm_gen … unswizzle_sf`

- [PORTABLE configuration 条件（19）](portable-configuration-source-conditions-19.md)　`unswizzle_sf … warp_reduce`

- [PORTABLE validation 条件（1）](portable-validation-source-conditions-1.md)　`test_clc_fuzz … BatchPrefillCuteDSLWrapper._validate_run_inputs`

- [PORTABLE validation 条件（2）](portable-validation-source-conditions-2.md)　`BatchPrefillCuteDSLWrapper._validate_run_inputs … FlashAttentionBackwardPostprocess.__call__`

- [PORTABLE validation 条件（3）](portable-validation-source-conditions-3.md)　`FlashAttentionBackwardPostprocess.__init__ … FlashAttentionBackwardSm80.can_implement`

- [PORTABLE validation 条件（4）](portable-validation-source-conditions-4.md)　`FlashAttentionBackwardSm80.can_implement … GemmGatedMixin.epi_to_underlying_arguments`

- [PORTABLE validation 条件（5）](portable-validation-source-conditions-5.md)　`GemmGatedMixin.epi_to_underlying_arguments … PackGQA.load_Q`

- [PORTABLE validation 条件（6）](portable-validation-source-conditions-6.md)　`PackGQA.load_Q … TensorSpec.smem_layout`

- [PORTABLE validation 条件（7）](portable-validation-source-conditions-7.md)　`TensorSpec.tmem_layout … TestCLCVarlen.test_varlen_causal`

- [PORTABLE validation 条件（8）](portable-validation-source-conditions-8.md)　`TestCLCVarlen.test_varlen_gqa … TestHashCallable.test_fast_path_on_wrapped_skips_expensive_hashi`

- [PORTABLE validation 条件（9）](portable-validation-source-conditions-9.md)　`TestHashCallable.test_fast_path_on_wrapped_skips_expensive_hashi … TestResidualInPlaceUpdate.test_residual_inplace_update_2d`

- [PORTABLE validation 条件（10）](portable-validation-source-conditions-10.md)　`TestResidualInPlaceUpdate.test_residual_inplace_update_3d … _check_and_expand_block`

- [PORTABLE validation 条件（11）](portable-validation-source-conditions-11.md)　`_check_and_expand_block … _flash_attn_bwd`

- [PORTABLE validation 条件（12）](portable-validation-source-conditions-12.md)　`_flash_attn_bwd … _flash_attn_fwd`

- [PORTABLE validation 条件（13）](portable-validation-source-conditions-13.md)　`_flash_attn_fwd … _flash_attn_fwd_combine`

- [PORTABLE validation 条件（14）](portable-validation-source-conditions-14.md)　`_flash_attn_fwd_combine … _run_mask_test`

- [PORTABLE validation 条件（15）](portable-validation-source-conditions-15.md)　`_run_mask_test … apply_rotary`

- [PORTABLE validation 条件（16）](portable-validation-source-conditions-16.md)　`apply_rotary_emb_qkv_ … create_blockscaled_varlen_k_operands`

- [PORTABLE validation 条件（17）](portable-validation-source-conditions-17.md)　`create_blockscaled_varlen_k_operands … gemm_act`

- [PORTABLE validation 条件（18）](portable-validation-source-conditions-18.md)　`gemm_act … infer_block_sparse_expected_shapes`

- [PORTABLE validation 条件（19）](portable-validation-source-conditions-19.md)　`infer_block_sparse_expected_shapes … permute_Cregs_b32_for_stsm`

- [PORTABLE validation 条件（20）](portable-validation-source-conditions-20.md)　`permute_Cregs_b32_for_stsm … test_block_sparse_splitkv_oversplit_sparse_blocks`

- [PORTABLE validation 条件（21）](portable-validation-source-conditions-21.md)　`test_block_sparse_splitkv_oversplit_sparse_blocks … test_cute_dsl_mla_decode_soft_capping_small_cap`

- [PORTABLE validation 条件（22）](portable-validation-source-conditions-22.md)　`test_cute_dsl_mla_decode_variable_seq_len … test_cute_vs_flex_attention_backward_pack_gqa`

- [PORTABLE validation 条件（23）](portable-validation-source-conditions-23.md)　`test_cute_vs_flex_attention_backward_pack_gqa … test_fast_sampling`

- [PORTABLE validation 条件（24）](portable-validation-source-conditions-24.md)　`test_fast_sampling … test_flash_attn_kvcache`

- [PORTABLE validation 条件（25）](portable-validation-source-conditions-25.md)　`test_flash_attn_kvcache … test_flash_attn_mla_absorbed_varlen`

- [PORTABLE validation 条件（26）](portable-validation-source-conditions-26.md)　`test_flash_attn_mla_paged … test_flash_attn_paged_hd256_sm100_tma_gqa`

- [PORTABLE validation 条件（27）](portable-validation-source-conditions-27.md)　`test_flash_attn_paged_hd256_sm100_tma_gqa … test_flash_attn_varlen_output`

- [PORTABLE validation 条件（28）](portable-validation-source-conditions-28.md)　`test_flash_attn_varlen_output … test_parameterized_masks`

- [PORTABLE validation 条件（29）](portable-validation-source-conditions-29.md)　`test_patch_is_idempotent … test_sm100_block_sparse_coarse_blocks_mismatch`

- [PORTABLE validation 条件（30）](portable-validation-source-conditions-30.md)　`test_sm100_block_sparse_coarse_blocks_mismatch … test_varlen_score_mod_kvcache`

- [PORTABLE validation 条件（31）](portable-validation-source-conditions-31.md)　`test_varlen_score_mod_kvcache … vec_op`

<a id="category-d9935fe34"></a>

## SM100 源码中的配置、输入和验收

- [SM100 configuration 条件（1）](sm100-configuration-source-conditions-1.md)　`sm100_hd256_2cta_fmha_backward_dkdvkernel … BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`

- [SM100 configuration 条件（2）](sm100-configuration-source-conditions-2.md)　`BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel … FlashAttentionBackwardSm100._setup_smem_layout`

- [SM100 configuration 条件（3）](sm100-configuration-source-conditions-3.md)　`FlashAttentionBackwardSm100._setup_smem_layout … FlashAttentionForwardSm100.__call__`

- [SM100 configuration 条件（4）](sm100-configuration-source-conditions-4.md)　`FlashAttentionForwardSm100.__call__ … FlashAttentionForwardSm100.correction_loop`

- [SM100 configuration 条件（5）](sm100-configuration-source-conditions-5.md)　`FlashAttentionForwardSm100.correction_loop … FlashAttentionForwardSm100.softmax_step`

- [SM100 configuration 条件（6）](sm100-configuration-source-conditions-6.md)　`FlashAttentionForwardSm100.softmax_step … FlashAttentionForwardSm100Simple.load`

- [SM100 configuration 条件（7）](sm100-configuration-source-conditions-7.md)　`FlashAttentionForwardSm100Simple.load … FlashAttentionMLAForwardSm100.load_cpasync`

- [SM100 configuration 条件（8）](sm100-configuration-source-conditions-8.md)　`FlashAttentionMLAForwardSm100.load_cpasync … GemmSm100.__call__`

- [SM100 configuration 条件（9）](sm100-configuration-source-conditions-9.md)　`GemmSm100.__call__ … dQdQvGemmKernel.__init__`

- [SM100 configuration 条件（10）](sm100-configuration-source-conditions-10.md)　`dQdQvGemmKernel.__init__ … test_prefetch_dist_configurations`

- [SM100 validation 条件（1）](sm100-validation-source-conditions-1.md)　`BlackwellFusedMultiHeadAttentionBackward.__call__ … FlashAttentionBackwardSm100.__init__`

- [SM100 validation 条件（2）](sm100-validation-source-conditions-2.md)　`FlashAttentionBackwardSm100.__init__ … FlashAttentionForwardSm100.correction_epilogue`

- [SM100 validation 条件（3）](sm100-validation-source-conditions-3.md)　`FlashAttentionForwardSm100.correction_epilogue … GemmSm100.kernel`

- [SM100 validation 条件（4）](sm100-validation-source-conditions-4.md)　`GemmSm100.mma … test_dense_blockscaled_gemm_prefetch`

- [SM100 validation 条件（5）](sm100-validation-source-conditions-5.md)　`test_dense_blockscaled_gemm_prefetch … test_fp16_gemm_2`

- [SM100 validation 条件（6）](sm100-validation-source-conditions-6.md)　`test_fp16_gemm_2 … test_prefetch_dist_configurations`

<a id="category-261ba1053"></a>

## SM120 源码中的配置、输入和验收

- [SM120 configuration 条件](sm120-configuration-source-conditions.md)　`GemmSm120.__init__ … moe_gemm_mxfp8_nt_groupwise`

- [SM120 validation 条件](sm120-validation-source-conditions.md)　`FlashAttentionBackwardSm120.can_implement … test_moe_gemm_mxfp8_nt_groupwise_rejects_bad_scale_shape`

<a id="category-4df04178c"></a>

## SM80 源码中的配置、输入和验收

- [SM80 configuration 条件](sm80-configuration-source-conditions.md)　`FFPAAttnBwdDKDVSm80SplitDGeneric.__init__ … test_sm80_cutedsl_varlen_forward_matches_sdpa`

- [SM80 validation 条件](sm80-validation-source-conditions.md)　`FFPAAttnBwdDKDVSm80SplitDGeneric._check_type … test_sm80_cutedsl_forward_matches_sdpa`

<a id="category-907c823e8"></a>

## SM90 源码中的配置、输入和验收

- [SM90 configuration 条件（1）](sm90-configuration-source-conditions-1.md)　`sm90_config_search … FFPAAttnBwdDQSm90SplitDD384.mma_wg1`

- [SM90 configuration 条件（2）](sm90-configuration-source-conditions-2.md)　`FFPAAttnBwdDQSm90SplitDD384.mma_wg2 … FlashAttentionForwardSm90.__call__`

- [SM90 configuration 条件（3）](sm90-configuration-source-conditions-3.md)　`FlashAttentionForwardSm90.__call__ … _ffpa_attn_forward_sm90`

- [SM90 validation 条件（1）](sm90-validation-source-conditions-1.md)　`FFPAAttnBwdDKDVSm90SplitD.__init__ … GemmSm90.__init__`

- [SM90 validation 条件（2）](sm90-validation-source-conditions-2.md)　`GemmSm90.__init__ … partition_fragment_ABC`

<a id="category-6dde68c7a"></a>

## HOPPER 调用与架构选择

- [HOPPER contracts 源码用法](hopper-contracts-source-usage.md)　`test/examples/CuTeDSL/`

<a id="category-827dc408d"></a>

## PORTABLE 调用与架构选择

- [PORTABLE contracts 源码用法](portable-contracts-source-usage.md)　`CuteDslMoEInputsHelper.generate_token_selected_experts … NamedBarrierBwdSm100.TmemPtr`

<a id="category-97edc64ec"></a>

## SM100 调用与架构选择

- [SM100 contracts 源码用法](sm100-contracts-source-usage.md)　`test/examples/CuTeDSL/`

[返回CuTe DSL 的视图、stage 与分发 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)
