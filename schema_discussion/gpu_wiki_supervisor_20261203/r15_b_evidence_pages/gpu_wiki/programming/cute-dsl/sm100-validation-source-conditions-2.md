# SM100 · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d2243ec9c310e"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 （`self.tile_hdim` 不等于 `192`） 或 （`self.use_2cta_instrs`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L89)

<a id="rule-2c85b26337459"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 （`self.tile_hdim` 不等于 `192`） 或 （`self.use_2cta_instrs`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L93)

<a id="rule-aa3ca66d40a24"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 （`self.tile_hdim` 不超过 `128`） 或 （（`self.tile_hdim` 等于 `192`） 且 （`self.tile_hdimv` 等于 `128`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L83)

<a id="rule-2023e37983cd1"></a> `FlashAttentionBackwardSm100.__init__`。断言要求 （`self.tile_hdim` 不超过 `128`） 或 （（`self.tile_hdim` 等于 `192`） 且 （`self.tile_hdimv` 等于 `128`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L81)

<a id="rule-38a71d32774e2"></a> `FlashAttentionBackwardSm100.__init__`。分支 `self.use_2cta_instrs and self.tile_hdim == 192 and (self.tile_hdimv == 128)`。断言要求 `self.tile_m` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L179)

<a id="rule-9a12042708324"></a> `FlashAttentionBackwardSm100.__init__`。分支 `self.use_2cta_instrs and self.tile_hdim == 192 and (self.tile_hdimv == 128)`。断言要求 `self.tile_m` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L182)

<a id="rule-f59f9141e19fc"></a> `FlashAttentionBackwardSm100.__init__`。分支 `self.use_2cta_instrs and self.tile_hdim == 192 and (self.tile_hdimv == 128)`。断言要求 `self.tile_n` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L180)

<a id="rule-35c3d57140b19"></a> `FlashAttentionBackwardSm100.__init__`。分支 `self.use_2cta_instrs and self.tile_hdim == 192 and (self.tile_hdimv == 128)`。断言要求 `self.tile_n` 等于 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L183)

<a id="rule-97a197bca2377"></a> `FlashAttentionBackwardSm100._dq_semaphore_lock_value`。分支 `const_expr(self.use_block_sparsity)`。断言要求 `blocksparse_tensors` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3446)

<a id="rule-b1287edb65411"></a> `FlashAttentionBackwardSm100._dq_semaphore_lock_value`。分支 `const_expr(self.use_block_sparsity)；const_expr(blocksparse_tensors.dq_write_order is not None)；sparse_iter < curr_q_cnt`。断言要求 `curr_dq_write_order` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3450)

<a id="rule-09f113406f6d7"></a> `FlashAttentionBackwardSm100._dq_semaphore_lock_value`。分支 `const_expr(self.use_block_sparsity)；const_expr(blocksparse_tensors.dq_write_order is not None)；非（sparse_iter < curr_q_cnt）`。断言要求 `curr_dq_write_order_full` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3453)

<a id="rule-0450a07dfeb01"></a> `FlashAttentionBackwardSm100._setup_attributes`。断言要求 `self.tile_hdim // self.cta_group_size % self.dQ_reduce_ncol` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L254)

<a id="rule-66f022b0d26dc"></a> `FlashAttentionBackwardSm100._setup_attributes`。断言要求 `self.tile_hdim // self.cta_group_size % self.dQ_reduce_ncol` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L257)

<a id="rule-fc5cfadaab3d7"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(not self.dKV_postprocess)；should_zero_dKV`。断言要求 `cute.size(tdKgdK[None, 0, 0])` 等于 `cute.size(tdVgdV[None, 0, 0])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3409)

<a id="rule-20156e5a3966a"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(not self.dKV_postprocess)；should_zero_dKV`。断言要求 `cute.size(tdKgdK[None, 0, 0])` 等于 `cute.size(tdVgdV[None, 0, 0])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3397)

<a id="rule-c316d120e9606"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(self.use_block_sparsity)`。断言要求 `blocksparse_tensors` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3010)

<a id="rule-6db8e08b011b4"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。断言要求 `cute.size(tdQrdQ_t2r_shape, mode=[1])` 等于 `expected_reduce_stages_t2r`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3487)

<a id="rule-009ecd5267309"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。断言要求 `cute.size(tdQrdQ_t2r_shape, mode=[1])` 等于 `expected_reduce_stages_t2r`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3446)

<a id="rule-5678e10a0c12e"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。分支 `const_expr(self.deterministic and self.use_block_sparsity)`。断言要求 `blocksparse_tensors` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3562)

<a id="rule-d2b3fdb1c9cb5"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。分支 `const_expr(self.deterministic and self.use_block_sparsity)；const_expr(blocksparse_tensors.dq_write_order is not None)`。断言要求 `blocksparse_tensors.dq_write_order` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3564)

<a id="rule-c502d31b3cc70"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。分支 `const_expr(self.deterministic and self.use_block_sparsity)；const_expr(blocksparse_tensors.dq_write_order is not None)；const_expr(blocksparse_tensors.dq_write_order_full is not None)`。断言要求 `blocksparse_tensors.dq_write_order_full` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3569)

<a id="rule-d777bd8a78967"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。分支 `const_expr(self.deterministic)`。断言要求 `mdQ_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3529)

