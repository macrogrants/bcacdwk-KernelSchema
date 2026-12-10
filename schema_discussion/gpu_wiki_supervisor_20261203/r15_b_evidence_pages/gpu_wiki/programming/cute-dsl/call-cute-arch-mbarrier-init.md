# cute.arch.mbarrier_init · 调用时的参数与作用域

以期望到达数初始化 barrier。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0383bd681d1df7"></a> `AddRMSNormFP4QuantKernel.kernel`：`mbar_ptr`，`1`。 [add_rmsnorm_fp4quant.py 第 437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L437)

<a id="args-8c9c62f350dfe1"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tmem_dealloc_mbar_ptr`，`self.schedule.tmem_dealloc_arrive_count`。 [prefill.py 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L422)

<a id="args-6fd27441a2dbd9"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_consumed_mbar_base`，`32 * 7`。 [chunk_delta_h_sm100.py 第 770 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L770)

<a id="args-1cef923e12e83f"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_consumed_mbar_base + 1`，`32 * 7`。 [chunk_delta_h_sm100.py 第 771 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L771)

<a id="args-f17fabc453727b"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_mbar_base`，`32`。 [chunk_delta_h_sm100.py 第 768 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L768)

<a id="args-3078dff4deb962"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_mbar_base + 1`，`32`。 [chunk_delta_h_sm100.py 第 769 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L769)

<a id="args-91ad5df14826cf"></a> `FlashAttentionBackwardSm100.kernel`：`dQ_cluster_empty_mbar_ptr + i`，`1`。 [flash_bwd_sm100.py 第 1147 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1147)

<a id="args-e3c69dad8c9ae3"></a> `FlashAttentionBackwardSm100.kernel`：`dQ_cluster_full_mbar_ptr + i`，`1`。 [flash_bwd_sm100.py 第 1146 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1146)

<a id="args-a52b4d723f0e18"></a> `FlashAttentionBackwardSm100.kernel`：`dQaccum_empty_mbar_ptr`，`len(self.reduce_warp_ids)`。 [flash_bwd_sm100.py 第 1134 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1134)

<a id="args-2b136bb386344b"></a> `FlashAttentionBackwardSm100.kernel`：`dS_cluster_empty_mbar_ptr`，`1`。 [flash_bwd_sm100.py 第 1140 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1140)

<a id="args-0b2e38fe3994d2"></a> `FlashAttentionBackwardSm100.kernel`：`dS_cluster_full_mbar_ptr`，`1`。 [flash_bwd_sm100.py 第 1139 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1139)

<a id="args-72ea7e04ecc035"></a> `FlashAttentionBackwardSm100.kernel`：`dS_cluster_leader_mbar_ptr`，`2`。 [flash_bwd_sm100.py 第 1141 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1141)

<a id="args-8529478634f392"></a> `FlashAttentionMLAForwardSm100.kernel`：`sO_empty_mbar_ptr`，`1`。 [flash_fwd_mla_sm100.py 第 910 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L910)

<a id="args-97ee5b5e9ff067"></a> `FusedAddRMSNormKernel.kernel`：`mbar_ptr`，`1`。 [fused_add_rmsnorm.py 第 283 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L283)

<a id="args-450a7926224d66"></a> `FusedAddRMSNormQuantKernel.kernel`：`mbar_ptr`，`1`。 [fused_add_rmsnorm.py 第 605 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L605)

<a id="args-fac869ae7adfbd"></a> `GroupedQueryAttentionDecode.decode`：`mbar_ptr`，`arrive_count`。 [gqa_decode.py 第 692 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L692)

<a id="args-dbebf159335317"></a> `GroupedQueryAttentionDecode.decode`：`q_load_mbar`，`1`。 [gqa_decode.py 第 703 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L703)

<a id="args-7b90f89fbfbe1f"></a> `GroupedQueryAttentionDecodePaged.decode`：`mbar_ptr`，`arrive_count`。 [gqa_decode_paged.py 第 729 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L729)

<a id="args-bce9be49c5a18c"></a> `GroupedQueryAttentionDecodePaged.decode`：`q_load_mbar`，`1`。 [gqa_decode_paged.py 第 740 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L740)

<a id="args-f63889ad9699aa"></a> `LinearAttentionChunkwiseDecay.kernel`：`sched_mbar_base`，`1`。 [lightning_attn_sm100.py 第 1040 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1040)

<a id="args-b09fa455b2d79d"></a> `LinearAttentionChunkwiseDecay.kernel`：`sched_mbar_base + 1`，`1`。 [lightning_attn_sm100.py 第 1041 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1041)

<a id="args-d3ba8463492e10"></a> `PersistentDenseGemmKernel.kernel`：`tmem_dealloc_mbar_ptr`，`num_tmem_dealloc_threads`。 [gemm_allreduce_two_shot.py 第 758 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L758)

<a id="args-e9dc124038a220"></a> `RMSNormFP4QuantKernel.kernel`：`mbar_ptr`，`1`。 [rmsnorm_fp4quant.py 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L389)

<a id="args-392d680083e9f5"></a> `RMSNormKernel.kernel`：`mbar_ptr`，`1`。 [rmsnorm.py 第 294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L294)

<a id="args-1da361522eb495"></a> `RMSNormQuantKernel.kernel`：`mbar_ptr`，`1`。 [rmsnorm.py 第 853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L853)

<a id="args-59a16ee9471ba7"></a> `ReductionBase._initialize_cluster`：`mbar_ptr + self.stage + tidx`，`num_warps * self.cluster_n`。 [reduction_base.py 第 92 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L92)

<a id="args-23aab4c82fa68a"></a> `ReductionBase._initialize_cluster`：`mbar_ptr + tidx`，`1`。 [reduction_base.py 第 90 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L90)

<a id="args-da98e6b7e49f55"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tmem_dealloc_mbar_ptr`，`num_tmem_dealloc_threads`。 [dense_blockscaled_gemm_sm100.py 第 707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L707)

<a id="args-83003c467b2395"></a> `TileScheduler._init_clc_mbarrier`：`clc_mbar_ptr`，`1`。 [tile_scheduler.py 第 178 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L178)

<a id="args-4edb48d6230712"></a> `kernel`：`ab_mbar_empty`，`1`。 [dense_gemm_1.py 第 183 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L183)

<a id="args-7e76e2483290a9"></a> `kernel`：`ab_mbar_full`，`1`。 [dense_gemm_1.py 第 182 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L182)

<a id="args-e25fb4d9ea6628"></a> `kernel`：`acc_mbar_ptr`，`1`。 [dense_gemm_1.py 第 184 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L184)

[返回cute.arch.mbarrier_init 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
