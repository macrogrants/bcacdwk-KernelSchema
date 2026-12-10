# SM100 · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9e335265cf6ab"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(mCuSeqlensQ is not None or mSeqUsedQ is not None)）；非（const_expr(self.is_causal or self.is_local)）`。tile 调度方式 `TileScheduler` 取 `SingleTileScheduler if const_expr(not self.is_persistent) else StaticPersistentTileScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L560)

<a id="rule-1e9981479b0e4"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(mCuSeqlensQ is not None or mSeqUsedQ is not None)）；非（const_expr(self.is_causal or self.is_local)）`。tile 调度方式 `TileScheduler` 取 `SingleTileScheduler if const_expr(not self.is_persistent) else StaticPersistentTileScheduler`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L683)

<a id="rule-c9114a46e9156"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.is_split_kv)）`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L431)

<a id="rule-68c1e452be814"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.is_split_kv)）`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L355)

<a id="rule-e1f99fb454ced"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.is_split_kv)）`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L424)

<a id="rule-518843d145d0f"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.is_split_kv)）`。坐标布局 `O_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L430)

<a id="rule-160b435c7534a"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.is_split_kv)）`。坐标布局 `O_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L354)

<a id="rule-d4c7d7d0ea22e"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.is_split_kv)）`。坐标布局 `O_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L421)

<a id="rule-0a0c673800469"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.use_tma_O)）`。几何形状 `tO_shape_dim_1` 取 `sO_layout.outer.shape[1][0] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L631)

<a id="rule-91523f08b0873"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.use_tma_O)）`。几何形状 `tO_shape_dim_1` 取 `sO_layout.outer.shape[1][0] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L544)

<a id="rule-c770c36f99f30"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.use_tma_O)）`。几何形状 `tO_shape_dim_1` 取 `sO_layout.outer.shape[1][0] // async_copy_elems`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L665)

<a id="rule-db9a1be3071f7"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.use_tma_Q)）`。线程数 `num_load_threads` 取 `cute.arch.WARP_SIZE * len(self.load_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L588)

<a id="rule-16125e76f0bac"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.use_tma_Q)）`。线程数 `num_load_threads` 取 `cute.arch.WARP_SIZE * len(self.load_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L501)

<a id="rule-2a7f941b34021"></a> `FlashAttentionForwardSm100.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1) if self.use_2cta_instrs else (1, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L180)

<a id="rule-e2f78510b3f1e"></a> `FlashAttentionForwardSm100.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1) if self.use_2cta_instrs else (1, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L145)

<a id="rule-d32f433f63b74"></a> `FlashAttentionForwardSm100.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1) if self.use_2cta_instrs else (1, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L160)

<a id="rule-330fbdabdeab6"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.cta_tiler` 取 `(self.q_stage * m_block_size, n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L173)

<a id="rule-d17b572ab52fe"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.cta_tiler` 取 `(self.q_stage * m_block_size, n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L138)

<a id="rule-eb0e916344b54"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.cta_tiler` 取 `(self.q_stage * m_block_size, n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L141)

<a id="rule-1e20821ab0df0"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.mma_tiler_pv` 取 `(self.cta_group_size * m_block_size, self.head_dim_v_padded, n_block_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L177)

<a id="rule-add023c6c1339"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.mma_tiler_pv` 取 `(self.cta_group_size * m_block_size, self.head_dim_v_padded, n_block_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L142)

<a id="rule-ebfa200c961bb"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.mma_tiler_pv` 取 `(self.cta_group_size * m_block_size, self.head_dim_v_padded, n_block_size)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L153)

<a id="rule-2d61513fceb12"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.mma_tiler_qk` 取 `(self.cta_group_size * m_block_size, n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L176)

<a id="rule-f9a5a7780d54a"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.mma_tiler_qk` 取 `(self.cta_group_size * m_block_size, n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L141)

<a id="rule-3a8c6ee934707"></a> `FlashAttentionForwardSm100.__init__`。tile 配置 `self.mma_tiler_qk` 取 `(self.cta_group_size * m_block_size, n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L148)

