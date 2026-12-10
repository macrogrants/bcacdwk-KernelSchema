# PORTABLE · 输入与测试条件（76）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9878bf95bd6ff"></a> `test_fp8_block_scale_moe_routing_replay`。测试把 `'num_tokens'` 轮换为 `[1, 7, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L827)

<a id="rule-c5bb2e672bf8c"></a> `test_fp8_block_scale_moe_routing_replay`。测试把 `'top_k'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L831)

<a id="rule-489f26a68bc0f"></a> `test_fp8_block_scale_moe_routing_replay_custom_routing`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L1001)

<a id="rule-a598f78bcd579"></a> `test_fp8_block_scale_moe_routing_replay_custom_routing`。测试把 `'intermediate_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L1002)

<a id="rule-41957e55553bd"></a> `test_fp8_block_scale_moe_routing_replay_custom_routing`。测试把 `'num_tokens, num_experts, kernel_tier'` 轮换为 `_REPLAY_KERNEL_TIERS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L996)

<a id="rule-5e983cbdaa979"></a> `test_fp8_block_scale_moe_routing_replay_custom_routing`。测试把 `'routing_method_type'` 轮换为 `[RoutingMethodType.Renormalize, RoutingMethodType.RenormalizeNaive, RoutingMethodType.TopK]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L1004)

<a id="rule-1c76e339c347c"></a> `test_fp8_block_scale_moe_routing_replay_custom_routing`。测试把 `'top_k'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L1003)

<a id="rule-61ea7beaeb251"></a> `test_fp8_blockscale_gemm`。测试把 `'k'` 轮换为 `[128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L37)

<a id="rule-37572c2bd2aee"></a> `test_fp8_blockscale_gemm`。测试把 `'m'` 轮换为 `[128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L35)

<a id="rule-dbdd0dcff9997"></a> `test_fp8_blockscale_gemm`。测试把 `'n'` 轮换为 `[128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L36)

<a id="rule-dd903a8475e9f"></a> `test_fp8_blockscale_gemm`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L39)

<a id="rule-ab12a8b7242e3"></a> `test_fp8_blockscale_gemm`。测试把 `'scale_major_mode'` 轮换为 `['MN', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L38)

<a id="rule-8ab70a9d016af"></a> `test_fp8_blockscale_gemm_dtypes`。测试把 `'input_dtype,weight_dtype'` 轮换为 `[(torch.bfloat16, torch.bfloat16), (torch.bfloat16, torch.float8_e4m3fn)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L93)

<a id="rule-9591a8cdd72e8"></a> `test_fp8_blockscale_gemm_dtypes`。测试把 `'k'` 轮换为 `[512, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L92)

<a id="rule-ad35d54855129"></a> `test_fp8_blockscale_gemm_dtypes`。测试把 `'m'` 轮换为 `[1, 32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L90)

<a id="rule-92b2c78318228"></a> `test_fp8_blockscale_gemm_dtypes`。测试把 `'n'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L91)

<a id="rule-f8ddfa4388af1"></a> `test_fp8_blockscale_gemm_shapes`。测试把 `'m,n,k'` 轮换为 `[(1, 4096, 4096), (8, 4096, 4096), (128, 4096, 4096), (16, 8192, 8192), (32, 2048, 4096)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L268)

<a id="rule-af7b9618e49bf"></a> `test_fp8_blockscale_gemm_sm90`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L47)

<a id="rule-1e450f9b23d57"></a> `test_fp8_blockscale_gemm_sm90`。测试把 `'k'` 轮换为 `[256, 512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L46)

<a id="rule-c096b1adc621c"></a> `test_fp8_blockscale_gemm_sm90`。测试把 `'m'` 轮换为 `[1, 16, 32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L44)

<a id="rule-493dc7ee6cf5c"></a> `test_fp8_blockscale_gemm_sm90`。测试把 `'n'` 轮换为 `[128, 256, 512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L45)

<a id="rule-dc1d8a10fbf64"></a> `test_fp8_blockscale_gemm_sm90`。测试把 `'weight_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L48)

<a id="rule-b426719e20612"></a> `test_fp8_blockscale_gemm_w8a8`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L179)

