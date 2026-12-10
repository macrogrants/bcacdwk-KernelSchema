# cute.tiled_divide · 调用时的参数与作用域（1）

把布局分解为 tile 内部及剩余的 tile 索引。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f24587212a1ef2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(atom_thr_size,)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 426 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L426)

<a id="args-8f7004d16e60c5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cta_layout_mnk`，`(KQ_tiled_mma.thr_id,)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1859 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1859)

<a id="args-cd68a9a37f173c"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 367 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L367)

<a id="args-f6d1b28decd413"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [sm100_hd256_2cta_fmha_forward.py 第 421 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L421)

<a id="args-dee2f73e5978fc"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [mla_decode_fp16.py 第 506 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L506)

<a id="args-2e987e8b4e28b5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`kc_smem_layout_for_tma`，`(kc_page_tile_size, self.mma_qk_tiler[2])`。 [mla_decode_fp16.py 第 546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L546)

<a id="args-8c3f899b242fa7"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`vc_smem_layout_for_tma`，`(pv_tiled_mma.op.shape_mnk[1] // pv_tiled_mma.thr_id.shape, vc_page_tile_size)`。 [mla_decode_fp16.py 第 573 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L573)

<a id="args-e14ba1f61ec03e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`gCLT`，`(cta_n, page_tile_size)`。 [mla_decode_fp16.py 第 1759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1759)

<a id="args-a5af5a3cc9d751"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`qk_params.mCL`，`(page_tile_size, self.mma_qk_tiler[2])`。 [mla_decode_fp16.py 第 1687 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1687)

<a id="args-0d5b0dd29100a3"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`qk_params.mKR`，`(page_tile_size, self.mma_qk_tiler[2])`。 [mla_decode_fp16.py 第 1698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1698)

<a id="args-e9eb325dc308ab"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [mla_decode_fp8.py 第 548 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L548)

<a id="args-e60e20ea723130"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`kc_latent_smem_layout_for_tma`，`(kc_page_tile_size, self.mma_qk_tiler[2])`。 [mla_decode_fp8.py 第 590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L590)

<a id="args-d9075ff38625a8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`kc_rope_smem_layout_for_tma`，`(kc_page_tile_size, self.mma_qk_rope_tiler[2])`。 [mla_decode_fp8.py 第 612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L612)

<a id="args-34b0a31ef56ce5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`vc_smem_layout_for_tma`，`(pv_tiled_mma.op.shape_mnk[1] // pv_tiled_mma.thr_id.shape, vc_page_tile_size)`。 [mla_decode_fp8.py 第 646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L646)

<a id="args-48db31bab9a341"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`qk_params.mCL`，`(page_tile_size, self.mma_qk_tiler[2])`。 [mla_decode_fp8.py 第 1842 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1842)

<a id="args-d671abe455f3b1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`qk_params.mKR`，`(page_tile_size, self.mma_qk_rope_tiler[2])`。 [mla_decode_fp8.py 第 1853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1853)

<a id="args-c6d669c14f04d3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v`：`gCLT`，`(cta_n, page_tile_size)`。 [mla_decode_fp8.py 第 1973 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1973)

<a id="args-0e507c9133d843"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma.thr_id.shape,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L628)

<a id="args-a80956c7beb55a"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma_sfb.thr_id.shape,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 633 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L633)

<a id="args-72425f3722cc14"></a> `ChunkDeltaRuleFwdH.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(wh_tiled_mma.thr_id.shape,)`。 [chunk_delta_h_sm100.py 第 401 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L401)

<a id="args-8351ff5dae581d"></a> `ChunkDeltaRulePreScanFused.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(wh_tiled_mma.thr_id.shape,)`。 [pre_scan.py 第 341 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L341)

<a id="args-1fc5636b5d3b83"></a> `ChunkGlaFwdO.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(qh_tiled_mma.thr_id.shape,)`。 [fwd_o_sm100.py 第 452 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L452)

