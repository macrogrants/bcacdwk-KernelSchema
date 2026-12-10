# PORTABLE · 输入与测试条件（17）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cd4dba36d26d2"></a> `create_blockscaled_varlen_k_operands`。断言要求 `len(seqlens_k)` 等于 `num_experts`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L529)

<a id="rule-504e3e0f35d4a"></a> `create_blockscaled_varlen_k_operands`。断言要求 `qa.stride()` 等于 `(1, qa.shape[0])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L564)

<a id="rule-3eb6de353b921"></a> `create_blockscaled_varlen_k_operands`。断言要求 `qb.stride()` 等于 `(1, qb.shape[0])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L565)

<a id="rule-d210aff9e8bf8"></a> `create_blockscaled_varlen_m_operands`。抛出 `NotImplementedError` 的分支条件为 `(非（ab_dtype == cutlass.Float8E4M3FN and sf_dtype == cutlass.Float8E8M0FNU and (sf_vec_size == 32)）)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L437)

<a id="rule-a20939af148b5"></a> `create_blockscaled_varlen_m_operands`。断言要求 `b_major` 属于 `('k', 'n')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L467)

<a id="rule-f8ad133a7a21a"></a> `create_blockscaled_varlen_m_operands`。断言要求 `k % sf_vec_size` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L422)

<a id="rule-8b3049c8d5ce6"></a> `create_blockscaled_varlen_m_operands`。断言要求 `len(seqlens_m)` 等于 `num_experts`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L425)

<a id="rule-e8328160d8702"></a> `create_ragged_tensor_for_tma`。分支 `ptr_shift`。断言要求 `rank` 不超过 `4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L354)

<a id="rule-8d08f5b5bc261"></a> `create_ragged_tensor_for_tma`。分支 `非（ptr_shift）`。断言要求 `rank` 不超过 `3`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L361)

<a id="rule-1fd6b9dbc977d"></a> `cross_entropy`。抛出 `ValueError` 的分支条件为 `(非（reduction == 'mean'）) and (非（reduction == 'sum'）) and (非（reduction == 'none'）)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L763)

<a id="rule-346db1a3fbe8a"></a> `cross_entropy_fwd_out`。断言要求 `target.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L340)

<a id="rule-6a75aae543c08"></a> `cross_entropy_fwd_out`。断言要求 `target.dtype` 属于 `[torch.int32, torch.int64]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L342)

<a id="rule-feea49faf58b2"></a> `cross_entropy_fwd_out`。断言要求 `x.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L339)

<a id="rule-74691c9f2ff8e"></a> `cross_entropy_fwd_out`。断言要求 `x.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L341)

<a id="rule-5b8a6711cff91"></a> `cross_entropy_fwd_out`。分支 `target_logit is not None`。断言要求 `target_logit.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L344)

<a id="rule-98b61f2d93886"></a> `cudnn_sdpa_fp8_setup`。断言要求 `cudnn` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L108)

<a id="rule-e1f55ffd74d58"></a> `cute_backward_available`。返回 `False` 的分支条件为 `device.type` 不等于 `'cuda'`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L176)

<a id="rule-a5d5f8058503f"></a> `cute_backward_available`。返回 `False` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L172)

<a id="rule-ee83f9bab20b0"></a> `cute_dsl_fmha_ragged_prefill`。断言要求 `o.data_ptr() % 32` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L462)

<a id="rule-5269b6f3ce23f"></a> `cute_dsl_mla_decode`。抛出 `NotImplementedError` 的分支条件为 （`return_lse`） 或 （`lse` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L843)

<a id="rule-59485d6252b51"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 `(lse is not None) and (非（lse.shape == (B, q_len, H)）) and (非（lse.shape == (B * q_len, H)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L475)

