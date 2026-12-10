# 接口的参数、形状和实际转调（18）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-faa0d76b5a7aa9"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int64 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v128256.json#L1)

<a id="source-31519d03ad035b"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v151936.json#L1)

<a id="source-056bd0b41f913c"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v151936.json#L1)

<a id="source-1cab35f5cd0147"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v151936.json#L1)

<a id="source-080b526d64c113"></a> 接口字段 `inputs/top_p` 采用的 dtype、形状或元素类型为 float32 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v151936.json#L1)

<a id="source-403f542417ff56"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int64 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v151936.json#L1)

<a id="source-e9307725f6f130"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v32000.json#L1)

<a id="source-ae37d6ca6c6148"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v32000.json#L1)

<a id="source-e7e2280cf2c962"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v32000.json#L1)

<a id="source-8c0b635b36bc25"></a> 接口字段 `inputs/top_p` 采用的 dtype、形状或元素类型为 unknown | ['batch_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v32000.json#L1)

<a id="source-f0613fb1ded42c"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int64 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v32000.json#L1)

<a id="source-2a46b6aff94ee5"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-81a36816122c8b"></a> 接口字段 `axes/q_len_per_request` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-ea14f44f202dba"></a> 接口字段 `axes/num_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-e60759e1846d4c"></a> 接口字段 `axes/head_dim_qk` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-3555b3d61b5b6f"></a> 接口字段 `axes/kv_lora_rank` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-64357c12b6d316"></a> 接口字段 `axes/qk_rope_head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-1e75539b031da6"></a> 接口字段 `axes/qk_nope_head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-57a3f991f21b7e"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-6dbc84fdd94ef9"></a> 接口字段 `axes/kv_pad_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-cf59c2f0454725"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-158966a694922c"></a> 接口字段 `axes/max_pages_per_seq` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-ce3ac8f0093a7c"></a> 接口字段 `inputs/query` 采用的 dtype、形状或元素类型为 float16 | ['batch_size', 'q_len_per_request', 'num_heads', 'head_dim_q。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-28b81d33737d55"></a> 接口字段 `inputs/kv_cache` 采用的 dtype、形状或元素类型为 float16 | ['num_pages', 'kv_pad_dim', 'page_size', 'head_dim_qk']。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-4f56063f5e20ee"></a> 接口字段 `inputs/qk_nope_head_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-4f63e2bbf7f4f1"></a> 接口字段 `inputs/kv_lora_rank` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-7ed9b7370a405f"></a> 接口字段 `inputs/qk_rope_head_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-28e5250472a9d7"></a> 接口字段 `inputs/block_tables` 采用的 dtype、形状或元素类型为 int32 | ['batch_size', 'max_pages_per_seq']。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-6786176b5b391b"></a> 接口字段 `inputs/seq_lens` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-2de9077a06cb16"></a> 接口字段 `inputs/max_seq_len` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-3edf617aeaa263"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 float16 | ['batch_size', 'q_len_per_request', 'num_heads', 'kv_lora_ra。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-274f1c61935932"></a> 接口字段 `axes/num_tokens` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-79a18b462a2c2c"></a> 接口字段 `axes/num_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-92fbd1a779d9d8"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-6f70676427c1c1"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-c513fe0c2b7029"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-c6a0516d2e91c1"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-fc7e941555e37b"></a> 接口字段 `axes/kv_cache_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-e49e0f0331e3e1"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-39ed8eb40cbc54"></a> 接口字段 `axes/max_pages_per_seq` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-f74d5315cf1b71"></a> 接口字段 `inputs/query` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-c0a1e42fe7fa30"></a> 接口字段 `inputs/kv_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'kv_cache_dim', 'num_kv_heads', 'page_size', '。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-2cb01793406112"></a> 接口字段 `inputs/block_tables` 采用的 dtype、形状或元素类型为 int32 | ['batch_size', 'max_pages_per_seq']。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-b8ffb79df5fa3a"></a> 接口字段 `inputs/seq_lens` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-d805f130b61889"></a> 接口字段 `inputs/max_seq_len` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-40905961cb73da"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-01e7811614339b"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-5f9f90264f4e5c"></a> 接口字段 `axes/q_len_per_request` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-5027aaed218eb5"></a> 接口字段 `axes/num_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-4823f6bad56ff3"></a> 接口字段 `axes/head_dim_qk` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-316f746f6d4434"></a> 接口字段 `axes/kv_lora_rank` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-ab242a81f1d8c4"></a> 接口字段 `axes/qk_rope_head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-df7e06ad1a5456"></a> 接口字段 `axes/qk_nope_head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-3a6676f5448cea"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-23b80c52b8e4d9"></a> 接口字段 `axes/kv_pad_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-e4c5ed35cf04b4"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-58306e9709f6a5"></a> 接口字段 `axes/max_pages_per_seq` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-f75f21ffb30955"></a> 接口字段 `inputs/query` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['batch_size', 'q_len_per_request', 'num_heads', 'head_dim_q。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-869ba9a811b6f3"></a> 接口字段 `inputs/kv_cache` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_pages', 'kv_pad_dim', 'page_size', 'head_dim_qk']。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-547548ace9359f"></a> 接口字段 `inputs/qk_nope_head_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-4f171a8dbd4c1c"></a> 接口字段 `inputs/kv_lora_rank` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-c360274ec6d48c"></a> 接口字段 `inputs/qk_rope_head_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-8a0128d2df833e"></a> 接口字段 `inputs/block_tables` 采用的 dtype、形状或元素类型为 int32 | ['batch_size', 'max_pages_per_seq']。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-72f8607f248274"></a> 接口字段 `inputs/seq_lens` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-6eab14c32477ce"></a> 接口字段 `inputs/max_seq_len` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-2feb4c973f2d57"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['batch_size', 'q_len_per_request', 'num_heads', 'kv_lora_ra。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-e0fc862730a79a"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-24d7d313b075d0"></a> 接口字段 `axes/beam_width` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-eb827db7b33801"></a> 接口字段 `axes/num_heads_qo` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-749f9fe23e28e5"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-a1ea52fc17aeda"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-d870f43153b18f"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-20b38d5da75219"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-89b71e4e5a17a4"></a> 接口字段 `axes/max_pages_per_seq` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-43b039e1124923"></a> 接口字段 `axes/num_semaphores` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-2f2fab542445e2"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'beam_width', 'num_heads_qo', 'head_dim']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-78d3cd4d9551a4"></a> 接口字段 `inputs/k_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-5c8466172f0c79"></a> 接口字段 `inputs/v_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-188e44716fa66d"></a> 接口字段 `inputs/page_table` 采用的 dtype、形状或元素类型为 int32 | ['batch_size', 'max_pages_per_seq']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-d1f532c780cd08"></a> 接口字段 `inputs/seq_lens` 采用的 dtype、形状或元素类型为 uint32 | ['batch_size', 'beam_width']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-e68f42c5226428"></a> 接口字段 `inputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'beam_width', 'num_heads_qo', 'head_dim']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-c8a4eee5454800"></a> 接口字段 `inputs/semaphores` 采用的 dtype、形状或元素类型为 uint32 | ['num_semaphores']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-c5523e12ac8105"></a> 接口字段 `inputs/num_kv_heads` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-7b97463c694884"></a> 接口字段 `inputs/page_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

<a id="source-d8d522134bfbbe"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'beam_width', 'num_heads_qo', 'head_dim']。这是此接口声明的返回或输入表示。 [xqa_h1_kv16_d8_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_h1_kv16_d8_ps2.json#L1)

[返回接口的参数、形状和实际转调（18）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