<a id="rule-443ccebb61fa2"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.correction_warp_ids` 取 `(8, 9, 10, 11)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L256)

<a id="rule-b4166de3670ac"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.correction_warp_ids` 取 `(8, 9, 10, 11)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L184)

<a id="rule-3714a6c426343"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.correction_warp_ids` 取 `(8, 9, 10, 11)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L208)

<a id="rule-c2819406e0db4"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.empty_warp_ids` 取 `(15,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L260)

<a id="rule-d548f171b347a"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.empty_warp_ids` 取 `(15,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L188)

<a id="rule-61430d421bf3b"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.empty_warp_ids` 取 `(15,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L212)

<a id="rule-83bd4b9d7d37c"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.epilogue_warp_ids` 取 `(13,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L258)

<a id="rule-04274f2bdeebc"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.epilogue_warp_ids` 取 `(13,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L186)

<a id="rule-9169ee497a368"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.epilogue_warp_ids` 取 `(13,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L210)

<a id="rule-db2df05b0fabf"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.load_warp_ids` 取 `(14,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L259)

<a id="rule-0be3f7609a43c"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.load_warp_ids` 取 `(14,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L187)

<a id="rule-d52ab45b7b3ee"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.load_warp_ids` 取 `(14,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L211)

<a id="rule-3eedc83dc140c"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.mma_warp_id` 取 `12`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L257)

<a id="rule-db22655d13182"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.mma_warp_id` 取 `12`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L185)

<a id="rule-5b9b2b0b9d334"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.mma_warp_id` 取 `12`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L209)

<a id="rule-d33c1f04b06c4"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.softmax0_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L254)

<a id="rule-9fe3168c949b4"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.softmax0_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L182)

<a id="rule-aa9bf53c0d954"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.softmax0_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L206)

<a id="rule-69d49c9676dfa"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.softmax1_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L255)

<a id="rule-8f75de46e84a5"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.softmax1_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L183)

<a id="rule-96d9bfdd4005a"></a> `FlashAttentionForwardSm100.__init__`。warp 配置 `self.softmax1_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L207)

<a id="rule-153ff9f081d6e"></a> `FlashAttentionForwardSm100.__init__`。屏障 `self.s0_s1_barrier` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L215)

<a id="rule-adf85ff69f64d"></a> `FlashAttentionForwardSm100.__init__`。屏障 `self.s0_s1_barrier` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L170)

<a id="rule-0b25f6740c090"></a> `FlashAttentionForwardSm100.__init__`。屏障 `self.s0_s1_barrier` 取 `False`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L195)

<a id="rule-87295346a9154"></a> `FlashAttentionForwardSm100.__init__`。流水级数 `self.sched_stages` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L233)

<a id="rule-8ed49ff0b1ece"></a> `FlashAttentionForwardSm100.__init__`。调度 `self.clc_scheduler_warp_id` 取 `self.empty_warp_ids[0] if self.use_clc_scheduler else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L292)

<a id="rule-d5f3080570ede"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1`。warp 配置 `self.softmax1_warp_ids` 取 `()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L283)

<a id="rule-9ab64d6eea8e0"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1`。warp 配置 `self.softmax1_warp_ids` 取 `()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L211)

<a id="rule-55f428e19142e"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1`。warp 配置 `self.softmax1_warp_ids` 取 `()`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L233)

<a id="rule-e56fc1898e3a4"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1；not self.use_tma_KV`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.load_warp_ids`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L229)

<a id="rule-de1aae836d800"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1；not self.use_tma_KV or not self.use_tma_Q`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.load_warp_ids`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L279)

<a id="rule-ba12c548792e4"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1；not self.use_tma_KV or not self.use_tma_Q`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.load_warp_ids`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L207)

