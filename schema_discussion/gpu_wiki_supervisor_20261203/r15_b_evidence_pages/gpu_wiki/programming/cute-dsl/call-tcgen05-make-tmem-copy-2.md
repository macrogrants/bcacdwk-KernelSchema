# tcgen05.make_tmem_copy · 调用时的参数与作用域（2）

构造匹配 TMEM 访问模式和 fragment 映射的拷贝。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-d1939fb1d51a21"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tmem_store_scale_atom`，`tStScale`。 [flash_fwd_sm100_trace.py 第 1626 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1626)

<a id="args-a0f3701064383c"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`tmem_load_atom_O`，`tOtO0`。 [flash_fwd_mla_sm100.py 第 2927 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2927)

<a id="args-3bc7c9263302eb"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`tmem_store_atom_O`，`tOtO0`。 [flash_fwd_mla_sm100.py 第 2928 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2928)

<a id="args-1ae7fdbe176081"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`tmem_load_atom`，`tSAcc`。 [flash_fwd_mla_sm100.py 第 2529 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2529)

<a id="args-5dda3a249e0bfb"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`copy_atom_t2r`，`tdPtdP`。 [flash_bwd_mla_sm100.py 第 1777 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1777)

<a id="args-09f0263c480a2f"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`copy_atom_t2r`，`tdVtdV0`。 [flash_bwd_mla_sm100.py 第 2009 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2009)

<a id="args-e4eb0e9cfe91b6"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`state_r2t_atom`，`tCtState_for_r2t`。 [gated_delta_net_chunked.py 第 2972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2972)

<a id="args-cf3c0e736ae41b"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`atom_state_t2r`，`tCtState_for_t2r`。 [gated_delta_net_chunked.py 第 3059 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3059)

<a id="args-7e534d21306c68"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`atom_shared_t2r`，`tStS_for_t2r`。 [gated_delta_net_chunked.py 第 2306 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2306)

<a id="args-61306ff9d8f473"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`atom_o_t2r`，`tCtQState_for_t2r`。 [gated_delta_net_chunked.py 第 3323 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3323)

<a id="args-7b0576af012fbe"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`atom_qs_r2t`，`tCtQState_for_r2t`。 [gated_delta_net_chunked.py 第 3294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3294)

<a id="args-b64a56e062bab8"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`atom_qs_t2r`，`tCtQState_for_t2r`。 [gated_delta_net_chunked.py 第 3292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3292)

<a id="args-62caf8985c2599"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`atom_shared_inp_r2t`，`tCtShared_inp_for_r2t`。 [gated_delta_net_chunked.py 第 3262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3262)

<a id="args-3d7922a67b4c3f"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`atom_shared_t2r`，`tCtShared_for_t2r`。 [gated_delta_net_chunked.py 第 3237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3237)

<a id="args-a7f2ceae06dd73"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`atom_state_inp_r2t`，`tCtState_inp_for_r2t`。 [gated_delta_net_chunked.py 第 3207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3207)

<a id="args-725d4dd79edf0b"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`atom_state_r2t`，`tCtState_for_t2r`。 [gated_delta_net_chunked.py 第 3180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3180)

<a id="args-79fe676f981829"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`atom_state_t2r`，`tCtState_for_t2r`。 [gated_delta_net_chunked.py 第 3179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3179)

<a id="args-fd45e4e098af47"></a> `GemmSm100.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [gemm_sm100.py 第 2012 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2012)

<a id="args-75e7a0f1ef5b80"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_atom_l`，`tCtL_phase`。 [gqa_decode.py 第 1209 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1209)

<a id="args-acd73978f89b04"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_atom_o`，`tCtO_dm`。 [gqa_decode.py 第 1377 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1377)

<a id="args-8d928ab6d00434"></a> `GroupedQueryAttentionDecode.decode`：`tmem_load_atom_s`，`tCtS_stage`。 [gqa_decode.py 第 1191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1191)

<a id="args-d434f7dd3995cb"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_atom_l`，`tCtL_phase`。 [gqa_decode_paged.py 第 1405 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1405)

<a id="args-15f33e110ece62"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_atom_o`，`tCtO_dm`。 [gqa_decode_paged.py 第 1609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1609)

<a id="args-1a198873dd0035"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_atom_s`，`tCtS_stage`。 [gqa_decode_paged.py 第 1387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1387)

