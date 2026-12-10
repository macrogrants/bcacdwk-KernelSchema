# cute.size · 调用时的参数与作用域（2）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-437225d27bdfeb"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`qk_tiled_mma.thr_id.shape`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 641 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L641)

<a id="args-9dc98f424989df"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`self.cluster_shape_mnk`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 767 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L767)

<a id="args-fe1f30270c15d3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tSrQ_slice`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1259 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1259)

<a id="args-af344bbc44fda3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdPrdO_slice`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1303 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1303)

<a id="args-3009b3bca2be78"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdQrKT_slice`，`mode=[2]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1402 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1402)

<a id="args-2a03307f86d717"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`qk_tiled_mma.thr_id.shape`。 [sm100_hd256_2cta_fmha_forward.py 第 489 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L489)

<a id="args-02700a898b438d"></a> `BlackwellFusedMultiHeadAttentionForward._compute_grid`：`o_shape[0]`。 [prefill.py 第 649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L649)

<a id="args-a9e75db2b5d4d2"></a> `BlackwellFusedMultiHeadAttentionForward._compute_grid`：`o_shape[2][0]`。 [prefill.py 第 650 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L650)

<a id="args-0b25e7fe4610fd"></a> `BlackwellFusedMultiHeadAttentionForward._compute_grid`：`o_shape[2][1]`。 [prefill.py 第 651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L651)

<a id="args-44909cbfdc5568"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：`tTMEM_LOADtO`，`mode=[1]`。 [sm100_hd256_2cta_fmha_forward.py 第 1831 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1831)

<a id="args-30d6894fceaa60"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：`tTMrO`。 [sm100_hd256_2cta_fmha_forward.py 第 1837 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1837)

<a id="args-dbab1b30872f8f"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tTMEM_LOADcO[None, 0, 0].shape`。 [sm100_hd256_2cta_fmha_forward.py 第 1757 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1757)

<a id="args-e663c1d72330d4"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tTMEM_LOADtO`，`mode=[1]`。 [sm100_hd256_2cta_fmha_forward.py 第 1763 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1763)

<a id="args-ae21f3d171169e"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tTMrO`，`mode=[0]`。 [sm100_hd256_2cta_fmha_forward.py 第 1767 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1767)

<a id="args-152962525a5da7"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`qk_tiled_mma.thr_id.shape`。 [sm100_hd256_2cta_fmha_forward.py 第 599 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L599)

<a id="args-3df2f4b5a17863"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`self.cluster_shape_mnk`。 [sm100_hd256_2cta_fmha_forward.py 第 691 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L691)

<a id="args-c186dc99dfd2eb"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tOrV_slice`，`mode=[2]`。 [sm100_hd256_2cta_fmha_forward.py 第 1151 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1151)

<a id="args-77bbc3d7dadb09"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tSrQ_slice`，`mode=[2]`。 [sm100_hd256_2cta_fmha_forward.py 第 1096 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1096)

<a id="args-c7cf2cf346e5f3"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tTMEM_LOADrS`。 [sm100_hd256_2cta_fmha_forward.py 第 1608 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1608)

<a id="args-fd53132767205c"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tTMEM_LOADrS_frg`，`mode=[0]`。 [sm100_hd256_2cta_fmha_forward.py 第 1676 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1676)

<a id="args-29c029e53eb479"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`pv_tiled_mma.thr_id.shape`。 [mla_decode_fp16.py 第 648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L648)

<a id="args-4070b5cac33899"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`qk_tiled_mma.thr_id.shape`。 [mla_decode_fp16.py 第 634 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L634)

<a id="args-624619d50f9c36"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._compute_grid`：`o_shape[2]`。 [mla_decode_fp16.py 第 3497 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3497)

<a id="args-55f6a727f1bfc2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._compute_grid`：`o_shape[3]`。 [mla_decode_fp16.py 第 3496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3496)

<a id="args-5037e3af07efeb"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：`tTR_rAcc`。 [mla_decode_fp16.py 第 3178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3178)

<a id="args-33b06789e691d2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`qk_params.tiled_mma_qk.thr_id`。 [mla_decode_fp16.py 第 1676 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1676)

<a id="args-ab8e892a220e8e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk`：`qk_params.tSrQ.shape[2]`。 [mla_decode_fp16.py 第 2225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2225)

<a id="args-b97ad4b552f96d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`：`tTR_rAcc`。 [mla_decode_fp16.py 第 3111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3111)

<a id="args-74f845026c9bb3"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tTR_rAcc`。 [mla_decode_fp16.py 第 2698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2698)

<a id="args-50d9eabcf5c77b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`tiled_mma_qk.thr_id.shape`。 [mla_decode_fp16.py 第 931 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L931)

<a id="args-54fbaa11cc33a5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`pv_tiled_mma.thr_id.shape`。 [mla_decode_fp8.py 第 745 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L745)

<a id="args-c0d4cc201c1536"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`qk_tiled_mma.thr_id.shape`。 [mla_decode_fp8.py 第 717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L717)

<a id="args-d4c80bd1b50e45"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._compute_grid`：`o_shape[2]`。 [mla_decode_fp8.py 第 3898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3898)

