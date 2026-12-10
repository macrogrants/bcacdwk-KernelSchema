# PORTABLE · 内核配置如何取值（129）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d1d639f87dc64"></a> `test_search_cache_preserving_leading_dims_hits_while_flattened_misses`。坐标布局 `flattened_layout_shapes` 取 `(torch.Size([m * n]),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L264)

<a id="rule-5a1daf8fb35c7"></a> `test_search_cache_preserving_leading_dims_hits_while_flattened_misses`。坐标布局 `preserve_layout_inputs` 取 `[torch.empty((m, n), dtype=torch.float32)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L261)

<a id="rule-af393ac04adda"></a> `test_single_decode_mask`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L69)

<a id="rule-4aaf191dae248"></a> `test_single_prefill_with_kv_cache`。缩放项 `sm_scale` 取 `1.0 / head_dim_qk ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L184)

<a id="rule-5c7e0ebe9ac29"></a> `test_single_prefill_with_kv_cache_nvfp4`。几何形状 `kv_shape` 取 `(kv_len, num_kv_heads, head_dim // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L138)

<a id="rule-fc438ff5cf680"></a> `test_sm90_tma_non_aligned_seqlen_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L203)

<a id="rule-2e2f46fc42247"></a> `test_sm90_tma_persist_dkdv_causal_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L173)

<a id="rule-8c5f221e56334"></a> `test_sm90_tma_split_launch_matches_fused`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L273)

<a id="rule-3b6a0955d1b45"></a> `test_sm90_tma_split_launch_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L237)

<a id="rule-d5e85ad11ee9a"></a> `test_sm_constraint_gemm`。数据类型 `out_dtype` 取 `dtype if dtype != torch.float8_e4m3fn else torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L39)

<a id="rule-56b6e0354cb58"></a> `test_softmax`。分支 `temperature_arr`。缩放项 `logits_scaled` 取 `logits / temperature_arr.unsqueeze(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L69)

<a id="rule-b78f5a6c56f09"></a> `test_softmax`。分支 `非（temperature_arr）`。缩放项 `logits_scaled` 取 `logits / temperature`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L72)

<a id="rule-2954b6ba8ffcb"></a> `test_spec_decode_all_padded`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L2002)

<a id="rule-18de7fe131829"></a> `test_spec_decode_batched_auto_ssi`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L2233)

<a id="rule-327109e145e36"></a> `test_spec_decode_batched_vs_cuseqlens`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L2161)

<a id="rule-2228ca65d04c4"></a> `test_spec_decode_nat_with_padding`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L1682)

<a id="rule-a005d2107ea4e"></a> `test_spec_decode_non_compact_state`。步幅 `compact_stride` 取 `HV * D * D`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L1931)

<a id="rule-14c5267ae8273"></a> `test_spec_decode_non_compact_state`。步幅 `padded_stride` 取 `compact_stride + PADDING`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L1933)

<a id="rule-328dd409e9cdb"></a> `test_spec_decode_padded_cuda_graph`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L1262)

<a id="rule-89e897aed16a4"></a> `test_standard_decode_state_indices_update_pool`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L457)

<a id="rule-67a920f283313"></a> `test_state_writeback_non_identity`。缩放项 `decay_scales` 取 `0.3 * torch.arange(H, device='cuda', dtype=torch.float32) / H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L194)

<a id="rule-0b92b2e4b1ad0"></a> `test_state_writeback_non_identity`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L193)

<a id="rule-e9a138773672a"></a> `test_striped_to_blocked`。线程数 `num_threads` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L52)

<a id="rule-fdf2ea0489341"></a> `test_striped_to_blocked_user_defined_type`。线程数 `num_threads` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L183)

<a id="rule-c8d8d026fa9e8"></a> `test_striped_to_blocked_user_defined_type.kernel`。块配置 `blocked_idx_of_complex_item` 取 `tid * items_per_thread + i`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L220)

<a id="rule-410a3e1975bb5"></a> `test_striped_to_blocked_user_defined_type.kernel`。块配置 `total_complex_items_in_block` 取 `num_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_exchange.py#L206)

<a id="rule-fb741937909b0"></a> `test_t1_cu_seqlens_all_padded`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L2092)

