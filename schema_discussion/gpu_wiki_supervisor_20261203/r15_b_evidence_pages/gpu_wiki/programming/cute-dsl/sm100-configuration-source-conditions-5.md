# SM100 · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e484a5f8b42be"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `const_expr(self.use_tma_O or not self.pack_gqa)`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2443)

<a id="rule-a58ea6ea29513"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `const_expr(self.use_tma_O or not self.pack_gqa)`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2215)

<a id="rule-1c49208b5fbdc"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `has_work`。缩放项 `scale` 取 `scale * v_descale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2548)

<a id="rule-12b6c687fcdda"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `total_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2467)

<a id="rule-8decaf2f92653"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `total_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2236)

<a id="rule-484a13c8d63e7"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `total_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2589)

<a id="rule-6669c875b730f"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `非（has_work）`。tile 配置 `gmem_tiled_copy_O_for_empty_tile` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2578)

<a id="rule-840800eea673f"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `非（has_work）`。tile 配置 `gmem_tiled_copy_O_for_empty_tile` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2346)

<a id="rule-3f7e9b37d8748"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `非（has_work）`。tile 配置 `gmem_tiled_copy_O_for_empty_tile` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2724)

<a id="rule-a07e80f45d0f0"></a> `FlashAttentionForwardSm100.correction_rescale`。尺寸 `corr_tile_size` 取 `16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2695)

<a id="rule-55ff2142d56f6"></a> `FlashAttentionForwardSm100.correction_rescale`。尺寸 `corr_tile_size` 取 `16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2462)

<a id="rule-61476c88cb07e"></a> `FlashAttentionForwardSm100.correction_rescale`。尺寸 `corr_tile_size` 取 `16`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2843)

<a id="rule-0641fe4380063"></a> `FlashAttentionForwardSm100.epilogue_s2g`。分支 `const_expr(not self.is_split_kv) or n_block_min < n_block_max`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3071)

<a id="rule-1fa816d385c6a"></a> `FlashAttentionForwardSm100.epilogue_s2g`。分支 `const_expr(not self.is_split_kv) or n_block_min < n_block_max；const_expr(self.use_tma_O or not self.pack_gqa)`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2659)

<a id="rule-b545c411cb359"></a> `FlashAttentionForwardSm100.epilogue_s2g`。分支 `const_expr(not self.is_split_kv) or n_block_min < n_block_max；非（const_expr(self.use_tma_O)）`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2690)

<a id="rule-82f967a30c8b7"></a> `FlashAttentionForwardSm100.epilogue_s2g`。分支 `const_expr(not self.is_split_kv) or n_block_min < n_block_max；非（const_expr(self.use_tma_O)）`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3113)

<a id="rule-88739795bbcc1"></a> `FlashAttentionForwardSm100.epilogue_s2g`。分支 `has_work；const_expr(self.use_tma_O or not self.pack_gqa)`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2893)

<a id="rule-1c790151a99a1"></a> `FlashAttentionForwardSm100.epilogue_s2g`。分支 `has_work；非（const_expr(self.use_tma_O)）`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2924)

<a id="rule-c77a06a593607"></a> `FlashAttentionForwardSm100.kernel`。步幅 `tP_stage_stride` 取 `(self.tmem_p_offset[1] - self.tmem_p_offset[0]) * tP_width_ratio`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1052)

<a id="rule-3a43f4964ed77"></a> `FlashAttentionForwardSm100.kernel`。步幅 `tP_stage_stride` 取 `(self.tmem_p_offset[1] - self.tmem_p_offset[0]) * tP_width_ratio`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L947)

<a id="rule-1cc8cc5f83557"></a> `FlashAttentionForwardSm100.kernel`。步幅 `tP_stage_stride` 取 `(self.tmem_p_offset[1] - self.tmem_p_offset[0]) * tP_width_ratio`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1113)

<a id="rule-5d0189b4470a2"></a> `FlashAttentionForwardSm100.kernel`。分支 `const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)`。tile 配置 `mma_tile_coord_v` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L866)

<a id="rule-8539b0ec344ee"></a> `FlashAttentionForwardSm100.kernel`。分支 `const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)`。tile 配置 `mma_tile_coord_v` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L761)

<a id="rule-58b2d9d895630"></a> `FlashAttentionForwardSm100.kernel`。分支 `const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)`。tile 配置 `mma_tile_coord_v` 取 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L915)

<a id="rule-11da55c6dfe60"></a> `FlashAttentionForwardSm100.kernel`。分支 `const_expr(self.use_clc_scheduler)`。warp 数 `num_clc_consumer_warps_per_cta` 取 `self.threads_per_cta // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1099)

<a id="rule-f45242016b114"></a> `FlashAttentionForwardSm100.kernel`。分支 `const_expr(self.use_clc_scheduler)`。warp 数 `num_clc_consumer_warps` 取 `num_clc_consumer_warps_per_cta * self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1101)

