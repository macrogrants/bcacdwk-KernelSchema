# PORTABLE · 输入与测试条件（11）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5c89caf41f493"></a> `_check_and_expand_block`。抛出 `ValueError` 的分支条件为 `cnt is None` 不等于 `idx is None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L70)

<a id="rule-e8351866f3aa0"></a> `_check_and_expand_block`。抛出 `ValueError` 的分支条件为 `cnt.device` 不等于 `idx.device`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L239)

<a id="rule-8e354c0657c83"></a> `_check_and_expand_block`。抛出 `ValueError` 的分支条件为 `cnt.device` 不等于 `idx.device`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L78)

<a id="rule-1578b191d59c1"></a> `_check_and_expand_block`。抛出 `ValueError` 的分支条件为 （`cnt.dtype` 不等于 `torch.int32`） 或 （`idx.dtype` 不等于 `torch.int32`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L237)

<a id="rule-a47502e749d26"></a> `_check_and_expand_block`。抛出 `ValueError` 的分支条件为 （`cnt.dtype` 不等于 `torch.int32`） 或 （`idx.dtype` 不等于 `torch.int32`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L76)

<a id="rule-1f28fd07e9c88"></a> `_check_and_expand_block`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`cnt.is_cuda`）） 或 （以下条件不成立（`idx.is_cuda`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L241)

<a id="rule-5b807b48988d4"></a> `_check_and_expand_block`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`cnt.is_cuda`）） 或 （以下条件不成立（`idx.is_cuda`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L80)

<a id="rule-fa38979546a3c"></a> `_check_and_expand_metadata_tensor`。抛出 `ValueError` 的分支条件为 `tensor.device` 不等于 `device`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L270)

<a id="rule-26daa02a78acb"></a> `_check_and_expand_metadata_tensor`。抛出 `ValueError` 的分支条件为 `tensor.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L268)

<a id="rule-0e72ab60b0983"></a> `_check_and_expand_metadata_tensor`。抛出 `ValueError` 的分支条件为 以下条件不成立（`tensor.is_cuda`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L272)

<a id="rule-284d56792ea3b"></a> `_check_supported_options`。抛出 `NotImplementedError` 的分支条件为 `unsupported`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L121)

<a id="rule-7336fd61b035c"></a> `_compile_fwd_combine`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`fa_combine.can_implement(dtype, dtype_partial, head_dim, tile_m, k_block_size, log_max_splits, num_threads=256)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2886)

<a id="rule-056d35d76502e"></a> `_compile_fwd_combine`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`fa_combine.can_implement(dtype, dtype_partial, head_dim, tile_m, k_block_size, log_max_splits, num_threads=256)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1849)

<a id="rule-1e160b1a5b021"></a> `_compile_ptx`。抛出 `RuntimeError` 的分支条件为 `result.returncode` 不等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_ptxas.py#L65)

<a id="rule-7c045fa28afbc"></a> `_compile_ptx`。抛出 `RuntimeError` 的分支条件为 `result.returncode` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cute_dsl_ptxas.py#L68)

<a id="rule-06af4ba5c9149"></a> `_compile_ptx`。断言要求 `CUTE_DSL_PTXAS_PATH` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_ptxas.py#L58)

<a id="rule-704c6351b1160"></a> `_compile_ptx`。断言要求 `CUTE_DSL_PTXAS_PATH` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_dsl_ptxas.py#L144)

<a id="rule-fb529696949fd"></a> `_compile_ptx`。断言要求 `CUTE_DSL_PTXAS_PATH` 对象不同于 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cute_dsl_ptxas.py#L57)

<a id="rule-c74ed73548790"></a> `_compute_cute_dsl`。抛出 `NotImplementedError` 的分支条件为 `out_dtype` 不等于 `a.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L450)

<a id="rule-8035406bb34f7"></a> `_compute_cute_dsl`。抛出 `TypeError` 的分支条件为 `(非（out is None）) and (out.dtype != out_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L471)

<a id="rule-4be693b09899e"></a> `_compute_cute_dsl`。抛出 `TypeError` 的分支条件为 `b.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L445)

<a id="rule-39b3ec4de1c46"></a> `_compute_cute_dsl`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (tuple(out.shape) != (m, n))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L469)

<a id="rule-ac7f6fe32d802"></a> `_compute_cute_dsl`。抛出 `ValueError` 的分支条件为 `a.shape[1]` 不等于 `k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L460)

<a id="rule-af0c54175c4f1"></a> `_cpasync_bulk_reduce_suffix`。分支 `dtype is cutlass.BFloat16`。断言要求 `op` 属于 `{'add', 'min', 'max'}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L701)

