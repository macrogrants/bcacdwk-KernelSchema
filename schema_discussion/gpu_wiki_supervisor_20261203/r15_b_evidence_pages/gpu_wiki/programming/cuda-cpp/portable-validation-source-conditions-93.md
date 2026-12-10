# PORTABLE · 输入与测试条件（93）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-68329c08c58bd"></a> `test_static_special_value_roundtrip`。分支 `math.isnan(expected_im)`。断言要求 `math.isnan(decoded.imag)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L614)

<a id="rule-8c20603bff264"></a> `test_static_special_value_roundtrip`。分支 `math.isnan(expected_re)`。断言要求 `math.isnan(decoded.real)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L610)

<a id="rule-085b51f9b6f20"></a> `test_static_special_value_roundtrip`。分支 `非（math.isnan(expected_im)）`。断言要求 `decoded.imag` 等于 `expected_im`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L616)

<a id="rule-6bbd9500afec2"></a> `test_static_special_value_roundtrip`。分支 `非（math.isnan(expected_re)）`。断言要求 `decoded.real` 等于 `expected_re`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L612)

<a id="rule-4966b4acb48f5"></a> `test_stem_oam_gemm`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L180)

<a id="rule-df65b9f8f285f"></a> `test_stem_oam_gemm`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L182)

<a id="rule-605d45d701003"></a> `test_stem_oam_gemm`。测试把 `'seq_len'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L181)

<a id="rule-a475584e13560"></a> `test_stem_oam_prep_paged_kv`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L104)

<a id="rule-39ce677128234"></a> `test_stem_oam_prep_paged_kv`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L106)

<a id="rule-6ddca6744b91a"></a> `test_stem_oam_prep_paged_kv`。测试把 `'seq_len'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L105)

<a id="rule-2dde9110b3d04"></a> `test_stem_oam_prep_varlen_q`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L147)

<a id="rule-30045ee42a4de"></a> `test_stem_oam_prep_varlen_q`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L149)

<a id="rule-1bfcfca551072"></a> `test_stem_oam_prep_varlen_q`。测试把 `'seq_len'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L148)

<a id="rule-79da645d1ec7f"></a> `test_stem_paged_kv_e2e`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L289)

<a id="rule-263e88ed33aff"></a> `test_stem_paged_kv_e2e`。测试把 `'num_head_q,num_head_kv'` 轮换为 `[(4, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L291)

<a id="rule-4a05597e51399"></a> `test_stem_paged_kv_e2e`。测试把 `'seq_len'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L290)

<a id="rule-0259f239f73b7"></a> `test_stem_tpd`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L234)

<a id="rule-879b9574dafee"></a> `test_stem_tpd`。测试把 `'num_head_q'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L236)

<a id="rule-7bc29330dda32"></a> `test_stem_tpd`。测试把 `'seq_len'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L235)

<a id="rule-f5720ea8d936d"></a> `test_stochastic_rounding`。断言要求 `mismatches` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L590)

<a id="rule-ccb1fef364a9e"></a> `test_stochastic_rounding`。测试把 `'seed'` 轮换为 `[0, 42, 99999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L556)

<a id="rule-abbea9a9c0de5"></a> `test_stochastic_rounding_e4m3`。断言要求 `mismatches` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L734)

<a id="rule-6690e60146fdf"></a> `test_stochastic_rounding_e4m3`。测试把 `'seed'` 轮换为 `[0, 42, 99999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L697)

<a id="rule-d05ddeb969bdd"></a> `test_stochastic_rounding_e4m3_sw`。断言要求 `mismatches` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L824)

<a id="rule-72800b3b3882b"></a> `test_stochastic_rounding_e4m3_sw`。测试把 `'seed'` 轮换为 `[0, 42, 99999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L781)

<a id="rule-fd0f57de77fe3"></a> `test_stochastic_rounding_single_vs_pair`。断言要求 `mismatches` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L690)

<a id="rule-60b43b940942b"></a> `test_stochastic_rounding_single_vs_pair`。测试把 `'seed'` 轮换为 `[0, 42, 99999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L640)

