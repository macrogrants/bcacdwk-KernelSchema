# PORTABLE · 输入与测试条件（100）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-89dfc14138b22"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `out_dtype` 等于 `'nvfp4'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2830)

<a id="rule-4a8f6b798c034"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `query.dtype` 等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2798)

<a id="rule-4aa8e805d06a1"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）；isinstance(out_dtype, torch.dtype) or out_dtype is None`。断言要求 `o_sf_scale` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2858)

<a id="rule-f56111d09000b"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）；isinstance(out_dtype, torch.dtype) or out_dtype is None`。断言要求 `o_sf_vec_size` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2859)

<a id="rule-4711cbc720bec"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；非（q_len_per_req is not None）`。断言要求 `max_q_len` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2881)

<a id="rule-da35967c4e30e"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（isinstance(kv_cache, tuple)）；非（kv_cache.shape[1] == 1）`。断言要求 `kv_cache.shape[1]` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2690)

<a id="rule-30c24fc58817c"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `NotImplementedError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （（`return_lse`） 或 （`lse` 对象不同于 `None`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2791)

<a id="rule-5d7be86639754"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `NotImplementedError` 的分支条件为 （`has_var_q`） 且 （（`return_lse`） 或 （`lse` 对象不同于 `None`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2866)

<a id="rule-7bf8e7219f66f"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `TypeError` 的分支条件为 （`isinstance(bmm1_scale, torch.Tensor)`） 且 （`bmm1_scale.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2745)

<a id="rule-4a80684835c63"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `TypeError` 的分支条件为 （`isinstance(bmm2_scale, torch.Tensor)`） 且 （`bmm2_scale.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2748)

<a id="rule-22121bc69a8b4"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `(has_var_q) and (非（max_q_len is None）) and (max_q_len <= 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2910)

<a id="rule-55798ae736d9d"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `(has_var_q) and (非（max_q_len is None）) and (非（max_q_len <= 0）) and (max_q_len > query.size(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2912)

<a id="rule-33d58ef0d6c98"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `(return_lse) and (非（lse is None）) and (非（tuple(lse.shape) == flat_lse_shape）) and (非（tuple(lse.shape) == nested_lse_shape）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3025)

<a id="rule-07330ca15c53a"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `(非（backend == 'cute-dsl'）) and (backend == 'trtllm-gen') and (trtllm_gen_not_supported_reason is not None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3053)

<a id="rule-fd95223ba8f69"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `(非（backend == 'cute-dsl'）) and (非（backend == 'trtllm-gen'）) and (not runner_names)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3062)

<a id="rule-21c82f0b227ad"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `backend` 不属于 `('auto', 'trtllm-gen', 'cute-dsl', 'sparse')`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2811)

<a id="rule-e27bcf3809d99"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `seq_lens` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2836)

<a id="rule-a60ea0d86e4ef"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'cute-dsl'`） 且 （`cute_dsl_reason` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3049)

<a id="rule-3ec1569fb83fc"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （`query.size(1)` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2781)

<a id="rule-4c8dd9ef43973"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （`seq_lens` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2761)

<a id="rule-b2ced64f3fef8"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （`sinks` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2779)

<a id="rule-0c9cf04402090"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （`skip_softmax_threshold_scale_factor` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2785)

<a id="rule-755eb553ee4de"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （`sparse_mla_top_k` 大于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2763)

<a id="rule-f801db08930c6"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （以下条件不成立（`is_sm12x_supported(query.device)`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2767)

<a id="rule-70eb01f48dc61"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （以下条件不成立（`uses_shared_paged_kv_idx`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2787)

<a id="rule-5a5be8114911d"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （以下条件不成立（（`fp8_ok`） 或 （`bf16_ok`）））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2775)

<a id="rule-f751aea066df2"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`backend` 等于 `'xqa'`） 且 （（`cum_seq_lens_q` 对象不同于 `None`） 或 （`max_q_len` 对象不同于 `None`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2765)

<a id="rule-7f0b666c4ea71"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`backend` 等于 `'cute-dsl'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2864)

