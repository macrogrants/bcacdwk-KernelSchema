# PORTABLE · 输入与测试条件（68）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2c669f9706ba5"></a> `test_cudnn_prefill`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L14)

<a id="rule-2005413842440"></a> `test_cudnn_prefill`。测试把 `'num_qo_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L15)

<a id="rule-172f89a314415"></a> `test_cudnn_prefill`。测试把 `'page_size'` 轮换为 `[8, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L13)

<a id="rule-c4a650ebe081e"></a> `test_cudnn_prefill`。测试把 `'return_lse'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L17)

<a id="rule-dad30d8418f79"></a> `test_cudnn_prefill`。测试把 `'s_kv'` 轮换为 `[8, 32, 1066]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L12)

<a id="rule-75c80d500bb33"></a> `test_cudnn_prefill`。测试把 `'s_qo'` 轮换为 `[8, 17, 700]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L11)

<a id="rule-df85e99855058"></a> `test_cudnn_prefill_deepseek`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill_deepseek.py#L7)

<a id="rule-4c536c0a0817a"></a> `test_cudnn_prefill_deepseek`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill_deepseek.py#L12)

<a id="rule-4f22df87cbeeb"></a> `test_cudnn_prefill_deepseek`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill_deepseek.py#L10)

<a id="rule-7eae355236a77"></a> `test_cudnn_prefill_deepseek`。测试把 `'num_qo_heads'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill_deepseek.py#L11)

<a id="rule-511cdd14815b8"></a> `test_cudnn_prefill_deepseek`。测试把 `'s_kv'` 轮换为 `[32, 87, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill_deepseek.py#L9)

<a id="rule-e4be296a5b56a"></a> `test_cudnn_prefill_deepseek`。测试把 `'s_qo'` 轮换为 `[32, 64, 87, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill_deepseek.py#L8)

<a id="rule-1f224a459a221"></a> `test_cudnn_prefill_fp8`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L187)

<a id="rule-ae015f43fc362"></a> `test_cudnn_prefill_fp8`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L193)

<a id="rule-ca76e03b2c107"></a> `test_cudnn_prefill_fp8`。测试把 `'is_cuda_graph_compatible'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L195)

<a id="rule-f096529a91153"></a> `test_cudnn_prefill_fp8`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L191)

<a id="rule-47d999e3f4113"></a> `test_cudnn_prefill_fp8`。测试把 `'num_qo_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L192)

<a id="rule-e53c697da6896"></a> `test_cudnn_prefill_fp8`。测试把 `'page_size'` 轮换为 `[8, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L190)

<a id="rule-66ea646a43f5b"></a> `test_cudnn_prefill_fp8`。测试把 `'return_lse'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L194)

<a id="rule-b747788a19b08"></a> `test_cudnn_prefill_fp8`。测试把 `'s_kv'` 轮换为 `[8, 32, 1066]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L189)

<a id="rule-fed76e12b00a9"></a> `test_cudnn_prefill_fp8`。测试把 `'s_qo'` 轮换为 `[8, 17, 700]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L188)

<a id="rule-9cd859bebdd1c"></a> `test_cute_dsl_compilation_cache_dtype_specific`。断言要求 `cache_info_after_bf16.misses` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L994)

<a id="rule-8092d4afc091d"></a> `test_cute_dsl_compilation_cache_dtype_specific`。断言要求 `cache_info_after_fp16.misses` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L988)

<a id="rule-f9103a7a2ce03"></a> `test_cute_dsl_compilation_cache_dtype_specific`。断言要求 `cache_info_after_fp16_again.hits` 至少为 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L1005)

<a id="rule-7ab416ec53c94"></a> `test_cute_dsl_compilation_cache_dtype_specific`。断言要求 `cache_info_after_fp16_again.misses` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L1002)

<a id="rule-d588717456cca"></a> `test_cute_dsl_compilation_cache_dtype_specific`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L954)

<a id="rule-b227072df1953"></a> `test_cute_dsl_compilation_cache_k_specific`。断言要求 `cache_info_after_k1024.misses` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L860)

