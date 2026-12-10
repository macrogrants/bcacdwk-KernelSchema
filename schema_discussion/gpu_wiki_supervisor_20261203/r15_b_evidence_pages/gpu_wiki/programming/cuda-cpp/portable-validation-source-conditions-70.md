# PORTABLE · 输入与测试条件（70）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3fd162c352a62"></a> `test_export_compile_commands_output_option`。断言要求 `'Successfully exported 1 compile commands'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L296)

<a id="rule-e5d8ef09355b8"></a> `test_export_compile_commands_output_option`。断言要求 `output_file.exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L297)

<a id="rule-975656e25db54"></a> `test_export_compile_commands_output_option`。断言要求 以下条件不成立（`ignored_file.exists()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L298)

<a id="rule-6010c18b6498e"></a> `test_fake_mode_intercepts_int_cast`。断言要求 `float(t)` 等于 `float(_INT_SENTINEL)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L230)

<a id="rule-d40412d106314"></a> `test_fake_mode_intercepts_int_cast`。断言要求 `int(t)` 等于 `_INT_SENTINEL`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L228)

<a id="rule-c67a6b8f059bf"></a> `test_fake_mode_intercepts_item_float`。断言要求 `t.sum().item()` 等于 `_FLOAT_SENTINEL`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L209)

<a id="rule-d3f0db87a5cbc"></a> `test_fake_mode_intercepts_item_int`。断言要求 `t.sum().item()` 等于 `_INT_SENTINEL`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L200)

<a id="rule-4b18357a70e4a"></a> `test_fake_mode_intercepts_tolist`。断言要求 `t.tolist()` 等于 `[_INT_SENTINEL] * 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L219)

<a id="rule-f9d8e7f8fc040"></a> `test_fake_mode_passes_through_other_ops`。断言要求 `b.shape` 等于 `(3, 4)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L243)

<a id="rule-5f95beb6e2b76"></a> `test_fake_mode_passes_through_other_ops`。断言要求 `c.shape` 等于 `(4, 3)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L244)

<a id="rule-f519df1ed0137"></a> `test_fake_mode_passes_through_other_ops`。断言要求 `d.shape` 等于 `(3, 3)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L245)

<a id="rule-cb8b1b7fc80c3"></a> `test_falcon_generation`。测试把 `'model_name'` 轮换为 `['tiiuae/falcon-7b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_falcon.py#L185)

<a id="rule-b308c6288fb64"></a> `test_falcon_optimized`。测试把 `'model_name'` 轮换为 `['tiiuae/falcon-7b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_falcon.py#L35)

<a id="rule-3f3b9e1c117e4"></a> `test_falcon_parallel_forward`。测试把 `'model_name'` 轮换为 `['tiiuae/falcon-40b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_falcon.py#L103)

<a id="rule-3e130416bd89e"></a> `test_falcon_parallel_forward`。测试把 `'world_size'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_falcon.py#L102)

<a id="rule-b7293ceb39ced"></a> `test_falcon_parallel_generation`。测试把 `'model_name'` 轮换为 `['tiiuae/falcon-40b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_falcon.py#L293)

<a id="rule-84e3b61522a67"></a> `test_falcon_parallel_generation`。测试把 `'world_size'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_falcon.py#L292)

<a id="rule-25d4b5fa157a8"></a> `test_falcon_state_dict`。测试把 `'model_name'` 轮换为 `['tiiuae/falcon-7b', 'tiiuae/falcon-40b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_falcon.py#L20)

<a id="rule-78af7dc83cfb7"></a> `test_fallback_knobs_bf16`。测试把 `'num_tokens,hidden_size'` 轮换为 `RANDOM_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L298)

<a id="rule-0e2d20bc00a8e"></a> `test_fallback_knobs_fp8`。测试把 `'num_tokens,hidden_size'` 轮换为 `RANDOM_SHAPES_FP8`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L342)

<a id="rule-eacf1968b09f1"></a> `test_fallback_knobs_nvfp4`。测试把 `'num_tokens,hidden_size'` 轮换为 `RANDOM_SHAPES_NVFP4`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L388)

<a id="rule-351cca0fda1dc"></a> `test_ffpa_attn_forward_decode_impl_matches_sdpa_for_larger_queries`。断言要求 `o.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1030)

<a id="rule-60192bb348415"></a> `test_ffpa_attn_forward_decode_impl_matches_sdpa_for_larger_queries`。断言要求 `o.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1029)

<a id="rule-5ba2aa2248f46"></a> `test_ffpa_attn_forward_decode_impl_matches_sdpa_for_larger_queries`。断言要求 `torch.isfinite(o).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1031)

<a id="rule-c51b8a5bd559c"></a> `test_ffpa_attn_forward_decode_impl_matches_sdpa_for_larger_queries`。测试把 `'Nq,Nkv,D'` 轮换为 `[(32, 8192, 512), (512, 8192, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1008)

<a id="rule-a7b8e24d35ebc"></a> `test_ffpa_attn_forward_decode_impl_matches_sdpa_for_larger_queries`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1007)

<a id="rule-85ded8b618e89"></a> `test_ffpa_attn_func_backward_autotune_enables_saved_forward_autotune`。断言要求 `out.shape` 等于 `q.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L647)

<a id="rule-6bd6005fb1132"></a> `test_ffpa_attn_func_backward_autotune_enables_saved_forward_autotune`。断言要求 `seen_autotune` 等于 `[True]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L648)

<a id="rule-35825511e4dac"></a> `test_ffpa_attn_func_boundary_seqlen`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1088)

<a id="rule-8b4eefaea51a8"></a> `test_ffpa_attn_func_boundary_seqlen`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1089)

<a id="rule-9687ec1754cd4"></a> `test_ffpa_attn_func_boundary_seqlen`。测试把 `'B,H,N,D'` 轮换为 `BOUNDARY_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1083)

