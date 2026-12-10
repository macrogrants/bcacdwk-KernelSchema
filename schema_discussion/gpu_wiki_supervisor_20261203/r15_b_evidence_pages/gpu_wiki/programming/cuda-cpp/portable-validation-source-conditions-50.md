# PORTABLE · 输入与测试条件（50）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-837a905fc141a"></a> `_check_trtllm_gen_mla_shape`。抛出 `ValueError` 的分支条件为 `(非（sparse_mla_top_k > 0）) and (num_seqs != B_block_table)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L690)

<a id="rule-b54eab1665517"></a> `_check_trtllm_gen_mla_shape`。抛出 `ValueError` 的分支条件为 以下条件不成立（（`is_deepseek_dimensions`） 或 （`is_smaller_mla_dimensions`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L661)

<a id="rule-cc2c9a946aea1"></a> `_check_trtllm_gen_mla_shape`。抛出 `ValueError` 的分支条件为 （`qk_head_dim` 不等于 `expected_qk_head_dim`） 或 （`ckv_dim` 不等于 `expected_qk_head_dim`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L668)

<a id="rule-ba5a38a2a4399"></a> `_check_trtllm_gen_mla_shape`。抛出 `ValueError` 的分支条件为 （`sparse_mla_top_k` 大于 `0`） 且 （`page_table_shape` 不等于 `expected_page_table_shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L680)

<a id="rule-dc93ea64912d1"></a> `_compare_results`。返回 `False` 的分支条件为 `(非（isinstance(actual, torch.Tensor) and isinstance(expected, torch.Tensor)）) and (isinstance(actual, (list, tuple)) and isinstance(expected, (list, tuple))) and (len(actual) != len(expected))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1323)

<a id="rule-25460a411c8c2"></a> `_compare_results`。返回 `False` 的分支条件为 （（`isinstance(actual, torch.Tensor)`） 且 （`isinstance(expected, torch.Tensor)`）） 且 （`actual.dtype` 不等于 `expected.dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1308)

<a id="rule-6305e9bbae75d"></a> `_compare_results`。返回 `False` 的分支条件为 （（`isinstance(actual, torch.Tensor)`） 且 （`isinstance(expected, torch.Tensor)`）） 且 （`actual.shape` 不等于 `expected.shape`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1302)

<a id="rule-9f13d3742057f"></a> `_compare_results`。返回 `False` 的分支条件为 （（`isinstance(actual, torch.Tensor)`） 且 （`isinstance(expected, torch.Tensor)`）） 且 （以下条件不成立（`torch.allclose(actual, expected, rtol=rtol, atol=atol)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1314)

<a id="rule-99d3b5fd42d2e"></a> `_compare_results`。返回 `True` 的分支条件为 （`isinstance(actual, torch.Tensor)`） 且 （`isinstance(expected, torch.Tensor)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1315)

<a id="rule-1aaad60f78174"></a> `_compute_mask_indptr`。抛出 `ValueError` 的分支条件为 `len(qo_indptr)` 不等于 `len(kv_indptr)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L2612)

<a id="rule-d3b8ec04cd2ac"></a> `_compute_page_mask_indptr`。抛出 `ValueError` 的分支条件为 `len(qo_indptr)` 不等于 `len(paged_kv_indptr)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1450)

<a id="rule-51676c4f53926"></a> `_compute_routing_for_method`。抛出 `ValueError` 的分支条件为 （`routing_method_type` 等于 `RoutingMethodType.DeepSeekV3`） 且 （（`n_group` 对象是 `None`） 或 （`topk_group` 对象是 `None`） 或 （`routed_scaling_factor` 对象是 `None`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L457)

<a id="rule-03332c830163b"></a> `_create_nvfp4_moe_test_data`。抛出 `ValueError` 的分支条件为 `backend` 不属于 `('cute-dsl', 'b12x')`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1279)

<a id="rule-6d5d0d7742ea5"></a> `_create_nvfp4_moe_test_data`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'cute-dsl'`） 且 （以下条件不成立（`is_gated`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1281)

<a id="rule-11d9937177ae2"></a> `_cublaslt_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `bias` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L318)

<a id="rule-4f17884fd7c2f"></a> `_cublaslt_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `pdl`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L322)