<a id="args-d4c2db750f9866"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [kda_fully_fused_sm100_wip.py 第 4622 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4622)

<a id="args-8646e9766ef0fa"></a> `KDAChunkwise.make_tmem_load_and_partition`：`copy_atom_t2r`，`tmem_tensor[tmem_tile_coord]`。 [kda_fully_fused_sm100_wip.py 第 4338 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4338)

<a id="args-ebc79d0f184ab5"></a> `KDAChunkwise.make_tmem_load_and_partition_acc`：`copy_atom_t2r`，`tmem_tensor[tmem_tile_coord]`。 [kda_fully_fused_sm100_wip.py 第 4563 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4563)

<a id="args-3e6ff69e9ffa4f"></a> `KDAChunkwise.make_tmem_store_and_partition`：`copy_atom_r2t`，`tmem_tensor`。 [kda_fully_fused_sm100_wip.py 第 5409 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5409)

<a id="args-a0ad3d9fdf6a8f"></a> `KDAChunkwise.tmem_load_and_partition_kk`：`copy_atom_t2r_kk`，`tKK[None, None, 0]`。 [kda_fully_fused_sm100_wip.py 第 4393 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4393)

<a id="args-e75b2b8a0ee53f"></a> `KDAChunkwise.tmem_load_and_partition_qk`：`copy_atom_t2r_qk`，`tQK[None, None, 0]`。 [kda_fully_fused_sm100_wip.py 第 4433 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4433)

<a id="args-35b063e5994277"></a> `KDAChunkwise.tmem_store_and_partition_acc`：`copy_atom_r2t`，`tCtAcc`。 [kda_fully_fused_sm100_wip.py 第 4360 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4360)

<a id="args-4afd145f05c178"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [linear_attn_sm100.py 第 1814 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1814)

<a id="args-1e784b01f03488"></a> `LinearAttentionChunkwise.make_tmem_load_and_partition`：`copy_atom_t2r`，`tmem_tensor[tmem_tile_coord]`。 [linear_attn_sm100.py 第 1568 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1568)

<a id="args-b6b738bfc04a72"></a> `LinearAttentionChunkwise.make_tmem_load_and_partition_acc`：`copy_atom_t2r`，`tmem_tensor[tmem_tile_coord]`。 [linear_attn_sm100.py 第 1755 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1755)

<a id="args-7ce28fb9a74b52"></a> `LinearAttentionChunkwise.make_tmem_store_and_partition`：`copy_atom_r2t`，`tmem_tensor`。 [linear_attn_sm100.py 第 1872 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1872)

<a id="args-62ae705578d17d"></a> `LinearAttentionChunkwise.tmem_load_and_partition_qk`：`copy_atom_t2r_qk`，`tQK[None, None, 0]`。 [linear_attn_sm100.py 第 1658 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1658)

<a id="args-cbf4a992d7d38f"></a> `LinearAttentionChunkwise.tmem_store_and_partition_acc`：`copy_atom_r2t`，`tCtAcc`。 [linear_attn_sm100.py 第 1616 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1616)

<a id="args-81d3c462365227"></a> `LinearAttentionChunkwise.tmem_store_and_partition_kv`：`copy_atom_r2t`，`tCtState`。 [linear_attn_sm100.py 第 1594 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1594)

<a id="args-e5df82f838cdf7"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [lightning_attn_sm100.py 第 2494 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2494)

<a id="args-fa51e5b00a5f95"></a> `LinearAttentionChunkwiseDecay.make_tmem_load_and_partition`：`copy_atom_t2r`，`tmem_tensor[tmem_tile_coord]`。 [lightning_attn_sm100.py 第 2275 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2275)

<a id="args-681d752a003806"></a> `LinearAttentionChunkwiseDecay.make_tmem_load_and_partition_acc`：`copy_atom_t2r`，`tmem_tensor[tmem_tile_coord]`。 [lightning_attn_sm100.py 第 2446 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2446)

<a id="args-4f18888245b220"></a> `LinearAttentionChunkwiseDecay.make_tmem_store_and_partition`：`copy_atom_r2t`，`tmem_tensor`。 [lightning_attn_sm100.py 第 2625 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2625)

