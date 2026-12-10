# SM100 · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-429ed83909237"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`。断言要求 `block_sparse_tensors` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L223)

<a id="rule-d1d6f18ecc224"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`。断言要求 `dQ_accum` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L232)

<a id="rule-a33813fe4e03c"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`。断言要求 （`aux_data.scalars` 对象是 `None`） 或 （`len(aux_data.scalars)` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L229)

<a id="rule-d3d540649dd01"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`。断言要求 （`aux_data.tensors` 对象是 `None`） 或 （`len(aux_data.tensors)` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L226)

<a id="rule-8e409d9ee5536"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`。断言要求 （`dQ_semaphore` 对象是 `None`） 且 （`dK_semaphore` 对象是 `None`） 且 （`dV_semaphore` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L220)

<a id="rule-fed9147d3577b"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`。断言要求 （`seqused_q` 对象是 `None`） 且 （`seqused_k` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L214)

<a id="rule-1ca99683d8779"></a> `BlackwellFusedMultiHeadAttentionBackward.__call__`。断言要求 （`window_size_left` 对象是 `None`） 且 （`window_size_right` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L217)

<a id="rule-090a763a1cd5b"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 `cluster_size` 属于 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L147)

<a id="rule-bbebea0f1b37a"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 `use_2cta_instrs`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L150)

<a id="rule-a837e67731732"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 以下条件不成立（`deterministic`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L143)

<a id="rule-196a953502d39"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 以下条件不成立（`has_aux_tensors`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L146)

<a id="rule-1d734b6bf313b"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 以下条件不成立（`is_local`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L133)

<a id="rule-afd9740890452"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 （`head_dim` 等于 `256`） 且 （`head_dim_v` 等于 `256`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L130)

<a id="rule-0043d9a0fae40"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 （`score_mod` 对象是 `None`） 且 （`score_mod_bwd` 对象是 `None`） 且 （`mask_mod` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L140)

<a id="rule-cc28e44cdf387"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 （`tile_m_dkdv` 等于 `128`） 且 （`tile_n_dkdv` 等于 `64`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L137)

<a id="rule-0d4d8ca6b55d4"></a> `BlackwellFusedMultiHeadAttentionBackward.__init__`。断言要求 （`tile_m_dq` 等于 `128`） 且 （`tile_n_dq` 等于 `128`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward.py#L134)

<a id="rule-354dfefb5c32c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.K_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L363)

<a id="rule-b566fef1f8819"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.Q_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L361)

<a id="rule-7f33069db1af3"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.V_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L367)

<a id="rule-b8e2431c87b65"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.dK_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L365)

<a id="rule-0247d398e43b2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.dV_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L369)

<a id="rule-520c365271df3"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；warp_idx == self.load_warp_id；cutlass.const_expr(varlen)`。断言要求 `isinstance(cumulative_s_k, cute.Tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1173)

<a id="rule-d77e45c39caf1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；warp_idx == self.load_warp_id；cutlass.const_expr(varlen)`。断言要求 `isinstance(cumulative_s_q, cute.Tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1172)

<a id="rule-bbd546cab1c59"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；非（warp_idx == self.load_warp_id）；warp_idx == self.mma_warp_id；cutlass.const_expr(varlen)`。断言要求 `isinstance(cumulative_s_k, cute.Tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1302)

<a id="rule-fcfa4fb1a62ca"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；非（warp_idx == self.load_warp_id）；warp_idx == self.mma_warp_id；cutlass.const_expr(varlen)`。断言要求 `isinstance(cumulative_s_q, cute.Tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1301)

<a id="rule-a71bc8d9defd9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx >= self.compute_warp_id[0] and warp_idx <= self.compute_warp_id[-1]；cutlass.const_expr(varlen)`。断言要求 `isinstance(cumulative_s_k, cute.Tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1400)

<a id="rule-c4120370446a4"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `cutlass.const_expr(self.use_clc_scheduler)；非（is_sched_warp）；非（warp_idx == self.load_warp_id）；非（warp_idx == self.mma_warp_id）；warp_idx >= self.compute_warp_id[0] and warp_idx <= self.compute_warp_id[-1]；cutlass.const_expr(varlen)`。断言要求 `isinstance(cumulative_s_q, cute.Tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1399)

<a id="rule-3c261e3a0c133"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `非（cutlass.const_expr(self.use_clc_scheduler)）；cutlass.const_expr(varlen)`。断言要求 `isinstance(cumulative_s_k, cute.Tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1512)

<a id="rule-2ab2572b91df1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`。分支 `非（cutlass.const_expr(self.use_clc_scheduler)）；cutlass.const_expr(varlen)`。断言要求 `isinstance(cumulative_s_q, cute.Tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1511)

<a id="rule-b334261b815f5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`。断言要求 `cute.size(zero_frg)` 等于 `V_frg_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2852)

<a id="rule-b58073707aefa"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.do_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L323)

<a id="rule-d7d975f98361b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L319)

<a id="rule-8966cd2783014"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.q_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L317)

<a id="rule-ea5fc3221e857"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.v_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L321)

<a id="rule-da35751cf96f4"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.do_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L331)

<a id="rule-835a56fdd71d2"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.k_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L327)

<a id="rule-3af1f8b3b4047"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L329)

<a id="rule-0d20a8f79ac94"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。断言要求 `mma_tiler[2]` 等于 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L68)

<a id="rule-09ba3092217ca"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__init__`。断言要求 （`mma_tiler[0]` 等于 `128`） 且 （`mma_tiler[1]` 等于 `128`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L67)

