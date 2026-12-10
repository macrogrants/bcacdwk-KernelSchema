# HOPPER · 输入与测试条件（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1a48c0c69d77e"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `COMPILED_HDIMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L375)

<a id="rule-8ce3aaf4ac169"></a> `test_flash_attn_varlen_output`。测试把 `'d'` 轮换为 `COMPILED_HDIMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L362)

<a id="rule-4691514284b07"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L346)

<a id="rule-e390c579f5bf6"></a> `test_flash_attn_varlen_output`。测试把 `'deterministic'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L360)

<a id="rule-a1097436f6cb0"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16] + ([torch.float16] if not DISABLE_FP16 else []) + ([torch.float8_e4m3fn] if not DISABLE_FP8 else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L352)

<a id="rule-85ea6ff9b671a"></a> `test_flash_attn_varlen_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L340)

<a id="rule-00e5e02e17f66"></a> `test_flash_attn_varlen_output`。测试把 `'has_qv'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L357)

<a id="rule-0e1f90a94a46b"></a> `test_flash_attn_varlen_output`。测试把 `'has_qv'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L345)

<a id="rule-183fed9a61233"></a> `test_flash_attn_varlen_output`。测试把 `'local'` 轮换为 `[False] + ([True] if not DISABLE_LOCAL else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L363)

<a id="rule-ab7bd3b949e91"></a> `test_flash_attn_varlen_output`。测试把 `'local'` 轮换为 `[False] + ([True] if not DISABLE_LOCAL else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L350)

<a id="rule-098ed8dee0bc4"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L355)

<a id="rule-0844c08076c64"></a> `test_flash_attn_varlen_output`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L342)

<a id="rule-04c41d4334c7f"></a> `test_flash_attn_varlen_output`。测试把 `'softcap'` 轮换为 `[0.0] + ([15.0] if not DISABLE_SOFTCAP else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L361)

<a id="rule-6ae68200ff6db"></a> `test_flash_attn_varlen_output`。测试把 `'softcap'` 轮换为 `[0.0] + ([15.0] if not DISABLE_SOFTCAP else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L348)

<a id="rule-57ebf41f04178"></a> `test_single_prefill`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L27)

<a id="rule-4715528071c0e"></a> `test_single_prefill`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L132)

<a id="rule-65d2cc6897909"></a> `test_single_prefill`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L134)

<a id="rule-ad368760803d5"></a> `test_single_prefill`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L28)

<a id="rule-286fe673826cd"></a> `test_single_prefill`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L133)

<a id="rule-c03150d2409b7"></a> `test_single_prefill`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 30.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L29)

<a id="rule-93678305da49c"></a> `test_single_prefill`。测试把 `'num_heads'` 轮换为 `[24, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L131)

<a id="rule-a861f9bed8332"></a> `test_single_prefill`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L26)

<a id="rule-9fcaf455603dc"></a> `test_single_prefill`。测试把 `'num_qo_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L25)

<a id="rule-50eda6b91fc00"></a> `test_single_prefill`。测试把 `'seq_len'` 轮换为 `[11, 99, 1763, 9999, 32767]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper.py#L24)

<a id="rule-155f52de0053e"></a> `test_single_prefill`。测试把 `'seq_len'` 轮换为 `[117, 509, 1011, 2372, 7777, 12315]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_hopper_fp8_attention.py#L130)

[返回HOPPER 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-c81fd6164)
