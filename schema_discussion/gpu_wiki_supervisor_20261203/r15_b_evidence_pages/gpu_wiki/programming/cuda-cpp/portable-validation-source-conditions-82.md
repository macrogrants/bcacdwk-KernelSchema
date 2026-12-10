# PORTABLE · 输入与测试条件（82）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b63803a8c5acb"></a> `test_int64_indices_sampling`。测试把 `'indices_dtype'` 轮换为 `[torch.int32, torch.int64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1063)

<a id="rule-cbbd921f54072"></a> `test_int64_indices_sampling`。测试把 `'sampling_type'` 轮换为 `['from_probs', 'from_logits', 'top_p', 'top_k', 'min_p', 'top_k_top_p']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1059)

<a id="rule-7a82955a6b303"></a> `test_int64_indices_sampling`。测试把 `'vocab_size'` 轮换为 `[111, 32000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1058)

<a id="rule-f0646068d22f1"></a> `test_interleaved_correctness`。测试把 `'batch_size,ppf,pph,ppw'` 轮换为 `INTERLEAVED_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_qk_rmsnorm_rope.py#L285)

<a id="rule-06141a4aa90e7"></a> `test_intracard_cp_final_state_per_seq`。测试把 `'seq_lens,H,use_gk,use_h0'` 轮换为 `FINAL_STATE_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_intracard_cp.py#L364)

<a id="rule-a90d1ce7a1e49"></a> `test_intracard_cp_stress_repeat`。测试把 `'seq_lens,H,use_gk,use_h0'` 轮换为 `[pytest.param([65536], 4, True, True, id='single-64K-H4-gk-h0'), pytest.param([65536, 4096], 4, True, True, id='multi-64K+4K-H4-gk-h0')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_intracard_cp.py#L407)

<a id="rule-0e3d040402abd"></a> `test_intracard_cp_vs_pytorch_ref`。测试把 `'seq_lens,H,use_gk,use_h0'` 轮换为 `ACCURACY_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_intracard_cp.py#L322)

<a id="rule-ce1bd24225709"></a> `test_inv_remap_state_dict`。测试把 `'model_name'` 轮换为 `['bert-base-uncased', 'bert-large-uncased']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bert.py#L308)

<a id="rule-44af57d7f1f34"></a> `test_inv_remap_state_dict`。测试把 `'model_name'` 轮换为 `['bigcode/starcoderbase-1b', 'WizardLM/WizardCoder-1B-V1.0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bigcode.py#L188)

<a id="rule-f717bc175aac0"></a> `test_inv_remap_state_dict_hf_llama`。测试把 `'model_name'` 轮换为 `['meta-llama/Llama-2-7b-hf', 'PY007/TinyLlama-1.1B-step-50K-105b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L65)

<a id="rule-4dcb5582fd471"></a> `test_ipc_distributed`。断言要求 `result.returncode` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_create_ipc_buffer.py#L82)

<a id="rule-9f974412c93d9"></a> `test_ipc_distributed`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_create_ipc_buffer.py#L68)

<a id="rule-37c0798c1d1a2"></a> `test_jax_softmax`。测试把 `'dtype_name'` 轮换为 `['bfloat16', 'float16', 'float32']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax_jax.py#L58)

<a id="rule-2bb114b040716"></a> `test_jax_softmax`。测试把 `'use_jit'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax_jax.py#L59)

<a id="rule-1b6c864c55b9d"></a> `test_jit_cache_compile_only_returns_noop`。断言要求 `calls` 等于 `['k1', ('launched', 'k1')]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L276)

<a id="rule-89b4bc548926e"></a> `test_jit_cache_compile_only_returns_noop`。断言要求 `calls` 等于 `['k2']`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L284)

<a id="rule-2f5a8a9fa56b2"></a> `test_jit_cache_compile_only_returns_noop`。断言要求 `noop` 对象是 `_noop_kernel`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L283)

