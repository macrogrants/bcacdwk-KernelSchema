# PORTABLE · 输入与测试条件（27）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7ec1709aad37e"></a> `test_flash_attn_paged_hd256_sm100_tma_gqa`。断言要求 （`nheads % nheads_kv` 等于 `0`） 且 （`seqlen_q % page_size` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1943)

<a id="rule-c49ae6293de27"></a> `test_flash_attn_paged_hd256_sm100_tma_gqa`。测试把 `'nheads_kv'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1925)

<a id="rule-ccee31bd5741c"></a> `test_flash_attn_paged_hd256_sm100_tma_shuffled`。断言要求 `torch.allclose(out_paged, out_ref, atol=0.001, rtol=0.001)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2050)

<a id="rule-37a3f44b1412a"></a> `test_flash_attn_seqlen_k_zero`。断言要求 `out.shape` 等于 `(batch_size, seqlen_q, nheads, dv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2847)

<a id="rule-6e15ec97c4f12"></a> `test_flash_attn_seqlen_k_zero`。断言要求 `torch.all(out == 0).item()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2849)

<a id="rule-1dfd8f134221a"></a> `test_flash_attn_seqlen_k_zero`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2798)

<a id="rule-bb1e72ca2af48"></a> `test_flash_attn_seqlen_k_zero`。测试把 `'d'` 轮换为 `[128, 192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2799)

<a id="rule-46956a20b5938"></a> `test_flash_attn_seqlen_k_zero`。测试把 `'seqlen_q'` 轮换为 `[1, 64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2800)

<a id="rule-c7ff07cbc9809"></a> `test_flash_attn_seqlen_k_zero`。分支 `lse is not None`。断言要求 `torch.all(torch.isinf(lse) & (lse < 0)).item()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2852)

<a id="rule-cdeebc0ea6a76"></a> `test_flash_attn_small_head_dim`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L502)

<a id="rule-42ca57f2e68a7"></a> `test_flash_attn_small_head_dim`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L468)

<a id="rule-e9953890a121f"></a> `test_flash_attn_small_head_dim`。测试把 `'d'` 轮换为 `[8, 16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L469)

<a id="rule-0270c7973026c"></a> `test_flash_attn_small_head_dim`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L467)

<a id="rule-eb07ae4e5d48b"></a> `test_flash_attn_small_head_dim`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L470)

<a id="rule-fd24abcbf3241"></a> `test_flash_attn_varlen_output`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L411)

<a id="rule-e54e6694aaeb3"></a> `test_flash_attn_varlen_output`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L413)

<a id="rule-daa615629f7f1"></a> `test_flash_attn_varlen_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `rtol * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L643)

<a id="rule-5a008edbb03c3"></a> `test_flash_attn_varlen_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `rtol * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L645)

<a id="rule-822fa972df155"></a> `test_flash_attn_varlen_output`。断言要求 `(out_cmp - out_ref_cmp).abs().max().item()` 不超过 `rtol * (out_pt_cmp - out_ref_cmp).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L735)

<a id="rule-6816bf7d6b808"></a> `test_flash_attn_varlen_output`。断言要求 `(out_cmp - out_ref_cmp).abs().max().item()` 不超过 `rtol * (out_pt_cmp - out_ref_cmp).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L890)

<a id="rule-b8c6181e36545"></a> `test_flash_attn_varlen_output`。断言要求 `(out_reshaped - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L152)

<a id="rule-bce97bfeb8e80"></a> `test_flash_attn_varlen_output`。断言要求 `(out_reshaped - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L152)

<a id="rule-8b7d1a29d482e"></a> `test_flash_attn_varlen_output`。断言要求 `dk_varlen.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L166)

<a id="rule-e5d4b92de861d"></a> `test_flash_attn_varlen_output`。断言要求 `dk_varlen.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L166)

<a id="rule-378bc95a72829"></a> `test_flash_attn_varlen_output`。断言要求 `dk_varlen.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L163)

<a id="rule-1727cea2ba455"></a> `test_flash_attn_varlen_output`。断言要求 `dk_varlen.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L163)

<a id="rule-108c03a256d44"></a> `test_flash_attn_varlen_output`。断言要求 `dq_varlen.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L165)

<a id="rule-dc4c1b26bf673"></a> `test_flash_attn_varlen_output`。断言要求 `dq_varlen.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L165)

