# PORTABLE · 输入与测试条件（77）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e54ce6ad26f3e"></a> `test_fused_add_rmsnorm`。测试把 `'hidden_size'` 轮换为 `[111, 500, 1024, 3072, 3584, 4096, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L191)

<a id="rule-5a9b6cae11f34"></a> `test_fused_add_rmsnorm_contiguous_overflow`。断言要求 （`x.is_contiguous()`） 且 （`r.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L579)

<a id="rule-284639893c6ec"></a> `test_fused_add_rmsnorm_int64_stride`。断言要求 以下条件不成立（`x.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L439)

<a id="rule-51046a962cefd"></a> `test_fused_add_rmsnorm_quant`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L224)

<a id="rule-e1205983a1b54"></a> `test_fused_add_rmsnorm_quant`。测试把 `'contiguous'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L229)

<a id="rule-3965b83c9651d"></a> `test_fused_add_rmsnorm_quant`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L226)

<a id="rule-9bad1db3a5faf"></a> `test_fused_add_rmsnorm_quant`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L228)

<a id="rule-578982def4b11"></a> `test_fused_add_rmsnorm_quant`。测试把 `'hidden_size'` 轮换为 `[111, 500, 1024, 3072, 3584, 4096, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L225)

<a id="rule-84812aec75a35"></a> `test_fused_add_rmsnorm_quant`。测试把 `'quant_scale'` 轮换为 `[0.01, 1.0, 10.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L227)

<a id="rule-e14e07f01ab35"></a> `test_fused_add_rmsnorm_quant_contiguous_overflow`。断言要求 （`x.is_contiguous()`） 且 （`r.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L632)

<a id="rule-f72ad0ebc4e70"></a> `test_fused_add_rmsnorm_quant_int64_stride`。断言要求 以下条件不成立（`x.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L460)

<a id="rule-4dd7ac4a8a44b"></a> `test_fused_add_rmsnorm_quant_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=32, hidden_size=2048), dict(batch_size=7, hidden_size=1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fused_add_rmsnorm_quant_reference_correctness.py#L12)

<a id="rule-d049767cfaf7c"></a> `test_fused_add_rmsnorm_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=8, hidden_size=256), dict(batch_size=3, hidden_size=320)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fused_add_rmsnorm_reference_correctness.py#L12)

<a id="rule-637ee4bdcd5b8"></a> `test_fused_linear_bias`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L11)

<a id="rule-6ca33e5bd1f82"></a> `test_fused_linear_bias`。测试把 `'dtype'` 轮换为 `[torch.float16] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L15)

<a id="rule-caa9c10d00fbe"></a> `test_fused_linear_bias`。测试把 `'has_bias'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L13)

<a id="rule-0806fd7205a35"></a> `test_fused_linear_bias`。测试把 `'has_bias'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L21)

<a id="rule-15759645d9553"></a> `test_fused_linear_bias`。测试把 `'in_features'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L15)

<a id="rule-ca925b7bc47c9"></a> `test_fused_linear_bias`。测试把 `'in_features'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L24)

<a id="rule-4dae771f2dfc3"></a> `test_fused_linear_bias`。测试把 `'out_features'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L14)

<a id="rule-6cb35999d35bb"></a> `test_fused_linear_bias`。测试把 `'out_features'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L23)

<a id="rule-ca572f79d09cd"></a> `test_fused_linear_bias`。测试把 `'return_residual'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L12)

<a id="rule-737512929cc00"></a> `test_fused_linear_bias`。测试把 `'sequence_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L19)

<a id="rule-bb16c619e725a"></a> `test_fused_linear_bias`。测试把 `'world_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L17)

<a id="rule-3a2c14d97f2ed"></a> `test_fused_mlp`。测试把 `'activation'` 轮换为 `['gelu_approx', 'relu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L86)

<a id="rule-9ed586facabae"></a> `test_fused_mlp`。测试把 `'checkpoint_lvl'` 轮换为 `[0, 1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L78)

<a id="rule-38a99bc828e35"></a> `test_fused_mlp`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L74)

<a id="rule-c672abcc75dae"></a> `test_fused_mlp`。测试把 `'dtype'` 轮换为 `[torch.float16] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L114)

<a id="rule-5357f0a649e44"></a> `test_fused_mlp`。测试把 `'has_bias1'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L83)

<a id="rule-59b0a61de5035"></a> `test_fused_mlp`。测试把 `'has_bias2'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L82)

<a id="rule-34f15e7d5faeb"></a> `test_fused_mlp`。测试把 `'has_bias2'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L120)

<a id="rule-f0efd67f4f7ec"></a> `test_fused_mlp`。测试把 `'heuristic'` 轮换为 `['auto', -1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L76)

<a id="rule-53bcdc0108407"></a> `test_fused_mlp`。测试把 `'in_features'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L89)

<a id="rule-90fac8a972bab"></a> `test_fused_mlp`。测试把 `'in_features'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L123)

