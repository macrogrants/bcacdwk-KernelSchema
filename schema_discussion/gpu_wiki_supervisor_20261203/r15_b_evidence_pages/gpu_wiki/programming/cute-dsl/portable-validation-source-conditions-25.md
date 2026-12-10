# PORTABLE · 输入与测试条件（25）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-793a831bd433f"></a> `test_flash_attn_kvcache`。测试把 `'has_rotary_seqlens'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L890)

<a id="rule-09a64a30b4e11"></a> `test_flash_attn_kvcache`。测试把 `'has_rotary_seqlens'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1050)

<a id="rule-d2573820a5a4e"></a> `test_flash_attn_kvcache`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L883)

<a id="rule-7a9b35dabe1cc"></a> `test_flash_attn_kvcache`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1043)

<a id="rule-70c2fbff961f5"></a> `test_flash_attn_kvcache`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L877)

<a id="rule-36e103439f089"></a> `test_flash_attn_kvcache`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1037)

<a id="rule-d974766202c31"></a> `test_flash_attn_kvcache`。测试把 `'new_kv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L882)

<a id="rule-9f548f378baa0"></a> `test_flash_attn_kvcache`。测试把 `'new_kv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1042)

<a id="rule-722bab098a165"></a> `test_flash_attn_kvcache`。测试把 `'page_size'` 轮换为 `[None] + [1, 4, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L895)

<a id="rule-685c8fd85749a"></a> `test_flash_attn_kvcache`。测试把 `'page_size'` 轮换为 `[None] + [1, 4, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1055)

<a id="rule-879ff790f9f8d"></a> `test_flash_attn_kvcache`。测试把 `'rotary_fraction'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L894)

<a id="rule-2a09049c43f66"></a> `test_flash_attn_kvcache`。测试把 `'rotary_fraction'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1054)

<a id="rule-e06d76f23445c"></a> `test_flash_attn_kvcache`。测试把 `'rotary_interleaved'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L892)

<a id="rule-1552fed9c7a2f"></a> `test_flash_attn_kvcache`。测试把 `'rotary_interleaved'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1052)

<a id="rule-6531331eb36d2"></a> `test_flash_attn_kvcache`。测试把 `'seqlen_new_eq_seqlen_q'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L888)

<a id="rule-43bdd49d71173"></a> `test_flash_attn_kvcache`。测试把 `'seqlen_new_eq_seqlen_q'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1048)

<a id="rule-71dc55d2e08e6"></a> `test_flash_attn_kvcache`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 128), (1, 339), (3, 1024), (64, 800), (64, 256), (3, 799), (64, 2048), (16, 20000)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L911)

<a id="rule-cfd042340b53d"></a> `test_flash_attn_kvcache`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 128), (1, 339), (3, 1024), (64, 800), (64, 256), (3, 799), (64, 2048), (16, 20000)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1071)

<a id="rule-1e93b03280096"></a> `test_flash_attn_kvcache`。测试把 `'varlen_q'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L902)

<a id="rule-232c9354964cb"></a> `test_flash_attn_kvcache`。测试把 `'varlen_q'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1062)

<a id="rule-1fa457ec6ff19"></a> `test_flash_attn_kvcache`。分支 `new_kv；dtype is not torch.float8_e4m3fn`。断言要求 `torch.equal(v_cache_select, v_cache_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1405)

<a id="rule-fb88b5ba4a456"></a> `test_flash_attn_kvcache`。分支 `new_kv；dtype is not torch.float8_e4m3fn`。断言要求 `torch.equal(v_cache_select, v_cache_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1566)

<a id="rule-9bcda44e59fb3"></a> `test_flash_attn_kvcache`。分支 `new_kv；rotary_dim == 0`。断言要求 `torch.equal(k_cache_select, k_cache_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1413)

<a id="rule-d056e5ed7960d"></a> `test_flash_attn_kvcache`。分支 `new_kv；rotary_dim == 0`。断言要求 `torch.equal(k_cache_select, k_cache_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1574)

<a id="rule-737b06d1140b2"></a> `test_flash_attn_kvcache`。分支 `new_kv；非（dtype is not torch.float8_e4m3fn）`。断言要求 `torch.allclose(v_cache_select, v_cache_ref, rtol=0.001, atol=0.001)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1407)

<a id="rule-778912c63bc7d"></a> `test_flash_attn_kvcache`。分支 `new_kv；非（dtype is not torch.float8_e4m3fn）`。断言要求 `torch.allclose(v_cache_select, v_cache_ref, rtol=0.001, atol=0.001)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1568)

<a id="rule-8abcef9630ef7"></a> `test_flash_attn_kvcache`。分支 `new_kv；非（rotary_dim == 0）；dtype is not torch.float8_e4m3fn`。断言要求 `torch.allclose(k_cache_select, k_cache_ref, rtol=0.001, atol=0.001)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1418)

