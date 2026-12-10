# PORTABLE · 内核配置如何取值（127）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0508e561bba30"></a> `test_fp8_blockscale_gemm_dtypes`。分支 `非（input_dtype == torch.float8_e4m3fn）`。缩放项 `(input_tensor, input_scale)` 取 `(input_bf16, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L143)

<a id="rule-6cfed0e05d3d1"></a> `test_fp8_blockscale_gemm_dtypes`。分支 `非（weight_dtype == torch.float8_e4m3fn）`。缩放项 `(weight_tensor, weight_scale)` 取 `(weight_bf16, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L149)

<a id="rule-e5482c767a9a1"></a> `test_fp8_blockscale_gemm_w8a8`。块配置 `K_blocks` 取 `k // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_fp8_blockscale_gemm.py#L222)

<a id="rule-a771425e96fab"></a> `test_fp8_groupwise_gemm`。几何形状 `a_tile_shape` 取 `(1, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L132)

<a id="rule-8c6e1d9918cc5"></a> `test_fp8_groupwise_gemm`。几何形状 `b_tile_shape` 取 `(tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L133)

<a id="rule-a66a45ceb7e17"></a> `test_fp8_groupwise_gemm`。尺寸 `tile_size` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L120)

<a id="rule-b1ff2857ba572"></a> `test_fp8_groupwise_gemm`。分支 `scale_major_mode == 'K'`。几何形状 `a_scale_shape` 取 `(m, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L127)

<a id="rule-d7846b40e51fb"></a> `test_fp8_groupwise_gemm`。分支 `scale_major_mode == 'K'`。几何形状 `b_scale_shape` 取 `(n // tile_size, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L128)

<a id="rule-1ee025fbdc8e0"></a> `test_fp8_groupwise_gemm`。分支 `非（scale_major_mode == 'K'）`。几何形状 `a_scale_shape` 取 `(k // tile_size, m)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L130)

<a id="rule-cf681838d1129"></a> `test_fp8_groupwise_gemm`。分支 `非（scale_major_mode == 'K'）`。几何形状 `b_scale_shape` 取 `(k // tile_size, n // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L131)

<a id="rule-0e997754dd895"></a> `test_fp8_groupwise_gemm_small_batch_size`。几何形状 `a_tile_shape` 取 `(1, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L180)

<a id="rule-9d5397cd6596c"></a> `test_fp8_groupwise_gemm_small_batch_size`。几何形状 `b_tile_shape` 取 `(tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L181)

<a id="rule-0e1e01a4f7ef6"></a> `test_fp8_groupwise_gemm_small_batch_size`。尺寸 `tile_size` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L168)

<a id="rule-a9eab808424e3"></a> `test_fp8_groupwise_gemm_small_batch_size`。分支 `scale_major_mode == 'K'`。几何形状 `a_scale_shape` 取 `(m, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L175)

<a id="rule-7fce3ac3ba100"></a> `test_fp8_groupwise_gemm_small_batch_size`。分支 `scale_major_mode == 'K'`。几何形状 `b_scale_shape` 取 `(n // tile_size, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L176)

<a id="rule-1847d60556b73"></a> `test_fp8_groupwise_gemm_small_batch_size`。分支 `非（scale_major_mode == 'K'）`。几何形状 `a_scale_shape` 取 `(k // tile_size, m)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L178)

<a id="rule-d2ee48d1cabae"></a> `test_fp8_groupwise_gemm_small_batch_size`。分支 `非（scale_major_mode == 'K'）`。几何形状 `b_scale_shape` 取 `(k // tile_size, n // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L179)

<a id="rule-368a770f7451d"></a> `test_fp8_groupwise_group_gemm`。几何形状 `a_tile_shape` 取 `(1, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L241)

<a id="rule-fd040e6e9a0ac"></a> `test_fp8_groupwise_group_gemm`。几何形状 `b_tile_shape` 取 `(1, tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L242)

<a id="rule-f728f818eb4d1"></a> `test_fp8_groupwise_group_gemm`。尺寸 `tile_size` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L228)

<a id="rule-143e1023a115c"></a> `test_fp8_groupwise_group_gemm`。分支 `scale_major_mode == 'K'`。几何形状 `a_scale_shape` 取 `(group_size * m, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L236)

<a id="rule-719c9ef1e19a3"></a> `test_fp8_groupwise_group_gemm`。分支 `scale_major_mode == 'K'`。几何形状 `b_scale_shape` 取 `(group_size, n // tile_size, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L237)

<a id="rule-1a2c6a1dcc047"></a> `test_fp8_groupwise_group_gemm`。分支 `非（scale_major_mode == 'K'）`。几何形状 `a_scale_shape` 取 `(k // tile_size, m * group_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L239)

<a id="rule-70700cb9b9763"></a> `test_fp8_groupwise_group_gemm`。分支 `非（scale_major_mode == 'K'）`。几何形状 `b_scale_shape` 取 `(group_size, k // tile_size, n // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L240)

<a id="rule-41d7959a87a54"></a> `test_fuse_moe_blockwise_fp8`。缩放项 `topk_scale` 取 `topk_scale / topk_scale.sum(dim=1, keepdim=True)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_blockwise.py#L292)

<a id="rule-c33b0ecb1995c"></a> `test_fuse_moe_cp_async`。缩放项 `topk_scale` 取 `torch.randn((num_seq, num_topk), dtype=torch.float, device='cuda') / num_topk`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_cp_async.py#L189)

<a id="rule-5e3f3953b9943"></a> `test_fuse_moe_pertensor_fp8`。缩放项 `topk_scale` 取 `torch.randn((num_seq, num_topk), dtype=torch.float, device='cuda') / num_topk`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_fuse_moe_pertensor.py#L191)

<a id="rule-cb8484de21c09"></a> `test_fused_add_rmsnorm_quant_contiguous_overflow`。缩放项 `quant_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L628)

<a id="rule-ea19c6d5b9811"></a> `test_fused_add_rmsnorm_quant_int64_stride`。缩放项 `quant_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L454)

<a id="rule-dcb07195e3d2b"></a> `test_gdn_decode_bf16_state_kernel`。缩放项 `scale_val` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1819)

<a id="rule-ebccd119bff99"></a> `test_gdn_decode_bf16_state_mtp_kernel`。缩放项 `scale_val` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2306)

<a id="rule-cb383e14bfc52"></a> `test_gdn_decode_bf16_state_mtp_pool_larger_than_batch`。缩放项 `scale` 取 `1.0 / math.sqrt(K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3312)

<a id="rule-834b0b7158521"></a> `test_gdn_decode_bf16_state_mtp_split_pool`。缩放项 `scale` 取 `1.0 / math.sqrt(K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L3162)

<a id="rule-73fe5c80e1b85"></a> `test_gdn_decode_bf16_state_t1_kernel`。缩放项 `scale_val` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2092)

<a id="rule-b520fce648136"></a> `test_gdn_decode_bf16_state_wide_vec_mtp_kernel`。缩放项 `scale_val` 取 `1.0 / math.sqrt(head_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L2375)

<a id="rule-0be0dc1746e1a"></a> `test_gemm_bf16xfp32_sm90`。缩放项 `scale` 取 `1 / 256`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_gemm_bf16xfp32.py#L30)

<a id="rule-2c313f8014c36"></a> `test_gemm_concat_layout`。几何形状 `batch_shape` 取 `(3,) if batched else ()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L132)

<a id="rule-cbb36035e2604"></a> `test_gemm_dgated`。缩放项 `colvec_scale` 取 `torch.randn(m, device=device) if has_colvec_scale else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L515)

<a id="rule-0a6cec178db60"></a> `test_gemm_dgated_varlen_m`。缩放项 `colvec_scale` 取 `torch.randn(total_m, device=device) if has_colvec_scale else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L651)

<a id="rule-51d39e957e105"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。几何形状 `a_scale_shape` 取 `(m, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L394)

<a id="rule-9877bfa15e1f0"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。几何形状 `a_tile_shape` 取 `(1, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L396)

<a id="rule-ab812ec15defc"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。几何形状 `b_scale_shape` 取 `(n // tile_size, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L395)

<a id="rule-c0dbf31dbd118"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。几何形状 `b_tile_shape` 取 `(tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L397)

<a id="rule-7774035b6e11b"></a> `test_gemm_fp8_nt_groupwise_cutile_out_dtypes`。尺寸 `tile_size` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L388)

<a id="rule-3b0b062aaed4d"></a> `test_gemm_fp8_nt_groupwise_cutile_rejects_mn_scale_major`。几何形状 `a_scale_shape` 取 `(k // tile_size, m)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L434)

<a id="rule-118fda680ab4d"></a> `test_gemm_fp8_nt_groupwise_cutile_rejects_mn_scale_major`。几何形状 `a_tile_shape` 取 `(1, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L436)

<a id="rule-f70433b7958ce"></a> `test_gemm_fp8_nt_groupwise_cutile_rejects_mn_scale_major`。几何形状 `b_scale_shape` 取 `(k // tile_size, n // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L435)

<a id="rule-b551ca26cac7a"></a> `test_gemm_fp8_nt_groupwise_cutile_rejects_mn_scale_major`。几何形状 `b_tile_shape` 取 `(tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L437)

<a id="rule-61e5ad12468a4"></a> `test_gemm_fp8_nt_groupwise_cutile_rejects_mn_scale_major`。尺寸 `tile_size` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L429)

<a id="rule-d81ed6b336dae"></a> `test_gemm_skip_head_mid`。数据类型 `(out_dtype, accumulate)` 取 `(torch.bfloat16, False)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_attention.py#L39)

<a id="rule-2214a4f9bd8ae"></a> `test_gemm_varlen_k_concat_out_m`。坐标布局 `concat_layout` 取 `('out',)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_k.py#L444)

<a id="rule-358117af29c56"></a> `test_generalized_rope_quantize_append_kv_cache`。分支 `attention_type == 'gqa' or attention_type == 'mha'`。缩放项 `quant_scale_kv` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L798)

<a id="rule-9ca19927613ae"></a> `test_hadamard_transform_correctness`。缩放项 `scale` 取 `1.0 / math.sqrt(N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/transform/test_hadamard.py#L50)

<a id="rule-e402db1fcc445"></a> `test_hadamard_transform_non_power_of_two`。缩放项 `scale` 取 `1.0 / math.sqrt(1 << (N - 1).bit_length())`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/transform/test_hadamard.py#L72)

<a id="rule-b2d4d7ac2aec0"></a> `test_histogram_even`。数量 `num_samples` 取 `10`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_histogram.py#L277)

<a id="rule-261f02b834e83"></a> `test_identity_offsets`。缩放项 `decay_scales` 取 `0.3 * torch.arange(H, device='cuda', dtype=torch.float32) / H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L90)

<a id="rule-2b86761d20313"></a> `test_identity_offsets`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L89)

<a id="rule-9bf28a1669b18"></a> `test_jit_cache_lock_serializes_redundant_compiles`。屏障 `barrier` 取 `tmp_path / 'GO'`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L401)

<a id="rule-321803c5639ab"></a> `test_kda_decode_dense`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L230)

<a id="rule-fec3b35fb242b"></a> `test_kda_decode_large_v`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L309)

<a id="rule-47fdbb627103e"></a> `test_kda_decode_layout_defaults_to_vk`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L379)

<a id="rule-5594284882b10"></a> `test_kda_decode_layout_mismatch_raises`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L443)

<a id="rule-d1282389991d3"></a> `test_kda_decode_varlen`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L270)

<a id="rule-583941829f20b"></a> `test_kda_decode_zero_state`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_kda_decode.py#L345)

<a id="rule-a96e93471f374"></a> `test_kv_scale_forwarding_math_property`。缩放项 `k_scale` 取 `0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill.py#L102)

<a id="rule-93ef42f2350ab"></a> `test_kv_scale_forwarding_math_property`。缩放项 `v_scale` 取 `2.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill.py#L103)

<a id="rule-09c0400e6bd7c"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。块配置 `block_mask_u8` 取 `None`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L189)

<a id="rule-9418bfa5f0d95"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。块配置 `block_mask` 取 `None`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L188)

<a id="rule-1dcc12ae16d23"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。块配置 `block_size` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L130)

<a id="rule-26254823db7b4"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。块配置 `kvcache_blocks` 取 `(seqlens_kvcache + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L156)

<a id="rule-998915d20a388"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。块配置 `max_num_blocks` 取 `num_batch * ((num_seq + block_size - 1) // block_size) * 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L155)

<a id="rule-4091fb0023416"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。缩放项 `kScaleBlockSize` 取 `block_size // 32`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L133)

<a id="rule-4c176445a25f3"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。缩放项 `num_dim_scale` 取 `head_dim // 4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L134)

<a id="rule-39338f2b4ac51"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。缩放项 `qscale` 取 `torch.abs(torch.randn(num_batch, num_head_q, num_seq_q_pad, dtype=torch.float32, device=device)) / 10`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L142)

<a id="rule-1806811ec20b9"></a> `test_kvcache_blocksparse_qkpertoken_perhead_vperhead_prefill_fp8`。分支 `skip_ratio > 0`。tile 配置 `ntiles` 取 `(num_seq + BSA_BLOCK - 1) // BSA_BLOCK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qkpertoken_perhead_vperhead_fp8.py#L191)

<a id="rule-deeb8e923d8f8"></a> `test_main`。坐标布局 `(recv_count, recv_src_info, recv_layout_range)` 取 `(packed_recv_count[i], handle[0][i], handle[1][i])`。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/elastic/elastic.py#L247)

<a id="rule-942d5eff0c215"></a> `test_masked_act_mul_and_blockwise_quant`。缩放项 `gt_scale[~keep]` 取 `0.0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L165)

<a id="rule-0f0390acb5028"></a> `test_masked_act_mul_and_blockwise_quant`。缩放项 `my_scale[~keep]` 取 `0.0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L166)

<a id="rule-7ee4a5b7dc8eb"></a> `test_min_p_sampling`。缩放项 `scaled_p` 取 `p * top_probs`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L302)

<a id="rule-127230e0b9716"></a> `test_mla_page_index_uint32_overflow_regression`。缩放项 `sm_scale` 取 `1.0 / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L538)

<a id="rule-229337fe7b7e8"></a> `test_mm_fp4_replay`。坐标布局 `a_sf_layout` 取 `SfLayout.layout_128x4 if use_128x4_sf_layout else SfLayout.layout_8x4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging_replay.py#L253)

<a id="rule-c845bc81ec739"></a> `test_mm_fp4_replay`。坐标布局 `use_128x4_sf_layout` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging_replay.py#L246)

<a id="rule-7f6884380cae6"></a> `test_mm_fp4_replay`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging_replay.py#L265)

<a id="rule-5f079c5f3904f"></a> `test_mm_fp8`。缩放项 `global_scale` 取 `input_inv_s * mat2_inv_s`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp8.py#L40)

<a id="rule-6098dbeaaf6c0"></a> `test_mm_fp8_replay`。缩放项 `global_scale` 取 `input_inv_s * mat2_inv_s`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging_replay.py#L178)

<a id="rule-5b55039f6a9f5"></a> `test_mm_mxfp8_find_minimum_cosine_similarity`。缩放项 `value_scales` 取 `[0.001, 0.01, 0.02, 0.05, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 50.0, 100.0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L318)

<a id="rule-f9c0557b2ea9d"></a> `test_mm_mxfp8_scale_1d_tensor_interpretation`。缩放项 `expected_input_scale_size` 取 `padded_m * padded_k_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L590)

<a id="rule-68e0c37ebf6cb"></a> `test_mm_mxfp8_scale_1d_tensor_interpretation`。缩放项 `k_scale_cols` 取 `k // 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L588)

<a id="rule-54899d65197c7"></a> `test_mm_mxfp8_scale_1d_tensor_interpretation`。缩放项 `padded_k_scale` 取 `(k_scale_cols + 3) // 4 * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L589)

<a id="rule-83d8166c3265d"></a> `test_mnnvl_allreduce_quant_unified`。分支 `非（is_fp4）`。缩放项 `scale_out` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L877)

<a id="rule-d51dac10bc91c"></a> `test_mnnvl_nvfp4_default_swizzled_scale_out_requires_padded_size`。缩放项 `linear_scale_size` 取 `token_num * hidden_dim // 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L55)

<a id="rule-5dff93c96c7eb"></a> `test_moe`。缩放项 `x_scale` 取 `3.5 if activation_type == ActivationType.SwigluStep else 1.0 / 5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L406)

<a id="rule-01307a93dbbe6"></a> `test_moe_a2a_dispatch_combine`。分支 `rank == 0；args.output_path is not None`。数据类型 `cur_res['quant_dtype']` 取 `quant_dtype if quant_dtype else ''`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L1624)