<a id="rule-4e76520d98402"></a> `test_triton_small_d_env_backward_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L146)

<a id="rule-6907c6ae40430"></a> `test_trtllm_batch_context_reference_correctness`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_trtllm_batch_context_reference_correctness.py#L65)

<a id="rule-64f8daa7586bd"></a> `test_trtllm_batch_decode_mla_preallocated_out`。几何形状 `expected_shape` 取 `(batch_size, q_len_per_request, num_heads, kv_lora_rank)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1180)

<a id="rule-fcc9908c15e46"></a> `test_trtllm_batch_decode_mla_preallocated_out`。缩放项 `bmm1_scale` 取 `1.0 / head_dim_qk ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1163)

<a id="rule-2c8bb5c2996c8"></a> `test_trtllm_batch_decode_mla_reference_correctness`。缩放项 `bmm1_scale` 取 `1.0 / math.sqrt(D_qk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_trtllm_batch_decode_mla_reference_correctness.py#L52)

<a id="rule-b1dfdf6d97198"></a> `test_trtllm_batch_decode_reference_correctness`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_trtllm_batch_decode_reference_correctness.py#L63)

<a id="rule-a5b9cc39a9352"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。块配置 `max_num_blocks` 取 `(actual_max_kv_len + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1383)

<a id="rule-a766d3c7c5080"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。块配置 `num_blocks_needed` 取 `(kv_seq_lens[i].item() + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1402)

<a id="rule-5498bd90b4980"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1380)

<a id="rule-388265c51d562"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1088)

<a id="rule-40c51327a3127"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。块配置 `block_tables` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1219)

<a id="rule-a30eeb409efb3"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。缩放项 `bmm2_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1276)

<a id="rule-fbfcef340cf2a"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1218)

<a id="rule-85b255468696c"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。分支 `非（input_layout == 'SEPARATE_Q_K_V'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；input_layout == 'Q_PAGED_KV_NHD'`。块配置 `max_num_blocks` 取 `(max_kv_len + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1244)

<a id="rule-d7a6460cc8bf2"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。分支 `非（input_layout == 'SEPARATE_Q_K_V'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；input_layout == 'Q_PAGED_KV_NHD'`。块配置 `num_blocks_needed` 取 `(seq_lens[i].item() + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1265)

<a id="rule-cc282929fde67"></a> `test_trtllm_gen_bf16_routed_fused_moe`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L471)

<a id="rule-5071d3c1a6ce4"></a> `test_trtllm_gen_fp8_mxfp8_routed_activation_parity`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L714)

<a id="rule-c55d71b239ac6"></a> `test_trtllm_gen_fp8_mxfp8_routed_activation_parity`。缩放项 `gemm1_scales_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L717)

<a id="rule-998f24ac9d9b0"></a> `test_trtllm_gen_fp8_mxfp8_routed_activation_parity`。缩放项 `gemm2_scales_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L719)

<a id="rule-83b7e71c6861f"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。几何形状 `g1_scale_shape` 取 `(num_experts, 2 * intermediate_size, hidden_size // 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L597)

<a id="rule-650dd162828f4"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。几何形状 `g1_shape` 取 `(num_experts, 2 * intermediate_size, hidden_size // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L593)

<a id="rule-2f8dce62a76dc"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。几何形状 `g2_scale_shape` 取 `(num_experts, hidden_size, intermediate_size // 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L598)

<a id="rule-99325b59ff11a"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。几何形状 `g2_shape` 取 `(num_experts, hidden_size, intermediate_size // 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L594)

<a id="rule-54f3ed29dcac5"></a> `test_trtllm_gen_prefill`。缩放项 `bmm2_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L813)

<a id="rule-8b609c0c410f2"></a> `test_trtllm_gen_prefill`。缩放项 `skip_softmax_threshold_scale_factor` 取 `1e-30 if skips_softmax else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L816)

<a id="rule-a8c8eb34e6cb1"></a> `test_trtllm_gen_prefill_fp8`。缩放项 `(scale_q, scale_k, scale_v)` 取 `(0.05, 0.04, 0.06)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L905)

