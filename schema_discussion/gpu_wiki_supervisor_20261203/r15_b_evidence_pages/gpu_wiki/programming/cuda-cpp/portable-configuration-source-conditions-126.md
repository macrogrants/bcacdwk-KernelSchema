# PORTABLE · 内核配置如何取值（126）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0fcd563cb9f54"></a> `test_cudnn_prefill_fp8`。几何形状 `kv_cache_shape` 取 `(total_num_pages, 2, num_kv_heads, page_size, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L259)

<a id="rule-f50b64ac1ca85"></a> `test_cudnn_prefill_fp8`。缩放项 `k_scale` 取 `k_cache.amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L283)

<a id="rule-0704165373fce"></a> `test_cudnn_prefill_fp8`。缩放项 `q_scale` 取 `q.amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L243)

<a id="rule-8aed30979ae21"></a> `test_cudnn_prefill_fp8`。缩放项 `v_scale` 取 `v_cache.amax().item() / 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L284)

<a id="rule-d8155c6b0096c"></a> `test_cute_dsl_vs_reference`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L335)

<a id="rule-dfc999414894b"></a> `test_cutlass_fused_moe_reference_correctness`。缩放项 `token_scales` 取 `token_scales / token_scales.sum(dim=-1, keepdim=True)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_cutlass_fused_moe_reference_correctness.py#L55)

<a id="rule-05f03385a0976"></a> `test_cutlass_mla`。缩放项 `sm_scale` 取 `1.0 / (128 + 64) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L709)

<a id="rule-f42cfa55e0f5c"></a> `test_cutlass_mla_fp8_output`。缩放项 `o_scale` 取 `amax / fp8_max if amax > 0 else 1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cutlass_mla_fp8_output.py#L88)

<a id="rule-99e7531f2165b"></a> `test_decode_kernel_basic_nontranspose`。缩放项 `scale_val` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L448)

<a id="rule-a9de90c990c2f"></a> `test_decode_kernel_basic_pretranspose`。缩放项 `scale_val` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L283)

<a id="rule-5b080d1120a67"></a> `test_decode_nontranspose_packed_qkv`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L4090)

<a id="rule-e86a5b5bf67ed"></a> `test_decode_pretranspose_packed_qkv`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L4063)

<a id="rule-ac2a1fc878812"></a> `test_device_histogram_with_constant_iterator`。数量 `num_samples` 取 `10`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_histogram.py#L249)

<a id="rule-9c009e90dd73e"></a> `test_different_heads`。缩放项 `decay_scales` 取 `0.5 * torch.arange(H, device='cuda', dtype=torch.float32) / H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L146)

<a id="rule-a1055a71fb429"></a> `test_different_heads`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L145)

<a id="rule-5addf242849a0"></a> `test_dropout_layer_norm_prenorm_training`。分支 `has_colscale`。缩放项 `x0_scaled_pt` 取 `x0_scaled_pt * colscale_pt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L292)

<a id="rule-589693638c208"></a> `test_dropout_layer_norm_prenorm_training`。分支 `has_colscale`。缩放项 `x0_scaled_ref` 取 `x0_scaled_ref * colscale_ref`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L293)

<a id="rule-873ca10c99f1f"></a> `test_dropout_layer_norm_prenorm_training`。分支 `has_rowscale`。缩放项 `rowscale` 取 `rowscale.bernoulli_(survival_rate) / survival_rate`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L284)

<a id="rule-88fc2ba7e712e"></a> `test_dropout_layer_norm_prenorm_training`。分支 `非（has_colscale）`。缩放项 `colscale` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L274)

<a id="rule-84332eac0faaa"></a> `test_dropout_layer_norm_prenorm_training`。分支 `非（has_rowscale）`。缩放项 `rowscale` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L288)

<a id="rule-9667debd12dfe"></a> `test_dropout_layer_norm_subset_prenorm_training`。缩放项 `drop_path_scale` 取 `1 / (1 - drop_path_rate)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L605)

<a id="rule-e0dcca6a10ca2"></a> `test_dropout_layer_norm_subset_prenorm_training`。缩放项 `x0_scaled_pt` 取 `x0_scaled_pt.masked_fill(repeat(~x0_mask_batch, 'b -> b s d', s=seqlen, d=hidden_size), 0) * drop_path_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L682)