<a id="rule-020decb79a6a8"></a> `test_ffpa_attn_func_boundary_seqlen`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1082)

<a id="rule-55f8089c65c45"></a> `test_ffpa_attn_func_causal_cross_attention`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1287)

<a id="rule-1d40d388ae02d"></a> `test_ffpa_attn_func_causal_cross_attention`。断言要求 `out.shape` 等于 `(B, H, Nq, D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1286)

<a id="rule-9011598803480"></a> `test_ffpa_attn_func_causal_cross_attention`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1288)

<a id="rule-4a2c810db7a58"></a> `test_ffpa_attn_func_causal_cross_attention`。测试把 `'Nq,Nkv,D'` 轮换为 `CAUSAL_CROSS_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1255)

<a id="rule-1a351567a23fc"></a> `test_ffpa_attn_func_causal_cross_attention`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1254)

<a id="rule-f1d60c10f3de5"></a> `test_ffpa_attn_func_causal_cross_attention`。分支 `_is_sdpa_fallback_shape(q, k, forward_backend='triton')`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1269)

<a id="rule-6a163cf028b3a"></a> `test_ffpa_attn_func_causal_cross_attention`。分支 `_is_sdpa_fallback_shape(q, k, forward_backend='triton')`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1268)

<a id="rule-2e00fe5282d37"></a> `test_ffpa_attn_func_causal_cross_attention`。分支 `_is_sdpa_fallback_shape(q, k, forward_backend='triton')`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1270)

<a id="rule-adfad8a2e9712"></a> `test_ffpa_attn_func_causal_gqa`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1347)

<a id="rule-454bf38d9c2b0"></a> `test_ffpa_attn_func_causal_gqa`。断言要求 `out.shape` 等于 `(B, Nh_q, Nq, D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1346)

<a id="rule-c6df97a24966b"></a> `test_ffpa_attn_func_causal_gqa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1348)

<a id="rule-98ed197ebf378"></a> `test_ffpa_attn_func_causal_gqa`。测试把 `'Nh_q,Nh_kv'` 轮换为 `[(8, 1), (32, 4), (32, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1294)

<a id="rule-6bfa949c387fe"></a> `test_ffpa_attn_func_causal_gqa`。测试把 `'Nq,Nkv,D'` 轮换为 `[(128, 128, 128), (1024, 1024, 128), (128, 4096, 256), (1024, 1024, 512), (128, 4096, 512), (512, 2048, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1295)

<a id="rule-57f239050f9f3"></a> `test_ffpa_attn_func_causal_gqa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1293)

<a id="rule-380ecbc41b830"></a> `test_ffpa_attn_func_causal_gqa`。分支 `_is_sdpa_fallback_shape(q, k, forward_backend='triton')`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1330)

<a id="rule-d05056d62f145"></a> `test_ffpa_attn_func_causal_gqa`。分支 `_is_sdpa_fallback_shape(q, k, forward_backend='triton')`。断言要求 `out.shape` 等于 `(B, Nh_q, Nq, D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1329)

<a id="rule-e2d9ef723e122"></a> `test_ffpa_attn_func_causal_gqa`。分支 `_is_sdpa_fallback_shape(q, k, forward_backend='triton')`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1331)