<a id="rule-d0280d1a87c97"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。分支 `const_expr(self.use_block_sparsity)`。断言要求 `blocksparse_tensors` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3545)

<a id="rule-41630859f6960"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。断言要求 `self.qhead_per_kvhead` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3739)

<a id="rule-b206a878bcb6d"></a> `FlashAttentionBackwardSm100.epilogue_dKV`。断言要求 `self.qhead_per_kvhead` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3680)

<a id="rule-f5747732022e8"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3873)

<a id="rule-8290a31486eb3"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。断言要求 `K_or_V` 属于 `('K', 'V')`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3814)

<a id="rule-51fd613cd97c5"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。断言要求 `cute.size(tdKVrdKV_t2r)` 等于 `cute.size(tdKVtdKV_t2r) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3981)

<a id="rule-130d3af812eab"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。断言要求 `cute.size(tdKVrdKV_t2r)` 等于 `cute.size(tdKVtdKV_t2r) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3921)

<a id="rule-88a326a241222"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(deterministic_KV)`。断言要求 `mdKV_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3926)

<a id="rule-c9bbbfe8e527d"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)`。断言要求 `len(tdKVgdKV.shape)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3938)

<a id="rule-72d025d4b042e"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)`。断言要求 `len(tdKVgdKV.shape)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3878)

<a id="rule-9b05234390c1f"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)`。断言要求 `len(tdKVsdKV.shape)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3937)

<a id="rule-6cb64fbb57678"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)`。断言要求 `len(tdKVsdKV.shape)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3877)

<a id="rule-88723e46c7b0f"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)`。断言要求 以下条件不成立（`seqlen.has_cu_seqlens_k`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3897)

<a id="rule-174690142ace7"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)`。断言要求 以下条件不成立（`seqlen.has_cu_seqlens_k`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3838)

<a id="rule-eb9837bd9d96a"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)；const_expr(K_or_V == 'K')`。断言要求 `num_epi_stages` 等于 `self.num_epi_stages`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3941)

<a id="rule-a4e0994b903f3"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)；const_expr(K_or_V == 'K')`。断言要求 `num_epi_stages` 等于 `self.num_epi_stages`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3881)

<a id="rule-4e2af6a22a017"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)；非（const_expr(K_or_V == 'K')）`。断言要求 `num_epi_stages` 等于 `self.num_epi_stages_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3943)

<a id="rule-09e70241c9b1c"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `const_expr(not self.dKV_postprocess)；非（const_expr(K_or_V == 'K')）`。断言要求 `num_epi_stages` 等于 `self.num_epi_stages_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3883)

<a id="rule-9d4d5ac0dcd44"></a> `FlashAttentionBackwardSm100.load`。分支 `process_tile；非（const_expr(self.use_block_sparsity)）；const_expr(self.use_2cta_instrs and self.tile_hdim == 192)`。断言要求 （`should_load_Q`） 且 （`should_load_dO`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1958)

<a id="rule-920fd5a35a52e"></a> `FlashAttentionBackwardSm100.load`。分支 `process_tile；非（const_expr(self.use_block_sparsity)）；const_expr(self.use_2cta_instrs and self.tile_hdim == 192)`。断言要求 （`should_load_Q`） 且 （`should_load_dO`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1955)

<a id="rule-843c9bc8c59b7"></a> `FlashAttentionBackwardSm100.split_wg`。分支 `const_expr(reduced_shape[1] > 1)`。断言要求 `rank` 至少为 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2711)

<a id="rule-926d2ca6f4946"></a> `FlashAttentionBackwardSm100.split_wg`。分支 `const_expr(reduced_shape[1] > 1)`。断言要求 `rank` 至少为 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2708)

<a id="rule-88399080815a5"></a> `FlashAttentionBackwardSm100.split_wg`。分支 `非（const_expr(reduced_shape[1] > 1)）`。断言要求 `rank` 至少为 `3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2715)

