# PORTABLE · 输入与测试条件（52）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8d62c2a6002a6"></a> `_trtllm_batch_decode_sparse_mla_dsv4_sm120`。抛出 `ValueError` 的分支条件为 （`swa_kv_cache.dtype` 等于 `torch.uint8`） 且 （`swa_kv_cache.size(-1)` 不等于 `584`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1064)

<a id="rule-a5f543b544d6f"></a> `_trtllm_batch_decode_sparse_mla_sm120`。抛出 `ValueError` 的分支条件为 `(return_lse and lse is not None) and (非（tuple(lse.shape) == flat_lse_shape）) and (非（tuple(lse.shape) == nested_lse_shape）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L422)

<a id="rule-58855747b402a"></a> `_trtllm_batch_decode_sparse_mla_sm120`。抛出 `ValueError` 的分支条件为 `head_dim` 不属于 `(512, 576)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L379)

<a id="rule-707de261eaf4f"></a> `_trtllm_batch_decode_sparse_mla_sm120`。抛出 `ValueError` 的分支条件为 `kv_cache.device` 不等于 `query.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L368)

<a id="rule-4c24d4a90f2c3"></a> `_trtllm_batch_decode_sparse_mla_sm120`。抛出 `ValueError` 的分支条件为 `num_heads` 大于 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L384)

<a id="rule-c853df6f53642"></a> `_trtllm_batch_decode_sparse_mla_sm120`。抛出 `ValueError` 的分支条件为 `query.ndim` 不等于 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L366)

<a id="rule-a1a2820c3a863"></a> `_trtllm_batch_decode_sparse_mla_sm120`。抛出 `ValueError` 的分支条件为 `workspace_buffer.device` 不等于 `query.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L372)

<a id="rule-c133821d34216"></a> `_trtllm_batch_decode_sparse_mla_sm120`。抛出 `ValueError` 的分支条件为 以下条件不成立（`is_sm12x_supported(query.device)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L362)

<a id="rule-8196daa1cde45"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `block_tables.device` 不等于 `query.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L582)

<a id="rule-4301936209f93"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `block_tables.dtype` 不等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L578)

<a id="rule-c1c2905798b46"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `float(bmm2_scale)` 不等于 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L556)

<a id="rule-687c747bbf88d"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `isinstance(bmm1_scale, torch.Tensor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L552)

<a id="rule-daca40b00192c"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `isinstance(bmm2_scale, torch.Tensor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L554)

<a id="rule-6c88c942d89ae"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `query.dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L560)

<a id="rule-6712f47a13880"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `query.ndim` 不等于 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L558)

<a id="rule-e275fd49dd68e"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `skip_softmax_threshold_scale_factor` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L545)

<a id="rule-ee7bd037b6824"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `sparse_mla_top_k` 不超过 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L543)

<a id="rule-95f8954a56a09"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `tuple(block_tables.shape)` 不等于 `expected_block_tables_shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L588)

<a id="rule-a5547da9f0962"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 `workspace_buffer.device` 不等于 `query.device`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L571)

<a id="rule-d28f9e3bbcc5a"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 以下条件不成立（`uses_shared_paged_kv_idx`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L547)

<a id="rule-144d54a97ced4"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。抛出 `ValueError` 的分支条件为 （`kv_lora_rank` 不等于 `512`） 或 （`qk_rope_head_dim` 不等于 `64`） 或 （`query.size(-1)` 不等于 `576`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L564)

<a id="rule-2147f46e909aa"></a> `_trtllm_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 `out_dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5457)

<a id="rule-35867220a62c1"></a> `_trtllm_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 以下条件不成立（`use_nvfp4`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5455)

<a id="rule-e7e6791ccbd7b"></a> `_trtllm_gemm_fp8_nt_groupwise_requirement`。抛出 `ValueError` 的分支条件为 `a.shape[1]` 小于 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6608)

<a id="rule-9e074e679e98d"></a> `_trtllm_gemm_fp8_nt_groupwise_requirement`。抛出 `ValueError` 的分支条件为 `scale_granularity_mnk` 不等于 `(1, 128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6606)

<a id="rule-dfd8596755f40"></a> `_trtllm_gemm_mxfp8_requirement`。返回 `False` 的分支条件为 `k % 256` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4331)

<a id="rule-bb74e42a7f4be"></a> `_trtllm_gemm_mxfp8_requirement`。返回 `False` 的分支条件为 `out_dtype` 不等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4326)

<a id="rule-59bf8f6c8ca59"></a> `_trtllm_gemm_mxfp8_requirement`。返回 `False` 的分支条件为 （`a.ndim` 不等于 `2`） 或 （`b.ndim` 不等于 `2`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4328)

