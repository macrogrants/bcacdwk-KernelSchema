# PORTABLE · 输入与测试条件（75）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-18231bb36aabe"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1141)

<a id="rule-b8a663d00a08f"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1141)

<a id="rule-3872a441b0113"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L551)

<a id="rule-3ff500a2dc06f"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L551)

<a id="rule-a47c853731e73"></a> `test_flash_attn_varlen_output`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1169)

<a id="rule-00544bf79a5b6"></a> `test_flash_attn_varlen_output`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1169)

<a id="rule-696fc9a53b1ff"></a> `test_flash_attn_varlen_output`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L572)

<a id="rule-f95eb3193bbdb"></a> `test_flash_attn_varlen_output`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L572)

<a id="rule-1d58cad34dcc7"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L549)

<a id="rule-0d5ad159757b5"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L549)

<a id="rule-463d0aa0f7459"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1137)

<a id="rule-384379cf82492"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1137)

<a id="rule-67965bff44306"></a> `test_flash_attn_varlen_output`。测试把 `'kvpacked'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1135)

<a id="rule-6f009dc52bb81"></a> `test_flash_attn_varlen_output`。测试把 `'kvpacked'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1135)

<a id="rule-700baafabf7d8"></a> `test_flash_attn_varlen_output`。测试把 `'kvpacked'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L548)

<a id="rule-c66d440dedf3b"></a> `test_flash_attn_varlen_output`。测试把 `'kvpacked'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L548)

<a id="rule-dec91222e4c0d"></a> `test_flash_attn_varlen_output`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1145)

<a id="rule-a641a6af96b24"></a> `test_flash_attn_varlen_output`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1145)

<a id="rule-4002b1e5fc699"></a> `test_flash_attn_varlen_output`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L553)

<a id="rule-736aaaa946974"></a> `test_flash_attn_varlen_output`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L553)

<a id="rule-2684a0542ff15"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1139)

<a id="rule-931d3f18cde14"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1139)

<a id="rule-5dc09a973298e"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L550)

<a id="rule-9ffa113c2ed27"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L550)

<a id="rule-231643a0e66a7"></a> `test_flash_attn_varlen_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 147), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (512, 256), (1024, 1024), (1023, 1024), (1024, 1023), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1152)

<a id="rule-1b919bea80af3"></a> `test_flash_attn_varlen_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 147), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (512, 256), (1024, 1024), (1023, 1024), (1024, 1023), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1152)

<a id="rule-30c3d239efdce"></a> `test_flash_attn_varlen_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 147), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (512, 256), (1024, 1024), (1023, 1024), (1024, 1023), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L556)

<a id="rule-06a0a4aaf48b1"></a> `test_flash_attn_varlen_output`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(1, 147), (113, 203), (128, 217), (113, 211), (108, 256), (256, 512), (512, 256), (1024, 1024), (1023, 1024), (1024, 1023), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L556)

<a id="rule-7ec4a633516ea"></a> `test_flash_attn_varlen_output`。测试把 `'softcap'` 轮换为 `[0.0, 50.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1170)