<a id="rule-44124c16bdc50"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `(cutlass.const_expr(cum_seqlen_k is not None)) and (非（cutlass.const_expr(k_rank == 5)）) and (非（cutlass.const_expr(k_rank == 3)）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L255)

<a id="rule-58e51d7d4a2f9"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `(cutlass.const_expr(cum_seqlen_q is not None)) and (非（cutlass.const_expr(q_rank == 5)）) and (非（cutlass.const_expr(q_rank == 3)）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L231)

<a id="rule-29d1385a1db1e"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `(非（cutlass.const_expr(cum_seqlen_k is not None)）) and (非（cutlass.const_expr(k_rank == 5)）) and (非（cutlass.const_expr(k_rank == 4)）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L264)

<a id="rule-27ee3d234fe22"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `(非（cutlass.const_expr(cum_seqlen_q is not None)）) and (非（cutlass.const_expr(q_rank == 5)）) and (非（cutlass.const_expr(q_rank == 4)）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L243)

<a id="rule-e637259ae899f"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.k_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L387)

<a id="rule-5089660387c48"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.q_major_mode != tcgen05.OperandMajorMode.K)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L385)

<a id="rule-27766f2aa6560"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `RuntimeError` 的分支条件为 `cutlass.const_expr(self.v_major_mode != tcgen05.OperandMajorMode.MN)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L389)

<a id="rule-5f0916268f0fe"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.k_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L393)

<a id="rule-bac1589bb1f2e"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。抛出 `TypeError` 的分支条件为 `cutlass.const_expr(self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L395)

<a id="rule-643525c054453"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。断言要求 `aux_data.scalars` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L200)

<a id="rule-db0ce0b66e283"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。断言要求 `aux_data.tensors` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L197)

<a id="rule-d18aa05c1ccd9"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。断言要求 `blocksparse_tensors` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L194)

<a id="rule-dcb5526164ff6"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。断言要求 `descale_tensors` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L209)

<a id="rule-3b05d12fd1438"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。断言要求 `learnable_sink` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L191)

<a id="rule-a7d779b9c0c0d"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。断言要求 以下条件不成立（`self.is_local`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L203)

<a id="rule-ba6fd033d7861"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。断言要求 （`mSeqUsedQ` 对象是 `None`） 且 （`mSeqUsedK` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L188)

<a id="rule-d763bfc3bca6f"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`。断言要求 （`window_size_left` 对象是 `None`） 且 （`window_size_right` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L206)

<a id="rule-3e98e324e73dd"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 `mask_mod` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L64)

<a id="rule-8e52a4bbf5865"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 `mma_tiler[2]` 等于 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L88)

<a id="rule-b56a3c3d50b45"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 `q_subtile_factor` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L71)

<a id="rule-e6dcc312e90df"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 `score_mod` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L63)

<a id="rule-c5bf6bc551f3e"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 以下条件不成立（`has_aux_tensors`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L65)

<a id="rule-5c2b65fa6b983"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 以下条件不成立（`is_split_kv`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L70)

<a id="rule-ca92c2f23fffc"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 以下条件不成立（`pack_gqa`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L69)

<a id="rule-65a44e2562703"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 以下条件不成立（`paged_kv_non_tma`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L66)

<a id="rule-38b95dcd7b59d"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 （`head_dim` 等于 `256`） 且 （`head_dim_v` 等于 `256`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L60)

<a id="rule-6bfacf7369505"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 （`m_block_size` 等于 `128`） 且 （`n_block_size` 等于 `128`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L74)

<a id="rule-2edaa69f62991"></a> `BlackwellFusedMultiHeadAttentionForward.__init__`。断言要求 （`mma_tiler[0]` 等于 `128`） 且 （`mma_tiler[1]` 等于 `128`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L87)

<a id="rule-ba067bea38d56"></a> `FlashAttentionBackwardSm100.__call__`。抛出 `RuntimeError` 的分支条件为 （`const_expr(not self.dKV_postprocess)`） 且 （`const_expr(dK_major_mode != tcgen05.OperandMajorMode.K)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L558)

<a id="rule-bb2f494987075"></a> `FlashAttentionBackwardSm100.__call__`。抛出 `RuntimeError` 的分支条件为 （`const_expr(not self.dKV_postprocess)`） 且 （`const_expr(dK_major_mode != tcgen05.OperandMajorMode.K)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L562)

<a id="rule-c733aac7daf90"></a> `FlashAttentionBackwardSm100.__call__`。抛出 `RuntimeError` 的分支条件为 （`const_expr(not self.dKV_postprocess)`） 且 （`const_expr(dV_major_mode != tcgen05.OperandMajorMode.K)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L560)