<a id="rule-fde25b98ee641"></a> `FlashAttentionForwardSm100.kernel`。分支 `非（const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)）`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L868)

<a id="rule-403dadc736f03"></a> `FlashAttentionForwardSm100.kernel`。分支 `非（const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)）`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L763)

<a id="rule-b60e4da136e4b"></a> `FlashAttentionForwardSm100.kernel`。分支 `非（const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)）`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L917)

<a id="rule-72e24a8f6721b"></a> `FlashAttentionForwardSm100.load`。tile 配置 `tiler_gQ` 取 `(self.mma_tiler_qk[0] * self.q_stage, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1380)

<a id="rule-7154738d7d44d"></a> `FlashAttentionForwardSm100.load`。线程数 `num_load_threads` 取 `len(self.load_warp_ids) * cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1346)

<a id="rule-0d65a47f43853"></a> `FlashAttentionForwardSm100.load`。线程数 `num_load_threads` 取 `len(self.load_warp_ids) * cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1185)

<a id="rule-45b86553e9e43"></a> `FlashAttentionForwardSm100.load`。线程数 `num_load_threads` 取 `len(self.load_warp_ids) * cute.arch.WARP_SIZE`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1366)

<a id="rule-2d5aba462527a"></a> `FlashAttentionForwardSm100.load`。分支 `const_expr(not self.use_block_sparsity)；const_expr(not self.is_split_kv) or n_block_min < n_block_max`。块配置 `n_block_first` 取 `n_block_max - 1 if n_block_max > 0 else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1477)

<a id="rule-cdbdd9037d57b"></a> `FlashAttentionForwardSm100.load`。分支 `const_expr(not self.use_block_sparsity)；const_expr(not self.is_split_kv) or n_block_min < n_block_max`。块配置 `n_block_first` 取 `n_block_max - 1 if n_block_max > 0 else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1317)

<a id="rule-8c7a84879ebe2"></a> `FlashAttentionForwardSm100.load`。分支 `const_expr(not self.use_block_sparsity)；const_expr(not self.is_split_kv) or n_block_min < n_block_max`。块配置 `n_block_first` 取 `n_block_max - 1 if n_block_max > 0 else 0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1492)

<a id="rule-0d1a455e7cbd3"></a> `FlashAttentionForwardSm100.load`。分支 `const_expr(not self.use_block_sparsity)；const_expr(not self.is_split_kv) or n_block_min < n_block_max`。块配置 `n_block` 取 `n_block_max - 2 - i`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1499)

<a id="rule-909ceae345950"></a> `FlashAttentionForwardSm100.load`。分支 `const_expr(not self.use_block_sparsity)；const_expr(not self.is_split_kv) or n_block_min < n_block_max`。块配置 `n_block` 取 `n_block_max - 2 - i`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1339)

<a id="rule-69a0d98b9fb8a"></a> `FlashAttentionForwardSm100.load`。分支 `const_expr(not self.use_block_sparsity)；const_expr(not self.is_split_kv) or n_block_min < n_block_max`。块配置 `n_block` 取 `n_block_max - 2 - i`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1533)

<a id="rule-e6015b5008ab9"></a> `FlashAttentionForwardSm100.load`。分支 `const_expr(self.use_tma_Q)`。tile 配置 `tiler_gQ` 取 `(self.mma_tiler_qk[0] * self.q_stage, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1390)

<a id="rule-d1df27e528bff"></a> `FlashAttentionForwardSm100.load`。分支 `const_expr(self.use_tma_Q)`。tile 配置 `tiler_gQ` 取 `(self.mma_tiler_qk[0] * self.q_stage, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1230)

<a id="rule-a904e614045f7"></a> `FlashAttentionForwardSm100.mma`。MMA 组织 `(qk_mma_idesc, pv_mma_idesc)` 取 `(sm100_desc.mma_op_to_idesc(qk_mma_op), sm100_desc.mma_op_to_idesc(pv_mma_op))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1576)

<a id="rule-f151b57a2f097"></a> `FlashAttentionForwardSm100.mma`。MMA 组织 `(qk_mma_idesc, pv_mma_idesc)` 取 `(sm100_desc.mma_op_to_idesc(qk_mma_op), sm100_desc.mma_op_to_idesc(pv_mma_op))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1414)