<a id="rule-6bc22efea0370"></a> `_cudnn_available_or_raise_for_backend`。返回 `True` 的分支条件为 `CUDNN_AVAILABLE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L2146)

<a id="rule-76a51fa5b91a1"></a> `_cudnn_gemm_fp4_requirement`。抛出 `LibraryError` 的分支条件为 （以下条件不成立（`use_nvfp4`）） 且 （`_match_sm_version(a.device, ['120', '121'])`） 且 （`cudnn.backend_version()` 小于 `91400`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5432)

<a id="rule-840a1cced9b26"></a> `_cudnn_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 `use_8x4_sf_layout`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5413)

<a id="rule-024caea0a4eb2"></a> `_cudnn_gemm_fp4_requirement`。抛出 `既有异常` 的分支条件为 `backend` 等于 `'cudnn'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5422)

<a id="rule-2bf2013e66402"></a> `_cudnn_gemm_fp4_requirement`。返回 `False` 的分支条件为 以下条件不成立（`_cudnn_available_or_raise_for_backend(backend)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5416)

<a id="rule-5f3b9db49fc77"></a> `_cudnn_gemm_fp4_requirement`。返回 `False` 的分支条件为 （（以下条件不成立（`use_nvfp4`）） 且 （`_match_sm_version(a.device, ['120', '121'])`） 且 （`cudnn.backend_version()` 小于 `91400`）） 且 （`backend` 不等于 `'cudnn'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5431)

<a id="rule-7f77666ee19d9"></a> `_cudnn_mm_mxfp8_requirement`。返回 `False` 的分支条件为 `use_8x4_sf_layout`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4371)

<a id="rule-1dedbdedaa37c"></a> `_cudnn_mm_mxfp8_requirement`。返回 `False` 的分支条件为 （`a_descale.ndim` 不等于 `1`） 或 （`b_descale.ndim` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4373)

<a id="rule-847c1b9e0bb13"></a> `_current_device_extension`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/cudac.py#L46)

<a id="rule-7c742554b3834"></a> `_cute_dsl_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 `b.shape[1] % 8` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5513)

<a id="rule-d713140b86e2f"></a> `_cute_dsl_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 `use_8x4_sf_layout`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5508)

<a id="rule-266c24623dc50"></a> `_cute_dsl_gemm_fp4_requirement`。返回 `False` 的分支条件为 （`b.shape[1] % 8` 不等于 `0`） 且 （`backend` 不等于 `'cute-dsl'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5512)

<a id="rule-c068ae7af0440"></a> `_cute_dsl_gemm_fp4_runner`。抛出 `ValueError` 的分支条件为 `c_cutlass_dtype` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5606)

<a id="rule-38936b45e5155"></a> `_cute_dsl_gemm_mxfp8_requirement`。抛出 `ValueError` 的分支条件为 （`a_descale.ndim` 不等于 `1`） 或 （`b_descale.ndim` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4349)

<a id="rule-aee25c07ac2c0"></a> `_cute_dsl_gemm_mxfp8_runner`。抛出 `ValueError` 的分支条件为 `cutlass_dtype_attr` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4647)

<a id="rule-a152d04fb2bb8"></a> `_cute_dsl_gemm_mxfp8_runner`。抛出 `ValueError` 的分支条件为 `out_dtype` 不属于 `(torch.bfloat16, torch.float16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4640)

<a id="rule-65867e590de6d"></a> `_cutile_bmm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `out_dtype` 不属于 `(torch.bfloat16, torch.float16, torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L689)

<a id="rule-14dc98c73eb6b"></a> `_cutile_gemm_fp8_nt_groupwise_requirement`。抛出 `ValueError` 的分支条件为 `scale_major_mode` 不属于 `(None, 'K')`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6657)

<a id="rule-b5a14f1515ec3"></a> `_cutile_gemm_fp8_nt_groupwise_requirement`。抛出 `ValueError` 的分支条件为 （`m_g` 不等于 `1`） 或 （`(n_g, k_g)` 不等于 `(128, 128)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6663)

<a id="rule-a357bd75d553b"></a> `_cutile_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `bias` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L383)

<a id="rule-2d87a2cab624a"></a> `_cutile_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `out_dtype` 不属于 `(torch.bfloat16, torch.float16, torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L378)

<a id="rule-f2637815e647f"></a> `_cutile_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `pdl`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L387)

