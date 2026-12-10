# SM100 · 输入与测试条件（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7ddab27f6d888"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。断言要求 以下条件不成立（`self.use_tma_O`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2975)

<a id="rule-aed3395ecd485"></a> `FlashAttentionForwardSm100.kernel`。断言要求 `isinstance(tile_scheduler, TileSchedulerProtocol)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1132)

<a id="rule-36519371b276b"></a> `FlashAttentionForwardSm100.load`。分支 `非（const_expr(self.use_tma_Q)）`。断言要求 `gmem_tiled_copy_Q` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L1401)

<a id="rule-9b42c9d58d470"></a> `FlashAttentionForwardSm100.load`。分支 `非（const_expr(self.use_tma_Q)）`。断言要求 `gmem_tiled_copy_Q` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L1241)

<a id="rule-93ef66d859440"></a> `FlashAttentionForwardSm100.load_KV`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3028)

<a id="rule-e069a37a2a2cf"></a> `FlashAttentionForwardSm100.load_KV`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2763)

<a id="rule-5f4a22d2ff558"></a> `FlashAttentionForwardSm100.load_KV`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3163)

<a id="rule-1e2bb6c0e5e96"></a> `FlashAttentionForwardSm100.load_KV`。分支 `const_expr(self.use_tma_KV)`。断言要求 （`tXgX` 对象不同于 `None`） 且 （`tXsX` 对象不同于 `None`） 且 （`tma_atom` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3044)

<a id="rule-61f15182f687e"></a> `FlashAttentionForwardSm100.load_KV`。分支 `const_expr(self.use_tma_KV)`。断言要求 （`tXgX` 对象不同于 `None`） 且 （`tXsX` 对象不同于 `None`） 且 （`tma_atom` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2779)

<a id="rule-e3de638debdb7"></a> `FlashAttentionForwardSm100.load_KV`。分支 `const_expr(self.use_tma_KV)`。断言要求 （`tXgX` 对象不同于 `None`） 且 （`tXsX` 对象不同于 `None`） 且 （`tma_atom` 对象不同于 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3182)

<a id="rule-3e2b03c888afe"></a> `FlashAttentionForwardSm100.load_KV`。分支 `非（const_expr(self.use_tma_KV)）`。断言要求 `extra_tx_count` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3054)

<a id="rule-d80be8e85d58e"></a> `FlashAttentionForwardSm100.load_KV`。分支 `非（const_expr(self.use_tma_KV)）`。断言要求 `extra_tx_count` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2789)

<a id="rule-3ac18206b7e16"></a> `FlashAttentionForwardSm100.load_KV`。分支 `非（const_expr(self.use_tma_KV)）`。断言要求 `extra_tx_count` 对象是 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3201)

<a id="rule-eaf0ce73131cf"></a> `FlashAttentionForwardSm100.load_KV`。分支 `非（const_expr(self.use_tma_KV)）`。断言要求 `paged_kv_manager` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3053)

<a id="rule-4204dd7f42eca"></a> `FlashAttentionForwardSm100.load_KV`。分支 `非（const_expr(self.use_tma_KV)）`。断言要求 `paged_kv_manager` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2788)

<a id="rule-912daca7744e1"></a> `FlashAttentionForwardSm100.load_KV`。分支 `非（const_expr(self.use_tma_KV)）`。断言要求 `paged_kv_manager` 对象不同于 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3200)

<a id="rule-d66dacc6db7fa"></a> `FlashAttentionForwardSm100.load_Q_non_tma`。断言要求 `self.cta_group_size` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2993)

<a id="rule-3838a98dfad4e"></a> `FlashAttentionForwardSm100.load_Q_non_tma`。断言要求 `self.cta_group_size` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2728)

<a id="rule-e4d3cc8bf5ba2"></a> `FlashAttentionForwardSm100Simple.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.k_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L325)

<a id="rule-32abe6fc77aa3"></a> `FlashAttentionForwardSm100Simple.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.k_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L334)

<a id="rule-0c730aa4aeedf"></a> `FlashAttentionForwardSm100Simple.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L327)

<a id="rule-e85e1774edc39"></a> `FlashAttentionForwardSm100Simple.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L336)

<a id="rule-e7c355f8a12e1"></a> `FlashAttentionForwardSm100Simple.__call__`。断言要求 `learnable_sink` 对象是 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L558)

<a id="rule-0c21d1f488267"></a> `FlashAttentionForwardSm100Simple.__call__`。断言要求 `learnable_sink` 对象是 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L568)

<a id="rule-af5011159426e"></a> `FlashAttentionForwardSm100Simple.__call__`。断言要求 `self.m_block_size % tO_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L456)

