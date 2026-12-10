# PORTABLE · 输入与测试条件（26）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a57881e4b231c"></a> `test_flash_attn_mla_paged`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2791)

<a id="rule-2934d654b8503"></a> `test_flash_attn_mla_paged`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2705)

<a id="rule-40cc7ff4d9845"></a> `test_flash_attn_mla_paged`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2704)

<a id="rule-6546d588433a2"></a> `test_flash_attn_mla_paged`。测试把 `'has_qk'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2707)

<a id="rule-93d37f0fa9e51"></a> `test_flash_attn_mla_paged`。测试把 `'page_size'` 轮换为 `[1, 16, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2706)

<a id="rule-089abcaf832e8"></a> `test_flash_attn_mla_paged`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 128), (4, 256), (64, 512), (1, 2048), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2708)

<a id="rule-075720057262e"></a> `test_flash_attn_output`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L79)

<a id="rule-50db96682b703"></a> `test_flash_attn_output`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L79)

<a id="rule-006850cb327ce"></a> `test_flash_attn_output`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `2 * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L102)

<a id="rule-2b6344b9f9cc1"></a> `test_flash_attn_output`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `2 * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L102)

<a id="rule-031e59f345594"></a> `test_flash_attn_output`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `2 * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L101)

<a id="rule-1f49f815ed8ae"></a> `test_flash_attn_output`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `2 * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L101)

<a id="rule-1216140b17127"></a> `test_flash_attn_output`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `2 * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L103)

<a id="rule-447c76c7d5c9c"></a> `test_flash_attn_output`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `2 * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L103)

<a id="rule-d7a7233f74423"></a> `test_flash_attn_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L79)

<a id="rule-eec6817378e10"></a> `test_flash_attn_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L79)

<a id="rule-28a35326be570"></a> `test_flash_attn_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `rtol * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L285)

<a id="rule-cfe2f655e2489"></a> `test_flash_attn_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `rtol * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L364)

<a id="rule-7cc9e00ee7864"></a> `test_flash_attn_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `rtol * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L240)

<a id="rule-f767001dd20d2"></a> `test_flash_attn_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `rtol * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L240)

<a id="rule-d44a9819548e8"></a> `test_flash_attn_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L57)

<a id="rule-67edc0d5d2f49"></a> `test_flash_attn_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L102)

<a id="rule-189f4577c6a32"></a> `test_flash_attn_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L37)

<a id="rule-fb2c65671a935"></a> `test_flash_attn_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L37)

<a id="rule-c90d1a2264594"></a> `test_flash_attn_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L50)

<a id="rule-8e5997161dd9e"></a> `test_flash_attn_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L50)

<a id="rule-42aa87d48233e"></a> `test_flash_attn_output`。测试把 `'d'` 轮换为 `[64, 128, 192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L54)

<a id="rule-90504d35e8abd"></a> `test_flash_attn_output`。测试把 `'d'` 轮换为 `[64, 128, 192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L54)

<a id="rule-f6ab0e48f7f1f"></a> `test_flash_attn_output`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L38)

<a id="rule-089d432677242"></a> `test_flash_attn_output`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L38)

<a id="rule-e9ac82e16f808"></a> `test_flash_attn_output`。测试把 `'d'` 轮换为 `[64, 96, 128, 192, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L67)

<a id="rule-7357df6251303"></a> `test_flash_attn_output`。测试把 `'d'` 轮换为 `[64, 96, 128, 192, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L112)

<a id="rule-0e2bc436b58d3"></a> `test_flash_attn_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L51)

<a id="rule-b5566b8aa1eeb"></a> `test_flash_attn_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L96)

<a id="rule-fe42cacceea4a"></a> `test_flash_attn_output`。测试把 `'deterministic'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L45)

<a id="rule-a2b06b73d80d0"></a> `test_flash_attn_output`。测试把 `'deterministic'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L45)

<a id="rule-7fa1999b4e0a3"></a> `test_flash_attn_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L44)

<a id="rule-ba47b4b26ecb4"></a> `test_flash_attn_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L89)

<a id="rule-17652f4d69296"></a> `test_flash_attn_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L34)

<a id="rule-ea8fcf3c91881"></a> `test_flash_attn_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L34)

<a id="rule-d6f42d67707c3"></a> `test_flash_attn_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L37)

<a id="rule-8b9d04826ea83"></a> `test_flash_attn_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L37)

<a id="rule-0bdf4270fffc7"></a> `test_flash_attn_output`。测试把 `'has_learnable_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L47)

<a id="rule-41c7b301d84fa"></a> `test_flash_attn_output`。测试把 `'has_learnable_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L92)

<a id="rule-75eca078327d8"></a> `test_flash_attn_output`。测试把 `'has_learnable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L41)

<a id="rule-0a491701abc58"></a> `test_flash_attn_output`。测试把 `'has_learnable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L41)

<a id="rule-cd396e2dae814"></a> `test_flash_attn_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L50)

<a id="rule-437918d57fe2d"></a> `test_flash_attn_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L95)

<a id="rule-df60eea41878b"></a> `test_flash_attn_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L43)

<a id="rule-b0ccea8940580"></a> `test_flash_attn_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L43)

<a id="rule-9f7a347533f30"></a> `test_flash_attn_output`。测试把 `'local_enum'` 轮换为 `[0, 1, 2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L55)

<a id="rule-054d8442007a8"></a> `test_flash_attn_output`。测试把 `'local_enum'` 轮换为 `[0, 1, 2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L100)

<a id="rule-f32d95bdc42ed"></a> `test_flash_attn_output`。测试把 `'local_enum'` 轮换为 `[0, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L49)

<a id="rule-4a6cb8265e5f0"></a> `test_flash_attn_output`。测试把 `'local_enum'` 轮换为 `[0, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L49)

