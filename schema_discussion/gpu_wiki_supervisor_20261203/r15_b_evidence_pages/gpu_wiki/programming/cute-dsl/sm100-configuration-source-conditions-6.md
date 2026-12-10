# SM100 · 内核配置如何取值（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a5306a7cf63d6"></a> `FlashAttentionForwardSm100.softmax_step`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2059)

<a id="rule-f0c1b4f41f785"></a> `FlashAttentionForwardSm100.softmax_step`。tile 配置 `tilePlikeFP32` 取 `self.mma_tiler_qk[1] // Float32.width * self.v_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2370)

<a id="rule-a32a429cd31c5"></a> `FlashAttentionForwardSm100.softmax_step`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2275)

<a id="rule-ce4199bcd98f9"></a> `FlashAttentionForwardSm100.softmax_step`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2058)

<a id="rule-4088cace3ae07"></a> `FlashAttentionForwardSm100.softmax_step`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2369)

<a id="rule-bff01b4b7baca"></a> `FlashAttentionForwardSm100.softmax_step`。几何形状 `tScP_shape` 取 `(tScS_shape[0], tilePlikeFP32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2282)

<a id="rule-0c1494cc83c52"></a> `FlashAttentionForwardSm100.softmax_step`。几何形状 `tScP_shape` 取 `(tScS_shape[0], tilePlikeFP32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2065)

<a id="rule-dbd5cd7013a8d"></a> `FlashAttentionForwardSm100.softmax_step`。几何形状 `tScP_shape` 取 `(tScS_shape[0], tilePlikeFP32)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2379)

<a id="rule-1df71a677a2de"></a> `FlashAttentionForwardSm100Simple.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L368)

<a id="rule-469386df29da9"></a> `FlashAttentionForwardSm100Simple.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L377)

<a id="rule-d1c0577117bd5"></a> `FlashAttentionForwardSm100Simple.__call__`。tile 配置 `self.epi_tile` 取 `(self.m_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L374)

<a id="rule-20810ff49c8da"></a> `FlashAttentionForwardSm100Simple.__call__`。tile 配置 `self.epi_tile` 取 `(self.m_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L383)

<a id="rule-77d3b2c09ff05"></a> `FlashAttentionForwardSm100Simple.__call__`。几何形状 `tO_shape_dim_1` 取 `sO_layout.outer.shape[1][0] // async_copy_elems`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L450)

<a id="rule-f69995db1f911"></a> `FlashAttentionForwardSm100Simple.__call__`。几何形状 `tO_shape_dim_1` 取 `sO_layout.outer.shape[1][0] // async_copy_elems`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L459)

<a id="rule-5a1126ca1cc7b"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L297)

<a id="rule-41e1282a389af"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L306)

<a id="rule-fdffe77e0e8ca"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L305)

<a id="rule-80ac23632813d"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L314)

<a id="rule-1833b33485216"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `O_layout_transpose` 取 `[1, 3, 2, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L304)

<a id="rule-a77c8ecc35f52"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `O_layout_transpose` 取 `[1, 3, 2, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L313)

<a id="rule-7caf3048f572a"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `Q_layout_transpose` 取 `[1, 3, 2, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L292)

<a id="rule-0d569de8df069"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `Q_layout_transpose` 取 `[1, 3, 2, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L301)

<a id="rule-4bfab8aa20269"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `V_layout_transpose` 取 `[1, 0, 2, 3]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L318)

<a id="rule-cd19f4370403d"></a> `FlashAttentionForwardSm100Simple.__call__`。坐标布局 `V_layout_transpose` 取 `[1, 0, 2, 3]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L327)

<a id="rule-4814323b0cc0e"></a> `FlashAttentionForwardSm100Simple.__call__`。线程数 `self.num_epilogue_threads` 取 `cute.arch.WARP_SIZE * len(self.epilogue_warp_ids)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L442)

<a id="rule-dc7951f8b337e"></a> `FlashAttentionForwardSm100Simple.__call__`。线程数 `self.num_epilogue_threads` 取 `cute.arch.WARP_SIZE * len(self.epilogue_warp_ids)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L451)