<a id="rule-c53ac19537465"></a> `test_trtllm_gen_prefill_fp8`。缩放项 `bmm1_scale` 取 `scale_q * scale_k * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L986)

<a id="rule-cbb8793ee8970"></a> `test_trtllm_gen_prefill_fp8`。缩放项 `scale` 取 `1.0 / head_dim_qk ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L985)

<a id="rule-6c24a06c13ce7"></a> `test_trtllm_gen_prefill_fp8`。缩放项 `skip_softmax_threshold_scale_factor` 取 `1e-30 if skips_softmax else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L990)

<a id="rule-d32785629f082"></a> `test_trtllm_gen_prefill_glm5`。缩放项 `skip_softmax_threshold_scale_factor` 取 `1e-30 if skips_softmax else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1184)

<a id="rule-d69b5c362c65d"></a> `test_trtllm_gen_routed_fused_moe`。分支 `quant_mode == 'NvFP4xNvFP4'`。缩放项 `hidden_states_global_scale` 取 `1.0 / 448.0 / 6.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L104)

<a id="rule-b588e4ca1a069"></a> `test_trtllm_gen_routed_fused_moe`。分支 `quant_mode == 'NvFP4xNvFP4'`。缩放项 `w13_global_scale` 取 `1.0 / 448.0 / 6.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L146)

<a id="rule-a9baadde13df3"></a> `test_trtllm_gen_routed_fused_moe`。分支 `quant_mode == 'NvFP4xNvFP4'`。缩放项 `w2_global_scale` 取 `1.0 / 448.0 / 6.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L147)

<a id="rule-8c05892f63bcf"></a> `test_trtllm_gen_routed_fused_moe`。分支 `非（quant_mode == 'NvFP4xNvFP4'）`。缩放项 `w13_global_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L161)

<a id="rule-eae4764c5f3b8"></a> `test_trtllm_gen_routed_fused_moe`。分支 `非（quant_mode == 'NvFP4xNvFP4'）`。缩放项 `w2_global_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L162)

<a id="rule-3c7b9e19e834a"></a> `test_trtllm_gen_routed_fused_moe`。分支 `非（quant_mode == 'NvFP4xNvFP4'）；quant_mode == 'MxFP4xMxFP8'`。缩放项 `hidden_states_global_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L110)

<a id="rule-66d5d7a9cbee5"></a> `test_trtllm_gen_routed_fused_moe`。分支 `非（quant_mode == 'NvFP4xNvFP4'）；非（quant_mode == 'MxFP4xMxFP8'）`。缩放项 `hidden_states_global_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L113)

<a id="rule-14c486950f74b"></a> `test_trtllm_gen_routed_fused_moe`。分支 `非（quant_mode == 'NvFP4xNvFP4'）；非（quant_mode == 'MxFP4xMxFP8'）`。缩放项 `hidden_states_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L112)

<a id="rule-bb4e8c37f7f89"></a> `test_trtllm_ragged_dit_qk_bf16_v_fp8`。缩放项 `scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L247)

<a id="rule-47f95f314f708"></a> `test_trtllm_ragged_dit_qkv_fp8`。缩放项 `bmm1_scale` 取 `scale * q_inv_scale * k_inv_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L156)

<a id="rule-20fb6b42d246b"></a> `test_trtllm_ragged_dit_qkv_fp8`。缩放项 `scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L155)

<a id="rule-8e821a17b1eff"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。缩放项 `bmm1_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L358)

<a id="rule-1e95f10d37f4e"></a> `test_trtllm_ragged_dit_sage_qk_int8_v_fp8`。缩放项 `scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L353)

<a id="rule-518bbc13b6029"></a> `test_unified_moe_fuzz`。几何形状 `out_shape` 取 `(cfg.num_tokens, cfg.hidden)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe_fuzz.py#L572)

<a id="rule-eb17fffbac645"></a> `test_verify_kernel_mtp`。缩放项 `scale_val` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1246)

<a id="rule-fc6c9f55d46ac"></a> `test_vllm_padded_cuda_graph`。缩放项 `scale` 取 `1.0 / D ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L592)

<a id="rule-e5c27c2838a51"></a> `test_vs_fla`。MMA 组织 `g_gamma` 取 `-(8 / H * 0.5) * torch.arange(H, device='cuda', dtype=torch.float32)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L201)