<a id="rule-da1b0eec1c391"></a> `test_flash_attn_varlen_output`。断言要求 `dq_varlen.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L162)

<a id="rule-a504166dc6a1a"></a> `test_flash_attn_varlen_output`。断言要求 `dq_varlen.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L162)

<a id="rule-9fe5ace1b996b"></a> `test_flash_attn_varlen_output`。断言要求 `dv_varlen.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L167)

<a id="rule-1cd99a4a53efa"></a> `test_flash_attn_varlen_output`。断言要求 `dv_varlen.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L167)

<a id="rule-5c30f8342470e"></a> `test_flash_attn_varlen_output`。断言要求 `dv_varlen.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L164)

<a id="rule-e87120333842d"></a> `test_flash_attn_varlen_output`。断言要求 `dv_varlen.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L164)

<a id="rule-cd88385a038b4"></a> `test_flash_attn_varlen_output`。测试把 `'add_unused_qkv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L398)

<a id="rule-37703219e0df4"></a> `test_flash_attn_varlen_output`。测试把 `'add_unused_qkv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L524)

<a id="rule-2d26621188102"></a> `test_flash_attn_varlen_output`。测试把 `'add_unused_qkv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L364)

<a id="rule-7ff8cc72f64c4"></a> `test_flash_attn_varlen_output`。测试把 `'add_unused_qkv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L366)

<a id="rule-9550d9e7bc13b"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L395)

<a id="rule-8887f4f22048a"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L521)

<a id="rule-109570819e05a"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L112)

<a id="rule-c78f015f59414"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L112)

<a id="rule-c2e24ceb90164"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L361)

<a id="rule-4879b7c9d7712"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L363)

<a id="rule-87c34e9faebf8"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[64, 128, 192, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L532)

<a id="rule-0e57bfdd5ae43"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[64, 128, 192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L406)

<a id="rule-161cf5d3b1950"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[64, 128, 192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L371)

<a id="rule-887c1a9f79110"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[64, 128, 192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L373)

<a id="rule-521255639ec6a"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L113)

<a id="rule-6d6f440ea4df4"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L113)

<a id="rule-bc7cf9893ddab"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L389)

<a id="rule-b59fd67e9b6ac"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L515)

<a id="rule-366240097559a"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L356)

<a id="rule-92c6b62cbd2c4"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L358)

<a id="rule-17c85c2f8168b"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L382)

<a id="rule-40cbbe14ec1ab"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L508)

<a id="rule-034efd9149693"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L110)

<a id="rule-a5729d0264212"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L110)

<a id="rule-b947fd0dc8f58"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L348)

<a id="rule-b213b13d91a95"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L350)

<a id="rule-24dc442459e39"></a> `test_flash_attn_varlen_output`。测试把 `'has_learnable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L386)

<a id="rule-a1f00c03ca897"></a> `test_flash_attn_varlen_output`。测试把 `'has_learnable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L512)

<a id="rule-147d96be48e1e"></a> `test_flash_attn_varlen_output`。测试把 `'has_learnable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L352)

<a id="rule-b829e1668c10b"></a> `test_flash_attn_varlen_output`。测试把 `'has_learnable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L354)

<a id="rule-24c70251aeb16"></a> `test_flash_attn_varlen_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L388)

<a id="rule-ff42c4ee60662"></a> `test_flash_attn_varlen_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L514)

<a id="rule-b05f86260d82c"></a> `test_flash_attn_varlen_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L354)

<a id="rule-5b3ddfc38f666"></a> `test_flash_attn_varlen_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L356)

<a id="rule-cfe6236bf6b1d"></a> `test_flash_attn_varlen_output`。测试把 `'local_enum'` 轮换为 `[0, 1, 2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L393)

<a id="rule-c33a465560ee4"></a> `test_flash_attn_varlen_output`。测试把 `'local_enum'` 轮换为 `[0, 1, 2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L519)

<a id="rule-399251ba6ebf6"></a> `test_flash_attn_varlen_output`。测试把 `'local_enum'` 轮换为 `[0, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L360)

<a id="rule-fb55ba59b766e"></a> `test_flash_attn_varlen_output`。测试把 `'local_enum'` 轮换为 `[0, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L362)

