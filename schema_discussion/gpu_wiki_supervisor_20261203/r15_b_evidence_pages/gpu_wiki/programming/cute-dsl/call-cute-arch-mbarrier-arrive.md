# cute.arch.mbarrier_arrive · 调用时的参数与作用域

对当前 phase 提交一次到达。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7325b9c3ba90c0"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tmem_dealloc_mbar_ptr`。 [prefill.py 第 573 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L573)

<a id="args-9a942b8872186b"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_consumed_mbar_base`。 [chunk_delta_h_sm100.py 第 1091 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1091)

<a id="args-7c5b9473411c0d"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_consumed_mbar_base + sched_buf`。 [chunk_delta_h_sm100.py 第 1173 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1173)

<a id="args-3e37123b8dfa52"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_mbar_base`。 [chunk_delta_h_sm100.py 第 886 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L886)

<a id="args-afd8b8b64ee918"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_mbar_base + sched_buf`。 [chunk_delta_h_sm100.py 第 1072 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1072)

<a id="args-4711c8f4cff812"></a> `CorrectionRole.run`：`tmem_dealloc_mbar_ptr`。 [correction.py 第 468 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L468)

<a id="args-d45022c101e438"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`dQaccum_empty_mbar_ptr`。 [flash_bwd_sm100.py 第 3670 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3670)

<a id="args-630354a6200bbf"></a> `FlashAttentionBackwardSm100.relay`：`dS_cluster_leader_mbar_ptr`，`Int32(0)`。 [flash_bwd_sm100.py 第 1659 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1659)

<a id="args-f3035ffe18c7f6"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`sO_empty_mbar_ptr`。 [flash_fwd_mla_sm100.py 第 3125 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3125)

<a id="args-2fd3916cd96b02"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`kv_acc_handle.barrier`。 [gated_delta_net_chunked.py 第 3010 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3010)

<a id="args-b1ba83cc8a3ca8"></a> `LinearAttentionChunkwiseDecay.kernel`：`sched_mbar_base`。 [lightning_attn_sm100.py 第 1228 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1228)

<a id="args-0a1ab6d4033be7"></a> `LinearAttentionChunkwiseDecay.kernel`：`sched_mbar_base + sched_buf`。 [lightning_attn_sm100.py 第 1354 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1354)

<a id="args-2073749abfba60"></a> `PersistentDenseGemmKernel.kernel`：`tmem_dealloc_mbar_ptr`，`cta_rank_in_cluster ^ 1`。 [gemm_allreduce_two_shot.py 第 1366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1366)

<a id="args-0c9b6c401692d7"></a> `RMSNormBackward.kernel`：`mbar_empty_ptr + stage`，`peer_cta_rank_in_cluster=lane_idx`。 [rmsnorm.py 第 1025 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1025)

<a id="args-27b0849d49b375"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tmem_dealloc_mbar_ptr`，`cta_rank_in_cluster ^ 1`。 [dense_blockscaled_gemm_sm100.py 第 1526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1526)

[返回cute.arch.mbarrier_arrive 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