<a id="rule-a91912eae7ce6"></a> `test_jit_cache_lock_serializes_redundant_compiles`。断言要求 `len(markers)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L495)

<a id="rule-922589d1ecc70"></a> `test_jit_cache_lock_serializes_redundant_compiles`。断言要求 `rc` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L488)

<a id="rule-a199f1dccba1a"></a> `test_jit_module_sees_live_flags`。断言要求 `jit_module._state` 对象是 `quack.cache`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L113)

<a id="rule-6893904cb0ff6"></a> `test_kda_decode_dense`。测试把 `'H,HV'` 轮换为 `[(8, 16), (16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L227)

<a id="rule-ea550dcf2d557"></a> `test_kda_decode_dense`。测试把 `'N'` 轮换为 `[1, 4, 16, 32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L226)

<a id="rule-465d841f4b3df"></a> `test_kda_decode_large_v`。测试把 `'N'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L306)

<a id="rule-674d90d3e66ac"></a> `test_kda_decode_varlen`。测试把 `'H,HV'` 轮换为 `[(8, 16), (16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L267)

<a id="rule-9f59697dad813"></a> `test_kda_decode_varlen`。测试把 `'N'` 轮换为 `[4, 16, 32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L266)

<a id="rule-159564c28a73a"></a> `test_kv_scale_forwarding_effect`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill.py#L7)

<a id="rule-0d20ef2c260c6"></a> `test_kv_scale_forwarding_math_property`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill.py#L58)

<a id="rule-3008606a66845"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L112)

<a id="rule-d8dd3b5e12fc0"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'kv_layout'` 轮换为 `['nhd', 'hnd']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L114)

<a id="rule-2d95c8a15d52f"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_batch'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L109)

<a id="rule-c1bd4050c4b41"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L111)

<a id="rule-eccd07c6749a5"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_seq'` 轮换为 `[1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L110)

<a id="rule-3a8b3a6bd0ec9"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'skip_ratio'` 轮换为 `[0.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L113)

<a id="rule-851e387985b84"></a> `test_layernorm`。测试把 `'batch_size'` 轮换为 `[1, 2, 3, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L334)

<a id="rule-a59a0e833a330"></a> `test_layernorm`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L336)

<a id="rule-0b3103eb537b2"></a> `test_layernorm`。测试把 `'hidden_size'` 轮换为 `[128, 129, 1024, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L335)

<a id="rule-7e73675b8cb22"></a> `test_layernorm_contiguous_overflow`。断言要求 `x.is_contiguous()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L667)

<a id="rule-b90ee0b652e60"></a> `test_layernorm_forward`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_layernorm.py#L18)

<a id="rule-4193246e0e5c4"></a> `test_layernorm_forward`。测试把 `'M'` 轮换为 `[1, 37, 199]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_layernorm.py#L11)

<a id="rule-9634eeadc7f66"></a> `test_layernorm_forward`。测试把 `'N'` 轮换为 `[256, 512, 760, 1024, 1128, 2048, 4096, 8192, 16384, 32768, 65536, 131072, 262144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_layernorm.py#L12)

<a id="rule-25225d01534ef"></a> `test_layernorm_forward`。测试把 `'eps'` 轮换为 `[1e-05, 1e-06]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_layernorm.py#L9)

<a id="rule-5ad23eebb0a49"></a> `test_layernorm_forward`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_layernorm.py#L10)

<a id="rule-6d0c600eb0f28"></a> `test_layernorm_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=8, hidden_size=256), dict(batch_size=3, hidden_size=320)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_layernorm_reference_correctness.py#L12)

<a id="rule-9bf71bbabb81f"></a> `test_linear`。测试把 `'has_bias'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L43)

<a id="rule-90c96bb3b914f"></a> `test_linear`。测试把 `'in_features'` 轮换为 `[736, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L45)

<a id="rule-06f72827ee368"></a> `test_linear`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L42)

<a id="rule-33856762f8cf7"></a> `test_linear`。测试把 `'out_features'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L44)

<a id="rule-3debbc560cf07"></a> `test_linear_act`。测试把 `'activation'` 轮换为 `['relu', 'relu_sq', 'gelu_tanh_approx']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L161)

<a id="rule-22f9f7d0fc54b"></a> `test_linear_act`。测试把 `'has_bias'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L163)

<a id="rule-5fd67dfe21392"></a> `test_linear_act`。测试把 `'in_features'` 轮换为 `[736, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L165)

<a id="rule-1003bba699f56"></a> `test_linear_act`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L162)

<a id="rule-867cf5871dd39"></a> `test_linear_act`。测试把 `'out_features'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L164)

