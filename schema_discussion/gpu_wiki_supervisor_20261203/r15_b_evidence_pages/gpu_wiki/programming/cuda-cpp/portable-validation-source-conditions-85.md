# PORTABLE · 输入与测试条件（85）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-625fdab8aaedf"></a> `test_moe_mxfp8_mxfp4_ndim_padding_safety`。测试把 `'batch_size'` 轮换为 `NDIM_PADDING_BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2478)

<a id="rule-6ae90309c7e6f"></a> `test_moe_mxfp8_mxfp4_ndim_padding_safety`。测试把 `'hidden_size'` 轮换为 `NDIM_PADDING_HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2479)

<a id="rule-2506dce4c000e"></a> `test_moe_mxfp8_mxfp4_ndim_padding_safety`。测试把 `'intermediate_size'` 轮换为 `NDIM_PADDING_INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2482)

<a id="rule-0f939d505f948"></a> `test_moe_mxfp8_mxfp4_ndim_padding_safety`。测试把 `'num_experts'` 轮换为 `NDIM_PADDING_NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2480)

<a id="rule-8590eed31e75b"></a> `test_moe_mxfp8_mxfp4_ndim_padding_safety`。测试把 `'top_k'` 轮换为 `NDIM_PADDING_TOP_K`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2481)

<a id="rule-3b56efbc83802"></a> `test_moe_mxfp8_mxfp8`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1562)

<a id="rule-3c7f799142838"></a> `test_moe_mxfp8_mxfp8`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1552)

<a id="rule-8aad9e72e2e55"></a> `test_moe_mxfp8_mxfp8`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1553)

<a id="rule-426af6160e00e"></a> `test_moe_mxfp8_mxfp8`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1556)

<a id="rule-0ff43215bde3e"></a> `test_moe_mxfp8_mxfp8`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1554)

<a id="rule-58684c13b3c9d"></a> `test_moe_mxfp8_mxfp8`。测试把 `'otype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1557)

<a id="rule-e071e516522ab"></a> `test_moe_mxfp8_mxfp8`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1555)

<a id="rule-c27b8124ea6b0"></a> `test_moe_mxfp8_mxfp8`。测试把 `('alpha', 'beta', 'limit')` 轮换为 `[(None, None, None), (0.5, 0.0, 7.0), (1.702, 1.0, 7.0)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1558)

<a id="rule-b35abc429780c"></a> `test_moe_nvfp4`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L644)

<a id="rule-0f9c2dec50d3f"></a> `test_moe_nvfp4`。测试把 `'activation_type'` 轮换为 `[ActivationType.Swiglu, ActivationType.SwigluStep, ActivationType.Relu2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L637)

<a id="rule-a7c15d25c7716"></a> `test_moe_nvfp4`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L627)

<a id="rule-48e114e29bf6c"></a> `test_moe_nvfp4`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L628)

<a id="rule-3be785befd12e"></a> `test_moe_nvfp4`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L631)

<a id="rule-f950a50f34337"></a> `test_moe_nvfp4`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L629)

<a id="rule-9d4b17c831e72"></a> `test_moe_nvfp4`。测试把 `'otype, wtype'` 轮换为 `[(torch.float16, torch.float8_e4m3fn), (torch.bfloat16, torch.float8_e4m3fn)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L632)

<a id="rule-042b637a002f4"></a> `test_moe_nvfp4`。测试把 `'quantized_input'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L636)

<a id="rule-a4e651446ec7b"></a> `test_moe_nvfp4`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L630)

<a id="rule-0eb9e9b635730"></a> `test_moe_nvfp4`。测试把 `'use_4over6'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L642)

<a id="rule-3da0cb2712742"></a> `test_moe_nvfp4_ndim_padding_safety`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2330)

<a id="rule-d4afc4efeaa95"></a> `test_moe_nvfp4_ndim_padding_safety`。测试把 `'batch_size'` 轮换为 `NDIM_PADDING_BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2323)