<a id="rule-a960bb3fd9d3d"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`batch_size` 不等于 `seq_lens.size(0)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2889)

<a id="rule-3ba5d48e6348e"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`cum_seq_lens_q.ndim` 不等于 `1`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2882)

<a id="rule-4b1a277183f06"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`cum_seq_lens_q.size(0)` 小于 `2`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2886)

<a id="rule-945c179b93037"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`max_q_len` 对象是 `None`） 且 （`cum_seq_lens_q_host[-1].item()` 不等于 `query.size(0)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2898)

<a id="rule-4dbc79f080c84"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`max_q_len` 对象是 `None`） 且 （`cum_seq_lens_q_host[0].item()` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2896)

<a id="rule-e805868793618"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`max_q_len` 对象是 `None`） 且 （`max_q_len` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2906)

<a id="rule-2fe416c2e03e3"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`max_q_len` 对象是 `None`） 且 （`torch.any(q_lens < 0).item()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2903)

<a id="rule-e1578559b2ea7"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`has_var_q`） 且 （`query.ndim` 不等于 `3`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2870)

<a id="rule-e66823ff7f249"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`max_q_len` 对象不同于 `None`） 且 （`cum_seq_lens_q` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2750)

<a id="rule-be01076069843"></a> `trtllm_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 （`skip_softmax_threshold_scale_factor` 对象不同于 `None`） 且 （`sparse_mla_top_k` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L2859)

<a id="rule-c04356d399ba6"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 `(非（input_layout == 'PACKED_QKV'）) and (input_layout == 'CONTIGUOUS_Q_KV') and (kv_cache.dim() != 4 or kv_cache.shape[1] != 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4649)

<a id="rule-4f1c4f187fd75"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 `(非（input_layout == 'PACKED_QKV'）) and (非（input_layout == 'CONTIGUOUS_Q_KV'）) and (input_layout == 'Q_PAGED_KV_NHD') and (paged_kv.dim() != 5 or paged_kv.shape[1] != 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4658)

<a id="rule-966426a2554d8"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 `(非（input_layout == 'PACKED_QKV'）) and (非（input_layout == 'CONTIGUOUS_Q_KV'）) and (非（input_layout == 'Q_PAGED_KV_NHD'）) and (input_layout == 'Q_PAGED_KV_HND') and (block_tables is None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4671)

<a id="rule-9f8f7719b0c8c"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 `(非（input_layout == 'PACKED_QKV'）) and (非（input_layout == 'CONTIGUOUS_Q_KV'）) and (非（input_layout == 'Q_PAGED_KV_NHD'）) and (input_layout == 'Q_PAGED_KV_HND') and (paged_kv.dim() != 5 or paged_kv.shape[1] != 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4666)

<a id="rule-45dec0b17c992"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 `(非（input_layout == 'PACKED_QKV'）) and (非（input_layout == 'CONTIGUOUS_Q_KV'）) and (非（input_layout == 'Q_PAGED_KV_NHD'）) and (非（input_layout == 'Q_PAGED_KV_HND'）) and (非（input_layout == 'SEPARATE_Q_K_V'）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4688)

<a id="rule-f0693a2e93b4a"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 （`input_layout` 等于 `'PACKED_QKV'`） 且 （（`qkv.dim()` 不等于 `4`） 或 （`qkv.shape[1]` 不等于 `3`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4640)

<a id="rule-46fe3e4a4a437"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 （`is_e4m3`） 且 （`is_sm12x_supported(query.device)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4764)

<a id="rule-0b7c177b3f476"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 （`uses_chunked`） 且 （`is_sm12x_supported(query.device)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4734)

<a id="rule-219fd10ec0407"></a> `trtllm_fmha_v2_prefill`。抛出 `ValueError` 的分支条件为 （（`uses_sliding_window`） 或 （`uses_chunked`）） 且 （`is_non_causal`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4723)

<a id="rule-3df1ce4a426c7"></a> `trtllm_fmha_v2_prefill`。分支 `input_layout == 'PACKED_QKV'`。断言要求 `isinstance(qkv, torch.Tensor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4638)