<a id="rule-f83e4b4607f96"></a> `FlashAttentionForwardSm100Simple.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L552)

<a id="rule-d967cc5f14dfc"></a> `FlashAttentionForwardSm100Simple.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L562)

<a id="rule-51d14e4dabc23"></a> `FlashAttentionForwardSm100Simple.__call__`。缩放项 `softmax_scale` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L553)

<a id="rule-d4d84697b805c"></a> `FlashAttentionForwardSm100Simple.__call__`。缩放项 `softmax_scale` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L563)

<a id="rule-60224a4618227"></a> `FlashAttentionForwardSm100Simple.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L151)

<a id="rule-052aa5206b3bf"></a> `FlashAttentionForwardSm100Simple.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L153)

<a id="rule-e1b029c035796"></a> `FlashAttentionForwardSm100Simple.__init__`。tile 配置 `self.cta_tiler` 取 `(self.q_stage * self.m_block_size, self.n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L132)

<a id="rule-61089b3e384a5"></a> `FlashAttentionForwardSm100Simple.__init__`。tile 配置 `self.cta_tiler` 取 `(self.q_stage * self.m_block_size, self.n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L134)

<a id="rule-7d9417cf83a61"></a> `FlashAttentionForwardSm100Simple.__init__`。tile 配置 `self.mma_tiler_pv` 取 `(self.cta_group_size * self.m_block_size, self.head_dim_v_padded, self.n_block_size)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L144)

<a id="rule-edbb675ae41b7"></a> `FlashAttentionForwardSm100Simple.__init__`。tile 配置 `self.mma_tiler_pv` 取 `(self.cta_group_size * self.m_block_size, self.head_dim_v_padded, self.n_block_size)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L146)

<a id="rule-ffb025137bcc6"></a> `FlashAttentionForwardSm100Simple.__init__`。tile 配置 `self.mma_tiler_qk` 取 `(self.cta_group_size * self.m_block_size, self.n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L139)

<a id="rule-2a3c3283654c2"></a> `FlashAttentionForwardSm100Simple.__init__`。tile 配置 `self.mma_tiler_qk` 取 `(self.cta_group_size * self.m_block_size, self.n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L141)

<a id="rule-8ef6775c33d21"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 数 `self.use_correction_warps_for_epi` 取 `False`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L155)

<a id="rule-a856588f59276"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 数 `self.use_correction_warps_for_epi` 取 `False`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L157)

<a id="rule-b73441ba36e25"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.correction_warp_ids` 取 `(8, 9, 10, 11)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L167)

<a id="rule-7a1ff959625cc"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.correction_warp_ids` 取 `(8, 9, 10, 11)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L169)

<a id="rule-2281631be5434"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.empty_warp_ids` 取 `(15,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L171)

<a id="rule-b4e417f5669ad"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.empty_warp_ids` 取 `(15,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L173)

<a id="rule-08974b34fa2d6"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.epilogue_warp_ids` 取 `(13,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L169)

<a id="rule-5feecde980fa1"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.epilogue_warp_ids` 取 `(13,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L171)

<a id="rule-a82c77f2994a0"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.load_warp_ids` 取 `(14,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L170)

<a id="rule-411f27231264f"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.load_warp_ids` 取 `(14,)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L172)

<a id="rule-b08cac3025ce2"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.mma_warp_id` 取 `12`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L168)

<a id="rule-8b07784d154db"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.mma_warp_id` 取 `12`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L170)

<a id="rule-561b50f0c1347"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.softmax0_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L165)

<a id="rule-0fc8f134af914"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.softmax0_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L167)

<a id="rule-2e4324483f5eb"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.softmax1_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L166)

