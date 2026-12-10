# PORTABLE · 输入与测试条件（18）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-824ff8b7939c9"></a> `gemm_act`。分支 `is_dynamic_persistent and device_capacity[0] == 9`。断言要求 `tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L536)

<a id="rule-6a2de3510b600"></a> `gemm_act`。分支 `rounding_mode == RoundingMode.RS`。断言要求 `device_capacity[0]` 等于 `10`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L533)

<a id="rule-3220b8c5899cb"></a> `gemm_act`。分支 `varlen_m`。断言要求 `A.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L501)

<a id="rule-8d7ad9264530f"></a> `gemm_act`。分支 `varlen_m`。断言要求 `PostAct.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L504)

<a id="rule-5c245d4a1f3f8"></a> `gemm_act`。分支 `varlen_m`。断言要求 `persistent`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L500)

<a id="rule-86d8a35b31491"></a> `gemm_act`。分支 `varlen_m；D is not None`。断言要求 `D.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L503)

<a id="rule-327167bf195f6"></a> `gemm_act`。分支 `非（activation in gate_fn_map）`。断言要求 `activation` 属于 `act_fn_map`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L494)

<a id="rule-76dd89efb0dc4"></a> `gemm_dact`。断言要求 `device_capacity[0]` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L418)

<a id="rule-6c5bbf0af2545"></a> `gemm_dact`。分支 `gather_A`。断言要求 `cluster_N` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L383)

<a id="rule-83b938cb9326e"></a> `gemm_dact`。分支 `gather_A`。断言要求 `cu_seqlens_m` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L382)

<a id="rule-b04f42fb65f78"></a> `gemm_dact`。分支 `is_dgated`。断言要求 `Out.element_size()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L390)

<a id="rule-49f02c6719276"></a> `gemm_dact`。分支 `is_dgated`。断言要求 `PreAct.element_size()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L391)

<a id="rule-7cc4100e85422"></a> `gemm_dact`。分支 `is_dynamic_persistent and device_capacity[0] == 9`。断言要求 `tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L423)

<a id="rule-dbfa7767da9ea"></a> `gemm_dact`。分支 `not is_dgated`。断言要求 `activation` 属于 `dact_fn_map`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L368)

<a id="rule-e2eb9b236b532"></a> `gemm_dact`。分支 `not is_dgated`。断言要求 `colvec_reduce` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L370)

<a id="rule-09f9f33513b81"></a> `gemm_dact`。分支 `not is_dgated`。断言要求 `colvec_scale` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L369)

<a id="rule-970f98f66d755"></a> `gemm_dact`。分支 `varlen_m`。断言要求 `A.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L377)

<a id="rule-698cbc15e8542"></a> `gemm_dact`。分支 `varlen_m`。断言要求 `Out.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L378)

<a id="rule-3e502976ddd63"></a> `gemm_dact`。分支 `varlen_m`。断言要求 `PostAct.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L380)

<a id="rule-5cbf57cc3ca10"></a> `gemm_dact`。分支 `varlen_m`。断言要求 `PreAct.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L379)

<a id="rule-7f886b2db8ca1"></a> `gemm_dact`。分支 `varlen_m`。断言要求 `persistent`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L376)

<a id="rule-2eebe949592ce"></a> `gemm_norm_act_fn`。断言要求 `device_capacity[0]` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L338)

<a id="rule-1bbb149a05f8b"></a> `gemm_norm_act_fn`。分支 `gather_A`。断言要求 `cluster_N` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L316)

<a id="rule-e66a50a02f2bd"></a> `gemm_norm_act_fn`。分支 `gather_A`。断言要求 `cu_seqlens_m` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L315)

<a id="rule-1b6b433a5d0fd"></a> `gemm_norm_act_fn`。分支 `is_dynamic_persistent and device_capacity[0] == 9`。断言要求 `tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L345)

<a id="rule-fa657ad15927b"></a> `gemm_norm_act_fn`。分支 `rounding_mode == RoundingMode.RS`。断言要求 `device_capacity[0]` 等于 `10`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L342)

<a id="rule-fcfd233a7a18a"></a> `gemm_norm_act_fn`。分支 `varlen_m`。断言要求 `A.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L310)

