# PORTABLE · 输入与测试条件（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c085c1c366f23"></a> `TensorSpec.tmem_layout`。断言要求 `cta_group` 属于 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L203)

<a id="rule-5de5ae875bdee"></a> `TensorSpec.tmem_layout`。断言要求 `self.rank` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L202)

<a id="rule-921673d83be41"></a> `TensorSpec.tmem_layout`。断言要求 以下条件不成立（`self.in_rmem`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L201)

<a id="rule-b7f1702a55dd8"></a> `TensorSpec.tmem_layout`。分支 `cta_group == 2`。断言要求 `rows` 属于 `(64, 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L206)

<a id="rule-1f08f6f98aaf5"></a> `TensorSpec.with_tmem`。断言要求 （`m64_partition` 等于 `'lower'`） 或 （（`cta_group` 等于 `1`） 且 （`rows` 等于 `64`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L237)

<a id="rule-b351960d123c9"></a> `TensorSpec.with_tmem`。分支 `hasattr(storage_or_tensor, 'iterator')`。断言要求 `m64_partition` 等于 `'lower'`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L232)

<a id="rule-9a35d007f7cc9"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_2d`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 32, 7, 13, 128, 512, 1000, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L176)

<a id="rule-6a9321ebded0b"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_2d`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L182)

<a id="rule-e37b1a2276ea9"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_2d`。测试把 `'eps'` 轮换为 `[1e-05, 1e-06]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L183)

<a id="rule-47e571acb5b2c"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_2d`。测试把 `'hidden_size'` 轮换为 `[64, 128, 256, 512, 1024, 1536, 2048, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L179)

<a id="rule-51946fea55499"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_3d`。测试把 `'batch_size'` 轮换为 `[1, 4, 3, 7, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L234)

<a id="rule-6a7806e42a97d"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_3d`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L237)

<a id="rule-8065d18c11311"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_3d`。测试把 `'hidden_size'` 轮换为 `[128, 256, 1536, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L236)

<a id="rule-e3639affce353"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_3d`。测试把 `'seq_len'` 轮换为 `[16, 64, 128, 37]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L235)

<a id="rule-e0b2b84a01a5c"></a> `TestAddRMSNormFP4QuantCuteDSL.test_large_batch`。测试把 `'batch_size,hidden_size'` 轮换为 `[(512, 4096), (1024, 4096)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L293)

<a id="rule-8c54e1629e471"></a> `TestAddRMSNormFP4QuantCuteDSL.test_large_batch`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L300)

<a id="rule-b8be54c2dabf3"></a> `TestAddRMSNormFP4QuantMXFP4.test_mxfp4_basic`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 7, 128, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L349)

<a id="rule-928f0ffc824d3"></a> `TestAddRMSNormFP4QuantMXFP4.test_mxfp4_basic`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L351)

<a id="rule-bf08dfc61525d"></a> `TestAddRMSNormFP4QuantMXFP4.test_mxfp4_basic`。测试把 `'hidden_size'` 轮换为 `[128, 256, 512, 1536, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L350)

<a id="rule-1545120ab3573"></a> `TestAllValidTactics.test_all_tactics_accuracy`。断言要求 `len(valid_tactics)` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2066)

<a id="rule-1a6f73efaa9f4"></a> `TestAllValidTactics.test_all_tactics_accuracy`。断言要求 `num_failed` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2105)

<a id="rule-80772e3024003"></a> `TestAllValidTactics.test_all_tactics_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2087)

<a id="rule-3d8e58735a299"></a> `TestAllValidTactics.test_all_tactics_accuracy`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2089)

<a id="rule-441dfbfda8e51"></a> `TestAllValidTactics.test_all_tactics_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2088)

<a id="rule-bbc0e16883e51"></a> `TestAllValidTactics.test_all_tactics_accuracy`。测试把 `'num_tokens,hidden_size,intermediate_size,num_experts,top_k'` 轮换为 `[(128, 256, 512, 256, 2), (256, 1024, 2048, 256, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1999)

<a id="rule-f901b5e739b63"></a> `TestApiConsistency.test_functional_vs_wrapper_output`。断言要求 `max_diff` 小于 `0.001`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1603)

<a id="rule-0919460aa924d"></a> `TestApiConsistency.test_functional_vs_wrapper_output`。断言要求 `result_functional.shape` 等于 `result_wrapper.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1594)

<a id="rule-d22a3f0765808"></a> `TestApiConsistency.test_functional_vs_wrapper_output`。断言要求 以下条件不成立（`torch.isnan(result_functional).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1595)

<a id="rule-7a615f0d50c72"></a> `TestApiConsistency.test_functional_vs_wrapper_output`。断言要求 以下条件不成立（`torch.isnan(result_wrapper).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1596)