<a id="rule-eb11239fb6d22"></a> `_cutlass_bmm_fp8_requirement`。抛出 `ValueError` 的分支条件为 （`A.dtype` 等于 `torch.float8_e5m2`） 或 （`B.dtype` 等于 `torch.float8_e5m2`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6425)

<a id="rule-c7a17882e83b6"></a> `_cutlass_bmm_mxfp8_requirement`。返回 `False` 的分支条件为 （`A_scale.ndim` 不等于 `1`） 或 （`B_scale.ndim` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8757)

<a id="rule-fca90ce095cc8"></a> `_cutlass_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 `use_8x4_sf_layout`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5482)

<a id="rule-4c10a13dc1d42"></a> `_cutlass_gemm_fp4_requirement`。抛出 `ValueError` 的分支条件为 以下条件不成立（`use_nvfp4`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5484)

<a id="rule-7352aeaa87b3e"></a> `_cutlass_gemm_fp8_nt_groupwise_requirement`。抛出 `ValueError` 的分支条件为 `scale_major_mode` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6587)

<a id="rule-d052b3f26c60d"></a> `_cutlass_gemm_mxfp8_requirement`。返回 `False` 的分支条件为 （`is_sm12x_supported(a.device)`） 且 （`use_8x4_sf_layout`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4305)

<a id="rule-c84ff23accca1"></a> `_cutlass_gemm_mxfp8_requirement`。返回 `False` 的分支条件为 （`is_sm12x_supported(a.device)`） 且 （（`a.shape[1] % 32` 不等于 `0`） 或 （`b.shape[1] % 32` 不等于 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4310)

<a id="rule-e92dc60e1c52a"></a> `_cutlass_gemm_mxfp8_requirement`。返回 `False` 的分支条件为 （`is_sm12x_supported(a.device)`） 且 （（`a_descale.ndim` 不等于 `1`） 或 （`b_descale.ndim` 不等于 `1`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4307)

<a id="rule-9454375bef641"></a> `_cutlass_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `bias` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L292)

<a id="rule-af68901a7bf1d"></a> `_cutlass_mm_bf16_requirement`。抛出 `ValueError` 的分支条件为 `pdl`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L296)

<a id="rule-5b2c05836d6b8"></a> `_dcp_alltoall_supported`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_dcp_alltoall.py#L44)

<a id="rule-8d5422a9b6b31"></a> `_emit_small_d_backend_notes`。抛出 `SystemExit` 的分支条件为 （`CUDA_BACKEND` 属于 `effective_forward_backends`） 且 （`args.D` 不超过 `256`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L501)

