# SM100 · 内核配置如何取值（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1475749836ddb"></a> `FlashAttentionForwardSm100Simple.load`。线程数 `num_load_threads` 取 `len(self.load_warp_ids) * cute.arch.WARP_SIZE`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1025)

<a id="rule-88bb811f967e5"></a> `FlashAttentionForwardSm100Simple.load`。线程数 `num_load_threads` 取 `len(self.load_warp_ids) * cute.arch.WARP_SIZE`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1055)

<a id="rule-67ad8092ed977"></a> `FlashAttentionForwardSm100Simple.mma`。MMA 组织 `(qk_mma_idesc, pv_mma_idesc)` 取 `(sm100_desc.mma_op_to_idesc(qk_mma_op), sm100_desc.mma_op_to_idesc(pv_mma_op))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1200)

<a id="rule-d4efefcb7975b"></a> `FlashAttentionForwardSm100Simple.mma`。MMA 组织 `(qk_mma_idesc, pv_mma_idesc)` 取 `(sm100_desc.mma_op_to_idesc(qk_mma_op), sm100_desc.mma_op_to_idesc(pv_mma_op))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1231)

<a id="rule-8496bb177c7ee"></a> `FlashAttentionForwardSm100Simple.mma`。MMA 组织 `(qk_mma_op, pv_mma_op)` 取 `(tiled_mma_qk.op, tiled_mma_pv.op)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1199)

<a id="rule-9054e01c11477"></a> `FlashAttentionForwardSm100Simple.mma`。MMA 组织 `(qk_mma_op, pv_mma_op)` 取 `(tiled_mma_qk.op, tiled_mma_pv.op)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1230)

<a id="rule-b5c5557c11dc1"></a> `FlashAttentionForwardSm100Simple.mma`。块配置 `block_iter_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1301)

<a id="rule-e9e4826723f6d"></a> `FlashAttentionForwardSm100Simple.mma`。块配置 `block_iter_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1334)

<a id="rule-8fbe3e30dcf1e"></a> `FlashAttentionForwardSm100Simple.mma`。步幅 `sQ_stage_stride` 取 `sQ.layout.stride[-1] * sQ.element_type.width // 8 >> 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1221)

<a id="rule-6caacc84d00e2"></a> `FlashAttentionForwardSm100Simple.mma`。步幅 `sQ_stage_stride` 取 `sQ.layout.stride[-1] * sQ.element_type.width // 8 >> 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1252)

<a id="rule-026be71197894"></a> `FlashAttentionForwardSm100Simple.mma`。分支 `is_leader_cta`。块配置 `block_loop_count` 取 `block_iter_count - 1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1341)

<a id="rule-f93124db8b388"></a> `FlashAttentionForwardSm100Simple.mma`。分支 `is_leader_cta`。块配置 `block_loop_count` 取 `block_iter_count - 1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1376)

<a id="rule-38803b59e9ed6"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1519)

<a id="rule-5d11ffe05673d"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1591)

<a id="rule-f846915961c16"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1534)

<a id="rule-838443b3a5c6f"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1608)

<a id="rule-778b365fe127d"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1566)

<a id="rule-44eedf5b7b30e"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1644)

<a id="rule-5b2779f21680a"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1516)

<a id="rule-1f4031ab5b613"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1588)

<a id="rule-f4c803aa4224a"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。块配置 `n_block` 取 `n_block_max - n_tile - 1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1638)

<a id="rule-778b935f6e364"></a> `FlashAttentionForwardSm100Simple.softmax_loop`。块配置 `n_block` 取 `n_block_max - n_tile - 1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1719)

<a id="rule-7308e88769b9d"></a> `FlashAttentionForwardSm100Simple.softmax_step`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1745)