<a id="rule-2e530c4af6296"></a> `_cpasync_bulk_reduce_suffix`。分支 `dtype is cutlass.Float16`。断言要求 `op` 属于 `{'add', 'min', 'max'}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L698)

<a id="rule-6a075dba597a5"></a> `_cpasync_bulk_reduce_suffix`。分支 `dtype is cutlass.Float32`。断言要求 `op` 等于 `'add'`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L704)

<a id="rule-58f9d2b00ea92"></a> `_cpasync_bulk_reduce_suffix`。分支 `dtype is cutlass.Float64`。断言要求 `op` 等于 `'add'`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L707)

<a id="rule-fc84efe0bfd5b"></a> `_cpasync_bulk_reduce_suffix`。分支 `signed is not None`。断言要求 `width` 属于 `(32, 64)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L713)

<a id="rule-867dcf0fcf596"></a> `_cpasync_bulk_reduce_suffix`。分支 `signed is not None`。断言要求 （`op` 属于 `{'inc', 'dec'}`） 且 （`dtype` 对象是 `cutlass.Uint32`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L718)

<a id="rule-15e130dc5837b"></a> `_cpasync_reduction_kind_name`。断言要求 `name` 属于 `{'add', 'min', 'max', 'inc', 'dec', 'and', 'or', 'xor'}`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L686)

<a id="rule-5eed6eac3af22"></a> `_create_fp4_operand_tensor`。抛出 `ValueError` 的分支条件为 `init` 不等于 `'normal'`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L150)

<a id="rule-165a5d2131d30"></a> `_create_fp4_operand_tensor`。抛出 `ValueError` 的分支条件为 `is_mode0_major`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L142)

<a id="rule-06cdd0715e138"></a> `_cross_entropy_backward`。断言要求 `dloss.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L597)

<a id="rule-16351d416f25d"></a> `_cross_entropy_backward`。断言要求 `lse.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L598)

<a id="rule-c5dea739a929a"></a> `_cross_entropy_backward`。断言要求 `target.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L596)

<a id="rule-c96a8c038476c"></a> `_cross_entropy_backward`。断言要求 `target.dtype` 属于 `[torch.int32, torch.int64]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L603)

<a id="rule-2246414d5c64e"></a> `_cross_entropy_backward`。断言要求 `x.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L595)

<a id="rule-a042c58e037ab"></a> `_cross_entropy_backward`。断言要求 `x.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L602)

<a id="rule-a82cb83604311"></a> `_cross_entropy_backward`。断言要求 `x.shape[0]` 等于 `dloss.shape[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L600)

<a id="rule-a7e7fdc6862c3"></a> `_cross_entropy_backward`。断言要求 `x.shape[0]` 等于 `lse.shape[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L601)

<a id="rule-f9d76ff76778d"></a> `_cross_entropy_backward`。断言要求 `x.shape[0]` 等于 `target.shape[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L599)

<a id="rule-82e71b290b11f"></a> `_cross_entropy_backward`。分支 `weight is not None`。断言要求 `weight.is_cuda`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L605)

<a id="rule-3275eb6f61f77"></a> `_cross_entropy_backward`。分支 `weight is not None`。断言要求 `weight.is_floating_point()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L606)

<a id="rule-b9b34502ec8d1"></a> `_cute_device_major`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L183)

<a id="rule-e6fb0bde21399"></a> `_cute_dsl_pack_fp4_weight`。抛出 `ValueError` 的分支条件为 `k % _CUTE_DSL_PACK_TILE_K` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L202)

<a id="rule-6906237ce0d70"></a> `_cute_dsl_pack_fp4_weight`。抛出 `ValueError` 的分支条件为 `n % _CUTE_DSL_PACK_TILE_N` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L204)

<a id="rule-8eb6f4062593b"></a> `_cutedsl_available`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L24)

<a id="rule-e2019d7ef6041"></a> `_detect_arch_major`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L350)

<a id="rule-ed572dde57552"></a> `_ensure_cuda_tensors`。抛出 `RuntimeError` 的分支条件为 （`tensor` 对象不同于 `None`） 且 （以下条件不成立（`tensor.is_cuda`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L388)

<a id="rule-0e0ef4a479d8c"></a> `_expand_sparsity_tensor`。抛出 `ValueError` 的分支条件为 以下条件不成立（`can_expand`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L214)

<a id="rule-0d6e7de1dd386"></a> `_expand_sparsity_tensor`。抛出 `ValueError` 的分支条件为 以下条件不成立（`can_expand`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L53)

<a id="rule-88e506ae127b6"></a> `_ffpa_attn_varlen_cute`。抛出 `NotImplementedError` 的分支条件为 以下条件不成立（`MIN_SUPPORTED_HEAD_DIM` 不超过 `q.size(-1)` 不超过 `max_head_dim`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L489)