<a id="rule-f2f255955efd7"></a> `_expand_block_scale_tensor_shape`。抛出 `ValueError` 的分支条件为 `(非（len(block_scale_shape) == 2）) and (非（len(block_scale_shape) == 3）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3959)

<a id="rule-2d5ce74315e5a"></a> `_expand_block_scale_tensor_shape`。分支 `len(block_scale_shape) == 2`。断言要求 `block_scale_shape[expand_dim] % batch_size` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3951)

<a id="rule-41c3a30f72a85"></a> `_filter_cutedsl_tasks`。抛出 `SystemExit` 的分支条件为 以下条件不成立（`kept`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_bench.py#L1358)

<a id="rule-4402d5564421f"></a> `_find_cuda_home`。断言要求 `cuda_home` 对象不同于 `None`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/__init__.py#L118)

<a id="rule-cced3115abdc1"></a> `_gate_backend`。返回 `False` 的分支条件为 `_BUILD_NVEP_BEST_EFFORT`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/build_backend.py#L712)

<a id="rule-f8c860de08361"></a> `_gate_backend`。返回 `False` 的分支条件为 以下条件不成立（`requested`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/build_backend.py#L705)

<a id="rule-4446700745e29"></a> `_gate_backend`。返回 `True` 的分支条件为 `ok`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/build_backend.py#L708)

<a id="rule-ea46380af8d5c"></a> `_get_3d_shape_stride_from_vector`。抛出 `ValueError` 的分支条件为 `vector.dim()` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3424)

<a id="rule-f97ddceef0a91"></a> `_get_bf16_3d_shape_stride`。抛出 `ValueError` 的分支条件为 （`tensor.dim()` 不等于 `2`） 且 （`tensor.dim()` 不等于 `3`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3437)

<a id="rule-e45aa99bf6aa3"></a> `_get_block_size_n`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/flash_attn_interface.py#L34)

<a id="rule-7a82129cc44bd"></a> `_get_block_size_n`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/flash_attn_interface.py#L34)

<a id="rule-e6d141b8090d1"></a> `_get_num_sms`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1615)

<a id="rule-a3fe1909a6fa1"></a> `_get_sm`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L36)

<a id="rule-bc54e2bd985ed"></a> `_get_sm100_block_scaled_tactics`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4474)

<a id="rule-136caa9b3f851"></a> `_has_ncu_report`。返回 `False` 的分支条件为 以下条件不成立（`p.is_dir()`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L45)

<a id="rule-a8566e18ebcee"></a> `_has_ncu_report`。返回 `True` 的分支条件为 `any(p.glob(pat))`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L50)

<a id="rule-7dbb1dc176f2d"></a> `_has_ncu_report`。返回 `True` 的分支条件为 （`(p / 'ncu_report.py').exists()`） 或 （`(p / 'ncu_report' / '__init__.py').exists()`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L47)

<a id="rule-49490aea616a5"></a> `_has_option_value`。返回 `True` 的分支条件为 （`isinstance(option, option_type)`） 且 （`option.value` 等于 `option_value`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/custom_compile_cache.py#L91)

<a id="rule-12d5e71005a8e"></a> `_infer_merge`。抛出 `NotImplementedError` 的分支条件为 `(非（dim == flatten_shape[idx_flat]）) and (非（dim > flatten_shape[idx_flat] and dim % flatten_shape[idx_flat] == 0）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_algorithm.py#L92)

<a id="rule-d2be64ca2605b"></a> `_infer_merge`。抛出 `NotImplementedError` 的分支条件为 `(非（dim == flatten_shape[idx_flat]）) and (非（dim > flatten_shape[idx_flat] and dim % flatten_shape[idx_flat] == 0）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L92)

<a id="rule-1c6c939c88e67"></a> `_infer_merge`。抛出 `NotImplementedError` 的分支条件为 `(非（dim == flatten_shape[idx_flat]）) and (非（dim > flatten_shape[idx_flat] and dim % flatten_shape[idx_flat] == 0）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L92)

<a id="rule-86d145c6a4771"></a> `_infer_merge`。抛出 `NotImplementedError` 的分支条件为 `(非（dim == flatten_shape[idx_flat]）) and (非（dim > flatten_shape[idx_flat] and dim % flatten_shape[idx_flat] == 0）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L92)

<a id="rule-abe7ca1b887b2"></a> `_infer_split`。抛出 `ValueError` 的分支条件为 （`len(new_shape)` 等于 `0`） 且 （`product(tuple(old_shape))` 不等于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_algorithm.py#L52)

<a id="rule-065e04534dee8"></a> `_infer_split`。抛出 `ValueError` 的分支条件为 （`len(new_shape)` 等于 `0`） 且 （`product(tuple(old_shape))` 不等于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L52)

<a id="rule-457bb0b5a007c"></a> `_infer_split`。抛出 `ValueError` 的分支条件为 （`len(new_shape)` 等于 `0`） 且 （`product(tuple(old_shape))` 不等于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L52)

<a id="rule-355ef728ab59b"></a> `_infer_split`。抛出 `ValueError` 的分支条件为 （`len(new_shape)` 等于 `0`） 且 （`product(tuple(old_shape))` 不等于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L52)

<a id="rule-f7dc29823a2a4"></a> `_infer_split`。抛出 `ValueError` 的分支条件为 （`len(old_shape)` 等于 `0`） 且 （`product(tuple(new_shape))` 不等于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/evt/ir/layout_algorithm.py#L47)

<a id="rule-84a76e6c2e2cf"></a> `_infer_split`。抛出 `ValueError` 的分支条件为 （`len(old_shape)` 等于 `0`） 且 （`product(tuple(new_shape))` 不等于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L47)

<a id="rule-5ffd4674f0a40"></a> `_infer_split`。抛出 `ValueError` 的分支条件为 （`len(old_shape)` 等于 `0`） 且 （`product(tuple(new_shape))` 不等于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L47)

<a id="rule-925e3d2e61ee4"></a> `_infer_split`。抛出 `ValueError` 的分支条件为 （`len(old_shape)` 等于 `0`） 且 （`product(tuple(new_shape))` 不等于 `1`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/evt/ir/layout_algorithm.py#L47)

<a id="rule-755fdb26d22c7"></a> `_install_patched_ptx_loader._load_cuda_library`。抛出 `DSLRuntimeError` 的分支条件为 `cuda_load_to_device` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/custom_compile_cache.py#L163)

<a id="rule-368c50ed4b52c"></a> `_install_patched_ptx_loader._load_cuda_library`。抛出 `DSLRuntimeError` 的分支条件为 `self.engine` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/custom_compile_cache.py#L159)

<a id="rule-5e5cbd38204bb"></a> `_interleave_linear_and_gate`。断言要求 `sizes[dim] % (group_size * 2)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1241)

