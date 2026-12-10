# SM100 · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-608c826b7c8a8"></a> `sm100_hd256_2cta_fmha_backward_dkdvkernel`。坐标布局 `LAYOUT_RANK_CONSTANT` 取 `3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L37)

<a id="rule-a17e713708e04"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L425)

<a id="rule-81a588b7b4d92"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。tile 配置 `epi_tile_dKV` 取 `(self.cta_tiler[1], epi_cols_dKV)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L603)

<a id="rule-f4fe250c5bbb5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。几何形状 `a_smem_shape_mn_k` 取 `(cute.size(a_smem_shape[0][0]) * a_smem_shape[1], cute.size(a_smem_shape[0][1]) * a_smem_shape[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L475)

<a id="rule-de03eb7d88a16"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。几何形状 `problem_shape_mbh` 取 `(cute.ceil_div(K_val, self.cta_tiler[1]), cute.size(B), cute.size(H_K))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L718)

<a id="rule-0162faba07a23"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。几何形状 `problem_shape` 取 `(Q.shape[1], K.shape[1], Q.shape[4], ((h_r, h_k), b))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L232)

<a id="rule-62a0252664726"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。流水级数 `num_epi_stages_dKV` 取 `self.cta_tiler[2] // num_compute_wgs // epi_cols_dKV`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L602)

<a id="rule-bb57b77e3b92a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。流水级数 `total_epi_stages` 取 `num_compute_wgs * num_epi_stages_dKV`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L604)

<a id="rule-3ba29f602b80a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L145)

<a id="rule-3ebce4e97f952"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。tile 配置 `self.KQ_mma_tiler` 取 `(cta_tiler[1] * 2, cta_tiler[0], cta_tiler[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L116)

<a id="rule-8ff4ed1584a72"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。tile 配置 `self.PdO_mma_tiler` 取 `(cta_tiler[1] * 2, cta_tiler[2], cta_tiler[0])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L128)

<a id="rule-809f812a4bbd1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。tile 配置 `self.VdO_mma_tiler` 取 `(cta_tiler[1] * 2, cta_tiler[0], cta_tiler[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L122)

<a id="rule-5e1ff88f5d363"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。tile 配置 `self.dSK_mma_tiler` 取 `(cta_tiler[0] * 2, cta_tiler[2], cta_tiler[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L140)

<a id="rule-240f7477d6a9e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。tile 配置 `self.dSQ_mma_tiler` 取 `(cta_tiler[1] * 2, cta_tiler[2], cta_tiler[0])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L134)

<a id="rule-72d76dcad184a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。warp 数 `self.num_compute_warps` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L160)

<a id="rule-7eb3f7f656414"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。warp 配置 `self.compute_warp_id` 取 `(0, 1, 2, 3, 4, 5, 6, 7)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L155)

<a id="rule-b6157cbfbb984"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。warp 配置 `self.empty_warp_id` 取 `10`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L158)

<a id="rule-8cc4680446cb0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。warp 配置 `self.load_warp_id` 取 `9`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L157)

<a id="rule-7137e90a7b729"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L156)

<a id="rule-96eeae9a48480"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。warp 配置 `self.sched_warp_id` 取 `10 if use_clc_scheduler else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L109)

<a id="rule-249930744e63e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。寄存器数 `self.num_regs_mma` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L180)

<a id="rule-77429ebe5f66e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * (self.num_compute_warps + 4)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L165)

<a id="rule-de3ffa9f070a0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L164)

<a id="rule-702f91efea90c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.compute_mma_P_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L197)

<a id="rule-a460ab71a52bc"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.compute_mma_dS_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L198)

<a id="rule-98c58f309196b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.load_mma_K_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L189)

<a id="rule-c0222064b1931"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.load_mma_QT_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L191)

<a id="rule-ee260b788f92b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.load_mma_Q_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L188)

<a id="rule-cb53ceb350737"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.load_mma_V_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L190)

<a id="rule-cf06b6631a0e4"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.load_mma_dO_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L192)

