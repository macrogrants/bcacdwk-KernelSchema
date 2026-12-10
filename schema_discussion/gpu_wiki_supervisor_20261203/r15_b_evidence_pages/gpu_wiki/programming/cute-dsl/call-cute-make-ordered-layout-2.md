# cute.make_ordered_layout · 调用时的参数与作用域（2）

按显式 mode 顺序推导紧凑 stride。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b7d0be3fa80187"></a> `GroupedQueryAttentionDecode.decode`：`tCtS_shape`，`order=((2, 0), 3, 1, 4, 5)`。 [gqa_decode.py 第 796 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L796)

<a id="args-53d7ab021bbc04"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`(dsmem_store_threads, dsmem_store_values)`，`order=(1, 0)`。 [gqa_decode.py 第 1716 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1716)

<a id="args-e62dddf0322fa5"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`(thr_per_blk, d_per_thr)`，`order=(1, 0)`。 [gqa_decode.py 第 1917 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1917)

<a id="args-2a9bf275d9d709"></a> `GroupedQueryAttentionDecodePaged.decode`：`(pages_s, 1)`，`order=(1, 0)`。 [gqa_decode_paged.py 第 1016 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1016)

<a id="args-dc1eb6cb22f4c8"></a> `GroupedQueryAttentionDecodePaged.decode`：`tCtS_shape`，`order=((2, 0), 3, 1, 4, 5)`。 [gqa_decode_paged.py 第 853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L853)

<a id="args-dc09d4a20fbc06"></a> `HadamardTransform.kernel`：`(plan.threads_per_transform * plan.ept, plan.rows_per_block)`，`order=(0, 1)`。 [hadamard.py 第 717 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L717)

<a id="args-cc2327d8e55656"></a> `HadamardTransform.kernel`：`tiler_mn`，`order=(1, 0)`。 [hadamard.py 第 708 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L708)

<a id="args-ede6da7c553d3c"></a> `LinearAttentionChunkwiseDecay.kernel`：`(o_thr_dim0, o_thr_dim1)`，`order=(0, 1)`。 [lightning_attn_sm100.py 第 2008 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2008)

<a id="args-bb08fa8afa455f"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`(self._l, row_size)`，`order=(1, 0)`。 [grouped_gemm_masked_blackwell.py 第 3026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3026)

<a id="args-b99801053aecf4"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`(self._l,)`，`order=(0,)`。 [grouped_gemm_masked_blackwell.py 第 3115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3115)

<a id="args-ca130910738c2a"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`(self._m, self._k, self._l)`，`order=(0, 1, 2) if self._a_major == 'm' else (1, 0, 2)`。 [grouped_gemm_masked_blackwell.py 第 3003 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3003)

<a id="args-80c5ac064467ed"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`(self._m, self._n, self._l)`，`order=(0, 1, 2) if self._c_major == 'm' else (1, 0, 2)`。 [grouped_gemm_masked_blackwell.py 第 3017 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3017)

<a id="args-ddce4ecf4b3b42"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`(self._n, self._k, self._l)`，`order=(0, 1, 2) if self._b_major == 'n' else (1, 0, 2)`。 [grouped_gemm_masked_blackwell.py 第 3010 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3010)

<a id="args-0bbb2f3ba0701d"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`(self._num_ranks,)`，`order=(0,)`。 [grouped_gemm_masked_blackwell.py 第 3047 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3047)

<a id="args-933f0d63387250"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`(self._num_sms,)`，`order=(0,)`。 [grouped_gemm_masked_blackwell.py 第 3056 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3056)

<a id="args-147e6c65c233a6"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`mma_shape_a`，`order=mma_permute_order`。 [grouped_gemm_masked_blackwell.py 第 3098 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3098)

<a id="args-b3421b8c7e784b"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`mma_shape_b`，`order=mma_permute_order`。 [grouped_gemm_masked_blackwell.py 第 3105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3105)

<a id="args-e4b97ee0a1b82e"></a> `PagedKVManager.create`：`(num_threads // gmem_threads_per_row, gmem_threads_per_row)`，`order=(1, 0)`。 [paged_kv.py 第 82 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L82)