<a id="rule-7d60b9c213f64"></a> `test_cute_dsl_compilation_cache_k_specific`。断言要求 `cache_info_after_k1024_again.hits` 至少为 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L877)

<a id="rule-d3dd5f51bf43b"></a> `test_cute_dsl_compilation_cache_k_specific`。断言要求 `cache_info_after_k1024_again.misses` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L874)

<a id="rule-882a44fd6345a"></a> `test_cute_dsl_compilation_cache_k_specific`。断言要求 `cache_info_after_k2048.misses` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L866)

<a id="rule-905653bb42e8b"></a> `test_cute_dsl_compilation_cache_k_specific`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L825)

<a id="rule-9d7c5ea7c07df"></a> `test_cute_dsl_compilation_cache_m_agnostic`。断言要求 `cache_info_after_m1.hits` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L797)

<a id="rule-ea8d9b50e172d"></a> `test_cute_dsl_compilation_cache_m_agnostic`。断言要求 `cache_info_after_m1.misses` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L796)

<a id="rule-e6cd82c4e834e"></a> `test_cute_dsl_compilation_cache_m_agnostic`。断言要求 `cache_info_after_m1024.hits` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L817)

<a id="rule-67f142784d523"></a> `test_cute_dsl_compilation_cache_m_agnostic`。断言要求 `cache_info_after_m1024.misses` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L814)

<a id="rule-814a8db45e8b4"></a> `test_cute_dsl_compilation_cache_m_agnostic`。断言要求 `cache_info_after_m16.hits` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L806)

<a id="rule-3e4c64062a613"></a> `test_cute_dsl_compilation_cache_m_agnostic`。断言要求 `cache_info_after_m16.misses` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L803)

<a id="rule-85c43477178fe"></a> `test_cute_dsl_compilation_cache_m_agnostic`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L760)

