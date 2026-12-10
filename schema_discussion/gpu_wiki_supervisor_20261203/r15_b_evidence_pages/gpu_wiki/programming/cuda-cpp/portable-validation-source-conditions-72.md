# PORTABLE · 输入与测试条件（72）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-86c43b6a52e97"></a> `test_flash_attn_bwd_transpose`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1466)

<a id="rule-8742984da2f07"></a> `test_flash_attn_bwd_transpose`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2299)

<a id="rule-a628dfca38604"></a> `test_flash_attn_bwd_transpose`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2299)

<a id="rule-2a7a02703e263"></a> `test_flash_attn_bwd_transpose`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1467)

<a id="rule-d357f017bb506"></a> `test_flash_attn_bwd_transpose`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1467)

<a id="rule-f4aeb62772b62"></a> `test_flash_attn_bwd_transpose`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1465)

<a id="rule-794f7d11ab8a4"></a> `test_flash_attn_bwd_transpose`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1465)

<a id="rule-a1ea0782e0bda"></a> `test_flash_attn_bwd_transpose`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2295)

<a id="rule-43a38a057e0e1"></a> `test_flash_attn_bwd_transpose`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2295)

<a id="rule-f33381198f73d"></a> `test_flash_attn_bwd_transpose`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2301)

<a id="rule-9526f06ca05c7"></a> `test_flash_attn_bwd_transpose`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2301)

<a id="rule-c3b4abc8f926b"></a> `test_flash_attn_bwd_transpose`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1468)

<a id="rule-cf9232e8a2986"></a> `test_flash_attn_bwd_transpose`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1468)

<a id="rule-31b87c5df9957"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2351)

<a id="rule-48f05d4a82d67"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2351)

<a id="rule-23880304f946a"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1520)

<a id="rule-73b993b78cc19"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1520)

<a id="rule-ee958a0e6b6b6"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'d'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2353)

<a id="rule-1a01ef3e3c7c5"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'d'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2353)

<a id="rule-72ca925ec4ab1"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'d'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1521)

<a id="rule-69bc54e0ee77d"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'d'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1521)

<a id="rule-300228134fab7"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2350)

<a id="rule-6f228ba84daa2"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2350)

<a id="rule-525151828125e"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1519)

<a id="rule-a14036fcdc14f"></a> `test_flash_attn_bwd_varlen_overflow`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1519)

<a id="rule-86c7d8834c2e4"></a> `test_flash_attn_bwd_varlen_seqq_zero`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1556)

<a id="rule-7be0aa5b1216f"></a> `test_flash_attn_bwd_varlen_seqq_zero`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1557)

<a id="rule-a70a7362bff28"></a> `test_flash_attn_bwd_varlen_seqq_zero`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1554)

<a id="rule-2d94e90645d7a"></a> `test_flash_attn_bwd_varlen_seqq_zero`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1553)

<a id="rule-68fa3fad8aadd"></a> `test_flash_attn_bwd_varlen_seqq_zero`。测试把 `'nheads_kv'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1555)

<a id="rule-06428b690a6ce"></a> `test_flash_attn_causal`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1458)

<a id="rule-c3cebc111cf4a"></a> `test_flash_attn_causal`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1458)

<a id="rule-a31c63d67d3d0"></a> `test_flash_attn_causal`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L814)

<a id="rule-7d9f19168bdff"></a> `test_flash_attn_causal`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L814)

<a id="rule-1986333319874"></a> `test_flash_attn_causal`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L812)

<a id="rule-41c40a98bcc43"></a> `test_flash_attn_causal`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L812)

<a id="rule-5c3d823fb30f1"></a> `test_flash_attn_causal`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1454)

<a id="rule-8f55a506cf371"></a> `test_flash_attn_causal`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1454)

<a id="rule-a8ace70976f31"></a> `test_flash_attn_causal`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1456)

<a id="rule-9671b2734abbe"></a> `test_flash_attn_causal`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1456)

<a id="rule-bc5b933be5463"></a> `test_flash_attn_causal`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L813)

<a id="rule-4518c57d85111"></a> `test_flash_attn_causal`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L813)

<a id="rule-a94b47434eb2b"></a> `test_flash_attn_causal`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1466)

<a id="rule-68cd79b8bde60"></a> `test_flash_attn_causal`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1466)

<a id="rule-63239412bf415"></a> `test_flash_attn_causal`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L816)

<a id="rule-f568ee46d25fc"></a> `test_flash_attn_causal`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L816)

<a id="rule-859811d942e43"></a> `test_flash_attn_causal`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1464)

<a id="rule-516f980cb601d"></a> `test_flash_attn_causal`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1464)

<a id="rule-743ed5dfeb15f"></a> `test_flash_attn_causal`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L815)

<a id="rule-cb80bb9926923"></a> `test_flash_attn_causal`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L815)

<a id="rule-26269af9b538e"></a> `test_flash_attn_deterministic`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2387)

<a id="rule-0f7d0c125a0ad"></a> `test_flash_attn_deterministic`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2387)

<a id="rule-243c0414150e6"></a> `test_flash_attn_deterministic`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1555)

<a id="rule-952b58310c352"></a> `test_flash_attn_deterministic`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1601)

<a id="rule-cee7de78a815c"></a> `test_flash_attn_deterministic`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2389)

<a id="rule-a0fce660e0e39"></a> `test_flash_attn_deterministic`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2389)

<a id="rule-898103811ca05"></a> `test_flash_attn_deterministic`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1556)

<a id="rule-5553b40517473"></a> `test_flash_attn_deterministic`。测试把 `'d'` 轮换为 `[32, 40, 59, 64, 80, 96, 111, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1602)