<a id="rule-fe5b23133d6a4"></a> `test_fp8_blockscale_gemm_w8a8`。测试把 `'k'` 轮换为 `[512, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L178)

<a id="rule-20004ffd3218a"></a> `test_fp8_blockscale_gemm_w8a8`。测试把 `'m'` 轮换为 `[7, 32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L176)

<a id="rule-a962603693645"></a> `test_fp8_blockscale_gemm_w8a8`。测试把 `'n'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L177)

<a id="rule-b5a164cad78a2"></a> `test_fp8_groupwise_batch_deepgemm_masked`。测试把 `'group_size'` 轮换为 `[1, 4, 8, 64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L323)

<a id="rule-5c1086adb6db8"></a> `test_fp8_groupwise_batch_deepgemm_masked`。测试把 `'m'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L321)

<a id="rule-562d817357c7a"></a> `test_fp8_groupwise_batch_deepgemm_masked`。测试把 `'nk'` 轮换为 `[(128, 512), (512, 128), (4096, 7168), (7168, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L322)

<a id="rule-74b62aba067f9"></a> `test_fp8_groupwise_batch_deepgemm_masked`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L324)

<a id="rule-ab1e0d7b43a45"></a> `test_fp8_groupwise_gemm`。测试把 `'backend'` 轮换为 `['cutlass', 'trtllm', 'cutile']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L84)

<a id="rule-f3826f48bb624"></a> `test_fp8_groupwise_gemm`。测试把 `'k'` 轮换为 `[128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L82)

<a id="rule-cd87ca438412d"></a> `test_fp8_groupwise_gemm`。测试把 `'m'` 轮换为 `[128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L80)

<a id="rule-51488bcc8f7fa"></a> `test_fp8_groupwise_gemm`。测试把 `'n'` 轮换为 `[128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L81)

<a id="rule-33351d01f72d9"></a> `test_fp8_groupwise_gemm`。测试把 `'scale_major_mode'` 轮换为 `['MN', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L83)

<a id="rule-1cccc66521aec"></a> `test_fp8_groupwise_gemm_small_batch_size`。测试把 `'k'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L159)

<a id="rule-6e17f0b3d0af9"></a> `test_fp8_groupwise_gemm_small_batch_size`。测试把 `'m'` 轮换为 `[1, 4, 16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L157)

<a id="rule-e7ee4b3e3228f"></a> `test_fp8_groupwise_gemm_small_batch_size`。测试把 `'n'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L158)

<a id="rule-0f30e99c462d5"></a> `test_fp8_groupwise_gemm_small_batch_size`。测试把 `'scale_major_mode'` 轮换为 `['MN', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L160)

<a id="rule-c1f0f747e4423"></a> `test_fp8_groupwise_group_deepgemm`。测试把 `'group_size'` 轮换为 `[1, 4, 8, 64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L275)

<a id="rule-00368b2a1a4f2"></a> `test_fp8_groupwise_group_deepgemm`。测试把 `'m'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L273)

<a id="rule-7f4f6d011b991"></a> `test_fp8_groupwise_group_deepgemm`。测试把 `'nk'` 轮换为 `[(128, 512), (512, 128), (4096, 7168), (7168, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L274)

<a id="rule-7a4459f328176"></a> `test_fp8_groupwise_group_deepgemm`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L276)

<a id="rule-1a992604ce41c"></a> `test_fp8_groupwise_group_gemm`。测试把 `'group_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L205)

<a id="rule-5af0fdbde644a"></a> `test_fp8_groupwise_group_gemm`。测试把 `'k'` 轮换为 `[128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L204)

<a id="rule-96f64a7733027"></a> `test_fp8_groupwise_group_gemm`。测试把 `'m'` 轮换为 `[4, 128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L202)

<a id="rule-5a28002ddf851"></a> `test_fp8_groupwise_group_gemm`。测试把 `'n'` 轮换为 `[128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L203)

<a id="rule-30d9db9c76a57"></a> `test_fp8_groupwise_group_gemm`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L207)