<a id="rule-a79cb4fe3064b"></a> `test_cute_dsl_vs_reference`。断言要求 `assert_close(f'CuTe_vs_ref B={B} T={T} H={H}', o_ref, o_cute, atol=0.02)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L350)

<a id="rule-6a942899de6c9"></a> `test_cute_dsl_vs_reference`。测试把 `'B,T,H,K,V'` 轮换为 `[(1, 64, 1, 128, 128), (2, 128, 2, 128, 128), (2, 256, 4, 128, 128), (4, 1024, 4, 128, 128), (1, 192, 2, 128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L322)

<a id="rule-46b4403195b13"></a> `test_cute_varlen_vs_non_varlen`。测试把 `'seq_lens,H'` 轮换为 `[([64], 4), ([128, 64], 4), ([256, 128, 64], 4), ([100, 200], 4), ([64, 64, 64, 64], 4), ([512, 256], 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L461)

<a id="rule-e9fe032652760"></a> `test_cutlass_mla`。断言要求 `page_num_per_batch % (128 // page_size)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L681)

<a id="rule-d01a643bab1aa"></a> `test_cutlass_mla`。测试把 `'batch_size'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L642)

<a id="rule-a529e7c2b7e2a"></a> `test_cutlass_mla`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.half]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L645)

<a id="rule-696d099433f79"></a> `test_cutlass_mla`。测试把 `'max_seq_len'` 轮换为 `[128, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L643)

<a id="rule-8132639a5ba03"></a> `test_cutlass_mla`。测试把 `'page_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L644)

<a id="rule-d28aa70318140"></a> `test_cutlass_mla_fp8_output`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cutlass_mla_fp8_output.py#L60)

<a id="rule-8879275297fab"></a> `test_cutlass_mla_fp8_output`。测试把 `'fp8_dtype'` 轮换为 `[torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cutlass_mla_fp8_output.py#L63)

<a id="rule-51879ed13b4c2"></a> `test_cutlass_mla_fp8_output`。测试把 `'max_seq_len'` 轮换为 `[128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cutlass_mla_fp8_output.py#L61)

<a id="rule-fc87c5e6b4bf3"></a> `test_cutlass_mla_fp8_output`。测试把 `'page_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cutlass_mla_fp8_output.py#L62)

<a id="rule-95b9b21b85631"></a> `test_cutlass_mla_fp8_output_validation_invalid_scale`。测试把 `'o_scale'` 轮换为 `[0.0, -1.0, float('nan'), float('inf')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cutlass_mla_fp8_output.py#L168)

<a id="rule-bd5aa1ca89e54"></a> `test_dact_linear_partial_grad`。测试把 `'activation'` 轮换为 `['gelu_tanh_approx', 'swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L549)

<a id="rule-b3a5d26664b6c"></a> `test_dact_linear_partial_grad`。测试把 `'freeze'` 轮换为 `['x', 'weight']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L550)

<a id="rule-cef30425f6139"></a> `test_dact_linear_partial_grad`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L551)

<a id="rule-7b99f13ab1704"></a> `test_decode_bf16_pool_strided`。测试把 `'B,batch_label'` 轮换为 `[(1, 'mtp_ilp4'), (4, 'mtp_ilp4'), (16, 'wide_vec'), (32, 'wide_vec')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_bf16_padded_pool.py#L48)

<a id="rule-672de2d5918df"></a> `test_decode_bf16_pool_strided`。测试把 `'pool_layout'` 轮换为 `['tight', 'padded']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_bf16_padded_pool.py#L57)

<a id="rule-772b6278a2645"></a> `test_decode_kernel_basic_nontranspose`。测试把 `'alpha'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L427)

<a id="rule-18d103c5ed772"></a> `test_decode_kernel_basic_nontranspose`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8, 16, 32, 64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L434)

<a id="rule-189c3d15831cc"></a> `test_decode_kernel_basic_nontranspose`。测试把 `'beta'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L426)

<a id="rule-017ea501521b7"></a> `test_decode_kernel_basic_nontranspose`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L435)

<a id="rule-17b974074791f"></a> `test_decode_kernel_basic_nontranspose`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L429)

<a id="rule-77eb6a95732a5"></a> `test_decode_kernel_basic_nontranspose`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L430)

<a id="rule-b77728d336aa9"></a> `test_decode_kernel_basic_nontranspose`。测试把 `'scale'` 轮换为 `[1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L428)

<a id="rule-780b03a3a678b"></a> `test_decode_kernel_basic_pretranspose`。测试把 `'alpha'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L262)

<a id="rule-1cf7f8115ef6b"></a> `test_decode_kernel_basic_pretranspose`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8, 16, 32, 64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L269)

<a id="rule-de880ccf4b5fb"></a> `test_decode_kernel_basic_pretranspose`。测试把 `'beta'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L261)

<a id="rule-647f7b7fae702"></a> `test_decode_kernel_basic_pretranspose`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L270)

<a id="rule-1f16a51df4be9"></a> `test_decode_kernel_basic_pretranspose`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L264)

<a id="rule-ed78ee79089ab"></a> `test_decode_kernel_basic_pretranspose`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L265)