<a id="rule-083c8f974d3d3"></a> `test_ffpa_attn_func_causal_self_attention`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1248)

<a id="rule-3c848ebff344a"></a> `test_ffpa_attn_func_causal_self_attention`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1247)

<a id="rule-c6199ce4550a0"></a> `test_ffpa_attn_func_causal_self_attention`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1249)

<a id="rule-bda322a820424"></a> `test_ffpa_attn_func_causal_self_attention`。测试把 `'N,D'` 轮换为 `CAUSAL_SELF_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1239)

<a id="rule-144d5bf7df8e4"></a> `test_ffpa_attn_func_causal_self_attention`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1238)

<a id="rule-2371e173fa0d6"></a> `test_ffpa_attn_func_cross_attention`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1126)

<a id="rule-a8a451e24f859"></a> `test_ffpa_attn_func_cross_attention`。断言要求 `out.shape` 等于 `(B, H, Nq, D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1125)

<a id="rule-3dc85fe2b74c9"></a> `test_ffpa_attn_func_cross_attention`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1127)

<a id="rule-88f3c9fe592d3"></a> `test_ffpa_attn_func_cross_attention`。测试把 `'D'` 轮换为 `CROSS_HEADDIMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1119)

<a id="rule-2f25e2872f2de"></a> `test_ffpa_attn_func_cross_attention`。测试把 `'Nq,Nkv'` 轮换为 `CROSS_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1118)

<a id="rule-3a51323a1d370"></a> `test_ffpa_attn_func_cross_attention`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1117)

<a id="rule-9623826c6bfee"></a> `test_ffpa_attn_func_cuda_attn_mask_matches_sdpa`。测试把 `'D'` 轮换为 `[320, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L288)

<a id="rule-882de9343ff2d"></a> `test_ffpa_attn_func_cuda_attn_mask_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L287)

<a id="rule-59c958f9073f1"></a> `test_ffpa_attn_func_cuda_attn_mask_matches_sdpa`。测试把 `'mask_kind'` 轮换为 `['bool_2d', 'additive_broadcast']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L289)

<a id="rule-9a31ea81969cd"></a> `test_ffpa_attn_func_cuda_decode_gqa_matches_sdpa`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1002)

<a id="rule-fe3674978f375"></a> `test_ffpa_attn_func_cuda_decode_gqa_matches_sdpa`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1001)

<a id="rule-02c766dae4f5c"></a> `test_ffpa_attn_func_cuda_decode_gqa_matches_sdpa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1003)

<a id="rule-21f5ccbb44c31"></a> `test_ffpa_attn_func_cuda_decode_gqa_matches_sdpa`。测试把 `'Nq,D'` 轮换为 `[(1, 512), (7, 320)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L987)

<a id="rule-50a97d7f0e83d"></a> `test_ffpa_attn_func_cuda_decode_gqa_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L986)

<a id="rule-780402203d8a7"></a> `test_ffpa_attn_func_cuda_decode_matches_sdpa`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L942)

<a id="rule-f9ba0093d3340"></a> `test_ffpa_attn_func_cuda_decode_matches_sdpa`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L941)

<a id="rule-4a6fd040e9f5f"></a> `test_ffpa_attn_func_cuda_decode_matches_sdpa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L943)

<a id="rule-8da13a28ea8c7"></a> `test_ffpa_attn_func_cuda_decode_matches_sdpa`。测试把 `'Nq,Nkv,D,causal'` 轮换为 `[(1, 4096, 512, False), (7, 4096, 320, False), (15, 8192, 512, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L916)

<a id="rule-d5f507f6a5816"></a> `test_ffpa_attn_func_cuda_decode_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L915)

<a id="rule-8bead54331155"></a> `test_ffpa_attn_func_dispatch_shapes`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L154)

<a id="rule-afb04b772e2cd"></a> `test_ffpa_attn_func_dispatch_shapes`。断言要求 `out.shape` 等于 `q.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L153)