<a id="rule-64adb8257dcaf"></a> `test_stochastic_rounding_sw`。断言要求 `mismatches` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L633)

<a id="rule-8462a89b0fdb8"></a> `test_stochastic_rounding_sw`。测试把 `'seed'` 轮换为 `[0, 42, 99999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L597)

<a id="rule-5ad0fd4ea261c"></a> `test_strict_error_is_a_runtime_error`。断言要求 `issubclass(CompileOnlyStrictError, RuntimeError)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L295)

<a id="rule-89a05f305dcda"></a> `test_striped_to_blocked`。测试把 `'T'` 轮换为 `[types.int32, types.float64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L36)

<a id="rule-19b79a7166886"></a> `test_striped_to_blocked`。测试把 `'items_per_thread'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L38)

<a id="rule-ee3b3523f4b35"></a> `test_striped_to_blocked`。测试把 `'separate_input_output_arrays'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L40)

<a id="rule-c0de6c06a82b9"></a> `test_striped_to_blocked`。测试把 `'threads_per_block'` 轮换为 `[32, (4, 16), (4, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L37)

<a id="rule-2ef340990cc9a"></a> `test_striped_to_blocked`。测试把 `'warp_time_slicing'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L39)

<a id="rule-a36580eb0cf64"></a> `test_striped_to_blocked_user_defined_type`。测试把 `'items_per_thread'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L167)

<a id="rule-9b565034be5bd"></a> `test_striped_to_blocked_user_defined_type`。测试把 `'threads_per_block'` 轮换为 `[32, (4, 16), (4, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L166)

<a id="rule-a4fbcabb858ef"></a> `test_striped_to_blocked_user_defined_type`。测试把 `'warp_time_slicing'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L168)

<a id="rule-54bda33fa9e70"></a> `test_suitable_auto_backends`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_decorators.py#L336)

<a id="rule-f9a0242c1061d"></a> `test_symmetric_gemm`。测试把 `'K'` 轮换为 `[128, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L10)

<a id="rule-8dc1e2060915a"></a> `test_symmetric_gemm`。测试把 `'L'` 轮换为 `[1, 3, 10]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L8)

<a id="rule-40c9e61fd1e19"></a> `test_symmetric_gemm`。测试把 `'M'` 轮换为 `[128, 512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L9)

<a id="rule-29207d4cd64a4"></a> `test_symmetric_gemm`。测试把 `'alpha'` 轮换为 `[1.0, 2.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L12)

<a id="rule-21075b2799d88"></a> `test_symmetric_gemm`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L7)

<a id="rule-4f1c1bf2c161f"></a> `test_symmetric_gemm`。测试把 `'scalar_kind'` 轮换为 `['float', 'tensor']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L15)

<a id="rule-d0942c54c9ac6"></a> `test_symmetric_gemm`。测试把 `('has_C', 'beta')` 轮换为 `[(False, 1.0), (True, 1.0), (True, 0.5)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_symmetric.py#L11)

<a id="rule-f450a293d02be"></a> `test_sync_mode_agent`。测试把 `'enable_listen'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/python/test_nixl_api.py#L105)

<a id="rule-9111a42a18769"></a> `test_sync_mode_agent`。测试把 `'sync_mode'` 轮换为 `[None] + list(nixl_thread_sync_t)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/python/test_nixl_api.py#L104)

<a id="rule-e5b9e9beaf7fc"></a> `test_template_axes_covered`。测试把 `'func,template,label'` 轮换为 `_ALL_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace_template_consistency.py#L357)

<a id="rule-9c3023ae1c4b0"></a> `test_template_signature_consistency`。测试把 `'func,template,label'` 轮换为 `_ALL_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace_template_consistency.py#L351)

<a id="rule-14695b1a598d1"></a> `test_tensor_parallel`。测试把 `'model_name'` 轮换为 `['gpt2']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_generation_parallel.py#L20)

<a id="rule-f85e38f7db7e0"></a> `test_tensor_parallel`。测试把 `'rotary'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_generation_parallel.py#L18)

<a id="rule-7044dae2b92b7"></a> `test_tensor_parallel`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_generation_parallel.py#L17)

<a id="rule-c1fb2ae2faf53"></a> `test_tensor_validation_min_p`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L837)