<a id="rule-910eef5d9dd4b"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1；非（not self.use_tma_KV or not self.use_tma_Q）`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.softmax1_warp_ids`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L282)

<a id="rule-930a648236177"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1；非（not self.use_tma_KV or not self.use_tma_Q）`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.softmax1_warp_ids`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L210)

<a id="rule-5bcc421f3ee80"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.q_stage == 1；非（not self.use_tma_KV）`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.softmax1_warp_ids`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L232)

<a id="rule-068609c415d9c"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.use_correction_warps_for_epi`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.epilogue_warp_ids`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L289)

<a id="rule-8d2a64ce54f91"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.use_correction_warps_for_epi`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.epilogue_warp_ids`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L217)

<a id="rule-2e6dc947b5070"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.use_correction_warps_for_epi`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.epilogue_warp_ids`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L239)

<a id="rule-7dc5eb183751e"></a> `FlashAttentionForwardSm100.__init__`。分支 `非（self.q_stage == 1）；not self.use_tma_KV`。warp 配置 `self.empty_warp_ids` 取 `()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L286)

<a id="rule-254d3a6e6c8b0"></a> `FlashAttentionForwardSm100.__init__`。分支 `非（self.q_stage == 1）；not self.use_tma_KV`。warp 配置 `self.empty_warp_ids` 取 `()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L214)

<a id="rule-d7dad0f61b0cf"></a> `FlashAttentionForwardSm100.__init__`。分支 `非（self.q_stage == 1）；not self.use_tma_KV`。warp 配置 `self.empty_warp_ids` 取 `()`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L236)

<a id="rule-36efc4b2b14a5"></a> `FlashAttentionForwardSm100.__init__`。分支 `非（self.q_stage == 1）；not self.use_tma_KV`。warp 配置 `self.load_warp_ids` 取 `(14, 15)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L285)

<a id="rule-f9cf2725de47d"></a> `FlashAttentionForwardSm100.__init__`。分支 `非（self.q_stage == 1）；not self.use_tma_KV`。warp 配置 `self.load_warp_ids` 取 `(14, 15)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L213)

<a id="rule-479e574926dec"></a> `FlashAttentionForwardSm100.__init__`。分支 `非（self.q_stage == 1）；not self.use_tma_KV`。warp 配置 `self.load_warp_ids` 取 `(14, 15)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L235)

<a id="rule-01abd40a7cc26"></a> `FlashAttentionForwardSm100.__init__`。分支 `非（self.use_correction_warps_for_epi）；self.is_varlen_q`。warp 配置 `self.epilogue_warp_ids` 取 `(13, 14)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L220)

<a id="rule-aeba0cdacb4d1"></a> `FlashAttentionForwardSm100.__init__`。分支 `非（self.use_correction_warps_for_epi）；self.is_varlen_q`。warp 配置 `self.epilogue_warp_ids` 取 `(13, 14)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L242)

<a id="rule-094d8003f8489"></a> `FlashAttentionForwardSm100._load_effective_descales`。分支 `cutlass.const_expr(descale_tensors is not None)；cutlass.const_expr(descale_tensors.k_descale is not None)`。缩放项 `qk_descale` 取 `qk_descale * Float32(descale_tensors.k_descale[batch_idx, kv_head_idx])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1859)

<a id="rule-aee28ddd16ee8"></a> `FlashAttentionForwardSm100._load_effective_descales`。分支 `cutlass.const_expr(descale_tensors is not None)；cutlass.const_expr(descale_tensors.q_descale is not None)`。缩放项 `qk_descale` 取 `qk_descale * Float32(descale_tensors.q_descale[batch_idx, kv_head_idx])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1857)

<a id="rule-4b1a016d2d1bc"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_k_per_stage` 取 `self.n_block_size * self.head_dim_padded * self.k_dtype.width // 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L345)

<a id="rule-cc6db01e5e248"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_k_per_stage` 取 `self.n_block_size * self.head_dim_padded * self.k_dtype.width // 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L273)

<a id="rule-3466cff6fa42d"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_k_per_stage` 取 `self.n_block_size * self.head_dim_padded * self.k_dtype.width // 8`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L316)