<a id="rule-dafa4d7fde3ab"></a> `FlashAttentionForwardSm100Simple.__call__`。断言要求 `self.m_block_size % tO_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L465)

<a id="rule-bb84738cf1961"></a> `FlashAttentionForwardSm100Simple.__call__`。断言要求 （`window_size_left` 对象是 `None`） 且 （`window_size_right` 对象是 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L555)

<a id="rule-2f5a89e6af7a7"></a> `FlashAttentionForwardSm100Simple.__call__`。断言要求 （`window_size_left` 对象是 `None`） 且 （`window_size_right` 对象是 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L565)

<a id="rule-1fc1c4a4344b7"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `head_dim_v` 等于 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L110)

<a id="rule-0ce7bb939b676"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `head_dim_v` 等于 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L112)

<a id="rule-150f0bffeb0b8"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `head_dim` 等于 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L108)

<a id="rule-9871c955ebcd4"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `head_dim` 等于 `128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L110)

<a id="rule-aa6f662f79c31"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `self.q_stage` 属于 `[1, 2]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L116)

<a id="rule-aba8a51c54b08"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `self.q_stage` 属于 `[1, 2]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L118)

<a id="rule-8cacd8b41e6ce"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `self.split_P_arrive % 32` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L123)

<a id="rule-9574bce9f5cbc"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `self.split_P_arrive % 32` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L125)

<a id="rule-f213a451bb0dc"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `self.split_P_arrive` 小于 `self.n_block_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L124)

<a id="rule-0fd3571aff8c3"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `self.split_P_arrive` 小于 `self.n_block_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L126)

<a id="rule-b5b6c59b2e4ee"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `self.tmem_total` 不超过 `self.tmem_alloc_cols`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L196)

<a id="rule-aa49b9b22011a"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 `self.tmem_total` 不超过 `self.tmem_alloc_cols`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L201)

<a id="rule-a38b768d5f9d0"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 （`self.arch` 至少为 `Arch.sm_100`） 且 （`self.arch` 不超过 `Arch.sm_110f`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L126)

<a id="rule-37dda39447964"></a> `FlashAttentionForwardSm100Simple.__init__`。断言要求 （`self.arch` 至少为 `Arch.sm_100`） 且 （`self.arch` 不超过 `Arch.sm_110f`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L128)

<a id="rule-583596715946f"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。断言要求 `self.s_stage` 至少为 `self.q_stage`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L253)

<a id="rule-859e269eb6fbd"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。断言要求 `self.s_stage` 至少为 `self.q_stage`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L261)

<a id="rule-1513d3db09097"></a> `FlashAttentionForwardSm100Simple.load_KV`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2337)

<a id="rule-c204e24678f90"></a> `FlashAttentionForwardSm100Simple.load_KV`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2440)

<a id="rule-05925deeeac66"></a> `FlashAttentionMLAForwardSm100.__call__`。分支 `const_expr(self.has_qk)`。断言要求 （`mQ` 对象不同于 `None`） 且 （`mK` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L377)

<a id="rule-0608d7d91f65b"></a> `FlashAttentionMLAForwardSm100.__call__`。分支 `const_expr(self.store_P)`。断言要求 `cutlass.utils.LayoutEnum.from_tensor(mP)` 等于 `self.p_layout`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L454)

<a id="rule-c94d01c8153c5"></a> `FlashAttentionMLAForwardSm100.__call__`。分支 `const_expr(self.store_P)`。断言要求 `mP.element_type` 等于 `self.dtype_P`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L390)

<a id="rule-f026464d3cbc6"></a> `FlashAttentionMLAForwardSm100.__call__`。分支 `非（const_expr(self.has_qk)）`。断言要求 （`mQ` 对象是 `None`） 且 （`mK` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L379)

<a id="rule-4c65426fe1dd3"></a> `FlashAttentionMLAForwardSm100.__init__`。断言要求 `hdimv % 32` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L190)

<a id="rule-b60f10ce91f0d"></a> `FlashAttentionMLAForwardSm100.__init__`。断言要求 `qhead_per_kvhead` 不超过 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L70)