<a id="rule-44b16ed9ee41d"></a> `FlashAttentionForwardSm100.mma`。MMA 组织 `(qk_mma_idesc, pv_mma_idesc)` 取 `(sm100_desc.mma_op_to_idesc(qk_mma_op), sm100_desc.mma_op_to_idesc(pv_mma_op))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1619)

<a id="rule-6e508321e177c"></a> `FlashAttentionForwardSm100.mma`。MMA 组织 `(qk_mma_op, pv_mma_op)` 取 `(tiled_mma_qk.op, tiled_mma_pv.op)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1575)

<a id="rule-a3a95f34a28c4"></a> `FlashAttentionForwardSm100.mma`。MMA 组织 `(qk_mma_op, pv_mma_op)` 取 `(tiled_mma_qk.op, tiled_mma_pv.op)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1413)

<a id="rule-e0f7ebba1c287"></a> `FlashAttentionForwardSm100.mma`。MMA 组织 `(qk_mma_op, pv_mma_op)` 取 `(tiled_mma_qk.op, tiled_mma_pv.op)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1618)

<a id="rule-108720e4496f7"></a> `FlashAttentionForwardSm100.mma`。tile 配置 `process_tile` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1662)

<a id="rule-8a430c0f5afcf"></a> `FlashAttentionForwardSm100.mma`。tile 配置 `process_tile` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1499)

<a id="rule-ddbc9064db486"></a> `FlashAttentionForwardSm100.mma`。tile 配置 `process_tile` 取 `False`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1715)

<a id="rule-309e4d849cc06"></a> `FlashAttentionForwardSm100.mma`。步幅 `sQ_stage_stride` 取 `sQ.layout.stride[-1] * sQ.element_type.width // 8 >> 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1587)

<a id="rule-8bf5ae6861d38"></a> `FlashAttentionForwardSm100.mma`。步幅 `sQ_stage_stride` 取 `sQ.layout.stride[-1] * sQ.element_type.width // 8 >> 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1424)

<a id="rule-89869aba61ca3"></a> `FlashAttentionForwardSm100.mma`。步幅 `sQ_stage_stride` 取 `sQ.layout.stride[-1] * sQ.element_type.width // 8 >> 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1640)

<a id="rule-a577b11730046"></a> `FlashAttentionForwardSm100.mma`。分支 `const_expr(self.q_stage == 1)`。步幅 `sQ_stage_stride` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1589)

<a id="rule-6ceb40eefcb9b"></a> `FlashAttentionForwardSm100.mma`。分支 `const_expr(self.q_stage == 1)`。步幅 `sQ_stage_stride` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1426)

<a id="rule-887e839238a35"></a> `FlashAttentionForwardSm100.mma`。分支 `const_expr(self.q_stage == 1)`。步幅 `sQ_stage_stride` 取 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1642)

<a id="rule-5a6ecc32a4534"></a> `FlashAttentionForwardSm100.mma`。分支 `process_tile and is_leader_cta`。块配置 `block_loop_count` 取 `block_iter_count - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1720)

<a id="rule-3e612aaba052a"></a> `FlashAttentionForwardSm100.mma`。分支 `process_tile and is_leader_cta`。块配置 `block_loop_count` 取 `block_iter_count - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1554)

<a id="rule-818be7485e483"></a> `FlashAttentionForwardSm100.mma`。分支 `process_tile and is_leader_cta`。块配置 `block_loop_count` 取 `block_iter_count - 1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1777)

<a id="rule-5c54d134e5531"></a> `FlashAttentionForwardSm100.mma`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `block_iter_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1679)

<a id="rule-66a4e84591c23"></a> `FlashAttentionForwardSm100.mma`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `block_iter_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1513)

<a id="rule-d6038b3d14c0f"></a> `FlashAttentionForwardSm100.mma`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `block_iter_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1731)

<a id="rule-f71686f9e8a4a"></a> `FlashAttentionForwardSm100.mma`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv)`。tile 配置 `process_tile` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1681)

<a id="rule-ad55d8e9b74a9"></a> `FlashAttentionForwardSm100.mma`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv)`。tile 配置 `process_tile` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1515)

<a id="rule-19d76412a4842"></a> `FlashAttentionForwardSm100.mma`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv)`。tile 配置 `process_tile` 取 `True`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1733)

<a id="rule-de0d0af319484"></a> `FlashAttentionForwardSm100.softmax_loop`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1910)

<a id="rule-29319ce782448"></a> `FlashAttentionForwardSm100.softmax_loop`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1717)

<a id="rule-bcb808331d7d5"></a> `FlashAttentionForwardSm100.softmax_loop`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1964)

<a id="rule-89faa57fa6284"></a> `FlashAttentionForwardSm100.softmax_loop`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1917)

<a id="rule-32a9e69a5d3de"></a> `FlashAttentionForwardSm100.softmax_loop`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1724)