<a id="rule-a15e3458ed5af"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 `(非（kv_cache.dim() == 4）) and (kv_cache.dim() != 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L794)

<a id="rule-ddfe0b74bfb6a"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 `max_seq_len` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L432)

<a id="rule-ed33c9e5926e8"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 `max_seq_len` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L809)

<a id="rule-ac8461d734e46"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 `workspace_buffer.numel()` 小于 `workspace_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L444)

<a id="rule-ce8cb6c3af796"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 `workspace_buffer.numel()` 小于 `workspace_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L819)

<a id="rule-226cedf9ca588"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 （`kv_cache.dim()` 等于 `4`） 且 （`kv_cache.shape[1]` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L788)

<a id="rule-7f3d3ae53c079"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 （`lse` 对象不同于 `None`） 且 （`lse.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L468)

<a id="rule-99920efdc0f2e"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 （`sinks` 对象不同于 `None`） 且 （以下条件不成立（`sinks.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L885)

<a id="rule-26954acc053d4"></a> `cute_dsl_mla_decode`。抛出 `ValueError` 的分支条件为 （`sinks` 对象不同于 `None`） 且 （（`sinks.ndim` 不等于 `1`） 或 （`sinks.shape[0]` 不等于 `H`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L880)

<a id="rule-be7993f67d104"></a> `cute_dsl_mla_decode`。断言要求 `D_qk` 等于 `kv_lora_rank + qk_rope_head_dim`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L399)

<a id="rule-37b699a59c7fb"></a> `cute_dsl_mla_decode`。断言要求 `D_qk` 等于 `kv_lora_rank + qk_rope_head_dim`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L773)

<a id="rule-3f9b5a2a7badb"></a> `cute_dsl_mla_decode`。断言要求 `kv_cache.dtype` 等于 `query.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L395)

<a id="rule-b55b5f92a8383"></a> `cute_dsl_mla_decode`。断言要求 `kv_cache.dtype` 等于 `query.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L769)

<a id="rule-c23650968d466"></a> `cute_dsl_mla_decode`。断言要求 `query.dtype` 属于 `supported_dtypes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L392)

<a id="rule-774573c267365"></a> `cute_dsl_mla_decode`。断言要求 `query.dtype` 属于 `supported_dtypes`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L766)

<a id="rule-51b3f37340b2f"></a> `cute_forward_available`。返回 `False` 的分支条件为 `device.type` 不等于 `'cuda'`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L144)

<a id="rule-568413c7d06fa"></a> `cute_forward_available`。返回 `False` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L140)

<a id="rule-2d6e74180d617"></a> `cutlass_to_torch_dtype`。抛出 `TypeError` 的分支条件为 `torch_dtype` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L120)

<a id="rule-74ebe9519fd97"></a> `cvt_copy`。断言要求 （`isinstance(src.iterator, cute.Pointer)`） 且 （`src.memspace` 等于 `cute.AddressSpace.rmem`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L27)

<a id="rule-8e0bb2c82c683"></a> `cvt_copy`。断言要求 （`isinstance(src.iterator, cute.Pointer)`） 且 （`src.memspace` 等于 `cute.AddressSpace.rmem`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L130)

<a id="rule-c4885b04c94dc"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(dst.shape)` 等于 `cute.size(src.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L586)

<a id="rule-ce44959b8a778"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(dst.shape)` 等于 `cute.size(src.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L667)

<a id="rule-95eafca7d7c0a"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(dst.shape)` 等于 `cute.size(src.shape)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L584)

<a id="rule-50a4d1c3c5887"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(dst_i32.shape) * 2` 等于 `cute.size(src.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L593)

<a id="rule-4f6769b9e28fc"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(dst_i32.shape) * 2` 等于 `cute.size(src.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L674)

<a id="rule-9c4e5bf017ee3"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(dst_i32.shape) * 2` 等于 `cute.size(src.shape)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L595)

<a id="rule-10b1069c23a21"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(src.shape) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L587)

<a id="rule-a76ffc849abde"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(src.shape) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L668)

<a id="rule-86d9e2beb9e08"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `cute.size(src.shape) % 2` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L587)

