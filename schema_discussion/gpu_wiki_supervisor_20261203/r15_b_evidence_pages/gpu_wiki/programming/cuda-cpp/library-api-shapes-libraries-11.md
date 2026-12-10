# 接口的参数、形状和实际转调（11）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-6d1123af4b3630"></a> 接口字段 `axes/num_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-53de1a9d106b88"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-021177f9971091"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-f690ac0d2c81e6"></a> 接口字段 `inputs/s` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_heads']。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-7b9fa8d7b9aa9a"></a> 接口字段 `inputs/v_other` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-ab7dbc130b436e"></a> 接口字段 `inputs/s_other` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_heads']。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-2eaa2d3862063c"></a> 接口字段 `inputs/mask` 采用的 dtype、形状或元素类型为 unknown | ['seq_len']。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-a2632d85a76f08"></a> 接口字段 `outputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-7d80f8d231ae1d"></a> 接口字段 `outputs/s` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_heads']。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

<a id="source-6cc0625e4a2317"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [merge_states_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_states_h32_d128.json#L1)

<a id="source-1d17cfd6046b38"></a> 接口字段 `axes/num_states` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [merge_states_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_states_h32_d128.json#L1)

<a id="source-d683c3af3d5118"></a> 接口字段 `axes/num_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [merge_states_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_states_h32_d128.json#L1)

<a id="source-3a959f0fbe788c"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [merge_states_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_states_h32_d128.json#L1)

<a id="source-feb7b1268666d0"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_states', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [merge_states_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_states_h32_d128.json#L1)

<a id="source-7fec84b40d4e67"></a> 接口字段 `inputs/s` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_states', 'num_heads']。这是此接口声明的返回或输入表示。 [merge_states_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_states_h32_d128.json#L1)

<a id="source-33837061cfc0eb"></a> 接口字段 `outputs/v_merged` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [merge_states_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_states_h32_d128.json#L1)

<a id="source-4f67e1bdb7b929"></a> 接口字段 `outputs/s_merged` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_heads']。这是此接口声明的返回或输入表示。 [merge_states_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_states_h32_d128.json#L1)

<a id="source-f17db1b53b4098"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [min_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/min_p_sampling_v32000.json#L1)

<a id="source-617be37b16c2db"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [min_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/min_p_sampling_v32000.json#L1)

<a id="source-d0be41cad8c962"></a> 接口字段 `axes/num_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [min_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/min_p_sampling_v32000.json#L1)

<a id="source-bf16dbe66624fe"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [min_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/min_p_sampling_v32000.json#L1)

<a id="source-0b4b1d11c0d504"></a> 接口字段 `inputs/min_p` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [min_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/min_p_sampling_v32000.json#L1)

<a id="source-df61ec64b0d66d"></a> 接口字段 `inputs/indices` 采用的 dtype、形状或元素类型为 unknown | ['num_indices']。这是此接口声明的返回或输入表示。 [min_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/min_p_sampling_v32000.json#L1)

<a id="source-5f149d913e8ce9"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [min_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/min_p_sampling_v32000.json#L1)

<a id="source-1cf74f7f3280a8"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-c566adf6504cbd"></a> 接口字段 `axes/num_qo_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-d48b454cc84ad3"></a> 接口字段 `axes/head_dim_ckv` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-cbda396f1a3bc8"></a> 接口字段 `axes/head_dim_kpe` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-134896e334ae27"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-4efcec1b125d1f"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-8f8e304f0a0303"></a> 接口字段 `axes/len_indptr` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-2091283872d630"></a> 接口字段 `axes/num_kv_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-9a6a60c28e34ac"></a> 接口字段 `inputs/q_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim_ckv']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-f30448afd1ea2c"></a> 接口字段 `inputs/q_pe` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim_kpe']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-4c96c7ced35a4f"></a> 接口字段 `inputs/ckv_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'head_dim_ckv']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-7281d556793340"></a> 接口字段 `inputs/kpe_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'head_dim_kpe']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-45b166e9ec31b5"></a> 接口字段 `inputs/kv_indptr` 采用的 dtype、形状或元素类型为 unknown | ['len_indptr']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-c066cc5007a0ca"></a> 接口字段 `inputs/kv_indices` 采用的 dtype、形状或元素类型为 unknown | ['num_kv_indices']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-5289c1581c3d59"></a> 接口字段 `inputs/return_lse` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-9554f7effc4809"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim_ckv']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-065f8c27064c32"></a> 接口字段 `outputs/lse` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'num_qo_heads']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps1.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps1.json#L1)

<a id="source-928b6e3c76bb80"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-6abb3afefd46e9"></a> 接口字段 `axes/num_qo_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-105791f1f60625"></a> 接口字段 `axes/head_dim_ckv` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-a8663ac38a9bd5"></a> 接口字段 `axes/head_dim_kpe` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-abf2f8c9ed6bca"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-575c59cf798117"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-8ff137ca7cf738"></a> 接口字段 `axes/len_indptr` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-937c75c0c8d721"></a> 接口字段 `axes/num_kv_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-2f521df4e45e74"></a> 接口字段 `inputs/q_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim_ckv']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-2eab5cf304da29"></a> 接口字段 `inputs/q_pe` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim_kpe']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-47e4cdc86afe48"></a> 接口字段 `inputs/ckv_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'head_dim_ckv']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-dfbb775f34be6d"></a> 接口字段 `inputs/kpe_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'head_dim_kpe']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-16b2f90b7c257e"></a> 接口字段 `inputs/kv_indptr` 采用的 dtype、形状或元素类型为 unknown | ['len_indptr']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-ab8372c18b1d41"></a> 接口字段 `inputs/kv_indices` 采用的 dtype、形状或元素类型为 unknown | ['num_kv_indices']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-cc19dfdf396661"></a> 接口字段 `inputs/return_lse` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-77f8d9b4006c5b"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim_ckv']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-6efe66a9cde686"></a> 接口字段 `outputs/lse` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'num_qo_heads']。这是此接口声明的返回或输入表示。 [mla_paged_decode_h16_ckv512_kpe64_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_paged_decode_h16_ckv512_kpe64_ps64.json#L1)

<a id="source-0efd6e64a143cf"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-7f81f5cb43fd87"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-c55c16b1549fd8"></a> 接口字段 `axes/rope_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-f02c59d8cf05ac"></a> 接口字段 `axes/no_rope_dim` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-6569ab5b5d8c57"></a> 接口字段 `axes/max_seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-c3b1dc9b185fc6"></a> 接口字段 `axes/rotary_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-a20870dbf65fe0"></a> 接口字段 `inputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-4062299526043d"></a> 接口字段 `inputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-80269a05904722"></a> 接口字段 `inputs/q_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-0dfa1d31e645e3"></a> 接口字段 `inputs/k_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-416f78d271ef96"></a> 接口字段 `inputs/cos_sin_cache` 采用的 dtype、形状或元素类型为 float32 | ['max_seq_len', 'rotary_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-0c10b5c9346d1b"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int64 | ['nnz']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-1c91ff33d79cb1"></a> 接口字段 `inputs/is_neox` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-7ea85e820c431b"></a> 接口字段 `outputs/q_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-fff4d097836e90"></a> 接口字段 `outputs/k_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-ee8d5b30d67644"></a> 接口字段 `outputs/q_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-c5c1735fbd5aa4"></a> 接口字段 `outputs/k_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-62e679b10bf7df"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-851809fbe59347"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-06ff2023782a8b"></a> 接口字段 `axes/rope_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-997fc63f797b0e"></a> 接口字段 `axes/no_rope_dim` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-0579c38329df79"></a> 接口字段 `axes/max_seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-99cc8c96a64d28"></a> 接口字段 `axes/rotary_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-83ffae50cc7e66"></a> 接口字段 `inputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-cedf5bdddcb7e7"></a> 接口字段 `inputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-a05c2a4baf30ce"></a> 接口字段 `inputs/q_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-6cb4a62d1b4453"></a> 接口字段 `inputs/k_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

[返回接口的参数、形状和实际转调（11）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