<a id="rule-a1927fd1299e0"></a> `gemm_norm_act_fn`。分支 `varlen_m`。断言要求 `PostAct.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L313)

<a id="rule-0e017e8b5e333"></a> `gemm_norm_act_fn`。分支 `varlen_m`。断言要求 `persistent`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L309)

<a id="rule-ab64adce3f4dd"></a> `gemm_norm_act_fn`。分支 `varlen_m；D is not None`。断言要求 `D.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L312)

<a id="rule-b136d78654d1d"></a> `gemm_norm_act_fn`。分支 `非（activation in gate_fn_map）`。断言要求 `activation` 属于 `act_fn_map`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L303)

<a id="rule-3c2cb88a636ca"></a> `gemm_sq_reduce`。断言要求 `device_capacity[0]` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sq_reduce.py#L259)

<a id="rule-884bf533e4be9"></a> `gemm_sq_reduce`。分支 `is_dynamic_persistent and device_capacity[0] == 9`。断言要求 `tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sq_reduce.py#L276)

<a id="rule-436b3a524ed4c"></a> `gemm_symmetric`。断言要求 `device_capacity[0]` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L393)

<a id="rule-c3234dcee5d0c"></a> `gemm_symmetric`。分支 `is_dynamic_persistent and device_capacity[0] <= 9`。断言要求 `tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L398)

<a id="rule-e7f5a19e51f7d"></a> `generate_qkv`。断言要求 `k.shape` 等于 `(batch_size, seqlen_k, nheads_k, d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L140)

<a id="rule-f491a12f4349c"></a> `generate_qkv`。断言要求 `k.shape` 等于 `(batch_size, seqlen_k, nheads_k, d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L143)

<a id="rule-93fa85fc6ee40"></a> `generate_qkv`。断言要求 `v.shape` 等于 `(batch_size, seqlen_k, nheads_k, d_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L141)

<a id="rule-45863af20d31a"></a> `generate_qkv`。断言要求 `v.shape` 等于 `(batch_size, seqlen_k, nheads_k, d_v)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L144)

<a id="rule-6e2179ceed36d"></a> `generate_qkv`。断言要求 以下条件不成立（（`kvpacked`） 且 （`qkvpacked`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L136)

<a id="rule-03d2a99b50afb"></a> `generate_qkv`。断言要求 以下条件不成立（（`kvpacked`） 且 （`qkvpacked`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L139)

<a id="rule-e60f43c18ffb6"></a> `generate_qkv`。分支 `qkvpacked`。断言要求 `(query_padding_mask == key_padding_mask).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L181)

<a id="rule-87aaca93f8981"></a> `generate_qkv`。分支 `qkvpacked`。断言要求 `(query_padding_mask == key_padding_mask).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L184)

<a id="rule-9eb5d5cc6c7d2"></a> `generate_qkv`。分支 `qkvpacked`。断言要求 `nheads` 等于 `nheads_k`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L182)

<a id="rule-46c5ca88920f0"></a> `generate_qkv`。分支 `qkvpacked`。断言要求 `nheads` 等于 `nheads_k`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L185)

<a id="rule-0baa10577dcd2"></a> `generate_qkv`。分支 `query_unused_mask is not None or key_unused_mask is not None`。断言要求 以下条件不成立（`kvpacked`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L143)

<a id="rule-999838b442ea2"></a> `generate_qkv`。分支 `query_unused_mask is not None or key_unused_mask is not None`。断言要求 以下条件不成立（`kvpacked`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L146)

<a id="rule-73cc7724405a4"></a> `generate_qkv`。分支 `query_unused_mask is not None or key_unused_mask is not None`。断言要求 以下条件不成立（`qkvpacked`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L144)

<a id="rule-031e3ad3e8b08"></a> `generate_qkv`。分支 `query_unused_mask is not None or key_unused_mask is not None`。断言要求 以下条件不成立（`qkvpacked`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L147)

<a id="rule-533ec3c9596e2"></a> `generate_random_padding_mask`。断言要求 `mode` 属于 `['full', 'random', 'third']`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L95)

