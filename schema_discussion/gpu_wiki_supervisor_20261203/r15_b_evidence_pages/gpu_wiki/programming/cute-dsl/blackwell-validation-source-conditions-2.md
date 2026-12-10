# BLACKWELL · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5d55029fc9c23"></a> `gemm_ptx_partial`。分支 `const_expr(not is_ts)`。断言要求 `sA` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L393)

<a id="rule-bd4cd098f4ea4"></a> `gemm_ptx_partial`。分支 `非（const_expr(not is_ts)）；const_expr(mbar_ptr is not None)`。断言要求 `mbar_phase` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L535)

<a id="rule-0324cfd137ae3"></a> `gemm_ptx_partial`。分支 `非（const_expr(not is_ts)）；const_expr(mbar_ptr is not None)`。断言要求 `mbar_phase` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L512)

<a id="rule-10528c482427e"></a> `gemm_ptx_partial`。分支 `非（const_expr(not is_ts)）；const_expr(mbar_ptr is not None)`。断言要求 `split_arrive` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L536)

<a id="rule-e8b09561889a8"></a> `gemm_ptx_partial`。分支 `非（const_expr(not is_ts)）；const_expr(mbar_ptr is not None)`。断言要求 `split_arrive` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L513)

<a id="rule-c7d443de2eb22"></a> `gemm_ptx_partial1`。分支 `const_expr(not is_ts)`。断言要求 `sA_layout` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L636)

<a id="rule-0345e7ab99ee8"></a> `gemm_ptx_partial1`。分支 `const_expr(not is_ts)`。断言要求 `sA_layout` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L613)

<a id="rule-ec89cb0e5a855"></a> `gemm_ptx_partial1`。分支 `const_expr(not is_ts)`。断言要求 `sA_swizzle` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L637)

<a id="rule-7f54d278f2767"></a> `gemm_ptx_partial1`。分支 `const_expr(not is_ts)`。断言要求 `sA_swizzle` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L614)

<a id="rule-086381ccf3aaa"></a> `gemm_ptx_precomputed`。分支 `const_expr(not is_ts)`。断言要求 `mbar_ptr` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L840)

<a id="rule-89d1914084e94"></a> `gemm_ptx_precomputed`。分支 `const_expr(not is_ts)`。断言要求 `mbar_ptr` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L815)

<a id="rule-91027a2342f57"></a> `gemm_ptx_precomputed`。分支 `非（const_expr(not is_ts)）；const_expr(mbar_ptr is not None)`。断言要求 `mbar_phase` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L898)

<a id="rule-74bd05512261c"></a> `gemm_ptx_precomputed`。分支 `非（const_expr(not is_ts)）；const_expr(mbar_ptr is not None)`。断言要求 `mbar_phase` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L873)

<a id="rule-03394e4e73774"></a> `hooked_PersistentTileSchedulerParams_init`。抛出 `ValueError` 的分支条件为 `cluster_shape_mnk[2]` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L170)

<a id="rule-7479c0ad6bece"></a> `hooked_PersistentTileSchedulerParams_init`。抛出 `ValueError` 的分支条件为 `cluster_shape_mnk[2]` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L170)

<a id="rule-ff3bd00b1fec7"></a> `hooked_PersistentTileSchedulerParams_init`。抛出 `ValueError` 的分支条件为 `swizzle_size` 小于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L172)

<a id="rule-ccc38c1f198e7"></a> `hooked_PersistentTileSchedulerParams_init`。抛出 `ValueError` 的分支条件为 `swizzle_size` 小于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L172)

<a id="rule-0cc2051e28d3e"></a> `launch_sm120_dynamic_moe`。抛出 `ValueError` 的分支条件为 `activation_precision` 等于 `'bf16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1761)

<a id="rule-dddc9ea66990e"></a> `launch_sm120_moe`。抛出 `ValueError` 的分支条件为 `fc2_input_scale` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2452)

<a id="rule-30b0b870fb94e"></a> `launch_sm120_moe`。抛出 `ValueError` 的分支条件为 （`_workspace` 对象不同于 `None`） 且 （`isinstance(workspace, Sm120DynamicMoEWorkspace)`） 且 （`num_local_experts` 不等于 `num_experts`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2487)

<a id="rule-3776a273e1db7"></a> `launch_sm120_moe`。抛出 `ValueError` 的分支条件为 （`_workspace` 对象不同于 `None`） 且 （`workspace_activation_precision` 不等于 `activation_precision`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L2481)

<a id="rule-b83a9e182e6df"></a> `launch_sm120_static_moe`。抛出 `ValueError` 的分支条件为 `activation_precision` 等于 `'bf16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L994)