<a id="rule-3ea971d84211e"></a> `test_moe_nvfp4_ndim_padding_safety`。测试把 `'hidden_size'` 轮换为 `NDIM_PADDING_HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2324)

<a id="rule-b4f38be00ab47"></a> `test_moe_nvfp4_ndim_padding_safety`。测试把 `'intermediate_size'` 轮换为 `NDIM_PADDING_INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2327)

<a id="rule-98d141f105342"></a> `test_moe_nvfp4_ndim_padding_safety`。测试把 `'num_experts'` 轮换为 `NDIM_PADDING_NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2325)

<a id="rule-fb73b62ab5a06"></a> `test_moe_nvfp4_ndim_padding_safety`。测试把 `'quantized_input'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2328)

<a id="rule-6e9808eb5675c"></a> `test_moe_nvfp4_ndim_padding_safety`。测试把 `'top_k'` 轮换为 `NDIM_PADDING_TOP_K`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2326)

<a id="rule-6eedd1daedd5d"></a> `test_moe_nvfp4_unaligned_hidden_size`。测试把 `'activation_type'` 轮换为 `[ActivationType.Swiglu]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2143)

<a id="rule-994f19653cd74"></a> `test_moe_nvfp4_unaligned_hidden_size`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2116)

<a id="rule-e75936db14b47"></a> `test_moe_nvfp4_unaligned_hidden_size`。测试把 `'hidden_size, intermediate_size'` 轮换为 `[(288, 128), (288, 192), (160, 192), (320, 160), (256, 192)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2117)

<a id="rule-dad3e82bade7f"></a> `test_moe_nvfp4_unaligned_hidden_size`。测试把 `'num_experts'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2136)

<a id="rule-37de36e79544f"></a> `test_moe_nvfp4_unaligned_hidden_size`。测试把 `'otype, wtype'` 轮换为 `[(torch.bfloat16, torch.float8_e4m3fn)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2138)

<a id="rule-9d576c8e222bd"></a> `test_moe_nvfp4_unaligned_hidden_size`。测试把 `'quantized_input'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2142)

<a id="rule-cd01b32de32c1"></a> `test_moe_nvfp4_unaligned_hidden_size`。测试把 `'top_k'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2137)

<a id="rule-b92ce62dcfa65"></a> `test_moe_nvfp4_unaligned_hidden_size`。测试把 `'use_4over6'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2148)

<a id="rule-8947d6795fed7"></a> `test_moe_reduction_allreduce_unified_api`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L402)

<a id="rule-5882de63f97d9"></a> `test_moe_reduction_allreduce_unified_api`。测试把 `'weight_bias'` 轮换为 `[0.0, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L403)

<a id="rule-5a0effbdd3009"></a> `test_moe_reduction_allreduce_unified_api`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L401)

<a id="rule-73b872b8ffca3"></a> `test_moe_tensor_expert_parallel`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1010)

<a id="rule-5d77b0de81ccd"></a> `test_moe_tensor_expert_parallel`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1011)

<a id="rule-b86322b20032a"></a> `test_moe_tensor_expert_parallel`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1015)

<a id="rule-f02c49aab8617"></a> `test_moe_tensor_expert_parallel`。测试把 `'num_experts'` 轮换为 `EP_NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1012)

<a id="rule-9307afff82c31"></a> `test_moe_tensor_expert_parallel`。测试把 `'top_k'` 轮换为 `EP_TOP_K`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1013)

<a id="rule-36e1be55d876e"></a> `test_moe_tensor_expert_parallel`。测试把 `'tp_size'` 轮换为 `TP_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1014)

<a id="rule-2f94d5ceb7a99"></a> `test_moe_tensor_parallel`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L904)

<a id="rule-6093ae51093bc"></a> `test_moe_tensor_parallel`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L905)