<a id="rule-1010c07c41304"></a> `test_ffpa_attn_func_dispatch_shapes`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L155)

<a id="rule-0f9d13dd33ae5"></a> `test_ffpa_attn_func_dispatch_shapes`。测试把 `'B,H,N,D'` 轮换为 `DISPATCH_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L149)

<a id="rule-b4b8f830b7f15"></a> `test_ffpa_attn_func_dispatch_shapes`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L148)

<a id="rule-1f2c4aad93329"></a> `test_ffpa_attn_func_gqa`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1178)

<a id="rule-abed74aa962b3"></a> `test_ffpa_attn_func_gqa`。断言要求 `out.shape` 等于 `(B, Nh_q, Nq, D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1177)

<a id="rule-b299881f31a9c"></a> `test_ffpa_attn_func_gqa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1179)

<a id="rule-dc47006e177c4"></a> `test_ffpa_attn_func_gqa`。测试把 `'D'` 轮换为 `GQA_HEADDIMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1165)

<a id="rule-52b07d1e89e9c"></a> `test_ffpa_attn_func_gqa`。测试把 `'Nh_q,Nh_kv'` 轮换为 `GQA_HEAD_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1163)

<a id="rule-4ee228de32c6c"></a> `test_ffpa_attn_func_gqa`。测试把 `'Nq,Nkv'` 轮换为 `GQA_SEQLENS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1164)

<a id="rule-83d82fda38db4"></a> `test_ffpa_attn_func_gqa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1162)

<a id="rule-80da6f7d0137a"></a> `test_ffpa_attn_func_large_d_defaults_to_triton`。断言要求 `called['cuda']` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L595)

<a id="rule-5f393ec2917b9"></a> `test_ffpa_attn_func_large_d_defaults_to_triton`。断言要求 `called['triton']` 等于 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L594)

<a id="rule-ff708e6ea049d"></a> `test_ffpa_attn_func_large_d_keeps_selected_backend`。断言要求 `called['cuda' if forward_backend == 'triton' else 'triton']` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L546)

<a id="rule-c63a8569b5331"></a> `test_ffpa_attn_func_large_d_keeps_selected_backend`。断言要求 `called[forward_backend]` 等于 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L545)

<a id="rule-101b0a69eee7f"></a> `test_ffpa_attn_func_large_d_keeps_selected_backend`。测试把 `'forward_backend'` 轮换为 `['cuda', 'triton']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L490)

<a id="rule-c802493bb7c0d"></a> `test_ffpa_attn_func_matches_sdpa`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L142)

<a id="rule-331c6928a194d"></a> `test_ffpa_attn_func_matches_sdpa`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L143)

<a id="rule-0c49fbf762d99"></a> `test_ffpa_attn_func_matches_sdpa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L144)

<a id="rule-d8fe4b0c83ee8"></a> `test_ffpa_attn_func_matches_sdpa`。测试把 `'B,H,N,D'` 轮换为 `CORRECTNESS_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L137)

<a id="rule-7000aa17dcf75"></a> `test_ffpa_attn_func_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L136)

<a id="rule-77fb3badf424a"></a> `test_ffpa_attn_func_routes_directional_tma_ws_flags`。断言要求 `seen_backward` 等于 `[(False, False)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L735)

<a id="rule-d0f7541cb578e"></a> `test_ffpa_attn_func_routes_directional_tma_ws_flags`。断言要求 `seen_forward` 等于 `[(True, True)]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L734)

<a id="rule-1cd609a21b2bd"></a> `test_ffpa_attn_func_small_d_backward_consumes_saved_flash_state`。断言要求 `seen['checked']`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L844)

<a id="rule-8d72ceed085f5"></a> `test_ffpa_attn_func_small_d_backward_consumes_saved_flash_state`。断言要求 `torch.count_nonzero(k.grad)` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L846)

<a id="rule-798adf85edf74"></a> `test_ffpa_attn_func_small_d_backward_consumes_saved_flash_state`。断言要求 `torch.count_nonzero(q.grad)` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L845)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