<a id="rule-f54e0f73495ae"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.mma_compute_S_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L195)

<a id="rule-2f6fdbf2da1c7"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.mma_compute_dKdV_stage` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L199)

<a id="rule-be868b635abe9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。MMA 组织 `self.mma_compute_dP_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L196)

<a id="rule-eba050da4d984"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。分支 `cutlass.const_expr(self.use_clc_scheduler)`。数量 `self.num_clc_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L202)

<a id="rule-e724a1796f25c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`。参与组或分组 `num_warp_groups` 取 `self.num_compute_warps // 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2524)

<a id="rule-b62213da81cdf"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`。缩放项 `softmax_scale_log2_e` 取 `scale_softmax * log2_e`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2621)

<a id="rule-f721950522d7a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`。分支 `cutlass.const_expr(self.is_causal)`。tile 配置 `offset_partial_tile` 取 `(K - Q) % self.tile_shape_K`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2571)

<a id="rule-29556f7a8517e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`。分支 `cutlass.const_expr(self.is_causal)`。块配置 `q_block_min_unaligned` 取 `(blk_coord_k * self.tile_shape_K + Q - K - self.window_size_right) // self.tile_shape_Q`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2564)

<a id="rule-77087e1476aac"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(KQ_tiled_mma.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L846)

<a id="rule-99f76a6131f16"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)`。线程数 `num_clc_consumer_threads` 取 `self.threads_per_warp * (1 + cluster_size * (len(self.compute_warp_id) + 1 + 1))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1052)

<a id="rule-4fde2173b7a1a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；warp_idx == self.load_warp_id；iter_count <= 0；blk_coord_k * self.tile_shape_K < seqlen_k_cur_batch`。几何形状 `problem_shape_cur_batch` 取 `(seqlen_q_cur_batch, seqlen_k_cur_batch, problem_shape[2], problem_shape[3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1195)

<a id="rule-87a64cfc693ce"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；warp_idx == self.load_warp_id；非（iter_count <= 0）`。几何形状 `problem_shape_cur_batch` 取 `(seqlen_q_cur_batch, seqlen_k_cur_batch, problem_shape[2], problem_shape[3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1205)

<a id="rule-6cfe7c8e1ffdc"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；非（warp_idx == self.load_warp_id）；warp_idx == self.mma_warp_id；iter_count <= 0；blk_coord_k * self.tile_shape_K < seqlen_k_cur_batch`。几何形状 `problem_shape_cur_batch` 取 `(seqlen_q_cur_batch, seqlen_k_cur_batch, problem_shape[2], problem_shape[3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1324)

<a id="rule-cc231795e201d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx >= self.compute_warp_id[0] and warp_idx <= self.compute_warp_id[-1]；非（iter_count <= 0）`。几何形状 `problem_shape_cur_batch` 取 `(seqlen_q_cur_batch, seqlen_k_cur_batch, problem_shape[2], problem_shape[3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1432)

<a id="rule-4b948c3d4ac62"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `该源位置选中的条件分支`。几何形状 `problem_shape_cur_batch` 取 `(seqlen_q_cur_batch, seqlen_k_cur_batch, problem_shape[2], problem_shape[3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1422)

<a id="rule-b7f09acecafbd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `非（cutlass.const_expr(self.use_clc_scheduler)）`。几何形状 `problem_shape_cur_batch` 取 `(seqlen_q_cur_batch, seqlen_k_cur_batch, problem_shape[2], problem_shape[3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1533)

<a id="rule-95ccb26a9e92f"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`。tile 配置 `epi_tile_dKV` 取 `(self.cta_tiler[1], epi_cols_dKV)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2946)

<a id="rule-a27a7c3517ff8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`。参与组或分组 `num_warp_groups` 取 `self.num_compute_warps // 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2923)

<a id="rule-a6577d07eff44"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`。流水级数 `num_epi_stages_dKV` 取 `self.cta_tiler[2] // num_warp_groups // epi_cols_dKV`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2944)

<a id="rule-248df4a9dfc27"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`。流水级数 `total_epi_stages` 取 `num_warp_groups * num_epi_stages_dKV`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2945)

<a id="rule-e724ca104980e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`。线程数 `cta_threads` 取 `self.num_compute_warps * self.threads_per_warp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3017)

<a id="rule-e966a2bb90a9f"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`。线程数 `num_zero_epi_threads` 取 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2834)

<a id="rule-d24b90124fd22"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_Q_block_min_max`。分支 `cutlass.const_expr(self.is_causal or self.has_sliding_window)`。块配置 `Q_block_min_tmp` 取 `(blk_coord_k_for_min * self.tile_shape_K + seq_Q - seq_K - self.window_size_right) // self.tile_shape_Q`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1737)

<a id="rule-690b3ea3f41ca"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_Q_block_min_max`。分支 `cutlass.const_expr(self.is_causal or self.has_sliding_window)`。块配置 `Q_block_min_tmp` 取 `Q_block_min_tmp - Q_block_min_tmp % 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1741)

