# cute.arch.make_warp_uniform · 调用时的参数与作用域（3）

将值以 warp 一致形式供后续运算使用。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-cdcad4dd45ca6c"></a> `LinearAttentionChunkwiseDecay.kernel`：`cute.arch.warp_idx()`。 [lightning_attn_sm100.py 第 828 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L828)

<a id="args-bc1efe1f30f960"></a> `MoEDynamicKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [moe_dynamic_kernel.py 第 750 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L750)

<a id="args-0d347dc4937e98"></a> `MoEDynamicKernel.kernel`：`warp_idx`。 [moe_dynamic_kernel.py 第 739 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L739)

<a id="args-494060d7058507"></a> `MoEMicroKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [moe_micro_kernel.py 第 830 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L830)

<a id="args-00e4262da3afbe"></a> `MoEMicroKernel.kernel`：`warp_idx`。 [moe_micro_kernel.py 第 819 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L819)

<a id="args-059108376d7764"></a> `MoEStaticKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [moe_static_kernel.py 第 800 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L800)

<a id="args-e42004cefc6f47"></a> `MoEStaticKernel.kernel`：`warp_idx`。 [moe_static_kernel.py 第 789 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L789)

<a id="args-27a9b85cd950b5"></a> `NVFP4QuantizeTMAKernel.kernel`：`warp_idx`。 [nvfp4_quantize.py 第 1090 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1090)

<a id="args-ca6dc96c62fa2b"></a> `PersistentDenseGemmKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [dense_gemm_persistent.py 第 579 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L579)

<a id="args-b40e317ce7fc79"></a> `PersistentDenseGemmKernel.kernel`：`warp_idx`。 [dense_gemm_persistent.py 第 559 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L559)

<a id="args-10f71854fc4742"></a> `PipelineCpAsyncUmma._compute_leading_cta_rank`：`cute.arch.block_idx_in_cluster()`。 [custom_pipeline.py 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L425)

<a id="args-ceafaa87683190"></a> `PipelineCpAsyncUmma._compute_peer_cta_mask`：`cute.arch.block_idx_in_cluster()`。 [custom_pipeline.py 第 449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L449)

<a id="args-42f85e3e16f688"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`：`cute.arch.block_idx_in_cluster()`。 [custom_pipeline.py 第 102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L102)

<a id="args-151565c511be8d"></a> `PipelineUmmaAsync._compute_peer_cta_rank`：`cute.arch.block_idx_in_cluster()`。 [custom_pipeline.py 第 307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L307)

<a id="args-9532062130a6d7"></a> `PipelineUmmaAsync._compute_tmem_sync_mask`：`cute.arch.block_idx_in_cluster()`。 [custom_pipeline.py 第 297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L297)

<a id="args-4b8f5c9b22ecb1"></a> `PipelineUmmaAsync.producer_tail`：`cute.arch.block_idx_in_cluster()`。 [custom_pipeline.py 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L389)

<a id="args-9856a555452f34"></a> `RMSNormBackward.kernel`：`cute.arch.warp_idx()`。 [rmsnorm.py 第 711 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L711)

<a id="args-78758549a75a98"></a> `RowVecReduce.end_loop`：`tidx // cute.arch.WARP_SIZE`。 [epi_ops.py 第 1066 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1066)

<a id="args-ccf9183fecddd6"></a> `SSDKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [ssd_kernel.py 第 824 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L824)

<a id="args-b7e256daf89f81"></a> `SSDKernel.kernel`：`cute.arch.warp_idx()`。 [ssd_kernel.py 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L771)

<a id="args-eb88e2fae677b0"></a> `SSDKernel.kernel`：`local_tidx // 32`。 [ssd_kernel.py 第 840 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L840)

<a id="args-1cae70d8b2d594"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1066 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1066)

<a id="args-ab9b670d926026"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`warp_idx`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1046 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1046)

<a id="args-a5f37118c41ed2"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [dense_blockscaled_gemm_sm100.py 第 650 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L650)

<a id="args-a6342370358242"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`warp_idx`。 [dense_blockscaled_gemm_sm100.py 第 629 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L629)

<a id="args-887693d588c5e1"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [dense_blockscaled_gemm_sm103.py 第 635 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L635)

<a id="args-01edee7867579b"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`warp_idx`。 [dense_blockscaled_gemm_sm103.py 第 612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L612)

<a id="args-a7e8849bff6f2a"></a> `_FullyFusedDeltaRuleSm120.kernel`：`cute.arch.warp_idx()`。 [delta_rule_sm120.py 第 1683 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1683)

<a id="args-ff89ac6d4b68ac"></a> `_FullyFusedDeltaRuleSm120.kernel`：`tidx // cutlass.Int32(THREADS_PER_WARP_GROUP)`。 [delta_rule_sm120.py 第 1684 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1684)

<a id="args-2f97cbbc7c80e1"></a> `_FullyFusedDeltaRuleSm120.kernel`：`warp_idx % cutlass.Int32(WARPS_PER_WARP_GROUP)`。 [delta_rule_sm120.py 第 1687 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1687)

<a id="args-23bbfc965622d2"></a> `_FullyFusedDeltaRuleSm90.kernel`：`cute.arch.warp_idx()`。 [delta_rule_sm90.py 第 1971 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1971)

<a id="args-ad55fc97453820"></a> `_FullyFusedDeltaRuleSm90.kernel`：`tidx // cutlass.Int32(THREADS_PER_WARP_GROUP)`。 [delta_rule_sm90.py 第 1972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1972)

<a id="args-e257ed49bbddff"></a> `_FullyFusedDeltaRuleSm90.kernel`：`warp_idx % cutlass.Int32(WARPS_PER_WARP_GROUP)`。 [delta_rule_sm90.py 第 1975 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1975)