<a id="rule-6ea1e39471c8b"></a> `test_linear_act`。测试把 `'store_preact'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L160)

<a id="rule-06be8be823000"></a> `test_linear_act_func_empty`。测试把 `'with_backward'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1203)

<a id="rule-17ea6144599ef"></a> `test_linear_act_func_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1202)

<a id="rule-170b6ccd48aab"></a> `test_linear_act_partial_grad`。测试把 `'activation'` 轮换为 `['gelu_tanh_approx', 'swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L594)

<a id="rule-f41945d259427"></a> `test_linear_act_partial_grad`。测试把 `'freeze'` 轮换为 `['x', 'weight']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L595)

<a id="rule-66566af5f2428"></a> `test_linear_act_partial_grad`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L596)

<a id="rule-17c5c867a2beb"></a> `test_linear_func_empty`。测试把 `'with_backward'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1085)

<a id="rule-2c6aa6ee37780"></a> `test_linear_func_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1084)

<a id="rule-25b88ca73f952"></a> `test_linear_gated_func_empty`。测试把 `'with_backward'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1223)

<a id="rule-6184dca759e85"></a> `test_linear_gated_func_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1222)

<a id="rule-14cb4fa6062b4"></a> `test_llama4_routing`。测试把 `'activation_type'` 轮换为 `[pytest.param(ActivationType.Swiglu, id='Swiglu')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L493)

<a id="rule-7a608c7f5b5bf"></a> `test_llama4_routing`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L450)

<a id="rule-0c09a1a667371"></a> `test_llama4_routing`。测试把 `'intermediate_size'` 轮换为 `[1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L451)

<a id="rule-af7b7946b849b"></a> `test_llama4_routing`。测试把 `'moe_impl'` 轮换为 `[pytest.param(FP8PerTensorMoe(), id='FP8_Tensor'), pytest.param(FP4Moe(quant_mode=QuantMode.FP4_NVFP4_NVFP4), id='FP4_MoE')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L452)

<a id="rule-a1455cb7cb950"></a> `test_llama4_routing`。测试把 `'num_tokens'` 轮换为 `[8, 768, 3072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L449)

<a id="rule-caa8a9d63537b"></a> `test_llama4_routing`。测试把 `'routing_logits_dtype'` 轮换为 `[pytest.param(torch.bfloat16, id='BF16_logits')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L499)

<a id="rule-2cbd18f8f1c0b"></a> `test_llama_generation`。测试把 `'checkpoint_format'` 轮换为 `['meta', 'hf']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L288)

<a id="rule-0e9b34c9f1eda"></a> `test_llama_generation`。测试把 `'model_name'` 轮换为 `['7B']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L287)

<a id="rule-5f206902b746d"></a> `test_llama_parallel`。测试把 `'model_name'` 轮换为 `['13B', 'meta-llama/Llama-2-13b-hf', 'codellama/CodeLlama-34b-hf']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L183)

<a id="rule-c0956ab596a7f"></a> `test_llama_parallel`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L182)

<a id="rule-baee6e4d97350"></a> `test_llama_parallel_generation`。测试把 `'model_name'` 轮换为 `['13B', 'meta-llama/Llama-2-13b-hf', 'codellama/CodeLlama-34b-hf']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L399)

<a id="rule-67893c5909425"></a> `test_llama_parallel_generation`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L398)

<a id="rule-598755c6cfdc7"></a> `test_llama_parallel_uneven_num_heads`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L536)

<a id="rule-19db7cdf3be58"></a> `test_llama_state_dict`。测试把 `'model_name'` 轮换为 `['7B']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_llama.py#L49)

<a id="rule-4dae31e75601b"></a> `test_lower_bound_basic`。测试把 `'dtype'` 轮换为 `DTYPE_LIST`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_binary_search.py#L42)

<a id="rule-3d08a11821d48"></a> `test_lower_bound_basic`。测试把 `'num_items,num_values'` 轮换为 `[(0, 0), (0, 128), (128, 0), (512, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_binary_search.py#L43)

<a id="rule-866ea280a3154"></a> `test_lut_bf16`。测试把 `'num_tokens,hidden_size'` 轮换为 `ALL_LUT_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L150)

<a id="rule-a222fbc6e7f9b"></a> `test_lut_fp8`。测试把 `'num_tokens,hidden_size'` 轮换为 `ALL_LUT_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L185)

<a id="rule-c29974ec2d00f"></a> `test_lut_nvfp4`。测试把 `'num_tokens,hidden_size'` 轮换为 `ALL_LUT_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L227)

<a id="rule-c71d239aa85dc"></a> `test_masked_act_mul_and_blockwise_quant`。测试把 `'num_expert'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L118)