<a id="rule-a649f286c4af2"></a> `FlashAttentionForwardSm100Simple.__init__`。warp 配置 `self.softmax1_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L168)

<a id="rule-a3809f1d0d631"></a> `FlashAttentionForwardSm100Simple.__init__`。块配置 `self.m_block_size` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L113)

<a id="rule-04da5bc4232e4"></a> `FlashAttentionForwardSm100Simple.__init__`。块配置 `self.m_block_size` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L115)

<a id="rule-47f0620bbbe94"></a> `FlashAttentionForwardSm100Simple.__init__`。块配置 `self.n_block_size` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L114)

<a id="rule-5c2fc3802a614"></a> `FlashAttentionForwardSm100Simple.__init__`。块配置 `self.n_block_size` 取 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L116)

<a id="rule-257cc3ce1baa7"></a> `FlashAttentionForwardSm100Simple.__init__`。屏障 `self.s0_s1_barrier` 取 `False`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L162)

<a id="rule-7641778ef65cd"></a> `FlashAttentionForwardSm100Simple.__init__`。屏障 `self.s0_s1_barrier` 取 `False`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L164)

<a id="rule-b6875d3aa5311"></a> `FlashAttentionForwardSm100Simple.__init__`。分支 `self.q_stage == 1`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.softmax1_warp_ids`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L187)

<a id="rule-1544b9448c79a"></a> `FlashAttentionForwardSm100Simple.__init__`。分支 `self.q_stage == 1`。warp 配置 `self.empty_warp_ids` 取 `self.empty_warp_ids + self.softmax1_warp_ids`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L189)

<a id="rule-b0b6d0075ac59"></a> `FlashAttentionForwardSm100Simple.__init__`。分支 `self.q_stage == 1`。warp 配置 `self.softmax1_warp_ids` 取 `()`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L188)

<a id="rule-ab8197009f0b7"></a> `FlashAttentionForwardSm100Simple.__init__`。分支 `self.q_stage == 1`。warp 配置 `self.softmax1_warp_ids` 取 `()`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L190)

<a id="rule-0b114293efcee"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。共享内存配置 `smem_size_k_per_stage` 取 `self.n_block_size * self.head_dim_padded * self.k_dtype.width // 8`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L240)

<a id="rule-cb0f8af5d3cd4"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。共享内存配置 `smem_size_k_per_stage` 取 `self.n_block_size * self.head_dim_padded * self.k_dtype.width // 8`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L248)

<a id="rule-57c0d62e9ea7f"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。共享内存配置 `smem_size_kv_per_stage` 取 `max(smem_size_k_per_stage, smem_size_v_per_stage) // self.cta_group_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L246)

<a id="rule-d37edbeafdc34"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。共享内存配置 `smem_size_kv_per_stage` 取 `max(smem_size_k_per_stage, smem_size_v_per_stage) // self.cta_group_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L254)

<a id="rule-4324796b2ff34"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。共享内存配置 `smem_size_v_per_stage` 取 `self.n_block_size * self.head_dim_v_padded * self.v_dtype.width // 8`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L243)

<a id="rule-9c06a15b578cb"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。共享内存配置 `smem_size_v_per_stage` 取 `self.n_block_size * self.head_dim_v_padded * self.v_dtype.width // 8`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L251)

<a id="rule-4d28ae402be63"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`。tile 配置 `epi_subtile` 取 `(self.epi_tile[0], corr_tile_size)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2173)

<a id="rule-13bf0967f0e48"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`。tile 配置 `epi_subtile` 取 `(self.epi_tile[0], corr_tile_size)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2274)

<a id="rule-899c053f01ae3"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`。尺寸 `corr_tile_size` 取 `8 * 32 // self.o_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2156)

<a id="rule-4afaa4ed3497f"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`。尺寸 `corr_tile_size` 取 `8 * 32 // self.o_dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2257)

<a id="rule-5d50d90974a69"></a> `FlashAttentionForwardSm100Simple.correction_loop`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1899)

<a id="rule-b158fdad91183"></a> `FlashAttentionForwardSm100Simple.correction_loop`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1994)

<a id="rule-fced7c35da477"></a> `FlashAttentionForwardSm100Simple.correction_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1852)

<a id="rule-a962fd1b68a98"></a> `FlashAttentionForwardSm100Simple.correction_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1947)

