# PORTABLE · 输入与测试条件（95）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-47db92d7af550"></a> `test_topk_clusters_page_table_transform`。测试把 `'num_rows'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2630)

<a id="rule-77dbd2dc22662"></a> `test_topk_clusters_page_table_transform`。测试把 `'seq_len'` 轮换为 `[4096, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2631)

<a id="rule-402703257ac86"></a> `test_topk_clusters_ragged_transform`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2666)

<a id="rule-b1db834d3481d"></a> `test_topk_clusters_ragged_transform`。测试把 `'k'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2665)

<a id="rule-eb23164a4bb5d"></a> `test_topk_clusters_ragged_transform`。测试把 `'num_rows'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2663)

<a id="rule-be95d4fdb6633"></a> `test_topk_clusters_ragged_transform`。测试把 `'seq_len'` 轮换为 `[4096, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2664)

<a id="rule-3b90cf2a27259"></a> `test_topk_routing`。测试把 `'activation_type'` 轮换为 `[pytest.param(ActivationType.Swiglu, id='Swiglu'), pytest.param(ActivationType.Geglu, id='Geglu')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L409)

<a id="rule-bacd2af65be02"></a> `test_topk_routing`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L366)

<a id="rule-3829e5eed6b18"></a> `test_topk_routing`。测试把 `'intermediate_size'` 轮换为 `[384, 512, 768, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L367)

<a id="rule-4b286f4691c9c"></a> `test_topk_routing`。测试把 `'num_tokens'` 轮换为 `[8, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L365)

<a id="rule-2744264afc392"></a> `test_topk_routing`。测试把 `'routing_logits_dtype'` 轮换为 `[pytest.param(torch.float32, id='FP32_logits'), pytest.param(torch.bfloat16, id='BF16_logits')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L416)

<a id="rule-c1e90350d5924"></a> `test_topk_topp_softmax_matrix`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L186)

<a id="rule-6ce2aba0b4cbe"></a> `test_topk_topp_softmax_matrix`。测试把 `'max_topk,topk_val'` 轮换为 `[(32, 20), (64, 50)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L187)

<a id="rule-1b9db9d488a3f"></a> `test_topk_topp_softmax_matrix`。测试把 `'softmax_policy,topp_val'` 轮换为 `[(SoftmaxPolicy.NONE, 0.0), (SoftmaxPolicy.BEFORE_TOPK, 0.9), (SoftmaxPolicy.AFTER_TOPK, 0.9)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L188)

<a id="rule-8a0ab3b6602e0"></a> `test_triton_small_d_env_backward_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L138)

<a id="rule-9f0a28cf7bae9"></a> `test_trtllm_allreduce_fusion`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L466)

<a id="rule-98fc2e45d03a6"></a> `test_trtllm_allreduce_fusion`。测试把 `'hidden_dim'` 轮换为 `[1024, 2048, 4096, 7168, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L467)

<a id="rule-c5b1f3c911718"></a> `test_trtllm_allreduce_fusion`。测试把 `'legacy_api'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L468)

<a id="rule-66c90011838a0"></a> `test_trtllm_allreduce_fusion`。测试把 `'weight_bias'` 轮换为 `[0.0, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L469)

<a id="rule-c36e9f9ac3f20"></a> `test_trtllm_allreduce_fusion`。测试把 `'world_size'` 轮换为 `[2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L465)

<a id="rule-a157cedd5b5c2"></a> `test_trtllm_allreduce_fusion_gpu_offset`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L502)

<a id="rule-dab6e070e653c"></a> `test_trtllm_allreduce_fusion_gpu_offset`。测试把 `'legacy_api'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L503)

<a id="rule-d2609c2cb816e"></a> `test_trtllm_allreduce_fusion_gpu_offset`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L501)

<a id="rule-20398228b82fa"></a> `test_trtllm_allreduce_fusion_subgroup`。测试把 `'hidden_dim'` 轮换为 `[1024, 7168]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion_subgroup.py#L83)

<a id="rule-6d8126f48cba8"></a> `test_trtllm_allreduce_fusion_subgroup`。测试把 `'tp_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion_subgroup.py#L82)

<a id="rule-0f84b9972309f"></a> `test_trtllm_allreduce_fusion_subgroup`。测试把 `'use_unified_api'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion_subgroup.py#L84)

<a id="rule-3c90e274d41c2"></a> `test_trtllm_batch_decode`。测试把 `'backend'` 轮换为 `['trtllm-gen']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1080)

<a id="rule-4c0735906a599"></a> `test_trtllm_batch_decode`。测试把 `'backend'` 轮换为 `['xqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L28)

<a id="rule-e932e83d05680"></a> `test_trtllm_batch_decode`。测试把 `'enable_pdl'` 轮换为 `[True, False, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1121)