<a id="rule-2f2ecd9382ada"></a> `generate_random_padding_mask`。断言要求 `mode` 属于 `['full', 'random', 'third']`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L97)

<a id="rule-ae548b835352d"></a> `generate_varlen_args`。断言要求 `mha_type` 属于 `['mha', 'mqa', 'gqa']`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L160)

<a id="rule-23cc86f4cfa65"></a> `generate_varlen_args`。断言要求 `mha_type` 属于 `['mha', 'mqa', 'gqa']`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L160)

<a id="rule-50197215543ad"></a> `get_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_cute_dsl_add_rmsnorm_fp4quant.py#L33)

<a id="rule-e30cab3c52900"></a> `get_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_cute_dsl_rmsnorm_fp4quant.py#L36)

<a id="rule-d2d9de4910e6d"></a> `get_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L27)

<a id="rule-14f4ef23819b1"></a> `get_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L27)

<a id="rule-0e4223c11b807"></a> `get_device_capacity`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_utils.py#L41)

<a id="rule-7783375472b1a"></a> `get_device_capacity`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/cute_dsl_utils.py#L41)

<a id="rule-55141e24a244a"></a> `get_mask_pair`。抛出 `ValueError` 的分支条件为 `mask_name` 不属于 `PARAMETERIZED_MASK_FACTORIES`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/mask_mod_definitions.py#L308)

<a id="rule-e07999d40d1cc"></a> `get_mask_pair`。抛出 `ValueError` 的分支条件为 `mask_name` 不属于 `PARAMETERIZED_MASK_FACTORIES`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L789)

<a id="rule-5d26efbf9e77d"></a> `get_mask_pair`。抛出 `ValueError` 的分支条件为 （`mask_name` 等于 `'sliding_window'`） 且 （`window_size` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/mask_mod_definitions.py#L320)

<a id="rule-36c0fc2dbe7db"></a> `get_mask_pair`。抛出 `ValueError` 的分支条件为 （`mask_name` 等于 `'sliding_window'`） 且 （`window_size` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L801)

<a id="rule-8102cda7f097d"></a> `get_mask_pair`。抛出 `ValueError` 的分支条件为 （`seqlen_q` 对象是 `None`） 或 （`seqlen_k` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/mask_mod_definitions.py#L311)

<a id="rule-57532b9296677"></a> `get_mask_pair`。抛出 `ValueError` 的分支条件为 （`seqlen_q` 对象是 `None`） 或 （`seqlen_k` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L792)

<a id="rule-857f12f8a5d33"></a> `get_max_active_clusters`。抛出 `ValueError` 的分支条件为 （`device_capacity[0]` 小于 `9`） 且 （`cluster_size` 不等于 `1`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cute_dsl_utils.py#L80)

<a id="rule-1323f6b94359d"></a> `get_max_tmem_alloc_cols`。抛出 `ValueError` 的分支条件为 `compute_capability` 不属于 `_TMEM_MAX_ALLOC_COLUMNS_MAP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/compat.py#L41)

<a id="rule-d12cff90fec95"></a> `get_smem_store_op.validate_type`。抛出 `TypeError` 的分支条件为 以下条件不成立（`isinstance(ty, NumericMeta)`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/__init__.py#L87)

<a id="rule-bf322081beedc"></a> `get_vec_mask`。抛出 `ValueError` 的分支条件为 （`kind` 等于 `'factory_vec_size'`） 且 （`vec_size` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L741)

<a id="rule-169913bf5506b"></a> `get_vec_mask`。抛出 `ValueError` 的分支条件为 （`kind` 等于 `'factory_window'`） 且 （`window_size` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L750)

<a id="rule-597ce4ee37c9e"></a> `hadamard_transform_fwd`。断言要求 `1` 不超过 `N` 不超过 `_MAX_N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L850)

<a id="rule-5a9b49b037073"></a> `hadamard_transform_fwd`。断言要求 `x.dim()` 至少为 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L847)