<a id="rule-221e34ae53908"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `dst.element_type` 属于 `[cutlass.BFloat16, cutlass.Float16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L588)

<a id="rule-3b13f83d2fdbc"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `dst.element_type` 属于 `[cutlass.BFloat16, cutlass.Float16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L669)

<a id="rule-7db4ea6675482"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `dst.element_type` 属于 `[cutlass.BFloat16, cutlass.Float16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L590)

<a id="rule-abe590aac3aa6"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `src.element_type` 对象是 `Float32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L591)

<a id="rule-6a323a5f8f4a3"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `src.element_type` 对象是 `Float32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L672)

<a id="rule-93b6bfd5c95c4"></a> `cvt_f16`。分支 `非（const_expr(isinstance(dst_or_dtype, type))）`。断言要求 `src.element_type` 对象是 `Float32`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L593)

<a id="rule-3ae26a2233b60"></a> `cvt_f16x2_f32`。断言要求 `to_dtype` 属于 `[cutlass.BFloat16, cutlass.Float16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L544)

<a id="rule-ff3db6aebb18a"></a> `cvt_f16x2_f32`。断言要求 `to_dtype` 属于 `[cutlass.BFloat16, cutlass.Float16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L625)

<a id="rule-25e3f81076eff"></a> `cvt_f16x2_f32`。断言要求 `to_dtype` 属于 `[cutlass.BFloat16, cutlass.Float16]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L535)

<a id="rule-0629324a94fce"></a> `domain_offset_aligned`。断言要求 `isinstance(tensor.iterator, cute.Pointer)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L752)

<a id="rule-3bca6c2c9d0ec"></a> `domain_offset_aligned`。断言要求 `isinstance(tensor.iterator, cute.Pointer)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L833)

<a id="rule-905414ec7c5a1"></a> `domain_offset_aligned`。断言要求 `isinstance(tensor.iterator, cute.Pointer)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/utils.py#L193)

<a id="rule-107ebca178939"></a> `dump_kernel_attributes`。断言要求 `cubin_data` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_utils.py#L135)

<a id="rule-d2727da977bce"></a> `elem_scale`。分支 `is_tuple(a)；is_tuple(b)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L91)

<a id="rule-e82c62a702f1a"></a> `elem_scale`。分支 `is_tuple(a)；is_tuple(b)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L91)

<a id="rule-28651cb85362f"></a> `elem_scale`。分支 `is_tuple(a)；is_tuple(b)`。断言要求 `len(a)` 等于 `len(b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L91)

<a id="rule-633eaa0eaf123"></a> `elem_scale`。分支 `is_tuple(a)；非（is_tuple(b)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L94)

<a id="rule-05c47784cd9e4"></a> `elem_scale`。分支 `is_tuple(a)；非（is_tuple(b)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L94)

<a id="rule-15dee76fc02b5"></a> `elem_scale`。分支 `is_tuple(a)；非（is_tuple(b)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L94)

<a id="rule-4e8e9d447af73"></a> `ex2_emulation`。断言要求 `poly_degree` 属于 `POLY_EX2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L665)

<a id="rule-f4d7a912315ee"></a> `ex2_emulation`。断言要求 `poly_degree` 属于 `POLY_EX2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L746)

<a id="rule-0679771166558"></a> `exchange`。断言要求 `0` 不超过 `bit_shift` 不超过 `log_ept`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L565)

<a id="rule-086cba857fcb4"></a> `flash_attn_combine`。断言要求 `lse_partial.dim()` 属于 `[3, 4]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L2069)

<a id="rule-91795a72453ea"></a> `flash_attn_combine`。断言要求 `lse_partial.dtype` 等于 `torch.float32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L2073)

<a id="rule-d3a6f16e4c6a3"></a> `flash_attn_combine`。断言要求 `out_partial.dim()` 属于 `[4, 5]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L3062)

