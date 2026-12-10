# SM100 · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d578f25a042f2"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx == self.load_warp_id`。块配置 `mma_block_coord` 取 `(curr_block_coord[0] // cute.size(qk_tiled_mma.thr_id.shape), curr_block_coord[1], curr_block_coord[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L923)

<a id="rule-27b7ddd769d24"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx == self.load_warp_id；has_work`。块配置 `block_offset` 取 `(cuseqlen_q, cuseqlen_k, Int32(0), ((Int32(0), Int32(0)), Int32(0)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L961)

<a id="rule-a0854f993cfbb"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx == self.load_warp_id；has_work`。数量 `async_copy_num_elts` 取 `sLSE.shape[0] // self.threads_per_warp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1075)

<a id="rule-fd46d15ca2ed2"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx == self.load_warp_id；has_work`。线程布局 `thread_idx` 取 `tidx % self.threads_per_warp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1074)

<a id="rule-66dd662b4ef02"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx == self.load_warp_id；has_work；cutlass.const_expr(cum_seqlen_q is not None)`。块配置 `block_offset_stats` 取 `(cuseqlen_q_stats, block_offset[1], block_offset[2], block_offset[3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L982)

<a id="rule-23f33bb2c497b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。块配置 `mma_block_coord` 取 `(curr_block_coord[0] // cute.size(qk_tiled_mma.thr_id.shape), curr_block_coord[1], curr_block_coord[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1203)

<a id="rule-3468bcc6af2eb"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx >= self.compute_warp_ids[0] and warp_idx <= self.compute_warp_ids[-1]`。块配置 `mma_block_coord` 取 `(curr_block_coord[0] // cute.size(qk_tiled_mma.thr_id.shape), curr_block_coord[1], curr_block_coord[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1830)

<a id="rule-66587da3123ef"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx >= self.epilogue_warp_ids[0] and warp_idx <= self.epilogue_warp_ids[-1]`。块配置 `mma_block_coord` 取 `(curr_block_coord[0] // cute.size(qk_tiled_mma.thr_id.shape), curr_block_coord[1], curr_block_coord[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1946)

<a id="rule-f5f088fa65760"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `warp_idx >= self.epilogue_warp_ids[0] and warp_idx <= self.epilogue_warp_ids[-1]；cutlass.const_expr(cum_seqlen_q is not None)`。块配置 `block_offset_dQ` 取 `(cuseqlen_q,) + (None,) * 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1985)

<a id="rule-bc502ee182e7d"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L420)

<a id="rule-e0050786335cf"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。tile 配置 `self.tilePlikeFP32` 取 `self.qk_mma_tiler[1] // Float32.width * self.q_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L364)

<a id="rule-1c1166b4eda37"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。步幅 `stride_b_kv` 取 `h_k64 * s_k64 * d64 if cum_seqlen_k is None else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L297)

<a id="rule-92d0aa9b54786"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。步幅 `stride_b_lse` 取 `h_r64 * h_k64 * s_lse64 if cum_seqlen_q is None else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L299)

<a id="rule-2fa6d73e49e8a"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。步幅 `stride_b_qo` 取 `h_r64 * h_k64 * s_q64 * d64 if cum_seqlen_q is None else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L296)

<a id="rule-676e842dd2bfc"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。缩放项 `scale_output` 取 `1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L276)

<a id="rule-c27144bad4b24"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。缩放项 `scale_softmax_log2` 取 `softmax_scale * math.log2(math.exp(1.0))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L275)

<a id="rule-0c856f08bb07e"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L107)

<a id="rule-1b6e33abaac30"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。tile 配置 `mma_tiler` 取 `(128, 128, head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L82)

<a id="rule-4e22871e9f151"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。tile 配置 `self.cta_tiler` 取 `(mma_tiler[0], mma_tiler[1], mma_tiler[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L89)

<a id="rule-b6945504fb452"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。tile 配置 `self.qk_mma_tiler` 取 `(2 * mma_tiler[0], mma_tiler[1], min(self.cta_tiler[2], 128))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L94)

<a id="rule-5ecb55b22a956"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。warp 配置 `self.correction_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L117)

<a id="rule-def55877ec1ca"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。warp 配置 `self.empty_warp_id` 取 `(10, 11)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L120)