<a id="rule-577d49555a127"></a> `FlashAttentionForwardSm100Simple.softmax_step`。tile 配置 `cta_qk_tiler` 取 `(self.mma_tiler_qk[0] // thr_mma_qk.thr_id.shape, self.mma_tiler_qk[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1829)

<a id="rule-3c047a34cc982"></a> `FlashAttentionForwardSm100Simple.softmax_step`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1741)

<a id="rule-a451bc0905680"></a> `FlashAttentionForwardSm100Simple.softmax_step`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1825)

<a id="rule-149135ac2bb19"></a> `FlashAttentionForwardSm100Simple.softmax_step`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1740)

<a id="rule-10853ae41b08d"></a> `FlashAttentionForwardSm100Simple.softmax_step`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1824)

<a id="rule-1dccb52a20664"></a> `FlashAttentionForwardSm100Simple.softmax_step`。几何形状 `tScP_shape` 取 `(tScS_shape[0], tilePlikeFP32)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1750)

<a id="rule-5a8a7283fa3c5"></a> `FlashAttentionForwardSm100Simple.softmax_step`。几何形状 `tScP_shape` 取 `(tScS_shape[0], tilePlikeFP32)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1834)

<a id="rule-db64a17178039"></a> `FlashAttentionMLAForwardSm100.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L408)

<a id="rule-53a38d5f6548d"></a> `FlashAttentionMLAForwardSm100.__call__`。坐标布局 `LSE_layout_transpose` 取 `[1, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L435)

<a id="rule-9c0dc6a94985d"></a> `FlashAttentionMLAForwardSm100.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L407)

<a id="rule-aa4045c872bdf"></a> `FlashAttentionMLAForwardSm100.__call__`。坐标布局 `V_layout_transpose` 取 `[1, 0, 2, 3] if const_expr(mCuSeqlensK is None) else [1, 0, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L423)

<a id="rule-0c85358bc56cf"></a> `FlashAttentionMLAForwardSm100.__call__`。坐标布局 `rowmax_layout_transpose` 取 `[1, 2, 3, 0] if const_expr(mCuSeqlensQ is None) else [0, 1, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L443)

<a id="rule-b0efc92b0782d"></a> `FlashAttentionMLAForwardSm100.__call__`。坐标布局 `topk_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L426)

<a id="rule-8fa927fc0ee1f"></a> `FlashAttentionMLAForwardSm100.__call__`。数据类型 `self.dtype_K` 取 `mK.element_type if self.has_qk else cutlass.BFloat16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L383)

<a id="rule-7639d49f21d9a"></a> `FlashAttentionMLAForwardSm100.__call__`。数据类型 `self.dtype_Q` 取 `mQ.element_type if self.has_qk else cutlass.BFloat16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L382)

<a id="rule-4b98c5233996d"></a> `FlashAttentionMLAForwardSm100.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L701)

<a id="rule-0085a0b8533c9"></a> `FlashAttentionMLAForwardSm100.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L175)

<a id="rule-29bed6c785a79"></a> `FlashAttentionMLAForwardSm100.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(2, 1, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L176)

<a id="rule-a3b0bdfe443da"></a> `FlashAttentionMLAForwardSm100.__init__`。cluster 配置 `self.cluster_tile_m` 取 `self.cta_group_size * self.cta_tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L182)

<a id="rule-14aa4c171e348"></a> `FlashAttentionMLAForwardSm100.__init__`。tile 配置 `self.cta_tile_m` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L181)

<a id="rule-c11b555d2515e"></a> `FlashAttentionMLAForwardSm100.__init__`。tile 配置 `self.epi_tile` 取 `(self.cta_tile_m, self.hdimv // self.num_hdimv_splits)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L192)

<a id="rule-7438816b9802b"></a> `FlashAttentionMLAForwardSm100.__init__`。tile 配置 `self.mma_tiler_PVt` 取 `(self.cluster_tile_m, self.hdimv // self.num_hdimv_splits, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L206)

<a id="rule-2b675aaacf310"></a> `FlashAttentionMLAForwardSm100.__init__`。tile 配置 `self.mma_tiler_QK` 取 `(self.cluster_tile_m, self.tile_n, self.hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L196)

<a id="rule-030b01d3e703c"></a> `FlashAttentionMLAForwardSm100.__init__`。tile 配置 `self.mma_tiler_QvV` 取 `(self.cluster_tile_m, self.tile_n, self.hdimv // self.num_hdimv_splits)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L201)

<a id="rule-ff432e6c92940"></a> `FlashAttentionMLAForwardSm100.__init__`。tile 配置 `self.tile_P` 取 `(self.cta_tile_m, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L193)

<a id="rule-4087d55f81f4a"></a> `FlashAttentionMLAForwardSm100.__init__`。tile 配置 `self.tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L183)

<a id="rule-82737372bc495"></a> `FlashAttentionMLAForwardSm100.__init__`。warp 数 `self.num_warps` 取 `self.num_threads // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L126)

<a id="rule-fc479f9408cda"></a> `FlashAttentionMLAForwardSm100.__init__`。warp 配置 `self.cpasync_load_warp_indices` 取 `(12, 13, 14, 15)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L142)

<a id="rule-d43e3469aae49"></a> `FlashAttentionMLAForwardSm100.__init__`。warp 配置 `self.epilogue_warp_indices` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L129)

<a id="rule-616259ca4abbb"></a> `FlashAttentionMLAForwardSm100.__init__`。warp 配置 `self.load_warp_id` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L130)

<a id="rule-fdfec492f8dac"></a> `FlashAttentionMLAForwardSm100.__init__`。warp 配置 `self.mma_warp_id` 取 `9`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L131)

<a id="rule-8f39efcb1da8e"></a> `FlashAttentionMLAForwardSm100.__init__`。warp 配置 `self.relay_warp_id` 取 `11`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L133)

<a id="rule-d490b3063b37d"></a> `FlashAttentionMLAForwardSm100.__init__`。warp 配置 `self.softmax_warp_indices` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L128)

<a id="rule-0010e12366041"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_K` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L223)