<a id="rule-969ad6c46747f"></a> `test_flash_attn_kvcache`。分支 `new_kv；非（rotary_dim == 0）；dtype is not torch.float8_e4m3fn`。断言要求 `torch.allclose(k_cache_select, k_cache_ref, rtol=0.001, atol=0.001)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1579)

<a id="rule-bbcf051e00428"></a> `test_flash_attn_kvcache`。分支 `new_kv；非（rotary_dim == 0）；非（dtype is not torch.float8_e4m3fn）`。断言要求 `torch.allclose(k_cache_select, k_cache_ref, rtol=0.1, atol=0.1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1422)

<a id="rule-4ebf23212544e"></a> `test_flash_attn_kvcache`。分支 `new_kv；非（rotary_dim == 0）；非（dtype is not torch.float8_e4m3fn）`。断言要求 `torch.allclose(k_cache_select, k_cache_ref, rtol=0.1, atol=0.1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1583)

<a id="rule-7cb71235db895"></a> `test_flash_attn_lse_grad`。断言要求 `(dk.float() - dk_ref).abs().max().item()` 不超过 `atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1530)

<a id="rule-7bd48e9c9b440"></a> `test_flash_attn_lse_grad`。断言要求 `(dk.float() - dk_ref).abs().max().item()` 不超过 `atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1691)

<a id="rule-7003bfb0fd3ee"></a> `test_flash_attn_lse_grad`。断言要求 `(dq.float() - dq_ref).abs().max().item()` 不超过 `atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1529)

<a id="rule-9cbdfc8b45dad"></a> `test_flash_attn_lse_grad`。断言要求 `(dq.float() - dq_ref).abs().max().item()` 不超过 `atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1690)

<a id="rule-535ee9f79b2e1"></a> `test_flash_attn_lse_grad`。断言要求 `(dv.float() - dv_ref).abs().max().item()` 不超过 `atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1531)

<a id="rule-bb9867b90ef6a"></a> `test_flash_attn_lse_grad`。断言要求 `(dv.float() - dv_ref).abs().max().item()` 不超过 `atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1692)

<a id="rule-863899b5f928f"></a> `test_flash_attn_lse_grad`。断言要求 `dv2.abs().max().item()` 等于 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1551)

<a id="rule-d627311c3d0bc"></a> `test_flash_attn_lse_grad`。断言要求 `dv2.abs().max().item()` 等于 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1712)

<a id="rule-bb9e68b4fd51b"></a> `test_flash_attn_lse_grad`。断言要求 `lse.requires_grad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1496)

<a id="rule-a9206a0993d2f"></a> `test_flash_attn_lse_grad`。断言要求 `lse.requires_grad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1657)

<a id="rule-8f91399b81323"></a> `test_flash_attn_lse_grad`。断言要求 `lse` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1495)

<a id="rule-1acc64c0745ad"></a> `test_flash_attn_lse_grad`。断言要求 `lse` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1656)

<a id="rule-6414b15d455da"></a> `test_flash_attn_lse_grad`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1475)

<a id="rule-0781397f3b2a4"></a> `test_flash_attn_lse_grad`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1636)

<a id="rule-be34071cc9b3e"></a> `test_flash_attn_lse_grad`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1476)

<a id="rule-cb812df0f7079"></a> `test_flash_attn_lse_grad`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1637)

<a id="rule-ce612d917d56b"></a> `test_flash_attn_lse_grad`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1474)

<a id="rule-2fa4cbb58d99d"></a> `test_flash_attn_lse_grad`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1635)

<a id="rule-4d125e0a535c3"></a> `test_flash_attn_lse_grad`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1477)

<a id="rule-469b0100bfd35"></a> `test_flash_attn_lse_grad`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1638)

<a id="rule-28390c3154527"></a> `test_flash_attn_lse_grad_unused`。断言要求 `torch.equal(dk1, dk2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1594)

<a id="rule-91b812d379588"></a> `test_flash_attn_lse_grad_unused`。断言要求 `torch.equal(dk1, dk2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1755)

<a id="rule-27ecdeab68475"></a> `test_flash_attn_lse_grad_unused`。断言要求 `torch.equal(dq1, dq2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1593)

<a id="rule-0bd8c573d3f78"></a> `test_flash_attn_lse_grad_unused`。断言要求 `torch.equal(dq1, dq2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1754)

<a id="rule-6440991d27b05"></a> `test_flash_attn_lse_grad_unused`。断言要求 `torch.equal(dv1, dv2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1595)

<a id="rule-d545abf63e78f"></a> `test_flash_attn_lse_grad_unused`。断言要求 `torch.equal(dv1, dv2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1756)

<a id="rule-71b58892efa93"></a> `test_flash_attn_lse_grad_unused`。断言要求 `torch.equal(dv1, dv3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1601)

<a id="rule-743cf9c95b6e7"></a> `test_flash_attn_lse_grad_unused`。断言要求 `torch.equal(dv1, dv3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1762)

<a id="rule-c8eb8a7495ca9"></a> `test_flash_attn_lse_grad_unused`。断言要求 以下条件不成立（`torch.equal(dk1, dk3)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1599)

