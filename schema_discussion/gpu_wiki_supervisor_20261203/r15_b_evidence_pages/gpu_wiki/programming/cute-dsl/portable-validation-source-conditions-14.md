# PORTABLE · 输入与测试条件（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cad2013c937b7"></a> `_flash_attn_fwd_combine`。断言要求 `out_partial.stride(-1)` 等于 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1887)

<a id="rule-598488d9e6f86"></a> `_flash_attn_fwd_combine`。断言要求 （`out_partial.is_cuda`） 且 （`lse_partial.is_cuda`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1886)

<a id="rule-303f39c1c7de6"></a> `_flash_attn_fwd_combine`。分支 `lse is not None`。断言要求 `lse.dtype` 等于 `torch.float32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1902)

<a id="rule-be6603c8214f9"></a> `_flash_attn_fwd_combine`。分支 `lse is not None`。断言要求 `lse.shape` 等于 `lse_partial.shape[1:]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1901)

<a id="rule-49915434a199b"></a> `_flash_attn_fwd_combine`。分支 `not is_fake_mode()`。断言要求 （`out_partial.is_cuda`） 且 （`lse_partial.is_cuda`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2959)

<a id="rule-91f8a8dc9edae"></a> `_flash_attn_fwd_combine`。分支 `not is_fake_mode()`。断言要求 （`out_partial.is_cuda`） 且 （`lse_partial.is_cuda`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1922)

<a id="rule-e959d4ac140bb"></a> `_flash_attn_fwd_combine`。分支 `t is not None`。断言要求 `t.dtype` 等于 `torch.int32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1911)

<a id="rule-1da932e37f75f"></a> `_flash_attn_fwd_combine`。分支 `t is not None`。断言要求 `t.is_contiguous()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2971)

<a id="rule-2fc83abcc0f2b"></a> `_flash_attn_fwd_combine`。分支 `t is not None`。断言要求 `t.is_contiguous()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1934)

<a id="rule-29501809e9ad8"></a> `_flash_attn_fwd_combine`。分支 `t is not None`。断言要求 `t.is_contiguous()`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1913)

<a id="rule-a59e6b0863448"></a> `_flash_attn_fwd_combine`。分支 `t is not None`。断言要求 `t.is_cuda`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1912)

<a id="rule-70502bb5828bb"></a> `_flash_attn_fwd_combine`。分支 `t is not None；not is_fake_mode()`。断言要求 `t.is_cuda`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L2970)

<a id="rule-6854bd71517be"></a> `_flash_attn_fwd_combine`。分支 `t is not None；not is_fake_mode()`。断言要求 `t.is_cuda`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1933)

<a id="rule-2420a704c7590"></a> `_forward_impl_for_device`。抛出 `NotImplementedError` 的分支条件为 `major` 小于 `8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L208)

<a id="rule-c59e1762ff808"></a> `_generate_varlen_inputs`。断言要求 `len(seqlens_k)` 等于 `batch_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L633)

<a id="rule-62674a693e4c2"></a> `_get_device_arch`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L91)

<a id="rule-1c6b23584c148"></a> `_get_device_arch`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L97)

<a id="rule-6db7849988bac"></a> `_get_device_arch`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L121)

<a id="rule-002c4c3d916bf"></a> `_get_device_arch`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L113)

<a id="rule-9f905614de730"></a> `_get_device_capacity_cached`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cute_dsl_utils.py#L104)

<a id="rule-591bbdc4f540b"></a> `_get_gpu_arch`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L61)

<a id="rule-955580a189f25"></a> `_get_max_tmem_alloc_cols`。抛出 `ValueError` 的分支条件为 `compute_capability` 不属于 `_TMEM_MAX_ALLOC_COLUMNS_MAP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L64)

<a id="rule-42590aa31eebf"></a> `_get_max_tmem_alloc_cols`。抛出 `ValueError` 的分支条件为 `compute_capability` 不属于 `_TMEM_MAX_ALLOC_COLUMNS_MAP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L63)

<a id="rule-5130e47ddbab4"></a> `_hadamard_thread_col`。断言要求 `n` 等于 `1 << log_n`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L527)

<a id="rule-4385e13f32abf"></a> `_hadamard_transform_fwd`。断言要求 `2` 不超过 `N` 不超过 `_MAX_N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L837)

<a id="rule-3d0da12c8ae74"></a> `_hadamard_transform_fwd`。断言要求 `out.shape` 等于 `x.shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L831)

<a id="rule-6eb8520e82835"></a> `_hadamard_transform_fwd`。断言要求 `x.dim()` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L830)

<a id="rule-9bf4f91992f2e"></a> `_hadamard_transform_fwd`。断言要求 `x.dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L833)

