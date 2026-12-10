# cute.ceil_div · 调用时的参数与作用域（1）

向上取整的商计算 tile/block 数，最后一块可能不满。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-76bdc6afa494b5"></a> `AddRMSNormFP4QuantKernel.__call__`：`M`，`self.rows_per_block`。 [add_rmsnorm_fp4quant.py 第 329 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L329)

<a id="args-de4e415bfeab84"></a> `AttentionMask.apply_mask_mod_sm100_vector`：`ncol`，`vec_size`。 [mask.py 第 527 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L527)

<a id="args-334c71e504dcac"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`K_val`，`self.cta_tiler[1]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 719 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L719)

<a id="args-08eb0fdd78005e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._compute_bwd_grid`：`K`，`block_k`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3176 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3176)

<a id="args-becd8937114ab0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._compute_sum_OdO_grid`：`cute.size(problem_shape[0])`，`block_q`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3162 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3162)

<a id="args-19ee11d73f5a04"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_Q_block_min_max`：`(blk_coord_k_for_max + 1) * self.tile_shape_K + seq_Q - seq_K + self.window_size_left`，`self.tile_shape_Q`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1724 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1724)

<a id="args-2d24a8a71fa4a8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_Q_block_min_max`：`seq_Q`，`self.tile_shape_Q`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1719 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1719)

<a id="args-62ee4804d433d0"></a> `BlackwellFusedMultiHeadAttentionForward._compute_grid`：`cute.size(o_shape[0])`，`cta_tiler[0]`。 [prefill.py 第 649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L649)

<a id="args-916a94f4168fec"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.compute`：`common_params.K`，`self.mma_qk_tiler[1]`。 [mla_decode_fp16.py 第 2364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2364)

<a id="args-b277ef7e2363c1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_decode_fp16.py 第 1553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1553)

<a id="args-997fc54c4df696"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_decode_fp16.py 第 1557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1557)

<a id="args-993f1cde3e4a5b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table`：`page_per_tile`，`self.threads_per_warp`。 [mla_decode_fp16.py 第 1592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1592)

<a id="args-372fb4a51bd390"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`MAX_SPLITS`，`self.threads_per_warp`。 [mla_decode_fp16.py 第 1425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1425)

<a id="args-dea1be0c1e8389"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`cache_seqs[blk_coord[2]]`，`self.mma_qk_tiler[1]`。 [mla_decode_fp16.py 第 1409 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1409)

<a id="args-85a4c6ec48a94b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`k_tile_total`，`k_tile_per_cta`。 [mla_decode_fp16.py 第 1411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1411)

<a id="args-8cbffeca2698d6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`k_tile_total`，`local_split_kv`。 [mla_decode_fp16.py 第 1410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1410)

<a id="args-ebcef9407cc48d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`self.latent_dim`，`self.threads_per_warp * self.num_compute_warps`。 [mla_decode_fp16.py 第 1471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1471)

