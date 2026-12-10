# cute.composition · 调用时的参数与作用域（1）

将两个映射复合，先求内层坐标再应用外层布局。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a748d6eb1306c8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`：`smem_slice`，`thread_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2391 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2391)

<a id="args-66634cb46f07e0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`：`smem_slice`，`thread_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2436 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2436)

<a id="args-16e3f8b65956a9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`：`smem_slice_tmp`，`cute.make_layout(tmp_shape, stride=tmp_stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2440 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2440)

<a id="args-580d44a176d179"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma64x64`：`smem_slice`，`thread_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2339 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2339)

<a id="args-776aeecd4d333c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma64x64`：`smem_slice_tmp`，`cute.make_layout(tmp_shape, stride=tmp_stride)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2344 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2344)

<a id="args-c94e788ec8c1c0"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tdPcdP_slice.layout`，`cute.make_layout((tdPcdP_slice.shape[0], tilePlikeFP32))`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2177 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2177)

<a id="args-e594616d4fb14c"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tdPtdP_slice.layout`，`cute.make_layout((tdPtdP_slice.shape[0], tilePlikeFP32))`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2173 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2173)

<a id="args-3bddfaee9b7ed9"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tScS_slice.layout`，`cute.make_layout((tScS_slice.shape[0], 2))`。 [sm100_hd256_2cta_fmha_forward.py 第 1714 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1714)

<a id="args-5ab625b5b6f9ba"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tStS_slice.layout`，`cute.make_layout((tStS_slice.shape[0], 2))`。 [sm100_hd256_2cta_fmha_forward.py 第 1711 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1711)

<a id="args-f4b405633fd38a"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tScS_slice.layout`，`cute.make_layout((tScS_slice.shape[0], 2))`。 [sm100_hd256_2cta_fmha_forward.py 第 1581 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1581)

<a id="args-d42f77eefbb835"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tScS_slice.layout`，`cute.make_layout((tScS_slice.shape[0], tilePlikeFP32))`。 [sm100_hd256_2cta_fmha_forward.py 第 1649 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1649)

<a id="args-2ae6a6ae560518"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tStS_slice.layout`，`cute.make_layout((tStS_slice.shape[0], 2))`。 [sm100_hd256_2cta_fmha_forward.py 第 1578 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1578)

<a id="args-3f310a80d6dcf3"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tStS_slice.layout`，`cute.make_layout((tStS_slice.shape[0], tilePlikeFP32))`。 [sm100_hd256_2cta_fmha_forward.py 第 1645 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1645)

<a id="args-6770c61792191b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_paged_tiled_tma_atom`：`ident`，`mma_tiler`。 [mla_decode_fp16.py 第 786 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L786)

<a id="args-929722144131fa"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_paged_tiled_tma_atom`：`ident`，`mma_tiler`。 [mla_decode_fp8.py 第 897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L897)

<a id="args-8808b409483dde"></a> `CorrectionRole.rescale`：`tOcO.layout`，`cute.make_layout((128, corr_tile_size))`。 [correction.py 第 116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L116)

<a id="args-3cac26ef822f2d"></a> `CorrectionRole.rescale`：`tOtO.layout`，`cute.make_layout((128, corr_tile_size))`。 [correction.py 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L113)

<a id="args-9e0dc4bc6ac3dd"></a> `CorrectionRole.rescale`：`tTMrO_i_.layout`，`cute.make_layout(tTMrO.shape[0])`。 [correction.py 第 140 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L140)

<a id="args-4ba695ad5d74ae"></a> `CorrectionRole.run`：`tScS.layout`，`cute.make_layout((128, 2))`。 [correction.py 第 311 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L311)

<a id="args-ad3b6a97709cc0"></a> `CorrectionRole.run`：`tStS.layout`，`cute.make_layout((128, 2))`。 [correction.py 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L302)

<a id="args-eeb9e25636bcaf"></a> `CpasyncGatherKVManager.load_X`：`sX`，`sX_nd_layout`。 [topk_gather_kv.py 第 235 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L235)

<a id="args-27f17bf4595e38"></a> `DenseGemmKernel._get_layoutSFA_TV`：`layout_tv_1`，`(thridx_2_thrid, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 665 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L665)

