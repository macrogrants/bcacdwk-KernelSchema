# PORTABLE · 输入与测试条件（60）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-05cf34edc0bd6"></a> `test_attn_parallel`。测试把 `'seq_len'` 轮换为 `[6 * 8 * 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L136)

<a id="rule-ab2d02d1016f2"></a> `test_attn_parallel`。测试把 `'tensor_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L140)

<a id="rule-1469fb4a2734a"></a> `test_attn_parallel`。测试把 `'ulysses_size,ring_size'` 轮换为 `[(4, 1), (1, 4), (2, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L138)

<a id="rule-dbaa0138c5709"></a> `test_autocast`。测试把 `'fn_name'` 轮换为 `['linear_func', 'linear_act_func', 'linear_gated_func', 'mlp_func']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L626)

<a id="rule-21cedb2eb8f8d"></a> `test_autocast`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L625)

<a id="rule-699f83d2065da"></a> `test_autotune_cache_coherence`。测试把 `'base'` 轮换为 `_CACHE_BASES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe_fuzz.py#L712)

<a id="rule-1515a98e804dd"></a> `test_autotune_config_supports_multi_kwarg_hash_and_equality`。断言要求 `config_a` 不等于 `config_c`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L20)

<a id="rule-e615c3dcbb214"></a> `test_autotune_config_supports_multi_kwarg_hash_and_equality`。断言要求 `config_a` 等于 `config_b`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L18)

<a id="rule-fc44f05e8dede"></a> `test_autotune_config_supports_multi_kwarg_hash_and_equality`。断言要求 `hash(config_a)` 等于 `hash(config_b)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L19)

<a id="rule-ec5f1daf16844"></a> `test_autotune_config_supports_multi_kwarg_hash_and_equality`。断言要求 `len({config_a, config_b, config_c})` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L24)

<a id="rule-179709c5e998d"></a> `test_autotune_config_supports_multi_kwarg_hash_and_equality`。断言要求 `timings[config_b]` 等于 `1.25`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_autotuner.py#L23)

<a id="rule-3ff888f9b02ad"></a> `test_autotuner_gemm`。测试把 `'m,n,k'` 轮换为 `[(128, 64, 256), (2048, 256, 512), (48, 80, 64), (200, 2048, 200)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_bmm_fp8.py#L26)

<a id="rule-c5d5f361f56ec"></a> `test_autotuner_gemm`。测试把 `'pre_tune,tune_mode,expected_cache_hit'` 轮换为 `[(False, False, False), (False, True, True), (True, False, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_bmm_fp8.py#L17)

<a id="rule-b4e85f3a9f4fc"></a> `test_autotuner_gemm_cross_bucket_m`。测试把 `'backend'` 轮换为 `['cudnn', 'cublas']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_bmm_fp8.py#L130)

<a id="rule-a64ce5633acbe"></a> `test_backend_alpha_none_equals_alpha_one`。测试把 `'auto_tuning'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L226)

<a id="rule-ea564e803a5cf"></a> `test_backend_alpha_none_equals_alpha_one`。测试把 `'backend'` 轮换为 `ALL_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L225)

<a id="rule-a972614557afb"></a> `test_backend_default_parameter`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_decorators.py#L469)

<a id="rule-c8081f53727e1"></a> `test_backend_matches_handwritten_dequant_matmul`。测试把 `'auto_tuning'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L197)

<a id="rule-eae151ab53569"></a> `test_backend_matches_handwritten_dequant_matmul`。测试把 `'backend'` 轮换为 `ALL_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L196)

<a id="rule-6011eeb492177"></a> `test_backend_matches_handwritten_dequant_matmul`。测试把 `'m,n,k'` 轮换为 `PROBLEM_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L198)

<a id="rule-7637a242e8aa8"></a> `test_backend_out_dtype_override`。测试把 `'backend'` 轮换为 `ALL_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L249)

<a id="rule-e7fe3391972d5"></a> `test_backend_preallocated_out`。测试把 `'backend'` 轮换为 `ALL_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L273)

<a id="rule-49b6b0065af7f"></a> `test_backend_requirement_empty_backends_with_common_check_cc`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_decorators.py#L169)

<a id="rule-5b3c60940ee47"></a> `test_backend_requirement_wrapped_function`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_decorators.py#L261)

<a id="rule-df1702ec9c2d0"></a> `test_backend_shape_mismatch_raises`。测试把 `'backend'` 轮换为 `ALL_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L297)

<a id="rule-7526acf30a26a"></a> `test_baichuan_generation`。测试把 `'model_name'` 轮换为 `['baichuan-inc/Baichuan-7B', 'baichuan-inc/Baichuan-13B-Base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L230)

<a id="rule-6191dfb1d7c8b"></a> `test_baichuan_optimized`。测试把 `'model_name'` 轮换为 `['baichuan-inc/Baichuan-7B', 'baichuan-inc/Baichuan-13B-Base', 'baichuan-inc/Baichuan2-7B-Base', 'baichuan-inc/Baichuan2-13B-Base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L51)

<a id="rule-5038ece72fce6"></a> `test_baichuan_parallel_forward`。测试把 `'model_name'` 轮换为 `['baichuan-inc/Baichuan-7B', 'baichuan-inc/Baichuan-13B-Base', 'baichuan-inc/Baichuan2-7B-Base', 'baichuan-inc/Baichuan2-13B-Base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L135)

<a id="rule-c344d0bd41717"></a> `test_baichuan_parallel_forward`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L134)

<a id="rule-e6cb6382f2276"></a> `test_baichuan_parallel_generation`。测试把 `'model_name'` 轮换为 `['baichuan-inc/Baichuan-7B']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L344)

