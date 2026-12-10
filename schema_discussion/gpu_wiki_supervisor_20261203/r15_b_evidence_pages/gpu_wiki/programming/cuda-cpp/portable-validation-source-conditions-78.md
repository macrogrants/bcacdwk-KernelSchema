# PORTABLE · 输入与测试条件（78）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cf58bc7858c04"></a> `test_gdn_decode_bf16_state_mtp_pool_larger_than_batch`。测试把 `'seq_len'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3246)

<a id="rule-080faae9ab2fd"></a> `test_gdn_decode_bf16_state_mtp_split_pool`。测试把 `'batch_size'` 轮换为 `[1, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3109)

<a id="rule-4af54f44bfcf8"></a> `test_gdn_decode_bf16_state_mtp_split_pool`。测试把 `'cache_intermediate_states'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3111)

<a id="rule-759c04b42226b"></a> `test_gdn_decode_bf16_state_mtp_split_pool`。测试把 `'seq_len'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3110)

<a id="rule-f7c3c2a3d14ba"></a> `test_gdn_decode_bf16_state_recovery_per_request_k`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2400)

<a id="rule-6b22062047c0d"></a> `test_gdn_decode_bf16_state_recovery_per_request_k`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2406)

<a id="rule-c75c2198ac707"></a> `test_gdn_decode_bf16_state_recovery_per_request_k`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2405)

<a id="rule-6a01319d080dd"></a> `test_gdn_decode_bf16_state_recovery_per_request_k`。测试把 `'max_T'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2399)

<a id="rule-034065ed7e559"></a> `test_gdn_decode_bf16_state_recovery_per_request_k`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2401)

<a id="rule-c009c435ffd5e"></a> `test_gdn_decode_bf16_state_t1_kernel`。测试把 `'alpha'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2071)

<a id="rule-b1a2e5572d07b"></a> `test_gdn_decode_bf16_state_t1_kernel`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8, 16, 32, 64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2078)

<a id="rule-8b42c9f9477a7"></a> `test_gdn_decode_bf16_state_t1_kernel`。测试把 `'beta'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2070)

<a id="rule-42c3b3a319fc5"></a> `test_gdn_decode_bf16_state_t1_kernel`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2079)

<a id="rule-6e23af30f22f9"></a> `test_gdn_decode_bf16_state_t1_kernel`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2073)

<a id="rule-446f5f57a1292"></a> `test_gdn_decode_bf16_state_t1_kernel`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 32), (16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2074)

<a id="rule-b09ba5b6b7c8a"></a> `test_gdn_decode_bf16_state_t1_kernel`。测试把 `'scale'` 轮换为 `['auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2072)

<a id="rule-6ee8a0c7819ab"></a> `test_gdn_decode_bf16_state_wide_vec_mtp_kernel`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8, 16, 32, 64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2348)

<a id="rule-d6ecb090f9875"></a> `test_gdn_decode_bf16_state_wide_vec_mtp_kernel`。测试把 `'cache_intermediate_states'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2341)

<a id="rule-6337573d0edb6"></a> `test_gdn_decode_bf16_state_wide_vec_mtp_kernel`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2349)

<a id="rule-d71cd2a39d35d"></a> `test_gdn_decode_bf16_state_wide_vec_mtp_kernel`。测试把 `'head_size'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2343)

<a id="rule-167c8e5e1cc6a"></a> `test_gdn_decode_bf16_state_wide_vec_mtp_kernel`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2344)

<a id="rule-4252f844fe3b1"></a> `test_gdn_decode_bf16_state_wide_vec_mtp_kernel`。测试把 `'seq_len'` 轮换为 `[2, 3, 4, 5, 6, 7, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2342)

<a id="rule-f8dfae6c88d12"></a> `test_gdn_decode_bf16_state_wide_vec_mtp_kernel`。测试把 `'tile_v'` 轮换为 `[32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2340)

<a id="rule-4a3418b89b598"></a> `test_gdn_decode_fp32_state_fla_scatter_vs_dense`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3949)

<a id="rule-593cd616b745e"></a> `test_gdn_decode_fp32_state_fla_scatter_vs_dense`。测试把 `'max_T'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3948)