<a id="rule-1e43832315fbb"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_kv_per_stage` 取 `max(smem_size_k_per_stage, smem_size_v_per_stage) // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L347)

<a id="rule-f84c6e7501996"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_kv_per_stage` 取 `max(smem_size_k_per_stage, smem_size_v_per_stage) // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L275)

<a id="rule-b4cf6b04ecbe7"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_kv_per_stage` 取 `max(smem_size_k_per_stage, smem_size_v_per_stage) // self.cta_group_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L322)

<a id="rule-fbf361fd21b64"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_v_per_stage` 取 `self.n_block_size * self.head_dim_v_padded * self.v_dtype.width // 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L346)

<a id="rule-902cee633eb33"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_v_per_stage` 取 `self.n_block_size * self.head_dim_v_padded * self.v_dtype.width // 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L274)

<a id="rule-427ffd9221dfe"></a> `FlashAttentionForwardSm100._setup_attributes`。共享内存配置 `smem_size_v_per_stage` 取 `self.n_block_size * self.head_dim_v_padded * self.v_dtype.width // 8`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L319)

<a id="rule-d7ccebb42c460"></a> `FlashAttentionForwardSm100.correction_epilogue`。tile 配置 `epi_subtile` 取 `(self.epi_tile[0], corr_tile_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2772)

<a id="rule-57be26809cf8c"></a> `FlashAttentionForwardSm100.correction_epilogue`。tile 配置 `epi_subtile` 取 `(self.epi_tile[0], corr_tile_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2539)

<a id="rule-add1477629565"></a> `FlashAttentionForwardSm100.correction_epilogue`。tile 配置 `epi_subtile` 取 `(self.epi_tile[0], corr_tile_size)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2935)

<a id="rule-c43d8b9959c51"></a> `FlashAttentionForwardSm100.correction_epilogue`。尺寸 `corr_tile_size` 取 `8 * 32 // self.o_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2763)

<a id="rule-012a909df8bc5"></a> `FlashAttentionForwardSm100.correction_epilogue`。尺寸 `corr_tile_size` 取 `8 * 32 // self.o_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2530)

<a id="rule-431f397996b92"></a> `FlashAttentionForwardSm100.correction_epilogue`。尺寸 `corr_tile_size` 取 `8 * 32 // self.o_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2920)

<a id="rule-b19c55cb94c73"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2809)

<a id="rule-2ce8ab4a01dd0"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2576)

<a id="rule-8a8dca25ee862"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2982)

<a id="rule-72a07a9ca9a15"></a> `FlashAttentionForwardSm100.correction_loop`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2558)

<a id="rule-5e60239e40fd9"></a> `FlashAttentionForwardSm100.correction_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2393)

<a id="rule-9bc33d5430840"></a> `FlashAttentionForwardSm100.correction_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2175)

<a id="rule-ed44f95ba84e4"></a> `FlashAttentionForwardSm100.correction_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2504)

<a id="rule-b08b2cd01b608"></a> `FlashAttentionForwardSm100.correction_loop`。缩放项 `max_offset_scale` 取 `Float32(256.0) if cutlass.const_expr(self.q_dtype.width == 8) else Float32(1.0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2431)

<a id="rule-179da09e1e34a"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `const_expr(mLSE is not None)`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2635)

<a id="rule-0297217f40530"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `const_expr(mLSE is not None)`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2401)

<a id="rule-60ded5fcbe295"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `const_expr(mLSE is not None)`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2783)

<a id="rule-9f55bc18bce2d"></a> `FlashAttentionForwardSm100.correction_loop`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale_log2_eff` 取 `softmax_scale_log2 * qk_descale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2426)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