<a id="args-7c832fcc4aacfd"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(vloop_tiled_mma.thr_id.shape,)`。 [chunk_wy_dqkg_sm100.py 第 806 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L806)

<a id="args-e22e2af9ee9f40"></a> `CpasyncGatherKVManager.load_X`：`mX_cur`，`(self.async_copy_elems,)`。 [topk_gather_kv.py 第 266 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L266)

<a id="args-3150f838d10e86"></a> `DenseGemmKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma.thr_id.shape,)`。 [dense_gemm.py 第 258 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L258)

<a id="args-8b243059411390"></a> `FlashAttentionBackwardSm100.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(self.tiled_mma_S.thr_id.shape,)`。 [flash_bwd_sm100.py 第 545 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L545)

<a id="args-f18d15d3015bb9"></a> `FlashAttentionBackwardSm100.kernel`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_S.thr_id.shape,)`。 [flash_bwd_sm100.py 第 1107 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1107)

<a id="args-b5a1f186074399"></a> `FlashAttentionForwardCombine.kernel`：`mLSE_partial_cur`，`(1,)`。 [flash_fwd_combine.py 第 409 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L409)

<a id="args-1aafbc04f03d8e"></a> `FlashAttentionForwardCombine.kernel`：`mO_cur[tOmidx[m], None, tOhidx[m]]`，`(elems_per_store,)`。 [flash_fwd_combine.py 第 659 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L659)

<a id="args-5c529f26382ae5"></a> `FlashAttentionForwardCombine.load_O_partial`：`mO_partial_cur`，`(elems_per_load,)`。 [flash_fwd_combine.py 第 690 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L690)

<a id="args-ea9caecc1b93b9"></a> `FlashAttentionForwardSm100.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_qk.thr_id.shape,)`。 [flash_fwd_sm100.py 第 505 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L505)

<a id="args-58546fd3f4ef41"></a> `FlashAttentionForwardSm100.kernel`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_qk.thr_id.shape,)`。 [flash_fwd_sm100.py 第 909 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L909)

<a id="args-4d869a5e87908c"></a> `FlashAttentionForwardSm100Simple.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_qk.thr_id.shape,)`。 [flash_fwd_sm100_trace.py 第 378 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L378)

<a id="args-4c88db48c1febf"></a> `FlashAttentionForwardSm100Simple.kernel`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_qk.thr_id.shape,)`。 [flash_fwd_sm100_trace.py 第 662 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L662)

<a id="args-9081a8c2b70ae1"></a> `FlashAttentionMLAForwardSm100.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_QK.thr_id.shape,)`。 [flash_fwd_mla_sm100.py 第 522 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L522)

<a id="args-d2347f82a78529"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`mX_cur`，`(paged_kv_manager.async_copy_elems,)`。 [flash_fwd_mla_sm100.py 第 1814 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1814)

<a id="args-393e4727913b50"></a> `FlashAttentionMLAForwardSm100.kernel`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_QvV.thr_id.shape,)`。 [flash_fwd_mla_sm100.py 第 806 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L806)

<a id="args-905a1b61f68a9d"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`mVt`，`(hdimv_split_per_cta,)`。 [flash_fwd_mla_sm100.py 第 1578 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1578)

<a id="args-48a35ea7f53182"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`mVt_cur`，`(hdimv_split_per_cta,)`。 [flash_fwd_mla_sm100.py 第 1483 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1483)

<a id="args-1b49e6a2447ee8"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_VdO.thr_id.shape,)`。 [flash_bwd_mla_sm100.py 第 500 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L500)

<a id="args-186be404d6400d"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_VdO.thr_id.shape,)`。 [flash_bwd_mla_sm100.py 第 698 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L698)

<a id="args-b4c11d11c40f4a"></a> `GatedDeltaNetChunkedKernel.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_qk.thr_id.shape,)`。 [gated_delta_net_chunked.py 第 582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L582)

<a id="args-a099ab02188a8b"></a> `GemmSm100._setup_attributes`：`cute.make_layout(self.cluster_shape_mnk)`，`(self.tiled_mma.thr_id.shape,)`。 [gemm_sm100.py 第 345 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L345)

<a id="args-c05cf5f678e0cd"></a> `GemmSm100._setup_attributes`：`cute.make_layout(self.cluster_shape_mnk)`，`(self.tiled_mma_sfb.thr_id.shape,)`。 [gemm_sm100.py 第 350 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L350)

<a id="args-8f2781d6534e2f"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_k_mk`，`(self.page_size, mma_tile_k)`。 [gqa_decode_paged.py 第 342 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L342)