<a id="rule-9c81bbbf20ab9"></a> `FlashAttentionMLAForwardSm100.__init__`。断言要求 `self.num_regs_mma + self.num_regs_softmax + self.num_regs_epilogue + self.num_regs_cpasync` 不超过 `self.num_regs_total`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L163)

<a id="rule-d91fafdbd7b93"></a> `FlashAttentionMLAForwardSm100.__init__`。断言要求 `self.num_stages_S` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L232)

<a id="rule-f272da2f57801"></a> `FlashAttentionMLAForwardSm100.__init__`。断言要求 `self.total_tmem` 不超过 `self.tmem_alloc_cols`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L249)

<a id="rule-abdef5cf8ddec"></a> `FlashAttentionMLAForwardSm100.__init__`。断言要求 （`pack_gqa` 对象是 `False`） 或 （`self.cluster_tile_m % qhead_per_kvhead` 等于 `0`） 或 （`qhead_per_kvhead % self.cluster_tile_m` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L184)

<a id="rule-b8e63c4f930bb"></a> `FlashAttentionMLAForwardSm100.__init__`。断言要求 （`self.num_warps` 等于 `12`） 或 （`self.num_warps` 等于 `16`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L127)

<a id="rule-2e98d8b9163e7"></a> `FlashAttentionMLAForwardSm100.__init__`。断言要求 （`self.topk_length % self.tile_n` 等于 `0`） 或 （以下条件不成立（`self.is_topk_gather`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L191)

<a id="rule-97dd161cbe1c9"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `is_topk_gather`。断言要求 `pack_gqa`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L78)

<a id="rule-b96d0aa671500"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `is_topk_gather`。断言要求 `qhead_per_kvhead` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L79)

<a id="rule-11c0b5ea1d4e7"></a> `FlashAttentionMLAForwardSm100.__init__`。分支 `is_topk_gather`。断言要求 `use_cpasync_load_KV`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L80)

<a id="rule-855b7364dbfce"></a> `FlashAttentionMLAForwardSm100.kernel`。断言要求 `isinstance(tile_scheduler, TileSchedulerProtocol)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1020)

<a id="rule-589f0e94e9562"></a> `FlashAttentionMLAForwardSm100.kernel`。分支 `const_expr(self.overlap_sO_sV)`。断言要求 `cute.cosize(sO_layout)` 不超过 `cute.cosize(sV_layout_staged)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L939)

<a id="rule-a5b7df227886d"></a> `FlashAttentionMLAForwardSm100.kernel`。分支 `非（const_expr(self.overlap_sO_sV)）`。断言要求 `cute.cosize(sO_layout)` 不超过 `cute.cosize(sQv_layout_staged)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L942)

<a id="rule-9dfac81d258fe"></a> `FlashAttentionMLAForwardSm100.load_inner`。分支 `const_expr(cute.rank(tXsX) != 1)`。断言要求 `cute.rank(tXsX)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2143)

<a id="rule-a207659879792"></a> `FlashAttentionMLAForwardSm100.softmax_step`。断言要求 `self.cta_tile_m * self.cta_group_size` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2817)

<a id="rule-1d0d1e5a83ed1"></a> `FlashAttentionMLAForwardSm100.softmax_step`。分支 `const_expr(self.is_topk_gather and (not self.disable_bitmask))`。断言要求 `consumer_state_bitmask` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2804)

<a id="rule-a8bfffac285c1"></a> `FlashAttentionMLAForwardSm100.softmax_step`。分支 `const_expr(self.is_topk_gather and (not self.disable_bitmask))`。断言要求 `pipeline_bitmask` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2803)

<a id="rule-86053bf25213c"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。断言要求 `self.dtype.width` 等于 `16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L361)

<a id="rule-5227bc3f742df"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。断言要求 `self.dtype_dV.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L362)

<a id="rule-31265903599df"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。断言要求 `self.dtype_index` 等于 `Int32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L363)

<a id="rule-2d8c78c046513"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。断言要求 `self.tma_copy_bytes_dOt` 等于 `self.tma_copy_bytes_Qvt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L494)

<a id="rule-b6b1a2630e5cc"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。分支 `const_expr(mScaleP is not None)`。断言要求 `mScaleP.element_type` 等于 `self.dtype_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L365)

<a id="rule-3b76caf801aac"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。分支 `const_expr(mdPsum is not None)`。断言要求 `mdPsum.element_type` 等于 `self.dtype_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L367)

