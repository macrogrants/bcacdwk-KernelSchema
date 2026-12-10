# PORTABLE · 输入与测试条件（71）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e28f9c5b1597b"></a> `test_ffpa_attn_func_small_d_backward_consumes_saved_flash_state`。断言要求 `torch.count_nonzero(v.grad)` 等于 `0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L847)

<a id="rule-349b725f90dab"></a> `test_ffpa_attn_func_small_d_backward_consumes_saved_flash_state._fake_flash_backward`。断言要求 `rng_state.data_ptr()` 等于 `saved_seed.data_ptr()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L828)

<a id="rule-99355624ea659"></a> `test_ffpa_attn_func_small_d_backward_consumes_saved_flash_state._fake_flash_backward`。断言要求 `unused.data_ptr()` 等于 `saved_offset.data_ptr()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L829)

<a id="rule-9fff02b9b1d91"></a> `test_ffpa_attn_func_small_d_backward_smoke`。断言要求 `torch.isfinite(k.grad).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L768)

<a id="rule-02b207af709bf"></a> `test_ffpa_attn_func_small_d_backward_smoke`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L766)

<a id="rule-0e514454402e0"></a> `test_ffpa_attn_func_small_d_backward_smoke`。断言要求 `torch.isfinite(q.grad).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L767)

<a id="rule-44d593da87cb7"></a> `test_ffpa_attn_func_small_d_backward_smoke`。断言要求 `torch.isfinite(v.grad).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L769)

<a id="rule-577c511c30595"></a> `test_ffpa_attn_func_small_d_backward_smoke`。测试把 `'D'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L755)

<a id="rule-e666bdbeb452d"></a> `test_ffpa_attn_func_small_d_honors_output_buffer`。断言要求 `out.dtype` 等于 `out_buffer.dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L780)

<a id="rule-1a1bbb19a2bb9"></a> `test_ffpa_attn_func_small_d_honors_output_buffer`。断言要求 `out.shape` 等于 `out_buffer.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L779)

<a id="rule-61052f86c311a"></a> `test_ffpa_attn_func_small_d_honors_output_buffer`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L781)

<a id="rule-a1453fee02497"></a> `test_ffpa_attn_func_small_d_routes_to_flash_attention`。测试把 `'forward_backend'` 轮换为 `['cuda', 'triton']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L179)

<a id="rule-531e98a2219f4"></a> `test_ffpa_attn_func_triton_decode_dropout_matches_sdpa`。测试把 `'Nq,Nkv,D,causal'` 轮换为 `[(1, 4096, 512, False), (2, 4096, 512, False), (7, 4096, 512, False), (1, 8192, 320, True), (7, 4096, 512, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L410)

<a id="rule-cfc8da5cd62d1"></a> `test_ffpa_attn_func_triton_decode_dropout_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L409)

<a id="rule-a3be1c87a3f7f"></a> `test_ffpa_attn_func_triton_decode_gqa_matches_sdpa`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L981)

<a id="rule-e011461e7667a"></a> `test_ffpa_attn_func_triton_decode_gqa_matches_sdpa`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L980)

<a id="rule-95312f89528c8"></a> `test_ffpa_attn_func_triton_decode_gqa_matches_sdpa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L982)

<a id="rule-ecf816a3519fd"></a> `test_ffpa_attn_func_triton_decode_gqa_matches_sdpa`。测试把 `'Nq,D'` 轮换为 `[(1, 512), (5, 320)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L967)

<a id="rule-1d240a53152ea"></a> `test_ffpa_attn_func_triton_decode_gqa_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L966)

<a id="rule-e7a2bca87faaf"></a> `test_ffpa_attn_func_triton_decode_heuristic_matches_sdpa_for_larger_queries`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1046)

<a id="rule-aba78ae731dc2"></a> `test_ffpa_attn_func_triton_decode_heuristic_matches_sdpa_for_larger_queries`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1045)

<a id="rule-ae300b031da26"></a> `test_ffpa_attn_func_triton_decode_heuristic_matches_sdpa_for_larger_queries`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1047)