<a id="args-5e4304ec72f0cd"></a> `LinearAttentionChunkwiseDecay.tmem_load_and_partition_qk`：`copy_atom_t2r_qk`，`tQK[None, None, 0]`。 [lightning_attn_sm100.py 第 2354 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2354)

<a id="args-a0f43d7da51523"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_acc`：`copy_atom_r2t`，`tCtAcc`。 [lightning_attn_sm100.py 第 2321 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2321)

<a id="args-8c9c9fcfedc3d5"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_kv`：`copy_atom_r2t`，`tCtState`。 [lightning_attn_sm100.py 第 2299 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2299)

<a id="args-28dc82d11884a9"></a> `MLAComputeRole.exchange_p_cor_metadata`：`corr_tmem_store_atom`，`tCor`。 [mla_compute.py 第 150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L150)

<a id="args-910d981fd63193"></a> `MLAComputeRole.softmax`：`tmem_load_atom`，`tAcc`。 [mla_compute.py 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L233)

<a id="args-0d73ac93dceb8a"></a> `MLAComputeRole.softmax`：`tmem_load_red_atom`，`tAcc`。 [mla_compute.py 第 279 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L279)

<a id="args-238f275bf50403"></a> `MLACorrectionRole._rescale_one_iter`：`tmem_store_atom`，`tAcc`。 [mla_correction.py 第 294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L294)

<a id="args-ee9079e0875c88"></a> `MLACorrectionRole._tmem_load_partition`：`tmem_load_atom`，`tAcc`。 [mla_correction.py 第 152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L152)

<a id="args-aa345632b99e48"></a> `MLACorrectionRole.get_correction_factor`：`corr_tmem_load_atom`，`tCor`。 [mla_correction.py 第 250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L250)

<a id="args-1ad4353c830107"></a> `PersistentDenseGemmKernel.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [dense_gemm_persistent_prefetch.py 第 1390 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1390)

<a id="args-bc93479efdb112"></a> `SSDKernel.make_tmem_load_and_partition`：`copy_atom_t2r`，`tmem_tensor[tmem_tile_coord]`。 [ssd_kernel.py 第 4086 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4086)

<a id="args-9cb5b7d3e476a9"></a> `SSDKernel.pre_intra_tmem_store_and_partition_q`：`copy_atom_r2t_q`，`tCrQ`。 [ssd_kernel.py 第 3927 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3927)

<a id="args-d6e5045c025573"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2190)

<a id="args-391d020f958226"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [dense_blockscaled_gemm_sm100.py 第 1621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1621)

<a id="args-2655cfd779c1a2"></a> `SoftmaxRole.run`：`tmem_load_atom`，`tStSi`。 [softmax.py 第 510 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L510)

<a id="args-08947f1039cda3"></a> `SoftmaxRole.run`：`tmem_store_atom`，`tStS_P`。 [softmax.py 第 533 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L533)

<a id="args-c1a34963a2d05f"></a> `SoftmaxRole.run`：`tmem_store_vec_atom`，`tStS_vec`。 [softmax.py 第 525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L525)

<a id="args-c6f4bcb287a2c9"></a> `SoftmaxRole.softmax_epilog`：`tmem_copy_atom`，`tOtO_i[(None, None), 0]`。 [softmax.py 第 416 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L416)

<a id="args-58d6b7338c1d6f"></a> `_Kernel.kernel`：`t2r_atom`，`tCtAcc_flat[None, None, 0]`。 [test_ptx_umma_masked.py 第 215 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L215)

<a id="args-5ce86e118682eb"></a> `dQdQvGemmKernel.epilogue_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1207 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1207)

<a id="args-a0b73365977e45"></a> `kernel`：`tmem_atom`，`tCtAcc_epi[None, 0]`。 [dense_gemm_2.py 第 229 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L229)

<a id="args-0882718f088d0e"></a> `kernel`：`tmem_atom`，`tEPItAcc[None, None, 0, 0, 0, 0]`。 [dense_gemm_1.py 第 294 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L294)

<a id="args-949fcb45c15254"></a> `kernel`：`tmem_copy_atom`，`tCtAcc_epi[None, None, 0, 0]`。 [dense_gemm_4.py 第 302 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L302)

[返回tcgen05.make_tmem_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
