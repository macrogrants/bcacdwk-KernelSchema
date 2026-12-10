# PORTABLE · 算法实参和分发对象（55）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-170af194d523c03"></a> `test_cutlass_mla`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o_ans, o_ref, rtol=0.01, atol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L732)

<a id="operand-88beb39ac9d7bbf"></a> `test_decode_pretranspose_pool_int64_offset`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out_pool, out_direct, atol=atol, rtol=rtol`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L272)

<a id="operand-920eb254e0ecedb"></a> `test_decode_pretranspose_pool_int64_offset`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `pool_under_test[explicit_pool_idx], updated_state[0], atol=atol, rtol=rtol`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L273)

<a id="operand-1ce9f53cf014125"></a> `test_decode_pretranspose_pool_int64_offset_bf16`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out_pool, out_direct, atol=atol, rtol=rtol`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L437)

<a id="operand-09e5574de43c603"></a> `test_decode_pretranspose_pool_int64_offset_bf16`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `pool_storage[explicit_pool_idx], updated_state[0], atol=atol, rtol=rtol`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L438)

<a id="operand-6526c6e5bacec47"></a> `test_decode_pretranspose_pool_noncontiguous_state`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out_pool, out_direct, atol=atol, rtol=rtol`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L106)

<a id="operand-8aa7ea56650460e"></a> `test_decode_pretranspose_pool_noncontiguous_state`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `pool_under_test[indices], updated_state, atol=atol, rtol=rtol`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L107)

<a id="operand-88dd9106e5028d7"></a> `test_decode_pretranspose_pool_noncontiguous_state`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `pool_under_test[untouched], pool_source[untouched], atol=0.0, rtol=0.0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L113)

<a id="operand-2e05bfb9daf97b4"></a> `test_dump_logits`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o, o_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L227)

<a id="operand-2094d87a9f28a32"></a> `test_dump_logits`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `logits, p, rtol=0.02, atol=0.02`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L228)

<a id="operand-f69fdf2c2e4f177"></a> `test_ffpa_attn_forward_decode_impl_matches_sdpa_for_larger_queries`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1032)

<a id="operand-f5514bc61173fbe"></a> `test_ffpa_attn_func_boundary_seqlen`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1090)

<a id="operand-780d28ce42fd28a"></a> `test_ffpa_attn_func_causal_cross_attention`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1272)

<a id="operand-c050db2b1f4a6d9"></a> `test_ffpa_attn_func_causal_cross_attention`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1290)

<a id="operand-a507af3b881bd4a"></a> `test_ffpa_attn_func_causal_gqa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1332)

<a id="operand-468d2381ee976a6"></a> `test_ffpa_attn_func_causal_gqa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1349)

<a id="operand-38443b62280c8b4"></a> `test_ffpa_attn_func_causal_self_attention`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1251)

<a id="operand-a1d84051145ee6f"></a> `test_ffpa_attn_func_cross_attention`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1129)

<a id="operand-5e141f01937a579"></a> `test_ffpa_attn_func_cuda_attn_mask_cross_gqa_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L332)

<a id="operand-2e4aac7bb5fad94"></a> `test_ffpa_attn_func_cuda_attn_mask_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L307)

<a id="operand-501bdb21c413797"></a> `test_ffpa_attn_func_cuda_decode_dropout_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, atol=0.04, rtol=0.04`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L406)

<a id="operand-e3eed74e0434ea1"></a> `test_ffpa_attn_func_cuda_decode_gqa_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1004)

<a id="operand-7d601235904d9b5"></a> `test_ffpa_attn_func_cuda_decode_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L944)

<a id="operand-5a4fcc3367acbd2"></a> `test_ffpa_attn_func_cuda_dropout_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, atol=0.04, rtol=0.04`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L359)

<a id="operand-58b5c698a9c5bea"></a> `test_ffpa_attn_func_cuda_dropout_with_attn_mask_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, atol=0.04, rtol=0.04`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L388)

<a id="operand-11cbae9f227eb4d"></a> `test_ffpa_attn_func_gqa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1182)

<a id="operand-62a9fbf09f876b1"></a> `test_ffpa_attn_func_large_d_defaults_to_triton`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, q + k + v`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L596)

<a id="operand-7c479e082593583"></a> `test_ffpa_attn_func_large_d_keeps_selected_backend`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, q + k + v`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L547)

<a id="operand-753854896cea07b"></a> `test_ffpa_attn_func_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L145)

<a id="operand-605165c0a86a934"></a> `test_ffpa_attn_func_small_d_honors_output_buffer`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(torch.float16)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L782)