<a id="rule-6fb70163d41ff"></a> `TestAutoAllocation.test_auto_allocation_2d_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1078)

<a id="rule-4d95d92f17b28"></a> `TestAutoAllocation.test_auto_allocation_2d_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1102)

<a id="rule-31c74cd16c081"></a> `TestAutoAllocation.test_auto_allocation_2d_nvfp4`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1080)

<a id="rule-f4d74157fbf62"></a> `TestAutoAllocation.test_auto_allocation_2d_nvfp4`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1104)

<a id="rule-8aec6f6444071"></a> `TestAutoAllocation.test_auto_allocation_2d_nvfp4`。测试把 `'hidden_size'` 轮换为 `[256, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1079)

<a id="rule-2fe3ebcc1aea1"></a> `TestAutoAllocation.test_auto_allocation_2d_nvfp4`。测试把 `'hidden_size'` 轮换为 `[256, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1103)

<a id="rule-480de1b2ad590"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1119)

<a id="rule-2cd6291cf302a"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1144)

<a id="rule-8f1de819f09c3"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1122)

<a id="rule-f4b01e8574daa"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1147)

<a id="rule-2c7ba27d5ac8f"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。测试把 `'hidden_size'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1121)

<a id="rule-38ac5a599d37d"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。测试把 `'hidden_size'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1146)

<a id="rule-32d79f091b6d2"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。测试把 `'seq_len'` 轮换为 `[16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1120)

<a id="rule-7f9b5a2a6ae94"></a> `TestAutoAllocation.test_auto_allocation_3d_nvfp4`。测试把 `'seq_len'` 轮换为 `[16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1145)

<a id="rule-1b5565f913769"></a> `TestAutoAllocation.test_auto_allocation_matches_preallocated`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1269)

<a id="rule-3b137c4f29bfa"></a> `TestAutoAllocation.test_auto_allocation_matches_preallocated`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1297)

<a id="rule-79a5f5d5b4b43"></a> `TestAutoAllocation.test_auto_allocation_matches_preallocated`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1270)

<a id="rule-484f84b78ff67"></a> `TestAutoAllocation.test_auto_allocation_matches_preallocated`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1298)

<a id="rule-079511b2f3729"></a> `TestAutoAllocation.test_auto_allocation_mxfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1161)

<a id="rule-b9ab436858841"></a> `TestAutoAllocation.test_auto_allocation_mxfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1187)

<a id="rule-6e784407b15e5"></a> `TestAutoAllocation.test_auto_allocation_mxfp4`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1163)

<a id="rule-6319b2eb5ec0c"></a> `TestAutoAllocation.test_auto_allocation_mxfp4`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1189)

<a id="rule-571ef3f1c5b3b"></a> `TestAutoAllocation.test_auto_allocation_mxfp4`。测试把 `'hidden_size'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1162)

<a id="rule-ab6b02394d5cd"></a> `TestAutoAllocation.test_auto_allocation_mxfp4`。测试把 `'hidden_size'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1188)

<a id="rule-0a28878e06208"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1202)

<a id="rule-30036e8b71aa6"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1226)

<a id="rule-9402ddaed6c7b"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1204)

<a id="rule-0f6a92a27f344"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1228)

<a id="rule-7c73f6de45e32"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1203)

<a id="rule-93ef7155098f7"></a> `TestAutoAllocation.test_auto_allocation_swizzled`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1227)

<a id="rule-9b602769645cf"></a> `TestAutotunerBucketConfig.test_gen_tuning_buckets_covers_trtllm_power_of_2_points`。断言要求 以下条件不成立（`missing`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L985)

<a id="rule-c1f72be5d33c4"></a> `TestAutotunerBucketConfig.test_gen_tuning_buckets_covers_trtllm_power_of_2_points`。测试把 `'max_n'` 轮换为 `[256, 4096, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L968)

<a id="rule-125edbf496c31"></a> `TestAutotunerBucketConfig.test_gen_tuning_buckets_is_callable_not_static_tuple`。断言要求 `callable(bucket_spec.gen_tuning_buckets)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L865)

<a id="rule-e719d3cc12b25"></a> `TestAutotunerBucketConfig.test_gen_tuning_buckets_responds_to_input_dim`。断言要求 `max(large)` 至少为 `32768`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L890)