<a id="rule-fea56ab901274"></a> `test_gelu_and_mul_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(num_tokens=8, hidden_size=2 * 128), dict(num_tokens=5, hidden_size=2 * 96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_gelu_and_mul_reference_correctness.py#L12)

<a id="rule-941f7de15e45f"></a> `test_gelu_tanh_and_mul_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(num_tokens=8, hidden_size=2 * 128), dict(num_tokens=5, hidden_size=2 * 96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_gelu_tanh_and_mul_reference_correctness.py#L11)

<a id="rule-704dff9fd6d84"></a> `test_gemm`。测试把 `'A_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L86)

<a id="rule-44de2792f5af9"></a> `test_gemm`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L85)

<a id="rule-b61c4177236aa"></a> `test_gemm`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L87)

<a id="rule-b265d3c235860"></a> `test_gemm`。测试把 `'k'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L47)

<a id="rule-6389bacb38b2f"></a> `test_gemm`。测试把 `'k'` 轮换为 `[736, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L89)

<a id="rule-13a0f16aada14"></a> `test_gemm`。测试把 `'l'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L45)

<a id="rule-7cf36867e9c82"></a> `test_gemm`。测试把 `'m'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L48)

<a id="rule-381b9a7a1b29e"></a> `test_gemm`。测试把 `'m'` 轮换为 `[960]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L90)

<a id="rule-3d3729f1bd9a8"></a> `test_gemm`。测试把 `'n'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L88)

<a id="rule-687d821bb5979"></a> `test_gemm`。测试把 `'n'` 轮换为 `[512, 1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L46)

<a id="rule-9d1be12498d7c"></a> `test_gemm`。测试把 `'out_major'` 轮换为 `['m', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L84)

<a id="rule-c71c8c39d7618"></a> `test_gemm`。测试把 `'swap_ab'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L83)

<a id="rule-f0a1d141a37c6"></a> `test_gemm_act_empty`。测试把 `'activation'` 轮换为 `['relu', 'swiglu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1106)

<a id="rule-ec7704aa2c075"></a> `test_gemm_act_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1105)

<a id="rule-646ac9b23db67"></a> `test_gemm_act_varlen_m`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L401)

<a id="rule-8844849977078"></a> `test_gemm_act_varlen_m`。测试把 `'activation'` 轮换为 `[None, 'relu', 'gelu_tanh_approx']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L397)

<a id="rule-070928c1af0d4"></a> `test_gemm_act_varlen_m`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L399)

<a id="rule-af36a0a21c0d6"></a> `test_gemm_act_varlen_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L395)

<a id="rule-6d86859761eed"></a> `test_gemm_act_varlen_m`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L402)

<a id="rule-4e2aae7340732"></a> `test_gemm_act_varlen_m`。测试把 `'k'` 轮换为 `[512, 768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L404)

<a id="rule-aa06ff19f7621"></a> `test_gemm_act_varlen_m`。测试把 `'n'` 轮换为 `[1024, 1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L403)

<a id="rule-26db95d8b9df6"></a> `test_gemm_act_varlen_m`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L405)

<a id="rule-f0073f9607334"></a> `test_gemm_act_varlen_m_empty`。测试把 `'zero_dim'` 轮换为 `['total_m', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L891)

<a id="rule-343f5599f4db4"></a> `test_gemm_add`。测试把 `'k'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L81)

<a id="rule-442f0ec8bd593"></a> `test_gemm_add`。测试把 `'n'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L80)

<a id="rule-b468fcefe0fbc"></a> `test_gemm_add_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1065)

<a id="rule-69bbaf7e3b9c2"></a> `test_gemm_add_inplace`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L217)

<a id="rule-d8927554b395a"></a> `test_gemm_add_inplace`。测试把 `'is_concat_layout_out'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L221)

<a id="rule-3c96387639b0b"></a> `test_gemm_add_inplace`。测试把 `'k'` 轮换为 `[736, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L219)

<a id="rule-f994c15d0d214"></a> `test_gemm_add_inplace`。测试把 `'m'` 轮换为 `[960, 1920]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L220)

<a id="rule-8611fda1ca273"></a> `test_gemm_add_inplace`。测试把 `'n'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L218)

<a id="rule-97cb21f541fa2"></a> `test_gemm_add_inplace_alpha_beta`。测试把 `'alpha'` 轮换为 `[0.5, 1.0, 2.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L328)

<a id="rule-4729834bdba0d"></a> `test_gemm_add_inplace_alpha_beta`。测试把 `'alpha_beta_type'` 轮换为 `['float', 'tensor']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L327)

<a id="rule-1a6e0855623bd"></a> `test_gemm_add_inplace_alpha_beta`。测试把 `'beta'` 轮换为 `[0.0, 0.5, 1.0, 1.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L329)

<a id="rule-db885de49f9dd"></a> `test_gemm_add_inplace_alpha_beta`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L330)

<a id="rule-a48edff59d54b"></a> `test_gemm_add_inplace_alpha_beta`。测试把 `'is_concat_layout_out'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L334)

