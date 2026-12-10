# PORTABLE · 调用与编译的必要条件（1）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-009f15c45324ff"></a> `_use_sm90_specialized(major, head_dim, head_dim_v)`。当 `_use_sm90_specialized(major, head_dim, head_dim_v)` 成立时，转到局部返回分支。 [__init__.py 第 211 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L211)

<a id="read-9d66160f1bf8c3"></a> `_use_sm90_specialized(major, head_dim, head_dim_v)`。当 `_use_sm90_specialized(major, head_dim, head_dim_v)` 成立时，转到局部返回分支。 [__init__.py 第 224 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L224)

<a id="read-552f43c7557584"></a> `acc_dtype != _cutlass.Float32 or lse_dtype != _cutlass.Float32`。当 （`acc_dtype` 不等于 `_cutlass.Float32`） 或 （`lse_dtype` 不等于 `_cutlass.Float32`） 成立时，返回 False。 [mla_config.py 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L169)

<a id="read-2243c9fb01e0a4"></a> `acc_dtype != _cutlass.Float32 or lse_dtype != _cutlass.Float32`。当 （`acc_dtype` 不等于 `_cutlass.Float32`） 或 （`lse_dtype` 不等于 `_cutlass.Float32`） 成立时，返回 False。 [mla_config.py 第 213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L213)