<a id="rule-4d8d5af543be5"></a> `_validate_attn_mask_shape`。抛出 `ValueError` 的分支条件为 `attn_mask.dim()` 不属于 `(2, 3, 4)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L354)

<a id="rule-c4e2680cba533"></a> `_validate_attn_mask_shape`。抛出 `ValueError` 的分支条件为 `attn_mask.size(-1)` 不属于 `(1, seqlen_k)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L364)

<a id="rule-2bf1f4bc1dae4"></a> `_validate_attn_mask_shape`。抛出 `ValueError` 的分支条件为 `attn_mask.size(-2)` 不属于 `(1, seqlen_q)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L359)

<a id="rule-cdbf5dbe40598"></a> `_validate_attn_mask_shape`。抛出 `ValueError` 的分支条件为 （`attn_mask.dim()` 等于 `3`） 且 （`attn_mask.size(0)` 不属于 `(1, batch)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L369)

<a id="rule-6efb4e4b22327"></a> `_validate_attn_mask_shape`。抛出 `ValueError` 的分支条件为 （`attn_mask.dim()` 等于 `4`） 且 （`attn_mask.size(0)` 不属于 `(1, batch)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L375)

<a id="rule-d15da21238fd4"></a> `_validate_attn_mask_shape`。抛出 `ValueError` 的分支条件为 （`attn_mask.dim()` 等于 `4`） 且 （`attn_mask.size(1)` 不属于 `(1, nheads_q)`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L380)

<a id="rule-c31a2b50b4df8"></a> `_validate_benchmark_head_dim`。抛出 `SystemExit` 的分支条件为 （`args.D` 小于 `MIN_BENCHMARK_HEAD_DIM`） 或 （`args.D` 大于 `max_head_dim`） 或 （`args.D % HEAD_DIM_ALIGNMENT` 不等于 `0`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L491)

<a id="rule-25710fa2e4ec1"></a> `_validate_bf16_output_dtype`。抛出 `ValueError` 的分支条件为 `dtype` 不属于 `(torch.bfloat16, torch.float16, torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2338)

<a id="rule-8372566125b24"></a> `_validate_fp8_output_dtype`。抛出 `ValueError` 的分支条件为 `dtype` 不属于 `(torch.bfloat16, torch.float16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2329)

<a id="rule-c502ca20c5e6b"></a> `_validate_moe_a2a`。断言要求 `output_tensor.dtype` 等于 `input_dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L992)

<a id="rule-12176a7983355"></a> `_validate_mxfp8_output_dtype`。抛出 `ValueError` 的分支条件为 `dtype` 不属于 `(torch.bfloat16, torch.float16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8717)

<a id="rule-a5547abe3bfa3"></a> `_validate_timing_args`。抛出 `ValueError` 的分支条件为 `iters` 不超过 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_fwd.py#L47)

<a id="rule-539c7e1047ce5"></a> `_validate_timing_args`。抛出 `ValueError` 的分支条件为 `warmup` 小于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_fwd.py#L45)

<a id="rule-9f1fa7b5879ef"></a> `allocate_inference_cache`。断言要求 `dtype` 属于 `[torch.float16, torch.bfloat16, torch.float32]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/utils/generation.py#L598)

<a id="rule-cfcb78b1b6c04"></a> `assert_blackwell`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（（`major` 等于 `10`） 且 （`minor` 属于 `(0, 3)`））。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L69)

<a id="rule-f4369caceba88"></a> `assert_blackwell_build_env`。分支 `not nvcc_supports_blackwell()`。断言要求 （`DISABLE_SM100`） 且 （`DISABLE_SM103`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/setup.py#L113)

<a id="rule-526e1e8149cbb"></a> `assert_hopper`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（（`major` 等于 `9`） 且 （`minor` 等于 `0`））。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L80)

<a id="rule-beceaa14fdcc4"></a> `attention_ref`。分支 `num_qo_heads > num_kv_heads`。断言要求 `num_qo_heads % num_kv_heads` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L62)

<a id="rule-f3da40f8312a0"></a> `attention_sigmoid_ref`。分支 `num_qo_heads > num_kv_heads`。断言要求 `num_qo_heads % num_kv_heads` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L151)

<a id="rule-7105d4b5cdaa9"></a> `backend_requirement.decorator.is_backend_supported`。返回 `False` 的分支条件为 `(非（not has_backend_choices()）) and (backend not in backend_checks)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1100)

<a id="rule-ab4f473caebc3"></a> `backend_requirement.decorator.is_backend_supported`。返回 `False` 的分支条件为 `(非（not has_backend_choices()）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1108)