<a id="rule-4a9bb8fef7e1d"></a> `TestAutotunerBucketConfig.test_gen_tuning_buckets_responds_to_input_dim`。断言要求 `max(medium)` 大于 `max(small)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L894)

<a id="rule-2cbab9f8116b5"></a> `TestAutotunerBucketConfig.test_gen_tuning_buckets_responds_to_input_dim`。断言要求 `max(medium)` 至少为 `16384`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L886)

<a id="rule-75ee52aa368f5"></a> `TestAutotunerBucketConfig.test_gen_tuning_buckets_responds_to_input_dim`。断言要求 `max(small)` 至少为 `8192`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L883)

<a id="rule-6e181c7e982bb"></a> `TestAutotunerBucketConfig.test_map_to_tuning_buckets_is_monotonic`。断言要求 `prev_y` 不超过 `curr_y`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L961)

<a id="rule-71b1b0d3ff3d4"></a> `TestAutotunerBucketConfig.test_map_to_tuning_buckets_matches_trtllm_at_small_powers_of_2`。断言要求 `result` 等于 `x` 等于 `last_positive_power_of_2(x)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L925)

<a id="rule-bce7dafd9b0ad"></a> `TestAutotunerBucketConfig.test_map_to_tuning_buckets_matches_trtllm_at_small_powers_of_2`。测试把 `'x'` 轮换为 `[1, 2, 4, 8, 16, 32, 64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L913)

<a id="rule-922c0345e0f38"></a> `TestAutotunerBucketConfig.test_map_to_tuning_buckets_responds_to_large_input`。断言要求 `result` 至少为 `x`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L908)

<a id="rule-bcebacb490af8"></a> `TestAutotunerBucketConfig.test_map_to_tuning_buckets_responds_to_large_input`。测试把 `'x'` 轮换为 `[16384, 32768, 65536]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L900)

<a id="rule-618ad3b77c473"></a> `TestCLC2CTA.test_2cta_adversarial_combos`。测试把 `'batch,heads,sq,sk'` 轮换为 `[(1, 1, 512, 128), (1, 1, 512, 512), (3, 5, 768, 1024), (7, 3, 512, 127), (9, 7, 1024, 257), (13, 1, 512, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L196)

<a id="rule-2c5804c90f29a"></a> `TestCLC2CTA.test_2cta_qk_mismatch`。测试把 `'sq,sk'` 轮换为 `[(512, 512), (512, 127), (512, 129), (512, 2048), (1024, 64), (768, 1024), (512, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L184)

<a id="rule-6b864b4ad34df"></a> `TestCLCCausal.test_causal_gqa`。测试把 `'batch,q_heads,kv_heads,sq'` 轮换为 `[(3, 6, 2, 513), (7, 8, 1, 259), (5, 12, 4, 1023), (2, 8, 2, 2049), (11, 4, 1, 191)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L529)

<a id="rule-21488d474069d"></a> `TestCLCCausal.test_causal_nonaligned`。测试把 `'batch,heads,sq,sk'` 轮换为 `[(3, 7, 191, 191), (7, 5, 193, 193), (5, 3, 383, 383), (11, 1, 129, 509), (2, 13, 1, 131), (9, 3, 67, 251)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L518)

<a id="rule-94d438515ad7e"></a> `TestCLCCausal.test_causal_qk_mismatch`。测试把 `'batch,heads,sq,sk'` 轮换为 `[(3, 7, 127, 513), (5, 3, 259, 1023), (7, 5, 63, 2049), (11, 1, 1, 511), (2, 9, 1, 1025), (9, 3, 33, 4097)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L507)

<a id="rule-3f858c4722d5e"></a> `TestCLCCausal.test_causal_square`。测试把 `'batch,heads,sq,sk'` 轮换为 `[(3, 5, 259, 259), (7, 3, 513, 513), (1, 7, 1023, 1023), (5, 11, 2049, 2049), (2, 3, 4097, 4097)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L497)

<a id="rule-d3f2f941b578d"></a> `TestCLCFallback.test_local_window_with_clc`。测试把 `'sq,sk,wl,wr'` 轮换为 `[(512, 512, 128, 128), (256, 1024, 64, 64), (512, 512, 255, 0), (128, 2048, 32, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L290)

<a id="rule-b5850d237b436"></a> `TestCLCFallback.test_varlen_mha_uses_static`。断言要求 `_captured_schedulers`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L283)

<a id="rule-46b09ffd9e7e9"></a> `TestCLCFallback.test_varlen_mha_uses_static`。断言要求 `sched_cls` 对象是 `SingleTileVarlenScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L285)

<a id="rule-2dfdc0858f02e"></a> `TestCLCFallback.test_varlen_mha_uses_static`。断言要求 `sched_mode` 等于 `SchedulingMode.STATIC`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L288)