<a id="rule-f964d4360e4df"></a> `test_flash_attn_lse_grad_unused`。断言要求 以下条件不成立（`torch.equal(dk1, dk3)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1760)

<a id="rule-0cef8d2998318"></a> `test_flash_attn_lse_grad_unused`。断言要求 以下条件不成立（`torch.equal(dq1, dq3)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1598)

<a id="rule-9e875b56d9f77"></a> `test_flash_attn_lse_grad_unused`。断言要求 以下条件不成立（`torch.equal(dq1, dq3)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1759)

<a id="rule-5a57377c60ea5"></a> `test_flash_attn_lse_grad_unused`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1555)

<a id="rule-1e76e223e5b4e"></a> `test_flash_attn_lse_grad_unused`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1716)

<a id="rule-6a7c025832169"></a> `test_flash_attn_lse_grad_unused`。测试把 `'d'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1556)

<a id="rule-863b77739c724"></a> `test_flash_attn_lse_grad_unused`。测试把 `'d'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1717)

<a id="rule-76fbf692e9832"></a> `test_flash_attn_lse_grad_unused`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1554)

<a id="rule-801f630c64306"></a> `test_flash_attn_lse_grad_unused`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1715)

<a id="rule-b28c9bc9ee8a1"></a> `test_flash_attn_lse_grad_unused`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1557)

<a id="rule-6abcfbb069de5"></a> `test_flash_attn_lse_grad_unused`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1718)

<a id="rule-6a15d36fa0425"></a> `test_flash_attn_mla_absorbed`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `rtol * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2226)

<a id="rule-404fedc568e13"></a> `test_flash_attn_mla_absorbed`。断言要求 `torch.equal(out, out2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2245)

<a id="rule-18eefb17b788a"></a> `test_flash_attn_mla_absorbed`。断言要求 以下条件不成立（`torch.isnan(lse).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2229)

<a id="rule-f4f8dc0400bb4"></a> `test_flash_attn_mla_absorbed`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2076)

<a id="rule-df2887e24bb3e"></a> `test_flash_attn_mla_absorbed`。测试把 `'deterministic'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2074)

<a id="rule-5b2bf7ab3f49b"></a> `test_flash_attn_mla_absorbed`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2070)

<a id="rule-299465a4059e8"></a> `test_flash_attn_mla_absorbed`。测试把 `'has_learnable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2073)

<a id="rule-3224e34855a0e"></a> `test_flash_attn_mla_absorbed`。测试把 `'hdim'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2078)

<a id="rule-cf2febff79f7c"></a> `test_flash_attn_mla_absorbed`。测试把 `'kv_sparsity'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2079)

<a id="rule-c84990b4ee0ad"></a> `test_flash_attn_mla_absorbed`。测试把 `'local_enum'` 轮换为 `[0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2075)

<a id="rule-4955ae841064d"></a> `test_flash_attn_mla_absorbed`。测试把 `'mha_type'` 轮换为 `['mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2072)

<a id="rule-03a394fa13883"></a> `test_flash_attn_mla_absorbed`。测试把 `'seed'` 轮换为 `[0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2100)

<a id="rule-44b24eb2dc03e"></a> `test_flash_attn_mla_absorbed`。测试把 `'shared_kv'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2080)

<a id="rule-d6f93de30086b"></a> `test_flash_attn_mla_absorbed_varlen`。断言要求 `(out_cmp - out_ref_cmp).abs().max().item()` 不超过 `rtol * (out_pt_cmp - out_ref_cmp).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2585)

<a id="rule-816226cc53b4b"></a> `test_flash_attn_mla_absorbed_varlen`。断言要求 `torch.equal(out_cmp, out2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2628)

<a id="rule-4bb2d6188ded1"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'add_unused_qkv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2286)

<a id="rule-1bda7fa4e4d46"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2284)

<a id="rule-d39b1faf8b5fa"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'deterministic'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2282)

<a id="rule-eed94c7562e97"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2278)

<a id="rule-74d8ea474f844"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'has_learnable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2281)

<a id="rule-b8d6b2413f8ce"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'hdim'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2289)

<a id="rule-f7ea565ca3ec2"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'kv_sparsity'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2288)

<a id="rule-a92c3d3f39ae5"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'local_enum'` 轮换为 `[0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2283)

<a id="rule-d56e00b63de6e"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'mha_type'` 轮换为 `['mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2280)

<a id="rule-200dadb0f3b92"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'seed'` 轮换为 `[0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2328)

<a id="rule-c178688467d3b"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'shared_kv'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2290)

<a id="rule-ffa835fc2ed75"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'unpad_q, unpad_kv'` 轮换为 `[(True, True), (True, False), (False, False), (False, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2318)

<a id="rule-d8862d98da330"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'varlen_mode'` 轮换为 `['random', 'full']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2309)

<a id="rule-b86d0a046878c"></a> `test_flash_attn_mla_absorbed_varlen`。测试把 `'zero_lengths_q, zero_lengths_k'` 轮换为 `[(False, False)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2311)

<a id="rule-99acae56d1067"></a> `test_flash_attn_mla_absorbed_varlen`。分支 `unpad_q`。断言要求 以下条件不成立（`torch.isnan(lse).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2591)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