<a id="rule-2dd3c87f3051c"></a> `test_ffpa_attn_func_triton_decode_heuristic_matches_sdpa_for_larger_queries`。测试把 `'Nq,Nkv,D'` 轮换为 `[(32, 8192, 512), (512, 8192, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1036)

<a id="rule-9a307b582944a"></a> `test_ffpa_attn_func_triton_decode_heuristic_matches_sdpa_for_larger_queries`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1035)

<a id="rule-232dd5da0f1c0"></a> `test_ffpa_attn_func_triton_decode_matches_sdpa`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L910)

<a id="rule-27e4ec6df600b"></a> `test_ffpa_attn_func_triton_decode_matches_sdpa`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L909)

<a id="rule-605eb5c94156b"></a> `test_ffpa_attn_func_triton_decode_matches_sdpa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L911)

<a id="rule-4d0acb27b1cbd"></a> `test_ffpa_attn_func_triton_decode_matches_sdpa`。测试把 `'Nq,Nkv,D,causal'` 轮换为 `[(1, 4096, 512, False), (7, 4096, 320, False), (1, 8192, 512, False), (7, 8192, 512, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L884)

<a id="rule-3d439940d2858"></a> `test_ffpa_attn_func_triton_decode_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L883)

<a id="rule-cc92a19b105fa"></a> `test_ffpa_attn_func_triton_forward_backward_smoke`。断言要求 `torch.isfinite(k.grad).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1064)

<a id="rule-2ee995e5b6893"></a> `test_ffpa_attn_func_triton_forward_backward_smoke`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1062)

<a id="rule-9672d1a189145"></a> `test_ffpa_attn_func_triton_forward_backward_smoke`。断言要求 `torch.isfinite(q.grad).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1063)

<a id="rule-3bcca6d02242e"></a> `test_ffpa_attn_func_triton_forward_backward_smoke`。断言要求 `torch.isfinite(v.grad).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1065)

<a id="rule-9fdddd06ca32d"></a> `test_ffpa_attn_func_triton_forward_backward_smoke`。测试把 `'backward_backend'` 轮换为 `['sdpa', 'triton']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L1051)

<a id="rule-ecea94f70ef63"></a> `test_ffpa_attn_func_triton_forward_gqa_matches_sdpa`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L961)

<a id="rule-629a3a58cbfe9"></a> `test_ffpa_attn_func_triton_forward_gqa_matches_sdpa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L962)

<a id="rule-1defd001be39b"></a> `test_ffpa_attn_func_triton_forward_gqa_matches_sdpa`。测试把 `'D'` 轮换为 `[320, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L948)

<a id="rule-124d5a8ad17d8"></a> `test_ffpa_attn_func_triton_forward_gqa_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L947)

<a id="rule-a87a18a84dc0f"></a> `test_ffpa_attn_func_triton_forward_matches_sdpa`。断言要求 `out.dtype` 等于 `dtype`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L878)

<a id="rule-2adbfbc5e3a90"></a> `test_ffpa_attn_func_triton_forward_matches_sdpa`。断言要求 `out.shape` 等于 `ref.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L877)

<a id="rule-a3d25a305be47"></a> `test_ffpa_attn_func_triton_forward_matches_sdpa`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L879)

<a id="rule-ffc1a0562a91e"></a> `test_ffpa_attn_func_triton_forward_matches_sdpa`。测试把 `'B,H,Nq,Nkv,D,causal'` 轮换为 `TRITON_FORWARD_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L859)

<a id="rule-0201150bb1406"></a> `test_ffpa_attn_func_triton_forward_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L858)

<a id="rule-71f92d52a7963"></a> `test_ffpa_attn_func_triton_small_d_env_uses_triton`。断言要求 `out.shape` 等于 `q.shape`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L280)

<a id="rule-746e207148edc"></a> `test_ffpa_attn_func_triton_small_d_env_uses_triton`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_fwd.py#L281)

<a id="rule-ff97e8795495e"></a> `test_ffpa_bwd_basic`。测试把 `'B,H,N,D'` 轮换为 `BASIC_BWD_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L889)

<a id="rule-bf5d08401dda0"></a> `test_ffpa_bwd_basic`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L888)

<a id="rule-080f482d56618"></a> `test_ffpa_bwd_causal`。测试把 `'N,D'` 轮换为 `CAUSAL_BWD_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L921)

<a id="rule-02ab7eba4b12f"></a> `test_ffpa_bwd_causal`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L920)

