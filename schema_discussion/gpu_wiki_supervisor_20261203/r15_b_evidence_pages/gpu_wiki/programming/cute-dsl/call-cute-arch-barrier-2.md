# cute.arch.barrier · 调用时的参数与作用域（2）

参与线程在指定屏障会合。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ab7b35ae5d0211"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`：`barrier_id=int(NamedBarrierBwd.WarpSchedulerWG1)`，`number_of_threads=self.num_producer_threads + self.num_mma_threads`。 [_dq_d384_sm90.py 第 1720 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1720)

<a id="args-65b6e868056e57"></a> `FFPAAttnBwdDQSm90SplitDD384.zero_kv_tail_smem_wg2`：`barrier_id=int(NamedBarrierBwd.VTailZero)`，`number_of_threads=self.num_threads_per_warp_group`。 [_dq_d384_sm90.py 第 1963 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1963)

<a id="args-3066a4cead1267"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`barrier_id=int(NamedBarrierFwd.Epilogue)`，`number_of_threads=self.num_mma_threads`。 [_fwd_d512_sm90.py 第 1828 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1828)

<a id="args-ebe71748672d07"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`barrier_id=int(NamedBarrierFwd.PEmpty)`，`number_of_threads=self.num_mma_threads`。 [_fwd_d512_sm90.py 第 1290 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1290)

<a id="args-bd866d294a4c9c"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`：`barrier_id=int(NamedBarrierFwd.PFull)`，`number_of_threads=self.num_mma_threads`。 [_fwd_d512_sm90.py 第 1608 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1608)

<a id="args-6387c234ee0560"></a> `FlashAttentionBackwardPostprocess.kernel`：`barrier_id=6`，`number_of_threads=num_reduce_threads`。 [flash_bwd_postprocess.py 第 454 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L454)

<a id="args-8f087a855245a6"></a> `FlashAttentionBackwardPostprocess.kernel`：`barrier_id=7`，`number_of_threads=num_reduce_threads`。 [flash_bwd_postprocess.py 第 469 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L469)

<a id="args-1b90c6d4600275"></a> `FlashAttentionBackwardPostprocess.kernel`：`barrier_id=8`，`number_of_threads=num_reduce_threads`。 [flash_bwd_postprocess.py 第 490 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L490)

<a id="args-99b1ee01508549"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`barrier_id=barrier_id + wg_idx`，`number_of_threads=128`。 [flash_bwd_sm100.py 第 3962 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3962)

<a id="args-d648c67d19edc6"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`barrier_id=barrier_id + wg_idx`，`number_of_threads=128 + cute.arch.WARP_SIZE`。 [flash_bwd_sm100.py 第 4024 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L4024)

<a id="args-a9f3790642cabb"></a> `FlashAttentionBackwardSm90.dQaccum_store`：`barrier_id=int(NamedBarrierBwd.dQFullWG0) + warp_group_idx`，`number_of_threads=self.num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [flash_bwd_sm90.py 第 1868 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1868)

