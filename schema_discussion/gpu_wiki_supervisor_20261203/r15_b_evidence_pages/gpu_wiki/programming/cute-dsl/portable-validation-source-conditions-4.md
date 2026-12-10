# PORTABLE · 输入与测试条件（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-979c76cc56889"></a> `FlashAttentionBackwardSm80.can_implement`。返回 `False` 的分支条件为 `smem_usage` 大于 `smem_capacity`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L145)

<a id="rule-85d285668035a"></a> `FlashAttentionBackwardSm80.compute_one_m_block`。断言要求 `cute.size(acc_S_mn, mode=[0])` 等于 `cute.size(tLSErLSE)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L903)

<a id="rule-9ea86b1a37408"></a> `FlashAttentionBackwardSm80.compute_one_m_block`。断言要求 `cute.size(acc_S_mn, mode=[0])` 等于 `cute.size(tLSErLSE)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L932)

<a id="rule-0d96b01fca4fc"></a> `FlashAttentionBackwardSm80.compute_one_m_block`。断言要求 `cute.size(acc_dP_mn, mode=[0])` 等于 `cute.size(tLSErdPsum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L927)

<a id="rule-eb1b6d055093c"></a> `FlashAttentionBackwardSm80.compute_one_m_block`。断言要求 `cute.size(acc_dP_mn, mode=[0])` 等于 `cute.size(tLSErdPsum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L956)

<a id="rule-435234ca114d9"></a> `FlashAttentionBackwardSm80.compute_one_m_block.dQ_mma`。断言要求 `cute.size(acc_dQ_atomic)` 等于 `cute.size(tdQgdQaccum_atomic)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L978)

<a id="rule-7153537e999ed"></a> `FlashAttentionBackwardSm80.compute_one_m_block.dQ_mma`。断言要求 `cute.size(acc_dQ_atomic)` 等于 `cute.size(tdQgdQaccum_atomic)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1020)

<a id="rule-290731c19ee0e"></a> `FlashAttentionBackwardSm80.epilogue`。分支 `非（cutlass.const_expr(self.qhead_per_kvhead == 1)）`。断言要求 `cute.size(acc_dK_atomic)` 等于 `cute.size(tdKgdKaccum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L1130)

<a id="rule-80f7cd814e1f0"></a> `FlashAttentionBackwardSm80.epilogue`。分支 `非（cutlass.const_expr(self.qhead_per_kvhead == 1)）`。断言要求 `cute.size(acc_dK_atomic)` 等于 `cute.size(tdKgdKaccum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1172)

<a id="rule-aba0243122e14"></a> `FlashAttentionBackwardSm80.epilogue`。分支 `非（cutlass.const_expr(self.qhead_per_kvhead == 1)）`。断言要求 `cute.size(acc_dV_atomic)` 等于 `cute.size(tdVgdVaccum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L1129)

<a id="rule-2b3e2ca923d61"></a> `FlashAttentionBackwardSm80.epilogue`。分支 `非（cutlass.const_expr(self.qhead_per_kvhead == 1)）`。断言要求 `cute.size(acc_dV_atomic)` 等于 `cute.size(tdVgdVaccum)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1171)

<a id="rule-a6d4a0496a737"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。断言要求 `self.num_stages_Q` 至少为 `self.num_stages_dO`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L800)

<a id="rule-0a009783370fd"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。断言要求 `self.num_stages_Q` 至少为 `self.num_stages_dO`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L810)

<a id="rule-337b7cda9a112"></a> `FlashAttentionBenchmark.__init__`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L91)