<a id="rule-816f4a0861e46"></a> `test_moe_a2a_dispatch_combine.run_dispatch_combine`。分支 `enable_real_math and moe_weights is not None`。缩放项 `recv_scale_factor` 取 `recv_tensors[3] if len(recv_tensors) > 3 else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L1301)

<a id="rule-219a4e99c4a86"></a> `test_moe_a2a_dispatch_combine.run_dispatch_combine`。分支 `enable_real_math and moe_weights is not None；quant_dtype == 'nvfp4'`。缩放项 `scale_flat` 取 `recv_scale_factor.reshape(total_tokens, -1) if recv_scale_factor is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L1310)

<a id="rule-aa317375b6dc4"></a> `test_moe_alltoall_multi_rank_single_gpu`。数据类型 `dtypes` 取 `[torch.float16, torch.bfloat16, torch.int32, torch.uint8, torch.int32]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L437)

<a id="rule-609bcbfbcc7ab"></a> `test_moe_alltoall_prepare`。缩放项 `cpu_scales_all_ranks_lists` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L548)

<a id="rule-e7ef458b25333"></a> `test_moe_alltoall_prepare`。缩放项 `prepared_local_scales` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L776)

<a id="rule-23dda9dd4fffa"></a> `test_moe_alltoall_prepare`。缩放项 `prepared_local_scales` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L732)

<a id="rule-f93ea20ff323f"></a> `test_moe_alltoall_prepare.generate_references`。缩放项 `ref_prepared_local_scales` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L586)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