<a id="rule-beb80bb52b591"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_workspace_tensor`。缩放项 `scaled_lse_iter` 取 `sum_OdO_iter + sum_OdO_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3133)

<a id="rule-55275d5d5649a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`。tile 配置 `mma_tile_coord_m` 取 `blk_coord_k // cute.size(KQ_tiled_mma.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1812)

<a id="rule-3cfadfba7098c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`。tile 配置 `mma_tile_coord_v` 取 `blk_coord_k % cute.size(KQ_tiled_mma.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1811)

<a id="rule-7187ef5df35f5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`。数量 `async_copy_num_elts` 取 `sLSE.shape[0] // self.threads_per_warp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1923)

<a id="rule-4099a17653fc5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`。线程布局 `thread_idx` 取 `tidx % self.threads_per_warp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1922)

<a id="rule-08213656df674"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`。warp 配置 `warp_col_idx` 取 `warp_idx // 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2406)

<a id="rule-113260a54c27d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`。warp 配置 `warp_idx` 取 `dp_idx // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2404)

<a id="rule-499e434b240c5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`。warp 配置 `warp_row_idx` 取 `warp_idx % 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2405)

<a id="rule-c8cc90bd08a89"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`。几何形状 `tmp_shape` 取 `((32, 2), (16, 2, 2, 2))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2397)

<a id="rule-de6f5483b10e1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`。步幅 `tmp_stride` 取 `((64, 32 * 64), (1, 16, 32, 64 * 64))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2398)

<a id="rule-9a227baec8748"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`。warp 配置 `warp_col_idx` 取 `warp_idx // 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2444)

<a id="rule-0053d359bf736"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`。warp 配置 `warp_idx` 取 `dp_idx // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2442)

<a id="rule-26fc2770e3fa8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`。warp 配置 `warp_row_idx` 取 `warp_idx % 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2443)

<a id="rule-84bc556c4c3e2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`。几何形状 `tmp_shape` 取 `((32, 2), (8, 2, 2, 2))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2438)

<a id="rule-293fb39a04f70"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`。步幅 `tmp_stride` 取 `((64, 32 * 64), (1, 8, 16, 32))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2439)

<a id="rule-7cdc7d6a759d9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma64x64`。几何形状 `tmp_shape` 取 `((8, 2, 4), (2, 4, 2, 2, 2))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2342)

<a id="rule-1bc3a51e18331"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma64x64`。步幅 `tmp_stride` 取 `((64, 512, 1024), (1, 2, 8, 16, 32))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2343)

<a id="rule-a18e1dbc63c3f"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L366)

<a id="rule-5ca43b8a44f92"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。tile 配置 `epi_tile_dQ` 取 `(self.epi_tile[0], epi_cols_dQ)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L482)

<a id="rule-1752282a4d003"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。tile 配置 `self.tilePlikeFP32` 取 `self.qk_mma_tiler[1] // Float32.width * self.q_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L295)