<a id="rule-a4d820f622ffd"></a> `FlashAttentionBenchmark.__init__`。断言要求 `compute_capability` 至少为 `(9, 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L92)

<a id="rule-9c630ebdaadba"></a> `FlashAttentionBenchmark._validate_config`。断言要求 `config.headdim % alignment` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L120)

<a id="rule-2610a2b0a634c"></a> `FlashAttentionBenchmark._validate_config`。断言要求 `config.headdim_v % alignment` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L121)

<a id="rule-8c6dfd91e60cd"></a> `FlashAttentionBenchmark._validate_config`。断言要求 `config.headdim_v` 不超过 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L116)

<a id="rule-1f0d3b7e517c0"></a> `FlashAttentionBenchmark._validate_config`。断言要求 `config.headdim` 不超过 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L115)

<a id="rule-386b7554ad03b"></a> `FlashAttentionBenchmark._validate_config`。断言要求 `config.nheads % config.nheads_kv` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L117)

<a id="rule-bfb86bfb6555b"></a> `FlashAttentionBenchmark._validate_config`。分支 `config.is_local`。断言要求 以下条件不成立（`config.causal`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L131)

<a id="rule-39c5f8c3defd0"></a> `FlashAttentionBenchmark._validate_config`。分支 `config.is_local`。断言要求 以下条件不成立（`config.use_mask_mod`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L128)

<a id="rule-dc76bf991162e"></a> `FlashAttentionBenchmark._validate_config`。分支 `config.is_local`。断言要求 （`config.window_left` 对象不同于 `None`） 或 （`config.window_right` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L125)

<a id="rule-1e0c7b3be73a3"></a> `FlashAttentionBenchmark._validate_config`。分支 `config.use_mask_mod and config.mask_mod_name == 'sliding_window'`。断言要求 `config.window_size` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L135)

<a id="rule-b255850825696"></a> `FlashAttentionForwardBase.__init__`。抛出 `ValueError` 的分支条件为 `self.mask_vec_size` 大于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L113)

<a id="rule-c2c53709d3b31"></a> `FlashAttentionForwardBase.__init__`。抛出 `ValueError` 的分支条件为 `self.score_vec_size` 大于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L107)

<a id="rule-856992c2b8ad7"></a> `FlashAttentionForwardBase.__init__`。抛出 `ValueError` 的分支条件为 `self.vec_size` 大于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L106)

<a id="rule-e837ed049e72e"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensK_type not in [None, Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L192)

<a id="rule-a44e5ec553c4e"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensK_type not in [None, Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L199)

<a id="rule-6f4e73f492cc6"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensQ_type not in [None, Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L190)

<a id="rule-aac4e6dc8028c"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mCuSeqlensQ_type not in [None, Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L197)

<a id="rule-8c48df7c0b072"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_type not in [None, Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L188)

<a id="rule-bc19c1b3665e2"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_type not in [None, Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L195)

<a id="rule-d2ad7d7f04122"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L186)

<a id="rule-13178e4f84a94"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mQ_type not in [cutlass.Float16, cutlass.BFloat16])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L193)

<a id="rule-07d2a9d8b849a"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mSeqUsedK_type not in [None, Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L196)

<a id="rule-46575da0d10bd"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mSeqUsedK_type not in [None, Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L203)

<a id="rule-6349e4884eead"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mSeqUsedQ_type not in [None, Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L194)

<a id="rule-56168a716e87e"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(mSeqUsedQ_type not in [None, Int32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L201)

<a id="rule-40fa55a44c583"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ_type == mK_type == mV_type == mO_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L184)

<a id="rule-af161378c1da8"></a> `FlashAttentionForwardBase._check_type`。抛出 `TypeError` 的分支条件为 `const_expr(not mQ_type == mK_type == mV_type == mO_type)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L191)

<a id="rule-04f333da9a6f5"></a> `FlashAttentionForwardBase._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L197)

<a id="rule-2445c8df51972"></a> `FlashAttentionForwardBase._check_type`。断言要求 `mQ_type` 等于 `self.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L204)

<a id="rule-2f284afbd6902"></a> `FlashAttentionForwardBase._setup_attributes`。断言要求 `self.num_Q_load_threads % tQK_shape_dim_1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L255)

<a id="rule-dbcc15fb874f1"></a> `FlashAttentionForwardBase._setup_attributes`。断言要求 `self.num_Q_load_threads % tQK_shape_dim_1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L262)

<a id="rule-3a893bd7df5c3"></a> `FlashAttentionForwardBase._setup_attributes`。断言要求 `self.num_producer_threads % tQK_shape_dim_1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L258)

<a id="rule-7f6258760d3a0"></a> `FlashAttentionForwardBase._setup_attributes`。断言要求 `self.num_producer_threads % tQK_shape_dim_1` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L265)

<a id="rule-79738877fe0ad"></a> `FlashAttentionForwardBase._setup_attributes`。断言要求 `self.tile_m % tO_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L283)