<a id="rule-a79aa2ec58d14"></a> `test_dropout_layer_norm_subset_prenorm_training`。缩放项 `x0_scaled_ref` 取 `x0_scaled_ref.masked_fill(repeat(~x0_mask_batch, 'b -> b s d', s=seqlen, d=hidden_size), 0) * drop_path_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L686)

<a id="rule-28daee11c3c8d"></a> `test_dropout_layer_norm_subset_prenorm_training`。分支 `has_colscale`。缩放项 `x0_scaled_pt` 取 `x0_pt * colscale_pt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L644)

<a id="rule-97ba2ce520e4e"></a> `test_dropout_layer_norm_subset_prenorm_training`。分支 `has_colscale`。缩放项 `x0_scaled_ref` 取 `x0_ref * colscale_ref`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L645)

<a id="rule-7008f39b604f2"></a> `test_dropout_layer_norm_subset_prenorm_training`。分支 `非（has_colscale）`。缩放项 `colscale` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L635)

<a id="rule-dec4bdaebf36e"></a> `test_dropout_layer_norm_subset_training`。缩放项 `drop_path_scale` 取 `1 / (1 - drop_path_rate)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L448)

<a id="rule-c92b9f2a12106"></a> `test_dropout_layer_norm_subset_training`。缩放项 `x0_scaled_pt` 取 `x0_scaled_pt.masked_fill(repeat(~x0_mask_batch, 'b -> b s d', s=seqlen, d=hidden_size), 0) * drop_path_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L525)

<a id="rule-8fe10e1732fe1"></a> `test_dropout_layer_norm_subset_training`。缩放项 `x0_scaled_ref` 取 `x0_scaled_ref.masked_fill(repeat(~x0_mask_batch, 'b -> b s d', s=seqlen, d=hidden_size), 0) * drop_path_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L529)

<a id="rule-c9e15f1b35c6a"></a> `test_dropout_layer_norm_subset_training`。分支 `has_colscale`。缩放项 `x0_scaled_pt` 取 `x0_pt * colscale_pt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L487)

<a id="rule-fbc04141e2fcf"></a> `test_dropout_layer_norm_subset_training`。分支 `has_colscale`。缩放项 `x0_scaled_ref` 取 `x0_ref * colscale_ref`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L488)

<a id="rule-5c98926df55c1"></a> `test_dropout_layer_norm_subset_training`。分支 `非（has_colscale）`。缩放项 `colscale` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L478)

<a id="rule-60449974ea9c9"></a> `test_dropout_layer_norm_training`。分支 `has_colscale`。缩放项 `x0_scaled_pt` 取 `x0_scaled_pt * colscale_pt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L105)

<a id="rule-c2ef25c3a088b"></a> `test_dropout_layer_norm_training`。分支 `has_colscale`。缩放项 `x0_scaled_ref` 取 `x0_scaled_ref * colscale_ref`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L106)

<a id="rule-2492ba17da73a"></a> `test_dropout_layer_norm_training`。分支 `has_rowscale`。缩放项 `rowscale` 取 `rowscale.bernoulli_(survival_rate) / survival_rate`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L97)

<a id="rule-d5cf527c87b24"></a> `test_dropout_layer_norm_training`。分支 `非（has_colscale）`。缩放项 `colscale` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L87)

<a id="rule-7693cc7108f39"></a> `test_dropout_layer_norm_training`。分支 `非（has_rowscale）`。缩放项 `rowscale` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L101)

<a id="rule-49ebd6b94000d"></a> `test_dump_logits`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L222)

<a id="rule-21f5e26b7142c"></a> `test_e2m1_dequantization`。块配置 `block_size` 取 `32 if sf_use_ue8m0 else 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L305)

<a id="rule-5813e535fac63"></a> `test_e2m1_dequantization`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L301)

<a id="rule-d76aaf78c608b"></a> `test_e2m1_dequantization`。访存 swizzle `is_sf_swizzled_layout` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L304)

<a id="rule-1723b234a7fc3"></a> `test_ffpa_attn_func_cuda_decode_dropout_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(q.size(-1))`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L395)

<a id="rule-3d6b41f9635d8"></a> `test_ffpa_attn_func_triton_decode_dropout_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L425)

<a id="rule-a4ef880031157"></a> `test_ffpa_bwd_basic`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L897)

<a id="rule-c07e51be97057"></a> `test_ffpa_bwd_causal`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L930)

<a id="rule-e3e124e722df8"></a> `test_ffpa_bwd_causal_gqa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1077)

<a id="rule-b8afaa7496cb7"></a> `test_ffpa_bwd_cross_attention`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1114)

