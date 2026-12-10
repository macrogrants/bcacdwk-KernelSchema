# cute.ceil_div · 调用时的参数与作用域（2）

向上取整的商计算 tile/block 数，最后一块可能不满。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-d6ca67121ffbb2"></a> `FFPAAttnSm80SplitDPersistQ.__call__`：`mQ.shape[0]`，`self.tile_m`。 [_fwd_generic_sm80.py 第 1242 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1242)

<a id="args-e6cc47d7260734"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`mQ.shape[0]`，`self.tile_m`。 [_fwd_generic_sm80.py 第 1322 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1322)

<a id="args-ae32db548eaadf"></a> `FlashAttentionBackwardPostprocess.__call__`：`mdQ.shape[0]`，`self.tile_m`。 [flash_bwd_postprocess.py 第 242 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L242)

<a id="args-730aedf50038f5"></a> `FlashAttentionBackwardPostprocess.__call__`：`mdQ.shape[1]`，`self.tile_m`。 [flash_bwd_postprocess.py 第 247 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L247)

<a id="args-f25c58f09d0fac"></a> `FlashAttentionBackwardPreprocess.__call__`：`mO.shape[0]`，`self.tile_m`。 [flash_bwd_preprocess.py 第 242 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L242)

<a id="args-3d4cd7508a0017"></a> `FlashAttentionBackwardPreprocess.__call__`：`mO.shape[1]`，`self.tile_m`。 [flash_bwd_preprocess.py 第 183 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L183)

<a id="args-0e074a1cad5643"></a> `FlashAttentionBackwardSm100.__call__`：`cute.size(mK.shape[0])`，`self.cta_tiler[0]`。 [flash_bwd_sm100.py 第 711 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L711)

<a id="args-5dea90441f8db3"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`seqlen.seqlen_q`，`self.tile_m`。 [flash_bwd_sm100.py 第 3703 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3703)

<a id="args-29cf813bd2774b"></a> `FlashAttentionBackwardSm80.__call__`：`mK.shape[1]`，`self.n_block_size`。 [flash_bwd.py 第 422 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L422)

<a id="args-a8d967e9054366"></a> `FlashAttentionBackwardSm80.kernel`：`seqlen.seqlen_q`，`self.m_block_size`。 [flash_bwd.py 第 543 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L543)

<a id="args-ad797e5a95372e"></a> `FlashAttentionBackwardSm90.__call__`：`cute.size(mK.shape[0])`，`self.tile_n`。 [flash_bwd_sm90.py 第 520 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L520)

<a id="args-eddb6f00139e4b"></a> `FlashAttentionBackwardSm90.dQaccum_store`：`seqlen.seqlen_q`，`self.tile_m`。 [flash_bwd_sm90.py 第 1913 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1913)

<a id="args-c54c3084aeaea4"></a> `FlashAttentionForwardCombine.__call__`：`self.head_dim`，`self.k_block_size`。 [flash_fwd_combine.py 第 292 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L292)

<a id="args-78b84cc5532610"></a> `FlashAttentionForwardCombine.__call__`：`seqlen * num_head`，`self.tile_m`。 [flash_fwd_combine.py 第 291 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L291)

<a id="args-353e1b31111605"></a> `FlashAttentionForwardSm100.__call__`：`cute.size(mQ.shape[0])`，`_num_block_divisor`。 [flash_fwd_sm100.py 第 644 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L644)

<a id="args-4a144b3884a2b1"></a> `FlashAttentionForwardSm100.__call__`：`cute.size(mQ.shape[0])`，`self.cta_tiler[0]`。 [flash_fwd_sm100.py 第 689 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L689)

<a id="args-e4da2bbb31aa36"></a> `FlashAttentionForwardSm100Simple.__call__`：`cute.size(mQ.shape[0])`，`self.cta_tiler[0]`。 [flash_fwd_sm100_trace.py 第 476 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L476)

<a id="args-aa9f593af65ccc"></a> `FlashAttentionForwardSm80.__call__`：`mQ.shape[0]`，`self.tile_m`。 [flash_fwd.py 第 688 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L688)

<a id="args-4304a5f806e5fe"></a> `FlashAttentionForwardSm90.__call__`：`cute.size(mQ.shape[0])`，`self.tile_m`。 [flash_fwd_sm90.py 第 324 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L324)

<a id="args-dcabf2cf743fbb"></a> `FlashAttentionMLAForwardSm100.__call__`：`cute.size(mQv.shape[0])`，`self.cluster_tile_m`。 [flash_fwd_mla_sm100.py 第 646 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L646)