<a id="rule-aa8e455f9de85"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。断言要求 `self.num_regs_mma + self.num_regs_softmax + self.num_regs_epilogue + self.num_regs_cpasync` 不超过 `self.num_regs_total`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L132)

<a id="rule-6ecf6ff264dc3"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。断言要求 `self.num_warps` 等于 `16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L113)

<a id="rule-6e1d538786241"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。断言要求 `self.total_tmem` 不超过 `self.tmem_alloc_cols`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L232)

<a id="rule-4d1b89c641575"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。断言要求 （`qhead_per_kvhead` 等于 `128`） 或 （`qhead_per_kvhead` 等于 `64`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L68)

<a id="rule-a615dc56679d8"></a> `FlashAttentionSparseMLABackwardSm100.broadcast_tensor_nm_view`。断言要求 `cute.size(sX.shape[0])` 等于 `self.tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1955)

<a id="rule-213828f81ad58"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。断言要求 `tdPcdP_t2r.shape[0][1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1787)

<a id="rule-292b0c1866d4f"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。断言要求 `cute.size(tdVrdV_cur_shape)` 等于 `cute.size(tRS_rdV_cur_shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2079)

<a id="rule-30a926025039b"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。断言要求 `cute.size(tdVtdV_t2r.shape[2])` 等于 `num_epi_subtiles`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2075)

<a id="rule-c91919e0796b8"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。断言要求 `num_cols_per_store` 等于 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2073)

<a id="rule-33cbbc409a436"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。断言要求 `num_epi_subtiles` 等于 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2074)

<a id="rule-787975a161fd3"></a> `FlashAttentionSparseMLABackwardSm100.kernel`。断言要求 `cute.cosize(sdV) * self.dtype_acc.width // self.dtype.width` 等于 `cute.cosize(sdOt)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L811)

<a id="rule-a4565562f5251"></a> `FlashAttentionSparseMLABackwardSm100.kernel`。断言要求 `isinstance(tile_scheduler, TileSchedulerProtocol)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L884)

<a id="rule-cc1ae36beade8"></a> `FlashAttentionSparseMLABackwardSm100.load_inner`。分支 `const_expr(cute.rank(tXsX) != 1)`。断言要求 `cute.rank(tXsX)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1484)

<a id="rule-29ca8d17da45c"></a> `GemmSm100.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.a_dtype != self.b_dtype)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L573)

<a id="rule-8259c3d8a7a2e"></a> `GemmSm100.__call__`。断言要求 `varlen_args.mAIdx is not None` 等于 `self.gather_A`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L577)

<a id="rule-d4a70e5b60f13"></a> `GemmSm100.__call__`。分支 `const_expr(self.blockscaled)`。断言要求 （`mSFA` 对象不同于 `None`） 且 （`mSFB` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L548)

<a id="rule-6c126d87de2f0"></a> `GemmSm100.__init__`。断言要求 `cluster_shape_mnk[2]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L175)

<a id="rule-73876cfc1402b"></a> `GemmSm100.__init__`。断言要求 `len(mma_tiler_mnk)` 属于 `[2, 3]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L171)

<a id="rule-9901ebd8b5670"></a> `GemmSm100.__init__`。断言要求 `self.threads_per_cta % 128` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L231)

<a id="rule-59db40ce2a907"></a> `GemmSm100.__init__`。分支 `gather_A`。断言要求 `cluster_shape_mnk[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L189)

<a id="rule-ed2fc20fb1da0"></a> `GemmSm100.__init__`。分支 `use_tma_gather`。断言要求 `gather_A`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L191)

<a id="rule-14a1fafcda9bc"></a> `GemmSm100._setup_attributes`。分支 `self.gather_A`。断言要求 `self.num_mcast_ctas_a` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L360)

<a id="rule-897f2fa2d713d"></a> `GemmSm100._setup_attributes`。分支 `self.mma_tiler[2] > 0`。断言要求 `self.mma_tiler[2] % self.mma_inst_shape_mnk[2]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L310)

<a id="rule-3df82f1ce15b8"></a> `GemmSm100.epi_load_acc_subtile`。断言要求 `epi_coord[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1969)

<a id="rule-82be9e7c08a05"></a> `GemmSm100.kernel`。断言要求 以下条件不成立（（`varlen_m`） 且 （`varlen_k`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L891)

<a id="rule-5ca56c4effd26"></a> `GemmSm100.kernel`。分支 `const_expr(self.gather_A)`。断言要求 （`varlen_m`） 或 （`varlen_k`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L893)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