<a id="args-235f3bcf1855f5"></a> `QKRMSNormKernel.kernel`：`(rows_per_block, self.cols_per_tile)`，`order=(1, 0)`。 [rmsnorm.py 第 551 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L551)

<a id="args-a767cd8a4330f8"></a> `RMSNorm.kernel`：`tiler_mn`，`order=(1, 0)`。 [rmsnorm.py 第 167 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L167)

<a id="args-e704584bbb2170"></a> `RMSNormBackward.__call__`：`tiler_mn`，`order=(1, 0)`。 [rmsnorm.py 第 656 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L656)

<a id="args-e4dad4fbe057ca"></a> `RMSNormBackward.kernel`：`(tiler_mn[0], tiler_mn[1], n_smem_stages)`，`order=(1, 0, 2)`。 [rmsnorm.py 第 737 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L737)

<a id="args-891896ef9c6c7e"></a> `RMSNormBackward.kernel`：`tiler_mn`，`order=(1, 0)`。 [rmsnorm.py 第 1072 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1072)

<a id="args-e7ea7033e19b43"></a> `RMSNormFP4QuantKernel.kernel`：`tiler_mn`，`order=(1, 0)`。 [rmsnorm_fp4quant.py 第 364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L364)

<a id="args-1f7bee9b4b169d"></a> `RMSNormKernel.kernel`：`tiler_mn`，`order=(1, 0)`。 [rmsnorm.py 第 272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L272)

<a id="args-ad4a58f59412c9"></a> `RMSNormQuantKernel.kernel`：`tiler_mn`，`order=(1, 0)`。 [rmsnorm.py 第 831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L831)

<a id="args-4c580eba85f6dc"></a> `ReductionBase._get_reduction_buffer_layout`：`(num_warps // warps_per_row, (warps_per_row, cluster_n), self.stage)`，`order=(1, 0, 2)`。 [reduction_base.py 第 59 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L59)

<a id="args-f8ae78f34cfcf6"></a> `RotaryKernel.kernel`：`tiler_mnh`，`order=(1, 0, 2)`。 [rotary.py 第 156 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L156)

<a id="args-b19b174f505207"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(32, 4, m // 128, 4, scale_k // 4, 1)`，`order=(2, 1, 4, 0, 3, 5)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2723)

<a id="args-dcf9931ccdcfa9"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(32, 4, n // 128, 4, scale_k // 4, l)`，`order=(2, 1, 4, 0, 3, 5)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2729 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2729)

<a id="args-3bd5b2d2273ddc"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(m, k, 1)`，`order=(1, 0, 2)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2716 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2716)

<a id="args-8aeafef23e33b7"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(n, k, l)`，`order=(1, 0, 2)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2719 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2719)

<a id="args-7073660111b995"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(num_tokens, n, 1)`，`order=(1, 0, 2)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2734 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2734)

<a id="args-36ca46828d178e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(num_tokens, top_k)`，`order=(1, 0)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2752 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2752)

<a id="args-e0cf87f5b94d79"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`(32, 4, sf_m, 4, sf_k, l)`，`order=(2, 1, 4, 0, 3, 5)`。 [dense_blockscaled_gemm_sm100.py 第 2190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2190)

<a id="args-de2d3f19d49d54"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`(32, 4, sf_n, 4, sf_k, l)`，`order=(2, 1, 4, 0, 3, 5)`。 [dense_blockscaled_gemm_sm100.py 第 2197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2197)

<a id="args-ed94a7bec167c5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`(m, k, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm100.py 第 2169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2169)

<a id="args-1dc4c2270409ed"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`(m, n, l)`，`order=(0, 1, 2)`。 [dense_blockscaled_gemm_sm100.py 第 2179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2179)

<a id="args-5e9095576c14bd"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`(m, n, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm100.py 第 2184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2184)

<a id="args-4179721c7aaabd"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`(n, k, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm100.py 第 2173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2173)