<a id="rule-ac74f346bfb33"></a> `test_tensor_validation_min_p`。测试把 `'p'` 轮换为 `[0.05, 0.1, 0.2, 0.7, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L839)

<a id="rule-95e7a9c569e2a"></a> `test_tensor_validation_min_p`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L838)

<a id="rule-d0d12789f3049"></a> `test_tgv_gemm_sm100`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_tgv_gemm.py#L15)

<a id="rule-403e95e85850f"></a> `test_tgv_gemm_sm100`。测试把 `'k'` 轮换为 `[1024, 2048, 3072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_tgv_gemm.py#L14)

<a id="rule-be3dc6a0f94d5"></a> `test_tgv_gemm_sm100`。测试把 `'m'` 轮换为 `[1, 8, 16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_tgv_gemm.py#L12)

<a id="rule-526061ec3c6c0"></a> `test_tgv_gemm_sm100`。测试把 `'n'` 轮换为 `[1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_tgv_gemm.py#L13)

<a id="rule-e57b169644359"></a> `test_three_way_cross_validation`。测试把 `'seq_lens,H'` 轮换为 `[([64, 128], 4), ([100, 200, 64], 4), ([256, 512, 128], 32), ([64, 64, 64, 64, 64], 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L685)

<a id="rule-55644deb5beba"></a> `test_three_way_partition_basic`。测试把 `'dtype,num_items'` 轮换为 `three_way_partition_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_three_way_partition.py#L68)

<a id="rule-caf7fbe0a99da"></a> `test_tier_1024_experts_routing`。测试把 `'activation_type'` 轮换为 `[ActivationType.Swiglu]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1064)

<a id="rule-1201bc0970f9b"></a> `test_tier_1024_experts_routing`。测试把 `'hidden_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1019)

<a id="rule-3838a79198410"></a> `test_tier_1024_experts_routing`。测试把 `'intermediate_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1020)

<a id="rule-341c45f9766a1"></a> `test_tier_1024_experts_routing`。测试把 `'moe_impl'` 轮换为 `[pytest.param(FP8BlockScaleMoe(fp8_quantization_type=QuantMode.FP8_BLOCK_SCALE_DEEPSEEK), id='FP8_Block_DeepSeek')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1021)

<a id="rule-d2254f165b2ea"></a> `test_tier_1024_experts_routing`。测试把 `'num_tokens'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1018)

<a id="rule-3c6585fc75a51"></a> `test_tinygemm_bf16`。断言要求 `cos_sim` 大于 `0.99`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L36)

<a id="rule-9d05585626653"></a> `test_tinygemm_bf16`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L14)

<a id="rule-81989b5a03644"></a> `test_tinygemm_bf16`。测试把 `'input_features'` 轮换为 `[360, 720, 1440, 2880]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L16)

<a id="rule-645b748838fcd"></a> `test_tinygemm_bf16`。测试把 `'output_features'` 轮换为 `[32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L15)

<a id="rule-fa275dbfac480"></a> `test_tinygemm_bf16_no_bias`。断言要求 `cos_sim` 大于 `0.99`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L61)

<a id="rule-266bab60a1225"></a> `test_tinygemm_bf16_no_bias`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L40)

<a id="rule-cbf3132b43fa6"></a> `test_tinygemm_bf16_pdl_back_to_back`。断言要求 `cos_sim` 大于 `0.99`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L114)

<a id="rule-5a7a543a30632"></a> `test_tinygemm_bf16_pdl_back_to_back`。测试把 `'batch_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L66)

<a id="rule-cf8417a49d7e9"></a> `test_tinygemm_bf16_pdl_back_to_back`。测试把 `'num_launches'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_tinygemm2.py#L65)

<a id="rule-8e6be1b52540c"></a> `test_top_k`。测试把 `'batch_size'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L103)

<a id="rule-2c80daba1a7db"></a> `test_top_k`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L106)