<a id="rule-23a6ef8f92c74"></a> `test_flash_attn_varlen_output`。测试把 `'softcap'` 轮换为 `[0.0, 50.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1170)

<a id="rule-eaa92755d75c9"></a> `test_flash_attn_varlen_paged_kv_num_splits`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2528)

<a id="rule-89b115f9e63c8"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L720)

<a id="rule-48a3d5c607113"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L720)

<a id="rule-4ffcd705751eb"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L216)

<a id="rule-948c076b29de0"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'alibi'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L216)

<a id="rule-02bc5b699ccba"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L724)

<a id="rule-9b3f4c4bac8f0"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L724)

<a id="rule-437cbf8aa396a"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L218)

<a id="rule-4ec637925e766"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L218)

<a id="rule-831eb3741d423"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 96, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L726)

<a id="rule-bbda3f9adfd27"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 96, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L726)

<a id="rule-fa94242d75524"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 96, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L219)

<a id="rule-1512568132b7f"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'d'` 轮换为 `[32, 59, 64, 80, 96, 128, 160, 192, 224, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L219)

<a id="rule-4156a21502287"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L718)

<a id="rule-d5c3b3ccc7275"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L718)

<a id="rule-bfc0039beb422"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L215)

<a id="rule-3aa4e59ff15e3"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L215)

<a id="rule-a2575190d5a76"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'dropout_p'` 轮换为 `[0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L221)

<a id="rule-29bf6956cb2d7"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'dropout_p'` 轮换为 `[0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L221)

<a id="rule-de3f14d3bff28"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L731)

<a id="rule-7f41acccaee62"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'dropout_p'` 轮换为 `[0.0, 0.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L731)

<a id="rule-8efe77e0c2496"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L214)

<a id="rule-b74fe71ca40fa"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L214)

<a id="rule-779a526542541"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L716)

<a id="rule-986f9567627b6"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'dtype'` 轮换为 `[torch.float16] if is_sm75 else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L716)

<a id="rule-2ca6ca1656e0c"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L722)

<a id="rule-93a4c368eee68"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L722)

<a id="rule-b911eea8d73d3"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L217)

<a id="rule-1b2a4b69fbbab"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'local'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L217)

<a id="rule-3cfb92f012884"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 257, 384, 512, 768, 1025, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L729)

<a id="rule-759c7d1e82be9"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 257, 384, 512, 768, 1025, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L729)

<a id="rule-e62642f95dc36"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 257, 384, 512, 768, 1025, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L220)

<a id="rule-76b7c08713eb7"></a> `test_flash_attn_varlen_qkvpacked`。测试把 `'seqlen'` 轮换为 `[97, 128, 200, 257, 384, 512, 768, 1025, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L220)

<a id="rule-8f49527483324"></a> `test_float32_writes_promote_to_complex64`。断言要求 `out[0]` 等于 `complex(5.0, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L653)

<a id="rule-5a536e55c4891"></a> `test_float32_writes_promote_to_complex64`。断言要求 `out[1]` 等于 `complex(-2.5, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L654)

<a id="rule-623172b309c7c"></a> `test_float64_writes_promote_to_complex64`。断言要求 `out[0]` 等于 `complex(np.float32(3.14), 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L669)

<a id="rule-7592803b37731"></a> `test_fmha_v2_prefill_deepseek`。测试把 `'batch_size'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L335)

<a id="rule-7e2b94d61a1d3"></a> `test_fmha_v2_prefill_deepseek`。测试把 `'head_dim_qk'` 轮换为 `[192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L337)

<a id="rule-4d1c7d0274d91"></a> `test_fmha_v2_prefill_deepseek`。测试把 `'head_dim_v'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L338)

<a id="rule-d8eff78b5e586"></a> `test_fmha_v2_prefill_deepseek`。测试把 `'num_heads'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L336)

<a id="rule-bb0fc38da99ef"></a> `test_fmha_v2_prefill_deepseek`。测试把 `'qkv_dtype,o_dtype'` 轮换为 `[(torch.bfloat16, torch.bfloat16), (torch.float8_e4m3fn, torch.bfloat16), (torch.float8_e4m3fn, torch.float16)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L340)