<a id="rule-676d0d2cc3e8d"></a> `trtllm_fmha_v2_prefill`。分支 `非（input_layout == 'PACKED_QKV'）；input_layout == 'CONTIGUOUS_Q_KV'`。断言要求 `isinstance(qkv, tuple)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4646)

<a id="rule-bba1b69da8085"></a> `trtllm_fmha_v2_prefill`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；input_layout == 'Q_PAGED_KV_NHD'`。断言要求 `isinstance(qkv, tuple)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4655)

<a id="rule-fd7c315f94efb"></a> `trtllm_fmha_v2_prefill`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；非（input_layout == 'Q_PAGED_KV_NHD'）；input_layout == 'Q_PAGED_KV_HND'`。断言要求 `isinstance(qkv, tuple)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4663)

<a id="rule-bef1a9ef9d8f0"></a> `trtllm_fmha_v2_prefill`。分支 `非（input_layout == 'PACKED_QKV'）；非（input_layout == 'CONTIGUOUS_Q_KV'）；非（input_layout == 'Q_PAGED_KV_NHD'）；非（input_layout == 'Q_PAGED_KV_HND'）；input_layout == 'SEPARATE_Q_K_V'`。断言要求 `isinstance(qkv, tuple)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4675)

<a id="rule-1b78379dc7efb"></a> `trtllm_ragged_attention_deepseek`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (query.dtype in (torch.float8_e4m3fn, torch.float8_e5m2) and out.dtype in (torch.float8_e4m3fn, torch.float8_e5m2))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3974)

<a id="rule-2633f02d3dfa6"></a> `trtllm_ragged_attention_deepseek`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (tuple(out.shape) != expected_shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3967)

<a id="rule-3f06d1c72cde4"></a> `trtllm_ragged_attention_deepseek`。断言要求 （`is_dsr1`） 或 （`is_smaller_dimensions`） 或 （`is_glm5`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3941)

<a id="rule-1ecee78ded495"></a> `trtllm_ragged_attention_deepseek`。分支 `backend == 'cute-dsl'`。断言要求 `query.dtype` 属于 `_SUPPORTED_DTYPES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3992)

<a id="rule-e9eae812365d4"></a> `trtllm_ragged_attention_deepseek`。分支 `backend == 'cute-dsl'`。断言要求 `sum(num_elts_per_sage_attn_blk)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4002)

<a id="rule-1ded2256b9fc0"></a> `trtllm_ragged_attention_deepseek`。分支 `backend == 'cute-dsl'`。断言要求 以下条件不成立（`isinstance(bmm1_scale, torch.Tensor)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3996)

<a id="rule-3dbd0459471f5"></a> `trtllm_ragged_attention_deepseek`。分支 `backend == 'cute-dsl'`。断言要求 以下条件不成立（`isinstance(bmm2_scale, torch.Tensor)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L3999)

<a id="rule-b4f9160ceb495"></a> `trtllm_ragged_attention_deepseek`。分支 `return_lse`。断言要求 `lse` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4084)

<a id="rule-537570a8f0758"></a> `trtllm_ragged_attention_deepseek`。分支 `非（backend == 'cute-dsl'）；isinstance(bmm1_scale, torch.Tensor)`。断言要求 `bmm1_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4038)

<a id="rule-f4fbf5390eb31"></a> `trtllm_ragged_attention_deepseek`。分支 `非（backend == 'cute-dsl'）；isinstance(bmm2_scale, torch.Tensor)`。断言要求 `bmm2_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4041)