<a id="rule-74e67ffa13cd0"></a> `test_moe_tensor_parallel`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L908)

<a id="rule-0f6f7ddeeab43"></a> `test_moe_tensor_parallel`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L906)

<a id="rule-c1d1a75f4c8a7"></a> `test_moe_tensor_parallel`。测试把 `'tp_size'` 轮换为 `TP_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L907)

<a id="rule-a56494aabd64b"></a> `test_moe_w4a8`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1906)

<a id="rule-7faa671ee3fe9"></a> `test_moe_w4a8`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1907)

<a id="rule-595cff7ec8d24"></a> `test_moe_w4a8`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1809)

<a id="rule-4dc57d9ee8a09"></a> `test_moe_w4a8`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1814)

<a id="rule-7150e65f2d8d7"></a> `test_moe_w4a8`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1810)

<a id="rule-b648ef1843961"></a> `test_moe_w4a8`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1813)

<a id="rule-aeafc3ebe028f"></a> `test_moe_w4a8`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1811)

<a id="rule-d54d38fe7549d"></a> `test_moe_w4a8`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1812)

<a id="rule-e134270030be4"></a> `test_moe_w4a8`。测试把 `'use_autotune'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1815)

<a id="rule-f191854d4171e"></a> `test_moe_w4a8_hopper_correctness`。测试把 `'batch_size,hidden_size,num_experts,top_k,intermediate_size'` 轮换为 `W4A8_CORRECTNESS_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L3008)

<a id="rule-c9d389d66c919"></a> `test_moe_w4a8_hopper_correctness`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L3013)

<a id="rule-dc4427d7a23a6"></a> `test_monkey_patched_sdpa_large_d_ffpa_paths_match_native`。测试把 `'case'` 轮换为 `['self', 'cross', 'causal', 'dropout', 'attn_mask']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_monkey_patch.py#L95)

<a id="rule-29c8511c486f0"></a> `test_monkey_patched_sdpa_large_d_ffpa_paths_match_native`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_monkey_patch.py#L92)

<a id="rule-ba168d7ff9744"></a> `test_monkey_patched_sdpa_small_d_fallback_matches_native`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_monkey_patch.py#L75)

<a id="rule-808da6f281cdc"></a> `test_mtp_fp32_state_pool`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1472)

<a id="rule-99994b33bbc34"></a> `test_mtp_fp32_state_pool`。测试把 `'cache_intermediate_states'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1469)

<a id="rule-e96fda1f3359e"></a> `test_mtp_fp32_state_pool`。测试把 `'seq_len'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1471)

<a id="rule-c6ab5a17766b5"></a> `test_mtp_fp32_state_pool`。测试把 `'use_separate_output_indices'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1470)

<a id="rule-04b8027e430dd"></a> `test_mtp_fp32_state_pool_non_contiguous`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1609)

<a id="rule-310fc06f9c1b5"></a> `test_mtp_fp32_state_pool_non_contiguous`。测试把 `'seq_len'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1608)

<a id="rule-dbb6d45166cf7"></a> `test_mtp_fp32_state_pool_non_contiguous`。测试把 `'stride_multiplier'` 轮换为 `[2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1607)

<a id="rule-44ac3ff445bd2"></a> `test_mtp_fp32_state_with_cache_and_state_update`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 8, 16, 32, 64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1270)

<a id="rule-9eef33f661117"></a> `test_mtp_fp32_state_with_cache_and_state_update`。测试把 `'dtype'` 轮换为 `['bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1271)

<a id="rule-4948c35b6990b"></a> `test_mtp_fp32_state_with_cache_and_state_update`。测试把 `'seq_len'` 轮换为 `[2, 3, 4, 5, 6, 7, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1269)

<a id="rule-6d354bb7a16f9"></a> `test_mtp_packed_qkv`。测试把 `'batch_size'` 轮换为 `[2, 8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L4105)

<a id="rule-1160b675c7b05"></a> `test_mtp_packed_qkv`。测试把 `'seq_len'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L4106)

<a id="rule-c9dfe1fad6b3d"></a> `test_multi_cta_reuses_dirty_cached_row_states_buffer_across_mode_transitions`。测试把 `'api_kind'` 轮换为 `['top_k', 'page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L268)

<a id="rule-8589853b138e2"></a> `test_multi_cta_reuses_dirty_cached_row_states_buffer_across_mode_transitions`。测试把 `('first_deterministic', 'second_deterministic')` 轮换为 `[(False, True), (True, False)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L269)

<a id="rule-2991e193fdd3a"></a> `test_mxfp4_moe_gemm_bias`。测试把 `'bias'` 轮换为 `['gemm2', 'gemm1', 'gemm1_and_gemm2']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L533)

<a id="rule-5357a8d33bef2"></a> `test_mxfp4_moe_gemm_bias`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L531)

