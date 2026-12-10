# pipeline.CooperativeGroup · 调用时的参数与作用域（2）

指定 pipeline 的线程或线程块参与组，成员数要和 arrival 口径配对。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-2fb669b74e18d8"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.Agent.Thread`，`32`。 [delta_rule_cp_sm90.py 第 1402 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1402)

<a id="args-4dd64a144adc97"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.Agent.Thread`，`8`。 [delta_rule_cp_sm90.py 第 1401 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1401)

<a id="args-be4076ad485b89"></a> `CPDeltaRulePrefillSm90.kernel`：`pipeline.Agent.Thread`，`(NUM_AUX_MMA_WARP_GROUPS + NUM_STATE_MMA_WARP_GROUPS) * THREADS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 3387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3387)

<a id="args-cafaf4c76c538e"></a> `CPDeltaRulePrefillSm90.kernel`：`pipeline.Agent.Thread`，`(NUM_STATE_MMA_WARP_GROUPS + NUM_AUX_MMA_WARP_GROUPS) * WARPS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 3373 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3373)

<a id="args-69cec3908862b1"></a> `CPDeltaRulePrefillSm90.kernel`：`pipeline.Agent.Thread`，`1`。 [delta_rule_cp_sm90.py 第 3372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3372)

<a id="args-20a44aa6a2bd5e"></a> `CPDeltaRulePrefillSm90.kernel`：`pipeline.Agent.Thread`，`32`。 [delta_rule_cp_sm90.py 第 3386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3386)

<a id="args-fea67005b8eadd"></a> `CPDeltaRulePrefillSm90.kernel`：`pipeline.Agent.Thread`，`NUM_AUX_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 3437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3437)

<a id="args-0c2c3f6e8fc12d"></a> `CPDeltaRulePrefillSm90.kernel`：`pipeline.Agent.Thread`，`NUM_AUX_MMA_WARP_GROUPS * WARPS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 3382 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3382)

<a id="args-b8ba4b94c155e6"></a> `CPDeltaRulePrefillSm90.kernel`：`pipeline.Agent.Thread`，`NUM_STATE_MMA_WARP_GROUPS * THREADS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 3392 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3392)

<a id="args-2aa1d297271c63"></a> `CPDeltaRulePrefillSm90.kernel`：`pipeline.Agent.Thread`，`NUM_STATE_MMA_WARP_GROUPS * WARPS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 3378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3378)

<a id="args-1d2cb7375ca801"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`pipeline.Agent.Thread`，`1`。 [delta_rule_cp_sm90.py 第 333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L333)

<a id="args-061868ec9e6279"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`pipeline.Agent.Thread`，`128`。 [delta_rule_cp_sm90.py 第 336 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L336)

<a id="args-0def7124951169"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`pipeline.Agent.Thread`，`32`。 [delta_rule_cp_sm90.py 第 335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L335)

<a id="args-658516b786e5ce"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`pipeline.Agent.Thread`，`4`。 [delta_rule_cp_sm90.py 第 334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L334)

<a id="args-1e028e01380436"></a> `DenseGemmKernel.epilogue_tma_store`：`pipeline.Agent.Thread`，`self.threads_per_cta`。 [dense_gemm.py 第 1003 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1003)

<a id="args-f7eb4d113222a4"></a> `DenseGemmKernel.kernel`：`pipeline.Agent.Thread`。 [dense_gemm.py 第 529 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L529)

<a id="args-fc64955da6d886"></a> `DenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`num_tma_producer`。 [dense_gemm.py 第 531 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L531)

<a id="args-c5fb67205fa285"></a> `DenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`self.num_mma_warps`。 [dense_blockscaled_gemm_sm120_b12x.py 第 897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L897)

<a id="args-7103b26a368ae1"></a> `DenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`self.num_mma_warps * self.num_threads_per_warp`。 [dense_blockscaled_gemm_sm120_b12x.py 第 907 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L907)