<a id="rule-0e3f10415e4e5"></a> `tuple_factory`。抛出 `NotImplementedError` 的分支条件为 `(非（dtype == 'int64_t'）) and (非（dtype in ['int', 'int32_t']）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/c_types.py#L569)

<a id="rule-50c7541fbd81d"></a> `tuple_factory`。抛出 `NotImplementedError` 的分支条件为 `(非（dtype == 'int64_t'）) and (非（dtype in ['int', 'int32_t']）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/c_types.py#L572)

<a id="rule-ac1762fba3541"></a> `tuple_factory`。抛出 `NotImplementedError` 的分支条件为 `(非（dtype == 'int64_t'）) and (非（dtype in ['int', 'int32_t']）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/c_types.py#L572)

<a id="rule-02121bd2fb774"></a> `tuple_factory_.TupleType.__init__`。断言要求 `len(fields)` 等于 `len(args)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/c_types.py#L542)

<a id="rule-a4fbc550d81d7"></a> `tuple_factory_.TupleType.__init__`。断言要求 `len(fields)` 等于 `len(args)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/c_types.py#L545)

<a id="rule-cff57f9770122"></a> `tuple_factory_.TupleType.__init__`。断言要求 `len(fields)` 等于 `len(args)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/c_types.py#L545)

<a id="rule-ee47d4f840279"></a> `validate`。抛出 `ValueError` 的分支条件为 `len(data)` 大于 `16 * 1024 * 1024`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/cuda_manifest.py#L64)

<a id="rule-500ef30bd5529"></a> `validate`。抛出 `ValueError` 的分支条件为 （`len(files)` 大于 `2001`） 或 （`sum((len(v) for k, v in files.items() if k != 'solution.json'))` 大于 `4 * 1024 * 1024`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/cuda_manifest.py#L61)

<a id="rule-b97e5836c8931"></a> `validate`。抛出 `ValueError` 的分支条件为 （`value` 对象是 `None`） 或 （`set(files)` 不等于 `{'solution.json', *value['source']['files']}`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/formats/cuda_manifest.py#L59)

<a id="rule-b35399c93161a"></a> `validate_and_update_archs`。抛出 `ValueError` 的分支条件为 （`'native'` 属于 `archs`） 且 （`len(archs)` 大于 `1`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L211)

<a id="rule-91995c17915bd"></a> `validate_and_update_archs`。抛出 `ValueError` 的分支条件为 （`'native'` 属于 `archs`） 且 （`len(archs)` 大于 `1`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L210)

<a id="rule-ef927cda996d8"></a> `validate_and_update_archs`。断言要求 `all((arch in allowed_archs for arch in archs))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/setup.py#L206)

<a id="rule-98dee56af7946"></a> `validate_and_update_archs`。断言要求 `all((arch in allowed_archs for arch in archs))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/setup.py#L205)

<a id="rule-ac676bda03ef7"></a> `validate_arch_for_backend`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/moe_ep/_validators.py#L43)

<a id="rule-79feb5c40bef0"></a> `validate_executor`。抛出 `TypeError` 的分支条件为 以下条件不成立（`isinstance(executor.capabilities, BackendCapabilities)`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/contracts/execution.py#L458)

<a id="rule-c0e9a097b5717"></a> `validate_executor`。抛出 `TypeError` 的分支条件为 （`executor.resource_identity` 对象不同于 `None`） 且 （以下条件不成立（`isinstance(executor.resource_identity, ResourceIdentity)`））。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/contracts/execution.py#L460)

<a id="rule-f253669d7081a"></a> `validate_executor`。抛出 `TypeError` 的分支条件为 （以下条件不成立（`isinstance(executor, Executor)`）） 或 （以下条件不成立（`callable(executor.run)`））。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/contracts/execution.py#L456)

<a id="rule-a1916527fc8cb"></a> `validate_input_files`。抛出 `UnsupportedExecution` 的分支条件为 `(非（source.exists()）) and (relative.name in _PROTECTED_INPUTS)`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_transport.py#L99)

<a id="rule-552a932925410"></a> `validate_input_files`。抛出 `UnsupportedExecution` 的分支条件为 `(非（source.exists()）) and (非（relative.name in _PROTECTED_INPUTS）) and (current.is_symlink())`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_transport.py#L104)