<a id="operand-adc0cfff7878c10"></a> `test_ffpa_attn_func_small_d_routes_to_flash_attention`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, _sdpa_ref(q, k, v), None=_tolerance(torch.float16)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L216)

<a id="operand-e5ba8d9de8cb0a4"></a> `test_ffpa_attn_func_too_large_d_falls_back_to_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(torch.float16)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L484)

<a id="operand-a1081fa8a9d8e9d"></a> `test_ffpa_attn_func_triton_additive_attn_mask_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(torch.float16)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L243)

<a id="operand-c48cb0473883f1a"></a> `test_ffpa_attn_func_triton_bool_attn_mask_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(torch.float16)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L231)

<a id="operand-61ed08de160294d"></a> `test_ffpa_attn_func_triton_decode_dropout_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=tol`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L458)

<a id="operand-6f6c0bff17c7b90"></a> `test_ffpa_attn_func_triton_decode_gqa_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L983)

<a id="operand-98f1c88a82878b2"></a> `test_ffpa_attn_func_triton_decode_heuristic_matches_sdpa_for_larger_queries`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1048)

<a id="operand-d11e43fd170cf35"></a> `test_ffpa_attn_func_triton_decode_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L912)

<a id="operand-eb6d6899726e3c8"></a> `test_ffpa_attn_func_triton_dropout_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(torch.float16)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L345)

<a id="operand-e4dcb71af5fac41"></a> `test_ffpa_attn_func_triton_forward_gqa_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L963)

<a id="operand-25c2639f230c051"></a> `test_ffpa_attn_func_triton_forward_matches_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, None=_tolerance(dtype)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L880)

<a id="operand-530b713f862ff38"></a> `test_ffpa_attn_func_triton_small_d_default_falls_back_to_sdpa`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, _sdpa_ref(q, k, v), None=_tolerance(torch.float16)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L260)

<a id="operand-511186635251360"></a> `test_ffpa_attn_func_triton_small_d_env_uses_triton`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, _sdpa_ref(q, k, v), None=_tolerance(torch.float16)`。 [源中调用或条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L282)

<a id="operand-9b8087ae733a8c7"></a> `test_fixed_size_segmented_reduce`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `SegmentIdxT{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_large_offsets.cu#L247)

<a id="operand-08ca8b002c03d76"></a> `test_fixed_size_segmented_reduce`。按需对被解引用的底层值应用 unary 函子。实参 `segment_index_it, index_to_offset_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_large_offsets.cu#L251)

<a id="operand-259c51f1878c243"></a> `test_fixed_size_segmented_reduce`。按同一逻辑下标组成多个底层元素的引用元组。实参 `cuda::std::make_tuple(offsets_it, offsets_it + 1)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_large_offsets.cu#L259)

<a id="operand-282cb69495de622"></a> `test_fixed_size_segmented_reduce`。按需对被解引用的底层值应用 unary 函子。实参 `offset_pair_it, get_offset_pair_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_large_offsets.cu#L260)

<a id="operand-bd1355273d29fe5"></a> `test_fixed_size_segmented_reduce`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `InputT{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_large_offsets.cu#L265)

<a id="operand-cc58f14dbf1b294"></a> `test_flash_sigmoid`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `o, o_ref, rtol=0.02, atol=0.02`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L166)

<a id="operand-9258bf98c526e90"></a> `test_fully_specialized`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `BarrierScope, CompletionF...`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/memcpy_async.h#L28)

<a id="operand-8ba8c99a5287f14"></a> `test_fully_specialized`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `BarrierScope, CompletionF...`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/memcpy_async.h#L32)

<a id="operand-33aff320f6f90bd"></a> `test_fused_add_rmsnorm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `x_fused, x_native, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L220)

<a id="operand-518f22735aac6dc"></a> `test_fused_add_rmsnorm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `residual_fused, residual_native, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L221)

<a id="operand-afbea1ab166463e"></a> `test_fused_add_rmsnorm_contiguous_overflow`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `x[i:i + 1], x_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L594)

<a id="operand-afa63cf12710c0c"></a> `test_fused_add_rmsnorm_contiguous_overflow`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `r[i:i + 1], r_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L595)

<a id="operand-cc515e13e56054b"></a> `test_fused_add_rmsnorm_int64_stride`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `x.contiguous(), x_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L444)

<a id="operand-7f12e234b1d11e5"></a> `test_fused_add_rmsnorm_int64_stride`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `r, r_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L445)