<a id="rule-6f2d4b0c0f826"></a> `test_top_k`。测试把 `'k'` 轮换为 `[256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L105)

<a id="rule-d61797fe8dfc0"></a> `test_top_k`。测试把 `'tie_break'` 轮换为 `[flashinfer.TopKTieBreak.NONE, flashinfer.TopKTieBreak.SMALL, flashinfer.TopKTieBreak.LARGE]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L107)

<a id="rule-a3f914d0aad5f"></a> `test_top_k`。测试把 `'vocab_size'` 轮换为 `[32000, 65536, 128512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L104)

<a id="rule-c61517f88f019"></a> `test_top_k_algorithms`。测试把 `'algo'` 轮换为 `['auto', 'multi_cta', 'filtered']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1304)

<a id="rule-ccdc5ef93cb06"></a> `test_top_k_algorithms`。测试把 `'batch_size'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1305)

<a id="rule-a8e1a84a63e64"></a> `test_top_k_algorithms`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1308)

<a id="rule-671d64a5ce08b"></a> `test_top_k_algorithms`。测试把 `'k'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1307)

<a id="rule-e2a993434c5ab"></a> `test_top_k_algorithms`。测试把 `'vocab_size'` 轮换为 `[4096, 32000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1306)

<a id="rule-20d2e456f530a"></a> `test_top_k_deterministic_repeatability_tie_cases_by_algo`。测试把 `'algo'` 轮换为 `['auto', 'filtered', 'multi_cta']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2314)

<a id="rule-409fd60f5c806"></a> `test_top_k_deterministic_repeatability_tie_cases_by_algo`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2316)

<a id="rule-63617d12fb3e4"></a> `test_top_k_deterministic_repeatability_tie_cases_by_algo`。测试把 `'pattern'` 轮换为 `['tie_heavy', 'pivot_tie']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2315)

<a id="rule-043e2bdb63a8a"></a> `test_top_k_deterministic_sorted_large_k_matches_torch_by_algo`。测试把 `('algo', 'vocab_size', 'k')` 轮换为 `[('auto', 131072, 4096), ('multi_cta', 131072, 4096), ('filtered', 131072, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2153)

<a id="rule-cb834f60d4ac6"></a> `test_top_k_deterministic_sorted_matches_stable_sort`。测试把 `('algo', 'batch_size', 'vocab_size', 'k')` 轮换为 `[('auto', 4, 16384, 256), ('multi_cta', 4, 4096, 256), ('multi_cta', 1, 131072, 1024), ('filtered', 4, 16384, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1949)

<a id="rule-d06c172b670c8"></a> `test_top_k_deterministic_sorted_repeatable_valid_selection_under_ties`。测试把 `('algo', 'vocab_size')` 轮换为 `[('auto', 16384), ('multi_cta', 4096), ('multi_cta', 131072), ('filtered', 16384)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1985)

<a id="rule-70fb0c8aaa9f2"></a> `test_top_k_deterministic_sorted_repeatable_valid_selection_under_ties`。测试把 `('pattern', 'k')` 轮换为 `[('all_equal', 8), ('pivot_tie', 6)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1996)

<a id="rule-01b2da3ac5180"></a> `test_top_k_deterministic_trivial_k_equals_length_by_algo`。测试把 `'algo'` 轮换为 `['auto', 'multi_cta']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2190)

<a id="rule-8a5a42fb093b8"></a> `test_top_k_large_batch`。测试把 `'batch_size'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L232)

<a id="rule-ce717d5577bac"></a> `test_top_k_large_batch`。测试把 `'det'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L235)

<a id="rule-9205f672f59ab"></a> `test_top_k_large_batch`。测试把 `'k'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L234)

<a id="rule-3f58da577ae7a"></a> `test_top_k_large_batch`。测试把 `'tie_break'` 轮换为 `[flashinfer.TopKTieBreak.NONE, flashinfer.TopKTieBreak.SMALL, flashinfer.TopKTieBreak.LARGE]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L236)

<a id="rule-014497bfb1a20"></a> `test_top_k_large_batch`。测试把 `'vocab_size'` 轮换为 `[65536, 128512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L233)

<a id="rule-3bacf8dc039bf"></a> `test_top_k_large_k`。测试把 `'k'` 轮换为 `[256, 1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L349)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