<a id="rule-261140248f8cf"></a> `test_decode_kernel_basic_pretranspose`。测试把 `'scale'` 轮换为 `[1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L263)

<a id="rule-781bbf910387e"></a> `test_decode_kernel_bf16_padding_indices`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1016)

<a id="rule-7f3f395bd7443"></a> `test_decode_kernel_bf16_padding_indices`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1014)

<a id="rule-329e57181d5a5"></a> `test_decode_kernel_bf16_padding_indices`。测试把 `'num_q_heads, num_v_heads'` 轮换为 `[(16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1015)

<a id="rule-f23e37b1a0f7d"></a> `test_decode_kernel_bf16_padding_indices`。测试把 `'scale'` 轮换为 `[1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1013)

<a id="rule-d03f6f01b3d47"></a> `test_decode_kernel_pretranspose_pool`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L578)

<a id="rule-dbae5b87f74a7"></a> `test_decode_kernel_pretranspose_pool`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L579)

<a id="rule-8f353856b829f"></a> `test_decode_kernel_pretranspose_pool`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L576)

<a id="rule-2844fb968fbac"></a> `test_decode_kernel_pretranspose_pool`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L577)

<a id="rule-a69aafda59ce3"></a> `test_decode_kernel_pretranspose_pool`。测试把 `'scale'` 轮换为 `[1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L575)

<a id="rule-0b4b1acdb7a07"></a> `test_decode_kernel_pretranspose_pool`。测试把 `'state_dtype'` 轮换为 `['bfloat16', 'float32']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L574)

<a id="rule-3aff58c6252e8"></a> `test_decode_kernel_pretranspose_pool_all_padding`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L861)

<a id="rule-16efd1131cdd3"></a> `test_decode_kernel_pretranspose_pool_all_padding`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L862)

<a id="rule-905cf7a2d8f16"></a> `test_decode_kernel_pretranspose_pool_all_padding`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L859)

<a id="rule-9574b952809d4"></a> `test_decode_kernel_pretranspose_pool_all_padding`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L860)

<a id="rule-1c1d62d6fe2ce"></a> `test_decode_kernel_pretranspose_pool_all_padding`。测试把 `'scale'` 轮换为 `[1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L858)

<a id="rule-5a38cc9d25fa8"></a> `test_decode_kernel_pretranspose_pool_negative_indices`。测试把 `'batch_size'` 轮换为 `[1, 4, 8, 32, 127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L834)

<a id="rule-cc3f8f8641367"></a> `test_decode_kernel_pretranspose_pool_negative_indices`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L835)

<a id="rule-7a0481788b199"></a> `test_decode_kernel_pretranspose_pool_negative_indices`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L832)

<a id="rule-001967173a650"></a> `test_decode_kernel_pretranspose_pool_negative_indices`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L833)

<a id="rule-5dc7c7cfdc8e8"></a> `test_decode_kernel_pretranspose_pool_negative_indices`。测试把 `'scale'` 轮换为 `[1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L831)

<a id="rule-157835e1a545c"></a> `test_decode_nontranspose_packed_qkv`。测试把 `'batch_size'` 轮换为 `[2, 8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L4081)

<a id="rule-76ca288950cf3"></a> `test_decode_pretranspose_packed_qkv`。测试把 `'batch_size'` 轮换为 `[2, 8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L4054)

<a id="rule-4822d28a06200"></a> `test_decode_pretranspose_packed_qkv`。测试把 `'state_dtype'` 轮换为 `['bfloat16', 'float32']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L4053)

<a id="rule-7d064e5bfe882"></a> `test_decode_pretranspose_pool_int64_offset`。断言要求 `pool_under_test.shape` 等于 `(pool_size, HV, V, K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L231)

<a id="rule-161a86584aff3"></a> `test_decode_pretranspose_pool_int64_offset`。断言要求 `pool_under_test.stride()` 等于 `(_PADDED_SLOT_STRIDE, V * K, K, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L232)

<a id="rule-e943e268e88e6"></a> `test_decode_pretranspose_pool_int64_offset`。测试把 `'explicit_pool_idx'` 轮换为 `[_OVERFLOW_POOL_IDX, 8191]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L169)

<a id="rule-90d3ad6efd4b5"></a> `test_decode_pretranspose_pool_int64_offset_bf16`。断言要求 `pool_storage.is_contiguous()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L370)

<a id="rule-49dfee1000fec"></a> `test_decode_pretranspose_pool_int64_offset_bf16`。断言要求 `pool_storage.stride()` 等于 `(_BF16_TIGHT_SLOT_STRIDE, V * K, K, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L371)

<a id="rule-34fb24cee31a2"></a> `test_decode_pretranspose_pool_int64_offset_bf16`。测试把 `'explicit_pool_idx'` 轮换为 `[_BF16_OVERFLOW_POOL_IDX, _BF16_OVERFLOW_POOL_IDX + 100]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L329)

<a id="rule-3380efc181a90"></a> `test_decode_pretranspose_pool_noncontiguous_state`。断言要求 以下条件不成立（`pool_source.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L65)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