<a id="rule-a035c2b955f52"></a> `FlashAttentionBackwardSm100.split_wg`。分支 `非（const_expr(reduced_shape[1] > 1)）`。断言要求 `rank` 至少为 `3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2712)

<a id="rule-c7ffb207b2438"></a> `FlashAttentionForwardSm100.__call__`。抛出 `NotImplementedError` 的分支条件为 `cutlass.const_expr(self.use_block_sparsity and mPageTable is not None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L735)

<a id="rule-ba89ab62fb751"></a> `FlashAttentionForwardSm100.__call__`。抛出 `NotImplementedError` 的分支条件为 `cutlass.const_expr(self.use_block_sparsity and mPageTable is not None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L648)

<a id="rule-5c763623711b3"></a> `FlashAttentionForwardSm100.__call__`。抛出 `NotImplementedError` 的分支条件为 `cutlass.const_expr(self.use_block_sparsity and mPageTable is not None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L800)

<a id="rule-1f4cece3f5744"></a> `FlashAttentionForwardSm100.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.k_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L445)

<a id="rule-a0c8ddb0b94e1"></a> `FlashAttentionForwardSm100.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.k_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L369)

<a id="rule-218e2f75a3532"></a> `FlashAttentionForwardSm100.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.k_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L448)

<a id="rule-4780ceb4ee2f8"></a> `FlashAttentionForwardSm100.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L447)

<a id="rule-c9dc8c89fdc34"></a> `FlashAttentionForwardSm100.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L371)

<a id="rule-b466483616f32"></a> `FlashAttentionForwardSm100.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(self.q_dtype != self.v_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L450)

<a id="rule-ffe661cba9f77"></a> `FlashAttentionForwardSm100.__call__`。分支 `cutlass.const_expr(self.use_block_sparsity and self.is_varlen_q)`。断言要求 `const_expr(blocksparse_tensors.cu_total_m_blocks is not None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L737)

<a id="rule-cb92480f97bc6"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.use_tma_O)）`。断言要求 `self.m_block_size % tO_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L637)

<a id="rule-6a4e4018745d7"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.use_tma_O)）`。断言要求 `self.m_block_size % tO_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L550)

<a id="rule-9249942c18bc9"></a> `FlashAttentionForwardSm100.__call__`。分支 `非（const_expr(self.use_tma_O)）`。断言要求 `self.m_block_size % tO_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L671)

<a id="rule-c0c47b5a7161a"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.q_stage` 属于 `[1, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L158)

<a id="rule-bd929de9e5e4c"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.q_stage` 属于 `[1, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L124)

<a id="rule-d9e1fc6742bb2"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.q_stage` 属于 `[1, 2]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L125)

<a id="rule-7863a81f9d712"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.split_P_arrive % 32` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L165)

<a id="rule-df4c8d10debe0"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.split_P_arrive % 32` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L131)

<a id="rule-2de418ca7e0c6"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.split_P_arrive % 32` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L132)

<a id="rule-68b24f1302932"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.split_P_arrive` 小于 `self.n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L166)

<a id="rule-c9b5a09dd2e6c"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.split_P_arrive` 小于 `self.n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L132)

<a id="rule-36da498a2efbc"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.split_P_arrive` 小于 `self.n_block_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L133)

<a id="rule-a3615eebc2609"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.tmem_total` 不超过 `self.tmem_alloc_cols`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L300)

<a id="rule-3f1a18a7220d1"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.tmem_total` 不超过 `self.tmem_alloc_cols`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L228)

<a id="rule-616bdcfb335b8"></a> `FlashAttentionForwardSm100.__init__`。断言要求 `self.tmem_total` 不超过 `self.tmem_alloc_cols`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L250)

<a id="rule-e36652e96c7e0"></a> `FlashAttentionForwardSm100.__init__`。断言要求 以下条件不成立（（`self.is_split_kv`） 且 （`self.head_dim_v_padded` 至少为 `192`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L195)

<a id="rule-e1e1c4e042071"></a> `FlashAttentionForwardSm100.__init__`。断言要求 以下条件不成立（（`self.is_split_kv`） 且 （`self.head_dim_v_padded` 至少为 `192`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L155)

<a id="rule-4be8114342043"></a> `FlashAttentionForwardSm100.__init__`。断言要求 以下条件不成立（（`self.is_split_kv`） 且 （`self.head_dim_v_padded` 至少为 `192`））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L174)

<a id="rule-29f3e094dafbf"></a> `FlashAttentionForwardSm100.__init__`。断言要求 （`self.arch.is_family_of(Arch.sm_100f)`） 或 （`self.arch.is_family_of(Arch.sm_110f)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L168)

<a id="rule-d418cb5e1dcae"></a> `FlashAttentionForwardSm100.__init__`。断言要求 （`self.arch` 至少为 `Arch.sm_100`） 且 （`self.arch` 不超过 `Arch.sm_110f`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L134)