<a id="rule-61a168eeb3d01"></a> `launch_sm120_static_moe`。分支 `use_micro`。断言要求 `flat_ids.numel()` 不超过 `workspace.compact_topk_ids.numel()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1039)

<a id="rule-32b98c5d7a7a0"></a> `make_ptr`。抛出 `TypeError` 的分支条件为 `(非（isinstance(value, int)）) and (非（isinstance(value, ctypes._Pointer)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/utils.py#L190)

<a id="rule-5ed233226fdcb"></a> `make_ptr`。分支 `非（isinstance(value, int)）；isinstance(value, ctypes._Pointer)`。断言要求 `address_value` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/utils.py#L188)

<a id="rule-ef5d3d9b4bf0d"></a> `pack_topk_routes_by_expert`。抛出 `ValueError` 的分支条件为 `block_size` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3736)

<a id="rule-928885d04a0d6"></a> `pack_topk_routes_by_expert`。抛出 `ValueError` 的分支条件为 `num_experts` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3738)

<a id="rule-91f5ab861256e"></a> `quantize_grouped_nvfp4_torch`。抛出 `ValueError` 的分支条件为 `cols % SF_VEC_SIZE` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L140)

<a id="rule-4e84056d79276"></a> `run`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1557)

<a id="rule-e51809a918c0c"></a> `run_w4a16_moe`。抛出 `TypeError` 的分支条件为 `output.dtype` 不等于 `a_input.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3775)

<a id="rule-b0873b1a677b4"></a> `run_w4a16_moe`。抛出 `TypeError` 的分支条件为 `prepared_dtype` 不等于 `a_input.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3778)

<a id="rule-29d1043f6858e"></a> `run_w4a16_moe`。抛出 `TypeError` 的分支条件为 `topk_weights.dtype` 不等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3782)

<a id="rule-6eec7c835cccc"></a> `run_w4a16_moe`。抛出 `TypeError` 的分支条件为 （`intermediate_cache13.dtype` 不等于 `a_input.dtype`） 或 （`intermediate_cache2.dtype` 不等于 `a_input.dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3855)

<a id="rule-e87630aea6dc0"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 `block_size_m` 不属于 `_ALLOWED_ROUTED_SIZES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3810)

<a id="rule-7e9d5804ac28c"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 `bool(prepared.is_gated)` 不等于 `is_gated`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3799)

<a id="rule-41e09e57e27e9"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 `int(prepared.hidden_size)` 不等于 `hidden_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3797)

<a id="rule-c96342c90dfe7"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 `int(prepared.workspace.numel())` 小于 `sms * 4 + 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3880)

<a id="rule-575315affeb3e"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 `intermediate_cache13.numel()` 小于 `buffer_plan.intermediate_cache13_elements`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3842)

<a id="rule-642419ee21d59"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 `intermediate_cache2.numel()` 小于 `buffer_plan.intermediate_cache2_elements`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3847)

<a id="rule-ca01499e77a78"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 `tuple(output.shape)` 不等于 `(m, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3801)

<a id="rule-9e0dd71041389"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 `tuple(topk_weights.shape)` 不等于 `(m, topk)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3795)

<a id="rule-747cfe55336bd"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 （`expert_map` 对象不同于 `None`） 且 （`int(expert_map.numel())` 小于 `int(prepared.num_experts)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3803)

<a id="rule-326ed2b9442fa"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`a_input.is_contiguous()`）） 或 （以下条件不成立（`topk_weights.is_contiguous()`）） 或 （以下条件不成立（`topk_ids.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3789)

<a id="rule-b1e63a1ba91b3"></a> `run_w4a16_moe`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`intermediate_cache13.is_contiguous()`）） 或 （以下条件不成立（`intermediate_cache2.is_contiguous()`）） 或 （以下条件不成立（`output.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3861)

<a id="rule-0791522da2377"></a> `run_w4a16_moe`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3825)

<a id="rule-5789b8a41ec40"></a> `swizzle_block_scale`。抛出 `ValueError` 的分支条件为 `(非（scale.ndim == 2）) and (非（scale.ndim == 3）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L69)

[返回BLACKWELL 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-2797aa103)