<a id="args-3a8488728b6808"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_v_mk`，`(mma_tile_m, self.page_size)`。 [gqa_decode_paged.py 第 348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L348)

<a id="args-cc3cd8ccde63af"></a> `KDAChunkwise.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [kda_fully_fused_sm100_wip.py 第 584 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L584)

<a id="args-8ac4a25572bfaa"></a> `LinearAttentionChunkwise.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [linear_attn_sm100.py 第 424 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L424)

<a id="args-e1e228acc07aea"></a> `LinearAttentionChunkwiseDecay.__call__`：`cute.make_layout(self.cluster_shape_mnk)`，`(qk_tiled_mma.thr_id.shape,)`。 [lightning_attn_sm100.py 第 510 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L510)

<a id="args-ca3b94822ab3c4"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`qk_params.mCL`，`(page_tile_size, self.mma_qk_tiler[2])`。 [mla_loader_fp8.py 第 96 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L96)

<a id="args-a0259a8a7e8081"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`qk_params.mKR`，`(page_tile_size, self.mma_qk_rope_tiler[2])`。 [mla_loader_fp8.py 第 107 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L107)

<a id="args-68fcde7a43df0f"></a> `MLAFP8LoaderVRole._setup_tma_partitions`：`gCLT`，`(cta_n, page_tile_size)`。 [mla_loader_fp8.py 第 360 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L360)

<a id="args-8ec92ad88d7e65"></a> `MLALoaderRole._setup_tma_partitions`：`gCLT`，`(cta_n, page_tile_size)`。 [mla_loader.py 第 330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L330)

<a id="args-bfdc8d5867e2da"></a> `MLALoaderRole._setup_tma_partitions`：`qk_params.mCL`，`(page_tile_size, self.mma_qk_tiler[2])`。 [mla_loader.py 第 258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L258)

<a id="args-5737dd8ef3d200"></a> `MLALoaderRole._setup_tma_partitions`：`qk_params.mKR`，`(page_tile_size, self.mma_qk_tiler[2])`。 [mla_loader.py 第 269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L269)

<a id="args-f0742faf9e7ab9"></a> `NVFP4QuantizeTMAKernel.kernel`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(1,)`。 [nvfp4_quantize.py 第 1120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1120)

<a id="args-695eba4cd3aff8"></a> `PackGQA.load_Q`：`mQ_cur`，`(elems_per_load,)`。 [pack_gqa.py 第 176 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L176)

<a id="args-f4d5a9271f3d35"></a> `PackGQA.store_O`：`mO_cur`，`(elems_per_load,)`。 [pack_gqa.py 第 255 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L255)

<a id="args-667dca79036bd7"></a> `PagedKVManager.load_KV`：`mX_paged_cur`，`(self.async_copy_elems,)`。 [paged_kv.py 第 246 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L246)

<a id="args-eb05399a66c13d"></a> `PersistentDenseGemmKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma.thr_id.shape,)`。 [dense_gemm_persistent.py 第 347 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L347)

<a id="args-74be237a15027f"></a> `SSDKernel._setup_attributes`：`cute.make_layout(self.cluster_shape_mnk)`，`(tiled_mma_intra1.thr_id.shape,)`。 [ssd_kernel.py 第 171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L171)

<a id="args-2e4fc3dd1a8b2e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma.thr_id.shape,)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 515 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L515)

<a id="args-41747067fb8001"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma_sfb.thr_id.shape,)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 520 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L520)

<a id="args-780323b09124b3"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma.thr_id.shape,)`。 [dense_blockscaled_gemm_sm100.py 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L215)

<a id="args-3fa6211dad7897"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`：`cute.make_layout((*self.cluster_shape_mn, 1))`，`(tiled_mma_sfb.thr_id.shape,)`。 [dense_blockscaled_gemm_sm100.py 第 219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L219)

[返回cute.tiled_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