<a id="rule-38d16617c20f1"></a> `test_flash_attn_output`。测试把 `'mha_type'` 轮换为 `['mha', 'gqa', 'mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L35)

<a id="rule-db6501954db31"></a> `test_flash_attn_output`。测试把 `'mha_type'` 轮换为 `['mha', 'gqa', 'mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L35)

<a id="rule-f81f6f0561621"></a> `test_flash_attn_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L45)

<a id="rule-a410f4472f468"></a> `test_flash_attn_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L90)

<a id="rule-e6ae0f252715f"></a> `test_flash_attn_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L38)

<a id="rule-e0654f4a0fd14"></a> `test_flash_attn_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L38)

<a id="rule-527f02b397ec5"></a> `test_flash_attn_output`。测试把 `'num_splits'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L36)

<a id="rule-b716d7874d690"></a> `test_flash_attn_output`。测试把 `'num_splits'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L36)

<a id="rule-f9813008eb41d"></a> `test_flash_attn_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128), (256, 256), (113, 203), (1024, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L39)

<a id="rule-9d6212dd5e41b"></a> `test_flash_attn_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128), (256, 256), (113, 203), (1024, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L39)

<a id="rule-6b6a97d43e47b"></a> `test_flash_attn_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(4224, 4224), (2000, 4000)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L55)

<a id="rule-035fda313f18c"></a> `test_flash_attn_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(4224, 4224), (2000, 4000)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L55)

<a id="rule-5ca5db8406d5c"></a> `test_flash_attn_output`。测试把 `'softcap'` 轮换为 `[0.0, 15.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L98)

<a id="rule-ef8270061c9d0"></a> `test_flash_attn_output`。测试把 `'softcap'` 轮换为 `[0.0, 15.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L46)

<a id="rule-63ec83eb4e4ec"></a> `test_flash_attn_output`。测试把 `'softcap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L54)

<a id="rule-b1419b27c770c"></a> `test_flash_attn_output`。测试把 `'softcap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L47)

<a id="rule-bec6eb783e423"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L298)

<a id="rule-bd1e065ac9509"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L300)

<a id="rule-d07d21ab1fc66"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L292)

<a id="rule-09ec649f683c2"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L294)

<a id="rule-ce920b67e374c"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L304)

<a id="rule-3edd06f1d666a"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L306)

<a id="rule-cc3a35ad56da8"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `torch.equal(dk, dk2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L341)

<a id="rule-c595a1a83c0d6"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `torch.equal(dk, dk2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L343)

<a id="rule-2b4660efe5c95"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `torch.equal(dq, dq2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L340)

<a id="rule-2491045e81474"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `torch.equal(dq, dq2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L342)

<a id="rule-087df4f55f306"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `torch.equal(dv, dv2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L342)

<a id="rule-f60cfcd3b65b6"></a> `test_flash_attn_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (softcap == 0.0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (learnable_sink is None)`。断言要求 `torch.equal(dv, dv2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L344)

<a id="rule-d28b841a476b8"></a> `test_flash_attn_output`。分支 `has_qv`。断言要求 `d` 等于 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L202)

<a id="rule-0818a05dc3068"></a> `test_flash_attn_output`。分支 `该源位置选中的条件分支`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L370)

<a id="rule-d4f1d8a08899b"></a> `test_flash_attn_output`。分支 `该源位置选中的条件分支`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L452)

<a id="rule-a66c5e3b7c229"></a> `test_flash_attn_output`。分支 `该源位置选中的条件分支`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L364)

<a id="rule-1ca5aeaa2acfc"></a> `test_flash_attn_output`。分支 `该源位置选中的条件分支`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L446)

<a id="rule-618aca7ee1f46"></a> `test_flash_attn_output`。分支 `该源位置选中的条件分支`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L376)

<a id="rule-239a6277fc462"></a> `test_flash_attn_output`。分支 `该源位置选中的条件分支`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L458)

<a id="rule-86722d2b726f7"></a> `test_flash_attn_paged_deepseek`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1690)

<a id="rule-2cad1f1453260"></a> `test_flash_attn_paged_deepseek`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1851)

<a id="rule-69b424dbbe614"></a> `test_flash_attn_paged_deepseek`。测试把 `'page_size'` 轮换为 `[16, 64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1641)

<a id="rule-7ed86fa37237e"></a> `test_flash_attn_paged_deepseek`。测试把 `'page_size'` 轮换为 `[16, 64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1802)

<a id="rule-a28efc9c0e871"></a> `test_flash_attn_paged_deepseek`。测试把 `'seqlen_q'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1642)

<a id="rule-bf6d056c2ab22"></a> `test_flash_attn_paged_deepseek`。测试把 `'seqlen_q'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1803)

<a id="rule-d0525e541bce8"></a> `test_flash_attn_paged_hd256_sm100_tma`。断言要求 `seqlen_q % page_size` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1871)

<a id="rule-08d6bd1c2e2df"></a> `test_flash_attn_paged_hd256_sm100_tma`。断言要求 `torch.allclose(out_paged_0, out_ref, atol=0.001, rtol=0.001)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1921)

<a id="rule-15e777ad09415"></a> `test_flash_attn_paged_hd256_sm100_tma`。断言要求 `torch.equal(out_paged_1, out_paged_0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1922)

<a id="rule-22f36958750a1"></a> `test_flash_attn_paged_hd256_sm100_tma`。测试把 `'seqlen_q'` 轮换为 `[128, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1854)

<a id="rule-38bf8c889836f"></a> `test_flash_attn_paged_hd256_sm100_tma_gqa`。断言要求 `torch.allclose(out_paged, out_ref, atol=0.001, rtol=0.001)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1983)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