<a id="rule-83f91eb82ed07"></a> `FlashAttentionForwardSm100.softmax_loop`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1974)

<a id="rule-0a12801cbfd1f"></a> `FlashAttentionForwardSm100.softmax_loop`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1951)

<a id="rule-5df2314998949"></a> `FlashAttentionForwardSm100.softmax_loop`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1755)

<a id="rule-8a9743c63250d"></a> `FlashAttentionForwardSm100.softmax_loop`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2005)

<a id="rule-7f20edc7d6be2"></a> `FlashAttentionForwardSm100.softmax_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1907)

<a id="rule-9da7d3b921dd9"></a> `FlashAttentionForwardSm100.softmax_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1715)

<a id="rule-34c6d35bf702d"></a> `FlashAttentionForwardSm100.softmax_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1961)

<a id="rule-7f46a933c4f46"></a> `FlashAttentionForwardSm100.softmax_loop`。缩放项 `rescale_threshold` 取 `8.0 if const_expr(self.q_dtype.width == 16) else 4.0 if const_expr(self.q_dtype.width == 8) else 0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2022)

<a id="rule-718ab716a4a38"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale_eff` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2017)

<a id="rule-fdf5c457eaf7b"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale_log2_eff` 取 `softmax_scale_log2 * qk_descale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2016)

<a id="rule-6c19ef66c22dc"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `const_expr(self.use_block_sparsity)；const_expr(aux_tensors is not None)`。tile 配置 `m_tile_end` 取 `(self.q_stage * m_block + stage + 1) * self.cta_group_size * self.m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2087)

<a id="rule-e0867d0267b3a"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `const_expr(self.use_block_sparsity)；const_expr(aux_tensors is not None)`。tile 配置 `m_tile_end` 取 `(self.q_stage * m_block + stage + 1) * self.cta_group_size * self.m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1872)

<a id="rule-54555b783afca"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `const_expr(self.use_block_sparsity)；const_expr(aux_tensors is not None)`。tile 配置 `m_tile_end` 取 `(self.q_stage * m_block + stage + 1) * self.cta_group_size * self.m_block_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2130)

<a id="rule-d7e4580f8a9dd"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.score_mod is None)）`。缩放项 `softmax_scale_eff` 取 `softmax_scale * qk_descale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2020)

<a id="rule-d41af1ae468e8"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `tile_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2049)

<a id="rule-0b0d9aa90c3df"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `tile_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1833)

<a id="rule-e0cae388806a5"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `tile_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2087)

<a id="rule-20f7dd7f6f493"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)`。块配置 `n_block` 取 `n_block_max - n_tile - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2163)

<a id="rule-f76cd3b41bc14"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)`。块配置 `n_block` 取 `n_block_max - n_tile - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1945)

<a id="rule-2f9adc56b17d1"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)`。块配置 `n_block` 取 `n_block_max - n_tile - 1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2223)

<a id="rule-244b4143af78b"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)；const_expr(self.is_causal or self.is_local)`。块配置 `n_block` 取 `n_block_max - 1 - n_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2147)

<a id="rule-ed739786e7c9b"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)；const_expr(self.is_causal or self.is_local)`。块配置 `n_block` 取 `n_block_max - 1 - n_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1929)

<a id="rule-bdcc8528c0b29"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)；const_expr(self.is_causal or self.is_local)`。块配置 `n_block` 取 `n_block_max - 1 - n_tile`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2199)

<a id="rule-849b516f53e01"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)；const_expr(self.is_local and block_info.window_size_left is not None)`。块配置 `n_block` 取 `n_block_max - 1 - n_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2177)

<a id="rule-1a3223ec45fd1"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)；const_expr(self.is_local and block_info.window_size_left is not None)`。块配置 `n_block` 取 `n_block_max - 1 - n_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1959)

<a id="rule-458759eb721f8"></a> `FlashAttentionForwardSm100.softmax_loop`。分支 `非（const_expr(self.use_block_sparsity)）；const_expr(not self.is_split_kv) or tile_block_count > Int32(0)；const_expr(self.is_local and block_info.window_size_left is not None)`。块配置 `n_block` 取 `n_block_max - 1 - n_tile`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2257)

<a id="rule-dbbf0f6eee874"></a> `FlashAttentionForwardSm100.softmax_step`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2280)

<a id="rule-3d77f8aa69780"></a> `FlashAttentionForwardSm100.softmax_step`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2063)

<a id="rule-0e4f0bf87b1f6"></a> `FlashAttentionForwardSm100.softmax_step`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2374)

<a id="rule-3f42bafd74fe8"></a> `FlashAttentionForwardSm100.softmax_step`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2276)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
