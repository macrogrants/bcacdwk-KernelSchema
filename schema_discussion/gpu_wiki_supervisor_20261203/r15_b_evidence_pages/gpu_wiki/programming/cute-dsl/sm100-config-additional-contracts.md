# SM100 · 配置与计算方式

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-524f1d6865832d0"></a> `FlashAttentionBackwardSm100.__init__`。配置 `self.threads_per_cta` 在本体取 `cute.arch.WARP_SIZE * len((*self.reduce_warp_ids, *self.compute_warp_ids, self.mma_warp_id, self.load_warp_id, self.relay_warp_id, self.empty_warp_id))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L144)

<a id="contract-3b8a92c038069e0"></a> `FlashAttentionBackwardSm100.__init__`。配置 `self.threads_per_cta` 在本体取 `cute.arch.WARP_SIZE * len((*self.reduce_warp_ids, *self.compute_warp_ids, self.mma_warp_id, self.load_warp_id, self.relay_warp_id, self.empty_warp_id))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L147)

<a id="contract-6e07b02e51fc026"></a> `FlashAttentionMLAForwardSm100.__call__`。配置 `(_tmas[atom_name], _tmas[tensor_name])` 在本体取 `make_tma(make_fn, m, smem_layout, mma_tiler, tiled_mma) if const_expr((not kv_only or self.use_tma_KV) and m is not None) else (None, None)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L543)

<a id="contract-a30623c36ad3de2"></a> `FlashAttentionMLAForwardSm100.__call__`。配置 `make_tiled_tma_atom_fn` 在本体取 `partial(make_packgqa_tiled_tma_atom, qhead_per_kvhead=self.qhead_per_kvhead, head_idx=2) if const_expr(self.ragged_tma_O) else cpasync.make_tiled_tma_atom`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L563)

<a id="contract-8fad78b8733a0cd"></a> `GemmSm100.__call__`。配置 `(tma_atom_a, tma_tensor_a)` 在本体取 `(None, None)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L611)

<a id="contract-238119b4e2f7588"></a> `GemmSm100.__init__`。配置 `self.threads_per_cta` 在本体取 `cute.arch.WARP_SIZE * (self.num_ab_load_warps + len((self.mma_warp_id, self.epi_load_warp_id, self.scheduler_warp_id, *self.epilog_warp_id, *extra_warp_ids)))`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L218)

<a id="contract-718423bc09a77c0"></a> `dQdQvGemmKernel.__call__`。配置 `(tma_atom_dQ, tma_tensor_dQ)` 在本体取 `(None, None)`。 其取值属于所选实现或模板，不能解释为设备固有上限。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L323)

[返回SM100 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