<a id="rule-d04e3a5929178"></a> `test_trtllm_batch_decode`。测试把 `'enable_pdl'` 轮换为 `[True, False, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L69)

<a id="rule-6c25932e97c0c"></a> `test_trtllm_batch_decode`。测试把 `'enable_sink'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1122)

<a id="rule-c7737568cd522"></a> `test_trtllm_batch_decode`。测试把 `'enable_sink'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L70)

<a id="rule-c3083dd9f5cf5"></a> `test_trtllm_batch_decode`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1124)

<a id="rule-359fc3345ad80"></a> `test_trtllm_batch_decode`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L72)

<a id="rule-2f65e39282528"></a> `test_trtllm_batch_decode`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1081)

<a id="rule-cbb9a2a7d0190"></a> `test_trtllm_batch_decode`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L29)

<a id="rule-e1e86c9137fac"></a> `test_trtllm_batch_decode`。测试把 `'max_in_kv_len'` 轮换为 `[110]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1123)

<a id="rule-07150358641b2"></a> `test_trtllm_batch_decode`。测试把 `'max_in_kv_len'` 轮换为 `[110]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L71)

<a id="rule-298548a84ecdf"></a> `test_trtllm_batch_decode`。测试把 `'non_contiguous_query'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1125)

<a id="rule-68cd0b0a2efad"></a> `test_trtllm_batch_decode`。测试把 `'non_contiguous_query'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L73)

<a id="rule-e68a30b0a7b9a"></a> `test_trtllm_batch_decode`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1126)

<a id="rule-9af5273ab7dbd"></a> `test_trtllm_batch_decode`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L74)

<a id="rule-e1f7598bf85af"></a> `test_trtllm_batch_decode`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1127)

<a id="rule-84acedd6e2281"></a> `test_trtllm_batch_decode`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L75)

<a id="rule-742824f6d5e6c"></a> `test_trtllm_batch_decode`。测试把 `'window_left'` 轮换为 `[-1, 127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1104)

<a id="rule-103c034566b17"></a> `test_trtllm_batch_decode`。测试把 `'window_left'` 轮换为 `[-1, 127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode_xqa.py#L52)

<a id="rule-27a8288e71d48"></a> `test_trtllm_batch_decode_bs1`。测试把 `'batch_size,q_len_per_req,page_size,num_kv_heads,head_grp_size'` 轮换为 `[(1, 1, 16, 8, 8), (1, 1, 32, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1203)

<a id="rule-390aa53d5929b"></a> `test_trtllm_batch_decode_bs1`。测试把 `'device_scale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1221)

<a id="rule-f5de0873f8f3b"></a> `test_trtllm_batch_decode_bs1`。测试把 `'enable_pdl'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1217)

<a id="rule-7dd6793858777"></a> `test_trtllm_batch_decode_bs1`。测试把 `'enable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1218)

<a id="rule-4dde434c692f5"></a> `test_trtllm_batch_decode_bs1`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1220)

<a id="rule-99f70b114bfa0"></a> `test_trtllm_batch_decode_bs1`。测试把 `'kv_layout'` 轮换为 `['HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1202)

<a id="rule-8b9405f2649bb"></a> `test_trtllm_batch_decode_bs1`。测试把 `'max_in_kv_len'` 轮换为 `[4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1219)

<a id="rule-5a4badf29b7b5"></a> `test_trtllm_batch_decode_bs1`。测试把 `'q_dtype,kv_dtype,o_dtype'` 轮换为 `[('fp8', 'fp8', 'fp8')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1211)

<a id="rule-d91488e098c40"></a> `test_trtllm_batch_decode_bs1`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1222)

<a id="rule-5919c12f246bf"></a> `test_trtllm_batch_decode_bs1`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1223)

<a id="rule-568f07f9ec261"></a> `test_trtllm_batch_decode_bs1`。测试把 `'window_left'` 轮换为 `[-1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1210)

<a id="rule-e08f1175db046"></a> `test_trtllm_batch_decode_dynamic_page_size_gqa`。测试把 `'page_size'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1411)

<a id="rule-5abe3a4234aa8"></a> `test_trtllm_batch_decode_dynamic_page_size_gqa`。测试把 `'q_len_per_req'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1412)

<a id="rule-eca02c2dbb754"></a> `test_trtllm_batch_decode_dynamic_page_size_gqa`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1414)

<a id="rule-85bafd68414b7"></a> `test_trtllm_batch_decode_dynamic_page_size_gqa`。测试把 `'window_left'` 轮换为 `[-1, 127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1413)

<a id="rule-ac7db8a28aca0"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'device_scale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1296)

<a id="rule-5426805f6a4ef"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'enable_pdl'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1292)

<a id="rule-53c23ae2db105"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'enable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1293)