<a id="rule-8b889024d93f1"></a> `test_baichuan_parallel_generation`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L343)

<a id="rule-98cc8bfc84a0f"></a> `test_baichuan_state_dict`。测试把 `'model_name'` 轮换为 `['baichuan-inc/Baichuan-7B', 'baichuan-inc/Baichuan-13B-Base', 'baichuan-inc/Baichuan2-7B-Base', 'baichuan-inc/Baichuan2-13B-Base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_baichuan.py#L27)

<a id="rule-2dc1ec3d189a9"></a> `test_basic_execution`。断言要求 `O.abs().max()` 小于 `100`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_lightning_attn.py#L234)

<a id="rule-77464bf36d0c1"></a> `test_basic_execution`。断言要求 以下条件不成立（`torch.isinf(O).any()`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_lightning_attn.py#L233)

<a id="rule-86178095a547f"></a> `test_basic_execution`。断言要求 以下条件不成立（`torch.isnan(O).any()`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_lightning_attn.py#L232)

<a id="rule-fec67bf54af87"></a> `test_batch_attention_correctness`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L257)

<a id="rule-457c9aadf4a1d"></a> `test_batch_attention_correctness`。测试把 `'gqa_group_size'` 轮换为 `[1, 4, 7, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L254)

<a id="rule-99d523c16f968"></a> `test_batch_attention_correctness`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L255)

<a id="rule-2241cbca6f171"></a> `test_batch_attention_correctness`。测试把 `'layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L258)

<a id="rule-792c232afdf38"></a> `test_batch_attention_correctness`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 50.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L260)

<a id="rule-7d9e120308588"></a> `test_batch_attention_correctness`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L253)

<a id="rule-a43846c2bc622"></a> `test_batch_attention_correctness`。测试把 `'page_block_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L252)

<a id="rule-b8f2a7b840e55"></a> `test_batch_attention_correctness`。测试把 `'seq_len_pairs'` 轮换为 `_build_seq_len_configs()`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L251)

<a id="rule-833615e1a975e"></a> `test_batch_attention_correctness`。测试把 `'test_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L259)

<a id="rule-b0ea0b6cc064e"></a> `test_batch_attention_correctness`。测试把 `'v_scale'` 轮换为 `[2.0, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L256)

<a id="rule-3572b261d5558"></a> `test_batch_attention_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L297)

<a id="rule-e0dc4db980a5b"></a> `test_batch_attention_nvfp4`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L304)

<a id="rule-3db9741a0b396"></a> `test_batch_attention_nvfp4`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L303)

<a id="rule-112ddf65b985f"></a> `test_batch_attention_nvfp4`。测试把 `'kv_len'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L298)

<a id="rule-5e1f7e84f0f9b"></a> `test_batch_attention_nvfp4`。测试把 `'num_kv_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L301)

<a id="rule-8bd6b2f832825"></a> `test_batch_attention_nvfp4`。测试把 `'num_qo_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L302)

<a id="rule-d478c6ada36f2"></a> `test_batch_attention_nvfp4`。测试把 `'page_size'` 轮换为 `[16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L300)

<a id="rule-8f3f1cb0801ff"></a> `test_batch_attention_nvfp4`。测试把 `'q_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L305)

<a id="rule-1784fb846d79e"></a> `test_batch_attention_nvfp4`。测试把 `'qo_len'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_attention.py#L299)

<a id="rule-635d9cc186b57"></a> `test_batch_attention_with_shared_prefix_paged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L61)

<a id="rule-67c7e724e2dcd"></a> `test_batch_attention_with_shared_prefix_paged_kv_cache`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L65)

<a id="rule-b14c4b2271b47"></a> `test_batch_attention_with_shared_prefix_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L66)

<a id="rule-31876b95c1f81"></a> `test_batch_attention_with_shared_prefix_paged_kv_cache`。测试把 `'num_heads'` 轮换为 `[8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L64)

<a id="rule-ec55c11c0ad3b"></a> `test_batch_attention_with_shared_prefix_paged_kv_cache`。测试把 `'page_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L67)

<a id="rule-526744aa7e751"></a> `test_batch_attention_with_shared_prefix_paged_kv_cache`。测试把 `'shared_kv_len'` 轮换为 `[128, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L63)

