# 接口的参数、形状和实际转调（16）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-9b6cc3ea92ec12"></a> 接口字段 `inputs/rotary_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-61e5bbc62b14b6"></a> 接口字段 `inputs/interleave` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-c2fa8abcd4df8b"></a> 接口字段 `inputs/rope_theta` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-1cb21bd90081ad"></a> 接口字段 `outputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-86a55161816993"></a> 接口字段 `outputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-1fcfba23de1c11"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-b35a3093135e79"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-67df305f8e6340"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-2fd22efa07b66c"></a> 接口字段 `axes/rope_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-84452419e7166d"></a> 接口字段 `axes/no_rope_dim` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-5d541c48fd00b1"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-789dc6aed85a06"></a> 接口字段 `axes/max_seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-0ea3ef9bae1d57"></a> 接口字段 `axes/rotary_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-002dda6aa0e911"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-cea0ca2d943225"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-ec57b0967f7e5f"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-2468098a48a5cd"></a> 接口字段 `axes/batch_size_plus_1` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-e4e01e95ee39e3"></a> 接口字段 `axes/num_kv_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-ebb46212eb5648"></a> 接口字段 `inputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-8f32cf2a9c2529"></a> 接口字段 `inputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-df8527a935211a"></a> 接口字段 `inputs/q_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-1f31f3f8c069cb"></a> 接口字段 `inputs/k_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-e16b431146e349"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-765344634e8b6a"></a> 接口字段 `inputs/cos_sin_cache` 采用的 dtype、形状或元素类型为 float32 | ['max_seq_len', 'rotary_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-d2628970768562"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-90b695a3b42d60"></a> 接口字段 `inputs/k_cache` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_pages', 'page_size', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-a3472b7ad9670a"></a> 接口字段 `inputs/v_cache` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_pages', 'page_size', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-076145b0cbaf67"></a> 接口字段 `inputs/kv_indices` 采用的 dtype、形状或元素类型为 int32 | ['num_kv_indices']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-f23411fd872c23"></a> 接口字段 `inputs/kv_indptr` 采用的 dtype、形状或元素类型为 int32 | ['batch_size_plus_1']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-286dbffb9a248d"></a> 接口字段 `inputs/batch_indices` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-c56f4590b6e635"></a> 接口字段 `inputs/positions` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-165b3b2703ccc4"></a> 接口字段 `inputs/is_neox` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-750d16fec4de58"></a> 接口字段 `outputs/q_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-9a1f6b04595f71"></a> 接口字段 `outputs/q_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-0f05cbf7f9b744"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-ef2e1796d39e05"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-2463620fd2b2ea"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-89cde0f4ec0314"></a> 接口字段 `axes/rope_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-9bf0330f0ce0fc"></a> 接口字段 `axes/no_rope_dim` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-44a53976bce09c"></a> 接口字段 `axes/max_seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-7f503724559c05"></a> 接口字段 `axes/rotary_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-3d7076437868f4"></a> 接口字段 `inputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-bc0e3e4452e710"></a> 接口字段 `inputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-33337af637c17f"></a> 接口字段 `inputs/q_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-18c266573b85d2"></a> 接口字段 `inputs/k_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-7802a18b822a64"></a> 接口字段 `inputs/cos_sin_cache` 采用的 dtype、形状或元素类型为 float32 | ['max_seq_len', 'rotary_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-70f94613767f0c"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-e226b326954524"></a> 接口字段 `inputs/is_neox` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-9ed10b1ccd0ed9"></a> 接口字段 `outputs/q_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-5bf6836fa5e2d2"></a> 接口字段 `outputs/k_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_k_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-ead4e405a9a728"></a> 接口字段 `outputs/q_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-eef541c76a6805"></a> 接口字段 `outputs/k_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_k_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-2ff249614f9932"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-61303ee1023d3d"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-9919614542d27e"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-37865485e906fc"></a> 接口字段 `axes/rope_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-af43e524da9080"></a> 接口字段 `axes/no_rope_dim` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-7df4ac7d142822"></a> 接口字段 `axes/max_seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-34097190ea82ff"></a> 接口字段 `axes/rotary_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-3ecbba7f2698b9"></a> 接口字段 `inputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-b429c86a70e4ca"></a> 接口字段 `inputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-0199b98ebb505c"></a> 接口字段 `inputs/q_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-c8c308784f35e3"></a> 接口字段 `inputs/k_nope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-e973c40e225c74"></a> 接口字段 `inputs/cos_sin_cache` 采用的 dtype、形状或元素类型为 float32 | ['max_seq_len', 'rotary_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-27d295e79ba4fa"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-34ab8e1c312b3c"></a> 接口字段 `inputs/is_neox` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-2210982332d67b"></a> 接口字段 `outputs/q_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-61835208be0284"></a> 接口字段 `outputs/k_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_k_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-ae84f6500bbb9c"></a> 接口字段 `outputs/q_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-4b60183ee8fdc4"></a> 接口字段 `outputs/k_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_k_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-47f0deaf429a01"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_logits_v32000.json#L1)

<a id="source-7622b1db04fb22"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_logits_v32000.json#L1)

<a id="source-0364b43d2b9870"></a> 接口字段 `axes/num_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_logits_v32000.json#L1)

<a id="source-6cff27724f2a04"></a> 接口字段 `inputs/logits` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_logits_v32000.json#L1)

<a id="source-bbd59e78ad20f3"></a> 接口字段 `inputs/indices` 采用的 dtype、形状或元素类型为 unknown | ['num_indices']。这是此接口声明的返回或输入表示。 [sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_logits_v32000.json#L1)

<a id="source-048f973a921293"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_logits_v32000.json#L1)

<a id="source-8f42d2fc42f6cd"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [sampling_from_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_probs_v32000.json#L1)

<a id="source-7cde313bbf34b2"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [sampling_from_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_probs_v32000.json#L1)

<a id="source-e33cb4942b2c0a"></a> 接口字段 `axes/num_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [sampling_from_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_probs_v32000.json#L1)

<a id="source-7fd9e70e373962"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [sampling_from_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_probs_v32000.json#L1)

<a id="source-2384df90537450"></a> 接口字段 `inputs/indices` 采用的 dtype、形状或元素类型为 unknown | ['num_indices']。这是此接口声明的返回或输入表示。 [sampling_from_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_probs_v32000.json#L1)

<a id="source-5370c9152252fb"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [sampling_from_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/sampling_from_probs_v32000.json#L1)

<a id="source-520e2db71554a3"></a> 接口字段 `axes/total_rows` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [segment_gemm_run_k128_n64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/segment_gemm_run_k128_n64.json#L1)

<a id="source-81c1ea206d0e52"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [segment_gemm_run_k128_n64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/segment_gemm_run_k128_n64.json#L1)

<a id="source-e6807da835f021"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [segment_gemm_run_k128_n64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/segment_gemm_run_k128_n64.json#L1)

[返回接口的参数、形状和实际转调（16）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