<a id="rule-67bb455c3ad35"></a> `TestCLCGQA.test_gqa_ratios`。测试把 `'q_heads,kv_heads'` 轮换为 `[(4, 1), (4, 2), (8, 1), (8, 2), (8, 4), (6, 2), (6, 3), (12, 4)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L231)

<a id="rule-b9f68e16a75d9"></a> `TestCLCHeadDim.test_head_dims_adversarial`。测试把 `'d,dv,sq,sk'` 轮换为 `[(64, 64, 128, 512), (64, 64, 1, 256), (96, 96, 255, 127), (128, 64, 192, 384), (128, 64, 1, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L243)

<a id="rule-a32138a300528"></a> `TestCLCHeadDim.test_overlap_sO_sQ_fallback`。断言要求 `_captured_schedulers`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L258)

<a id="rule-20a569208b013"></a> `TestCLCHeadDim.test_overlap_sO_sQ_fallback`。断言要求 `sched_cls` 对象是 `SingleTileScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L260)

<a id="rule-3d5f34ba655bf"></a> `TestCLCHeadDim.test_overlap_sO_sQ_fallback`。断言要求 `sched_mode` 等于 `SchedulingMode.STATIC`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L261)

<a id="rule-832345a9c6e6d"></a> `TestCLCLargeScale.test_work_stealing_pressure`。断言要求 `total_tiles` 大于 `SM_COUNT`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L565)

<a id="rule-a77447a4dca48"></a> `TestCLCLargeScale.test_work_stealing_pressure`。测试把 `'batch,heads,sq,sk'` 轮换为 `[(24, 8, 768, 2048), (16, 8, 1536, 4096), (12, 8, 2305, 4096)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L558)

<a id="rule-029e7d44169da"></a> `TestCLCMinimal.test_minimal`。测试把 `'sq,sk'` 轮换为 `[(1, 1), (1, 2), (2, 1), (1, 128), (128, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L487)

<a id="rule-17c65cc241d89"></a> `TestCLCMismatchedSeqlens.test_qk_mismatch`。测试把 `'sq,sk'` 轮换为 `[(128, 512), (128, 1024), (128, 2048), (256, 64), (256, 128), (512, 127), (512, 129), (64, 4096), (1, 128), (1, 512), (1, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L118)

<a id="rule-0707f83d766cb"></a> `TestCLCMismatchedSeqlens.test_qk_mismatch_nonaligned_k`。测试把 `'sq,sk'` 轮换为 `[(128, 513), (256, 1023), (64, 257), (192, 383), (1, 255)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L134)

<a id="rule-8b65e3570a61e"></a> `TestCLCMismatchedSeqlens.test_tiny_q_long_k`。测试把 `'sq,sk'` 轮换为 `[(1, 128), (1, 256), (1, 1024), (2, 128), (3, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L144)

<a id="rule-2a3e9b5736a02"></a> `TestCLCNonAlignedShapes.test_nonaligned_k`。测试把 `'sk'` 轮换为 `[1, 7, 31, 33, 63, 65, 127, 129, 255, 257, 511, 513]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L160)

<a id="rule-c5fad98b33894"></a> `TestCLCNonAlignedShapes.test_nonaligned_q`。测试把 `'sq'` 轮换为 `[1, 3, 7, 15, 31, 33, 63, 65, 127, 129, 191, 193, 255, 257]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L156)

<a id="rule-5651d1e7e6600"></a> `TestCLCPrimes.test_all_prime`。测试把 `'batch,heads,sq,sk'` 轮换为 `[(1, 1, 127, 131), (3, 5, 131, 127), (7, 3, 257, 251), (11, 7, 67, 509), (13, 1, 191, 193), (5, 11, 61, 67), (2, 3, 509, 127)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L166)

<a id="rule-e753ad89e8189"></a> `TestCLCRepeatability.test_repeat_2cta`。测试把 `'trial'` 轮换为 `range(5)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L585)

<a id="rule-7b1c7d042cacb"></a> `TestCLCRepeatability.test_repeat_gqa_mismatch`。测试把 `'trial'` 轮换为 `range(5)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L590)

<a id="rule-81ad5be600d49"></a> `TestCLCRepeatability.test_repeat_mismatch`。测试把 `'trial'` 轮换为 `range(5)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L580)

<a id="rule-ad7c441e97c9d"></a> `TestCLCVarlen.test_varlen_basic`。测试把 `'seqlens'` 轮换为 `[[64, 128, 32, 32], [256, 64, 128, 256], [1, 512, 1, 1], [128, 128, 128, 128], [512, 256, 128, 64], [1, 1, 1, 1], [255, 129, 63, 193]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L398)

<a id="rule-0bf2609dbcb28"></a> `TestCLCVarlen.test_varlen_causal`。测试把 `'seqlens'` 轮换为 `[[64, 128, 32, 32], [256, 64, 128, 256], [512, 256, 128, 64], [255, 129, 63, 193]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L410)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