<a id="rule-4e770e3cc0942"></a> `validate_input_files`。抛出 `UnsupportedExecution` 的分支条件为 `any((part in _PROTECTED_DIRS for part in relative.parts))`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_transport.py#L87)

<a id="rule-b9aaaded752a2"></a> `validate_input_files`。抛出 `UnsupportedExecution` 的分支条件为 `input_limit` 不超过 `0`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_transport.py#L79)

<a id="rule-6b3a79069f6d5"></a> `validate_input_files`。抛出 `UnsupportedExecution` 的分支条件为 `len(item.content)` 大于 `input_limit`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_transport.py#L85)

<a id="rule-4b5fb55c5e94d"></a> `validate_input_files`。抛出 `UnsupportedExecution` 的分支条件为 （`relative.as_posix()` 属于 `INPUT_SKIP_PATHS`） 或 （`relative.suffix` 属于 `INPUT_SKIP_SUFFIXES`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_transport.py#L83)

<a id="rule-ff7d5d3f91bfa"></a> `validate_input_files`。抛出 `UnsupportedExecution` 的分支条件为 （`source.exists()`） 且 （（`source.read_bytes()` 不等于 `item.content`） 或 （`stat.st_mode & 511` 不等于 `item.mode`））。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_transport.py#L97)

<a id="rule-2cf1d68bfe230"></a> `validate_input_files`。抛出 `UnsupportedExecution` 的分支条件为 （`source.exists()`） 且 （（以下条件不成立（`source.is_file()`）） 或 （`stat.st_nlink` 不等于 `1`））。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/command_transport.py#L95)

<a id="rule-7a634b01cd080"></a> `validate_tags`。抛出 `Exception` 的分支条件为 `tag` 不属于 `all_tags`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L1020)

<a id="rule-d73281c9d12cf"></a> `validate_tags`。抛出 `Exception` 的分支条件为 （`'gpu'` 属于 `matrix_job`） 且 （`gpu` 不属于 `matrix_yaml['gpus'].keys()`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L1032)

<a id="rule-66a0779821535"></a> `validate_tags`。抛出 `Exception` 的分支条件为 （以下条件不成立（`ignore_required`）） 且 （`'cudacxx'` 属于 `matrix_job`） 且 （（`matrix_job['cudacxx']` 等于 `'clang'`） 且 （（`'cxx'` 不属于 `matrix_job`） 或 （`'clang'` 不属于 `matrix_job['cxx']`）））。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L1010)

<a id="rule-87513ae77cc04"></a> `validate_tags`。抛出 `Exception` 的分支条件为 （以下条件不成立（`ignore_required`）） 且 （`tag` 不属于 `matrix_job`） 且 （`tag_info['required']`）。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/.github/actions/workflow-build/build-workflow.py#L1001)

<a id="rule-aadf0d7799fc1"></a> `workspace_num_chunks_host`。抛出 `RuntimeError` 的分支条件为 `cu_seqlens.ndim` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/varlen_helper.py#L20)

<a id="rule-10897dc4fc7ab"></a> `xqa_batch_decode_with_kv_cache`。分支 `kv_cache_sf is not None；非（isinstance(kv_cache_sf, tuple)）`。断言要求 `kv_cache_sf.shape[1]` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L3055)

<a id="rule-25bd09ff3e451"></a> `xqa_batch_decode_with_kv_cache`。分支 `非（isinstance(kv_cache, tuple)）；非（kv_cache.shape[1] == 1）`。断言要求 `kv_cache.shape[1]` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L3042)

<a id="rule-cc5a7d224c720"></a> `xqa_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `q_len_per_request` 不等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3244)

<a id="rule-ea86ebc9c97c2"></a> `xqa_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 `sinks` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3260)

<a id="rule-0b57bbf4ea30f"></a> `xqa_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 以下条件不成立（`is_sm12x_supported(query.device)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3248)

<a id="rule-17a80989853f7"></a> `xqa_batch_decode_with_kv_cache_mla`。抛出 `ValueError` 的分支条件为 以下条件不成立（（`fp8_ok`） 或 （`bf16_ok`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L3256)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
