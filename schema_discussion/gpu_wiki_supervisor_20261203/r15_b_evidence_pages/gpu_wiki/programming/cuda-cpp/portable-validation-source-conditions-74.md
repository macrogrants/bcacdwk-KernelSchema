# PORTABLE · 输入与测试条件（74）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-95892fbdc548a"></a> `test_flash_attn_qkvpacked`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L573)

<a id="rule-872973de7661e"></a> `test_flash_attn_qkvpacked`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L573)

<a id="rule-e9649910a9f3f"></a> `test_flash_attn_qkvpacked`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L119)

<a id="rule-63a3034c53499"></a> `test_flash_attn_qkvpacked`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L119)

<a id="rule-5006297d7cf63"></a> `test_flash_attn_qkvpacked`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 384, 768, 1024, 1025, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L582)

<a id="rule-429955c82a669"></a> `test_flash_attn_qkvpacked`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 384, 768, 1024, 1025, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L582)

<a id="rule-53296553e4b8a"></a> `test_flash_attn_qkvpacked`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 384, 768, 1024, 1025, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L122)

<a id="rule-b12f3de2df636"></a> `test_flash_attn_qkvpacked`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 384, 768, 1024, 1025, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L122)

<a id="rule-187fd72216a59"></a> `test_flash_attn_race_condition`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2172)

<a id="rule-3f96f91810429"></a> `test_flash_attn_race_condition`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2172)

<a id="rule-053d81916694d"></a> `test_flash_attn_race_condition`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1341)

<a id="rule-956bac384d32b"></a> `test_flash_attn_race_condition`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1341)

<a id="rule-33ac62056eaa7"></a> `test_flash_attn_race_condition`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2174)

<a id="rule-34a4be82d778f"></a> `test_flash_attn_race_condition`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2174)

<a id="rule-e88f1d56aefab"></a> `test_flash_attn_race_condition`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1342)

<a id="rule-b08d2cdc750fb"></a> `test_flash_attn_race_condition`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1342)

<a id="rule-490edc2f2cf07"></a> `test_flash_attn_race_condition`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2197)

<a id="rule-ef76d9d0dd30d"></a> `test_flash_attn_race_condition`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2197)

<a id="rule-ef7bf54b3346c"></a> `test_flash_attn_race_condition`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1362)

<a id="rule-e0f3848449e24"></a> `test_flash_attn_race_condition`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1362)

<a id="rule-40c59d8bca790"></a> `test_flash_attn_race_condition`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2171)

<a id="rule-fc4f91c952f62"></a> `test_flash_attn_race_condition`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2171)

<a id="rule-dd8ed71f2fa1b"></a> `test_flash_attn_race_condition`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1340)

<a id="rule-65e328f12e208"></a> `test_flash_attn_race_condition`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1340)

<a id="rule-659d097bdadd2"></a> `test_flash_attn_splitkv`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1736)

<a id="rule-c5ea5762a6762"></a> `test_flash_attn_splitkv`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1736)

<a id="rule-ee079105aabd5"></a> `test_flash_attn_splitkv`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1740)

<a id="rule-8dd120958e6d3"></a> `test_flash_attn_splitkv`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1740)

<a id="rule-ce664c84885f5"></a> `test_flash_attn_splitkv`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1742)

<a id="rule-be515bcc267d4"></a> `test_flash_attn_splitkv`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1742)

<a id="rule-81ca275bff2be"></a> `test_flash_attn_splitkv`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1734)

<a id="rule-55c5a2a3f6096"></a> `test_flash_attn_splitkv`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1734)

<a id="rule-02ea7006392ed"></a> `test_flash_attn_splitkv`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1732)

<a id="rule-a6592a16f0f76"></a> `test_flash_attn_splitkv`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1732)

<a id="rule-35af7135b67e7"></a> `test_flash_attn_splitkv`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1738)

<a id="rule-2596ae3f71e35"></a> `test_flash_attn_splitkv`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1738)

<a id="rule-8ab8163e90f19"></a> `test_flash_attn_splitkv`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(3, 1024), (1, 339), (64, 800), (3, 799), (64, 2048), (16, 20000), (16, 100000), (128, 128), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1750)

<a id="rule-063096a6da304"></a> `test_flash_attn_splitkv`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(3, 1024), (1, 339), (64, 800), (3, 799), (64, 2048), (16, 20000), (16, 100000), (128, 128), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1750)

<a id="rule-17324542a96d9"></a> `test_flash_attn_splitkv`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1748)

<a id="rule-932c3a0d5b347"></a> `test_flash_attn_splitkv`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1748)

<a id="rule-0ca5baa22479e"></a> `test_flash_attn_varlen_causal`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1567)

<a id="rule-d20df2283a3a7"></a> `test_flash_attn_varlen_causal`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1567)

<a id="rule-60e074428c312"></a> `test_flash_attn_varlen_causal`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L913)

<a id="rule-69261a7312680"></a> `test_flash_attn_varlen_causal`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L913)

<a id="rule-955dbdef542e7"></a> `test_flash_attn_varlen_causal`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L911)

<a id="rule-5d3adfebdb01e"></a> `test_flash_attn_varlen_causal`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L911)

<a id="rule-949d7bbbc2165"></a> `test_flash_attn_varlen_causal`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1563)

<a id="rule-7c81f8ab390bd"></a> `test_flash_attn_varlen_causal`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1563)

