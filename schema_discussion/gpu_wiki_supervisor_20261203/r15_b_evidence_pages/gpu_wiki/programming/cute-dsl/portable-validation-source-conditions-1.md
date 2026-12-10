# PORTABLE · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-fa021ff9facd1"></a> `test_clc_fuzz`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L29)

<a id="rule-1419e3f57067f"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L38)

<a id="rule-31da3ecae3ae8"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L39)

<a id="rule-895c91e6e5077"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L83)

<a id="rule-ec42492f029a6"></a> `test_flash_attn`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L84)

<a id="rule-ff129b3b5cd2c"></a> `test_flash_attn_fast`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L27)

<a id="rule-736c6fdfc9547"></a> `test_flash_attn_fast`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L27)

<a id="rule-0ef12444571c7"></a> `test_flash_attn_race_condition`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L33)

<a id="rule-e4eb3e1d6c50a"></a> `test_flash_attn_race_condition`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L33)

<a id="rule-05e686b909934"></a> `test_mask_mod`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L34)

<a id="rule-2a4c2cca276ac"></a> `test_mask_mod`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L43)

<a id="rule-5f9892dc5267a"></a> `test_mask_mod_varlen`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L43)

<a id="rule-cae2d62488df4"></a> `test_score_mod`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L16)

<a id="rule-5e8fa788ed342"></a> `test_score_mod`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L57)

<a id="rule-1259c8868d0a9"></a> `test_score_mod`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L10)

<a id="rule-53618f153b22e"></a> `test_score_mod`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L51)

<a id="rule-b804154115a0c"></a> `test_score_mod_varlen`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L67)

<a id="rule-d9227f482dc5a"></a> `test_score_mod_varlen`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L68)

<a id="rule-262b0579da408"></a> `benchmark_flash_attention_fp8`。抛出 `SystemExit` 的分支条件为 `__name__` 等于 `'__main__'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L434)

<a id="rule-fd5d2e90c8ede"></a> `hadamard`。断言要求 `max(_EPT_BY_N_PADDED)` 等于 `_MAX_N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L47)

<a id="rule-5677ddf344707"></a> `test_clc_fuzz`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L30)

<a id="rule-ee67dad96e1b8"></a> `AddRMSNormFP4QuantKernel.__init__`。断言要求 `block_size` 属于 `(16, 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L128)

<a id="rule-d769eee961e85"></a> `AddRMSNormFP4QuantKernel.__init__`。断言要求 `self.scale_format` 属于 `('e4m3', 'ue8m0')`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L129)

<a id="rule-ba9db5a5c7c87"></a> `AddRMSNormFP4QuantKernel._compute_cluster_n`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L169)

<a id="rule-9454c55066230"></a> `ApplyRotaryEmbKV_.forward`。断言要求 `two` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L797)

<a id="rule-24593aaaaa78c"></a> `AttentionMask.apply_mask`。断言要求 以下条件不成立（（`mask_causal`） 且 （`mask_local`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L192)

<a id="rule-8f8538e7b3487"></a> `AttentionMask.apply_mask`。断言要求 以下条件不成立（（`mask_causal`） 且 （`mask_local`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L136)

<a id="rule-149a500f1f6ed"></a> `AttentionMask.apply_mask`。断言要求 以下条件不成立（（`mask_causal`） 且 （`mask_local`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L142)

<a id="rule-24798d983e69a"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L292)

<a id="rule-0071a6e249c57"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L235)

<a id="rule-cbdf655f9bbf1"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `cute.arch.WARP_SIZE % threads_per_row` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L251)

<a id="rule-36b2055401aac"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `cute.size(acc_S_mn.shape[0])` 不超过 `threads_per_row`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L295)

<a id="rule-3bebb3ac18385"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `cute.size(acc_S_mn.shape[0])` 不超过 `threads_per_row`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L238)

<a id="rule-62725f4f91667"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `cute.size(acc_S_mn.shape[0])` 不超过 `threads_per_row`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L252)

<a id="rule-8a2b60088aa89"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 以下条件不成立（`self.swap_AB`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L291)

<a id="rule-55f0bce2ff97d"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 以下条件不成立（`self.swap_AB`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L234)

<a id="rule-8fcc5e1c4c44f"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；const_expr(not self.swap_AB)；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 以下条件不成立（`self.swap_AB`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L250)

<a id="rule-edb7647a8a3f1"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；非（const_expr(not self.swap_AB)）`。断言要求 `self.qhead_per_kvhead_packgqa` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L378)