<a id="rule-25f46666bcc17"></a> `flash_attn_combine`。断言要求 `out_partial.dim()` 属于 `[4, 5]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L2025)

<a id="rule-92317acb0879d"></a> `flash_attn_combine`。断言要求 `out_partial.dim()` 属于 `[4, 5]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L2068)

<a id="rule-372fc12844888"></a> `flash_attn_combine`。断言要求 `out_partial.dtype` 等于 `torch.float32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L2070)

<a id="rule-913a172a2a495"></a> `flash_attn_combine`。分支 `is_varlen`。断言要求 `lse_partial.shape` 等于 `(num_splits, total_q, num_heads)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L2081)

<a id="rule-b0cbc86ce5f1a"></a> `flash_attn_combine`。分支 `非（is_varlen）`。断言要求 `lse_partial.shape` 等于 `(num_splits, batch_size, seqlen, num_heads)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L2089)

<a id="rule-3308bb255a0a0"></a> `gather_k_get_copy_fn`。分支 `非（const_expr(gsAIdx.memspace == cute.AddressSpace.gmem)）`。断言要求 `gsAIdx.memspace` 等于 `cute.AddressSpace.smem`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1288)

<a id="rule-693b830285921"></a> `gather_k_get_tma_copy_fn`。断言要求 `tile_K % 4` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1448)

<a id="rule-b20070ae87219"></a> `gather_m_get_copy_fn`。断言要求 `tAsA.shape[2]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1219)

<a id="rule-b908ea74ba451"></a> `gather_m_get_copy_fn.copy_fn`。分支 `const_expr(is_even_m_smem) or tApA_m[m]`。断言要求 `cute.size(tAcA.shape, mode=[2])` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1268)

<a id="rule-148db97558235"></a> `gather_m_get_tma_copy_fn`。断言要求 `tile_M % 4` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1399)

<a id="rule-3fd7c32b7450d"></a> `gemm`。断言要求 `device_capacity[0]` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L193)

<a id="rule-26b70786ab332"></a> `gemm`。断言要求 以下条件不成立（（`varlen_m`） 且 （`varlen_k`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L179)

<a id="rule-439ca298e7492"></a> `gemm`。分支 `add_to_output`。断言要求 以下条件不成立（`varlen_m`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L184)

<a id="rule-ba32686cd0406"></a> `gemm`。分支 `gather_A`。断言要求 `cluster_N` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L182)

<a id="rule-af1810155c45e"></a> `gemm`。分支 `gather_A`。断言要求 `varlen`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L181)

<a id="rule-0f0539fdc4279"></a> `gemm`。分支 `is_dynamic_persistent and device_capacity[0] <= 9`。断言要求 `tile_count_semaphore` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L201)

<a id="rule-6ae17f4d84cac"></a> `gemm`。分支 `rounding_mode == RoundingMode.RS`。断言要求 `device_capacity[0]` 等于 `10`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L199)

<a id="rule-167d3c534b225"></a> `gemm`。分支 `use_tma_gather`。断言要求 `device_capacity[0]` 属于 `[10, 11]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L197)

<a id="rule-bdc01f93408f8"></a> `gemm`。分支 `varlen_k`。断言要求 `A.stride(-2)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L189)

<a id="rule-aad0e105fa078"></a> `gemm`。分支 `varlen_k`。断言要求 `B.stride(-2)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L190)

<a id="rule-11ce60bf5e5be"></a> `gemm`。分支 `varlen_m`。断言要求 `A.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L186)

<a id="rule-93892e291c286"></a> `gemm`。分支 `varlen_m`。断言要求 `D.stride(-1)` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L187)

<a id="rule-cfa4da9ce8e49"></a> `gemm_act`。断言要求 `device_capacity[0]` 属于 `[8, 9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L529)

<a id="rule-38beabbf25438"></a> `gemm_act`。分支 `gather_A`。断言要求 `cluster_N` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L507)

<a id="rule-d5f9806fd3e9b"></a> `gemm_act`。分支 `gather_A`。断言要求 `cu_seqlens_m` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L506)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