<a id="rule-a1e92676afc1d"></a> `_is_current_stream_capturing`。返回 `False` 的分支条件为 以下条件不成立（`hasattr(torch.cuda, 'is_current_stream_capturing')`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L651)

<a id="rule-6f507842c4be7"></a> `_is_hopper_or_later`。返回 `False` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/functional.py#L81)

<a id="rule-fbf12542f0ff1"></a> `_is_non_additive_by_name`。返回 `True` 的分支条件为 `n.endswith(suf)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L678)

<a id="rule-b374daa8879c3"></a> `_is_non_additive_by_name`。返回 `True` 的分支条件为 `n.endswith(suf)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L684)

<a id="rule-5e5e563cec659"></a> `_is_non_additive_by_name`。返回 `True` 的分支条件为 （`'per_'` 属于 `u`） 或 （`u` 等于 `'hertz'`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L681)

<a id="rule-840ed7466b7bb"></a> `_is_non_additive_by_name`。返回 `True` 的分支条件为 （`n.endswith('.pct')`） 或 （`'.pct_'` 属于 `n`） 或 （`n.endswith('_pct')`） 或 （`'_pct_'` 属于 `n`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/profiling/nvidia/ncu_helpers/ncu_utils.py#L675)

<a id="rule-d0bdb07eb70ac"></a> `_is_oom`。返回 `True` 的分支条件为 `issubclass(exc_type, torch.OutOfMemoryError)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/conftest.py#L242)

<a id="rule-86871c07f3a27"></a> `_is_oom`。返回 `True` 的分支条件为 （`issubclass(exc_type, RuntimeError)`） 且 （`'out of memory'` 属于 `str(exc_val).lower()`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/conftest.py#L244)

<a id="rule-49a63dda55c30"></a> `_is_sm100`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/conftest.py#L8)

<a id="rule-e738fdcc94e0c"></a> `_make_e4m3_test_inputs`。断言要求 `n % 24` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L745)

<a id="rule-862ca71ea6b04"></a> `_make_struct_type`。断言要求 `all((_is_struct_type(tp) or isinstance(tp, types.Type) for tp in raw_field_spec.values()))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_jit.py#L90)

<a id="rule-e43502593bdf7"></a> `_monkeypatch_add_torch_compile`。抛出 `ValueError` 的分支条件为 `(非（type(func) is types.FunctionType）) and (非（isinstance(func, CustomOpDef)）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/conftest.py#L99)

<a id="rule-eb1d0bcd564fb"></a> `_monkeypatch_add_torch_compile`。抛出 `ValueError` 的分支条件为 以下条件不成立（`hasattr(module, components[-1])`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/conftest.py#L108)

<a id="rule-37cbf02a905d5"></a> `_monkeypatch_add_torch_compile`。断言要求 `components[0]` 等于 `'flashinfer'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/conftest.py#L103)

<a id="rule-ef258ed3052c8"></a> `_mxfp8_swizzled_scale_len`。抛出 `ValueError` 的分支条件为 `(非（swizzle_layout == SfLayout.layout_128x4）) and (非（swizzle_layout == SfLayout.layout_8x4）) and (非（swizzle_layout == SfLayout.layout_linear）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L6124)

<a id="rule-6197c63967c2a"></a> `_normalize_A_log`。抛出 `ValueError` 的分支条件为 `A_log.numel()` 不等于 `HV`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1673)

<a id="rule-ea218d4dd9963"></a> `_normalize_dsv4_sparse_mla_kv_cache`。抛出 `ValueError` 的分支条件为 `(非（kv_cache.ndim == 3）) and (kv_cache.ndim != 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L714)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