<a id="rule-3316da9d21a4a"></a> `test_flash_attn_varlen_causal`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1565)

<a id="rule-5cd745632ddb3"></a> `test_flash_attn_varlen_causal`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1565)

<a id="rule-8e6d2b489999c"></a> `test_flash_attn_varlen_causal`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L912)

<a id="rule-09e00980ca512"></a> `test_flash_attn_varlen_causal`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L912)

<a id="rule-47a85f6875666"></a> `test_flash_attn_varlen_causal`。测试把 `'paged_kv_block_size'` 轮换为 `[None, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1591)

<a id="rule-ac4b0d3fcbf23"></a> `test_flash_attn_varlen_causal`。测试把 `'paged_kv_block_size'` 轮换为 `[None, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1591)

<a id="rule-af6541bbdc3dc"></a> `test_flash_attn_varlen_causal`。测试把 `'paged_kv_block_size'` 轮换为 `[None, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L930)

<a id="rule-34e602e86fa41"></a> `test_flash_attn_varlen_causal`。测试把 `'paged_kv_block_size'` 轮换为 `[None, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L930)

<a id="rule-e70276f65ce61"></a> `test_flash_attn_varlen_causal`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1575)

<a id="rule-0dde4e3eb7d74"></a> `test_flash_attn_varlen_causal`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1575)

<a id="rule-059391188abc0"></a> `test_flash_attn_varlen_causal`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L915)

<a id="rule-c92c6b242e3df"></a> `test_flash_attn_varlen_causal`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L915)

<a id="rule-ee2ad96164c76"></a> `test_flash_attn_varlen_causal`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1573)

<a id="rule-788cf9e116bf8"></a> `test_flash_attn_varlen_causal`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1573)

<a id="rule-427553a75542d"></a> `test_flash_attn_varlen_causal`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L914)

<a id="rule-b03ce40b1766f"></a> `test_flash_attn_varlen_causal`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L914)

<a id="rule-3f4a924e69a0a"></a> `test_flash_attn_varlen_deterministic`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2445)

<a id="rule-b0a4b3d857caf"></a> `test_flash_attn_varlen_deterministic`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2445)

<a id="rule-ec436bb458899"></a> `test_flash_attn_varlen_deterministic`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1606)

<a id="rule-e64afc83895a5"></a> `test_flash_attn_varlen_deterministic`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1652)

<a id="rule-1e637ce6795ba"></a> `test_flash_attn_varlen_deterministic`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2447)

<a id="rule-3f2f419f11906"></a> `test_flash_attn_varlen_deterministic`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2447)

<a id="rule-0762dcb420f10"></a> `test_flash_attn_varlen_deterministic`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1607)

<a id="rule-a7f6b3667ca5d"></a> `test_flash_attn_varlen_deterministic`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1653)

<a id="rule-872fa49325ab6"></a> `test_flash_attn_varlen_deterministic`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1604)

<a id="rule-50adf6dabe55a"></a> `test_flash_attn_varlen_deterministic`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1650)

<a id="rule-abab00b74d14f"></a> `test_flash_attn_varlen_deterministic`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2441)

<a id="rule-0b7ee0908867a"></a> `test_flash_attn_varlen_deterministic`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2441)

<a id="rule-1fb5b08440ab8"></a> `test_flash_attn_varlen_deterministic`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2443)

<a id="rule-01cd304c41832"></a> `test_flash_attn_varlen_deterministic`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2443)

<a id="rule-44b55a9f4dd54"></a> `test_flash_attn_varlen_deterministic`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1605)

<a id="rule-19eb95d74be43"></a> `test_flash_attn_varlen_deterministic`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1651)

<a id="rule-6b05f464a68ad"></a> `test_flash_attn_varlen_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2455)

<a id="rule-e526e5cdb4f0b"></a> `test_flash_attn_varlen_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2455)

<a id="rule-784b431e4de59"></a> `test_flash_attn_varlen_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1609)

<a id="rule-fc8847de5ca75"></a> `test_flash_attn_varlen_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1655)

<a id="rule-3dc24e8f944a6"></a> `test_flash_attn_varlen_deterministic`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2453)

<a id="rule-ac5218e8ca9d6"></a> `test_flash_attn_varlen_deterministic`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2453)

<a id="rule-90899528a90e7"></a> `test_flash_attn_varlen_deterministic`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1608)

<a id="rule-c2ba6e270eb10"></a> `test_flash_attn_varlen_deterministic`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1654)

<a id="rule-09b1ec9246c7e"></a> `test_flash_attn_varlen_output`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1143)

<a id="rule-6edc9bd7ded38"></a> `test_flash_attn_varlen_output`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1143)

<a id="rule-aceba16181b64"></a> `test_flash_attn_varlen_output`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L552)

<a id="rule-74a54db9960b4"></a> `test_flash_attn_varlen_output`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L552)

<a id="rule-de04bb09a3fde"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1147)

<a id="rule-5e5b73194d129"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1147)

<a id="rule-ae1265c8f8147"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L554)

<a id="rule-ab44e12ef66ff"></a> `test_flash_attn_varlen_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L554)

<a id="rule-6dca9f9f83529"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1149)

<a id="rule-d5f0747b86dfe"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1149)

<a id="rule-629510327e48b"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L555)

<a id="rule-33ae9ea499559"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L555)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