<a id="rule-e1f9d607be350"></a> `_ffpa_attn_varlen_cute`。抛出 `TypeError` 的分支条件为 `q.dtype` 不属于 `(torch.float16, torch.bfloat16)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L454)

<a id="rule-48ac074c4c873"></a> `_ffpa_attn_varlen_cute`。抛出 `TypeError` 的分支条件为 （`cu_seqlens_q.dtype` 不等于 `torch.int32`） 或 （`cu_seqlens_k.dtype` 不等于 `torch.int32`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L466)

<a id="rule-4d21099725473"></a> `_ffpa_attn_varlen_cute`。抛出 `TypeError` 的分支条件为 （`k.dtype` 不等于 `q.dtype`） 或 （`v.dtype` 不等于 `q.dtype`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L458)

<a id="rule-a463b0ddd13e9"></a> `_ffpa_attn_varlen_cute`。抛出 `ValueError` 的分支条件为 `k.shape` 不等于 `v.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L449)

<a id="rule-7a1931a09f8ca"></a> `_ffpa_attn_varlen_cute`。抛出 `ValueError` 的分支条件为 `q.size(-2) % k.size(-2)` 不等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L481)

<a id="rule-224e467cf0dae"></a> `_ffpa_attn_varlen_cute`。抛出 `ValueError` 的分支条件为 （`cu_seqlens_q.numel()` 不等于 `cu_seqlens_k.numel()`） 或 （`cu_seqlens_q.numel()` 小于 `2`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L470)

<a id="rule-910db2c49a67d"></a> `_ffpa_attn_varlen_cute`。抛出 `ValueError` 的分支条件为 （`q.dim()` 不等于 `3`） 或 （`k.dim()` 不等于 `3`） 或 （`v.dim()` 不等于 `3`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L444)

<a id="rule-b9eefeb16f749"></a> `_ffpa_attn_varlen_cute`。抛出 `ValueError` 的分支条件为 （以下条件不成立（`enable_gqa`）） 且 （`q.size(-2)` 不等于 `k.size(-2)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L475)

<a id="rule-e406306cf1bfd"></a> `_flash_attn_bwd`。抛出 `NotImplementedError` 的分支条件为 （`score_mod` 对象不同于 `None`） 且 （`arch // 10` 等于 `8`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1527)

<a id="rule-70cf26f9b5112"></a> `_flash_attn_bwd`。抛出 `ValueError` 的分支条件为 （`block_sparse_tensors` 对象不同于 `None`） 且 （`deterministic`） 且 （`normalized_block_sparse_tensors.dq_write_order` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1675)

<a id="rule-740336822cd71"></a> `_flash_attn_bwd`。抛出 `ValueError` 的分支条件为 （`block_sparse_tensors` 对象不同于 `None`） 且 （`deterministic`） 且 （`normalized_block_sparse_tensors.spt` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1686)

<a id="rule-edfbfb7e886fc"></a> `_flash_attn_bwd`。抛出 `ValueError` 的分支条件为 （`block_sparse_tensors` 对象不同于 `None`） 且 （`deterministic`） 且 （（`normalized_block_sparse_tensors.full_block_cnt` 对象不同于 `None`） 且 （`normalized_block_sparse_tensors.dq_write_order_full` 对象是 `None`））。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1682)

<a id="rule-6b3600490dbbc"></a> `_flash_attn_bwd`。断言要求 `all((t is None or t.is_cuda for t in (q, k, v, out, dout, lse, cu_seqlens_q, cu_seqlens_k)))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L937)

<a id="rule-56872416e3e9e"></a> `_flash_attn_bwd`。断言要求 `arch // 10` 属于 `[9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1350)

<a id="rule-7f1d4b86da011"></a> `_flash_attn_bwd`。断言要求 `arch // 10` 属于 `[9, 10, 11, 12]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L996)

<a id="rule-9d6dd83536adf"></a> `_flash_attn_bwd`。断言要求 `arch // 10` 属于 `[9, 10, 11]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L786)

<a id="rule-7d8e772b2ecc2"></a> `_flash_attn_bwd`。断言要求 `head_dim % alignment` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L944)

<a id="rule-5f22e9e4670b5"></a> `_flash_attn_bwd`。断言要求 `head_dim_v % alignment` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L945)

<a id="rule-df422ada8797e"></a> `_flash_attn_bwd`。断言要求 `head_dim` 不超过 `256`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L942)

<a id="rule-b5de957ac7014"></a> `_flash_attn_bwd`。断言要求 `lse.dtype` 等于 `torch.float32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1496)

<a id="rule-2c1d098857d11"></a> `_flash_attn_bwd`。断言要求 `lse.dtype` 等于 `torch.float32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1138)