<a id="args-13957b650f25b3"></a> `DenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`self.num_threads_per_warp`。 [dense_blockscaled_gemm_sm120_b12x.py 第 903 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L903)

<a id="args-0d37ef5f022c04"></a> `DenseGemmKernel.kernel`：`pipeline.Agent.Thread`，`self.threads_per_cta`。 [dense_gemm.py 第 546 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L546)

<a id="args-c340f039fd3747"></a> `FlashAttentionForwardSm100.kernel`：`pipeline.Agent.Thread`，`len(self.load_warp_ids) * cute.arch.WARP_SIZE`。 [flash_fwd_sm100.py 第 999 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L999)

<a id="args-32b7fdb4da0b23"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`。 [flash_fwd_mla_sm100.py 第 989 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L989)

<a id="args-9788f832098560"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`1`。 [flash_fwd_mla_sm100.py 第 844 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L844)

<a id="args-78d68e988c10a9"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`cute.arch.WARP_SIZE * num_clc_consumer_warps`。 [flash_fwd_mla_sm100.py 第 992 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L992)

<a id="args-75add38e7cfe05"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`self.cta_group_size`。 [flash_fwd_mla_sm100.py 第 892 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L892)

<a id="args-f1931ec8119dc7"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_cpasync_load_threads`。 [flash_fwd_mla_sm100.py 第 891 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L891)

<a id="args-dbae1b3c6b1d0d"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_epilogue_threads`。 [flash_fwd_mla_sm100.py 第 847 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L847)

<a id="args-34df4a1e573e6f"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_epilogue_threads * self.cta_group_size`。 [flash_fwd_mla_sm100.py 第 851 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L851)

<a id="args-7a0cb7f400dc8a"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_relay_threads`。 [flash_fwd_mla_sm100.py 第 893 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L893)

<a id="args-42f548d19788af"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_softmax_threads`。 [flash_fwd_mla_sm100.py 第 846 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L846)

<a id="args-0b7184bf5dc3e6"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_softmax_threads * self.cta_group_size`。 [flash_fwd_mla_sm100.py 第 848 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L848)

<a id="args-a2880742ca400f"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`。 [flash_bwd_mla_sm100.py 第 853 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L853)

<a id="args-fd5d01d5b0f54d"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`1`。 [flash_bwd_mla_sm100.py 第 730 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L730)

<a id="args-b928c842ec0671"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`cute.arch.WARP_SIZE * num_clc_consumer_warps`。 [flash_bwd_mla_sm100.py 第 856 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L856)

<a id="args-e012b73934c8a8"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`self.cta_group_size`。 [flash_bwd_mla_sm100.py 第 745 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L745)

<a id="args-01978c28f17f92"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_cpasync_load_threads`。 [flash_bwd_mla_sm100.py 第 742 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L742)

<a id="args-d5852b6695a491"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_epilogue_threads`。 [flash_bwd_mla_sm100.py 第 735 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L735)

<a id="args-214f81f881df8a"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_epilogue_threads * self.cta_group_size`。 [flash_bwd_mla_sm100.py 第 739 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L739)

<a id="args-467069e8be3e0b"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_relay_threads`。 [flash_bwd_mla_sm100.py 第 746 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L746)

<a id="args-9a4e5c6f3c8d06"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_softmax_threads`。 [flash_bwd_mla_sm100.py 第 734 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L734)

<a id="args-107c13415aed6a"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_softmax_threads * self.cta_group_size`。 [flash_bwd_mla_sm100.py 第 736 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L736)

<a id="args-c00336ac33d58b"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.Agent.Thread`，`self.num_softmax_threads // 32`。 [flash_bwd_mla_sm100.py 第 732 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L732)

<a id="args-d865ac2b6445a9"></a> `GatedDeltaNetChunkedKernel.kernel._cg`：`pipeline.Agent.Thread`，`num_threads`。 [gated_delta_net_chunked.py 第 1001 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1001)

<a id="args-1007ae7fc51d34"></a> `GemmSm100.make_a_prefetch_pipeline`：`pipeline.Agent.Thread`，`consumer_arrive_cnt`。 [gemm_sm100.py 第 2219 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2219)

<a id="args-014a950fb1c979"></a> `GemmSm100.make_a_prefetch_pipeline`：`pipeline.Agent.Thread`，`producer_cnt`。 [gemm_sm100.py 第 2217 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2217)

