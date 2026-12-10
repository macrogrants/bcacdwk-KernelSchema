# PORTABLE · 调用与编译的必要条件（19）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-24047c2b6769fc"></a> `paged_kv.dim() != 5 or paged_kv.shape[1] != 2`。当 （`paged_kv.dim()` 不等于 `5`） 或 （`paged_kv.shape[1]` 不等于 `2`） 成立时，拒绝或抛错。 [prefill.py 第 4657 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4657)

<a id="read-ed07c90ddede8c"></a> `paged_kv.dim() != 5 or paged_kv.shape[1] != 2`。当 （`paged_kv.dim()` 不等于 `5`） 或 （`paged_kv.shape[1]` 不等于 `2`） 成立时，拒绝或抛错。 [prefill.py 第 4665 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4665)

<a id="read-efc061db320595"></a> `pattern in mnnvl_quant_patterns and mnnvl_layout_code == QuantizationSFLayout.SWIZZLED_8x4`。当 （`pattern` 属于 `mnnvl_quant_patterns`） 且 （`mnnvl_layout_code` 等于 `QuantizationSFLayout.SWIZZLED_8x4`） 成立时，拒绝或抛错。 [allreduce.py 第 930 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/allreduce.py#L930)

<a id="read-ca8bde256360db"></a> `pattern.search(blob)`。当 `pattern.search(blob)` 成立时，转到局部返回分支。 [build_kernel_records.py 第 414 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/build_kernel_records.py#L414)

<a id="read-bb2cab1829a735"></a> `per_token_scale_cuda.shape != per_token_scale_cute.shape`。当 `per_token_scale_cuda.shape` 不等于 `per_token_scale_cute.shape` 成立时，转到局部返回分支。 [bench_nvfp4_quantize_backend_comparison.py 第 178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L178)

<a id="read-41df3eabba94d1"></a> `per_token_scale_match_pct < 100.0`。当 `per_token_scale_match_pct` 小于 `100.0` 成立时，转到局部返回分支。 [bench_nvfp4_quantize_backend_comparison.py 第 190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L190)

<a id="read-52b8dc86993c1c"></a> `philox > 0 and dtype not in _PHILOX_STATE_DTYPES`。当 （`philox` 大于 `0`） 且 （`dtype` 不属于 `_PHILOX_STATE_DTYPES`） 成立时，拒绝或抛错。 [bench_checkpointing_ssu.py 第 134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L134)

<a id="read-ec439ec1ff1857"></a> `platform::is_same<T, OtherT>::value`。该模板的必要谓词：`T`、`OtherT` 必须满足“类型相同”。 [complex.h 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L208)

<a id="read-8b11099ed52074"></a> `platform::is_same<T, OtherT>::value`。该模板的必要谓词：`T`、`OtherT` 必须满足“类型相同”。 [complex.h 第 208 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L208)

<a id="read-cf6ab1aad3b3a9"></a> `platform::is_same<T, OtherT>::value`。该模板的必要谓词：`T`、`OtherT` 必须满足“类型相同”。 [complex.h 第 210 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L210)

<a id="read-fa2c586f4447a8"></a> `platform::is_same<T, OtherT>::value`。该模板的必要谓词：`T`、`OtherT` 必须满足“类型相同”。 [complex.h 第 209 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L209)

<a id="read-b9ad752d33897c"></a> `platform::is_same<T, OtherT>::value`。该模板的必要谓词：`T`、`OtherT` 必须满足“类型相同”。 [complex.h 第 208 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L208)

<a id="read-d2a786b85118c7"></a> `platform::is_same<T, half_t>::value`。该模板的必要谓词：`T`、`half_t` 必须满足“类型相同”。 [complex.h 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/complex.h#L216)

<a id="read-b7371f9c84cfb0"></a> `platform::is_same<T, half_t>::value`。该模板的必要谓词：`T`、`half_t` 必须满足“类型相同”。 [complex.h 第 216 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/complex.h#L216)

<a id="read-68d9e3665d1c50"></a> `platform::is_same<T, half_t>::value`。该模板的必要谓词：`T`、`half_t` 必须满足“类型相同”。 [complex.h 第 218 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/complex.h#L218)

<a id="read-71351e25b006b0"></a> `platform::is_same<T, half_t>::value`。该模板的必要谓词：`T`、`half_t` 必须满足“类型相同”。 [complex.h 第 217 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/complex.h#L217)

<a id="read-441cc6a5d261bf"></a> `platform::is_same<T, half_t>::value`。该模板的必要谓词：`T`、`half_t` 必须满足“类型相同”。 [complex.h 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/complex.h#L216)

<a id="read-3d6db32d5b3f2c"></a> `preview_command(command, execution_capabilities=bound.capabilities)`。当 `preview_command(command, execution_capabilities=bound.capabilities)` 成立时，返回 0。 [cli_adapter.py 第 178 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/cli_adapter.py#L178)

<a id="read-fafb31f7b0f553"></a> `problem_size.C % alignment_a == 0 and problem_size.R <= 32 and (problem_size.S <= 32)`。当 （`problem_size.C % alignment_a` 等于 `0`） 且 （`problem_size.R` 不超过 `32`） 且 （`problem_size.S` 不超过 `32`） 成立时，转到局部返回分支。 [conv.py 第 487 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L487)

<a id="read-e78ff2f0ab489e"></a> `problem_size.C % alignment_a == 0 and problem_size.R <= 32 and (problem_size.S <= 32)`。当 （`problem_size.C % alignment_a` 等于 `0`） 且 （`problem_size.R` 不超过 `32`） 且 （`problem_size.S` 不超过 `32`） 成立时，转到局部返回分支。 [conv.py 第 487 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L487)

<a id="read-d950511a585df7"></a> `problem_size.C % alignment_a == 0 and problem_size.R <= 32 and (problem_size.S <= 32)`。当 （`problem_size.C % alignment_a` 等于 `0`） 且 （`problem_size.R` 不超过 `32`） 且 （`problem_size.S` 不超过 `32`） 成立时，转到局部返回分支。 [conv.py 第 483 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L483)

<a id="read-09fe4f863b949d"></a> `problem_size.C == alignment_a`。当 `problem_size.C` 等于 `alignment_a` 成立时，转到局部返回分支。 [conv.py 第 485 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L485)

<a id="read-83b7007116a8c9"></a> `problem_size.C == alignment_a`。当 `problem_size.C` 等于 `alignment_a` 成立时，转到局部返回分支。 [conv.py 第 485 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L485)

<a id="read-14aa6e970f10fe"></a> `problem_size.C == alignment_a`。当 `problem_size.C` 等于 `alignment_a` 成立时，转到局部返回分支。 [conv.py 第 481 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L481)

<a id="read-3e6e0a27c155ba"></a> `problem_size.K % alignment_a == 0 and problem_size.C % alignment_b == 0`。当 （`problem_size.K % alignment_a` 等于 `0`） 且 （`problem_size.C % alignment_b` 等于 `0`） 成立时，转到局部返回分支。 [conv.py 第 500 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/conv.py#L500)

<a id="read-1c5cabcdcd192e"></a> `problem_size.K % alignment_a == 0 and problem_size.C % alignment_b == 0`。当 （`problem_size.K % alignment_a` 等于 `0`） 且 （`problem_size.C % alignment_b` 等于 `0`） 成立时，转到局部返回分支。 [conv.py 第 500 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/conv.py#L500)

<a id="read-d57a80725d4edb"></a> `problem_size.K % alignment_a == 0 and problem_size.C % alignment_b == 0`。当 （`problem_size.K % alignment_a` 等于 `0`） 且 （`problem_size.C % alignment_b` 等于 `0`） 成立时，转到局部返回分支。 [conv.py 第 496 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/conv.py#L496)

<a id="read-c52f419e9fe28d"></a> `product not in {e.get(<literal>) for e in sheets} and product in PRODUCT_ARCH`。当 （`product` 不属于 `{e.get('product') for e in sheets}`） 且 （`product` 属于 `PRODUCT_ARCH`） 成立时，转到局部返回分支。 [query_hardware.py 第 305 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/query_hardware.py#L305)

<a id="read-964578081583f4"></a> `product(tuple(input_shape)) != 1`。当 `product(tuple(input_shape))` 不等于 `1` 成立时，拒绝或抛错。 [layout_nodes.py 第 228 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_nodes.py#L228)

<a id="read-697d150871c777"></a> `product(tuple(output_shape)) != 1`。当 `product(tuple(output_shape))` 不等于 `1` 成立时，拒绝或抛错。 [layout_nodes.py 第 223 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_nodes.py#L223)

<a id="read-ec303a3ff07a77"></a> `protected_state in code and re.search(<literal>, code)`。当 （`protected_state` 属于 `code`） 且 （`re.search('(?:rmtree&#124;unlink&#124;remove&#124;rename&#124;replace&#124;sqlite3)', code)`） 成立时，返回 True。 [dependency_policy.py 第 348 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/agent/execution/dependency_policy.py#L348)

<a id="read-9b11c01518adb9"></a> `q.device.type != 'cuda'`。当 `q.device.type` 不等于 `'cuda'` 成立时，拒绝或抛错。 [functional.py 第 325 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L325)

<a id="read-66548cab781150"></a> `q.dtype != dtype_q`。当 `q.dtype` 不等于 `dtype_q` 成立时，拒绝或抛错。 [utils.py 第 319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L319)

<a id="read-594de052c17ddd"></a> `q.shape[0] != 1`。当 `q.shape[0]` 不等于 `1` 成立时，拒绝或抛错。 [chunk.py 第 358 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/chunk.py#L358)

<a id="read-781dfcde943b9c"></a> `q_nope.dtype != self._q_data_type`。当 `q_nope.dtype` 不等于 `self._q_data_type` 成立时，拒绝或抛错。 [_core.py 第 1853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1853)

<a id="read-411aa4c3557ddc"></a> `q_nope_pe.ndim != 3`。当 `q_nope_pe.ndim` 不等于 `3` 成立时，拒绝或抛错。 [_core.py 第 50 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L50)

<a id="read-6dbaf5bfb2e217"></a> `q_pe.dtype != self._q_data_type`。当 `q_pe.dtype` 不等于 `self._q_data_type` 成立时，拒绝或抛错。 [_core.py 第 1858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1858)

<a id="read-b9d4a326c0359d"></a> `q_weight.dtype != torch.bfloat16 or k_weight.dtype != torch.bfloat16`。当 （`q_weight.dtype` 不等于 `torch.bfloat16`） 或 （`k_weight.dtype` 不等于 `torch.bfloat16`） 成立时，拒绝或抛错。 [__init__.py 第 1663 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1663)

<a id="read-b2d664182ecdb3"></a> `qk_head_dim != expected_qk_head_dim or ckv_dim != expected_qk_head_dim`。当 （`qk_head_dim` 不等于 `expected_qk_head_dim`） 或 （`ckv_dim` 不等于 `expected_qk_head_dim`） 成立时，拒绝或抛错。 [_core.py 第 667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L667)

<a id="read-36821fb7a804db"></a> `qkv.dim() != 4 or qkv.shape[1] != 3`。当 （`qkv.dim()` 不等于 `4`） 或 （`qkv.shape[1]` 不等于 `3`） 成立时，拒绝或抛错。 [prefill.py 第 4639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4639)

<a id="read-d86b7fb9ef5c50"></a> `qkv.dtype != torch.bfloat16`。当 `qkv.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [__init__.py 第 1461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1461)

<a id="read-b5d82021b6a17d"></a> `qkv.ndim not in (2, 3)`。当 `qkv.ndim` 不属于 `(2, 3)` 成立时，拒绝或抛错。 [__init__.py 第 1465 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1465)

<a id="read-e442fa0e331908"></a> `quant_cuda.shape != quant_cute.shape`。当 `quant_cuda.shape` 不等于 `quant_cute.shape` 成立时，转到局部返回分支。 [bench_mxfp4_quantize_backend_comparison.py 第 125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp4_quantize_backend_comparison.py#L125)

<a id="read-8a0cc2f1c14b7f"></a> `quant_cuda.shape != quant_cute.shape`。当 `quant_cuda.shape` 不等于 `quant_cute.shape` 成立时，转到局部返回分支。 [bench_nvfp4_quantize_backend_comparison.py 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_nvfp4_quantize_backend_comparison.py#L162)

<a id="read-b914c0d9c49f4a"></a> `quant_cuda.shape != quant_cute.shape`。当 `quant_cuda.shape` 不等于 `quant_cute.shape` 成立时，转到局部返回分支。 [bench_mxfp8_quantize_backend_comparison.py 第 95 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_mxfp8_quantize_backend_comparison.py#L95)

<a id="read-7e9ddc7daf3834"></a> `quant_mode == <literal> and fc2_input_scale is None`。当 （`quant_mode` 等于 `'nvfp4'`） 且 （`fc2_input_scale` 对象是 `None`） 成立时，拒绝或抛错。 [moe.py 第 3075 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L3075)

<a id="read-6570f510477a04"></a> `quant_mode == QuantMode.FP8_BLOCK_SCALE_DEEPSEEK`。当 `quant_mode` 等于 `QuantMode.FP8_BLOCK_SCALE_DEEPSEEK` 成立时，转到局部返回分支。 [trtllm_gen_fused_moe_utils.py 第 1744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1744)

<a id="read-29b71fe32096c6"></a> `quant_mode == QuantMode.FP8_BLOCK_SCALE_MXFP8`。当 `quant_mode` 等于 `QuantMode.FP8_BLOCK_SCALE_MXFP8` 成立时，转到局部返回分支。 [trtllm_gen_fused_moe_utils.py 第 1748 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L1748)

<a id="read-fe867760be63fa"></a> `quant_out.dtype != torch.float8_e4m3fn`。当 `quant_out.dtype` 不等于 `torch.float8_e4m3fn` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 681 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L681)

<a id="read-4a3d06eb0c07df"></a> `quant_out.dtype != torch.uint8 and (not (fp4_dtype is not None and quant_out.dtype == fp4_dtype))`。当 （`quant_out.dtype` 不等于 `torch.uint8`） 且 （以下条件不成立（（`fp4_dtype` 对象不同于 `None`） 且 （`quant_out.dtype` 等于 `fp4_dtype`））） 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 703 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L703)

<a id="read-f401c9d1f9df02"></a> `quant_out.shape != input.shape`。当 `quant_out.shape` 不等于 `input.shape` 成立时，拒绝或抛错。 [trtllm_mnnvl_ar.py 第 677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L677)

<a id="read-246533704eee2f"></a> `query.dtype != torch.bfloat16`。当 `query.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [_core.py 第 559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L559)

<a id="read-b2ef776e43e373"></a> `query.dtype != torch.bfloat16`。当 `query.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [_core.py 第 1045 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1045)

<a id="read-2b7451fa91d879"></a> `query.dtype in (torch.float8_e4m3fn, torch.float8_e5m2) and out.dtype in (torch.float8_e4m3fn, torch.float8_e5m2)`。当 （`query.dtype` 属于 `(torch.float8_e4m3fn, torch.float8_e5m2)`） 且 （`out.dtype` 属于 `(torch.float8_e4m3fn, torch.float8_e5m2)`） 成立时，拒绝或抛错。 [prefill.py 第 3970 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3970)

<a id="read-bf7e543461b460"></a> `query.dtype not in (torch.bfloat16, torch.float8_e4m3fn)`。当 `query.dtype` 不属于 `(torch.bfloat16, torch.float8_e4m3fn)` 成立时，拒绝或抛错。 [_core.py 第 870 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L870)

<a id="read-e334aab5c643f7"></a> `query.dtype not in (torch.float16, torch.bfloat16)`。当 `query.dtype` 不属于 `(torch.float16, torch.bfloat16)` 成立时，拒绝或抛错。 [functional.py 第 581 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L581)

<a id="read-70117d860aac0e"></a> `query.ndim != 3`。当 `query.ndim` 不等于 `3` 成立时，拒绝或抛错。 [_core.py 第 818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L818)

<a id="read-5cf8048b9795e9"></a> `query.ndim != 3`。当 `query.ndim` 不等于 `3` 成立时，拒绝或抛错。 [_core.py 第 2869 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2869)

<a id="read-6139d108fd9426"></a> `query.ndim != 4`。当 `query.ndim` 不等于 `4` 成立时，拒绝或抛错。 [_core.py 第 365 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L365)

<a id="read-a59fb9c60d5eeb"></a> `query.ndim != 4`。当 `query.ndim` 不等于 `4` 成立时，拒绝或抛错。 [_core.py 第 557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L557)

<a id="read-62e5cffb71c9d1"></a> `query.ndim != 4`。当 `query.ndim` 不等于 `4` 成立时，拒绝或抛错。 [_core.py 第 856 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L856)

<a id="read-ef36b57e590466"></a> `query.ndim == 3`。当 `query.ndim` 等于 `3` 成立时，转到局部返回分支。 [_core.py 第 1136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1136)

<a id="read-88e584ca094f13"></a> `query.shape[head_dim] % ulysses_size != 0`。当 `query.shape[head_dim] % ulysses_size` 不等于 `0` 成立时，拒绝或抛错。 [parallel_wrapper.py 第 287 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/parallel_wrapper.py#L287)

<a id="read-bea1f1f76ca8d4"></a> `r.dtype != s.dtype`。当 `r.dtype` 不等于 `s.dtype` 成立时，拒绝或抛错。 [communicator.py 第 2183 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/bindings/nccl4py/nccl/core/communicator.py#L2183)

<a id="read-efce4849092733"></a> `rand_seed.dtype != torch.int64`。当 `rand_seed.dtype` 不等于 `torch.int64` 成立时，拒绝或抛错。 [selective_state_update.py 第 278 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/selective_state_update.py#L278)

<a id="read-7e3f3f3388b7b2"></a> `re.fullmatch(<literal>, runtime_arch)`。当 `re.fullmatch('gfx[0-9a-f]+', runtime_arch)` 成立时，返回预设值。 [hardware.py 第 39 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/hardware.py#L39)

<a id="read-c7b41fc498b93c"></a> `re.fullmatch(<literal>, runtime_arch)`。当 `re.fullmatch('gfx[0-9a-f]+', runtime_arch)` 成立时，返回预设值。 [hardware.py 第 41 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/hardware.py#L41)

<a id="read-985295193b49b5"></a> `re.fullmatch(<literal>, runtime_arch)`。当 `re.fullmatch('sm_?\\d+', runtime_arch)` 成立时，返回预设值。 [hardware.py 第 37 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/orchestration/hardware.py#L37)

<a id="read-879c92d8ce8a6b"></a> `re.fullmatch(<literal>, runtime_arch)`。当 `re.fullmatch('sm_?\\d+', runtime_arch)` 成立时，返回预设值。 [hardware.py 第 39 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/hardware.py#L39)

<a id="read-821ff9e5efdeb4"></a> `re.search(<literal>, name)`。当 `re.search('(St[0-9])&#124;(__cxa)&#124;(__cxxabi)', name)` 成立时，返回 True。 [util.py 第 251 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/sym_check/util.py#L251)

<a id="read-47f26482daa202"></a> `re.search(<literal>, name)`。当 `re.search('@GLIBC&#124;@GCC', name)` 成立时，转到局部返回分支。 [util.py 第 248 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/libcudacxx/sym_check/util.py#L248)

<a id="read-58d7673b328691"></a> `re.search(<literal>, stripped)`。当 `re.search('@triton\\.jit&#124;\\btl\\.\\w+&#124;from\\s+triton\\s+import&#124;triton\\.language&#124;\\btriton\\.\\w+', stripped)` 成立时，返回预设值。 [ingest.py 第 83 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/ingest.py#L83)

<a id="read-dd371ebd33b615"></a> `re.search(<literal>, text)`。当 `re.search('\\bgluon\\b&#124;triton\\.experimental\\.gluon', text)` 成立时，返回预设值。 [ingest.py 第 68 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/ingest.py#L68)

<a id="read-ada2873345862a"></a> `re.search(<literal>, text)`。当 `re.search('load_inline&#124;__global__&#124;cpp_extension&#124;\\.cu\\b', text)` 成立时，返回预设值。 [ingest.py 第 76 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/ingest.py#L76)

<a id="read-c950704425124a"></a> `re.search(<literal>, text)`。当 `re.search('load_inline&#124;__global__&#124;cpp_extension&#124;hipcc', text)` 成立时，返回预设值。 [ingest.py 第 437 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/opt-trace-mining/scripts/ingest.py#L437)

<a id="read-ca8a69a4f4cb87"></a> `re.search(<literal>, text, re.I)`。当 `re.search('\\bcutlass\\b&#124;\\bcute\\b&#124;cutlass\\.cute&#124;CuTeDSL&#124;cute_dsl', text, re.I)` 成立时，返回预设值。 [ingest.py 第 70 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/session-trace-mining/scripts/ingest.py#L70)

<a id="read-5df567ca462f94"></a> `re.search(<literal>, text, re.I)`。当 `re.search('\\bflydsl\\b&#124;@flyc\\.kernel&#124;from\\s+flydsl', text, re.I)` 成立时，返回预设值。 [ingest.py 第 435 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/opt-trace-mining/scripts/ingest.py#L435)

<a id="read-8f63d2fba56675"></a> `re.search(<literal>, text, re.I)`。当 `re.search('cutlass\\.cute&#124;import cutlass&#124;cute\\.jit&#124;cutedsl', text, re.I)` 成立时，返回预设值。 [ingest.py 第 433 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/skills/opt-trace-mining/scripts/ingest.py#L433)

<a id="read-cfb7f09b99c3e5"></a> `re.search(instruction + b<literal>, raw)`。当 `re.search(instruction + b'[^;\\r\\n]*;', raw)` 成立时，返回 True。 [ncu_profile.py 第 192 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/ncu_profile.py#L192)

<a id="read-9e53792c1380d9"></a> `re.search(pattern, low)`。当 `re.search(pattern, low)` 成立时，转到局部返回分支。 [build_hardware_records.py 第 252 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/build_hardware_records.py#L252)

<a id="read-4417eadfa13262"></a> `rec_arch == arch or arch in listed`。当 （`rec_arch` 等于 `arch`） 或 （`arch` 属于 `listed`） 成立时，返回预设值。 [query_wiki.py 第 403 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/query_wiki.py#L403)

<a id="read-6428f2d31ebd9a"></a> `ref.shape != actual.shape`。当 `ref.shape` 不等于 `actual.shape` 成立时，返回 False。 [template.py 第 187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/template.py#L187)

<a id="read-2cae5cd9d00991"></a> `registered_type is not DeviceArrayLike and isinstance(value, registered_type)`。当 （`registered_type` 对象不同于 `DeviceArrayLike`） 且 （`isinstance(value, registered_type)`） 成立时，转到局部返回分支。 [_caching.py 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_caching.py#L55)

<a id="read-4483e358cc383e"></a> `request.expected_shape_ids is not None and set(shapes) != set(request.expected_shape_ids)`。当 （`request.expected_shape_ids` 对象不同于 `None`） 且 （`set(shapes)` 不等于 `set(request.expected_shape_ids)`） 成立时，拒绝或抛错。 [native_abba.py 第 171 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/native_abba.py#L171)

<a id="read-45a2d985cf19bd"></a> `request.get(<literal>) or request.get(<literal>, {}).get(<literal>) not in (None, 1)`。当 （`request.get('placement')`） 或 （`request.get('options', {}).get('shape_shards')` 不属于 `(None, 1)`） 成立时，拒绝或抛错。 [transport.py 第 50 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/ssh/transport.py#L50)

<a id="read-72ac9ac5dd3cc2"></a> `research_synchronization not in {<literal>, <literal>, <literal>}`。当 `research_synchronization` 不属于 `{'independent', 'synchronous', 'asynchronous'}` 成立时，拒绝或抛错。 [journal.py 第 3629 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/workflow/light/host/journal.py#L3629)

<a id="read-caca9a5189b061"></a> `residual.dtype != torch.bfloat16`。当 `residual.dtype` 不等于 `torch.bfloat16` 成立时，拒绝或抛错。 [__init__.py 第 846 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L846)

<a id="read-8b600cdd19449f"></a> `residual.ndim < 3`。当 `residual.ndim` 小于 `3` 成立时，拒绝或抛错。 [mhc.py 第 47 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L47)

<a id="read-40ec2879a606af"></a> `residual.ndim < 3`。当 `residual.ndim` 小于 `3` 成立时，拒绝或抛错。 [mhc.py 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mhc.py#L158)

<a id="read-6bad2ff2fa2f3b"></a> `residual.shape != input.shape`。当 `residual.shape` 不等于 `input.shape` 成立时，拒绝或抛错。 [__init__.py 第 841 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L841)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)