<a id="args-dcd53f093a79d4"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`barrier_id=int(NamedBarrierBwd.dQEmptyWG0) + warp_group_idx`，`number_of_threads=self.num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [flash_bwd_sm90.py 第 1588 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1588)

<a id="args-7d7fae8989460c"></a> `FlashAttentionForwardBase.epilogue`：`barrier_id=int(NamedBarrierFwd.Epilogue)`，`number_of_threads=self.num_epilogue_threads`。 [flash_fwd.py 第 351 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L351)

<a id="args-133013d7121dc9"></a> `FlashAttentionForwardBase.epilogue`：`barrier_id=int(NamedBarrierFwd.Epilogue)`，`number_of_threads=self.num_epilogue_threads + cute.arch.WARP_SIZE`。 [flash_fwd.py 第 411 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L411)

<a id="args-98e0acd0aef3b0"></a> `FlashAttentionForwardSm100.correction_epilogue`：`barrier_id=int(NamedBarrierFwd.Epilogue)`，`number_of_threads=len(self.epilogue_warp_ids) * cute.arch.WARP_SIZE`。 [flash_fwd_sm100.py 第 2977 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2977)

<a id="args-86dcc8086dfb31"></a> `FlashAttentionForwardSm100.correction_epilogue`：`barrier_id=int(NamedBarrierFwdSm100.Epilogue)`，`number_of_threads=len(self.epilogue_warp_ids) * cute.arch.WARP_SIZE`。 [flash_fwd_sm100.py 第 2806 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2806)

<a id="args-73df4268a445fe"></a> `FlashAttentionForwardSm90.warp_scheduler_barrier_sync`：`barrier_id=int(NamedBarrierFwd.WarpSchedulerWG1) - 1 + utils.canonical_warp_group_idx(sync=False)`，`number_of_threads=2 * self.num_threads_per_warp_group`。 [flash_fwd_sm90.py 第 1526 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1526)

<a id="args-de070a48d6f93e"></a> `GemmSm90.pingpong_barrier_sync`：`barrier_id=int(barrier) + warp_group_idx`，`number_of_threads=2 * self.num_threads_per_warp_group`。 [gemm_sm90.py 第 1199 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1199)

<a id="args-1b43b412739847"></a> `LinearAttentionChunkwiseDecay.kernel`：`barrier_id=0`，`number_of_threads=self.threads_per_cta`。 [lightning_attn_sm100.py 第 1043 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1043)

<a id="args-0bec66f72d7f6c"></a> `LinearAttentionChunkwiseDecay.kernel`：`barrier_id=1`，`number_of_threads=self.threads_per_cta`。 [lightning_attn_sm100.py 第 1349 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1349)

<a id="args-91371531f06cf3"></a> `LinearAttentionChunkwiseDecay.kernel`：`barrier_id=5`，`number_of_threads=_CE_THREADS`。 [lightning_attn_sm100.py 第 1745 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1745)

<a id="args-fc35a6cefe7ce1"></a> `MmaRole.alloc_tmem`：`barrier_id=self.tmem_alloc_sync_bar_id`，`number_of_threads=self.threads_per_warp`。 [mma.py 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mma.py#L183)

<a id="args-8305820886e1ff"></a> `NamedBarrier.arrive_and_wait_w_index`：`barrier_id=self.barrier_id + index`，`number_of_threads=self.num_threads`，`loc=loc`，`ip=ip`。 [pipeline.py 第 151 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L151)

<a id="args-f6913ff59f88b6"></a> `PersistentDenseGemmKernel.kernel`：`barrier_id=self.all_reduce_sync_bar_id`，`number_of_threads=32 * len(self.all_reduce_warp_id)`。 [gemm_allreduce_two_shot.py 第 1440 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1440)

<a id="args-335787af03c15d"></a> `PersistentDenseGemmKernel.kernel`：`barrier_id=self.cta_sync_bar_id`，`number_of_threads=self.threads_per_cta`。 [gemm_allreduce_two_shot.py 第 878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L878)

<a id="args-7f3d9bfb74e534"></a> `PersistentDenseGemmKernel.kernel`：`barrier_id=self.epilog_sync_bar_id`，`number_of_threads=epilog_threads`。 [gemm_allreduce_two_shot.py 第 1290 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1290)

<a id="args-77161ddf716bf4"></a> `PersistentDenseGemmKernel.kernel`：`barrier_id=self.tmem_ptr_sync_bar_id`，`number_of_threads=tmem_ptr_read_threads`。 [gemm_allreduce_two_shot.py 第 979 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L979)

<a id="args-8501293d537b9c"></a> `SSDKernel._warp_epilog`：`barrier_id=self.epilog_sync_bar_id`，`number_of_threads=len(self.epilog_warp_id) * 32`。 [ssd_kernel.py 第 2092 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2092)

<a id="args-31a72ede626860"></a> `SSDKernel._warp_pre_inter`：`barrier_id=self.pre_inter_sync_bar_id`，`number_of_threads=len(self.pre_inter_warp_id) * 32`。 [ssd_kernel.py 第 1688 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1688)

<a id="args-7c2bfe58f7c795"></a> `SSDKernel.kernel`：`barrier_id=self.tmem_dealloc_sync_bar_id`，`number_of_threads=self.threads_per_cta`。 [ssd_kernel.py 第 1167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1167)

<a id="args-b60a7d6d0192f7"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`barrier_id=self.cta_sync_bar_id`，`number_of_threads=self.threads_per_cta`。 [dense_blockscaled_gemm_sm100.py 第 900 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L900)

<a id="args-3bc487e789ceff"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`barrier_id=self.epilog_sync_bar_id`，`number_of_threads=epilog_threads`。 [dense_blockscaled_gemm_sm100.py 第 1479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1479)

<a id="args-fc8b9bbf2a2a60"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`barrier_id=self.tmem_ptr_sync_bar_id`，`number_of_threads=tmem_ptr_read_threads`。 [dense_blockscaled_gemm_sm100.py 第 1076 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1076)

<a id="args-cc4fdb3bfaaf6e"></a> `_FullyFusedDeltaRuleSm120._kk_store_and_inv`：`barrier_id=NamedBarrier.KK_SYNC`，`number_of_threads=128`。 [delta_rule_sm120.py 第 235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L235)

<a id="args-458306c30011e4"></a> `_FullyFusedDeltaRuleSm120._math_order_wait`：`barrier_id=NamedBarrier.MATH_WG0`，`number_of_threads=256`。 [delta_rule_sm120.py 第 192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L192)

<a id="args-19475d6fe2762e"></a> `_FullyFusedDeltaRuleSm120._math_order_wait`：`barrier_id=NamedBarrier.MATH_WG1`，`number_of_threads=256`。 [delta_rule_sm120.py 第 194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L194)

<a id="args-85febea85ee671"></a> `_FullyFusedDeltaRuleSm90._kk_store_and_inv`：`barrier_id=NamedBarrier.KK_SYNC`，`number_of_threads=128`。 [delta_rule_sm90.py 第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L249)

<a id="args-a3dc9bf951c900"></a> `_FullyFusedDeltaRuleSm90._math_order_wait`：`barrier_id=NamedBarrier.MATH_WG0`，`number_of_threads=256`。 [delta_rule_sm90.py 第 206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L206)

<a id="args-620f0968e03bfe"></a> `_FullyFusedDeltaRuleSm90._math_order_wait`：`barrier_id=NamedBarrier.MATH_WG1`，`number_of_threads=256`。 [delta_rule_sm90.py 第 208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L208)

<a id="args-7658d3cc89b8bf"></a> `_store_one_dQaccum_sm90`：`barrier_id=int(NamedBarrierBwd.dQFullWG0) + warp_group_idx`，`number_of_threads=num_threads_per_warp_group + cute.arch.WARP_SIZE`。 [block_sparse_utils.py 第 1472 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1472)

[返回cute.arch.barrier 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