<a id="rule-f97269c0ddb55"></a> `test_masked_act_mul_and_blockwise_quant`。测试把 `'num_intermediate_size'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L120)

<a id="rule-640bdc9f97cf5"></a> `test_masked_act_mul_and_blockwise_quant`。测试把 `'num_max_tokens_per_expert'` 轮换为 `[336]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L119)

<a id="rule-d3d16071624e9"></a> `test_masked_act_mul_and_quant`。测试把 `'num_expert'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L62)

<a id="rule-cf4793145aa1b"></a> `test_masked_act_mul_and_quant`。测试把 `'num_intermediate_size'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L64)

<a id="rule-a809719c124cf"></a> `test_masked_act_mul_and_quant`。测试把 `'num_max_tokens_per_expert'` 轮换为 `[336]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L63)

<a id="rule-d2eefcbf84766"></a> `test_matches_numpy_strides_for_c_contiguous_arrays`。测试把 `'shape, dtype'` 轮换为 `[((2, 3), np.int32), ((4, 5, 6), np.float64), ((10,), np.uint8), ((1,), np.float16)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_iterators.py#L182)

<a id="rule-470366f89549d"></a> `test_merge_sort_keys`。测试把 `'dtype,num_items,op'` 轮换为 `merge_sort_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_merge_sort.py#L76)

<a id="rule-9aedc313e28d1"></a> `test_merge_sort_keys_copy`。测试把 `'dtype,num_items,op'` 轮换为 `merge_sort_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_merge_sort.py#L111)

<a id="rule-a1a0c3bfb9965"></a> `test_merge_sort_keys_copy_iterator_input`。测试把 `'dtype,num_items,op'` 轮换为 `merge_sort_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_merge_sort.py#L223)

<a id="rule-79d13617fb4b9"></a> `test_merge_sort_pairs`。测试把 `'dtype,num_items,op'` 轮换为 `merge_sort_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_merge_sort.py#L90)

<a id="rule-d4af1781df57a"></a> `test_merge_sort_pairs_copy`。测试把 `'dtype,num_items,op'` 轮换为 `merge_sort_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_merge_sort.py#L127)

<a id="rule-b5584c510cb25"></a> `test_merge_sort_pairs_copy_iterator_input`。测试把 `'dtype,num_items,op'` 轮换为 `merge_sort_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_merge_sort.py#L241)

<a id="rule-ab1ce1d0f11b2"></a> `test_merge_state_in_place_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(seq_len=128, num_heads=32, head_dim=128), dict(seq_len=17, num_heads=8, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_merge_state_in_place_reference_correctness.py#L12)

<a id="rule-c6edc3063f2bb"></a> `test_merge_state_in_place_with_mask`。测试把 `'num_tries'` 轮换为 `[50]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L234)

<a id="rule-4982d3409face"></a> `test_merge_state_in_place_with_mask`。测试把 `'seed'` 轮换为 `[0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L233)

<a id="rule-3ee37a83d6ed3"></a> `test_merge_state_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(seq_len=16, num_heads=4, head_dim=64), dict(seq_len=7, num_heads=2, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_merge_state_reference_correctness.py#L12)

<a id="rule-f5512a70765c4"></a> `test_merge_states_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(seq_len=16, num_states=3, num_heads=4, head_dim=64), dict(seq_len=7, num_states=2, num_heads=2, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_merge_states_reference_correctness.py#L12)

<a id="rule-12ecf1d36b2d0"></a> `test_merge_tensor_helper`。断言要求 `_merge_tensor(1.0, 'T')` 等于 `'T'`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L573)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