<a id="rule-5ada1c3ab2baf"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_Oi` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L229)

<a id="rule-bdd0b237449fc"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_P` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L228)

<a id="rule-bf194dfbc3f60"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_Q` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L222)

<a id="rule-8e34517cd667b"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_Qv` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L224)

<a id="rule-b6ad9d06147d6"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_S` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L226)

<a id="rule-597f7f187aa3c"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_V` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L225)

<a id="rule-ce5d3c2f1ea48"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_bitmask` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L231)

<a id="rule-9eee1ade464de"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.num_stages_sm_stats` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L230)

<a id="rule-1286dce109b7a"></a> `FlashAttentionMLAForwardSm100.__init__`。流水级数 `self.sched_stages` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L88)

<a id="rule-a516dc26cc816"></a> `FlashAttentionMLAForwardSm100.__init__`。线程布局 `self.num_regs_per_thread` 取 `168 if self.num_warps == 12 else 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L160)

<a id="rule-0a3f695e3ab60"></a> `FlashAttentionMLAForwardSm100.__init__`。线程数 `self.num_cpasync_load_threads` 取 `128 if use_cpasync_load_KV else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L116)

<a id="rule-e88348567164a"></a> `FlashAttentionMLAForwardSm100.__init__`。线程数 `self.num_empty_threads` 取 `32 if use_cpasync_load_KV else 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L114)

<a id="rule-961d2a8afa352"></a> `FlashAttentionMLAForwardSm100.__init__`。线程数 `self.num_epilogue_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L111)

<a id="rule-bd64b8686a5ab"></a> `FlashAttentionMLAForwardSm100.__init__`。线程数 `self.num_load_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L112)

<a id="rule-fd7f41210a0e9"></a> `FlashAttentionMLAForwardSm100.__init__`。线程数 `self.num_mma_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L113)

<a id="rule-0d2e616f435bd"></a> `FlashAttentionMLAForwardSm100.__init__`。线程数 `self.num_relay_threads` 取 `32 if use_cpasync_load_KV else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L115)

<a id="rule-f7beab16e28c3"></a> `FlashAttentionMLAForwardSm100.__init__`。线程数 `self.num_softmax_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L110)

<a id="rule-8ff338b8046ed"></a> `FlashAttentionMLAForwardSm100.__init__`。调度 `self.clc_scheduler_warp_id` 取 `10`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L132)