<a id="rule-06b6f30cfde17"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。warp 配置 `self.load_warp_id` 取 `9`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L119)

<a id="rule-c9717f611b3fb"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L118)

<a id="rule-c20bfb7359230"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。warp 配置 `self.sched_warp_id` 取 `self.empty_warp_id[0] if use_clc_scheduler else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L121)

<a id="rule-561e83b962942"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。warp 配置 `self.softmax_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L116)

<a id="rule-2f0d45f3683db"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。几何形状 `self.tmem_warp_shape_mn` 取 `(4, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L108)

<a id="rule-90c3fc1931b36"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。块配置 `self.pv_block_tiler` 取 `(self.pv_mma_tiler[0] // 2, self.pv_mma_tiler[1], self.pv_mma_tiler[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L100)

<a id="rule-9d16a30d9c3a0"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * len((*self.softmax_warp_ids, *self.correction_warp_ids, self.mma_warp_id, self.load_warp_id, *self.empty_warp_id))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L125)

<a id="rule-01ffabb162984"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L124)

<a id="rule-a4a6c4bc6f161"></a> `BlackwellFusedMultiHeadAttentionForward._setup_attributes`。MMA 组织 `self.mma_corr_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L159)

<a id="rule-5816a02f9b576"></a> `BlackwellFusedMultiHeadAttentionForward._setup_attributes`。分支 `cutlass.const_expr(self.use_clc_scheduler)`。数量 `self.num_clc_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L161)

<a id="rule-bc608400e9ace"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.softmax_warp_ids))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1806)

<a id="rule-cd6ce86e8468f"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.softmax_warp_ids))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1822)

<a id="rule-f7b7821a40794"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`。缩放项 `scale` 取 `scale_output / row_sum if not row_sum_is_zero_or_nan else 0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1812)

<a id="rule-6041e42faf5fd"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.softmax_warp_ids))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1706)

<a id="rule-ea323f9710ab0"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`。缩放项 `scale` 取 `scale_softmax_log2 * (tTMEM_LOADrStats[0] - tTMEM_LOADrStats[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1730)

<a id="rule-97fd7d87c68b7"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(qk_tiled_mma.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L599)

<a id="rule-31c9be25738bc"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。分支 `cutlass.const_expr(self.use_clc_scheduler)`。线程数 `num_clc_consumer_threads` 取 `self.threads_per_warp * (1 + cluster_size * (len(self.softmax_warp_ids) + len(self.correction_warp_ids) + 1 + 1))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L692)

<a id="rule-58509ca7f6194"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。分支 `warp_idx < self.correction_warp_ids[0] and warp_idx >= self.softmax_warp_ids[0]`。块配置 `mma_block_coord` 取 `(curr_block_coord[0] // cute.size(qk_tiled_mma.thr_id.shape), curr_block_coord[1], curr_block_coord[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1291)

<a id="rule-d3657e9e2c480"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。分支 `warp_idx == self.load_warp_id`。块配置 `block_offset` 取 `(Int32(0), Int32(0), Int32(0), ((Int32(0), Int32(0)), Int32(0)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L825)

<a id="rule-5b54e5ea0075a"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。分支 `warp_idx == self.load_warp_id`。块配置 `mma_block_coord` 取 `(curr_block_coord[0] // cute.size(qk_tiled_mma.thr_id.shape), curr_block_coord[1], curr_block_coord[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L812)

<a id="rule-31c8f3a88f8b0"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。分支 `warp_idx == self.load_warp_id；cutlass.const_expr(cum_seqlen_q is not None)`。块配置 `block_offset` 取 `(cuseqlen_q, cuseqlen_k, Int32(0), ((Int32(0), Int32(0)), Int32(0)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L837)

<a id="rule-706f7c5cff0f4"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。分支 `warp_idx == self.mma_warp_id`。块配置 `mma_block_coord` 取 `(curr_block_coord[0] // cute.size(qk_tiled_mma.thr_id.shape), curr_block_coord[1], curr_block_coord[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1044)

<a id="rule-5869f0a80628f"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。分支 `warp_idx >= self.correction_warp_ids[0] and warp_idx < self.mma_warp_id`。块配置 `mma_block_coord` 取 `(curr_block_coord[0] // cute.size(qk_tiled_mma.thr_id.shape), curr_block_coord[1], curr_block_coord[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1411)

<a id="rule-a6deb379d734e"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`。分支 `warp_idx >= self.correction_warp_ids[0] and warp_idx < self.mma_warp_id；not continue_cond；cutlass.const_expr(cum_seqlen_q is not None)`。块配置 `block_offset_o` 取 `(cuseqlen_q, Int32(0), Int32(0), ((Int32(0), Int32(0)), Int32(0)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1439)

<a id="rule-9a5b23ccad932"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。tile 配置 `ex2_frg_tile` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1607)

<a id="rule-7e8461e9b7338"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。tile 配置 `frg_tile` 取 `cute.size(tTMEM_LOADrS) // reduction_unroll`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1674)

<a id="rule-079b9419dde79"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。tile 配置 `tilePlikeFP32` 取 `tStS_slice.shape[1] // Float32.width * self.q_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1644)

<a id="rule-4be171f0f1c46"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.softmax_warp_ids))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1543)

<a id="rule-2822ecaac6924"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。缩放项 `acc_scale_` 取 `scale * (old_row_max - row_max_safe)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1665)

<a id="rule-9775b40b10be8"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。缩放项 `acc_scale` 取 `cute.math.exp2(acc_scale_, fastmath=True) * 0.5`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1666)

<a id="rule-653fc58d054d9"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`。缩放项 `minus_row_max_scale` 取 `(0.0 - row_max_safe) * scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1602)

<a id="rule-0cf8a95d1eb90"></a> `BlackwellFusedMultiHeadAttentionForward.store_sum_max`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.softmax_warp_ids))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1865)