<a id="rule-921d883c125dc"></a> `backend_requirement.decorator.is_backend_supported`。返回 `True` 的分支条件为 `(非（not has_backend_choices()）) and (cc is None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1104)

<a id="rule-12878a05669f6"></a> `backend_requirement.decorator.suitable_auto_backends`。断言要求 `heuristic_func` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1169)

<a id="rule-9045bcd8ab220"></a> `backend_requirement.decorator.suitable_auto_backends`。返回 `False` 的分支条件为 以下条件不成立（`suitable_backends`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1172)

<a id="rule-c324bd6adc1de"></a> `backend_requirement.decorator.suitable_auto_backends`。返回 `False` 的分支条件为 （`common_check` 对象不同于 `None`） 且 （以下条件不成立（`common_check(*args, **kwargs)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L1156)

<a id="rule-bcb4e43b61c2e"></a> `bench_kineto`。断言要求 `all([isinstance(name, str) for name in kernel_names])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L1807)

<a id="rule-10c008a8648c4"></a> `bench_kineto`。断言要求 `isinstance(kernel_names, (str, tuple))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L1799)

<a id="rule-528e735e25075"></a> `bench_kineto`。断言要求 （`isinstance(kernel_names, str)`） 或 （`isinstance(kernel_names, tuple)`）。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/testing/bench.py#L84)

<a id="rule-f68ca977493b1"></a> `bench_kineto`。分支 `not with_multiple_kernels`。断言要求 `sum([name in line for line in prof_lines])` 不超过 `1`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/testing/bench.py#L123)

<a id="rule-ab2090272a749"></a> `bench_kineto`。分支 `not with_multiple_kernels`。断言要求 `sum([name in line for line in prof_lines])` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/testing/utils.py#L1810)

<a id="rule-217d43a080b76"></a> `bench_lower_bound`。测试把 `'bench_fixture'` 轮换为 `['compile_benchmark', 'benchmark']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/benchmarks/compute/bench_binary_search.py#L25)

<a id="rule-e36dcdec91ea5"></a> `bench_upper_bound`。测试把 `'bench_fixture'` 轮换为 `['compile_benchmark', 'benchmark']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/benchmarks/compute/bench_binary_search.py#L41)

<a id="rule-e3aad656422c8"></a> `bf16_gemm_sm100`。断言要求 `runners`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1333)

<a id="rule-ea47591567e27"></a> `bmm_mxfp8`。抛出 `ValueError` 的分支条件为 （`resolved_backend` 等于 `'auto'`） 且 （以下条件不成立（`bmm_mxfp8.suitable_auto_backends`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8846)

<a id="rule-f78f01d1ae455"></a> `bmm_mxfp8`。抛出 `ValueError` 的分支条件为 （`resolved_backend` 等于 `'cudnn'`） 且 （以下条件不成立（`CUDNN_AVAILABLE`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8863)

<a id="rule-ae9d9eda451ac"></a> `build_block_sparse_inputs`。抛出 `ValueError` 的分支条件为 `case.mask_name` 属于 `{'document', 'ima'}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/clc_bench.py#L444)

<a id="rule-dac0177cabbc0"></a> `build_cudnn_gemm_mxfp8_graph`。抛出 `ValueError` 的分支条件为 `a_type` 不属于 `[cudnn.data_type.FP8_E4M3, cudnn.data_type.FP8_E5M2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8423)

<a id="rule-8bdc2aafea520"></a> `build_cudnn_gemm_mxfp8_graph`。抛出 `ValueError` 的分支条件为 `b_type` 不属于 `[cudnn.data_type.FP8_E4M3, cudnn.data_type.FP8_E5M2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8425)

<a id="rule-db3907718fbbf"></a> `build_cudnn_gemm_mxfp8_graph`。抛出 `ValueError` 的分支条件为 `len(a_shape)` 不等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8418)

<a id="rule-90b8e145bd40f"></a> `build_cudnn_gemm_mxfp8_graph`。抛出 `ValueError` 的分支条件为 `len(b_shape)` 不等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8420)

<a id="rule-eed2c69624c2e"></a> `build_cudnn_gemm_mxfp8_graph`。抛出 `ValueError` 的分支条件为 `o_type` 不属于 `[cudnn.data_type.BFLOAT16, cudnn.data_type.HALF]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8427)

<a id="rule-21f0062b8c399"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。抛出 `ValueError` 的分支条件为 `a_type` 不属于 `[cudnn.data_type.FP8_E4M3, cudnn.data_type.FP8_E5M2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2794)

<a id="rule-fe3739803f006"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。抛出 `ValueError` 的分支条件为 `b_type` 不属于 `[cudnn.data_type.FP8_E4M3, cudnn.data_type.FP8_E5M2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2796)