<a id="rule-91f5914705510"></a> `test_vs_fla`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L200)

<a id="rule-fe7e21124611f"></a> `test_warp_exclusive_sum`。尺寸 `tile_size` 取 `32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_scan_api.py#L29)

<a id="rule-4a97e5c6508dc"></a> `test_warp_merge_sort`。tile 配置 `items_per_tile` 取 `32 * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L36)

<a id="rule-c425e018d86bd"></a> `test_warp_merge_sort`。尺寸 `tile_size` 取 `32 * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort_api.py#L42)

<a id="rule-38e3fe92e62c7"></a> `test_warp_merge_sort`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort_api.py#L19)

<a id="rule-0173e7d4e38be"></a> `test_warp_merge_sort_multiple_warps`。tile 配置 `items_per_tile` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L60)

<a id="rule-8d4efd0b727f6"></a> `test_warp_merge_sort_multiple_warps`。warp 配置 `warp_offset` 取 `wid * warp_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L89)

<a id="rule-600bb361fabfa"></a> `test_warp_merge_sort_multiple_warps`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L57)

<a id="rule-83ea6e088d6bd"></a> `test_warp_merge_sort_multiple_warps`。线程数 `block_threads` 取 `1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L58)

<a id="rule-eb9c4e2cf3856"></a> `test_warp_merge_sort_multiple_warps`。线程数 `warp_threads` 取 `32`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L59)

<a id="rule-5ea6e5c398e70"></a> `test_warp_merge_sort_multiple_warps.kernel`。warp 配置 `warp_offset` 取 `wid * warp_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_warp_merge_sort.py#L72)

<a id="rule-6cf2b043570dc"></a> `test_xqa`。缩放项 `rcp_out_scale` 取 `4.0 if use_fp8_output else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L343)

<a id="rule-0384fc32600a2"></a> `test_xqa_batch_decode_mla_reference_correctness`。缩放项 `bmm1_scale` 取 `1.0 / math.sqrt(D_qk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_xqa_batch_decode_mla_reference_correctness.py#L57)

<a id="rule-3b07d3162e94e"></a> `test_xqa_batch_decode_reference_correctness`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_xqa_batch_decode_reference_correctness.py#L61)

<a id="rule-764dbbdc78646"></a> `test_xqa_mla_batch_decode`。块配置 `block_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L71)

<a id="rule-16764026486e1"></a> `test_xqa_mla_batch_decode`。块配置 `block_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L77)

<a id="rule-489972d124d65"></a> `test_xqa_mla_batch_decode`。块配置 `blocks_per_seq` 取 `(seq_lens_tensor + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L61)

<a id="rule-1844fb56e5cf6"></a> `test_xqa_mla_batch_decode`。块配置 `num_blocks_per_seq` 取 `(max_seq_len + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L52)

<a id="rule-d3f21b7e99ed3"></a> `test_xqa_mla_batch_decode`。块配置 `num_blocks` 取 `num_blocks_per_seq * batch_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L53)

<a id="rule-4b957cdef5cd2"></a> `test_xqa_mla_batch_decode`。缩放项 `sm_scale` 取 `scale / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L121)

<a id="rule-859096e11d192"></a> `test_xqa_mla_batch_decode_bf16`。块配置 `block_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L85)

<a id="rule-ff228b4281db2"></a> `test_xqa_mla_batch_decode_bf16`。块配置 `blocks_per_seq` 取 `(seq_lens_tensor + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L76)

<a id="rule-3d8329bf60ab0"></a> `test_xqa_mla_batch_decode_bf16`。块配置 `num_blocks_per_seq` 取 `(max_seq_len + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L68)

<a id="rule-d7b34ed427a58"></a> `test_xqa_mla_batch_decode_bf16`。块配置 `num_blocks` 取 `num_blocks_per_seq * batch_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L69)

<a id="rule-7205380d1ec53"></a> `test_xqa_mla_batch_decode_bf16`。缩放项 `sm_scale` 取 `scale / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L128)

<a id="rule-d3c6f897cd7bd"></a> `test_zero_decay`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L164)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