<a id="rule-853b4622c0a04"></a> `test_batch_attention_with_shared_prefix_paged_kv_cache`。测试把 `'stage'` 轮换为 `['decode', 'append']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L60)

<a id="rule-823c46c0722c9"></a> `test_batch_attention_with_shared_prefix_paged_kv_cache`。测试把 `'unique_kv_len'` 轮换为 `[37, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_shared_prefix_kernels.py#L62)

<a id="rule-aa78c8e0d2702"></a> `test_batch_decode_flash_sigmoid`。测试把 `'use_tensor_cores'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L231)

<a id="rule-d62033e8151ad"></a> `test_batch_decode_jit_wellknown_alibi_buffer`。断言要求 `o.shape` 等于 `(batch_size, num_qo_heads, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L838)

<a id="rule-d675ebd32f0c5"></a> `test_batch_decode_jit_wellknown_alibi_buffer`。测试把 `'use_tensor_cores'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L746)

<a id="rule-7124157c0dbff"></a> `test_batch_decode_sliding_window`。测试把 `'backend'` 轮换为 `['fa2', 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L100)

<a id="rule-4f839849b8648"></a> `test_batch_decode_sliding_window`。测试把 `'batch_size'` 轮换为 `[1, 3, 13, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L93)

<a id="rule-c2e54c104781a"></a> `test_batch_decode_sliding_window`。测试把 `'head_dim'` 轮换为 `[64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L98)

<a id="rule-6e1ec1fb9ef62"></a> `test_batch_decode_sliding_window`。测试把 `'kv_len'` 轮换为 `[1, 3, 99, 199, 1999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L94)

<a id="rule-ad4be477052c6"></a> `test_batch_decode_sliding_window`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L96)

<a id="rule-f1e01d4ab63e3"></a> `test_batch_decode_sliding_window`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L97)

<a id="rule-8fa8cf5d8be3f"></a> `test_batch_decode_sliding_window`。测试把 `'page_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L99)

<a id="rule-87506c0e98333"></a> `test_batch_decode_sliding_window`。测试把 `'window_left'` 轮换为 `[33, 533]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L95)

<a id="rule-3f4159f9a47ae"></a> `test_batch_decode_tensor_cores`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L101)

<a id="rule-7ffdc5dcd7443"></a> `test_batch_decode_tensor_cores`。测试把 `'batch_size'` 轮换为 `[5, 12]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L56)

<a id="rule-1d95d3958b1c8"></a> `test_batch_decode_tensor_cores`。测试把 `'disable_split_kv'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L60)

<a id="rule-ce21965718f25"></a> `test_batch_decode_tensor_cores`。测试把 `'fixed_split_size'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L59)

<a id="rule-e56dc11b1778f"></a> `test_batch_decode_tensor_cores`。测试把 `'group_size'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L63)

<a id="rule-8597ab4302620"></a> `test_batch_decode_tensor_cores`。测试把 `'group_size'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L105)

<a id="rule-1be8cbf6fc8bd"></a> `test_batch_decode_tensor_cores`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L64)

<a id="rule-3eff51a82eb61"></a> `test_batch_decode_tensor_cores`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L106)

<a id="rule-8315e5a962601"></a> `test_batch_decode_tensor_cores`。测试把 `'invariant_bs'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L57)

<a id="rule-bf9119bfe405c"></a> `test_batch_decode_tensor_cores`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L65)

<a id="rule-7357bc16a8f97"></a> `test_batch_decode_tensor_cores`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L107)

<a id="rule-b1531052abf6c"></a> `test_batch_decode_tensor_cores`。测试把 `'kv_len'` 轮换为 `[4096, 8192, 5000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L58)

<a id="rule-00da340b3d4e9"></a> `test_batch_decode_tensor_cores`。测试把 `'kv_len'` 轮换为 `[54, 97, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L102)

<a id="rule-165c404b1ab39"></a> `test_batch_decode_tensor_cores`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L62)

<a id="rule-f8c15970bbf49"></a> `test_batch_decode_tensor_cores`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L104)

<a id="rule-017916f8e9f29"></a> `test_batch_decode_tensor_cores`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L61)

<a id="rule-1aa85d582164d"></a> `test_batch_decode_tensor_cores`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L103)

<a id="rule-255207fad8306"></a> `test_batch_decode_tensor_cores`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L66)

<a id="rule-bde92e7ab54de"></a> `test_batch_decode_tensor_cores`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L108)

<a id="rule-524218a6271f9"></a> `test_batch_decode_tensor_cores_cuda_graph`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L196)

<a id="rule-bc3d6eb4413fa"></a> `test_batch_decode_tensor_cores_cuda_graph`。测试把 `'group_size'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L200)

<a id="rule-423f258601dda"></a> `test_batch_decode_tensor_cores_cuda_graph`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L201)

<a id="rule-2a11eed6cdba4"></a> `test_batch_decode_tensor_cores_cuda_graph`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L202)

<a id="rule-cf5ccb6e39c0a"></a> `test_batch_decode_tensor_cores_cuda_graph`。测试把 `'kv_len'` 轮换为 `[54, 97, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L197)

<a id="rule-0542e96d18597"></a> `test_batch_decode_tensor_cores_cuda_graph`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L199)

<a id="rule-28033e7b00838"></a> `test_batch_decode_tensor_cores_cuda_graph`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L198)

<a id="rule-582a49eea6411"></a> `test_batch_decode_tensor_cores_cuda_graph`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L203)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