<a id="rule-928908c9263da"></a> `test_ffpa_bwd_causal_gqa`。测试把 `'Nh_q,Nh_kv,N,D'` 轮换为 `CAUSAL_GQA_BWD_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1064)

<a id="rule-ec687294cde82"></a> `test_ffpa_bwd_causal_gqa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1063)

<a id="rule-d88198c22d189"></a> `test_ffpa_bwd_cross_attention`。测试把 `'Nq,Nkv,D'` 轮换为 `CROSS_BWD_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1105)

<a id="rule-9ca26aa4e81d5"></a> `test_ffpa_bwd_cross_attention`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1104)

<a id="rule-04a0f168efbca"></a> `test_ffpa_bwd_gqa`。测试把 `'Nh_q,Nh_kv,N,D'` 轮换为 `GQA_BWD_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L962)

<a id="rule-c1bf6726a42bc"></a> `test_ffpa_bwd_gqa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L961)

<a id="rule-21043bb095c20"></a> `test_ffpa_bwd_nograd_forward_ok`。测试把 `'D'` 轮换为 `HEADDIMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1153)

<a id="rule-e3083c379f94f"></a> `test_ffpa_bwd_nograd_forward_ok`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1152)

<a id="rule-b3a53946cf9d3"></a> `test_ffpa_bwd_preprocess_full_and_d_chunk`。测试把 `'N,D'` 轮换为 `[(191, 64), (191, 320), (257, 512), (129, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L405)

<a id="rule-2ea1e05a5aaa6"></a> `test_ffpa_bwd_preprocess_full_and_d_chunk`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L404)

<a id="rule-6e48212c02a6c"></a> `test_ffpa_bwd_sdpa_backend_additive_attn_mask_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1024)

<a id="rule-5b71c950267f7"></a> `test_ffpa_bwd_sdpa_backend_causal_cross_attention`。测试把 `'Nq,Nkv,D'` 轮换为 `[(512, 4096, 320), (512, 8192, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1128)

<a id="rule-f796b671b6fb1"></a> `test_ffpa_bwd_sdpa_backend_causal_cross_attention`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L1127)

<a id="rule-16faafaeb112a"></a> `test_ffpa_bwd_sdpa_backend_gqa`。测试把 `'Nh_q,Nh_kv,N,D'` 轮换为 `[(32, 4, 8192, 320), (8, 1, 8192, 320)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L989)

<a id="rule-bd1f5e5b6d8cd"></a> `test_ffpa_bwd_sdpa_backend_gqa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L988)

<a id="rule-80af66ab05cdf"></a> `test_ffpa_bwd_triton_decode_autotune_matches_sdpa`。测试把 `'Nq'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L699)

<a id="rule-31e1a34f77e85"></a> `test_ffpa_bwd_triton_decode_dropout_matches_sdpa`。测试把 `'Nq'` 轮换为 `[1, 7]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L802)

<a id="rule-4a0a6bcaa8f36"></a> `test_ffpa_bwd_triton_decode_matches_sdpa`。测试把 `'Nq'` 轮换为 `[1, 2, 3, 4, 7]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L627)

<a id="rule-c39c1ba4a1030"></a> `test_ffpa_bwd_triton_decode_matches_sdpa`。测试把 `'case'` 轮换为 `['base', 'causal', 'mask', 'gqa', 'd512']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L628)

<a id="rule-e87fc61e0fd55"></a> `test_ffpa_bwd_triton_decode_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L626)

<a id="rule-b4ca4f67c38e2"></a> `test_ffpa_bwd_triton_decode_single_query_causal_large_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L741)

<a id="rule-cc3bdd7b20733"></a> `test_ffpa_bwd_triton_grad_kv_storage_dtype_preserves_public_grad_dtype`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L516)

<a id="rule-75d8b9288fe48"></a> `test_ffpa_bwd_triton_grad_kv_storage_dtype_preserves_public_grad_dtype`。测试把 `'grad_kv_storage_dtype'` 轮换为 `[torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L517)

<a id="rule-01d8331aa97b6"></a> `test_ffpa_bwd_triton_internal_kv_storage_dtype_option`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L477)

<a id="rule-9d423190abdd3"></a> `test_ffpa_bwd_triton_preprocess_modes`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L431)