<a id="rule-ef27a0c96e17f"></a> `hadamard_transform_ref`。断言要求 `1` 不超过 `N` 不超过 `_MAX_N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L865)

<a id="rule-22dfb316d6d2b"></a> `hadamard_transform_ref`。断言要求 `x.dim()` 至少为 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L863)

<a id="rule-a5a869995e4c1"></a> `idx2crd`。分支 `is_tuple(idx)；is_tuple(shape)`。断言要求 （`len(idx)` 等于 `len(shape)`） 且 （`len(idx)` 等于 `len(stride)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L153)

<a id="rule-8e3771c0afdc5"></a> `idx2crd`。分支 `is_tuple(idx)；is_tuple(shape)`。断言要求 （`len(idx)` 等于 `len(shape)`） 且 （`len(idx)` 等于 `len(stride)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L148)

<a id="rule-9b8dd3204084c"></a> `idx2crd`。分支 `is_tuple(idx)；is_tuple(shape)`。断言要求 （`len(idx)` 等于 `len(shape)`） 且 （`len(idx)` 等于 `len(stride)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L148)

<a id="rule-c5c1747ce4af1"></a> `idx2crd`。分支 `is_tuple(idx)；非（is_tuple(shape)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L156)

<a id="rule-b29e4c630db71"></a> `idx2crd`。分支 `is_tuple(idx)；非（is_tuple(shape)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L151)

<a id="rule-07bbaf8bd322b"></a> `idx2crd`。分支 `is_tuple(idx)；非（is_tuple(shape)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L151)

<a id="rule-aa6e7e2816279"></a> `idx2crd`。分支 `非（is_tuple(idx)）；is_tuple(shape)`。断言要求 `len(shape)` 等于 `len(stride)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L159)

<a id="rule-7cd74e393a38d"></a> `idx2crd`。分支 `非（is_tuple(idx)）；is_tuple(shape)`。断言要求 `len(shape)` 等于 `len(stride)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L154)

<a id="rule-4b2c93e0d4902"></a> `idx2crd`。分支 `非（is_tuple(idx)）；is_tuple(shape)`。断言要求 `len(shape)` 等于 `len(stride)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L154)

<a id="rule-dfddf5e45ef83"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `expected_m_blocks` 不等于 `num_m_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L379)

<a id="rule-db51636920577"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `expected_m_blocks` 不等于 `num_m_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L194)

<a id="rule-2498485713ba3"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `mask_block_cnt.shape[2]` 不等于 `mask_block_idx.shape[2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L371)

<a id="rule-6f8a887d426cb"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `mask_block_cnt.shape[2]` 不等于 `mask_block_idx.shape[2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L188)

<a id="rule-b22ed1fa62f85"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `mask_block_idx.shape[3]` 不等于 `expected_n_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L190)

<a id="rule-e5822f699f44f"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `mask_block_idx.shape[3]` 大于 `expected_n_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L375)

<a id="rule-dc1046f0258b5"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `sparse_block_size_kv` 不等于 `base_n_block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L323)

<a id="rule-57c1c70fb4aa5"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `sparse_block_size_kv` 不等于 `base_n_block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L137)

<a id="rule-a4f7d913b6ea2"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `sparse_block_size_q % base_m_block` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L339)

<a id="rule-f50552b0833da"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `sparse_block_size_q % base_m_block` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L156)

<a id="rule-154cd358ec7e5"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `tensors.mask_block_idx` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L325)

<a id="rule-db2d3572a9341"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 `tensors.mask_block_idx` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L139)

<a id="rule-95a539457a6ed"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`cur` 不等于 `tgt`） 且 （`cur` 不等于 `1`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L363)

<a id="rule-478ad4a8cc1ad"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`cur` 不等于 `tgt`） 且 （`cur` 不等于 `1`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L369)

<a id="rule-8238ec6ce1f05"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`cur` 不等于 `tgt`） 且 （`cur` 不等于 `1`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L180)

<a id="rule-0709232e0b6bc"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`cur` 不等于 `tgt`） 且 （`cur` 不等于 `1`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L186)

<a id="rule-3fae83edfc869"></a> `infer_block_sparse_expected_shapes`。抛出 `ValueError` 的分支条件为 （`mask_block_cnt.ndim` 不等于 `3`） 或 （`mask_block_idx.ndim` 不等于 `4`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L355)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