<a id="rule-61d49f2fda05d"></a> `FlashAttentionForwardSm100.__init__`。断言要求 （`self.arch` 至少为 `Arch.sm_100`） 且 （`self.arch` 不超过 `Arch.sm_110f`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L135)

<a id="rule-31fb34bb4f632"></a> `FlashAttentionForwardSm100.__init__`。断言要求 （`self.use_tma_KV`） 或 （以下条件不成立（（`self.check_hdim_oob`） 或 （`self.check_hdim_v_oob`）））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L223)

<a id="rule-4c2b2658d436d"></a> `FlashAttentionForwardSm100.__init__`。断言要求 （`self.use_tma_KV`） 或 （以下条件不成立（（`self.check_hdim_oob`） 或 （`self.check_hdim_v_oob`）））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L178)

<a id="rule-37a7059799cab"></a> `FlashAttentionForwardSm100.__init__`。断言要求 （`self.use_tma_KV`） 或 （以下条件不成立（（`self.check_hdim_oob`） 或 （`self.check_hdim_v_oob`）））。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L202)

<a id="rule-10f69fcd1ee10"></a> `FlashAttentionForwardSm100.__init__`。分支 `pack_gqa`。断言要求 `m_block_size % self.qhead_per_kvhead` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L171)

<a id="rule-5d847fd4b3c78"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.use_clc_scheduler`。断言要求 `self.cluster_shape_mn[0]` 属于 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L236)

<a id="rule-46aada7a23336"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.use_clc_scheduler`。断言要求 `self.cluster_shape_mn[0]` 等于 `self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L237)

<a id="rule-08e47ad559390"></a> `FlashAttentionForwardSm100.__init__`。分支 `self.use_clc_scheduler`。断言要求 `self.cluster_shape_mn[1]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L235)

<a id="rule-d67db15b831f2"></a> `FlashAttentionForwardSm100._setup_attributes`。断言要求 `self.s_stage` 至少为 `self.q_stage`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L358)

<a id="rule-62eb259c43be3"></a> `FlashAttentionForwardSm100._setup_attributes`。断言要求 `self.s_stage` 至少为 `self.q_stage`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L283)

<a id="rule-efb8687027d93"></a> `FlashAttentionForwardSm100._setup_attributes`。断言要求 `self.s_stage` 至少为 `self.q_stage`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L336)

<a id="rule-bcce536cbcfad"></a> `FlashAttentionForwardSm100._setup_attributes`。断言要求 `self.uneven_kv_smem_offset % 1024` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L373)

<a id="rule-6868f8a369154"></a> `FlashAttentionForwardSm100._setup_attributes`。断言要求 `self.uneven_kv_smem_offset % 1024` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L298)

<a id="rule-732cc5c129e40"></a> `FlashAttentionForwardSm100._setup_attributes`。断言要求 `self.uneven_kv_smem_offset % 1024` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L353)

<a id="rule-a3ceff9982122"></a> `FlashAttentionForwardSm100._store_O_to_gmem`。分支 `const_expr(not self.pack_gqa)`。断言要求 `gO` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2844)

<a id="rule-05b398e8bb395"></a> `FlashAttentionForwardSm100._store_O_to_gmem`。分支 `const_expr(not self.pack_gqa)`。断言要求 `gO` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2611)

<a id="rule-0d2fd499d1ddf"></a> `FlashAttentionForwardSm100.apply_score_mod`。分支 `cutlass.const_expr(self.pack_gqa)`。断言要求 `head_divmod` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3126)

<a id="rule-986f023374700"></a> `FlashAttentionForwardSm100.apply_score_mod`。分支 `cutlass.const_expr(self.pack_gqa)`。断言要求 `head_divmod` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2861)

<a id="rule-3d6dfd8b54664"></a> `FlashAttentionForwardSm100.apply_score_mod`。分支 `cutlass.const_expr(self.pack_gqa)`。断言要求 `head_divmod` 对象不同于 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3269)

<a id="rule-822e844c23c9b"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。断言要求 `gmem_tiled_copy_O` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2805)

<a id="rule-0bee27a9e19f1"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。断言要求 `gmem_tiled_copy_O` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2572)

<a id="rule-e5a85fcfe8e17"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。断言要求 `gmem_tiled_copy_O` 对象不同于 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2976)

<a id="rule-7382e9c736608"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。断言要求 以下条件不成立（`self.use_tma_O`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2804)

<a id="rule-92794cc98f285"></a> `FlashAttentionForwardSm100.correction_epilogue`。分支 `const_expr(self.use_correction_warps_for_epi)`。断言要求 以下条件不成立（`self.use_tma_O`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2571)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
