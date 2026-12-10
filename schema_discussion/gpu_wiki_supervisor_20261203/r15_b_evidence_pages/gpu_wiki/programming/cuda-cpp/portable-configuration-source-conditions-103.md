# PORTABLE · 内核配置如何取值（103）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ed5b5a5b8fa30"></a> `basic_test_single_dim`。块配置 `block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L29)

<a id="rule-4ba4d3e5f3ca1"></a> `bench_all_layouts`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L1165)

<a id="rule-4a947abbcfb5c"></a> `bench_comparison`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L531)

<a id="rule-8f410f3bea54e"></a> `bench_comparison_pretranspose`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L636)

<a id="rule-7a720caee4b70"></a> `bench_cp`。缩放项 `(scale, lower_bound)` 取 `(inputs['scale'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_intracard_cp.py#L191)

<a id="rule-eb93fc6cf64c2"></a> `bench_cutlass`。缩放项 `quant_scales` 取 `[a1_gs, w1_sf_local.view(torch.int32), 1.0 / (a1_gs * w1_gs_local), a2_gs, w2_sf_local.view(torch.int32), 1.0 / (a2_gs * w2_gs_local)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_moe_deepseek.py#L426)

<a id="rule-b20a917aa68de"></a> `bench_cutlass_fused_moe`。块配置 `quant_blocksize` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_cutlass_fused_moe.py#L80)

<a id="rule-e1e4e25f4283b"></a> `bench_cutlass_fused_moe`。缩放项 `quant_scales` 取 `[a1_gs, w1_blockscale.view(torch.int32), 1.0 / (a1_gs * w1_gs), a2_gs, w2_blockscale.view(torch.int32), 1.0 / (a2_gs * w2_gs)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_cutlass_fused_moe.py#L136)

<a id="rule-b6a6f2f3b5035"></a> `bench_deepseek_mla_decode`。缩放项 `sm_scale` 取 `1.0 / (head_dim_ckv + head_dim_kpe) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_deepseek_mla.py#L40)

<a id="rule-c4e5b7b5c8db7"></a> `bench_fixed`。缩放项 `(scale, init_state, lower_bound)` 取 `(inputs['scale'], inputs['init_state'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L157)

<a id="rule-f1a3bd80a9e6e"></a> `bench_fixed`。缩放项 `(scale, init_state, lower_bound)` 取 `(inputs['scale'], inputs['init_state'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fused_fwd.py#L164)

<a id="rule-94f3785f37ade"></a> `bench_fixed`。缩放项 `(scale, init_state, lower_bound)` 取 `(inputs['scale'], inputs['init_state'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fwd_bwd_e2e.py#L223)

<a id="rule-e0fa5106fde44"></a> `bench_gdn_decode`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L288)

<a id="rule-972a837109cee"></a> `bench_gdn_decode_bf16_state`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L1670)

<a id="rule-d2bed57ac3f7b"></a> `bench_gdn_mtp`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L438)

<a id="rule-0e5b601cf490c"></a> `bench_kineto`。分支 `num_kernels_per_period > 1`。数量 `num_kernel_patterns` 取 `len(durations) // num_kernels_per_period`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/utils.py#L270)

<a id="rule-f17934e276fd8"></a> `bench_mm_fp8`。缩放项 `global_scale` 取 `input_inv_s * mat2_inv_s`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mm_fp8.py#L50)

<a id="rule-05ca4b77c0579"></a> `bench_mtp_comparison`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_gdn_decode.py#L743)

<a id="rule-51d2955205e40"></a> `bench_non_varlen`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_fwd_o.py#L87)

<a id="rule-2fcc9dc9cffc5"></a> `bench_recurrent_kda`。缩放项 `scale` 取 `1.0 / head_size ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_recurrent_kda.py#L181)

<a id="rule-0f15657fef438"></a> `bench_trtllm_fmha_wrapper`。几何形状 `kv_cache_shape` 取 `(num_blocks, 2, num_kv_heads, page_size, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L116)

<a id="rule-540c8e385ac3a"></a> `bench_trtllm_fmha_wrapper`。块配置 `blocks_per_seq` 取 `(seq_lens_tensor + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L145)

<a id="rule-7fdd066050f91"></a> `bench_trtllm_fmha_wrapper`。块配置 `num_blocks` 取 `(num_tokens + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L93)

<a id="rule-a4a18874a6536"></a> `bench_trtllm_fmha_wrapper`。数据类型 `dtype_map` 取 `{'half': torch.float16, 'bf16': torch.bfloat16, 'fp8': torch.float8_e4m3fn}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L95)

<a id="rule-70c38a5907d32"></a> `bench_trtllm_fmha_wrapper`。缩放项 `k_scale_val` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L121)

<a id="rule-79c503ac4e885"></a> `bench_trtllm_fmha_wrapper`。缩放项 `v_scale_val` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L122)

<a id="rule-e388c91da8f91"></a> `bench_trtllm_fmha_wrapper`。分支 `kv_cache_dtype == 'nvfp4'；q.dtype != torch.float8_e4m3fn`。缩放项 `k_scale_val` 取 `q_inv_scale.item() if isinstance(q_inv_scale, torch.Tensor) else q_inv_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L127)

<a id="rule-ce91ab9d15b25"></a> `bench_trtllm_fmha_wrapper`。分支 `kv_cache_dtype == 'nvfp4'；非（q.dtype != torch.float8_e4m3fn）`。缩放项 `k_scale_val` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_fmha.py#L133)

<a id="rule-a1e667d1611d6"></a> `bench_trtllm_gen_fused_moe_autotuner_fp4`。分支 `quant_mode == 'NvFP4xNvFP4'`。缩放项 `hidden_states_global_scale` 取 `1.0 / 448.0 / 6.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_fused_moe_autotuner.py#L352)

<a id="rule-8744b0b1b39d6"></a> `bench_trtllm_gen_fused_moe_autotuner_fp4`。分支 `非（quant_mode == 'NvFP4xNvFP4'）`。缩放项 `hidden_states_global_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_fused_moe_autotuner.py#L370)

<a id="rule-91d1c735d2ed7"></a> `bench_trtllm_gen_fused_moe_autotuner_fp4`。分支 `非（quant_mode == 'NvFP4xNvFP4'）；非（quant_mode == 'MxFP4xMxFP8'）`。缩放项 `hidden_states_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_fused_moe_autotuner.py#L429)

<a id="rule-2e9be250e321f"></a> `bench_trtllm_gen_fused_moe_autotuner_fp8`。缩放项 `scale_vec_size` 取 `128 if quant_mode == 'Fp8-Block' else 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_fused_moe_autotuner.py#L150)

<a id="rule-6988a48372d32"></a> `bench_trtllm_mla`。块配置 `block_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_mla.py#L60)

<a id="rule-6f012f0538fb7"></a> `bench_trtllm_mla`。块配置 `block_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_mla.py#L66)

<a id="rule-00c7038fb86eb"></a> `bench_trtllm_mla`。块配置 `blocks_per_seq` 取 `(seq_lens_tensor + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_mla.py#L50)

<a id="rule-e710e0a99aba5"></a> `bench_trtllm_mla`。块配置 `num_blocks` 取 `(num_tokens + page_size - 1) // page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_trtllm_gen_mla.py#L42)

<a id="rule-e60d222d9f4ea"></a> `bench_variable_block_sparse_attention`。块配置 `block_col_sz[-1]` 取 `seq_len - seq_len // num_blocks_col * (num_blocks_col - 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_block_sparse_attention.py#L53)

<a id="rule-7846fdf4444a6"></a> `bench_variable_block_sparse_attention`。块配置 `block_col_sz` 取 `torch.ones(num_blocks_col, dtype=torch.int32) * (seq_len // num_blocks_col)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_block_sparse_attention.py#L50)

<a id="rule-71e1106d02a99"></a> `bench_variable_block_sparse_attention`。块配置 `block_row_sz[-1]` 取 `seq_len - seq_len // num_blocks_row * (num_blocks_row - 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_block_sparse_attention.py#L47)

<a id="rule-c43f4eb393781"></a> `bench_variable_block_sparse_attention`。块配置 `block_row_sz` 取 `torch.ones(num_blocks_row, dtype=torch.int32) * (seq_len // num_blocks_row)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_block_sparse_attention.py#L44)

<a id="rule-935bbb554efaf"></a> `bench_varlen`。缩放项 `(scale, init_state, lower_bound)` 取 `(inputs['scale'], inputs['init_state'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L242)

<a id="rule-7206c3d3af23b"></a> `bench_varlen`。缩放项 `(scale, init_state, lower_bound)` 取 `(inputs['scale'], inputs['init_state'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fused_fwd.py#L255)

<a id="rule-afede05fd8e2e"></a> `bench_varlen`。缩放项 `(scale, init_state, lower_bound)` 取 `(inputs['scale'], inputs['init_state'], inputs['lower_bound'])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fwd_bwd_e2e.py#L349)

<a id="rule-df72b2a56de69"></a> `bench_varlen`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_fwd_o.py#L215)

<a id="rule-cf92b1de876d5"></a> `bench_warp_reduce`。块配置 `block_size` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/benchmarks/coop/bench_warp_reduce.py#L43)

<a id="rule-854ba6d59c974"></a> `benchmark_shape`。缩放项 `scale` 取 `1.0 / 256.0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/route_gemm/benchmark_gemm_bf16xfp32.py#L203)

<a id="rule-ad5fc1af193a7"></a> `bgmv_moe`。步幅 `lora_stride_a` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/bgmv_moe.py#L215)

<a id="rule-ab6036af4c0c8"></a> `bgmv_moe`。步幅 `lora_stride_b` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/bgmv_moe.py#L233)

<a id="rule-7516b6f43e4b3"></a> `block_sparse_pairs`。块配置 `block_start` 取 `q_idx // BLOCK_SIZE_K * BLOCK_SIZE_K`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L521)

<a id="rule-695064b1b0628"></a> `blockwise_cp_delta_rule_pre`。块配置 `block_transfer_HKK` 取 `torch.exp(block_gamma_H11) * eye_HKK - matmul(k_decay_HSK.transpose(-2, -1).to(kv_dtype), w_HSK.to(kv_dtype))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/reference_delta_rule.py#L481)

<a id="rule-1372862f24077"></a> `blockwise_cp_delta_rule_pre_transposed`。块配置 `block_state_t_HKV` 取 `-block_gamma_H11 * matmul(matmul(v_inv_HDS, t_HSS), k_HSD)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/reference_delta_rule.py#L620)

<a id="rule-4d2a9d0081ac1"></a> `blockwise_cp_delta_rule_pre_transposed`。块配置 `block_transfer_t_HKK` 取 `block_gamma_H11 * eye_HKK + block_gamma_H11 * matmul(matmul(kt_HDS, t_HSS), k_HSD)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/reference_delta_rule.py#L621)

<a id="rule-02f786a3e62ab"></a> `blockwise_cp_delta_rule_pre_transposed`。块配置 `num_blocks` 取 `(chunk_len + block_size - 1) // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/reference_delta_rule.py#L576)

<a id="rule-3e0d75fcf9128"></a> `blockwise_linear_attention`。分支 `非（(decay_factor == 1.0).all()）`。块配置 `block_decay` 取 `decay_factor ** valid_len`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/reference_delta_rule.py#L241)

<a id="rule-fa395cca46ad1"></a> `bmm_bf16`。几何形状 `expected_shape` 取 `(A.shape[0], A.shape[1], B.shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L808)

<a id="rule-1aee3a629b578"></a> `build_block_ids`。块配置 `nblocks` 取 `(kv_lens + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/benchmark/attention_decode/bench_attention_decode_fp8.py#L118)

<a id="rule-46ac9a3208340"></a> `build_block_sparse_compile_tensors`。几何形状 `count_shape` 取 `(case.batch, 1, num_m_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L430)

<a id="rule-29d457099094b"></a> `build_block_sparse_compile_tensors`。几何形状 `index_shape` 取 `(*count_shape, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L431)

<a id="rule-c5bd06433eea2"></a> `build_cudnn_bf16_fp4_graph`。几何形状 `a_shape` 取 `(batch, m, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L127)

<a id="rule-7e3bdc2f6caa2"></a> `build_cudnn_bf16_fp4_graph`。几何形状 `b_shape` 取 `(batch, k, n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L130)

<a id="rule-1d0b03440b185"></a> `build_cudnn_bf16_fp4_graph`。步幅 `a_stride` 取 `(m * k, k, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L128)

<a id="rule-781ad17f3e145"></a> `build_cudnn_bf16_fp4_graph`。步幅 `b_stride` 取 `(k * n, 1, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L131)

<a id="rule-158d23ad7d897"></a> `build_cudnn_bf16_fp4_graph`。缩放项 `scale_type` 取 `cudnn.data_type.FP8_E4M3 if use_nvfp4 else cudnn.data_type.FP8_E8M0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L125)

<a id="rule-7858497747bce"></a> `build_cudnn_bf16_fp4_graph_override_shape`。几何形状 `a_shape` 取 `[batch, cache_m, k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L192)

<a id="rule-fc1d3c9b22400"></a> `build_cudnn_bf16_fp4_graph_override_shape`。几何形状 `b_shape` 取 `[batch, k, n]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L194)

<a id="rule-b210e2f0cef54"></a> `build_cudnn_bf16_fp4_graph_override_shape`。步幅 `a_stride` 取 `[cache_m * k, k, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L193)

<a id="rule-32193208c82e0"></a> `build_cudnn_bf16_fp4_graph_override_shape`。步幅 `b_stride` 取 `[k * n, 1, k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L195)

<a id="rule-416fcb82bc44f"></a> `build_cudnn_bf16_fp4_graph_override_shape`。缩放项 `scale_type` 取 `cudnn.data_type.FP8_E4M3 if use_nvfp4 else cudnn.data_type.FP8_E8M0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cudnn.py#L190)

<a id="rule-ed458e3496ec8"></a> `build_cudnn_gemm_bf16_graph_override_shape`。几何形状 `a_shape` 取 `(batch, cache_m, k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3579)

<a id="rule-111b1f2120f42"></a> `build_cudnn_gemm_bf16_graph_override_shape`。几何形状 `b_shape` 取 `(batch, k, n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3581)

<a id="rule-043eab05289c0"></a> `build_cudnn_gemm_bf16_graph_override_shape`。几何形状 `bias_shape` 取 `(1, 1, n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3583)

<a id="rule-6075ca8ece02a"></a> `build_cudnn_gemm_bf16_graph_override_shape`。步幅 `a_stride` 取 `(cache_m * k, k, 1) if is_a_k_major else (cache_m * k, 1, cache_m)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3580)

<a id="rule-acab58768973d"></a> `build_cudnn_gemm_bf16_graph_override_shape`。步幅 `b_stride` 取 `(k * n, 1, k) if is_b_k_major else (k * n, n, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3582)

<a id="rule-8c9c17595b711"></a> `build_cudnn_gemm_bf16_graph_override_shape`。步幅 `bias_stride` 取 `(n, n, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3584)

<a id="rule-95ca81e18ee15"></a> `build_cudnn_gemm_fp4_graph`。缩放项 `scale_type` 取 `cudnn.data_type.FP8_E4M3 if use_nvfp4 else cudnn.data_type.FP8_E8M0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2368)

<a id="rule-275bfc5221c80"></a> `build_cudnn_gemm_fp4_graph_override_shape`。几何形状 `a_descale_shape` 取 `[batch, block_scale_dim_m, block_scale_dim_k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2552)

<a id="rule-c9c96f1ed5939"></a> `build_cudnn_gemm_fp4_graph_override_shape`。几何形状 `a_shape` 取 `[batch, cache_m, k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2546)

<a id="rule-643e6183ca1e6"></a> `build_cudnn_gemm_fp4_graph_override_shape`。几何形状 `b_descale_shape` 取 `[batch, block_scale_dim_k, block_scale_dim_n]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2554)

<a id="rule-9efbf791dab59"></a> `build_cudnn_gemm_fp4_graph_override_shape`。几何形状 `b_shape` 取 `[batch, k, n]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2549)

<a id="rule-7b146f8904562"></a> `build_cudnn_gemm_fp4_graph_override_shape`。步幅 `a_descale_stride` 取 `[block_scale_dim_m * block_scale_dim_k, block_scale_dim_k, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2553)

<a id="rule-8af6f92f52833"></a> `build_cudnn_gemm_fp4_graph_override_shape`。步幅 `a_stride` 取 `[cache_m * k, k, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2547)

<a id="rule-5ac2807947c3b"></a> `build_cudnn_gemm_fp4_graph_override_shape`。步幅 `b_descale_stride` 取 `[block_scale_dim_n * block_scale_dim_k, 1, block_scale_dim_k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2555)

<a id="rule-4dd220c835d26"></a> `build_cudnn_gemm_fp4_graph_override_shape`。步幅 `b_stride` 取 `[k * n, 1, k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2550)

<a id="rule-c3dc0f940b3d9"></a> `build_cudnn_gemm_fp4_graph_override_shape`。缩放项 `scale_type` 取 `cudnn.data_type.FP8_E4M3 if use_nvfp4 else cudnn.data_type.FP8_E8M0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2539)

<a id="rule-a5ad97108d1e1"></a> `build_cudnn_gemm_fp8_graph_override_shape`。几何形状 `a_shape` 取 `[batch, cache_m, k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3146)

<a id="rule-cd4f6e4281864"></a> `build_cudnn_gemm_fp8_graph_override_shape`。几何形状 `b_shape` 取 `[batch, k, n]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3148)

<a id="rule-80dad36585252"></a> `build_cudnn_gemm_fp8_graph_override_shape`。步幅 `a_stride` 取 `[cache_m * k, k, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3147)

<a id="rule-f3c0d91ca687a"></a> `build_cudnn_gemm_fp8_graph_override_shape`。步幅 `b_stride` 取 `[k * n, 1, k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3149)

<a id="rule-788edfa2527e6"></a> `build_cudnn_gemm_mxfp8_graph`。几何形状 `a_descale_shape` 取 `(b_dim, block_scale_dim_m, block_scale_dim_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8445)

<a id="rule-68476e18f9fd2"></a> `build_cudnn_gemm_mxfp8_graph`。几何形状 `b_descale_shape` 取 `(b_dim, block_scale_dim_k, block_scale_dim_n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8452)

<a id="rule-11c9c77a7ae78"></a> `build_cudnn_gemm_mxfp8_graph`。步幅 `a_descale_stride` 取 `(block_scale_dim_m * block_scale_dim_k, block_scale_dim_k, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8446)

<a id="rule-fb7dad48c5458"></a> `build_cudnn_gemm_mxfp8_graph`。步幅 `b_descale_stride` 取 `(block_scale_dim_n * block_scale_dim_k, 1, block_scale_dim_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8453)

<a id="rule-16943a7a58f87"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。几何形状 `a_descale_shape` 取 `[batch, block_scale_dim_m, block_scale_dim_k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2810)

<a id="rule-85eb4326c1724"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。几何形状 `a_shape` 取 `[batch, cache_m, k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2806)

<a id="rule-dca54ce189bf8"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。几何形状 `b_descale_shape` 取 `[batch, block_scale_dim_k, block_scale_dim_n]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2812)

<a id="rule-df2d7512bad96"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。几何形状 `b_shape` 取 `[batch, k, n]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2808)

<a id="rule-4001cd04f9ea7"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。步幅 `a_descale_stride` 取 `[block_scale_dim_m * block_scale_dim_k, block_scale_dim_k, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2811)

<a id="rule-a1c259f28c8e4"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。步幅 `a_stride` 取 `[cache_m * k, k, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2807)

<a id="rule-ee63ba03b33be"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。步幅 `b_descale_stride` 取 `[block_scale_dim_n * block_scale_dim_k, 1, block_scale_dim_k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2813)

<a id="rule-e422858a9b8f6"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。步幅 `b_stride` 取 `[k * n, 1, k]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2809)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