<a id="read-b99660b9099d5a"></a> `any((isinstance(s, torch.SymInt) for s in value.shape))`。当 `any((isinstance(s, torch.SymInt) for s in value.shape))` 成立时，返回 True。 [torch_library_op.py 第 55 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/torch_library_op.py#L55)

<a id="read-aeef330c371167"></a> `arch_major < 9`。当 `arch_major` 小于 `9` 成立时，返回 1。 [rmsnorm_config.py 第 355 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L355)

<a id="read-408164b589eefe"></a> `arch_major >= 10`。当 `arch_major` 至少为 `10` 成立时，转到局部返回分支。 [rmsnorm_config.py 第 127 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L127)

<a id="read-20fa3af0a6422e"></a> `arch_override is not None`。当 `arch_override` 对象不同于 `None` 成立时，转到局部返回分支。 [cute_dsl_utils.py 第 102 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cute_dsl_utils.py#L102)

<a id="read-9fb27124a3abde"></a> `candidate_kernel.tile == 16`。当 `candidate_kernel.tile` 等于 `16` 成立时，拒绝或抛错。 [test_cutez_autotune.py 第 898 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/tests/test_cutez_autotune.py#L898)

<a id="read-7e2a3a16a11354"></a> `cnt.device != idx.device`。当 `cnt.device` 不等于 `idx.device` 成立时，拒绝或抛错。 [block_sparsity.py 第 238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L238)

<a id="read-d299d029a31cc4"></a> `cnt.device != idx.device`。当 `cnt.device` 不等于 `idx.device` 成立时，拒绝或抛错。 [block_sparsity.py 第 77 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L77)

<a id="read-b65aba9608bd74"></a> `cnt.dtype != torch.int32 or idx.dtype != torch.int32`。当 （`cnt.dtype` 不等于 `torch.int32`） 或 （`idx.dtype` 不等于 `torch.int32`） 成立时，拒绝或抛错。 [block_sparsity.py 第 236 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L236)

<a id="read-272cc1b9560899"></a> `cnt.dtype != torch.int32 or idx.dtype != torch.int32`。当 （`cnt.dtype` 不等于 `torch.int32`） 或 （`idx.dtype` 不等于 `torch.int32`） 成立时，拒绝或抛错。 [block_sparsity.py 第 75 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L75)

<a id="read-d273a555fb121f"></a> `compute_capability not in _TMEM_MAX_ALLOC_COLUMNS_MAP`。当 `compute_capability` 不属于 `_TMEM_MAX_ALLOC_COLUMNS_MAP` 成立时，拒绝或抛错。 [compat.py 第 40 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/compat.py#L40)

<a id="read-b8ee75a3650090"></a> `const_expr(cute.rank(mQ.shape[0]) == 1)`。当 `const_expr(cute.rank(mQ.shape[0]) == 1)` 成立时，转到局部返回分支。 [seqlen_info.py 第 157 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/seqlen_info.py#L157)

<a id="read-d8fb9efa94f488"></a> `const_expr(cute.rank(mQ.shape[0]) == 1)`。当 `const_expr(cute.rank(mQ.shape[0]) == 1)` 成立时，转到局部返回分支。 [seqlen_info.py 第 172 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L172)

<a id="read-743171b9da744b"></a> `const_expr(cute.rank(mQ.shape[0]) == 1)`。当 `const_expr(cute.rank(mQ.shape[0]) == 1)` 成立时，转到局部返回分支。 [seqlen_info.py 第 161 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/seqlen_info.py#L161)

<a id="read-be21dd1e447e2f"></a> `cu_seqlens_q.dtype != torch.int32 or cu_seqlens_k.dtype != torch.int32`。当 （`cu_seqlens_q.dtype` 不等于 `torch.int32`） 或 （`cu_seqlens_k.dtype` 不等于 `torch.int32`） 成立时，拒绝或抛错。 [__init__.py 第 465 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L465)

<a id="read-78017288bbb0d1"></a> `device.type != 'cuda'`。当 `device.type` 不等于 `'cuda'` 成立时，返回 False。 [__init__.py 第 143 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L143)

<a id="read-d4de0ab33e1bfb"></a> `device.type != 'cuda'`。当 `device.type` 不等于 `'cuda'` 成立时，返回 False。 [__init__.py 第 175 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L175)

<a id="read-a38deba86c6431"></a> `device_capacity in _hw_descriptors`。当 `device_capacity` 属于 `_hw_descriptors` 成立时，转到局部返回分支。 [nvmmh_heuristic.py 第 47 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/nvmmh_heuristic.py#L47)

<a id="read-487e3ea891c625"></a> `dtype == torch.bfloat16`。当 `dtype` 等于 `torch.bfloat16` 成立时，返回预设值。 [moe_utils.py 第 130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L130)

<a id="read-974e4ec7762228"></a> `dtype == torch.float16`。当 `dtype` 等于 `torch.float16` 成立时，返回 2。 [__init__.py 第 592 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L592)

<a id="read-62bb93c65878a0"></a> `dtype == torch.float16`。当 `dtype` 等于 `torch.float16` 成立时，返回预设值。 [moe_utils.py 第 128 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L128)

<a id="read-d62baa8aa7cfb0"></a> `dtype == torch.float32`。当 `dtype` 等于 `torch.float32` 成立时，返回 1。 [__init__.py 第 590 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L590)

<a id="read-3f2924cdeb4b9f"></a> `dtype == torch.float8_e4m3fn`。当 `dtype` 等于 `torch.float8_e4m3fn` 成立时，返回预设值。 [moe_utils.py 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L132)

<a id="read-e263a628ff91e3"></a> `dtype == torch.uint8`。当 `dtype` 等于 `torch.uint8` 成立时，返回预设值。 [moe_utils.py 第 134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L134)

<a id="read-edbeacf00f3ee1"></a> `dtype is None`。当 `dtype` 对象是 `None` 成立时，返回 0。 [__init__.py 第 588 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L588)

<a id="read-21e522ef3b9c46"></a> `dtype is None`。当 `dtype` 对象是 `None` 成立时，返回 None。 [compile_utils.py 第 11 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/compile_utils.py#L11)

<a id="read-83d29895f38121"></a> `dtype not in JAX_TO_CUTLASS_DTYPE`。当 `dtype` 不属于 `JAX_TO_CUTLASS_DTYPE` 成立时，拒绝或抛错。 [jax_utils.py 第 37 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/jax_utils.py#L37)

<a id="read-b3a674fffeee01"></a> `dtype not in dtype_map`。当 `dtype` 不属于 `dtype_map` 成立时，拒绝或抛错。 [utils.py 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L80)

<a id="read-cb96e4e46bfd8f"></a> `full_cnt is not None and mask_cnt.device != full_cnt.device`。当 （`full_cnt` 对象不同于 `None`） 且 （`mask_cnt.device` 不等于 `full_cnt.device`） 成立时，拒绝或抛错。 [block_sparsity.py 第 442 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L442)

<a id="read-a166dc78b8f7af"></a> `full_cnt is not None and mask_cnt.device != full_cnt.device`。当 （`full_cnt` 对象不同于 `None`） 且 （`mask_cnt.device` 不等于 `full_cnt.device`） 成立时，拒绝或抛错。 [block_sparsity.py 第 257 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L257)

<a id="read-d8f8c767bdc26b"></a> `grad.shape != y.shape`。当 `grad.shape` 不等于 `y.shape` 成立时，拒绝或抛错。 [benchmark.py 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark.py#L51)

<a id="read-0b28c72dccfbb1"></a> `grad.shape != y.shape`。当 `grad.shape` 不等于 `y.shape` 成立时，拒绝或抛错。 [benchmark.py 第 93 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark.py#L93)

<a id="read-5dddc801704923"></a> `hasattr(cute.arch, <literal>)`。当 `hasattr(cute.arch, 'get_max_tmem_alloc_cols')` 成立时，转到局部返回分支。 [compat.py 第 38 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/compat.py#L38)

<a id="read-90ec329b25076c"></a> `hasattr(layout, <literal>)`。当 `hasattr(layout, 'outer')` 成立时，转到局部返回分支。 [tensor_spec.py 第 356 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L356)

<a id="read-b7ea4bed69ab83"></a> `head_dim == 0 or head_dim % k_gran != 0`。当 （`head_dim` 等于 `0`） 或 （`head_dim % k_gran` 不等于 `0`） 成立时，拒绝或抛错。 [config.py 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/config.py#L104)

<a id="read-653bb9dee93974"></a> `in_dtype not in [_cutlass.Float16, _cutlass.BFloat16]`。当 `in_dtype` 不属于 `[_cutlass.Float16, _cutlass.BFloat16]` 成立时，返回 False。 [mla_config.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L165)

<a id="read-2dc48d0176da42"></a> `in_dtype not in [_cutlass.Float8E4M3FN]`。当 `in_dtype` 不属于 `[_cutlass.Float8E4M3FN]` 成立时，返回 False。 [mla_config.py 第 209 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L209)

<a id="read-8eddd8e860517f"></a> `is_tuple(dst_shape)`。当 `is_tuple(dst_shape)` 成立时，转到局部返回分支。 [int_tuple.py 第 201 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L201)

<a id="read-b3b2dcdf54b140"></a> `is_tuple(dst_shape)`。当 `is_tuple(dst_shape)` 成立时，转到局部返回分支。 [int_tuple.py 第 196 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L196)

<a id="read-be955cdb104f87"></a> `is_tuple(dst_shape)`。当 `is_tuple(dst_shape)` 成立时，转到局部返回分支。 [int_tuple.py 第 196 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L196)

<a id="read-3b6f5f7a4fafb9"></a> `isinstance(shape, tuple) and mode < len(shape)`。当 （`isinstance(shape, tuple)`） 且 （`mode` 小于 `len(shape)`） 成立时，转到局部返回分支。 [cute_tensor_indexing.py 第 47 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor_indexing.py#L47)

<a id="read-2ca7fd3adc386d"></a> `isinstance(value, np.dtype)`。当 `isinstance(value, np.dtype)` 成立时，转到局部返回分支。 [jax_utils.py 第 68 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/jax_utils.py#L68)

<a id="read-a5ba6e3b889bba"></a> `k.dtype != q.dtype or v.dtype != q.dtype`。当 （`k.dtype` 不等于 `q.dtype`） 或 （`v.dtype` 不等于 `q.dtype`） 成立时，拒绝或抛错。 [__init__.py 第 457 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L457)

<a id="read-b5ddc82c6f84db"></a> `k.shape != v.shape`。当 `k.shape` 不等于 `v.shape` 成立时，拒绝或抛错。 [__init__.py 第 448 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L448)

<a id="read-57b17678dd928d"></a> `len(x.shape) != rank`。当 `len(x.shape)` 不等于 `rank` 成立时，拒绝或抛错。 [jax_utils.py 第 43 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/jax_utils.py#L43)

<a id="read-4e04c33b53214a"></a> `logical_device < len(visible_devices)`。当 `logical_device` 小于 `len(visible_devices)` 成立时，转到局部返回分支。 [autotuner.py 第 54 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/autotuner.py#L54)

<a id="read-c0d77072ecd79d"></a> `mask_block_cnt is None or mask_block_idx is None`。当 （`mask_block_cnt` 对象是 `None`） 或 （`mask_block_idx` 对象是 `None`） 成立时，拒绝或抛错。 [block_sparsity.py 第 352 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L352)

<a id="read-2d97184aadb8d5"></a> `mask_block_cnt is None or mask_block_idx is None`。当 （`mask_block_cnt` 对象是 `None`） 或 （`mask_block_idx` 对象是 `None`） 成立时，拒绝或抛错。 [block_sparsity.py 第 169 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L169)

<a id="read-3adf63162b76c2"></a> `mask_block_cnt.ndim != 3 or mask_block_idx.ndim != 4`。当 （`mask_block_cnt.ndim` 不等于 `3`） 或 （`mask_block_idx.ndim` 不等于 `4`） 成立时，拒绝或抛错。 [block_sparsity.py 第 354 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L354)

<a id="read-0ca6e30cc80e1d"></a> `mask_block_cnt.ndim != 3 or mask_block_idx.ndim != 4`。当 （`mask_block_cnt.ndim` 不等于 `3`） 或 （`mask_block_idx.ndim` 不等于 `4`） 成立时，拒绝或抛错。 [block_sparsity.py 第 171 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L171)

<a id="read-174fa05f7d6a21"></a> `mask_block_cnt.shape[2] != mask_block_idx.shape[2]`。当 `mask_block_cnt.shape[2]` 不等于 `mask_block_idx.shape[2]` 成立时，拒绝或抛错。 [block_sparsity.py 第 370 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L370)

<a id="read-2da26504c73a17"></a> `mask_block_cnt.shape[2] != mask_block_idx.shape[2]`。当 `mask_block_cnt.shape[2]` 不等于 `mask_block_idx.shape[2]` 成立时，拒绝或抛错。 [block_sparsity.py 第 187 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L187)

<a id="read-b7367a3636222c"></a> `mask_block_idx.shape[3] != expected_n_blocks`。当 `mask_block_idx.shape[3]` 不等于 `expected_n_blocks` 成立时，拒绝或抛错。 [block_sparsity.py 第 189 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L189)

<a id="read-816c3f67dc3ed3"></a> `mask_block_idx.shape[3] > expected_n_blocks`。当 `mask_block_idx.shape[3]` 大于 `expected_n_blocks` 成立时，拒绝或抛错。 [block_sparsity.py 第 374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L374)

<a id="read-8c05e4ffdc88c9"></a> `mask_cnt is None or mask_idx is None`。当 （`mask_cnt` 对象是 `None`） 或 （`mask_idx` 对象是 `None`） 成立时，拒绝或抛错。 [block_sparsity.py 第 430 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L430)

<a id="read-8f2f03b4971227"></a> `mask_cnt is None or mask_idx is None`。当 （`mask_cnt` 对象是 `None`） 或 （`mask_idx` 对象是 `None`） 成立时，拒绝或抛错。 [block_sparsity.py 第 245 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L245)

<a id="read-7d74f9ad9ca0fd"></a> `mask_name in STATIC_MASKS`。当 `mask_name` 属于 `STATIC_MASKS` 成立时，转到局部返回分支。 [mask_mod_definitions.py 第 304 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/mask_mod_definitions.py#L304)

<a id="read-09288749879de3"></a> `mask_name not in PARAMETERIZED_MASK_FACTORIES`。当 `mask_name` 不属于 `PARAMETERIZED_MASK_FACTORIES` 成立时，拒绝或抛错。 [mask_mod_definitions.py 第 307 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/mask_mod_definitions.py#L307)

<a id="read-fe912d27e4efc4"></a> `mma_mn != self.SUPPORTED_MMA_TILE_MN`。当 `mma_mn` 不等于 `self.SUPPORTED_MMA_TILE_MN` 成立时，拒绝或抛错。 [config.py 第 97 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/config.py#L97)

<a id="read-ee12cd93074541"></a> `mma_qk_tiler_mn[0] != mma_pv_tiler_mn[0] or mma_qk_tiler_mn[0] != 128`。当 （`mma_qk_tiler_mn[0]` 不等于 `mma_pv_tiler_mn[0]`） 或 （`mma_qk_tiler_mn[0]` 不等于 `128`） 成立时，返回 False。 [mla_config.py 第 173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L173)

<a id="read-9542bfd95f3dd0"></a> `mma_qk_tiler_mn[0] != mma_pv_tiler_mn[0] or mma_qk_tiler_mn[0] != 128`。当 （`mma_qk_tiler_mn[0]` 不等于 `mma_pv_tiler_mn[0]`） 或 （`mma_qk_tiler_mn[0]` 不等于 `128`） 成立时，返回 False。 [mla_config.py 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L217)

<a id="read-5254b3956ea820"></a> `mma_qk_tiler_mn[1] % page_size != 0 or page_size == 1`。当 （`mma_qk_tiler_mn[1] % page_size` 不等于 `0`） 或 （`page_size` 等于 `1`） 成立时，返回 False。 [mla_config.py 第 171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L171)

<a id="read-906de8b473f599"></a> `mma_qk_tiler_mn[1] % page_size != 0 or page_size == 1`。当 （`mma_qk_tiler_mn[1] % page_size` 不等于 `0`） 或 （`page_size` 等于 `1`） 成立时，返回 False。 [mla_config.py 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L215)

<a id="read-de4872c68c9f71"></a> `ndim_in == 2`。当 `ndim_in` 等于 `2` 成立时，转到局部返回分支。 [gemm_blockscaled_interface.py 第 95 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_blockscaled_interface.py#L95)

<a id="read-e3ac64c837be22"></a> `non_boundary_cute_mask != non_boundary_ref_mask`。当 `non_boundary_cute_mask` 不等于 `non_boundary_ref_mask` 成立时，转到局部返回分支。 [test_block_sparsity.py 第 142 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L142)

<a id="read-d03a84dd880b59"></a> `non_boundary_cute_mask != non_boundary_ref_mask`。当 `non_boundary_cute_mask` 不等于 `non_boundary_ref_mask` 成立时，转到局部返回分支。 [test_block_sparsity.py 第 142 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L142)

<a id="read-568533bf048801"></a> `non_boundary_vl_mask != non_boundary_ref_mask`。当 `non_boundary_vl_mask` 不等于 `non_boundary_ref_mask` 成立时，转到局部返回分支。 [test_block_sparsity.py 第 578 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L578)

<a id="read-1d20366ecc7b7a"></a> `not MIN_SUPPORTED_HEAD_DIM <= q.size(-1) <= max_head_dim`。当 以下条件不成立（`MIN_SUPPORTED_HEAD_DIM` 不超过 `q.size(-1)` 不超过 `max_head_dim`） 成立时，拒绝或抛错。 [__init__.py 第 488 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L488)

<a id="read-1d808e8ca0afeb"></a> `not is_compile_only() or A is None or isinstance(A.shape[0], torch.SymInt)`。当 （以下条件不成立（`is_compile_only()`）） 或 （`A` 对象是 `None`） 或 （`isinstance(A.shape[0], torch.SymInt)`） 成立时，转到局部返回分支。 [gemm_interface.py 第 1714 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1714)

<a id="read-5e07b4cbf2ae97"></a> `not is_compile_only() or isinstance(A.shape[0], torch.SymInt)`。当 （以下条件不成立（`is_compile_only()`）） 或 （`isinstance(A.shape[0], torch.SymInt)`） 成立时，转到局部返回分支。 [gemm_interface.py 第 1918 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1918)

<a id="read-576f586cfd30df"></a> `not isinstance(mask_block_cnt, torch.Tensor)`。当 以下条件不成立（`isinstance(mask_block_cnt, torch.Tensor)`） 成立时，转到局部返回分支。 [test_block_sparsity.py 第 66 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L66)

<a id="read-78352bc570cdce"></a> `not isinstance(mask_block_cnt, torch.Tensor)`。当 以下条件不成立（`isinstance(mask_block_cnt, torch.Tensor)`） 成立时，转到局部返回分支。 [test_block_sparsity.py 第 66 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L66)

<a id="read-bb84cba6fc0a04"></a> `not min_head_dim <= head_dim_q <= max_head_dim`。当 以下条件不成立（`min_head_dim` 不超过 `head_dim_q` 不超过 `max_head_dim`） 成立时，拒绝或抛错。 [__init__.py 第 270 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L270)

<a id="read-47fd240481c2e9"></a> `not use_sm90 and head_dim_q % SM80_FWD_SPLIT_D_CHUNK != 0`。当 （以下条件不成立（`use_sm90`）） 且 （`head_dim_q % SM80_FWD_SPLIT_D_CHUNK` 不等于 `0`） 成立时，拒绝或抛错。 [__init__.py 第 275 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L275)

<a id="read-9716c2f96400fb"></a> `out_dtype not in [_cutlass.Float16, _cutlass.BFloat16]`。当 `out_dtype` 不属于 `[_cutlass.Float16, _cutlass.BFloat16]` 成立时，返回 False。 [mla_config.py 第 167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L167)

<a id="read-a5acb4f47eacba"></a> `out_dtype not in [_cutlass.Float8E4M3FN, _cutlass.BFloat16]`。当 `out_dtype` 不属于 `[_cutlass.Float8E4M3FN, _cutlass.BFloat16]` 成立时，返回 False。 [mla_config.py 第 211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_config.py#L211)

<a id="read-1250b6b51e1321"></a> `output is not None and output.dtype != torch.bfloat16`。当 （`output` 对象不同于 `None`） 且 （`output.dtype` 不等于 `torch.bfloat16`） 成立时，拒绝或抛错。 [b12x_moe.py 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/b12x_moe.py#L158)

<a id="read-9c7072dd9853cb"></a> `output.dtype not in (torch.float16, torch.bfloat16)`。当 `output.dtype` 不属于 `(torch.float16, torch.bfloat16)` 成立时，拒绝或抛错。 [moe_utils.py 第 365 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/moe_utils.py#L365)

<a id="read-507386175a05d5"></a> `output_dtype != torch.bfloat16`。当 `output_dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [b12x_moe.py 第 153 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/b12x_moe.py#L153)

<a id="read-26504bdba6949c"></a> `output_dtype != torch.bfloat16`。当 `output_dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [b12x_moe.py 第 314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/b12x_moe.py#L314)

<a id="read-a5f1f74b49762f"></a> `q.device.type != 'cuda'`。当 `q.device.type` 不等于 `'cuda'` 成立时，拒绝或抛错。 [__init__.py 第 249 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L249)

<a id="read-f75ba0551a0c89"></a> `q.dtype not in (torch.float16, torch.bfloat16)`。当 `q.dtype` 不属于 `(torch.float16, torch.bfloat16)` 成立时，拒绝或抛错。 [__init__.py 第 280 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L280)

<a id="read-9887d2f2a78271"></a> `q.dtype not in (torch.float16, torch.bfloat16)`。当 `q.dtype` 不属于 `(torch.float16, torch.bfloat16)` 成立时，拒绝或抛错。 [__init__.py 第 453 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L453)

<a id="read-ae57785ec0a55c"></a> `q.ndim < 3 or k.ndim < 3`。当 （`q.ndim` 小于 `3`） 或 （`k.ndim` 小于 `3`） 成立时，拒绝或抛错。 [__init__.py 第 986 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L986)

<a id="read-218cc13cdae785"></a> `quantiles`。当 `quantiles` 成立时，转到局部返回分支。 [bench_utils.py 第 153 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/bench/bench_utils.py#L153)

<a id="read-a6cbefa0b152ad"></a> `sm not in configs`。当 `sm` 不属于 `configs` 成立时，拒绝或抛错。 [gemm_interface.py 第 1279 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1279)

<a id="read-9abb123d0347e2"></a> `smem_max <= 0`。当 `smem_max` 不超过 `0` 成立时，转到局部返回分支。 [rmsnorm_config.py 第 332 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L332)

[返回PORTABLE 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)