<a id="rule-51c670d15b742"></a> `_flash_attn_bwd`。断言要求 `lse.dtype` 等于 `torch.float32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L936)

<a id="rule-2fa951e35dae1"></a> `_flash_attn_bwd`。断言要求 `num_head % num_head_kv` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1503)

<a id="rule-8d2877eee2b3c"></a> `_flash_attn_bwd`。断言要求 `num_head % num_head_kv` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1145)

<a id="rule-7e2125c21666a"></a> `_flash_attn_bwd`。断言要求 `num_head % num_head_kv` 等于 `0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L941)

<a id="rule-78ea829cc9992"></a> `_flash_attn_bwd`。断言要求 `q.dtype` 属于 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1489)

<a id="rule-5de09eb5a3804"></a> `_flash_attn_bwd`。断言要求 `q.dtype` 属于 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1131)

<a id="rule-4c067fa657a79"></a> `_flash_attn_bwd`。断言要求 `q.dtype` 属于 `[torch.float16, torch.bfloat16]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L927)

<a id="rule-3a87797fb8b94"></a> `_flash_attn_bwd`。断言要求 `q.dtype` 等于 `k.dtype` 等于 `v.dtype` 等于 `out.dtype` 等于 `dout.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1490)

<a id="rule-4b12fd07025bf"></a> `_flash_attn_bwd`。断言要求 `q.dtype` 等于 `k.dtype` 等于 `v.dtype` 等于 `out.dtype` 等于 `dout.dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1132)

<a id="rule-2429577ce93d5"></a> `_flash_attn_bwd`。断言要求 `q.dtype` 等于 `k.dtype` 等于 `v.dtype` 等于 `out.dtype` 等于 `dout.dtype`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L930)

<a id="rule-86efc8bf6e646"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。断言要求 `deterministic` 对象是 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1386)

<a id="rule-aecc7275e683f"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。断言要求 `deterministic` 对象是 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1028)

<a id="rule-8d5ab60a82b2b"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。断言要求 `mask_mod` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1385)

<a id="rule-e78dfe8815d54"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。断言要求 `mask_mod` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1027)

<a id="rule-bf535796d9976"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。断言要求 以下条件不成立（`block_sparse_tensors` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1383)

<a id="rule-76edcb7bfd3a9"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。断言要求 以下条件不成立（`block_sparse_tensors` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1025)

<a id="rule-dc2275476bae8"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。断言要求 （`score_mod` 对象是 `None`） 且 （`score_mod_bwd` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1384)

<a id="rule-1d26f2fd932dd"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。断言要求 （`score_mod` 对象是 `None`） 且 （`score_mod_bwd` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1026)

<a id="rule-040c7453e0662"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。断言要求 以下条件不成立（`is_varlen`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L832)

<a id="rule-28b57154f69ed"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。断言要求 （`window_size_left` 对象是 `None`） 且 （`window_size_right` 对象是 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L823)

<a id="rule-7ac6990f7e147"></a> `_flash_attn_bwd`。分支 `arch // 10 not in [10, 11]`。断言要求 `deterministic` 对象是 `False`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L954)

<a id="rule-634cd5b1c7a5c"></a> `_flash_attn_bwd`。分支 `compile_key not in _flash_attn_bwd.compile_cache；非（arch // 10 in [8, 12]）；非（arch // 10 == 9）；use_dedicated_hd256_kernel`。断言要求 `block_sparse_tensors` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1855)

<a id="rule-6b82bfcfa82a7"></a> `_flash_attn_bwd`。分支 `compile_key not in _flash_attn_bwd.compile_cache；非（arch // 10 in [8, 12]）；非（arch // 10 == 9）；use_dedicated_hd256_kernel`。断言要求 `dlse` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1857)

<a id="rule-454b0980c98cc"></a> `_flash_attn_bwd`。分支 `compile_key not in _flash_attn_bwd.compile_cache；非（arch // 10 in [8, 12]）；非（arch // 10 == 9）；use_dedicated_hd256_kernel`。断言要求 `softcap` 等于 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1854)

<a id="rule-6d637da55b9f1"></a> `_flash_attn_bwd`。分支 `compile_key not in _flash_attn_bwd.compile_cache；非（arch // 10 in [8, 12]）；非（arch // 10 == 9）；use_dedicated_hd256_kernel`。断言要求 （`seqused_q` 对象是 `None`） 且 （`seqused_k` 对象是 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1859)

<a id="rule-8a0dbb3a685d6"></a> `_flash_attn_bwd`。分支 `cu_seqlens_k is None`。断言要求 `k.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1465)

<a id="rule-a667c053312ae"></a> `_flash_attn_bwd`。分支 `cu_seqlens_k is None`。断言要求 `k.shape` 等于 `(batch_size, seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1107)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