<a id="rule-b7d07210b1df0"></a> `FlashAttentionBackwardSm100.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L544)

<a id="rule-fb7f4a8d8c4bf"></a> `FlashAttentionBackwardSm100.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L548)

<a id="rule-56042115aa6e4"></a> `FlashAttentionBackwardSm100.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L494)

<a id="rule-060ab145ffb5e"></a> `FlashAttentionBackwardSm100.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L498)

<a id="rule-3d5d4e2ba51d4"></a> `FlashAttentionBackwardSm100.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L491)

<a id="rule-f2930f5ae211a"></a> `FlashAttentionBackwardSm100.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L495)

<a id="rule-e5407fc2ae8b5"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L904)

<a id="rule-7d3a2e4bf3a19"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L904)

<a id="rule-01de8d013f6c5"></a> `FlashAttentionBackwardSm100.__call__`。分支 `非（const_expr(not self.dKV_postprocess)）`。坐标布局 `layout_dKV_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensK is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L507)

<a id="rule-ae6df52f97b18"></a> `FlashAttentionBackwardSm100.__call__`。分支 `非（const_expr(not self.dKV_postprocess)）`。坐标布局 `layout_dKV_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensK is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L511)

<a id="rule-175402eaa70f3"></a> `FlashAttentionBackwardSm100.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(cluster_size, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L108)

<a id="rule-614f1e07d0b73"></a> `FlashAttentionBackwardSm100.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(cluster_size, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L112)

<a id="rule-a074d9b0d2503"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.cta_tiler` 取 `(tile_n, tile_m, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L92)

<a id="rule-15733bedf3602"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.cta_tiler` 取 `(tile_n, tile_m, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L96)

<a id="rule-d26c9914f26a0"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_dsk` 取 `(tile_m, self.tile_hdim, tile_n * self.cta_group_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L103)

<a id="rule-1d52e320752d2"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_dsk` 取 `(tile_m, self.tile_hdim, tile_n * self.cta_group_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L107)

<a id="rule-692bde1c66226"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_dsq` 取 `(self.cta_group_size * tile_n, self.tile_hdim, tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L100)

<a id="rule-b9ce05f3ed53d"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_dsq` 取 `(self.cta_group_size * tile_n, self.tile_hdim, tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L104)

<a id="rule-258cd4218437f"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_kq` 取 `(self.cta_group_size * tile_n, tile_m, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L94)

<a id="rule-69cfed54c5865"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_kq` 取 `(self.cta_group_size * tile_n, tile_m, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L98)

<a id="rule-6389d966f7dab"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_pdo` 取 `(self.cta_group_size * tile_n, self.tile_hdimv, tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L98)