<a id="args-82d9ac4de67b7d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`(32, 4, sf_m, 4, sf_k, l)`，`order=(2, 1, 4, 0, 3, 5)`。 [dense_blockscaled_gemm_sm103.py 第 2545 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2545)

<a id="args-f1016f6a5e3de3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`(32, 4, sf_n, 4, sf_k, l)`，`order=(2, 1, 4, 0, 3, 5)`。 [dense_blockscaled_gemm_sm103.py 第 2552 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2552)

<a id="args-f5623e1d510c07"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`(m, k, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm103.py 第 2521 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2521)

<a id="args-8a74a7220f9f8a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`(m, n, l)`，`order=(0, 1, 2)`。 [dense_blockscaled_gemm_sm103.py 第 2535 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2535)

<a id="args-5425ceeef9f5d2"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`(m, n, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm103.py 第 2540 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2540)

<a id="args-820e31aa4b8754"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`(n, k, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm103.py 第 2526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2526)

<a id="args-03b985c057681d"></a> `Softmax.kernel`：`tiler_mn`，`order=(1, 0)`。 [softmax.py 第 109 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L109)

<a id="args-73bb4154ebb1c2"></a> `SoftmaxBackward.kernel`：`tiler_mn`，`order=(1, 0)`。 [softmax.py 第 299 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L299)

<a id="args-430d54b9fa0ee6"></a> `TopKBackward.kernel`：`tiler_mn`，`order=(1, 0)`。 [topk.py 第 366 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L366)

<a id="args-6f4e4a87608789"></a> `_FullyFusedDeltaRuleSm120.maybe_store_checkpoint`：`(self.D, self.D, num_sab_heads, total_checkpoints)`，`order=(0, 1, 2, 3)`。 [delta_rule_sm120.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L672)

<a id="args-fb7de65347d680"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`(self.D, self.D, num_sab_heads, num_seqs)`，`order=(0, 1, 2, 3)`。 [delta_rule_sm120.py 第 1232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1232)

<a id="args-c3bef61d1b4ec4"></a> `_FullyFusedDeltaRuleSm90.maybe_store_checkpoint`：`(self.D, self.D, num_sab_heads, total_checkpoints)`，`order=(0, 1, 2, 3)`。 [delta_rule_sm90.py 第 668 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L668)

<a id="args-af1d97c58fd065"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`(self.D, self.D, num_sab_heads, num_seqs)`，`order=(0, 1, 2, 3)`。 [delta_rule_sm90.py 第 1197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1197)

<a id="args-b58bf7f3690c39"></a> `copy_torch_fp4_tensor_kernel`：`(3, 8)`，`order=(1, 0)`。 [test_fp4_tensor_torch_cute.py 第 12 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_tensor_torch_cute.py#L12)

<a id="args-c2ac7244c1a77f"></a> `get_smem_layout_atom`：`(8 if cutlass.const_expr(k_dim % 32 == 0) else 16, smem_k_block_size)`，`order=(1, 0)`。 [ampere_helpers.py 第 28 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L28)

<a id="args-954dac475d4360"></a> `sgemm_host`：`(threads // tile_k, tile_k)`，`order=(1, 0)`。 [mma_atom.py 第 143 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L143)

<a id="args-33179425258948"></a> `sgemm_host`：`shape=(threads // tile_k, tile_k)`，`order=(1, 0)`。 [mma_atom.py 第 135 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L135)

<a id="args-eef5f825a6404d"></a> `tiled_copy_2d`：`(num_threads // gmem_threads_per_row, gmem_threads_per_row)`，`order=(1, 0)`。 [copy_utils.py 第 101 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L101)

<a id="args-2feaf80a6c6410"></a> `tiled_copy_2d`：`(num_threads // threads_per_row, threads_per_row)`，`order=(1, 0)`。 [copy_utils.py 第 259 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L259)

<a id="args-930e7c36f9aacc"></a> `transpose_view`：`shape`，`order=order`。 [layout_utils.py 第 14 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L14)

[返回cute.make_ordered_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