<a id="args-6716be1d2b0f82"></a> `FlashAttentionMLAForwardSm100.load`：`num_n_blocks`，`self.num_stages_S`。 [flash_fwd_mla_sm100.py 第 1905 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1905)

<a id="args-db1f84010e4ba3"></a> `FlashAttentionMLAForwardSm100.mma`：`num_n_blocks`，`self.num_stages_S`。 [flash_fwd_mla_sm100.py 第 2314 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2314)

<a id="args-de9d260948f18a"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`num_masked_n_blocks`，`self.num_stages_S`。 [flash_fwd_mla_sm100.py 第 2686 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2686)

<a id="args-db29bf137c1831"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`num_n_blocks`，`self.num_stages_S`。 [flash_fwd_mla_sm100.py 第 2584 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2584)

<a id="args-ddac4739a685a5"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`cute.size(mdO.shape[0])`，`self.tile_m`。 [flash_bwd_mla_sm100.py 第 561 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L561)

<a id="args-795be7b15d6b93"></a> `FusedAddRMSNormKernel.__call__`：`M`，`self.rows_per_block`。 [fused_add_rmsnorm.py 第 210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L210)

<a id="args-d326612efe0864"></a> `FusedAddRMSNormQuantKernel.__call__`：`M`，`self.rows_per_block`。 [fused_add_rmsnorm.py 第 525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L525)

<a id="args-1e37ce3a005cf4"></a> `GatedDeltaNetChunkedKernel.kernel`：`seqlen_b`，`self.b_t`。 [gated_delta_net_chunked.py 第 1178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1178)

<a id="args-22a5b6f6d1d239"></a> `GemmBase.get_scheduler_arguments`：`cute.size(mA, mode=[0])`，`self.cta_tile_shape_mnk[0]`。 [gemm_base.py 第 312 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L312)

<a id="args-b03c5f8e2a8a7b"></a> `GemmBase.get_scheduler_arguments`：`cute.size(mB, mode=[0])`，`self.cta_tile_shape_mnk[1]`。 [gemm_base.py 第 313 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L313)

<a id="args-c06e0d018c3861"></a> `GemmSm100.__call__`：`tma_tensor_sfb.shape[0][1]`，`4`。 [gemm_sm100.py 第 689 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L689)

<a id="args-de0d45939a4d66"></a> `GemmSm100._setup_attributes`：`self.cta_tile_shape_mnk[0]`，`128`。 [gemm_sm100.py 第 503 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L503)

<a id="args-5ac7321dbf7ed3"></a> `GemmSm100._setup_attributes`：`self.cta_tile_shape_mnk[1]`，`128`。 [gemm_sm100.py 第 504 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L504)

<a id="args-5c9a7bbfa881f9"></a> `GemmSm100.kernel`：`k_len`，`self.mma_tiler[2]`。 [gemm_sm100.py 第 1486 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1486)

<a id="args-c03549216f0546"></a> `GemmSm100.kernel`：`len_k`，`self.cta_tile_shape_mnk[2]`。 [gemm_sm100.py 第 1218 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1218)

<a id="args-fbe21df7b7633b"></a> `GemmSm100.kernel`：`len_k`，`tile_K`。 [gemm_sm100.py 第 1329 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1329)

<a id="args-1cc641a123ded6"></a> `GemmSm120.kernel`：`cute.size(mA_mkl, mode=[1])`，`self.cta_tile_shape_mnk[2]`。 [gemm_sm120.py 第 399 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L399)

<a id="args-1ba96a423a5e4a"></a> `GemmSm120.kernel`：`len_k`，`self.cta_tile_shape_mnk[2]`。 [gemm_sm120.py 第 328 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L328)

<a id="args-473d17b63e3203"></a> `GemmSm120.kernel`：`self.cta_tile_shape_mnk[:2]`，`self.epi_tile`。 [gemm_sm120.py 第 402 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L402)

<a id="args-5a7d4832e5a684"></a> `GemmSm90._setup_attributes`：`self.cta_tile_shape_mnk[:2]`，`self.epi_tile`。 [gemm_sm90.py 第 326 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L326)

<a id="args-9d9060d50a7259"></a> `GemmSm90.epi_retile_acc`：`acc_reshaped.shape[1:]`，`self.epi_tile_shape`。 [gemm_sm90.py 第 1132 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1132)

<a id="args-cc626138eae7f4"></a> `GemmSm90.kernel`：`cute.size(mA_mkl, mode=[1])`，`self.cta_tile_shape_mnk[2]`。 [gemm_sm90.py 第 791 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L791)