<a id="args-0b2db2361e86e2"></a> `DenseGemmKernel._get_layoutSFA_TV`：`thrfrg_sfa`，`(atile, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 664 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L664)

<a id="args-5ba8a89e416448"></a> `DenseGemmKernel._get_layoutSFB_TV`：`layout_tv`，`(thridx_2_thrid, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L699)

<a id="args-fbec41dcfda0f3"></a> `DenseGemmKernel._get_layoutSFB_TV`：`thrfrg_sfb`，`(atile, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L698)

<a id="args-2860a071fa1ef6"></a> `DenseGemmKernel._thrfrg_SFA`：`a_tensor`，`(atom_sfa_layout, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 588 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L588)

<a id="args-27df5bccee659c"></a> `DenseGemmKernel._thrfrg_SFB`：`a_tensor`，`(atom_sfb_layout, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L621)

<a id="args-b61b0be791d3d2"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScS`，`(cute.make_layout((self.tile_n, tileP_f32_like)), 1, 1)`。 [flash_bwd_sm100.py 第 2898 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2898)

<a id="args-53b86f3d5b4fd6"></a> `FlashAttentionBackwardSm100.compute_loop`：`tStS`，`(cute.make_layout((self.tile_n, tileP_f32_like)), 1, 1)`。 [flash_bwd_sm100.py 第 2895 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2895)

<a id="args-0741a98feb7220"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPcdP`，`(cute.make_layout((self.tile_n, tileP_f32_like)), 1, 1)`。 [flash_bwd_sm100.py 第 2902 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2902)

<a id="args-b245e4c599bf14"></a> `FlashAttentionBackwardSm100.compute_loop`：`tdPtdP`，`(cute.make_layout((self.tile_n, tileP_f32_like)), 1, 1)`。 [flash_bwd_sm100.py 第 2900 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2900)

<a id="args-627bfb582c9500"></a> `FlashAttentionForwardSm100.correction_loop`：`tScS`，`cute.make_layout((self.m_block_size, 1))`。 [flash_fwd_sm100.py 第 2518 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2518)

<a id="args-306212c5f647cc"></a> `FlashAttentionForwardSm100.correction_loop`：`tStS.layout`，`cute.make_layout((self.m_block_size, 1))`。 [flash_fwd_sm100.py 第 2509 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2509)

<a id="args-59231e6b7a8ac1"></a> `FlashAttentionForwardSm100.correction_rescale`：`tOcO`，`cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100.py 第 2855 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2855)

<a id="args-29c03fbfd1669f"></a> `FlashAttentionForwardSm100.correction_rescale`：`tOtO`，`cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100.py 第 2852 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2852)

<a id="args-c1bd9cb50419e3"></a> `FlashAttentionForwardSm100.softmax_loop`：`tSAcc`，`cute.make_layout((self.m_block_size, 1))`。 [flash_fwd_sm100.py 第 1969 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1969)

<a id="args-8acb35c369e8d8"></a> `FlashAttentionForwardSm100.softmax_loop`：`tSAcc.layout`，`cute.make_layout((self.m_block_size, tilePlikeFP32))`。 [flash_fwd_sm100.py 第 1975 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1975)

<a id="args-e597a0c6760247"></a> `FlashAttentionForwardSm100.softmax_loop`：`tScS`，`cute.make_layout((self.m_block_size, 1))`。 [flash_fwd_sm100.py 第 1972 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1972)

<a id="args-c74097f1ecdc10"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`tScS`，`cute.make_layout((self.m_block_size, 1))`。 [flash_fwd_sm100_trace.py 第 1961 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1961)

<a id="args-0ea5c673850d11"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`tStS.layout`，`cute.make_layout((self.m_block_size, 1))`。 [flash_fwd_sm100_trace.py 第 1952 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1952)

<a id="args-019e0020f751fd"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tOcO`，`cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100_trace.py 第 2194 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2194)

<a id="args-a362cefebccd19"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tOtO`，`cute.make_layout((self.m_block_size, corr_tile_size))`。 [flash_fwd_sm100_trace.py 第 2191 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2191)

<a id="args-5c810e20c633f0"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tSAcc`，`cute.make_layout((self.m_block_size, 1))`。 [flash_fwd_sm100_trace.py 第 1598 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1598)

<a id="args-2bbf386d90c792"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tSAcc.layout`，`cute.make_layout((self.m_block_size, tilePlikeFP32))`。 [flash_fwd_sm100_trace.py 第 1611 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1611)

