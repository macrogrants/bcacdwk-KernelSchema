# cute.arch.mbarrier_wait · 调用时的参数与作用域

等指定 mbarrier phase 完成后消费对应数据。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9eebc583aa26e4"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_consumed_mbar_base`，`consumed_phase0`。 [chunk_delta_h_sm100.py 第 1062 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1062)

<a id="args-9b48a3766eae84"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_consumed_mbar_base + 1`，`consumed_phase1`。 [chunk_delta_h_sm100.py 第 1065 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1065)

<a id="args-57a2003af43f50"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_mbar_base`，`Int32(0)`。 [chunk_delta_h_sm100.py 第 889 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L889)

<a id="args-7a0166db12bd83"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_mbar_base`，`sched_phase0`。 [chunk_delta_h_sm100.py 第 1166 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1166)

<a id="args-560282a9ec12a0"></a> `ChunkDeltaRuleFwdH.kernel`：`sched_mbar_base + 1`，`sched_phase1`。 [chunk_delta_h_sm100.py 第 1169 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1169)

<a id="args-0a9b18c14fad03"></a> `FlashAttentionBackwardSm100.compute_loop`：`dQaccum_empty_mbar_ptr`，`phase=producer_state_dS.phase`。 [flash_bwd_sm100.py 第 3259 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3259)

<a id="args-3ae9bc0c21eca3"></a> `FlashAttentionBackwardSm100.mma`：`dS_cluster_leader_mbar_ptr`，`phase=dS_cluster_phase`。 [flash_bwd_sm100.py 第 2443 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2443)

<a id="args-8c53f8c4442759"></a> `FlashAttentionBackwardSm100.relay`：`dS_cluster_full_mbar_ptr`，`phase=dS_cluster_phase`。 [flash_bwd_sm100.py 第 1655 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1655)

<a id="args-30e62f23413ca0"></a> `FlashAttentionMLAForwardSm100.load`：`sO_empty_mbar_ptr`，`phase=producer_phase_O`。 [flash_fwd_mla_sm100.py 第 2065 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2065)

<a id="args-f90e17c7ffff44"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`sO_empty_mbar_ptr`，`phase=producer_phase_O`。 [flash_fwd_mla_sm100.py 第 1537 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1537)

<a id="args-c657e8ce2665ff"></a> `GroupedQueryAttentionDecode.decode`：`q_load_mbar`，`phase=0`。 [gqa_decode.py 第 1051 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1051)

<a id="args-fd30abf7af952b"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`local_mbar`，`phase=0`。 [gqa_decode.py 第 1755 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1755)

<a id="args-a60fd07778065f"></a> `GroupedQueryAttentionDecodePaged.decode`：`q_load_mbar`，`phase=0`。 [gqa_decode_paged.py 第 1221 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1221)

<a id="args-eb861b7b988916"></a> `LinearAttentionChunkwiseDecay.kernel`：`sched_mbar_base`，`Int32(0)`。 [lightning_attn_sm100.py 第 1231 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1231)

<a id="args-2f4795cdce9573"></a> `LinearAttentionChunkwiseDecay.kernel`：`sched_mbar_base`，`sched_phase0`。 [lightning_attn_sm100.py 第 1480 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1480)

<a id="args-27bd1fc2009447"></a> `LinearAttentionChunkwiseDecay.kernel`：`sched_mbar_base + 1`，`sched_phase1`。 [lightning_attn_sm100.py 第 1483 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1483)

<a id="args-0b4299d82c6d23"></a> `MmaRole.dealloc_tmem`：`tmem_dealloc_mbar_ptr`，`0`。 [mma.py 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mma.py#L192)

<a id="args-eacbcba640aa3f"></a> `PersistentDenseGemmKernel.kernel`：`tmem_dealloc_mbar_ptr`，`0`。 [gemm_allreduce_two_shot.py 第 1369 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1369)

<a id="args-77ef6c38a5b5ce"></a> `RMSNormBackward.kernel`：`mbar_empty_ptr + stage`，`producer_phase`。 [rmsnorm.py 第 1003 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1003)

<a id="args-cdb77a0ca84c8f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tmem_dealloc_mbar_ptr`，`0`。 [dense_blockscaled_gemm_sm100.py 第 1529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1529)

<a id="args-76fcc3f93dc2a7"></a> `TileScheduler._fetch_next_work_idx`：`mbarrier_addr`，`self._pipeline_state.phase`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 440 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L440)

<a id="args-f4edb710166b00"></a> `cluster_reduce`：`mbar_ptr`，`phase=0`。 [fp4_common.py 第 1241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1241)

<a id="args-c5d303a957c499"></a> `cluster_reduce`：`mbar_ptr`，`phase=phase if phase is not None else 0`。 [reduce.py 第 99 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L99)

<a id="args-8df13a87068322"></a> `cluster_reduce_multirow`：`mbar_ptr`，`phase=0`。 [utils.py 第 525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L525)

<a id="args-e8356771de587a"></a> `kernel`：`ab_mbar_empty`，`phase`。 [dense_gemm_1.py 第 332 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L332)

<a id="args-746304a23a9412"></a> `kernel`：`ab_mbar_full`，`1 - phase`。 [dense_gemm_1.py 第 355 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L355)

<a id="args-715ed194daf888"></a> `kernel`：`acc_mbar_ptr`，`phase=0`。 [dense_gemm_1.py 第 395 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L395)

<a id="args-d1628eca64266f"></a> `online_softmax_reduce`：`mbar_ptr`，`phase=phase if phase is not None else 0`。 [reduce.py 第 260 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L260)

[返回cute.arch.mbarrier_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