<a id="operand-e03f3f4ceec41a7"></a> `test_fused_add_rmsnorm_quant`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y.float(), x_native.float(), rtol=1, atol=1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L264)

<a id="operand-ebcd2e257737e61"></a> `test_fused_add_rmsnorm_quant`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `residual_fused, residual_native, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L265)

<a id="operand-2183456ae7ae717"></a> `test_fused_add_rmsnorm_quant_contiguous_overflow`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y[i:i + 1].float(), y_ref.float(), rtol=1, atol=1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L651)

<a id="operand-3633ba311464e85"></a> `test_fused_add_rmsnorm_quant_contiguous_overflow`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `r[i:i + 1], r_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L652)

<a id="operand-f27b0c55993e4b4"></a> `test_fused_add_rmsnorm_quant_int64_stride`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y.float(), x_ref.float(), rtol=1, atol=1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L470)

<a id="operand-5932b25e61dfc1c"></a> `test_fused_add_rmsnorm_quant_int64_stride`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `r, r_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L471)

<a id="operand-7601de92e6ccc5f"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 0.0], dtype=torch.float32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L137)

<a id="operand-102b3bfbaf4ea90"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 0.05]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L138)

<a id="operand-d196c88699d5191"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0.0, 1.0]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L139)

<a id="operand-aee5737e21fb498"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 0.6]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L141)

<a id="operand-143fa054f21f831"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 0.7]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L142)

<a id="operand-7e15672a7fd9bab"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 0.2]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L144)

<a id="operand-7dd29beb48539ef"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 0.3]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L145)

<a id="operand-6d9d6d281ba875a"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 0.45]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L147)

<a id="operand-36324571a6e6c3f"></a> `test_gemm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 0.6]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L148)

<a id="operand-7c5a36a09ef578f"></a> `test_gemma_fused_add_rmsnorm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `x_fused, x_native, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L330)

<a id="operand-2c46ef8cc464704"></a> `test_gemma_fused_add_rmsnorm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `residual_fused, residual_native, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L331)

<a id="operand-124c93659a3cc0b"></a> `test_gemma_fused_add_rmsnorm_contiguous_overflow`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `x[i:i + 1], x_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L619)

<a id="operand-38d59d8f8e91f50"></a> `test_gemma_fused_add_rmsnorm_contiguous_overflow`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `r[i:i + 1], r_ref, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L620)

<a id="operand-c22af1093ed22c0"></a> `test_gemma_norm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y_ref, y, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L295)

<a id="operand-c5068e4e5c73f93"></a> `test_green_ctx_affinity`。在断言启用情况下检查传入布尔条件。实参 `p.affine_data_place().is_extension(), "expected a green context data place (extension)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/affinity_gc.cu#L34)

<a id="operand-e0a5eddef57adc8"></a> `test_green_ctx_affinity`。在断言启用情况下检查传入布尔条件。实参 `!p.affine_data_place().is_extension(), "expected a device data place (not extension)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/affinity_gc.cu#L38)

<a id="operand-5d58a9ac8ca753b"></a> `test_green_ctx_affinity`。在断言启用情况下检查传入布尔条件。实参 `device_ordinal(p.affine_data_place()) == 0, "expected device 0"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/affinity_gc.cu#L39)

<a id="operand-c29b66b846ba24c"></a> `test_green_ctx_affinity`。在断言启用情况下检查传入布尔条件。实参 `handle.current_affinity().size() == 1, "invalid value"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/affinity_gc.cu#L43)

<a id="operand-fc8e41d1e865789"></a> `test_green_ctx_affinity`。在断言启用情况下检查传入布尔条件。实参 `handle.current_affinity()[0]->affine_data_place().is_extension(), "expected a green context data place (extension)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/affinity_gc.cu#L47)

<a id="operand-339447d40427660"></a> `test_green_ctx_affinity`。在断言启用情况下检查传入布尔条件。实参 `!handle.current_affinity()[0]->affine_data_place().is_extension(), "expected a device data place (not extension)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/affinity_gc.cu#L52)

<a id="operand-770e59762dfafae"></a> `test_h_against_fla`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `our_h.float(), ref_h.float(), atol=0.01, rtol=0.01, msg=f'h_out mismatch B={B} H={H} T={T} gk={use_gk} h0={use_h0}'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L118)

