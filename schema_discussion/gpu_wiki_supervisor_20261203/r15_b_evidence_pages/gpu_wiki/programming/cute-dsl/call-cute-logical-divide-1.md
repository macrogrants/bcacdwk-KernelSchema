# cute.logical_divide · 调用时的参数与作用域（1）

把原 mode 按给定 tiler 分解为 tile 内与剩余坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-869c52aca3a5b5"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：原布局或 tensor为 `tTMEM_LOADrS`，tiler为 `cute.make_layout(ex2_frg_tile)`。 [sm100_hd256_2cta_fmha_forward.py 第 1609 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1609)

<a id="args-a173ab4b930a42"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：原布局或 tensor为 `tTMEM_LOADrS`，tiler为 `cute.make_layout(frg_tile)`。 [sm100_hd256_2cta_fmha_forward.py 第 1675 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1675)

<a id="args-31f0e0a547fda5"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：原布局或 tensor为 `tTMEM_STORErP`，tiler为 `cute.make_layout(ex2_frg_tile)`。 [sm100_hd256_2cta_fmha_forward.py 第 1611 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1611)

<a id="args-8c63f545070c7f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：原布局或 tensor为 `p_smem_layout_staged`，tiler为 `(None, None, None, self.iterations_pv_k)`。 [mla_decode_fp16.py 第 556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L556)

<a id="args-604a7d81b42ad1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：原布局或 tensor为 `q_latent_smem_layout_staged`，tiler为 `(None, None, None, self.iterations_qk_latent)`。 [mla_decode_fp16.py 第 519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L519)

<a id="args-03ddf968a00527"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：原布局或 tensor为 `gCLT`，tiler为 `(cta_n,)`。 [mla_decode_fp16.py 第 1756 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1756)

<a id="args-04f1bdf18cf90f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：原布局或 tensor为 `cute.logical_divide(vc_smem_layout_for_tma, (None, None, None, self.iterations_pv_k * self.iterations_pv_n))`，tiler为 `(None, None, None, (self.iterations_pv_n, None))`。 [mla_decode_fp8.py 第 653 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L653)

<a id="args-b7156fd3e8bab4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：原布局或 tensor为 `cute.logical_divide(vc_smem_layout_staged, (None, None, None, self.iterations_pv_k * self.iterations_pv_n))`，tiler为 `(None, None, None, (self.iterations_pv_n, None))`。 [mla_decode_fp8.py 第 632 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L632)

<a id="args-c9c478b22505cf"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：原布局或 tensor为 `kc_latent_smem_layout_for_tma`，tiler为 `(None, None, None, self.iterations_qk_latent)`。 [mla_decode_fp8.py 第 593 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L593)

<a id="args-9ad318006781d7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：原布局或 tensor为 `kc_latent_smem_layout_staged`，tiler为 `(None, None, None, self.iterations_qk_latent)`。 [mla_decode_fp8.py 第 580 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L580)

<a id="args-7823ba00f88907"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：原布局或 tensor为 `p_smem_layout_staged`，tiler为 `(None, None, None, self.iterations_pv_k)`。 [mla_decode_fp8.py 第 622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L622)

<a id="args-6aaf51d4769c9e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：原布局或 tensor为 `q_latent_smem_layout_staged`，tiler为 `(None, None, None, self.iterations_qk_latent)`。 [mla_decode_fp8.py 第 561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L561)

<a id="args-9b2d732cf869e6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：原布局或 tensor为 `vc_smem_layout_for_tma`，tiler为 `(None, None, None, self.iterations_pv_k * self.iterations_pv_n)`。 [mla_decode_fp8.py 第 654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L654)

<a id="args-f4dc86fef6e67e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：原布局或 tensor为 `vc_smem_layout_staged`，tiler为 `(None, None, None, self.iterations_pv_k * self.iterations_pv_n)`。 [mla_decode_fp8.py 第 633 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L633)

<a id="args-5a1a8c1b26032f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v`：原布局或 tensor为 `gCLT`，tiler为 `(cta_n,)`。 [mla_decode_fp8.py 第 1970 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1970)