<a id="rule-76ac485bc6d5d"></a> `test_fmha_v2_prefill_deepseek`。测试把 `'seq_len'` 轮换为 `[1024, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L339)

<a id="rule-34d1ea3c5ff66"></a> `test_fp32_long_seq_filtered_deterministic_regression_matrix`。测试把 `'api_kind'` 轮换为 `['top_k', 'page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1860)

<a id="rule-3696837cfb5a4"></a> `test_fp32_long_seq_filtered_deterministic_regression_matrix`。测试把 `('builder', 'case_name')` 轮换为 `[(_build_fp32_long_seq_overflow_inputs, 'refine_overflow'), (_build_fp32_long_seq_pivot_mismatch_inputs, 'pivot_rebuild')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1853)

<a id="rule-cdb2c477165b5"></a> `test_fp32_long_seq_regression_matrix`。测试把 `'api_kind'` 轮换为 `['top_k', 'page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1839)

<a id="rule-cb31e9e0ec5f1"></a> `test_fp4_moe_autotune`。测试把 `'num_experts'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L259)

<a id="rule-bb59dd2e32507"></a> `test_fp4_moe_autotune`。测试把 `'num_tokens'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L258)

<a id="rule-9a593a4686069"></a> `test_fp4_moe_autotune`。测试把 `'routed'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L257)

<a id="rule-4c0c976f93d3b"></a> `test_fp4_moe_autotune`。测试把 `'top_k'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L260)

<a id="rule-bd102030df800"></a> `test_fp4_moe_gemm_bias_changes_output`。测试把 `'bias'` 轮换为 `['gemm2', 'gemm1']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L588)

<a id="rule-66cff7b20a068"></a> `test_fp4_moe_gemm_bias_changes_output`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L586)

<a id="rule-0e4a887a9ba9e"></a> `test_fp4_moe_gemm_bias_changes_output`。测试把 `'intermediate_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L587)

<a id="rule-7726c6aba9ac1"></a> `test_fp4_moe_gemm_bias_changes_output`。测试把 `'moe_impl'` 轮换为 `[pytest.param(FP4Moe(quant_mode=QuantMode.FP4_MXFP4_MXFP8), id='MxFP4xMxFP8')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L589)

<a id="rule-14cb87d029039"></a> `test_fp4_moe_gemm_bias_changes_output`。测试把 `'num_tokens'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L585)

<a id="rule-6b035901d3051"></a> `test_fp4_quantization`。测试把 `'backend'` 轮换为 `FP4_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L130)

<a id="rule-5e9e8b7f0253a"></a> `test_fp4_quantization`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L134)

<a id="rule-1ed447c48fa0a"></a> `test_fp4_quantization`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L131)

<a id="rule-276ade17e42e6"></a> `test_fp4_quantization`。测试把 `'is_swizzled'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L136)

<a id="rule-2bd4f3501c906"></a> `test_fp4_quantization`。测试把 `'seed'` 轮换为 `SEEDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L133)

<a id="rule-46ce1d960040a"></a> `test_fp4_quantization`。测试把 `'sf_use_ue8m0'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L135)

<a id="rule-540d51e0f1586"></a> `test_fp4_quantization`。测试把 `'shape'` 轮换为 `SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L132)

<a id="rule-f4b60ce6ab641"></a> `test_fp4_quantize_round_trip_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(M=64, K=256), dict(M=17, K=128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fp4_quantize_round_trip_reference_correctness.py#L13)

<a id="rule-b86282da230b4"></a> `test_fp4_quantize_unaligned_m_non_swizzled`。测试把 `'backend'` 轮换为 `BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L54)

<a id="rule-aa853a07126da"></a> `test_fp4_quantize_unaligned_m_non_swizzled`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L56)

<a id="rule-b09a06df1965d"></a> `test_fp4_quantize_unaligned_m_non_swizzled`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L52)

<a id="rule-cb30e585f8821"></a> `test_fp4_quantize_unaligned_m_non_swizzled`。测试把 `'seed'` 轮换为 `SEEDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L55)

<a id="rule-9d70d57bb1581"></a> `test_fp4_quantize_unaligned_m_non_swizzled`。测试把 `'shape'` 轮换为 `UNALIGNED_M_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L53)

<a id="rule-63fabdd559789"></a> `test_fp8_block_scale_moe_routing_replay`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L828)

<a id="rule-506228fbabd77"></a> `test_fp8_block_scale_moe_routing_replay`。测试把 `'intermediate_size'` 轮换为 `[1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L829)

<a id="rule-2e0325f58aab8"></a> `test_fp8_block_scale_moe_routing_replay`。测试把 `'num_experts'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L830)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