<a id="operand-ce8e3e7030c9688"></a> `test_h_against_fla`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `our_vnew.float(), ref_vnew.float(), atol=0.01, rtol=0.01, msg=f'v_new mismatch B={B} H={H} T={T} gk={use_gk} h0={use_h0}'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L128)

<a id="operand-a35faaeeef8b124"></a> `test_h_against_fla`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `our_ht.float(), ref_ht.float(), atol=0.01, rtol=0.01, msg=f'ht mismatch B={B} H={H} T={T} gk={use_gk} h0={use_h0}'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L138)

<a id="operand-61c92bce414ae72"></a> `test_is_done`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "Should not have thrown"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L31)

<a id="operand-2b323afd5e8f79c"></a> `test_keys`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `c2h::device_policy, keys1_d.begin(), keys1_d.end(), compare_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L41)

<a id="operand-7f68d14995fe8e8"></a> `test_keys`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `c2h::device_policy, keys2_d.begin(), keys2_d.end(), compare_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L42)

<a id="operand-5ef0bad46de1a9e"></a> `test_layernorm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, out_ref, rtol=0.01, atol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L347)

<a id="operand-208cb2a28e7b97c"></a> `test_layernorm_contiguous_overflow`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y[r:r + 1], ref, rtol=0.01, atol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L680)

<a id="operand-9a293773f43fe15"></a> `test_layout`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex/layout.pass.cpp#L21)

<a id="operand-340a8a507650fda"></a> `test_mla_page_index_uint32_overflow_regression`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out, ref, atol=0.001, rtol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_decode_kernel.py#L590)

<a id="operand-a6eea99fc0b2d99"></a> `test_mxfp8_grouped_quantize`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out[i, :mask_i].contiguous().view(torch.uint8), single_out[:mask_i].contiguous().view(torch.uint8), rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L127)

<a id="operand-c6077f389987572"></a> `test_mxfp8_grouped_quantize`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `scale_ans[:mask_i], scale_ref[:mask_i], rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L136)

<a id="operand-02ec55119b06492"></a> `test_mxfp8_grouped_quantize_concurrent_streams.assert_stream_matches`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `got, ref, rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L370)

<a id="operand-8b1265b6ed00e64"></a> `test_mxfp8_grouped_quantize_concurrent_streams.assert_stream_matches`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `got, ref, rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L372)

<a id="operand-7d10d1bc34947ad"></a> `test_mxfp8_grouped_quantize_cuda_graph`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out_graph.contiguous().view(torch.uint8), out_eager.contiguous().view(torch.uint8), rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L230)

<a id="operand-6ab52f45cd4fe70"></a> `test_mxfp8_grouped_quantize_cuda_graph`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `sf_graph, sf_eager, rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L236)

<a id="operand-d4780cb51f6a793"></a> `test_mxfp8_grouped_quantize_cuda_graph_pool_reuse`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out_graph.contiguous().view(torch.uint8), out_eager.contiguous().view(torch.uint8), rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L290)

<a id="operand-cfff514bfc1b75a"></a> `test_mxfp8_grouped_quantize_cuda_graph_pool_reuse`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `sf_graph, sf_eager, rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L296)

<a id="operand-936fd75dedc3a32"></a> `test_mxfp8_grouped_quantize_empty_group`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `out[i, :mask_i].contiguous().view(torch.uint8), single_out[:mask_i].contiguous().view(torch.uint8), rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L183)

<a id="operand-3e6d25928d44fff"></a> `test_mxfp8_grouped_quantize_empty_group`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `scale_ans[:mask_i], scale_ref[:mask_i], rtol=0, atol=0`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L191)

<a id="operand-ec493ecd20ccb9f"></a> `test_norm`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y_ref, y, rtol=0.001, atol=0.001`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L127)

<a id="operand-31df28f3093f5a2"></a> `test_norm_quant`。比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `y_ref.float(), y.float(), rtol=1, atol=1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L156)

<a id="operand-96400cd268e14a7"></a> `test_norm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 2.0, 3.0], dtype=torch.float32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L108)

<a id="operand-601bc43056ff260"></a> `test_norm_trace_check_tolerances_match_unit_tests`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[1.0, 2.0, 3.0], dtype=torch.float32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace.py#L118)

<a id="operand-057c49bd9c9701e"></a> `test_pairs`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `c2h::device_policy, keys1_d.begin(), keys1_d.end(), compare_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L214)

<a id="operand-5461fbc55249055"></a> `test_pairs`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `c2h::device_policy, keys2_d.begin(), keys2_d.end(), compare_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L215)

<a id="operand-faea8560aaa1682"></a> `test_pairs`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `c2h::device_policy, keys1_d.begin(), keys1_d.end(), values1_d.begin(), key_to_value<Value>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge.cu#L220)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