<a id="args-2a8cd6484f10a3"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：原布局或 tensor为 `tCompute`，tiler为 `cute.make_layout(self.sf_vec_size)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2738 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2738)

<a id="args-0859c8755371e6"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：原布局或 tensor为 `mat_2x2`，tiler为 `(16, 16)`。 [collective_inverse_hmma.py 第 277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L277)

<a id="args-06424c0771601e"></a> `CorrectionRole.epilog`：原布局或 tensor为 `tOcO`，tiler为 `cute.make_layout((128, corr_tile_size))`。 [correction.py 第 197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L197)

<a id="args-0e671c62b6000b"></a> `CorrectionRole.epilog`：原布局或 tensor为 `tOcO_custom`，tiler为 `cute.make_layout((128, corr_tile_size))`。 [correction.py 第 199 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L199)

<a id="args-62edfe5b65013e"></a> `CorrectionRole.epilog`：原布局或 tensor为 `tOsO`，tiler为 `cute.make_layout((128, corr_tile_size))`。 [correction.py 第 198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L198)

<a id="args-4f97e27ec4104a"></a> `CorrectionRole.epilog`：原布局或 tensor为 `tOtO`，tiler为 `cute.make_layout((128, corr_tile_size))`。 [correction.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L196)

<a id="args-c12854a74607c3"></a> `DenseGemmKernel._thrfrg_SFA`：原布局或 tensor为 `sfa_tensor`，tiler为 `t_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 578 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L578)

<a id="args-b7c686e95271c3"></a> `DenseGemmKernel._thrfrg_SFB`：原布局或 tensor为 `sfb_tensor`，tiler为 `t_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 611 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L611)

<a id="args-c80f6b7d855099"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：原布局或 tensor为 `gdKV_p`，tiler为 `(self.tile_n * tile_hdim // num_wg,)`。 [flash_bwd_sm100.py 第 3917 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3917)

<a id="args-5d1a35bab01999"></a> `FlashAttentionBackwardSm100.split_wg`：原布局或 tensor为 `t`，tiler为 `(reduced_shape[0], reduced_shape[1] // num_wg)`。 [flash_bwd_sm100.py 第 2712 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2712)

<a id="args-e6731f1cf36140"></a> `FlashAttentionBackwardSm100.split_wg`：原布局或 tensor为 `t`，tiler为 `(reduced_shape[0], reduced_shape[1], reduced_shape[2] // num_wg)`。 [flash_bwd_sm100.py 第 2717 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2717)

<a id="args-3d0ebab831dd67"></a> `FlashAttentionBackwardSm100.split_wg`：原布局或 tensor为 `t`，tiler为 `(reduced_shape[0], reduced_shape[1], reduced_shape[2], reduced_shape[3] // num_wg)`。 [flash_bwd_sm100.py 第 2726 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2726)

<a id="args-2287a501047b3b"></a> `FlashAttentionForwardSm100.correction_epilogue`：原布局或 tensor为 `tOcO`，tiler为 `cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100.py 第 2928 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2928)

<a id="args-3031f887f4ba78"></a> `FlashAttentionForwardSm100.correction_epilogue`：原布局或 tensor为 `tOsO`，tiler为 `cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100.py 第 2931 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2931)

<a id="args-054f01724154a7"></a> `FlashAttentionForwardSm100.correction_epilogue`：原布局或 tensor为 `tOtO`，tiler为 `cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100.py 第 2925 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2925)

<a id="args-5ede150b8b9771"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：原布局或 tensor为 `tOcO`，tiler为 `cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100_trace.py 第 2268 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2268)

<a id="args-b1850db512b8c2"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：原布局或 tensor为 `tOsO`，tiler为 `cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100_trace.py 第 2271 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2271)

<a id="args-179e2d03de2e0b"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：原布局或 tensor为 `tOtO`，tiler为 `cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100_trace.py 第 2265 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2265)