<a id="rule-e0d0dc9458861"></a> `FlashAttentionForwardSm100Simple.correction_loop`。块配置 `total_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1917)

<a id="rule-35f447b20c6eb"></a> `FlashAttentionForwardSm100Simple.correction_loop`。块配置 `total_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2012)

<a id="rule-4fa65eabc7a41"></a> `FlashAttentionForwardSm100Simple.correction_loop`。分支 `const_expr(mLSE is not None)`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2020)

<a id="rule-9d328e034e797"></a> `FlashAttentionForwardSm100Simple.correction_loop`。分支 `const_expr(mLSE is not None)`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2120)

<a id="rule-d7f452b689357"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2076)

<a id="rule-e8104a818d976"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2177)

<a id="rule-764f3c952626b"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。尺寸 `corr_tile_size` 取 `16`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2081)

<a id="rule-796d4d2b347fc"></a> `FlashAttentionForwardSm100Simple.correction_rescale`。尺寸 `corr_tile_size` 取 `16`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2182)

<a id="rule-2f620a2653ced"></a> `FlashAttentionForwardSm100Simple.epilogue_s2g`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2290)

<a id="rule-b7e350531cf2d"></a> `FlashAttentionForwardSm100Simple.epilogue_s2g`。tile 配置 `m_tile_idx` 取 `(m_block * self.q_stage + stage) * self.cta_group_size + mma_tile_coord_v`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2393)

<a id="rule-fee6046bb5842"></a> `FlashAttentionForwardSm100Simple.epilogue_s2g`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2273)

<a id="rule-61a563da6e5ac"></a> `FlashAttentionForwardSm100Simple.epilogue_s2g`。tile 配置 `tiler_gO` 取 `(self.mma_tiler_pv[0] * self.q_stage, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2376)

<a id="rule-9dcb55fc56045"></a> `FlashAttentionForwardSm100Simple.kernel`。步幅 `tP_stage_stride` 取 `(self.tmem_p_offset[1] - self.tmem_p_offset[0]) * tP_width_ratio`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L827)

<a id="rule-928661d3bf71f"></a> `FlashAttentionForwardSm100Simple.kernel`。步幅 `tP_stage_stride` 取 `(self.tmem_p_offset[1] - self.tmem_p_offset[0]) * tP_width_ratio`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L845)

<a id="rule-1272ed791b422"></a> `FlashAttentionForwardSm100Simple.kernel`。分支 `const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)`。tile 配置 `mma_tile_coord_v` 取 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L656)

<a id="rule-1319162d440e8"></a> `FlashAttentionForwardSm100Simple.kernel`。分支 `const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)`。tile 配置 `mma_tile_coord_v` 取 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L668)

<a id="rule-bfc6dd3c9715b"></a> `FlashAttentionForwardSm100Simple.kernel`。分支 `非（const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)）`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L658)

<a id="rule-634652d0d27d6"></a> `FlashAttentionForwardSm100Simple.kernel`。分支 `非（const_expr(cute.size(tiled_mma_qk.thr_id.shape) == 1)）`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma_qk.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L670)

<a id="rule-36140f5c090da"></a> `FlashAttentionForwardSm100Simple.load`。tile 配置 `tiler_gQ` 取 `(self.mma_tiler_qk[0] * self.q_stage, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1040)

<a id="rule-d22559e797a1d"></a> `FlashAttentionForwardSm100Simple.load`。tile 配置 `tiler_gQ` 取 `(self.mma_tiler_qk[0] * self.q_stage, self.head_dim_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1070)

<a id="rule-92bfcc8e123af"></a> `FlashAttentionForwardSm100Simple.load`。块配置 `n_block` 取 `n_block_max - 2 - i`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1144)

<a id="rule-e2a9b8d8c313f"></a> `FlashAttentionForwardSm100Simple.load`。块配置 `n_block` 取 `n_block_max - 2 - i`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1174)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