<a id="rule-00a532bdc945a"></a> `_hadamard_transform_fwd`。断言要求 `x.dtype` 等于 `out.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L832)

<a id="rule-12b43d416b87f"></a> `_index_uses_ellipsis`。返回 `True` 的分支条件为 `idx` 对象是 `Ellipsis`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor_indexing.py#L33)

<a id="rule-3f2fe6bbea0c3"></a> `_intern_region`。抛出 `ValueError` 的分支条件为 `region_id` 大于 `255`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L33)

<a id="rule-785aad2c59c76"></a> `_is_cache_key_scalar`。返回 `True` 的分支条件为 `isinstance(v, _CACHE_KEY_PRIMITIVES)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L239)

<a id="rule-86574db15c730"></a> `_launch_rotary`。断言要求 （`cos.dtype` 等于 `sin.dtype`） 且 （`cos.shape` 等于 `sin.shape`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L354)

<a id="rule-9f57191826fab"></a> `_launch_rotary`。断言要求 （`x.stride(-1)` 等于 `1`） 且 （`out.stride(-1)` 等于 `1`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L351)

<a id="rule-5f1d9cba193c6"></a> `_load_from_artifact`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`data`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L190)

<a id="rule-fdc301090e0c8"></a> `_load_from_artifact`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`sha256`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L182)

<a id="rule-aa0ecb45bf33d"></a> `_load_from_local`。抛出 `FileNotFoundError` 的分支条件为 `(非（os.path.exists(so_path)）) and (非（os.path.exists(o_path)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L220)

<a id="rule-86e4548651b8e"></a> `_log2_exact`。断言要求 （`n` 至少为 `1`） 且 （`n & n - 1` 等于 `0`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L55)

<a id="rule-f8f296abae0e2"></a> `_make_tiled_tma_atom_from_cta_v_map`。抛出 `TypeError` 的分支条件为 （`internal_type` 对象不同于 `None`） 且 （以下条件不成立（`isinstance(internal_type, NumericMeta)`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L66)

<a id="rule-385c39a79f6da"></a> `_make_tiled_tma_atom_from_cta_v_map`。抛出 `ValueError` 的分支条件为 （`isinstance(op, cpasync.CopyBulkTensorTileG2SMulticastOp)`） 且 （`num_multicast` 小于 `1`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L101)

<a id="rule-643c4c3e3bbde"></a> `_make_tiled_tma_atom_from_cta_v_map`。抛出 `ValueError` 的分支条件为 （`isinstance(op, cpasync.CopyBulkTensorTileG2SOp)`） 且 （`num_multicast` 不等于 `1`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L80)

<a id="rule-d9831db52538d"></a> `_make_to._to`。抛出 `ValueError` 的分支条件为 `self.memspace` 不等于 `cute.AddressSpace.rmem`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor.py#L37)

<a id="rule-b64c67b2997de"></a> `_moe_core_impl`。抛出 `ValueError` 的分支条件为 `(非（activation == 'silu'）) and (非（activation == 'relu2'）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/fused_moe.py#L247)

<a id="rule-c76d646d888e1"></a> `_moe_core_impl`。分支 `非（moe_output is None）`。断言要求 `moe_output.size(0)` 等于 `num_tokens`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/fused_moe.py#L203)

<a id="rule-03d97adab8f0c"></a> `_normalize_varlen_custom_op_inputs`。抛出 `NotImplementedError` 的分支条件为 `aux_tensors` 对象不同于 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L977)

<a id="rule-15fd773557c4d"></a> `_normalize_varlen_custom_op_inputs`。抛出 `NotImplementedError` 的分支条件为 `score_mod` 对象不同于 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L973)

<a id="rule-5613df0188d65"></a> `_normalize_varlen_custom_op_inputs`。抛出 `TypeError` 的分支条件为 （以下条件不成立（`isinstance(window_size, tuple)`）） 或 （`len(window_size)` 不等于 `2`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L981)

<a id="rule-823d8f88a13e7"></a> `_normalize_varlen_custom_op_inputs`。抛出 `ValueError` 的分支条件为 `max_seqlen_k` 对象是 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L969)

<a id="rule-cf3a8129857a3"></a> `_normalize_varlen_custom_op_inputs`。抛出 `ValueError` 的分支条件为 `max_seqlen_q` 对象是 `None`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L965)

<a id="rule-ece5427957bc5"></a> `_normalize_varlen_custom_op_inputs`。抛出 `ValueError` 的分支条件为 （`cu_seqlens_q` 对象是 `None`） 或 （`cu_seqlens_k` 对象是 `None`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L961)