<a id="rule-e80a4bc059c70"></a> `test_fused_mlp`。测试把 `'out_features'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L88)

<a id="rule-b66927715815f"></a> `test_fused_mlp`。测试把 `'out_features'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L122)

<a id="rule-afaffde2d547d"></a> `test_fused_mlp`。测试把 `'return_residual'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense.py#L80)

<a id="rule-acef44dc995e2"></a> `test_fused_mlp`。测试把 `'sequence_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L118)

<a id="rule-51dbe5d667b6b"></a> `test_fused_mlp`。测试把 `'world_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_fused_dense_parallel.py#L116)

<a id="rule-05179b67862be"></a> `test_fused_rmsnorm_with_scale`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 5, 8, 14, 16, 17, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_normalization.py#L31)

<a id="rule-e1733b59cf105"></a> `test_fused_rmsnorm_with_scale`。测试把 `'hidden_states'` 轮换为 `[5120, 320, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_normalization.py#L32)

<a id="rule-954764c60ddd5"></a> `test_fused_rmsnorm_with_scale`。测试把 `'is_moe'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_normalization.py#L34)

<a id="rule-e2a629c621d6c"></a> `test_fused_rmsnorm_with_scale`。测试把 `'scale'` 轮换为 `[2.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_normalization.py#L33)

<a id="rule-7ec7f741242e2"></a> `test_fused_sampler_temperature_distribution`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L599)

<a id="rule-7b0af67c13d5b"></a> `test_fused_sampler_temperature_only_golden`。测试把 `'batch_size'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L439)

<a id="rule-2455d79aba25f"></a> `test_fused_sampler_temperature_only_golden`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L440)

<a id="rule-5856651c48aa2"></a> `test_fused_sampler_temperature_only_golden`。测试把 `'stride_mode'` 轮换为 `['compact', 'padded']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L442)

<a id="rule-56278d1e7fc8a"></a> `test_fused_sampler_temperature_only_golden`。测试把 `'temp_mode'` 轮换为 `['scalar', 'tensor']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L441)

<a id="rule-94c4fa2162a23"></a> `test_fused_sampler_temperature_only_with_draft_mask_golden`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L510)

<a id="rule-9c183b21ab14c"></a> `test_fused_sampler_temperature_only_with_draft_mask_golden`。测试把 `'mask_case'` 轮换为 `['all_minus_one', 'single_per_row', 'out_of_range_token']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L511)

<a id="rule-12e9a42b5e520"></a> `test_future_init_value`。测试把 `'force_inclusive'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_scan.py#L358)

<a id="rule-750b1dede5bb5"></a> `test_gate_magnitude`。测试把 `'g_scale'` 轮换为 `[0.01, 0.1, 0.5, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L610)

<a id="rule-d12dff6478a99"></a> `test_gate_residual_gamma_beta_bf16`。测试把 `'batch_size,seq_len'` 轮换为 `BF16_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L134)

<a id="rule-a70987b62dd46"></a> `test_gate_residual_scale_shift_bf16`。测试把 `'batch_size,seq_len'` 轮换为 `BF16_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L189)

<a id="rule-b3a54ea9b1019"></a> `test_gdn_decode_bf16_state_fla_scatter_padded_pool`。测试把 `'batch_size'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3765)

<a id="rule-4be534e7de185"></a> `test_gdn_decode_bf16_state_fla_scatter_padded_pool`。测试把 `'max_T'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3764)

<a id="rule-370d82663eafc"></a> `test_gdn_decode_bf16_state_fla_scatter_random_slots`。测试把 `'batch_size'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3857)

<a id="rule-30f3506db56a4"></a> `test_gdn_decode_bf16_state_fla_scatter_random_slots`。测试把 `'max_T'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3856)

<a id="rule-7a5ba587c847a"></a> `test_gdn_decode_bf16_state_fla_scatter_state_only`。测试把 `'batch_size'` 轮换为 `[4, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3619)

<a id="rule-c4b887193e572"></a> `test_gdn_decode_bf16_state_fla_scatter_state_only`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3621)

<a id="rule-d83c13d120d34"></a> `test_gdn_decode_bf16_state_fla_scatter_state_only`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3620)

<a id="rule-fedfc9ff68d8c"></a> `test_gdn_decode_bf16_state_fla_scatter_state_only`。测试把 `'max_T'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3618)

<a id="rule-2b9261029e7cb"></a> `test_gdn_decode_bf16_state_fla_scatter_vs_dense`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3395)

<a id="rule-396c7a3d1c078"></a> `test_gdn_decode_bf16_state_fla_scatter_vs_dense`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3401)

<a id="rule-68f3154b9c38e"></a> `test_gdn_decode_bf16_state_fla_scatter_vs_dense`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3400)

<a id="rule-6a4d47f8ebda4"></a> `test_gdn_decode_bf16_state_fla_scatter_vs_dense`。测试把 `'max_T'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3394)

<a id="rule-e8f2ba5496f75"></a> `test_gdn_decode_bf16_state_fla_scatter_vs_dense`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3396)

<a id="rule-3aea5797c0417"></a> `test_gdn_decode_bf16_state_fla_scatter_vs_dense`。测试把 `'split_pool'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3393)