<a id="rule-b71c91802cfaa"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'gqa', 'mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L111)

<a id="rule-641b30ac95ea1"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'gqa', 'mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L111)

<a id="rule-982b7474f12d3"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L383)

<a id="rule-e883baec6cf17"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L509)

<a id="rule-1a56370b55e71"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L349)

<a id="rule-82d31f74e82f4"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L351)

<a id="rule-0909946274504"></a> `test_flash_attn_varlen_output`。测试把 `'seqlen'` 轮换为 `[128, 256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L114)

<a id="rule-266527c1d994e"></a> `test_flash_attn_varlen_output`。测试把 `'seqlen'` 轮换为 `[128, 256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L114)

<a id="rule-209f398528bf5"></a> `test_flash_attn_varlen_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1024, 1024), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L373)

<a id="rule-e72e6eaf5410c"></a> `test_flash_attn_varlen_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1024, 1024), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L375)

<a id="rule-ce058f8c49228"></a> `test_flash_attn_varlen_output`。测试把 `'softcap'` 轮换为 `[0.0, 15.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L517)

<a id="rule-2fd472e6a6a42"></a> `test_flash_attn_varlen_output`。测试把 `'softcap'` 轮换为 `[0.0, 15.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L357)

<a id="rule-2e91ee9a32e55"></a> `test_flash_attn_varlen_output`。测试把 `'softcap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L392)

<a id="rule-8d6e4bc066043"></a> `test_flash_attn_varlen_output`。测试把 `'softcap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L360)

<a id="rule-263b55307c176"></a> `test_flash_attn_varlen_output`。测试把 `'unpad_q, unpad_kv'` 轮换为 `[(True, True), (False, False), (True, False), (False, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L443)

<a id="rule-c3ee66d002b97"></a> `test_flash_attn_varlen_output`。测试把 `'unpad_q, unpad_kv'` 轮换为 `[(True, True), (False, False), (True, False), (False, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L574)

<a id="rule-867402b6822fa"></a> `test_flash_attn_varlen_output`。测试把 `'varlen_mode'` 轮换为 `['random', 'third', 'full']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L432)

<a id="rule-eefdd93af1606"></a> `test_flash_attn_varlen_output`。测试把 `'varlen_mode'` 轮换为 `['random', 'third', 'full']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L563)

<a id="rule-aab623643a51f"></a> `test_flash_attn_varlen_output`。测试把 `'varlen_mode'` 轮换为 `['random', 'third', 'full']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L380)

<a id="rule-2b129b0125069"></a> `test_flash_attn_varlen_output`。测试把 `'varlen_mode'` 轮换为 `['random', 'third', 'full']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L382)

<a id="rule-83934f127a5cf"></a> `test_flash_attn_varlen_output`。测试把 `'zero_lengths_q, zero_lengths_k'` 轮换为 `[(False, False), (True, False), (False, True), (True, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L434)

<a id="rule-27b39565976df"></a> `test_flash_attn_varlen_output`。测试把 `'zero_lengths_q, zero_lengths_k'` 轮换为 `[(False, False), (True, False), (False, True), (True, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L565)

<a id="rule-dfcce69cc94ce"></a> `test_flash_attn_varlen_output`。测试把 `'zero_lengths_q, zero_lengths_k'` 轮换为 `[(False, False), (True, False), (False, True), (True, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L382)

<a id="rule-819e44c9aabf4"></a> `test_flash_attn_varlen_output`。测试把 `'zero_lengths_q, zero_lengths_k'` 轮换为 `[(False, False), (True, False), (False, True), (True, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L384)

<a id="rule-e635386bc83b9"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128) or (IS_SM100 and d == 256 and (dv == 256))) and (not has_learnable_sink) and (softcap == 0.0)`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1023)

<a id="rule-ab42543d6a546"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128) or (IS_SM100 and d == 256 and (dv == 256))) and (not has_learnable_sink) and (softcap == 0.0)`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1017)

<a id="rule-a14a503b3c061"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128) or (IS_SM100 and d == 256 and (dv == 256))) and (not has_learnable_sink) and (softcap == 0.0)`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1029)

<a id="rule-990f328dcd0a1"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink)`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L863)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