<a id="args-9afb72bc450aea"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`：`common_params.K`，`self.mma_qk_tiler[1]`。 [mla_decode_fp8.py 第 2519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2519)

<a id="args-3d16e79340037c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_decode_fp8.py 第 1783 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1783)

<a id="args-5fbbbab8b90376"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_decode_fp8.py 第 1787 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1787)

<a id="args-f12c40c8d8a4e2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`MAX_SPLITS`，`self.threads_per_warp`。 [mla_decode_fp8.py 第 1655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1655)

<a id="args-108c924d180005"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`cache_seqs[blk_coord[2]]`，`self.mma_qk_tiler[1]`。 [mla_decode_fp8.py 第 1639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1639)

<a id="args-7c29a266ff9995"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`k_tile_total`，`k_tile_per_cta`。 [mla_decode_fp8.py 第 1641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1641)

<a id="args-e7d0bdbc86f70f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`k_tile_total`，`local_split_kv`。 [mla_decode_fp8.py 第 1640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1640)

<a id="args-e0bd736bb4dc10"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`self.latent_dim`，`self.threads_per_warp * self.num_compute_warps`。 [mla_decode_fp8.py 第 1701 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1701)

<a id="args-bd05e4e094d8a9"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`MAX_SPLITS`，`self.schedule.threads_per_warp`。 [mla_decode.py 第 648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L648)

<a id="args-423c733a3988ee"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`cache_seqs[blk_coord[2]]`，`self.config.mma_qk_tiler[1]`。 [mla_decode.py 第 632 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L632)

<a id="args-51ea67513c1b04"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`k_tile_total`，`k_tile_per_cta`。 [mla_decode.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L636)

<a id="args-fe17bd304b9269"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`k_tile_total`，`local_split_kv`。 [mla_decode.py 第 635 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L635)

<a id="args-bfb8e970c15dae"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`self.config.latent_dim`，`self.schedule.threads_per_warp * self.config.num_compute_warps`。 [mla_decode.py 第 684 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L684)

<a id="args-21822eedf35cc0"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`MAX_SPLITS`，`self.schedule.threads_per_warp`。 [mla_decode_fp8.py 第 667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L667)

<a id="args-dd9ed8447f64c4"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`cache_seqs[blk_coord[2]]`，`self.config.mma_qk_tiler[1]`。 [mla_decode_fp8.py 第 651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L651)

<a id="args-925284f4c87752"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`k_tile_total`，`k_tile_per_cta`。 [mla_decode_fp8.py 第 655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L655)

<a id="args-98bb6ca9e61c19"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`k_tile_total`，`local_split_kv`。 [mla_decode_fp8.py 第 654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L654)

<a id="args-8f852f5570d028"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`self.config.latent_dim`，`self.schedule.threads_per_warp * self.config.num_compute_warps`。 [mla_decode_fp8.py 第 702 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L702)

<a id="args-63735f1fe25255"></a> `BlockInfo.get_m_block_min_max`：`m_idx_left`，`self.tile_m`。 [block_info.py 第 70 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L70)

<a id="args-8ca987d3713c57"></a> `BlockInfo.get_m_block_min_max`：`seqlen_info.seqlen_q`，`self.tile_m`。 [block_info.py 第 59 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L59)

<a id="args-c451c35e896724"></a> `BlockInfo.get_n_block_k_new_min_max`：`idx_k_new_max`，`self.tile_n`。 [block_info.py 第 98 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L98)

<a id="args-125f14e50f7b0e"></a> `BlockInfo.get_n_block_max_for_m_block`：`m_idx_max`，`self.qhead_per_kvhead_packgqa`。 [block_info.py 第 151 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L151)

<a id="args-207309fb546a3c"></a> `BlockInfo.get_n_block_max_for_m_block`：`n_idx_right`，`self.tile_n`。 [block_info.py 第 155 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L155)

<a id="args-20427914ae0a55"></a> `BlockInfo.get_n_block_max_for_m_block`：`seqlen_info.seqlen_k`，`self.tile_n`。 [block_info.py 第 147 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L147)

<a id="args-9c2de90ebe4bb8"></a> `BlockInfo.get_n_block_min_before_local_mask`：`m_idx_max`，`self.qhead_per_kvhead_packgqa`。 [block_info.py 第 136 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L136)

<a id="args-43c5ca345324f5"></a> `BlockInfo.get_n_block_min_before_local_mask`：`n_idx_left`，`self.tile_n`。 [block_info.py 第 139 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L139)

<a id="args-29a1106b02ee86"></a> `BlockInfo.get_n_block_min_max`：`m_idx_max`，`self.qhead_per_kvhead_packgqa`。 [block_info.py 第 35 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L35)

<a id="args-3bf5a70084fbb9"></a> `BlockInfo.get_n_block_min_max`：`n_idx_right`，`self.tile_n`。 [block_info.py 第 38 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L38)

<a id="args-3e477a3c1e79b6"></a> `BlockInfo.get_n_block_min_max`：`seqlen_info.seqlen_k`，`self.tile_n`。 [block_info.py 第 31 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_info.py#L31)

<a id="args-ab60c9718c1690"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`tma_tensor_sfb.shape[0][1]`，`4`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 892 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L892)

<a id="args-8a2b7fca6a3b28"></a> `CrossEntropy.__call__`：`mX.shape[0]`，`tiler_mn[0]`。 [cross_entropy.py 第 107 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L107)

<a id="args-dfea03e35086a0"></a> `CrossEntropyBackward.__call__`：`mX.shape[0]`，`tiler_mn[0]`。 [cross_entropy.py 第 455 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L455)

<a id="args-05c6d1977b4886"></a> `CrossEntropyBackward.__call__`：`mX.shape[1]`，`tiler_mn[1]`。 [cross_entropy.py 第 456 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L456)

<a id="args-b53b46ee5011df"></a> `CrossEntropyBackward._get_tiled_copy`：`N // vecsize`，`threads_per_row`。 [cross_entropy.py 第 412 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L412)