<a id="rule-23e0744c2901d"></a> `FlashAttentionForwardBase._setup_attributes`。断言要求 `self.tile_m % tO_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L290)

<a id="rule-b69bf104e57ab"></a> `FlashAttentionForwardBase._setup_attributes`。断言要求 `self.tile_m % tQ_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L270)

<a id="rule-b22ca0ab33498"></a> `FlashAttentionForwardBase._setup_attributes`。断言要求 `self.tile_m % tQ_layout.shape[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L277)

<a id="rule-1d86b65a40cc9"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L143)

<a id="rule-25694b963c307"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L150)

<a id="rule-557e5c895016b"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L145)

<a id="rule-25750bf582866"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L152)

<a id="rule-2490d84047570"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `head_dim_v % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L147)

<a id="rule-fedc13c61b89c"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `head_dim_v % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L154)

<a id="rule-155c1d5c42a36"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L151)

<a id="rule-e0960eef310e7"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L158)

<a id="rule-20d3ab8713414"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `smem_usage` 大于 `smem_capacity`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L164)

<a id="rule-2d4da6a641323"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `smem_usage` 大于 `smem_capacity`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L171)

<a id="rule-0f4bc9baba359"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `tile_m * 2 % num_threads` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L167)

<a id="rule-f90594be3ea5a"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `tile_m * 2 % num_threads` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L174)

<a id="rule-1374c8ed7a2b4"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `tile_n % 16` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L149)

<a id="rule-bfedb1b82275a"></a> `FlashAttentionForwardBase.can_implement`。返回 `False` 的分支条件为 `tile_n % 16` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L156)

<a id="rule-906ab8f1ff5b7"></a> `FlashAttentionForwardBase.epilogue`。分支 `const_expr(mLSE is not None)；const_expr(not self.pack_gqa)`。断言要求 `cute.size(taccOgLSE, mode=[0])` 等于 `cute.size(lse)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L371)

<a id="rule-3c75daa8d5f8a"></a> `FlashAttentionForwardBase.epilogue`。分支 `const_expr(mLSE is not None)；const_expr(not self.pack_gqa)`。断言要求 `cute.size(taccOgLSE, mode=[0])` 等于 `cute.size(lse)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L378)

<a id="rule-f2fb285cc9085"></a> `FlashAttentionForwardCombine.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE is not None and mLSE.element_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L213)

<a id="rule-aa33537f391ec"></a> `FlashAttentionForwardCombine.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(mLSE_partial.element_type not in [Float32])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L211)

<a id="rule-0e4d2085c67c1"></a> `FlashAttentionForwardCombine.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(not mO.element_type == self.dtype)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L209)

<a id="rule-d40b15e0d6017"></a> `FlashAttentionForwardCombine.__call__`。抛出 `TypeError` 的分支条件为 `const_expr(not mO_partial.element_type == self.dtype_partial)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L207)

<a id="rule-3d03d44951e12"></a> `FlashAttentionForwardCombine.__call__`。抛出 `ValueError` 的分支条件为 `const_expr(len(mLSE_partial.shape) not in [3, 4])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L221)

<a id="rule-f6f1d3bbc3aa3"></a> `FlashAttentionForwardCombine.__call__`。抛出 `ValueError` 的分支条件为 `const_expr(len(mO.shape) not in [3, 4])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L225)

<a id="rule-ee6737a59fb25"></a> `FlashAttentionForwardCombine.__call__`。抛出 `ValueError` 的分支条件为 `const_expr(len(mO_partial.shape) not in [4, 5])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L217)

<a id="rule-4f984d75c2af2"></a> `FlashAttentionForwardCombine.__call__`。抛出 `ValueError` 的分支条件为 `const_expr(mLSE is not None and len(mLSE.shape) not in [2, 3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L229)

<a id="rule-187d3de7cacec"></a> `FlashAttentionForwardCombine._setup_attributes`。断言要求 `32 % self.smem_threads_per_col_lse` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L158)

<a id="rule-f55aa62c752ba"></a> `FlashAttentionForwardCombine._setup_attributes`。断言要求 `self.k_block_size % async_copy_elems` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L88)

<a id="rule-f48983c4f32df"></a> `FlashAttentionForwardCombine._setup_attributes`。断言要求 `self.num_threads % gmem_threads_per_row_lse` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L135)

<a id="rule-4478147184870"></a> `FlashAttentionForwardCombine._setup_attributes`。断言要求 `self.num_threads % gmem_threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L94)

