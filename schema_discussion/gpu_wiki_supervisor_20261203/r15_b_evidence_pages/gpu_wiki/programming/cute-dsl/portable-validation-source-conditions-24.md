# PORTABLE · 输入与测试条件（24）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b94b21aea9eaa"></a> `test_fast_sampling`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L420)

<a id="rule-2eb5604f4afe5"></a> `test_fast_sampling`。测试把 `'tile_m,tile_n'` 轮换为 `[(64, 64), (128, 128), (64, 128), (128, 64), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L421)

<a id="rule-786508e0146f3"></a> `test_fast_sampling`。测试把 `'tile_m,tile_n'` 轮换为 `[(64, 64), (128, 128), (64, 128), (128, 64), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L421)

<a id="rule-31f783f4f4775"></a> `test_fixed_length_masks`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L279)

<a id="rule-1e3ddb8ed9a5b"></a> `test_fixed_length_masks`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L279)

<a id="rule-508bd1a613ce0"></a> `test_fixed_length_masks`。测试把 `'batch_size'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L210)

<a id="rule-87a8ce0ac4d78"></a> `test_fixed_length_masks`。测试把 `'batch_size'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L210)

<a id="rule-0a6a9bff75d8b"></a> `test_fixed_length_masks`。测试把 `'mask_name'` 轮换为 `['block_diagonal', 'mini_causal']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L212)

<a id="rule-396243cb21ed2"></a> `test_fixed_length_masks`。测试把 `'mask_name'` 轮换为 `['block_diagonal', 'mini_causal']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L212)

<a id="rule-b22a4d5d05f94"></a> `test_fixed_length_masks`。测试把 `'nheads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L211)

<a id="rule-0d7eb5cc78aa7"></a> `test_fixed_length_masks`。测试把 `'nheads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L211)

<a id="rule-ea92887d51bcd"></a> `test_fixed_length_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L208)

<a id="rule-ae5221a22618a"></a> `test_fixed_length_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L208)

<a id="rule-bc8ea48c8acb8"></a> `test_fixed_length_masks`。测试把 `'tile_m,tile_n'` 轮换为 `TILE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L209)

<a id="rule-fe8868914abe6"></a> `test_fixed_length_masks`。测试把 `'tile_m,tile_n'` 轮换为 `TILE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L209)

<a id="rule-017c4bfae6ce7"></a> `test_flash_attn_bwd_mask_mod_aux_scalars_produces_grads`。断言要求 （`k.grad` 对象不同于 `None`） 且 （`torch.isfinite(k.grad).all()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2661)

<a id="rule-1144bf93e33b9"></a> `test_flash_attn_bwd_mask_mod_aux_scalars_produces_grads`。断言要求 （`q.grad` 对象不同于 `None`） 且 （`torch.isfinite(q.grad).all()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2660)

<a id="rule-6394e88c0b089"></a> `test_flash_attn_bwd_mask_mod_aux_scalars_produces_grads`。断言要求 （`v.grad` 对象不同于 `None`） 且 （`torch.isfinite(v.grad).all()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2662)

<a id="rule-de32e696f1f6a"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `dk_out` 对象是 `dk`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1467)

<a id="rule-52c9a398f14fb"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `dk_out` 对象是 `dk`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1628)

<a id="rule-0869c1f035147"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `dq_out` 对象是 `dq`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1466)

<a id="rule-b702c4bd72daa"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `dq_out` 对象是 `dq`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1627)

<a id="rule-aac0d05a82de6"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `dv_out` 对象是 `dv`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1468)

<a id="rule-9a1c371cc3f33"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `dv_out` 对象是 `dv`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1629)

<a id="rule-d8f61a002e9cf"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `torch.allclose(dk, dk_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1470)

<a id="rule-2246e8f8a3322"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `torch.allclose(dk, dk_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1631)

<a id="rule-b3a43bcac8b73"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `torch.allclose(dq, dq_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1469)

<a id="rule-676e05dd69460"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `torch.allclose(dq, dq_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1630)

<a id="rule-75d82abd54c7d"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `torch.allclose(dv, dv_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1471)

<a id="rule-3d488f79f5d4f"></a> `test_flash_attn_bwd_preallocated_outputs`。断言要求 `torch.allclose(dv, dv_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1632)

<a id="rule-2491a0b48f4bd"></a> `test_flash_attn_bwd_preallocated_outputs`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1436)

<a id="rule-c987bdbc9f64b"></a> `test_flash_attn_bwd_preallocated_outputs`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1597)

<a id="rule-09eadffa9c224"></a> `test_flash_attn_bwd_preallocated_outputs`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1437)

<a id="rule-677cdda37bba4"></a> `test_flash_attn_bwd_preallocated_outputs`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1598)

<a id="rule-b071342f38650"></a> `test_flash_attn_bwd_preallocated_outputs`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1435)

<a id="rule-f8fd56265e882"></a> `test_flash_attn_bwd_preallocated_outputs`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1596)

<a id="rule-3bc63fed874f5"></a> `test_flash_attn_bwd_preallocated_outputs`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1438)

<a id="rule-8047a7c25ca91"></a> `test_flash_attn_bwd_preallocated_outputs`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1599)

<a id="rule-63e6242b19a9b"></a> `test_flash_attn_combine`。断言要求 `lse_no_lse` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L95)

<a id="rule-24e013a04c652"></a> `test_flash_attn_combine`。断言要求 `torch.allclose(lse, lse_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L330)