<a id="rule-7d26515a15cda"></a> `build_cudnn_gemm_mxfp8_graph_override_shape`。抛出 `ValueError` 的分支条件为 `o_type` 不属于 `[cudnn.data_type.BFLOAT16, cudnn.data_type.HALF]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2798)

<a id="rule-3117d955230e9"></a> `check_accuracy`。断言要求 `a.shape` 等于 `b.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/trtllm_gen_fused_moe_utils.py#L2108)

<a id="rule-f9546257d9057"></a> `check_accuracy`。断言要求 `passed`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L271)

<a id="rule-ba7c88d26d335"></a> `check_determinism`。断言要求 `torch.equal(out, ref_out)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L133)

<a id="rule-a1d5418d301e8"></a> `check_determinism`。断言要求 `torch.equal(out[name], ref[name])`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fwd_bwd_e2e.py#L199)

<a id="rule-ebfa6fa3fe491"></a> `check_determinism`。断言要求 `torch.equal(state, ref_state)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L134)

<a id="rule-ee67b16b511fa"></a> `check_determinism`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L131)

<a id="rule-935b4d3ced39a"></a> `check_determinism`。断言要求 `torch.isfinite(out[name]).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fwd_bwd_e2e.py#L198)

<a id="rule-dff44128ac51e"></a> `check_determinism`。断言要求 `torch.isfinite(state).all()`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L132)

<a id="rule-cfcea5ac83604"></a> `check_determinism`。断言要求 `torch.isnan(out).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L129)

<a id="rule-3087383742f00"></a> `check_determinism`。断言要求 `torch.isnan(out[name]).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda_fwd_bwd_e2e.py#L197)

<a id="rule-79a705dff3320"></a> `check_determinism`。断言要求 `torch.isnan(state).sum()` 等于 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/benchmarks/bench_kda.py#L130)

<a id="rule-49d8783076e05"></a> `check_function_in_namespace`。返回 `False` 的分支条件为 以下条件不成立（`os.path.exists(namespace_xml)`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/_ext/auto_api_generator.py#L573)

<a id="rule-c884b7c30c220"></a> `check_function_in_namespace`。返回 `True` 的分支条件为 （（`name_elem` 对象不同于 `None`） 且 （`name_elem.text` 等于 `member_name`）） 且 （（`definition` 对象不同于 `None`） 且 （`definition.text`））。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/_ext/auto_api_generator.py#L586)

<a id="rule-a10219f3c0f05"></a> `check_sf_layout`。断言要求 `sf.dim()` 等于 `int(num_groups is not None) + 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L177)

<a id="rule-99b6136d4037e"></a> `check_sf_layout`。断言要求 `sf.dtype` 属于 `(torch.float, torch.int)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L176)

<a id="rule-dc52bc6f2e12a"></a> `check_sf_layout`。断言要求 `sf.size(-1)` 等于 `ceil_div(k, gran[1] * (1 if sf.dtype == torch.float else 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L181)

<a id="rule-7cc7a0d7c6e01"></a> `check_sf_layout`。断言要求 `sf.size(-2)` 等于 `ceil_div(mn, gran[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L180)

<a id="rule-722723a764e48"></a> `check_sf_layout`。分支 `num_groups is not None`。断言要求 `sf.size(-3)` 等于 `num_groups`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L179)

<a id="rule-7c67ab5382657"></a> `check_sf_layout`。分支 `tma_stride_check`。断言要求 `sf.stride(-1)` 等于 `get_tma_aligned_size(mn, sf.element_size())`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L188)

<a id="rule-38a7138c6961a"></a> `check_sf_layout`。分支 `tma_stride_check`。断言要求 `sf.stride(-2)` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L187)

<a id="rule-1132b3db23df0"></a> `check_sf_layout`。分支 `tma_stride_check；num_groups is not None`。断言要求 `sf.stride(-3)` 等于 `sf.stride(-1) * sf.size(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L186)

<a id="rule-83d7da3178da7"></a> `check_sf_layout`。分支 `type_check is not None`。断言要求 `sf.dtype` 等于 `type_check`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L173)

<a id="rule-7b36170f4a985"></a> `check_sufficient_sm_count`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L178)

<a id="rule-c08b32ba972af"></a> `checkpointing_ssu`。断言要求 `d_split` 属于 `(1, 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L419)

<a id="rule-847b219bf5db2"></a> `checkpointing_ssu`。断言要求 `dim % d_split` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L422)

<a id="rule-98ee8f037f2d8"></a> `checkpointing_ssu`。断言要求 `dim // d_split` 至少为 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L423)

<a id="rule-2c0645b9baeb7"></a> `checkpointing_ssu`。断言要求 `max_window` 不超过 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L402)

<a id="rule-594f3558f6470"></a> `checkpointing_ssu`。断言要求 `nheads % ngroups` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/checkpointing_ssu.py#L439)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