<a id="rule-fff5308fdfc47"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；非（const_expr(not self.swap_AB)）`。断言要求 `self.qhead_per_kvhead_packgqa` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L321)

<a id="rule-b6bff6be7c3c8"></a> `AttentionMask.apply_mask`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))）；非（const_expr(not self.swap_AB)）`。断言要求 `self.qhead_per_kvhead_packgqa` 等于 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/mask.py#L334)

<a id="rule-50acbcd56ce63"></a> `AttentionMask.apply_mask_mod_sm100_scalar`。分支 `const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `head_divmod` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L462)

<a id="rule-8d255106e7b95"></a> `AttentionMask.apply_mask_mod_sm100_vector`。分支 `const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `head_divmod` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L542)

<a id="rule-b03263b25d45e"></a> `AttentionMask.apply_mask_sm100`。断言要求 以下条件不成立（（`mask_causal`） 且 （`mask_local`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L636)

<a id="rule-2e7c3966769d6"></a> `AttentionMask.apply_mask_sm100`。断言要求 以下条件不成立（（`mask_causal`） 且 （`mask_local`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L388)

<a id="rule-9cbc9900a84bc"></a> `AttentionMask.apply_mask_sm100`。分支 `非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))；const_expr(self.qhead_per_kvhead_packgqa != 1)`。断言要求 `head_divmod` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L433)

<a id="rule-9fe94e2763c1f"></a> `AttentionMask.apply_mask_sm100`。分支 `非（const_expr(rBitmask is not None)）；非（const_expr(not mask_causal and (not mask_local) and (mask_mod is None))）；const_expr(not mask_causal and (not mask_local) and (mask_mod is not None))`。断言要求 （`vec_size % 32` 等于 `0`） 或 （`32 % vec_size` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L678)

<a id="rule-beec8e5912eb2"></a> `AttentionMask.apply_mask_sm100_transposed`。断言要求 以下条件不成立（（`mask_causal`） 且 （`mask_local`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L806)

<a id="rule-45803fde39371"></a> `AttentionMask.apply_mask_sm100_transposed`。断言要求 以下条件不成立（（`mask_causal`） 且 （`mask_local`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mask.py#L559)

<a id="rule-c5368e8e94e9b"></a> `Autotuner._bench`。抛出 `ValueError` 的分支条件为 `conflicts`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/autotuner.py#L494)

<a id="rule-f9cc6eb3cc112"></a> `Autotuner.check_disk_cache`。断言要求 `len(config_str_list)` 等于 `len(set(config_str_list))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/autotuner.py#L575)

<a id="rule-bd577c6e0f229"></a> `Autotuner.prune_configs`。抛出 `TypeError` 的分支条件为 `(self.perf_model) and (非（isinstance(top_k, float) and top_k <= 1.0）) and (not isinstance(top_k, int))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/autotuner.py#L758)

<a id="rule-9b08293f92f4c"></a> `BatchDecodeCuteDSLWrapper.plan`。抛出 `NotImplementedError` 的分支条件为 （`kv_data_type` 对象不同于 `None`） 且 （`kv_data_type` 不等于 `q_data_type`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L568)

<a id="rule-5c4a623e7a3fd"></a> `BatchDecodeCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 `(非（reduction == 'atomic'）) and (reduction == 'none' and kv_splits != 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L611)

<a id="rule-3622ddee44cd3"></a> `BatchDecodeCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 `num_qo_heads % num_kv_heads` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L572)

<a id="rule-ab3e466ee9760"></a> `BatchDecodeCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 （`head_dim` 不超过 `0`） 或 （`head_dim % 64` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L577)