<a id="args-e9aaa7715dd580"></a> `DenseGemmKernel._compute_grid`：`c.layout.shape[0]`，`cta_tile_shape_mnk[0]`。 [dense_gemm.py 第 1242 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1242)

<a id="args-69ee0fac842089"></a> `DenseGemmKernel._compute_grid`：`c.layout.shape[1]`，`cta_tile_shape_mnk[1]`。 [dense_gemm.py 第 1243 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1243)

<a id="args-81ba76bc8c93a5"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.__call__`：`seqlen_k`，`self.tile_n`。 [_dkdv_generic_sm80.py 第 256 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L256)

<a id="args-18555c82a1d02d"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`seqlen_q`，`self.tile_m`。 [_dkdv_generic_sm80.py 第 316 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L316)

<a id="args-cc4d46edcbc776"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`cute.size(mK.shape[0])`，`self.tile_n`。 [_dkdv_d512_sm90.py 第 423 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L423)

<a id="args-a34398930ed40b"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`cute.size(mK.shape[0])`，`self.tile_n`。 [_dkdv_d384_sm90.py 第 579 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L579)

<a id="args-090b41acf692c5"></a> `FFPAAttnBwdDQSm80SplitDGeneric.__call__`：`seqlen_q`，`self.tile_m`。 [_dq_generic_sm80.py 第 235 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L235)

<a id="args-6d17b0102faa51"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`seqlen_k`，`self.tile_n`。 [_dq_generic_sm80.py 第 294 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L294)

<a id="args-f393834db8b046"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`cute.size(mQ.shape[0])`，`self.tile_m`。 [_dq_d512_sm90.py 第 434 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L434)

<a id="args-4386c1333f82ca"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`cute.size(mQ.shape[0])`，`self.tile_m`。 [_dq_d384_sm90.py 第 509 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L509)

<a id="args-3eb35f69f7700d"></a> `FFPAAttnBwdPreprocess.__call__`：`mO.shape[1]`，`self.tile_m`。 [_bwd_preprocess.py 第 190 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L190)

<a id="args-b1d3e9da1fa280"></a> `FFPAAttnFwdSm80SplitD.__call__`：`mQ.shape[0]`，`self.tile_m`。 [_fwd_generic_sm80.py 第 349 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L349)

<a id="args-1b3db96de703f9"></a> `FFPAAttnFwdSm80SplitD.kernel`：`mQ.shape[0]`，`self.tile_m`。 [_fwd_generic_sm80.py 第 429 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L429)

<a id="args-c2587c5b6581a6"></a> `FFPAAttnFwdSm90SplitD.__call__`：`cute.size(mQ.shape[0])`，`self.tile_m`。 [_fwd_d512_sm90.py 第 494 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L494)

[返回cute.ceil_div 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