<a id="args-ede052fe986d55"></a> `GemmSm100.make_ab_pipeline`：`pipeline.Agent.Thread`，`consumer_arrive_cnt`。 [gemm_sm100.py 第 2127 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2127)

<a id="args-abc095d9442c77"></a> `GemmSm100.make_ab_pipeline`：`pipeline.Agent.Thread`，`producer_cnt`。 [gemm_sm100.py 第 2123 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2123)

<a id="args-bf8936faa22c12"></a> `GemmSm100.make_acc_pipeline`：`pipeline.Agent.Thread`。 [gemm_sm100.py 第 2168 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2168)

<a id="args-7b7c2b05f67a69"></a> `GemmSm100.make_acc_pipeline`：`pipeline.Agent.Thread`，`num_acc_consumer_threads`。 [gemm_sm100.py 第 2170 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2170)

<a id="args-5cb923cdcc0b61"></a> `GemmSm100.make_sched_pipeline`：`pipeline.Agent.Thread`。 [gemm_sm100.py 第 2189 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2189)

<a id="args-7d5b9f4dc71396"></a> `GemmSm100.make_sched_pipeline`：`pipeline.Agent.Thread`，`consumer_arrive_cnt`。 [gemm_sm100.py 第 2199 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2199)

<a id="args-e72dabe8f5a017"></a> `GemmSm90.make_sched_pipeline`：`pipeline.Agent.Thread`。 [gemm_sm90.py 第 1215 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1215)

<a id="args-cba4b9af1b7393"></a> `GemmSm90.make_sched_pipeline`：`pipeline.Agent.Thread`，`consumer_arrive_cnt`。 [gemm_sm90.py 第 1224 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1224)

<a id="args-039ad16e73c293"></a> `GemmTmaBase.make_ab_pipeline`：`pipeline.Agent.Thread`，`consumer_arrive_cnt`。 [gemm_base.py 第 657 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L657)

<a id="args-dfd979799f02ba"></a> `GemmTmaBase.make_ab_pipeline`：`pipeline.Agent.Thread`，`producer_cnt`。 [gemm_base.py 第 653 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L653)

<a id="args-083062af42dc94"></a> `GemmTmaBase.make_epi_pipeline`：`pipeline.Agent.Thread`。 [gemm_base.py 第 676 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L676)

<a id="args-afb97eec3d3599"></a> `GemmTmaBase.make_epi_pipeline`：`pipeline.Agent.Thread`，`consumer_arrive_cnt`。 [gemm_base.py 第 679 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L679)

<a id="args-9f63f8d6a936c2"></a> `GemmTmaBase.make_epi_store_pipeline`：`pipeline.Agent.Thread`，`num_epi_threads`。 [gemm_base.py 第 693 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L693)

<a id="args-a9a089229d5ebe"></a> `MoEDynamicKernel.kernel`：`pipeline.Agent.Thread`。 [moe_dynamic_kernel.py 第 868 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L868)

<a id="args-c520616201ff8e"></a> `MoEDynamicKernel.kernel`：`pipeline.Agent.Thread`，`self.num_mma_warps`。 [moe_dynamic_kernel.py 第 869 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L869)

<a id="args-bf7855cf0d2f44"></a> `MoEMicroKernel.kernel`：`pipeline.Agent.Thread`。 [moe_micro_kernel.py 第 928 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L928)

<a id="args-5fff5d3af2a249"></a> `MoEMicroKernel.kernel`：`pipeline.Agent.Thread`，`self.num_mma_warps`。 [moe_micro_kernel.py 第 929 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L929)

<a id="args-35c8706920c71c"></a> `MoEStaticKernel.kernel`：`pipeline.Agent.Thread`。 [moe_static_kernel.py 第 898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L898)

<a id="args-9ca16680256ccf"></a> `MoEStaticKernel.kernel`：`pipeline.Agent.Thread`，`self.num_mma_warps`。 [moe_static_kernel.py 第 899 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L899)

[返回pipeline.CooperativeGroup 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