<a id="rule-5a20fe602f20b"></a> `BatchDecodeCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 （`reduction` 等于 `'atomic'`） 且 （`kv_splits` 不属于 `(1, 2, 4, 8, 16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L602)

<a id="rule-f1d74239112a0"></a> `BatchDecodeCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 （`reduction` 等于 `'atomic'`） 且 （`out_dtype` 不属于 `(cutlass.Float32, cutlass.Float16, cutlass.BFloat16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L606)

<a id="rule-f026c7afdd844"></a> `BatchDecodeCuteDSLWrapper.run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`self._planned`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L712)

<a id="rule-dbb2c26494e58"></a> `BatchDecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `v.shape` 不等于 `k.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L743)

<a id="rule-77923015f1d14"></a> `BatchDecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`b` 不等于 `b_k`） 或 （`h_q` 不等于 `self._num_qo_heads`） 或 （`h_k` 不等于 `self._num_kv_heads`） 或 （`d` 不等于 `d_k`） 或 （`d` 不等于 `self._head_dim`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L736)

<a id="rule-5b1d8dd8f173a"></a> `BatchDecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`q.dim()` 不等于 `4`） 或 （`k.dim()` 不等于 `4`） 或 （`v.dim()` 不等于 `4`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L723)

<a id="rule-516a8fcb93b18"></a> `BatchDecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`q.dtype` 不等于 `self._q_data_type`） 或 （`k.dtype` 不等于 `self._q_data_type`） 或 （`v.dtype` 不等于 `self._q_data_type`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L718)

<a id="rule-5a826fc63d417"></a> `BatchDecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`use_lse`） 且 （`lse.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L781)

<a id="rule-f831f620f5bab"></a> `BatchDecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`use_lse`） 且 （`lse.shape` 不等于 `expected_lse_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L786)

<a id="rule-364a0bf9a69bd"></a> `BatchDecodePagedCuteDSLWrapper.plan`。抛出 `NotImplementedError` 的分支条件为 （`kv_data_type` 对象不同于 `None`） 且 （`kv_data_type` 不等于 `q_data_type`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L930)

<a id="rule-177c14cd6b8dd"></a> `BatchDecodePagedCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 `(非（reduction == 'atomic'）) and (reduction == 'none' and kv_splits != 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L991)

<a id="rule-bb02f5fd259e7"></a> `BatchDecodePagedCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 `indptr.numel()` 小于 `batch_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L941)

<a id="rule-5b90395189894"></a> `BatchDecodePagedCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 `num_qo_heads % num_kv_heads` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L923)

<a id="rule-ca1f78c99a189"></a> `BatchDecodePagedCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 `page_size` 不属于 `(8, 16, 32, 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L919)

<a id="rule-c01434b50046d"></a> `BatchDecodePagedCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 （`head_dim` 不超过 `0`） 或 （`head_dim % 64` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L928)

<a id="rule-ceac9c0d3907d"></a> `BatchDecodePagedCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 （`reduction` 等于 `'atomic'`） 且 （`kv_splits` 不属于 `(1, 2, 4, 8, 16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L982)

<a id="rule-9e596636598ff"></a> `BatchDecodePagedCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 （`reduction` 等于 `'atomic'`） 且 （`out_dtype` 不属于 `(cutlass.Float32, cutlass.Float16, cutlass.BFloat16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L986)

<a id="rule-28756ba298276"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`self._planned`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1114)

<a id="rule-796eeff4ee4c1"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `(use_lse) and (非（lse.shape == expected_lse_shape）) and (非（lse.shape == (self._batch_size * q_len_per_req, self._num_qo_heads)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1248)

<a id="rule-4e05e95f942bf"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (非（out.dim() == 3）) and (非（out.dim() == 4）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1199)

<a id="rule-b98400a169733"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（q_in.dim() == 3）) and (q_in.dim() == 4) and (q_view.shape[0] != self._batch_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1160)

<a id="rule-70ad1fd53662f"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（q_in.dim() == 3）) and (非（q_in.dim() == 4）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1166)

<a id="rule-5b0a39e26f805"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `k_cache.dim()` 不等于 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1129)

<a id="rule-2d0eb1f49ad05"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `k_cache.shape` 不等于 `v_cache.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1124)