<a id="rule-da2d5ca4fd49f"></a> `test_gdn_decode_bf16_state_fla_scatter_with_accepted_steps`。测试把 `'batch_size'` 轮换为 `[1, 4, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3545)

<a id="rule-5ca2090d1b74d"></a> `test_gdn_decode_bf16_state_fla_scatter_with_accepted_steps`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3547)

<a id="rule-a346694236b36"></a> `test_gdn_decode_bf16_state_fla_scatter_with_accepted_steps`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3546)

<a id="rule-7fd9713749dbc"></a> `test_gdn_decode_bf16_state_fla_scatter_with_accepted_steps`。测试把 `'max_T'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3544)

<a id="rule-7b3a4e1f44c68"></a> `test_gdn_decode_bf16_state_fused_per_request_k`。测试把 `'batch_size'` 轮换为 `[2, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2675)

<a id="rule-8272f8e4c45a8"></a> `test_gdn_decode_bf16_state_fused_per_request_k`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2681)

<a id="rule-c7213e974d85c"></a> `test_gdn_decode_bf16_state_fused_per_request_k`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2680)

<a id="rule-0ed76b0dd4f73"></a> `test_gdn_decode_bf16_state_fused_per_request_k`。测试把 `'max_T'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2674)

<a id="rule-39a6e546f4aaf"></a> `test_gdn_decode_bf16_state_fused_per_request_k`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2676)

<a id="rule-eeccab6bfa4fd"></a> `test_gdn_decode_bf16_state_fused_recovery_decode`。测试把 `'T'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2527)

<a id="rule-996620fdc8073"></a> `test_gdn_decode_bf16_state_fused_recovery_decode`。测试把 `'batch_size'` 轮换为 `[2, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2528)

<a id="rule-380e1249a721a"></a> `test_gdn_decode_bf16_state_fused_recovery_decode`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2534)

<a id="rule-d6266df0e474d"></a> `test_gdn_decode_bf16_state_fused_recovery_decode`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2533)

<a id="rule-17ab7a4dc99ce"></a> `test_gdn_decode_bf16_state_fused_recovery_decode`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2529)

<a id="rule-452b81e64b980"></a> `test_gdn_decode_bf16_state_fused_recovery_decode`。测试把 `'recovery_steps'` 轮换为 `[1, 2, 'T-1']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2526)

<a id="rule-b05edf218bfd5"></a> `test_gdn_decode_bf16_state_kernel`。测试把 `'alpha'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1796)

<a id="rule-2805dcce0ff55"></a> `test_gdn_decode_bf16_state_kernel`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8, 16, 32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1804)

<a id="rule-540a1099634bf"></a> `test_gdn_decode_bf16_state_kernel`。测试把 `'beta'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1795)

<a id="rule-34847ea2fe079"></a> `test_gdn_decode_bf16_state_kernel`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1805)

<a id="rule-f34aaef9f6a99"></a> `test_gdn_decode_bf16_state_kernel`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1799)

<a id="rule-9a779b2e49994"></a> `test_gdn_decode_bf16_state_kernel`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1800)

<a id="rule-f3a0a8f90ad0e"></a> `test_gdn_decode_bf16_state_kernel`。测试把 `'scale'` 轮换为 `['auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1797)

<a id="rule-169332d6247ab"></a> `test_gdn_decode_bf16_state_kernel`。测试把 `'seq_len'` 轮换为 `[1, 2, 3, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1798)

<a id="rule-0741d679be216"></a> `test_gdn_decode_bf16_state_mtp_kernel`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2292)

<a id="rule-4362ef1252812"></a> `test_gdn_decode_bf16_state_mtp_kernel`。测试把 `'cache_intermediate_states'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2284)

<a id="rule-3dc65582c6e1b"></a> `test_gdn_decode_bf16_state_mtp_kernel`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2293)

<a id="rule-fc4e38960c02b"></a> `test_gdn_decode_bf16_state_mtp_kernel`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2287)

<a id="rule-3a860516ad56b"></a> `test_gdn_decode_bf16_state_mtp_kernel`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2288)

<a id="rule-e243bc1d0b637"></a> `test_gdn_decode_bf16_state_mtp_kernel`。测试把 `'scale'` 轮换为 `['auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2286)

<a id="rule-7ed98bcc69f64"></a> `test_gdn_decode_bf16_state_mtp_kernel`。测试把 `'seq_len'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2285)

<a id="rule-a1c0d5bf393f2"></a> `test_gdn_decode_bf16_state_mtp_pool_larger_than_batch`。测试把 `'batch_size'` 轮换为 `[1, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3245)

<a id="rule-8e340696db47e"></a> `test_gdn_decode_bf16_state_mtp_pool_larger_than_batch`。测试把 `'pool_size_multiplier'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3244)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