<a id="rule-86b8cb8d7ae2c"></a> `test_ffpa_bwd_gqa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L975)

<a id="rule-a823b7adb30b6"></a> `test_ffpa_bwd_nograd_forward_ok`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1165)

<a id="rule-39ee00a0aba8d"></a> `test_ffpa_bwd_sdpa_backend_additive_attn_mask_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1035)

<a id="rule-01d5afe98bfce"></a> `test_ffpa_bwd_sdpa_backend_causal_cross_attention`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1137)

<a id="rule-ecd445e3eb301"></a> `test_ffpa_bwd_sdpa_backend_gqa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1004)

<a id="rule-b7a9236abd9e1"></a> `test_ffpa_bwd_triton_additive_attn_mask_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L553)

<a id="rule-7ecfc4587917f"></a> `test_ffpa_bwd_triton_additive_attn_mask_only_grad_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L612)

<a id="rule-83cacc50d47a9"></a> `test_ffpa_bwd_triton_decode_autotune_fp32_kv_storage_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L731)

<a id="rule-6318c654a677e"></a> `test_ffpa_bwd_triton_decode_autotune_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L710)

<a id="rule-d2e980dd2d0fa"></a> `test_ffpa_bwd_triton_decode_dropout_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L813)

<a id="rule-4cc363e693f85"></a> `test_ffpa_bwd_triton_decode_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L656)

<a id="rule-86fc3b53760f4"></a> `test_ffpa_bwd_triton_decode_single_query_causal_large_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L751)

<a id="rule-7d518c1280e06"></a> `test_ffpa_bwd_triton_dropout_additive_attn_mask_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L842)

<a id="rule-f17e8fbd93658"></a> `test_ffpa_bwd_triton_dropout_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L785)

<a id="rule-b4cf2844bc7a0"></a> `test_ffpa_bwd_triton_grad_kv_storage_dtype_preserves_public_grad_dtype`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L531)

<a id="rule-0aaa329c75094"></a> `test_ffpa_bwd_triton_internal_kv_storage_dtype_option`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L486)

<a id="rule-0e714195ee06a"></a> `test_ffpa_bwd_triton_key_bias_autotune_fp32_kv_storage_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L583)

<a id="rule-bb4a6b3ce3b91"></a> `test_ffpa_bwd_triton_non_aligned_seqlen_matches_sdpa`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L465)

<a id="rule-afe8f4aab6c15"></a> `test_ffpa_bwd_triton_preprocess_modes`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L443)

<a id="rule-06eb6416d2d76"></a> `test_find_nearest_profile_custom_buckets`。几何形状 `shapes` 取 `(torch.Size([leading_dim, 8]),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L576)

<a id="rule-1e4e3122463e8"></a> `test_find_nearest_profile_dynamic_and_constraint`。几何形状 `shapes` 取 `(torch.Size([leading_dim, 8]), torch.Size([10, 9, 6]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L89)

<a id="rule-9bc5b7ef2bcc1"></a> `test_find_nearest_profile_maps_all_linked_dims`。几何形状 `shapes` 取 `(torch.Size([33, 4]), torch.Size([2, 33, 9]), torch.Size([5, 6, 33, 7]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L190)

<a id="rule-61f61ac8c145b"></a> `test_find_nearest_profile_passthrough_without_specs`。几何形状 `shapes` 取 `(torch.Size([3, 5]), torch.Size([7, 11, 13]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L53)

<a id="rule-7b167789cca4c"></a> `test_find_nearest_profile_round_up`。几何形状 `shapes` 取 `(torch.Size([leading_dim, 8]),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L609)

<a id="rule-69ca91f546c24"></a> `test_find_nearest_profile_single_tensor_bucketization_exact_powers`。几何形状 `input_shape` 取 `(_moe_input_shapes(num_tokens)[0],)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L107)

<a id="rule-78c3acb124177"></a> `test_flash_attn_kvcache`。分支 `paged_kv_block_size is None`。块配置 `block_table` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1954)

<a id="rule-b73dd2d62a0aa"></a> `test_flash_attn_kvcache`。分支 `paged_kv_block_size is None`。块配置 `block_table` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1954)

<a id="rule-f20947a77f954"></a> `test_flash_attn_kvcache`。分支 `paged_kv_block_size is None`。块配置 `block_table` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1149)

<a id="rule-817a3934b51cc"></a> `test_flash_attn_kvcache`。分支 `paged_kv_block_size is None`。块配置 `block_table` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1149)

<a id="rule-719b69c3ae159"></a> `test_flash_attn_varlen_causal`。分支 `paged_kv_block_size is None`。块配置 `block_table` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L1619)

<a id="rule-32e8331ffc576"></a> `test_flash_attn_varlen_causal`。分支 `paged_kv_block_size is None`。块配置 `block_table` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L1619)

<a id="rule-094f9f7c11a86"></a> `test_flash_attn_varlen_causal`。分支 `paged_kv_block_size is None`。块配置 `block_table` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L954)

<a id="rule-2c91beb185455"></a> `test_flash_attn_varlen_causal`。分支 `paged_kv_block_size is None`。块配置 `block_table` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L954)

<a id="rule-27620a715d947"></a> `test_flash_attn_varlen_paged_kv_num_splits`。块配置 `page_block_size` 取 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2535)

<a id="rule-bd0aad311c7be"></a> `test_flash_attn_varlen_paged_kv_num_splits`。块配置 `total_blocks` 取 `batch_size * max_blocks_per_seq`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2545)

<a id="rule-f05446243e43b"></a> `test_flash_attn_varlen_paged_kv_num_splits`。缩放项 `scale` 取 `head_dim ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2536)