<a id="rule-0098a87d41e00"></a> `FlashAttentionForwardCombine.can_implement`。返回 `False` 的分支条件为 `dtype_partial` 不属于 `[cutlass.Float16, cutlass.BFloat16, Float32]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L70)

<a id="rule-bff61a9f5c013"></a> `FlashAttentionForwardCombine.can_implement`。返回 `False` 的分支条件为 `dtype` 不属于 `[cutlass.Float16, cutlass.BFloat16, cutlass.Float32]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L68)

<a id="rule-8b63a4b7f129b"></a> `FlashAttentionForwardCombine.can_implement`。返回 `False` 的分支条件为 `head_dim % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L72)

<a id="rule-95b044da1d9c9"></a> `FlashAttentionForwardCombine.can_implement`。返回 `False` 的分支条件为 `max_splits` 大于 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L79)

<a id="rule-dda58e6ac9753"></a> `FlashAttentionForwardCombine.can_implement`。返回 `False` 的分支条件为 `num_threads % 32` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L74)

<a id="rule-72044d715d729"></a> `FlashAttentionForwardCombine.can_implement`。返回 `False` 的分支条件为 `tile_m % 8` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L76)

<a id="rule-7079aef526a6b"></a> `FlashAttentionForwardCombine.can_implement`。返回 `False` 的分支条件为 `tile_m * max_splits % num_threads` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L81)

<a id="rule-11d5b61f1e1d7"></a> `FlashAttentionForwardCombine.kernel`。分支 `(const_expr(num_splits_dynamic_ptr is None) or num_splits > 1) and (const_expr(not varlen) or m_block * self.tile_m < max_idx)`。断言要求 `cute.size(ts2rrLSE, mode=[0])` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L520)

<a id="rule-68a35496eec14"></a> `FlashAttentionForwardSm80.__call__`。断言要求 `learnable_sink` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L642)

<a id="rule-d8866141dfbc1"></a> `FlashAttentionForwardSm80.__call__`。断言要求 `learnable_sink` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L649)

<a id="rule-8d409c19d8de0"></a> `FlashAttnVarlenFunc.backward`。断言要求 `ctx.softcap` 等于 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1709)

<a id="rule-ab0ca75803133"></a> `FlashAttnVarlenFunc.backward`。断言要求 `ctx.softcap` 等于 `0.0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1733)

<a id="rule-3fffac7d2f602"></a> `FmhaStaticTileScheduler.__new_from_mlir_values__`。断言要求 `len(values)` 等于 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/persistent.py#L151)

<a id="rule-d196effb2167f"></a> `GemmBase.get_scheduler_arguments`。分支 `非（const_expr(varlen_args.mCuSeqlensM is None)）`。断言要求 （`mD` 对象不同于 `None`） 或 （`epilogue_args.mAuxOut` 对象不同于 `None`） 或 （以下条件不成立（`self.gather_A`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L326)

<a id="rule-1417478529b5f"></a> `GemmDActMixin.epi_visit_subtile`。断言要求 `tRS_rC` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L55)

<a id="rule-4084c11794b53"></a> `GemmDGatedMixin.epi_to_underlying_arguments`。断言要求 `self.c_dtype.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L113)

<a id="rule-991df0ac151ce"></a> `GemmDGatedMixin.epi_to_underlying_arguments`。断言要求 `self.d_dtype.width` 等于 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L112)

<a id="rule-1831609e8ff2c"></a> `GemmDGatedMixin.epi_to_underlying_arguments`。断言要求 `self.implicit_dtype.width` 等于 `16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L111)

<a id="rule-d0c29199560b0"></a> `GemmDGatedMixin.epi_visit_subtile`。断言要求 `implicit_dtype.width` 等于 `16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L136)

<a id="rule-e15d10e5c66ae"></a> `GemmDGatedMixin.epi_visit_subtile`。断言要求 `tRS_rC` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L134)

<a id="rule-91b50f35a49fb"></a> `GemmGatedMixin.epi_to_underlying_arguments`。断言要求 `args.mAuxOut.element_type.width` 等于 `16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L224)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