<a id="args-f3cc079dcd5a70"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：原布局或 tensor为 `mVt_cta`，tiler为 `(1, self.cta_group_size, 1, 1, 1)`。 [flash_fwd_mla_sm100.py 第 1579 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1579)

<a id="args-419f15702986a1"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：原布局或 tensor为 `mVt_cur`，tiler为 `(1, self.cta_group_size, 1)`。 [flash_fwd_mla_sm100.py 第 1484 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1484)

<a id="args-555c8460452233"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：原布局或 tensor为 `tOrDinv_cv`，tiler为 `(tOrDinv_cv.shape[0], None, None)`。 [gated_delta_net_chunked.py 第 2714 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2714)

<a id="args-12b37d8bde4bcf"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：原布局或 tensor为 `tOrO_cv`，tiler为 `(tOrO_cv.shape[0], None, None)`。 [gated_delta_net_chunked.py 第 2722 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2722)

<a id="args-e5597bab8c4a4e"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：原布局或 tensor为 `tOsDinv`，tiler为 `(tOsDinv.shape[0], None, None)`。 [gated_delta_net_chunked.py 第 2712 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2712)

<a id="args-a7f049e6ab5899"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：原布局或 tensor为 `tOsO`，tiler为 `(tOsO.shape[0], None, None)`。 [gated_delta_net_chunked.py 第 2720 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2720)

<a id="args-835c35a99fc374"></a> `GatedDeltaNetChunkedKernel._make_acc_tensor_into_a_view`：原布局或 tensor为 `acc.layout`，tiler为 `(None, None, 2)`。 [gated_delta_net_chunked.py 第 2596 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2596)

<a id="args-c945d27b44584f"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：原布局或 tensor为 `mat32x32_2x2`，tiler为 `(16, 16)`。 [kda_fully_fused_sm100_wip.py 第 5264 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5264)

<a id="args-b9ed517a7a960d"></a> `KDAChunkwise.convert_layout_c_to_a`：原布局或 tensor为 `c_layout`，tiler为 `(None, None, ratio)`。 [kda_fully_fused_sm100_wip.py 第 5237 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5237)

<a id="args-d17f96698f0d07"></a> `MLAFP8LoaderVRole._setup_tma_partitions`：原布局或 tensor为 `gCLT`，tiler为 `(cta_n,)`。 [mla_loader_fp8.py 第 357 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L357)

<a id="args-b2e620db1d70dc"></a> `MLALoaderRole._setup_tma_partitions`：原布局或 tensor为 `gCLT`，tiler为 `(cta_n,)`。 [mla_loader.py 第 327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L327)

<a id="args-cff0a64e10ae18"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：原布局或 tensor为 `mat32x32_2x2`，tiler为 `(16, 16)`。 [inv.py 第 446 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L446)

<a id="args-7094eacf2f675a"></a> `MatrixInverse64x64.convert_layout_c_to_a`：原布局或 tensor为 `c_layout`，tiler为 `(None, None, ratio)`。 [inv.py 第 91 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L91)

<a id="args-be638629ee4334"></a> `SM80.convert_c_layout_to_a_layout`：原布局或 tensor为 `c_layout`，tiler为 `(None, None, ratio)`。 [helpers.py 第 222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L222)

<a id="args-765c3e7e6373cf"></a> `SoftmaxRole.softmax_epilog`：原布局或 tensor为 `tOcO`，tiler为 `cute.make_layout((128, corr_tile_size))`。 [softmax.py 第 396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L396)

<a id="args-e1499a1bb3ca4f"></a> `SoftmaxRole.softmax_epilog`：原布局或 tensor为 `tOcO_custom`，tiler为 `cute.make_layout((128, corr_tile_size))`。 [softmax.py 第 398 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L398)

<a id="args-ea426c333deca4"></a> `SoftmaxRole.softmax_epilog`：原布局或 tensor为 `tOsO`，tiler为 `cute.make_layout((128, corr_tile_size))`。 [softmax.py 第 397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L397)