<a id="rule-b29314ca3c63c"></a> `test_fp8_groupwise_group_gemm`。测试把 `'scale_major_mode'` 轮换为 `['MN', 'K']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L206)

<a id="rule-a35dcd397db35"></a> `test_fp8_kv_kpe_dominant_no_row_aliasing`。断言要求 `diff.max().item()` 小于 `0.001`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L1212)

<a id="rule-052afce14946b"></a> `test_fp8_kv_kpe_dominant_no_row_aliasing`。断言要求 `o_bf16[0, 0, 0].item()` 大于 `50.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L1208)

<a id="rule-d5983af6e1711"></a> `test_fp8_kv_scales_are_keyword_only`。断言要求 `params['ckv_scale'].kind` 等于 `inspect.Parameter.KEYWORD_ONLY`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L1257)

<a id="rule-c62df5ede20d3"></a> `test_fp8_kv_scales_are_keyword_only`。断言要求 `params['kpe_scale'].kind` 等于 `inspect.Parameter.KEYWORD_ONLY`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L1260)

<a id="rule-bd81e1abd7fe8"></a> `test_fp8_moe_autotune`。测试把 `'num_experts'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L371)

<a id="rule-6efcd557e7695"></a> `test_fp8_moe_autotune`。测试把 `'num_tokens'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L370)

<a id="rule-28d7b711ed252"></a> `test_fp8_moe_autotune`。测试把 `'routed'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L369)

<a id="rule-e1df76856d2a8"></a> `test_fp8_moe_autotune`。测试把 `'top_k'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L372)

<a id="rule-8a223f4afd3c7"></a> `test_fp8_output`。测试把 `'output_scale'` 轮换为 `[1.0, 0.5, 2.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_qk_rmsnorm_rope.py#L602)

<a id="rule-e016b9c20a9c2"></a> `test_from_re_im_alias_equivalence`。断言要求 `out[0]` 等于 `complex(2.0, -1.5)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L482)

<a id="rule-1d00b4229e7e4"></a> `test_from_re_im_alias_equivalence`。断言要求 `out[0]` 等于 `out[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L481)

<a id="rule-aa11dc99f6dde"></a> `test_functional_api_passes_source_format_to_dispatch`。断言要求 `captured['source_format']` 等于 `'compressed_tensors'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L410)

<a id="rule-5260db759d684"></a> `test_functional_api_passes_source_format_to_dispatch`。断言要求 `output` 对象是 `captured['scatter_output']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L409)

<a id="rule-3003b1251aad8"></a> `test_fuse_allreduce_rmsnorm_high_throughput`。测试把 `'H'` 轮换为 `[5120, 7168]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_high_throughput.py#L104)

<a id="rule-9ea704fd872e8"></a> `test_fuse_allreduce_rmsnorm_high_throughput`。测试把 `'N'` 轮换为 `[128, 77]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_high_throughput.py#L103)

<a id="rule-790bdae1ed515"></a> `test_fuse_allreduce_rmsnorm_high_throughput`。测试把 `'num_max_blocks'` 轮换为 `[16, 78]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_high_throughput.py#L105)

<a id="rule-bb4f0fb7c4429"></a> `test_fuse_allreduce_rmsnorm_high_throughput`。测试把 `'world_size'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_high_throughput.py#L102)

<a id="rule-7eb0556abadfd"></a> `test_fuse_allreduce_rmsnorm_low_latency`。测试把 `'H'` 轮换为 `[5120, 7168]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_low_latency.py#L123)

<a id="rule-e3aac5638ae9f"></a> `test_fuse_allreduce_rmsnorm_low_latency`。测试把 `'N'` 轮换为 `[128, 77]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_low_latency.py#L122)

<a id="rule-4275a1dca44a7"></a> `test_fuse_allreduce_rmsnorm_low_latency`。测试把 `'num_max_blocks'` 轮换为 `[16, 78]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_low_latency.py#L124)

<a id="rule-27ade868ae3e4"></a> `test_fuse_allreduce_rmsnorm_low_latency`。测试把 `'world_size'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_allreduce_rmsnorm_low_latency.py#L121)

<a id="rule-543834b596153"></a> `test_fuse_moe_blockwise_fp8`。测试把 `'has_shared_output'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L272)