<a id="rule-307649ba00e25"></a> `test_flash_sigmoid`。缩放项 `logits_scale` 取 `1.0 / math.sqrt(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L158)

<a id="rule-7bd79a331c75b"></a> `test_fmha_v2_prefill_deepseek`。缩放项 `scale_bmm1` 取 `q_scale * k_scale * sm_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L414)

<a id="rule-9fcec602aa6d2"></a> `test_fmha_v2_prefill_deepseek`。缩放项 `scale_softmax` 取 `1.0 if qkv_dtype == torch.float8_e4m3fn else 0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L416)

<a id="rule-139bbad4e397e"></a> `test_fmha_v2_prefill_deepseek`。分支 `qkv_dtype == torch.float8_e4m3fn`。缩放项 `descale` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L434)

<a id="rule-038339653a68a"></a> `test_fmha_v2_prefill_deepseek.initialize_tensors`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim_qk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L408)

<a id="rule-cd8d02b0a67c2"></a> `test_fmha_v2_prefill_deepseek.initialize_tensors`。分支 `非（qkv_dtype == torch.float8_e4m3fn）`。缩放项 `k_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L398)

<a id="rule-1b27a94098757"></a> `test_fmha_v2_prefill_deepseek.initialize_tensors`。分支 `非（qkv_dtype == torch.float8_e4m3fn）`。缩放项 `q_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L397)

<a id="rule-d987a6c424814"></a> `test_fmha_v2_prefill_deepseek.initialize_tensors`。分支 `非（qkv_dtype == torch.float8_e4m3fn）`。缩放项 `v_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L399)

<a id="rule-2d0d973c51465"></a> `test_fp4_quantization`。分支 `非（sf_use_ue8m0）`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L161)

<a id="rule-1599a5e0dd88e"></a> `test_fp4_quantize_unaligned_m_non_swizzled`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize_padding.py#L79)

<a id="rule-cb4489e23e9ad"></a> `test_fp8_blockscale_gemm`。几何形状 `a_tile_shape` 取 `(tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L64)

<a id="rule-03a98c4ff1f96"></a> `test_fp8_blockscale_gemm`。几何形状 `b_tile_shape` 取 `(tile_size, tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L65)

<a id="rule-a4b0794d15058"></a> `test_fp8_blockscale_gemm`。尺寸 `tile_size` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L53)

<a id="rule-e9c9482427486"></a> `test_fp8_blockscale_gemm`。分支 `scale_major_mode == 'K'`。几何形状 `a_scale_shape` 取 `(m // tile_size, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L59)

<a id="rule-798b4a0600bf8"></a> `test_fp8_blockscale_gemm`。分支 `scale_major_mode == 'K'`。几何形状 `b_scale_shape` 取 `(n // tile_size, k // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L60)

<a id="rule-ffdd8a977cbf4"></a> `test_fp8_blockscale_gemm`。分支 `非（scale_major_mode == 'K'）`。几何形状 `a_scale_shape` 取 `(k // tile_size, m // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L62)

<a id="rule-2247af9273d9f"></a> `test_fp8_blockscale_gemm`。分支 `非（scale_major_mode == 'K'）`。几何形状 `b_scale_shape` 取 `(k // tile_size, n // tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_fp8.py#L63)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