<a id="args-fa39ee1f2f365e"></a> `SoftmaxRole.softmax_epilog`：原布局或 tensor为 `tOtO`，tiler为 `cute.make_layout((128, corr_tile_size))`。 [softmax.py 第 395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L395)

<a id="args-d45b2182b61241"></a> `SoftmaxRole.step`：原布局或 tensor为 `tTMEM_LOADcS`，tiler为 `cute.make_layout(frg_tile)`。 [softmax.py 第 210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L210)

<a id="args-5fdfef267725f6"></a> `SoftmaxRole.step`：原布局或 tensor为 `tTMEM_LOADrS`，tiler为 `cute.make_layout(frg_tile)`。 [softmax.py 第 209 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L209)

<a id="args-473638dadb151e"></a> `SoftmaxRole.step`：原布局或 tensor为 `tTMEM_LOADrS`，tiler为 `cute.make_layout(frg_tile_r)`。 [softmax.py 第 325 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L325)

<a id="args-176cc7a4bb04ae"></a> `SoftmaxRole.step`：原布局或 tensor为 `tTMEM_STORErS_x4_e`，tiler为 `cute.make_layout(frg_tile)`。 [softmax.py 第 269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L269)

<a id="args-4b33584d817410"></a> `SoftmaxSm100.apply_exp2_convert`：原布局或 tensor为 `acc_S_row`，tiler为 `cute.make_layout(frg_tile)`。 [softmax.py 第 361 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L361)

<a id="args-5d1aa9ec31d348"></a> `SoftmaxSm100.apply_exp2_convert`：原布局或 tensor为 `acc_S_row_converted`，tiler为 `cute.make_layout(frg_tile)`。 [softmax.py 第 362 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L362)

<a id="args-a0c3eb2d1a644a"></a> `SoftmaxSm100.scale_apply_exp2_convert`：原布局或 tensor为 `acc_S_row`，tiler为 `cute.make_layout(frg_tile)`。 [softmax.py 第 420 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L420)

<a id="args-0a6495fef366de"></a> `SoftmaxSm100.scale_apply_exp2_convert`：原布局或 tensor为 `acc_S_row_converted`，tiler为 `cute.make_layout(frg_tile)`。 [softmax.py 第 421 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L421)

<a id="args-098017ca3ff4fb"></a> `build_mla_fp8_launch_params`：原布局或 tensor为 `cute.logical_divide(vc_smem_layout_for_tma, (None, None, None, config.iterations_pv_k * config.iterations_pv_n))`，tiler为 `(None, None, None, (config.iterations_pv_n, None))`。 [collective_builder.py 第 743 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L743)

<a id="args-2052e27dc9a0c1"></a> `build_mla_fp8_launch_params`：原布局或 tensor为 `cute.logical_divide(vc_smem_layout_staged, (None, None, None, config.iterations_pv_k * config.iterations_pv_n))`，tiler为 `(None, None, None, (config.iterations_pv_n, None))`。 [collective_builder.py 第 722 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L722)

<a id="args-7fdec5da0872cf"></a> `build_mla_fp8_launch_params`：原布局或 tensor为 `kc_latent_smem_layout_for_tma`，tiler为 `(None, None, None, config.iterations_qk_latent)`。 [collective_builder.py 第 677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L677)

<a id="args-2eb2088ddd62d1"></a> `build_mla_fp8_launch_params`：原布局或 tensor为 `kc_latent_smem_layout_staged`，tiler为 `(None, None, None, config.iterations_qk_latent)`。 [collective_builder.py 第 662 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L662)

<a id="args-d9f9fcf8b1a0b9"></a> `build_mla_fp8_launch_params`：原布局或 tensor为 `p_smem_layout_staged`，tiler为 `(None, None, None, config.iterations_pv_k)`。 [collective_builder.py 第 710 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L710)

<a id="args-8590fa5762b29f"></a> `build_mla_fp8_launch_params`：原布局或 tensor为 `q_latent_smem_layout_staged`，tiler为 `(None, None, None, config.iterations_qk_latent)`。 [collective_builder.py 第 640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L640)

[返回cute.logical_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