<a id="rule-765f03ca6b385"></a> `test_gemm_add_inplace_alpha_beta`。测试把 `'k'` 轮换为 `[256, 768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L332)

<a id="rule-036386a658930"></a> `test_gemm_add_inplace_alpha_beta`。测试把 `'m'` 轮换为 `[480, 960]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L333)

<a id="rule-9cd18821c6af3"></a> `test_gemm_add_inplace_alpha_beta`。测试把 `'n'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L331)

<a id="rule-68b86b867db3d"></a> `test_gemm_add_inplace_empty`。测试把 `'zero_dim'` 轮换为 `['M', 'N', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L1146)

<a id="rule-ac459419721fc"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'alpha'` 轮换为 `[1.0, 0.93]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L345)

<a id="rule-5952d3f5c96c6"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'alpha_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L342)

<a id="rule-a1dc53743c966"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'beta'` 轮换为 `[0.0, 1.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L344)

<a id="rule-fe6a282679d9b"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'beta_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L343)

<a id="rule-f14dbef065ef0"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L340)

<a id="rule-b0ba4dd1856dd"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L338)

<a id="rule-0753e31dacf59"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L346)

<a id="rule-e28097f08b0ce"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'m'` 轮换为 `[2048, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L348)

<a id="rule-7537af7bf551c"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'n'` 轮换为 `[1024, 1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L347)

<a id="rule-cc1a90cd877ac"></a> `test_gemm_add_inplace_varlen_k`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L349)

<a id="rule-7d9a493ead769"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L316)

<a id="rule-6a2c0ef172098"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'alpha'` 轮换为 `[1.0, 2.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L313)

<a id="rule-8192822f53382"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'alpha_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L311)

<a id="rule-53d091ff3453c"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'beta'` 轮换为 `[0.0, 0.5, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L312)

<a id="rule-fb9887a0063fc"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'beta_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L310)

<a id="rule-0415bc8ce9882"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L314)

<a id="rule-cbfd4308318f3"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L308)

<a id="rule-377fb8d2fb46a"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L317)

<a id="rule-a301cf234bed1"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'k'` 轮换为 `[512, 768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L319)

<a id="rule-3a5c450b7c008"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'n'` 轮换为 `[1024, 1504]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L318)

<a id="rule-ea19e742c86fa"></a> `test_gemm_add_inplace_varlen_m`。测试把 `'num_groups'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L320)

<a id="rule-c0a481ef8671f"></a> `test_gemm_add_out_reuses_c_storage`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L254)

<a id="rule-3b6c1d8833caf"></a> `test_gemm_add_out_reuses_c_storage`。测试把 `'k'` 轮换为 `[736, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L256)

<a id="rule-fdbcdea0db044"></a> `test_gemm_add_out_reuses_c_storage`。测试把 `'m'` 轮换为 `[960, 1920]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L257)

<a id="rule-4b28a895a93e3"></a> `test_gemm_add_out_reuses_c_storage`。测试把 `'n'` 轮换为 `[1504, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L255)

<a id="rule-42e41a64bb0db"></a> `test_gemm_add_sm100_unaligned_epilogue_tile_n`。测试把 `'swap_ab'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L275)

<a id="rule-3199c735587a4"></a> `test_gemm_add_sm100_unaligned_epilogue_tile_n`。测试把 `'tile_m, cluster_m, tile_n'` 轮换为 `[(128, 1, 160), (128, 1, 192), (128, 1, 224), (128, 1, 240), (256, 2, 160), (256, 2, 224)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L276)

<a id="rule-fd45b9cd774d3"></a> `test_gemm_add_varlen_k`。测试把 `'C_major'` 轮换为 `['m', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L266)

<a id="rule-9574135c6f439"></a> `test_gemm_add_varlen_k`。测试把 `'alpha'` 轮换为 `[1.0, 0.93]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L270)

<a id="rule-79063a397b2f7"></a> `test_gemm_add_varlen_k`。测试把 `'alpha_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L267)

<a id="rule-921186c2620f7"></a> `test_gemm_add_varlen_k`。测试把 `'beta'` 轮换为 `[0.0, 1.17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L269)

<a id="rule-d7ebfe5f6fa57"></a> `test_gemm_add_varlen_k`。测试把 `'beta_is_tensor'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L268)

<a id="rule-58c162b018bd1"></a> `test_gemm_add_varlen_k`。测试把 `'dynamic_scheduler'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L264)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