<a id="rule-fcdb5c36733a8"></a> `test_flash_attn_combine`。断言要求 `torch.allclose(lse, lse_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L330)

<a id="rule-295bbb16321ad"></a> `test_flash_attn_combine`。断言要求 `torch.allclose(out_no_lse, out, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L96)

<a id="rule-ec76df0250afb"></a> `test_flash_attn_combine`。断言要求 （`(out - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item()`） 或 （`torch.allclose(out, out_pt, atol=1e-05, rtol=1e-05)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L331)

<a id="rule-be7bde68ddd1c"></a> `test_flash_attn_combine`。断言要求 （`(out - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item()`） 或 （`torch.allclose(out, out_pt, atol=1e-05, rtol=1e-05)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L331)

<a id="rule-7529aeae60de2"></a> `test_flash_attn_combine`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L304)

<a id="rule-0e8d2f6da9202"></a> `test_flash_attn_combine`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L304)

<a id="rule-47a2660628d4d"></a> `test_flash_attn_combine`。测试把 `'d'` 轮换为 `[64, 96, 128, 192, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L49)

<a id="rule-b9f5f1f7db6f9"></a> `test_flash_attn_combine`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L303)

<a id="rule-c4e2fee2b13ac"></a> `test_flash_attn_combine`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L303)

<a id="rule-2e410d6fa6bfa"></a> `test_flash_attn_combine`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L46)

<a id="rule-2a42cbf217e29"></a> `test_flash_attn_combine`。测试把 `'num_splits'` 轮换为 `[1, 2, 3, 5, 17, 32, 55, 97, 133]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L54)

<a id="rule-c83837875fef3"></a> `test_flash_attn_combine`。测试把 `'num_splits'` 轮换为 `[2, 5, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L306)

<a id="rule-0f91693343e41"></a> `test_flash_attn_combine`。测试把 `'num_splits'` 轮换为 `[2, 5, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L306)

<a id="rule-a641c78132b87"></a> `test_flash_attn_combine`。测试把 `'seqlen'` 轮换为 `[1, 2, 3, 32, 64, 256, 113, 108, 640, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L51)

<a id="rule-852ddcb6c01a9"></a> `test_flash_attn_combine`。测试把 `'seqlen'` 轮换为 `[32, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L305)

<a id="rule-f9ea90f94b990"></a> `test_flash_attn_combine`。测试把 `'seqlen'` 轮换为 `[32, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L305)

<a id="rule-70043c94c8ece"></a> `test_flash_attn_combine_varlen`。测试把 `'d'` 轮换为 `[64, 96, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L103)

<a id="rule-485f085ae5f52"></a> `test_flash_attn_combine_varlen`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L101)

<a id="rule-ec4475adbe19b"></a> `test_flash_attn_combine_varlen`。测试把 `'num_splits'` 轮换为 `[2, 5, 17, 55]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L107)

<a id="rule-996570ab70f40"></a> `test_flash_attn_combine_varlen`。测试把 `'seqlen'` 轮换为 `[1, 32, 113, 256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L105)

<a id="rule-2aefb92b0b5d6"></a> `test_flash_attn_combine_varlen`。测试把 `'varlen_mode'` 轮换为 `['cu_seqlens', 'seqused', 'cu_seqlens_seqused']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L109)

<a id="rule-e699b3f81018a"></a> `test_flash_attn_combine_varlen`。分支 `use_cu_seqlens`。断言要求 `lse_no_lse` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L182)

<a id="rule-1ef2747a0a5ef"></a> `test_flash_attn_combine_varlen`。分支 `use_cu_seqlens`。断言要求 `torch.allclose(out_no_lse[start:start + sl], out[start:start + sl], atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L187)

<a id="rule-54dd91e98042d"></a> `test_flash_attn_combine_varlen_batch_idx`。断言要求 `perm.shape[0]` 等于 `batch_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L256)

<a id="rule-1baee9b75e9d7"></a> `test_flash_attn_combine_varlen_batch_idx`。测试把 `'d'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L224)

<a id="rule-449959ca81e23"></a> `test_flash_attn_combine_varlen_batch_idx`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L222)

<a id="rule-447781918c555"></a> `test_flash_attn_combine_varlen_batch_idx`。测试把 `'num_splits'` 轮换为 `[2, 5, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L228)

<a id="rule-7a034c1ccdf56"></a> `test_flash_attn_combine_varlen_batch_idx`。测试把 `'seqlen'` 轮换为 `[32, 113, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L226)