<a id="rule-0a8792ce3edcb"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'head_dim'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1295)

<a id="rule-7e30c211cff57"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'kv_layout'` 轮换为 `['HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1266)

<a id="rule-ec4a20738d9f1"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'max_in_kv_len'` 轮换为 `[110]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1294)

<a id="rule-46809994b2ce0"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1297)

<a id="rule-cbcaa24813d35"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1298)

<a id="rule-ceb0220cc62cb"></a> `test_trtllm_batch_decode_head_dim_256`。测试把 `'window_left'` 轮换为 `[-1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1280)

<a id="rule-fa3d06228a1d1"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'batch_size,q_len_per_req,page_size,num_kv_heads,head_grp_size'` 轮换为 `[(4, 1, 16, 2, 1), (4, 1, 32, 2, 5), (4, 3, 64, 4, 1), (128, 3, 16, 4, 8), (1, 6, 64, 2, 8), (4, 8, 64, 2, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1443)

<a id="rule-139b74216b8d8"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'device_scale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1468)

<a id="rule-b5251ea6c67df"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'enable_pdl'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1464)

<a id="rule-b95370bd52696"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'enable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1465)

<a id="rule-6baf669996d03"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'head_dim'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1467)

<a id="rule-efe68e6189eda"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'kv_layout'` 轮换为 `['HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1442)

<a id="rule-0f9b6a0161db1"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'max_in_kv_len'` 轮换为 `[110, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1466)

<a id="rule-c723ac1356691"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'q_dtype,kv_dtype,o_dtype'` 轮换为 `[('bf16', 'bf16', 'bf16'), ('fp16', 'fp16', 'fp16'), ('fp8', 'fp8', 'fp8'), ('fp8', 'fp8', 'bf16')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1455)

<a id="rule-0725e4b4c2204"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1469)

<a id="rule-19f9cb1c39125"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1470)

<a id="rule-5ebcb662c3bb6"></a> `test_trtllm_batch_decode_head_dim_512`。测试把 `'window_left'` 轮换为 `[-1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1454)

<a id="rule-bccd1f3130d92"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'batch_size,q_len_per_req,page_size,num_kv_heads,head_grp_size'` 轮换为 `[(1, 1, 16, 2, 1), (1, 1, 32, 2, 5), (1, 3, 64, 2, 1), (1, 4, 64, 4, 1), (32, 4, 16, 2, 8), (32, 8, 16, 2, 8), (32, 16, 16, 2, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1342)

<a id="rule-e0b67649a28f9"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'device_scale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1366)

<a id="rule-d93259cb560b8"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'enable_pdl'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1362)

<a id="rule-a15e7dff19af2"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'enable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1363)

<a id="rule-a864acd97996e"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1365)

<a id="rule-46f909328a9e3"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'kv_layout'` 轮换为 `['HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1341)

<a id="rule-519aed484f730"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'max_in_kv_len'` 轮换为 `[4096, 8192, 16384, 32768, 65536, 131072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1364)

<a id="rule-e6ca240a26a44"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'q_dtype,kv_dtype,o_dtype'` 轮换为 `[('bf16', 'bf16', 'bf16'), ('fp8', 'fp8', 'fp8')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1355)

<a id="rule-50f154a2dcf68"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'skips_softmax'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1367)

<a id="rule-a40ce090a614e"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1368)

<a id="rule-8fc99f7257724"></a> `test_trtllm_batch_decode_long_sequence_length`。测试把 `'window_left'` 轮换为 `[-1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1354)

<a id="rule-22ed5fb628f1c"></a> `test_trtllm_batch_decode_lse_contract`。测试把 `'provide_lse'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1177)

<a id="rule-1adf7610aaff2"></a> `test_trtllm_batch_decode_lse_contract`。测试把 `'return_lse'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1176)

<a id="rule-6cfb2489a4a9f"></a> `test_trtllm_batch_decode_mla`。测试把 `'backend'` 轮换为 `['trtllm-gen', 'xqa', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L972)

<a id="rule-e143cc4b3f1e9"></a> `test_trtllm_batch_decode_mla`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 16, 32, 64, 128, 256, 512, 768, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L960)

<a id="rule-02e38348c182a"></a> `test_trtllm_batch_decode_mla`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L965)

<a id="rule-4b3f7852b721a"></a> `test_trtllm_batch_decode_mla`。测试把 `'dynamic_scale'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L970)

<a id="rule-d712a6829c3d9"></a> `test_trtllm_batch_decode_mla`。测试把 `'enable_pdl'` 轮换为 `[True, False, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L971)

<a id="rule-8daa7260c2632"></a> `test_trtllm_batch_decode_mla`。测试把 `'layer_dimensions'` 轮换为 `supported_mla_layer_dimensions`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L956)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