<a id="rule-13da5fb9b2b6f"></a> `FlashAttentionBackwardSm100.__call__`。抛出 `RuntimeError` 的分支条件为 （`const_expr(not self.dKV_postprocess)`） 且 （`const_expr(dV_major_mode != tcgen05.OperandMajorMode.K)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L564)

<a id="rule-cfd223ddae3b5"></a> `FlashAttentionBackwardSm100.__call__`。断言要求 `sdK_bytes` 不超过 `sQ_alloc_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L752)

<a id="rule-5bbfd8ed50df1"></a> `FlashAttentionBackwardSm100.__call__`。断言要求 `sdK_bytes` 不超过 `sQ_alloc_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L752)

<a id="rule-a8752cd2026af"></a> `FlashAttentionBackwardSm100.__call__`。断言要求 `sdV_bytes` 不超过 `sdO_alloc_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L751)

<a id="rule-00001a2a2fd22"></a> `FlashAttentionBackwardSm100.__call__`。断言要求 `sdV_bytes` 不超过 `sdO_alloc_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L751)

<a id="rule-8ac7f20a0de40"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.dKV_postprocess)`。断言要求 `self.dk_dtype.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L485)

<a id="rule-c8cbbbfbc818d"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.dKV_postprocess)`。断言要求 `self.dk_dtype.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L489)

<a id="rule-f1c3ecdc7e3bc"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.dKV_postprocess)`。断言要求 `self.dv_dtype.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L486)

<a id="rule-15f88bbb797a4"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.dKV_postprocess)`。断言要求 `self.dv_dtype.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L490)

<a id="rule-26003471f3d4e"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.deterministic and self.qhead_per_kvhead > 1)`。断言要求 `mdK_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L524)

<a id="rule-6b9d0353c52b7"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.deterministic and self.qhead_per_kvhead > 1)`。断言要求 `mdK_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L528)

<a id="rule-59ef8761a0144"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.deterministic and self.qhead_per_kvhead > 1)`。断言要求 `mdV_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L525)

<a id="rule-66fc26ed5c442"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.deterministic and self.qhead_per_kvhead > 1)`。断言要求 `mdV_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L529)

<a id="rule-a6342bbe65cbb"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.deterministic)`。断言要求 `mdQ_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L520)

<a id="rule-9168c3edd2228"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.deterministic)`。断言要求 `mdQ_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L524)

<a id="rule-cab7e219e7914"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.use_2cta_instrs)`。断言要求 `blocksparse_tensors` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L926)

<a id="rule-afcf5295ee6a0"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.use_2cta_instrs)`。断言要求 `blocksparse_tensors` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L926)

<a id="rule-3b67268f3d488"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.use_2cta_instrs)`。断言要求 `sdK_bytes` 不超过 `sK_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L758)

<a id="rule-1db8dba236184"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.use_2cta_instrs)`。断言要求 `sdK_bytes` 不超过 `sK_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L758)

<a id="rule-37d6d3c302b47"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.use_2cta_instrs)`。断言要求 `sdV_bytes` 不超过 `sV_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L757)

<a id="rule-5195990309351"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.use_2cta_instrs)`。断言要求 `sdV_bytes` 不超过 `sV_bytes`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L757)

<a id="rule-cde9f243df9e2"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.use_block_sparsity or aux_data.tensors is not None)`。断言要求 `all((x is None for x in (mCuSeqlensQ, mCuSeqlensK, mSeqUsedQ, mSeqUsedK)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L933)

<a id="rule-9af58ca5eac45"></a> `FlashAttentionBackwardSm100.__call__`。分支 `const_expr(self.use_block_sparsity or aux_tensors is not None)`。断言要求 `all((x is None for x in (mCuSeqlensQ, mCuSeqlensK, mSeqUsedQ, mSeqUsedK)))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L933)

<a id="rule-94f087163bba5"></a> `FlashAttentionBackwardSm100.__call__`。分支 `非（const_expr(self.spt_override is None)）`。断言要求 `self.spt_override` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L708)

<a id="rule-492d507b0b3e8"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 `cluster_size` 属于 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L107)

<a id="rule-508ff54f8f071"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 `cluster_size` 属于 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L111)

<a id="rule-44277c1202182"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 `self.num_regs_reduce + self.num_regs_compute * 2 + max(self.num_regs_load, self.num_regs_mma)` 不超过 `512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L225)

<a id="rule-fc384ba192296"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 `self.num_regs_reduce + self.num_regs_compute * 2 + max(self.num_regs_load, self.num_regs_mma)` 不超过 `512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L228)

<a id="rule-cdd686eb192c0"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 `self.tile_hdimv` 不超过 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L84)

<a id="rule-13af1a5f32417"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 `self.tile_hdimv` 不超过 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L82)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