<a id="rule-f01044d5bf0ff"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `self.num_warps == 16`。寄存器数 `self.num_regs_cpasync` 取 `80 if self.use_cpasync_load_KV else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L150)

<a id="rule-312d34e194338"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `self.num_warps == 16`。寄存器数 `self.num_regs_epilogue` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L149)

<a id="rule-cedeaece42c2c"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `self.num_warps == 16`。寄存器数 `self.num_regs_mma` 取 `112`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L147)

<a id="rule-2672a871dac91"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `非（self.num_warps == 16）`。寄存器数 `self.num_regs_cpasync` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L157)

<a id="rule-bae433097f89c"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `非（self.num_warps == 16）`。寄存器数 `self.num_regs_epilogue` 取 `168 - 40`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L156)

<a id="rule-46d58f6761532"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `非（self.num_warps == 16）`。寄存器数 `self.num_regs_mma` 取 `168 - 40`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L154)

<a id="rule-485abf37f0f46"></a> `FlashAttentionMLAForwardSm100._get_shared_storage_cls`。流水级数 `self.sched_stages` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L310)

<a id="rule-07eb497decbdc"></a> `FlashAttentionMLAForwardSm100.correction_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % (self.num_epilogue_threads // 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2906)

<a id="rule-3133b644bea28"></a> `FlashAttentionMLAForwardSm100.correction_loop`。块配置 `cta_m_block` 取 `cluster_m_block * self.cta_group_size + cta_rank_in_cluster`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2964)

<a id="rule-161265bf0f46e"></a> `FlashAttentionMLAForwardSm100.correction_loop`。块配置 `num_n_blocks` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2976)

<a id="rule-86fc12bffdd9c"></a> `FlashAttentionMLAForwardSm100.correction_loop`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_max` 取 `self.topk_length // self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2969)

<a id="rule-2cb76170bd2c7"></a> `FlashAttentionMLAForwardSm100.correction_loop`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2968)

<a id="rule-be15de04a2d2f"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`。tile 配置 `cta_tile_n` 取 `self.tile_n if const_expr(transpose) else self.tile_n // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1771)

<a id="rule-6111dbcdaefc0"></a> `FlashAttentionMLAForwardSm100.kernel`。tile 配置 `mma_tile_coord_v` 取 `cta_rank_in_cluster % cute.size(tiled_mma_QvV.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L810)

<a id="rule-d32e5509eff50"></a> `FlashAttentionMLAForwardSm100.kernel`。分支 `const_expr(self.use_clc_scheduler)`。warp 数 `num_clc_consumer_warps_per_cta` 取 `self.num_threads // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L990)

<a id="rule-4a8de23588fe6"></a> `FlashAttentionMLAForwardSm100.kernel`。分支 `const_expr(self.use_clc_scheduler)`。warp 数 `num_clc_consumer_warps` 取 `num_clc_consumer_warps_per_cta * self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L991)

<a id="rule-4b9e9e77f1f97"></a> `FlashAttentionMLAForwardSm100.load`。块配置 `num_n_blocks` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1903)

<a id="rule-6006c0462a0d6"></a> `FlashAttentionMLAForwardSm100.load`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_max` 取 `self.topk_length // self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1896)

<a id="rule-ad7e04ea0134a"></a> `FlashAttentionMLAForwardSm100.load`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1895)

<a id="rule-7a823a8b73321"></a> `FlashAttentionMLAForwardSm100.load`。分支 `const_expr(self.use_tma_KV)`。块配置 `n_block_first` 取 `n_block_max - 1 if n_block_max > 0 else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2055)

<a id="rule-54f880dc69ca2"></a> `FlashAttentionMLAForwardSm100.load`。分支 `const_expr(self.use_tma_KV)`。块配置 `n_block` 取 `n_block_max - 1 - n_block_group * self.num_stages_S - stage`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2071)

<a id="rule-6ef6b397b17c3"></a> `FlashAttentionMLAForwardSm100.load`。分支 `const_expr(self.use_tma_KV)`。块配置 `n_block` 取 `num_final_n_blocks - 1 - stage`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2089)

<a id="rule-ce415bba4b563"></a> `FlashAttentionMLAForwardSm100.load`。分支 `const_expr(self.use_tma_KV)`。块配置 `num_final_n_blocks` 取 `self.num_stages_S if even_n_blocks else self.num_stages_S - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2087)

<a id="rule-4d53a3ecd6c72"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % (self.num_cpasync_load_threads // 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1394)

<a id="rule-aa169712de4c1"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。块配置 `num_n_blocks` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1433)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