<a id="rule-8a13e017dbef3"></a> `test_flash_attn_deterministic`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1553)

<a id="rule-63aa9f2ad8264"></a> `test_flash_attn_deterministic`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1599)

<a id="rule-fc74328293c50"></a> `test_flash_attn_deterministic`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2383)

<a id="rule-6ed2105af9f2e"></a> `test_flash_attn_deterministic`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2383)

<a id="rule-ec70a196c5124"></a> `test_flash_attn_deterministic`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2385)

<a id="rule-5ca7522fd756b"></a> `test_flash_attn_deterministic`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2385)

<a id="rule-4b9777d50fef1"></a> `test_flash_attn_deterministic`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1554)

<a id="rule-a9a5cede85d73"></a> `test_flash_attn_deterministic`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1600)

<a id="rule-e0c459c26c3df"></a> `test_flash_attn_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2397)

<a id="rule-6c3bf712bb02c"></a> `test_flash_attn_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2397)

<a id="rule-89c6050928d38"></a> `test_flash_attn_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1558)

<a id="rule-6a154f7a60d48"></a> `test_flash_attn_deterministic`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 239), (3, 799), (127, 512), (127, 513), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (1023, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1604)

<a id="rule-0c5c3c9a614e4"></a> `test_flash_attn_deterministic`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2395)

<a id="rule-38916b48fe23a"></a> `test_flash_attn_deterministic`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2395)

<a id="rule-9635eef1fe33f"></a> `test_flash_attn_deterministic`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1557)

<a id="rule-4a43fe8d0c886"></a> `test_flash_attn_deterministic`。测试把 `'swap_sq_sk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1603)

<a id="rule-0f22eaf0413f8"></a> `test_flash_attn_kvcache`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1866)

<a id="rule-1cdac35c98663"></a> `test_flash_attn_kvcache`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1866)

<a id="rule-3c56da3bdbfef"></a> `test_flash_attn_kvcache`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1076)

<a id="rule-292221a71ce2d"></a> `test_flash_attn_kvcache`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1076)

<a id="rule-e7bc3d5d1826c"></a> `test_flash_attn_kvcache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1870)

<a id="rule-4922b5fb61d4d"></a> `test_flash_attn_kvcache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1870)

<a id="rule-cacce36372e98"></a> `test_flash_attn_kvcache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1078)

<a id="rule-55e58ed5c6f43"></a> `test_flash_attn_kvcache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1078)

<a id="rule-9ef74018a9231"></a> `test_flash_attn_kvcache`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1885)

<a id="rule-8c679324151c1"></a> `test_flash_attn_kvcache`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1885)

<a id="rule-21693bb663d2f"></a> `test_flash_attn_kvcache`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1085)

<a id="rule-271dde08bdbe7"></a> `test_flash_attn_kvcache`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1085)

<a id="rule-efe4ed9006879"></a> `test_flash_attn_kvcache`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1859)

<a id="rule-aefca97834cb7"></a> `test_flash_attn_kvcache`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1859)

<a id="rule-1b5cc3267f06f"></a> `test_flash_attn_kvcache`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1072)

<a id="rule-a39573e406a29"></a> `test_flash_attn_kvcache`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1072)

<a id="rule-3b160f6021655"></a> `test_flash_attn_kvcache`。测试把 `'has_batch_idx'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1084)

<a id="rule-935a5871d4509"></a> `test_flash_attn_kvcache`。测试把 `'has_batch_idx'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1084)

<a id="rule-46834ae0785ae"></a> `test_flash_attn_kvcache`。测试把 `'has_batch_idx'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1884)

<a id="rule-68aaa0b6ef2e9"></a> `test_flash_attn_kvcache`。测试把 `'has_batch_idx'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1884)

<a id="rule-d21a9cd62287e"></a> `test_flash_attn_kvcache`。测试把 `'has_leftpad'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1881)

<a id="rule-8af6eb6f82c00"></a> `test_flash_attn_kvcache`。测试把 `'has_leftpad'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1881)

<a id="rule-828881915ee79"></a> `test_flash_attn_kvcache`。测试把 `'has_leftpad'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1083)

<a id="rule-689a9bc075b38"></a> `test_flash_attn_kvcache`。测试把 `'has_leftpad'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1083)

<a id="rule-a8662aaa7e41e"></a> `test_flash_attn_kvcache`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1868)

<a id="rule-933f564628154"></a> `test_flash_attn_kvcache`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1868)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