<a id="args-56491ec27bf208"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tScS`，`cute.make_layout((self.m_block_size, 1))`。 [flash_fwd_sm100_trace.py 第 1603 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1603)

<a id="args-cc5785af845595"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`sX_stage`，`sX_nd_layout`。 [flash_fwd_mla_sm100.py 第 1776 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1776)

<a id="args-5e3a59994635cb"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`sP`，`sP_mnp_layout`。 [flash_fwd_mla_sm100.py 第 2552 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2552)

<a id="args-4f2835a9548d92"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`sP`，`sPt_load_layout`。 [flash_bwd_mla_sm100.py 第 1802 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1802)

<a id="args-f18fd2765ffde9"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`sdS`，`sPt_load_layout`。 [flash_bwd_mla_sm100.py 第 1803 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1803)

<a id="args-d016634687048e"></a> `GemmTmaBase._make_tma_epi_atoms_and_tensors`：`cute.make_identity_layout(tensor_d.shape)`，`epi_tile`。 [gemm_base.py 第 708 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L708)

<a id="args-f2bf7cffadc17f"></a> `GroupedQueryAttentionDecode.decode`：`tBsP_nm`，`tCsP_tile`。 [gqa_decode.py 第 797 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L797)

<a id="args-f78b6a697ee402"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_k_mma`，`cute.make_layout((mma_tile_m, mma_tile_k, kv_stages))`。 [gqa_decode_paged.py 第 332 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L332)

<a id="args-101feccd0ae22f"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_v_mma`，`cute.make_layout((mma_tile_m, mma_tile_k, kv_stages))`。 [gqa_decode_paged.py 第 336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L336)

<a id="args-12fcb8f3cae0a6"></a> `GroupedQueryAttentionDecodePaged.decode`：`tBsP_nm`，`tCsP_tile`。 [gqa_decode_paged.py 第 854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L854)

<a id="args-22aabf2a75e2e9"></a> `HadamardTransform.kernel`：`gO_store`，`tail_store_layout`。 [hadamard.py 第 783 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L783)

<a id="args-4793ad52d27e6b"></a> `HadamardTransform.kernel`：`tXrO`，`cute.make_layout((cute.size(tXrO), 1))`。 [hadamard.py 第 797 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L797)

<a id="args-7813c083558d48"></a> `HadamardTransform.kernel`：`tXrX`，`cute.make_layout((cute.size(tXrX), 1))`。 [hadamard.py 第 754 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L754)

<a id="args-580d28521adb72"></a> `HadamardTransform.kernel`：`x_vals`，`cute.make_layout((radix, plan.ept // radix))`。 [hadamard.py 第 764 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L764)

<a id="args-7b14f8fb7457c2"></a> `HadamardTransform.kernel`：`x_vals`，`cute.make_layout((tail_size, plan.copy_vecsize, rest_size))`。 [hadamard.py 第 777 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L777)

<a id="args-e7fbc610047130"></a> `RotaryKernel.kernel`：`sX`，`(tiler_mn[0], tiler_mn[1] // 2, self.tile_h)`。 [rotary.py 第 246 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L246)

<a id="args-557fa103b9740b"></a> `SSDKernel.__call__`：`cute.make_identity_layout(y.shape)`，`self.epi_tile`。 [ssd_kernel.py 第 540 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L540)

<a id="args-774c55205d6c88"></a> `SoftmaxRole.run`：`tScS.layout`，`cute.make_layout((128, 2))`。 [softmax.py 第 499 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L499)

<a id="args-a8eea4407e1407"></a> `SoftmaxRole.run`：`tStS.layout`，`cute.make_layout((128, 2))`。 [softmax.py 第 496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L496)

<a id="args-d1307f3c8af0c5"></a> `SoftmaxRole.run`：`tStS.layout`，`cute.make_layout((128, tilePlikeFP32))`。 [softmax.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L501)

<a id="args-a527c5b53df7b4"></a> `SoftmaxRole.step`：`tScS.layout`，`cute.make_layout((128, 2))`。 [softmax.py 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L182)

[返回cute.composition 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