<a id="rule-5c51d7145f655"></a> `test_flash_attn_empty_q_dense`。断言要求 `out.numel()` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2904)

<a id="rule-f0faa6a43d548"></a> `test_flash_attn_empty_q_dense`。断言要求 `out.shape` 等于 `(batch_size, seqlen_q, nheads, d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2900)

<a id="rule-c8a813c9bf57e"></a> `test_flash_attn_empty_q_dense`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2868)

<a id="rule-edbbe25a2d5b0"></a> `test_flash_attn_empty_q_dense`。测试把 `'shape'` 轮换为 `[(2, 0), (0, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2860)

<a id="rule-4844f64e21e68"></a> `test_flash_attn_empty_q_dense`。分支 `lse is not None`。断言要求 `lse.numel()` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2906)

<a id="rule-b329f5fad8c93"></a> `test_flash_attn_empty_q_varlen`。断言要求 `out.numel()` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2951)

<a id="rule-7528ec8e43bec"></a> `test_flash_attn_empty_q_varlen`。断言要求 `out.shape` 等于 `(0, nheads, d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2950)

<a id="rule-1273f444c1228"></a> `test_flash_attn_empty_q_varlen`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2909)

<a id="rule-2c25ce972de60"></a> `test_flash_attn_empty_q_varlen`。分支 `lse is not None`。断言要求 `lse.numel()` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2953)

<a id="rule-7ff5587dea5e9"></a> `test_flash_attn_ex2_emu_decode_prefill_consistency`。断言要求 `torch.equal(out_prefill[-1], out_decode[0])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L3012)

<a id="rule-dd05c4e55f0ac"></a> `test_flash_attn_ex2_emu_decode_prefill_consistency`。测试把 `'seqlen_k'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2956)

<a id="rule-c01c46de3b37f"></a> `test_flash_attn_fwd_mask_mod_aux_scalars_matches_flex`。测试把 `'limit'` 轮换为 `[64, 96]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2623)

<a id="rule-16172e301e9d1"></a> `test_flash_attn_invalid_head_dim`。测试把 `'head_dim'` 轮换为 `[4, 148, 288]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1693)

<a id="rule-83f2dde7713fc"></a> `test_flash_attn_invalid_head_dim`。测试把 `'head_dim'` 轮换为 `[4, 148, 288]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2055)

<a id="rule-13b2a89151ede"></a> `test_flash_attn_kvcache`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `mult * (out_pt - out_ref).abs().max().item() + 1e-05`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1426)

<a id="rule-26d0fd2b98188"></a> `test_flash_attn_kvcache`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `mult * (out_pt - out_ref).abs().max().item() + 1e-05`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1587)

<a id="rule-1f1d68f2b9c17"></a> `test_flash_attn_kvcache`。断言要求 `(out - out_ref).abs().mean().item()` 不超过 `mult_mean * (out_pt - out_ref).abs().mean().item()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1430)

<a id="rule-b69ba9b547506"></a> `test_flash_attn_kvcache`。断言要求 `(out - out_ref).abs().mean().item()` 不超过 `mult_mean * (out_pt - out_ref).abs().mean().item()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1591)

<a id="rule-925aebce70610"></a> `test_flash_attn_kvcache`。断言要求 `nheads % nheads_k` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L971)

<a id="rule-fd21de38a49b2"></a> `test_flash_attn_kvcache`。断言要求 `nheads % nheads_k` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1132)

<a id="rule-2b68b635e2ffc"></a> `test_flash_attn_kvcache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L885)

<a id="rule-a67459afae1c7"></a> `test_flash_attn_kvcache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1045)

<a id="rule-d03fbdc6f8b1f"></a> `test_flash_attn_kvcache`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L909)

<a id="rule-ac9c2516f53c1"></a> `test_flash_attn_kvcache`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1069)

<a id="rule-218ca29859864"></a> `test_flash_attn_kvcache`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L875)

<a id="rule-c5f14583e1c84"></a> `test_flash_attn_kvcache`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1035)

<a id="rule-e48dab6eed1ea"></a> `test_flash_attn_kvcache`。测试把 `'has_batch_idx'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L901)

<a id="rule-98657f904d3a6"></a> `test_flash_attn_kvcache`。测试把 `'has_batch_idx'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1061)

<a id="rule-b6fc525f34bc3"></a> `test_flash_attn_kvcache`。测试把 `'has_learnable_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L879)

<a id="rule-4c19cceda7afe"></a> `test_flash_attn_kvcache`。测试把 `'has_learnable_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1039)

<a id="rule-c939c9bd0c826"></a> `test_flash_attn_kvcache`。测试把 `'has_leftpad'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L899)

<a id="rule-1fa33ee18f99a"></a> `test_flash_attn_kvcache`。测试把 `'has_leftpad'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1059)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