<a id="rule-f6f3832440865"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `q.dtype` 不等于 `self._q_data_type`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1116)

<a id="rule-1f127459a2a46"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`k_cache.dtype` 不等于 `self._q_data_type`） 或 （`v_cache.dtype` 不等于 `self._q_data_type`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1120)

<a id="rule-d58e0236f4b72"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`k_cache.shape[1]` 不等于 `self._page_size`） 或 （`k_cache.shape[2]` 不等于 `self._num_kv_heads`） 或 （`k_cache.shape[3]` 不等于 `self._head_dim`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1138)

<a id="rule-69112ab40435d"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`q_in.dim()` 等于 `3`） 且 （`total_q % self._batch_size` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1149)

<a id="rule-0314c652c6321"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`q_view.shape[2]` 不等于 `self._num_qo_heads`） 或 （`q_view.shape[3]` 不等于 `self._head_dim`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1169)

<a id="rule-9f4844d89c807"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`use_lse`） 且 （`lse.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1235)

<a id="rule-c3857537dd7b7"></a> `BatchDecodePagedCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`use_threshold`） 且 （以下条件不成立（`skip_softmax_threshold_scale_factor` 大于 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L1226)

<a id="rule-468ca610908ac"></a> `BatchMLADecodeCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 `kv_cache.dtype` 不等于 `self._q_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L526)

<a id="rule-0f8520b4188cc"></a> `BatchMLADecodeCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 `q.dtype` 不等于 `self._q_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L522)

<a id="rule-aa1c63ed00a91"></a> `BatchMLADecodeCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 `q.shape[-1]` 不等于 `expected_D`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L517)

<a id="rule-16f643ccb9d95"></a> `BatchMLADecodeCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 （`out` 对象不同于 `None`） 且 （`out.dtype` 不等于 `self._o_dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L531)

<a id="rule-ac0d1ab145b1f"></a> `BatchMLADecodeCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 `self._variant.has_logits_transform`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L452)

<a id="rule-30decc960b5de"></a> `BatchMLADecodeCuteDSLWrapper.plan`。抛出 `ValueError` 的分支条件为 （`self._has_params`） 且 （以下条件不成立（`ep.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L461)

<a id="rule-103ba9fc7e79f"></a> `BatchMLADecodeCuteDSLWrapper.run`。抛出 `RuntimeError` 的分支条件为 `self._compiled_kernel` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L575)

<a id="rule-7fd1747fad821"></a> `BatchMLADecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（is_workspace_size_zero）) and (self._workspace_buffer.numel() < workspace_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L614)

<a id="rule-3f91e34ac9b90"></a> `BatchMLADecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 `(非（kv_cache.dim() == 4）) and (kv_cache.dim() != 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L590)

<a id="rule-7beeeb82e3970"></a> `BatchMLADecodeCuteDSLWrapper.run`。抛出 `ValueError` 的分支条件为 （`kv_cache.dim()` 等于 `4`） 且 （`kv_cache.shape[1]` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L584)

<a id="rule-15530aee2805e"></a> `BatchPrefillCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 `k.shape[-2]` 不等于 `self._num_kv_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L395)

<a id="rule-fe8d688e8a4e1"></a> `BatchPrefillCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 `q.shape[-1]` 不等于 `self._head_dim`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L385)

<a id="rule-a9a01980be1b8"></a> `BatchPrefillCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 `q.shape[-2]` 不等于 `self._num_qo_heads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L390)

<a id="rule-17ea630ebf39f"></a> `BatchPrefillCuteDSLWrapper._validate_run_inputs`。抛出 `ValueError` 的分支条件为 `tensor.device` 不等于 `self._device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L380)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