<a id="rule-c1b452a8cfdde"></a> `_normalize_varlen_custom_op_inputs`。抛出 `ValueError` 的分支条件为 （`pack_gqa` 对象是 `None`） 且 （（`q.ndim` 小于 `3`） 或 （`k.ndim` 小于 `3`））。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L987)

<a id="rule-112e02f354919"></a> `_nvfp4_4over6_error_strict_from_packed`。抛出 `ValueError` 的分支条件为 `(非（cutlass.const_expr(nvfp4_4over6_config.err_mode == NVFP44Over6ErrMode.MSE)）) and (非（cutlass.const_expr(nvfp4_4over6_config.err_mode == NVFP44Over6ErrMode.MAE)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L1582)

<a id="rule-deb56e6bde9ac"></a> `_nvfp4_4over6_fp16_error`。抛出 `ValueError` 的分支条件为 `(非（cutlass.const_expr(nvfp4_4over6_config.err_mode == NVFP44Over6ErrMode.MSE)）) and (非（cutlass.const_expr(nvfp4_4over6_config.err_mode == NVFP44Over6ErrMode.MAE)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L1546)

<a id="rule-f21f90b7254e7"></a> `_pack_fp4_e2m1fn_codes`。抛出 `TypeError` 的分支条件为 `codes.dtype` 不等于 `torch.uint8`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L122)

<a id="rule-05c0c56e4fa77"></a> `_parse_arch_str`。抛出 `ValueError` 的分支条件为 以下条件不成立（`match`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L71)

<a id="rule-422bbf8358950"></a> `_parse_arch_str`。抛出 `ValueError` 的分支条件为 以下条件不成立（`match`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L77)

<a id="rule-1a45e71158241"></a> `_parse_arch_str`。抛出 `ValueError` 的分支条件为 以下条件不成立（`match`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cute_dsl_utils.py#L89)

<a id="rule-66e6e1b364f0d"></a> `_parse_arch_str`。抛出 `ValueError` 的分支条件为 以下条件不成立（`match`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L102)

<a id="rule-0965e9e157dc9"></a> `_pick_tile_shape`。抛出 `ValueError` 的分支条件为 `num_qo_heads % num_kv_heads` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L65)

<a id="rule-6a1220b2a7403"></a> `_require_cute_supported`。抛出 `NotImplementedError` 的分支条件为 `major` 小于 `8`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L259)

<a id="rule-847eda17cda02"></a> `_require_cute_supported`。抛出 `NotImplementedError` 的分支条件为 以下条件不成立（`min_head_dim` 不超过 `head_dim_q` 不超过 `max_head_dim`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L271)

<a id="rule-5f32066201057"></a> `_require_cute_supported`。抛出 `NotImplementedError` 的分支条件为 （`k.size(-1)` 不等于 `q.size(-1)`） 或 （`v.size(-1)` 不等于 `q.size(-1)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L286)

<a id="rule-7155f1f29d5c5"></a> `_require_cute_supported`。抛出 `NotImplementedError` 的分支条件为 （以下条件不成立（`use_sm90`）） 且 （`head_dim_q % SM80_FWD_SPLIT_D_CHUNK` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L276)

<a id="rule-0f445f25243f3"></a> `_require_cute_supported`。抛出 `RuntimeError` 的分支条件为 `q.device.type` 不等于 `'cuda'`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L250)

<a id="rule-d23eeb7133d12"></a> `_require_cute_supported`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L254)

<a id="rule-c8f35a215d5c6"></a> `_require_cute_supported`。抛出 `TypeError` 的分支条件为 `q.dtype` 不属于 `(torch.float16, torch.bfloat16)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L281)

<a id="rule-d3d96f3411082"></a> `_resolve_causal_local_window`。抛出 `ValueError` 的分支条件为 （（`window_size_left` 对象不同于 `None`） 或 （`window_size_right` 对象不同于 `None`）） 且 （`causal`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L501)

<a id="rule-ee7a78b6fc6c1"></a> `_resolve_causal_local_window`。抛出 `ValueError` 的分支条件为 （（`window_size_left` 对象不同于 `None`） 或 （`window_size_right` 对象不同于 `None`）） 且 （`mask_mod` 对象不同于 `None`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L503)

<a id="rule-dec4ea3c14086"></a> `_resolve_impl`。抛出 `ValueError` 的分支条件为 `requested` 不属于 `VALID_IMPLS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_dispatch.py#L66)

<a id="rule-d3649de8938a3"></a> `_resolve_impl`。抛出 `ValueError` 的分支条件为 （`requested` 等于 `'monolithic'`） 且 （`needs_modular` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_dispatch.py#L76)

<a id="rule-ac2babc5cc1a3"></a> `_resolve_key_values`。抛出 `AutotuneError` 的分支条件为 `name` 不属于 `all_args`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/compiler.py#L68)

<a id="rule-67ef7d2efac57"></a> `_rmsnorm_bwd`。断言要求 `x.dim()` 属于 `(2, 3)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1156)