<a id="args-38b65cd4098064"></a> `GemmSm90.kernel`：`len_k`，`self.cta_tile_shape_mnk[2]`。 [gemm_sm90.py 第 728 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L728)

<a id="args-3be09097d5798c"></a> `GroupedQueryAttentionDecode.__call__`：`mQ_nkl.shape[0]`，`(blk_tile_h, blk_tile_p)`。 [gqa_decode.py 第 437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L437)

<a id="args-f9b30c67a6a6d3"></a> `GroupedQueryAttentionDecode.decode`：`blk_tile_d`，`mma_tile_k`。 [gqa_decode.py 第 557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L557)

<a id="args-69644e7a5bf04f"></a> `GroupedQueryAttentionDecode.decode`：`blk_tile_d`，`mma_tile_m`。 [gqa_decode.py 第 556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L556)

<a id="args-671163f116cd22"></a> `GroupedQueryAttentionDecode.decode`：`mQ.shape[0]`，`blk_tile_hp`。 [gqa_decode.py 第 619 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L619)

<a id="args-c5074f66dfc4c1"></a> `GroupedQueryAttentionDecode.decode`：`seqlen`，`blk_tile_s`。 [gqa_decode.py 第 626 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L626)

<a id="args-ecbfc8678a8e7c"></a> `GroupedQueryAttentionDecode.decode`：`tiles_s - kv_split_idx`，`kv_splits`。 [gqa_decode.py 第 627 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L627)

<a id="args-b568d4f9033e3d"></a> `GroupedQueryAttentionDecode.launch_reduction`：`d`，`d_per_blk`。 [gqa_decode.py 第 1848 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1848)

<a id="args-4f69f51ba80a03"></a> `GroupedQueryAttentionDecodePaged.__call__`：`mQ_nkl.shape[0]`，`(blk_tile_h, blk_tile_p)`。 [gqa_decode_paged.py 第 427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L427)

<a id="args-cd73484f462dc4"></a> `GroupedQueryAttentionDecodePaged.decode`：`blk_tile_d`，`mma_tile_k`。 [gqa_decode_paged.py 第 561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L561)

<a id="args-146f3dfe874936"></a> `GroupedQueryAttentionDecodePaged.decode`：`blk_tile_d`，`mma_tile_m`。 [gqa_decode_paged.py 第 560 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L560)

<a id="args-04d4cbac3963cd"></a> `GroupedQueryAttentionDecodePaged.decode`：`mQ.shape[0]`，`blk_tile_hp`。 [gqa_decode_paged.py 第 631 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L631)

<a id="args-30dd36fdd1f134"></a> `GroupedQueryAttentionDecodePaged.decode`：`seqlen`，`blk_tile_s`。 [gqa_decode_paged.py 第 922 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L922)

<a id="args-3a2919699070e4"></a> `GroupedQueryAttentionDecodePaged.decode`：`seqlen`，`page_size`。 [gqa_decode_paged.py 第 916 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L916)

<a id="args-3a3c1721d42384"></a> `GroupedQueryAttentionDecodePaged.decode`：`tiles_s - kv_split_idx`，`kv_splits`。 [gqa_decode_paged.py 第 923 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L923)

<a id="args-f336e9b4047a46"></a> `HadamardTransform.__call__`：`mX.shape[0]`，`plan.rows_per_block`。 [hadamard.py 第 666 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L666)

<a id="args-7c6daedba39280"></a> `HadamardTransform.kernel`：`nblocks_m - block_row`，`num_cta`。 [hadamard.py 第 735 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L735)

<a id="args-27b0a3a6cf8911"></a> `HadamardTransform.kernel`：`num_rows`，`plan.rows_per_block`。 [hadamard.py 第 728 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L728)

<a id="args-bf9ada2aeb5664"></a> `MLAComputeRole._get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_compute.py 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L103)

<a id="args-75f30b11b58673"></a> `MLAComputeRole._get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_compute.py 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L104)

<a id="args-0b034a57bf721a"></a> `MLAComputeRole.run`：`compute_common_params.K`，`self.mma_qk_tiler[1]`。 [mla_compute.py 第 532 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L532)

<a id="args-49b00c8c851127"></a> `MLACorrectionRole._get_k_tile_count`：`K`，`self.mma_qk_tiler[1]`。 [mla_correction.py 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L92)

<a id="args-07b16ea9aabb5f"></a> `MLACorrectionRole._get_k_tile_count`：`k_tile_total`，`split_kv`。 [mla_correction.py 第 93 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L93)

[返回cute.ceil_div 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