<a id="args-9c47c735aa5e2e"></a> `_Kernel.kernel`：`warp_idx`。 [test_ptx_umma_masked.py 第 84 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L84)

<a id="args-357ee49c4d2dd8"></a> `_WsSsF16Kernel.kernel`：`warp_idx`。 [test_ptx_umma_ws.py 第 259 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L259)

<a id="args-aa41bd463669aa"></a> `_WsSsTf32CollectorKernel.kernel`：`warp_idx`。 [test_ptx_umma_ws.py 第 427 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L427)

<a id="args-a037e761671e4d"></a> `_WsSsTf32Kernel.kernel`：`warp_idx`。 [test_ptx_umma_ws.py 第 105 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L105)

<a id="args-98969aaaaee11c"></a> `_define_kernels.kda_kernel_large_batch`：`warp_idx`。 [kda_decode.py 第 824 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L824)

<a id="args-3341b24ab012f3"></a> `_define_kernels.kda_kernel_large_batch_varlen`：`warp_idx`。 [kda_decode.py 第 1039 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1039)

<a id="args-fd7b65d79968b4"></a> `_define_kernels.kda_kernel_small_batch`：`warp_idx`。 [kda_decode.py 第 334 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L334)

<a id="args-024f2a6f373e5c"></a> `_define_kernels.kda_kernel_small_batch_varlen`：`warp_idx`。 [kda_decode.py 第 587 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L587)

<a id="args-8ee5ab8feff648"></a> `canonical_warp_group_idx`：`warp_group_idx`。 [utils.py 第 504 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L504)

<a id="args-01e72c3c4ac920"></a> `dKGemmKernel.epilogue_scatter_reduce`：`epi_tidx // 32`。 [flash_bwd_mla_dk_sm100.py 第 1020 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1020)

<a id="args-b43996ed6f9095"></a> `dKGemmKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_mla_dk_sm100.py 第 451 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L451)

<a id="args-b5a9e5b06b175a"></a> `dKGemmKernel.kernel`：`warp_idx`。 [flash_bwd_mla_dk_sm100.py 第 435 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L435)

<a id="args-2415be31175ea9"></a> `dQdQvGemmKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [flash_bwd_mla_dq_dqv_sm100.py 第 487 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L487)

<a id="args-fb523c6ff57afe"></a> `dQdQvGemmKernel.kernel`：`warp_idx`。 [flash_bwd_mla_dq_dqv_sm100.py 第 468 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L468)

<a id="args-67dc2978a97861"></a> `declare_ptx_smem_desc`：`smem_desc_start_a_lo`。 [blackwell_helpers.py 第 1002 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L1002)

<a id="args-8dbbac894d153e"></a> `gather_k_get_tma_copy_fn`：`warp_idx`。 [copy_utils.py 第 1457 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1457)

<a id="args-164465b76cd822"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`warp_idx`。 [gdn_decode_bf16_state.py 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L182)

<a id="args-ce6967a5078bfb"></a> `gdn_decode_kernel_big_batch_nontranspose`：`warp_idx`。 [gdn_decode_nontranspose.py 第 319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L319)

<a id="args-a3ead0ed07153b"></a> `gdn_decode_kernel_big_batch_pretranspose`：`warp_idx`。 [gdn_decode_pretranspose.py 第 399 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L399)

<a id="args-ca218e74e41ec5"></a> `gdn_decode_kernel_small_batch_nontranspose`：`warp_idx`。 [gdn_decode_nontranspose.py 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L77)

<a id="args-03415d77837b8b"></a> `gdn_decode_kernel_small_batch_pretranspose`：`warp_idx`。 [gdn_decode_pretranspose.py 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L79)

<a id="args-b4c1fcee729303"></a> `gdn_verify_kernel_mtp`：`warp_idx`。 [gdn_decode_mtp.py 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L254)

<a id="args-4216e0131b5115"></a> `gdn_verify_kernel_mtp_inline`：`warp_idx`。 [gdn_decode_mtp.py 第 1677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1677)

<a id="args-3ebde3ea13d698"></a> `gdn_wide_vec_kernel`：`warp_idx`。 [gdn_decode_bf16_state.py 第 899 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L899)

<a id="args-a62bc2a8b7f032"></a> `gdn_wide_vec_kernel_t1`：`warp_idx`。 [gdn_decode_bf16_state.py 第 1970 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1970)

<a id="args-fe1ba29c2d27b5"></a> `gemm_ptx_loop`：`smem_desc_start_a_lo`。 [blackwell_helpers.py 第 315 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L315)

<a id="args-346499f49e2b67"></a> `gemm_ptx_loop`：`smem_desc_start_b_lo`。 [blackwell_helpers.py 第 316 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L316)

<a id="args-4adc5949c33fe3"></a> `gemm_ptx_partial`：`acc_tmem_addr`。 [blackwell_helpers.py 第 481 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L481)

<a id="args-224be3a0509237"></a> `gemm_ptx_partial`：`smem_desc_start_a_lo`。 [blackwell_helpers.py 第 478 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L478)

<a id="args-0ce5d5b6b0c73f"></a> `gemm_ptx_partial`：`smem_desc_start_b_lo`。 [blackwell_helpers.py 第 479 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L479)

<a id="args-eed3323b2f42d4"></a> `gemm_ptx_partial`：`tA_addr`。 [blackwell_helpers.py 第 529 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L529)

<a id="args-e10b42feb2f9e2"></a> `gemm_ptx_precomputed`：`acc_tmem_addr`。 [blackwell_helpers.py 第 848 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L848)

[返回cute.arch.make_warp_uniform 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