<a id="rule-4714d12acaa14"></a> `_rmsnorm_bwd`。断言要求 `x.dtype` 属于 `supported_types`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1158)

<a id="rule-64995308733e0"></a> `_rmsnorm_bwd`。分支 `dresidual is not None`。断言要求 `dresidual.dtype` 属于 `supported_types`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1169)

<a id="rule-10cb627600f55"></a> `_rmsnorm_bwd`。分支 `dresidual is not None`。断言要求 `dresidual.shape` 等于 `x.shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1168)

<a id="rule-095d5546d3a9b"></a> `_rmsnorm_bwd`。分支 `dresidual_out is not None`。断言要求 `dresidual_out.dtype` 属于 `supported_types`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1164)

<a id="rule-26f4bacd8a55d"></a> `_rmsnorm_bwd`。分支 `dresidual_out is not None`。断言要求 `dresidual_out.shape` 等于 `x.shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1163)

<a id="rule-cc1395deaaf5d"></a> `_rmsnorm_bwd`。分支 `dw_partial is None and db_partial is None`。断言要求 `sm_count` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1175)

<a id="rule-ad5e27ad63b4c"></a> `_rmsnorm_bwd`。分支 `weight is not None`。断言要求 `weight.dtype` 属于 `supported_types`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1161)

<a id="rule-f9fc45eca2594"></a> `_rmsnorm_fwd`。断言要求 `x.dtype` 属于 `supported_types`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L385)

<a id="rule-2a94ebcc0891e"></a> `_rmsnorm_fwd`。分支 `residual is not None`。断言要求 `residual.dtype` 属于 `supported_types`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L389)

<a id="rule-13c920dd56748"></a> `_rmsnorm_fwd`。分支 `weight is not None`。断言要求 `weight.dtype` 属于 `supported_types`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L387)

<a id="rule-c9089da41d9ab"></a> `_rotary_inplace_bwd`。断言要求 `max_seqlen` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L448)

<a id="rule-fe619b457f0c1"></a> `_run_blockscaled_gemm_python_interface`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_multi_gpu_cute_dsl_blockscaled_gemm_fusion.py#L75)

<a id="rule-8b275a92b94d0"></a> `_run_blockscaled_gemm_python_interface`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_multi_gpu_cute_dsl_blockscaled_gemm_fusion.py#L208)

<a id="rule-e3dd53b7c4e1c"></a> `_run_correctness_worker`。断言要求 `rank` 至少为 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L409)

<a id="rule-c96550a67c4ec"></a> `_run_mask_test`。抛出 `ValueError` 的分支条件为 `(非（kv_mode == 'mha'）) and (非（kv_mode == 'gqa'）) and (非（kv_mode == 'mqa'）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L211)

<a id="rule-d2c7e664f84b7"></a> `_run_mask_test`。抛出 `ValueError` 的分支条件为 `(非（kv_mode == 'mha'）) and (非（kv_mode == 'gqa'）) and (非（kv_mode == 'mqa'）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L304)

<a id="rule-2fe8a71ae65db"></a> `_run_mask_test`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L416)

<a id="rule-20d55aeed9539"></a> `_run_mask_test`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_ref.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L375)

<a id="rule-6939e93a0036c"></a> `_run_mask_test`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L378)

<a id="rule-15363af4f9587"></a> `_run_mask_test`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L379)

<a id="rule-438468edea681"></a> `_run_mask_test`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L376)

<a id="rule-5c8d7a7dc9c84"></a> `_run_mask_test`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L377)

<a id="rule-85eaac436caa8"></a> `_run_mask_test`。分支 `mask_name == 'sliding_window'`。断言要求 `window_size` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L190)

<a id="rule-88e69735c8eeb"></a> `_run_mask_test`。分支 `mask_name == 'sliding_window'`。断言要求 `window_size` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L283)

<a id="rule-3883c114a4530"></a> `_run_mask_test`。分支 `needs_backward`。断言要求 `cute_dk_err` 不超过 `bwd_rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L476)

<a id="rule-852f24e98f8ca"></a> `_run_mask_test`。分支 `needs_backward`。断言要求 `cute_dq_err` 不超过 `bwd_rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L475)

<a id="rule-7fc81192fe17d"></a> `_run_mask_test`。分支 `needs_backward`。断言要求 `cute_dv_err` 不超过 `bwd_rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L477)

<a id="rule-9abf7e9c67978"></a> `_run_mask_test`。分支 `needs_backward`。断言要求 以下条件不成立（`torch.isnan(dk_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L448)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