<a id="rule-fb4af10108432"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。步幅 `stride_b_lse` 取 `h_r64 * h_k64 * s_lse64 if cum_seqlen_q is None else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L200)

<a id="rule-9f7b8019ce224"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L94)

<a id="rule-19aa026155d7b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。tile 配置 `self.cta_tiler` 取 `(mma_tiler[0], mma_tiler[1], mma_tiler[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L69)

<a id="rule-6d63adcb8d732"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。tile 配置 `self.dsk_mma_tiler` 取 `(2 * mma_tiler[0], min(self.cta_tiler[2], 128) if split_head else self.cta_tiler[2], mma_tiler[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L80)

<a id="rule-66cc62109681a"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。tile 配置 `self.qk_mma_tiler` 取 `(2 * mma_tiler[0], mma_tiler[1], min(self.cta_tiler[2], 128) if split_head else self.cta_tiler[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L74)

<a id="rule-5d3785af2278a"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。warp 配置 `self.compute_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L100)

<a id="rule-aaa61d1282b8e"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。warp 配置 `self.empty_warp_id` 取 `(10, 11)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L104)

<a id="rule-bc3338a180d80"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。warp 配置 `self.epilogue_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L101)

<a id="rule-dad51b2012626"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。warp 配置 `self.load_warp_id` 取 `9`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L103)

<a id="rule-cb90845dc7921"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L102)

<a id="rule-08fd4e2a70386"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。warp 配置 `self.sched_warp_id` 取 `self.empty_warp_id[0] if use_clc_scheduler else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L105)

<a id="rule-3a4dc381ff3ef"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。几何形状 `self.tmem_warp_shape_mn` 取 `(4, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L95)

<a id="rule-3935f88c232e9"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。块配置 `self.dsk_block_tiler` 取 `(self.dsk_mma_tiler[0] // 2, self.dsk_mma_tiler[1], self.dsk_mma_tiler[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L86)

<a id="rule-cb68cb1a5c123"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。寄存器数 `self.num_regs_epilogue` 取 `160`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L134)

<a id="rule-7304cf3b93a3f"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * len((*self.compute_warp_ids, *self.epilogue_warp_ids, self.mma_warp_id, self.load_warp_id, *self.empty_warp_id))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L114)

<a id="rule-879dfe4987efc"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L113)

<a id="rule-764e8e48e852b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel._setup_attributes`。分支 `cutlass.const_expr(self.use_clc_scheduler)`。数量 `self.num_clc_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L152)

<a id="rule-a6e5ab99b8bc8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`。tile 配置 `tilePlikeFP32` 取 `tdPtdP_slice.shape[1] // Float32.width * self.q_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2172)

<a id="rule-9577533fa0db1"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.compute_warp_ids))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2079)

<a id="rule-c0307cd00d26a"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`。缩放项 `softmax_scale_log2_e` 取 `scale_softmax * log2_e`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2108)

<a id="rule-73ea7857692cb"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`。tile 配置 `epi_tile_dQ` 取 `(epi_tile[0], epi_cols_dQ)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2213)

<a id="rule-5ddf2d3aa12c8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`。流水级数 `num_epi_stages_dQ` 取 `epi_tile[1] // epi_cols_dQ`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2212)

<a id="rule-c9f2f5d66fdf0"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * len(self.epilogue_warp_ids))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2226)

<a id="rule-89572063002be"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue_write_zero`。线程数 `num_epi_threads` 取 `self.threads_per_warp * len(self.epilogue_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2298)

<a id="rule-3f214fc606a87"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(qk_tiled_mma.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L641)

<a id="rule-073b602878e27"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`。分支 `cutlass.const_expr(self.use_clc_scheduler)`。线程数 `num_clc_consumer_threads` 取 `self.threads_per_warp * (1 + cluster_size * (len(self.compute_warp_ids) + len(self.epilogue_warp_ids) + 1 + 1))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L768)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