<a id="args-032f5b57bfeb8f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._compute_grid`：`o_shape[3]`。 [mla_decode_fp8.py 第 3897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3897)

<a id="args-e0d5ad7145dcb2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：`tTR_rAcc`。 [mla_decode_fp8.py 第 3604 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3604)

<a id="args-42654a2c9724d0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`qk_params.tiled_mma_qk.thr_id`。 [mla_decode_fp8.py 第 1831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1831)

<a id="args-4f8d85a82b58a9"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk`：`qk_params.tSrQ.shape[2]`。 [mla_decode_fp8.py 第 2355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2355)

<a id="args-8cad027d5be43c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`：`tTR_rAcc`。 [mla_decode_fp8.py 第 3537 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3537)

<a id="args-486f123d3cf71a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tTR_rAcc`。 [mla_decode_fp8.py 第 3046 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3046)

<a id="args-34e564099d99e6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`tiled_mma_qk.thr_id.shape`。 [mla_decode_fp8.py 第 1042 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1042)

<a id="args-bbeaede0d34a71"></a> `BlackwellMultiLatentAttentionForward._compute_grid`：`o_shape[2]`。 [mla_decode.py 第 724 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L724)

<a id="args-d50ff755fb1bc9"></a> `BlackwellMultiLatentAttentionForward._compute_grid`：`o_shape[3]`。 [mla_decode.py 第 723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L723)

<a id="args-007da249d20880"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`tiled_mma_qk.thr_id.shape`。 [mla_decode.py 第 358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L358)

<a id="args-851b03904f5a8e"></a> `BlackwellMultiLatentAttentionForwardFP8._compute_grid`：`o_shape[2]`。 [mla_decode_fp8.py 第 742 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L742)

<a id="args-21ee5437332756"></a> `BlackwellMultiLatentAttentionForwardFP8._compute_grid`：`o_shape[3]`。 [mla_decode_fp8.py 第 741 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L741)

<a id="args-edd0681dab6739"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`：`tiled_mma_qk.thr_id.shape`。 [mla_decode_fp8.py 第 362 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L362)

<a id="args-c11bf8bea47b2c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`tiled_mma.thr_id.shape`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L855)

<a id="args-cc755c70552f6b"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[1]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L639)

<a id="args-963745c721762b"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`：`self.epi_tile[1]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 720 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L720)

<a id="args-7d33006bdea38a"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`：`tiled_mma.shape_mnk`，`mode=[2]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L577)

<a id="args-fb280eccc4fc20"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`：`tiled_mma.thr_id.shape`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 604 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L604)

<a id="args-185b426e412fff"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cluster_layout_vmnk`，`mode=[0]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1235)

<a id="args-be50d760b7c068"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`gA_mkl`，`mode=[3]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1385 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1385)

<a id="args-d523f767dd90dc"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCrA`，`mode=[2]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2300)

<a id="args-41c3d3ca9ed48f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCrSFC`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2804)

<a id="args-a5167a7cedebb1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tTR_rAcc_up`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2621)

<a id="args-17f8b9d29b7310"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tTR_tAcc.shape`，`mode=[3]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2574 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2574)

<a id="args-9551e18d52ef3d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tiled_mma.thr_id.shape`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1183)

<a id="args-6ffb1f31fb660d"></a> `BoundMMASm100.num_k_blocks`：`self.frag_A`，`mode=[2]`。 [tensor_spec.py 第 597 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L597)

<a id="args-8a012a12cdc44b"></a> `BoundMMASm100.t2r_C`：`self.tiled_mma.thr_id.shape`。 [tensor_spec.py 第 639 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L639)

<a id="args-1fe972c0bff3d5"></a> `BoundMMASm100.t2r_C`：`tAcc.shape`，`mode=[0]`。 [tensor_spec.py 第 638 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L638)

<a id="args-13f02442301568"></a> `CPDeltaRuleFixupSm90.__call__`：`state_tma_layout`。 [delta_rule_cp_sm90.py 第 2046 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2046)

<a id="args-2606d79a871dba"></a> `CPDeltaRuleFixupSm90.__call__`：`transfer_tma_layout`。 [delta_rule_cp_sm90.py 第 2045 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2045)

<a id="args-24f5368619bcbe"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`k_tma_layout_ds`。 [delta_rule_cp_sm90.py 第 1231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1231)

<a id="args-198375910191c9"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`t_tma_layout`。 [delta_rule_cp_sm90.py 第 1233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1233)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