<a id="rule-519f7a8660b49"></a> `test_fuse_moe_blockwise_fp8`。测试把 `'hidden_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L267)

<a id="rule-406d14c1aeb95"></a> `test_fuse_moe_blockwise_fp8`。测试把 `'intermediate_size'` 轮换为 `[512, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L268)

<a id="rule-e25c6138a22e1"></a> `test_fuse_moe_blockwise_fp8`。测试把 `'num_expert'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L269)

<a id="rule-de21de3637eb7"></a> `test_fuse_moe_blockwise_fp8`。测试把 `'num_tokens'` 轮换为 `[128, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L265)

<a id="rule-49760cfeb11fe"></a> `test_fuse_moe_blockwise_fp8`。测试把 `'num_topk'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L266)

<a id="rule-a3340f3fbf3a9"></a> `test_fuse_moe_blockwise_fp8`。测试把 `'rank_ep'` 轮换为 `[0, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L270)

<a id="rule-83d3a431804bb"></a> `test_fuse_moe_blockwise_fp8`。测试把 `'size_ep'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L271)

<a id="rule-114ce1e9d6f79"></a> `test_fuse_moe_cp_async`。测试把 `'has_shared_output'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L154)

<a id="rule-3f84fd1c8d137"></a> `test_fuse_moe_cp_async`。测试把 `'hidden_size'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L149)

<a id="rule-5127b96fbe755"></a> `test_fuse_moe_cp_async`。测试把 `'intermediate_size'` 轮换为 `[192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L150)

<a id="rule-d3dc2bc9eff46"></a> `test_fuse_moe_cp_async`。测试把 `'num_expert'` 轮换为 `[192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L151)

<a id="rule-dd664421bd66d"></a> `test_fuse_moe_cp_async`。测试把 `'num_seq'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L147)

<a id="rule-4cb06df7bc13f"></a> `test_fuse_moe_cp_async`。测试把 `'num_topk'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L148)

<a id="rule-52ac2da70a477"></a> `test_fuse_moe_cp_async`。测试把 `'rank_ep'` 轮换为 `[0, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L152)

<a id="rule-a7b76fe5a50a8"></a> `test_fuse_moe_cp_async`。测试把 `'size_ep'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L153)

<a id="rule-6b383ef95ff27"></a> `test_fuse_moe_cp_async`。测试把 `'use_bf16_mul'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L156)

<a id="rule-72d11a472d875"></a> `test_fuse_moe_cp_async`。测试把 `'use_output'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L155)

<a id="rule-172289ab0efec"></a> `test_fuse_moe_pertensor_fp8`。测试把 `'has_shared_output'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L161)

<a id="rule-e308399072047"></a> `test_fuse_moe_pertensor_fp8`。测试把 `'hidden_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L156)

<a id="rule-8a9cd21e0adb9"></a> `test_fuse_moe_pertensor_fp8`。测试把 `'intermediate_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L157)

<a id="rule-c44023dc2e662"></a> `test_fuse_moe_pertensor_fp8`。测试把 `'num_expert'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L158)

<a id="rule-450b853c13032"></a> `test_fuse_moe_pertensor_fp8`。测试把 `'num_seq'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L154)

<a id="rule-12f5abb1b1b06"></a> `test_fuse_moe_pertensor_fp8`。测试把 `'num_topk'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L155)

<a id="rule-af9aa257bed0c"></a> `test_fuse_moe_pertensor_fp8`。测试把 `'rank_ep'` 轮换为 `[0, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L159)

<a id="rule-84a9ca713cf94"></a> `test_fuse_moe_pertensor_fp8`。测试把 `'size_ep'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L160)

<a id="rule-ad6324c38968f"></a> `test_fused_add_rmsnorm`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L190)

<a id="rule-b1166f47efa73"></a> `test_fused_add_rmsnorm`。测试把 `'contiguous'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L194)

<a id="rule-15228b20455d6"></a> `test_fused_add_rmsnorm`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L192)

<a id="rule-63606300a8e27"></a> `test_fused_add_rmsnorm`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L193)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