<a id="rule-f1851976bcf28"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_pdo` 取 `(self.cta_group_size * tile_n, self.tile_hdimv, tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L102)

<a id="rule-201310e2c2ceb"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_vdo` 取 `(self.cta_group_size * tile_n, tile_m, self.tile_hdimv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L96)

<a id="rule-dec8021c69ebb"></a> `FlashAttentionBackwardSm100.__init__`。tile 配置 `self.mma_tiler_vdo` 取 `(self.cta_group_size * tile_n, tile_m, self.tile_hdimv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L100)

<a id="rule-61ed4e4ca4cc1"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.compute_warp_ids` 取 `(4, 5, 6, 7, 8, 9, 10, 11)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L137)

<a id="rule-b490bcdb470dc"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.compute_warp_ids` 取 `(4, 5, 6, 7, 8, 9, 10, 11)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L140)

<a id="rule-56c014055f378"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.empty_warp_id` 取 `15`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L141)

<a id="rule-efde4c5c24408"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.empty_warp_id` 取 `15`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L144)

<a id="rule-bf6e641a485c5"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.load_warp_id` 取 `13`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L139)

<a id="rule-27602752d932d"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.load_warp_id` 取 `13`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L142)

<a id="rule-fe9a793046609"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.mma_warp_id` 取 `12`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L138)

<a id="rule-c45ec5dd07e41"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.mma_warp_id` 取 `12`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L141)

<a id="rule-931bd820f19e4"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.reduce_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L136)

<a id="rule-8b0c6283cceaf"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.reduce_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L139)

<a id="rule-b318e788a5070"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.relay_warp_id` 取 `14`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L140)

<a id="rule-109d709fb22e4"></a> `FlashAttentionBackwardSm100.__init__`。warp 配置 `self.relay_warp_id` 取 `14`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L143)

<a id="rule-b5e3128c061c5"></a> `FlashAttentionBackwardSm100.__init__`。共享内存配置 `self.use_smem_dS_for_mma_dK` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L134)

<a id="rule-eb2433c025240"></a> `FlashAttentionBackwardSm100.__init__`。共享内存配置 `self.use_smem_dS_for_mma_dK` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L137)

<a id="rule-fdd1e3426b85f"></a> `FlashAttentionBackwardSm100.__init__`。分支 `not is_causal and (not is_local) or deterministic`。寄存器数 `self.num_regs_mma` 取 `104 if self.use_2cta_instrs else self.num_regs_load`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L205)

<a id="rule-5cdd0f6adbc30"></a> `FlashAttentionBackwardSm100.__init__`。分支 `not is_causal and (not is_local) or deterministic`。寄存器数 `self.num_regs_mma` 取 `104 if self.use_2cta_instrs else self.num_regs_load`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L208)

<a id="rule-93d6011eb3639"></a> `FlashAttentionBackwardSm100.__init__`。分支 `非（not is_causal and (not is_local) or deterministic）`。寄存器数 `self.num_regs_mma` 取 `104 if self.use_2cta_instrs else self.num_regs_load`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L210)

<a id="rule-2b2e4dd8a34ae"></a> `FlashAttentionBackwardSm100.__init__`。分支 `非（not is_causal and (not is_local) or deterministic）`。寄存器数 `self.num_regs_mma` 取 `104 if self.use_2cta_instrs else self.num_regs_load`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L213)

<a id="rule-4807baa727b9d"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。tile 配置 `self.sdK_epi_tile` 取 `(self.tile_n, math.gcd(128 // (self.dk_dtype.width // 8), self.tile_hdim // 2))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L408)

<a id="rule-6dfc11e6c7381"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。tile 配置 `self.sdK_epi_tile` 取 `(self.tile_n, math.gcd(128 // (self.dk_dtype.width // 8), self.tile_hdim // 2))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L411)

<a id="rule-94ae09403677b"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。tile 配置 `self.sdK_flat_epi_tile` 取 `self.tile_n * (self.tile_hdim // 2) // self.num_epi_stages`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L419)

<a id="rule-59004901d1d65"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。tile 配置 `self.sdK_flat_epi_tile` 取 `self.tile_n * (self.tile_hdim // 2) // self.num_epi_stages`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L422)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