<a id="rule-afcde0c4491ad"></a> `test_mxfp4_moe_gemm_bias`。测试把 `'intermediate_size'` 轮换为 `[2048, 1024, 768, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L532)

<a id="rule-0d41e050609f8"></a> `test_mxfp4_moe_gemm_bias`。测试把 `'num_tokens'` 轮换为 `[32, 768, 3072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L530)

<a id="rule-f20fc3ee91cbf"></a> `test_mxfp4_quantize_backend_parity`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L445)

<a id="rule-516d6b9120fcd"></a> `test_mxfp4_quantize_backend_parity`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L443)

<a id="rule-b7e73c4200863"></a> `test_mxfp4_quantize_backend_parity`。测试把 `'shape'` 轮换为 `MXFP4_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L444)

<a id="rule-fcf5dd63bcc81"></a> `test_mxfp4_quantize_layout_backend_parity`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L530)

<a id="rule-e0b8d462d2f2c"></a> `test_mxfp4_quantize_layout_backend_parity`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L527)

<a id="rule-84a469224b7c2"></a> `test_mxfp4_quantize_layout_backend_parity`。测试把 `'sf_layout'` 轮换为 `MXFP4_SF_LAYOUTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L529)

<a id="rule-bb15d54fb6022"></a> `test_mxfp4_quantize_layout_backend_parity`。测试把 `'shape'` 轮换为 `MXFP4_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L528)

<a id="rule-ad727d93a6a0f"></a> `test_mxfp4_quantize_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(device='cuda', M=64, K=128), dict(device='cuda', M=17, K=256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mxfp4_quantize_reference_correctness.py#L12)

<a id="rule-e267ef3cebe33"></a> `test_mxfp4_quantize_roundtrip`。测试把 `'backend'` 轮换为 `MXFP4_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L393)

<a id="rule-48c83f1974601"></a> `test_mxfp4_quantize_roundtrip`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L396)

<a id="rule-150df10987240"></a> `test_mxfp4_quantize_roundtrip`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L394)

<a id="rule-7123260965570"></a> `test_mxfp4_quantize_roundtrip`。测试把 `'shape'` 轮换为 `MXFP4_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L395)

<a id="rule-c1dae5d5339f9"></a> `test_mxfp8_block_scale_moe_relu2_non_gated`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L671)

<a id="rule-2fdfb84d43809"></a> `test_mxfp8_block_scale_moe_relu2_non_gated`。测试把 `'intermediate_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L672)

<a id="rule-69b7443d20d01"></a> `test_mxfp8_block_scale_moe_relu2_non_gated`。测试把 `'num_tokens'` 轮换为 `[1, 16, 64, 256, 1000, 4000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L670)

<a id="rule-3ca930ed2eb6d"></a> `test_mxfp8_block_scale_moe_relu2_non_gated`。测试把 `'zero_hidden_states'` 轮换为 `[pytest.param(True, id='ZeroHiddenStates'), pytest.param(False, id='RandomHiddenStates')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L673)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