<a id="rule-732ad45e8181b"></a> `test_ffpa_bwd_triton_preprocess_modes`。测试把 `'preprocess_d_chunk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L432)

<a id="rule-e82fdf998d660"></a> `test_fi_trace_complete`。测试把 `'func,template,label'` 轮换为 `_E2E_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_fi_trace_template_consistency.py#L397)

<a id="rule-a795dfe11e79d"></a> `test_find_nearest_profile_custom_buckets`。测试把 `'leading_dim,expected_bucket'` 轮换为 `[(50, 100), (100, 100), (150, 100), (250, 200), (500, 500), (750, 500), (1000, 1000), (1500, 1000)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L549)

<a id="rule-e0f9c5fd0051d"></a> `test_find_nearest_profile_dynamic_and_constraint`。测试把 `'leading_dim,expected_bucket'` 轮换为 `[(1000, 512), (1024, 1024), (4000, 2048), (4096, 4096), (8000, 4096), (8192, 8192), (10000, 8192)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L58)

<a id="rule-7738555041943"></a> `test_find_nearest_profile_moe_shared_num_tokens_axis`。测试把 `'num_tokens,expected_bucket'` 轮换为 `[(1000, 512), (1024, 1024), (4000, 2048), (4096, 4096), (8000, 4096), (8192, 8192), (10000, 8192)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L124)

<a id="rule-71ae022de187a"></a> `test_find_nearest_profile_round_up`。测试把 `'leading_dim,expected_bucket'` 轮换为 `[(50, 100), (100, 100), (150, 200), (250, 500), (500, 500), (750, 1000), (1000, 1000), (1500, 1000)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L582)

<a id="rule-6fcd81d91dc3d"></a> `test_find_nearest_profile_single_tensor_bucketization_exact_powers`。测试把 `'num_tokens,expected_bucket'` 轮换为 `[(1024, 1024), (4096, 4096), (8192, 8192)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L94)

<a id="rule-ca3fdc04a9fcc"></a> `test_flash_attn_bwd_overflow`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2241)

<a id="rule-49bd797c0d426"></a> `test_flash_attn_bwd_overflow`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2241)

<a id="rule-7e19cf8873c2a"></a> `test_flash_attn_bwd_overflow`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1407)

<a id="rule-1d35c313011d5"></a> `test_flash_attn_bwd_overflow`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1407)

<a id="rule-536fc8530aaf1"></a> `test_flash_attn_bwd_overflow`。测试把 `'d'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2243)

<a id="rule-eef708b38f86c"></a> `test_flash_attn_bwd_overflow`。测试把 `'d'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2243)

<a id="rule-5a4669f522b40"></a> `test_flash_attn_bwd_overflow`。测试把 `'d'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1408)

<a id="rule-1b103b5cfc6b1"></a> `test_flash_attn_bwd_overflow`。测试把 `'d'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1408)

<a id="rule-4b0e491b04f79"></a> `test_flash_attn_bwd_overflow`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2240)

<a id="rule-74c61c9901799"></a> `test_flash_attn_bwd_overflow`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2240)

<a id="rule-9dc454367965c"></a> `test_flash_attn_bwd_overflow`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1406)

<a id="rule-c5f78ff589b6e"></a> `test_flash_attn_bwd_overflow`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1406)

<a id="rule-b080e43493d05"></a> `test_flash_attn_bwd_overflow`。测试把 `'seqlen'` 轮换为 `[1, 2, 5, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2245)

<a id="rule-a8ba5cb3e4144"></a> `test_flash_attn_bwd_overflow`。测试把 `'seqlen'` 轮换为 `[1, 2, 5, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2245)

<a id="rule-31b7486510598"></a> `test_flash_attn_bwd_overflow`。测试把 `'seqlen'` 轮换为 `[1, 2, 5, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1409)

<a id="rule-0ffbf2b33631f"></a> `test_flash_attn_bwd_overflow`。测试把 `'seqlen'` 轮换为 `[1, 2, 5, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn_ck.py#L1409)

<a id="rule-3c50efd6510a4"></a> `test_flash_attn_bwd_transpose`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_flash_attn.py#L2297)

<a id="rule-6c1c0abb548c6"></a> `test_flash_attn_bwd_transpose`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn.py#L2297)

<a id="rule-44162b0f6c85f"></a> `test_flash_attn_bwd_transpose`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/test_flash_attn_ck.py#L1466)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
