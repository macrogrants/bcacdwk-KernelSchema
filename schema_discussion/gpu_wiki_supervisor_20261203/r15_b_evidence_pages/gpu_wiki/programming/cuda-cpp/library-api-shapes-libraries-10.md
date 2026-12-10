# 接口的参数、形状和实际转调（10）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-a658bec49edb4d"></a> 接口字段 `inputs/return_lse` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-c91897ad9fa9ba"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_q', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-5a4546084db92a"></a> 接口字段 `outputs/lse` 采用的 dtype、形状或元素类型为 float32 | ['total_q', 'num_qo_heads']。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-f4a568ef358e8b"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [layernorm_h768.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/layernorm_h768.json#L1)

<a id="source-b031da970a312f"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [layernorm_h768.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/layernorm_h768.json#L1)

<a id="source-0d75d451df7b7a"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [layernorm_h768.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/layernorm_h768.json#L1)

<a id="source-1e21aa1c2c789d"></a> 接口字段 `inputs/weight` 采用的 dtype、形状或元素类型为 float32 | ['hidden_size']。这是此接口声明的返回或输入表示。 [layernorm_h768.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/layernorm_h768.json#L1)

<a id="source-a78583476905b5"></a> 接口字段 `inputs/bias` 采用的 dtype、形状或元素类型为 float32 | ['hidden_size']。这是此接口声明的返回或输入表示。 [layernorm_h768.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/layernorm_h768.json#L1)

<a id="source-a7e007fe0c24c3"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [layernorm_h768.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/layernorm_h768.json#L1)

<a id="source-445b4259d1846c"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-1aebbd230cd53d"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-2e9e2968696c76"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-b0f3510cf273db"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-f2653b3fd69582"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-40deb944224623"></a> 接口字段 `axes/batch_size_plus_1` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-f9cdfa57d1c0fd"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-d711e05b75a4dd"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-fb1b05927720ca"></a> 接口字段 `inputs/indptr` 采用的 dtype、形状或元素类型为 int32 | ['batch_size_plus_1']。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-a96f25c7ed50a8"></a> 接口字段 `inputs/offsets` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-b0e266de2adb38"></a> 接口字段 `inputs/rotary_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-40c103563aad12"></a> 接口字段 `inputs/interleave` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-2c0b14c94d97f5"></a> 接口字段 `inputs/rope_theta` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-1c0c28b16ca7f2"></a> 接口字段 `inputs/low_freq_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-3b3fa486a6365b"></a> 接口字段 `inputs/high_freq_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-941cfd944c17de"></a> 接口字段 `inputs/old_context_len` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-88e29df3b1a7fd"></a> 接口字段 `outputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-e0c748dafb6cef"></a> 接口字段 `outputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_h32_kv8_d128.json#L1)

<a id="source-1ca8c4c0de92db"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-a6661ae5d2bf7f"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-7acbc25e9f67a6"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-898e13861da85f"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-788b58c0da6107"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-e8b275d36135b7"></a> 接口字段 `axes/batch_size_plus_1` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-1a23804c960627"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-31cea16707e0dd"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-51b92cc3eef46b"></a> 接口字段 `inputs/indptr` 采用的 dtype、形状或元素类型为 int32 | ['batch_size_plus_1']。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-ee6fc164de76a2"></a> 接口字段 `inputs/offsets` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-84b13b4721c4cf"></a> 接口字段 `inputs/rotary_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-e1862028cee01b"></a> 接口字段 `inputs/interleave` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-096b64147fc1e8"></a> 接口字段 `inputs/rope_theta` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-ce68a297dd1e3e"></a> 接口字段 `inputs/low_freq_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-fc1a1a82e52462"></a> 接口字段 `inputs/high_freq_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-46a89a5c9624ee"></a> 接口字段 `inputs/old_context_len` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-338c2c6e40d9c9"></a> 接口字段 `outputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-1cf974fe53d1a9"></a> 接口字段 `outputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_inplace_h32_kv8_d128.json#L1)

<a id="source-9610de554d00d8"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-f0330189224794"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-c808ff7f60969e"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-81c2bd554977fb"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-f881bf4c9a03b1"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-6ce4198d0f5e49"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-d1eae41bae0e3f"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-20176f4e299c0d"></a> 接口字段 `inputs/rotary_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-e636018c70ef74"></a> 接口字段 `inputs/interleave` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-86b1f8453d87c0"></a> 接口字段 `inputs/rope_theta` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-a2a06ac7d31877"></a> 接口字段 `inputs/low_freq_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-93f07b1fb0a86d"></a> 接口字段 `inputs/high_freq_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-e0f30a29ddd3d3"></a> 接口字段 `inputs/old_context_len` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-aa6cbe3abf5706"></a> 接口字段 `outputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-3985e1fd69a46d"></a> 接口字段 `outputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-2b238e904f052a"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-8cb175afb38fdc"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-90c333e5f87116"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-69151c6e80f895"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-b196d0c8c67710"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-f0d89c7bd971ba"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-9a85ec0d6012e4"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-32795593b6ad3a"></a> 接口字段 `inputs/rotary_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-70b1a899409e7c"></a> 接口字段 `inputs/interleave` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-dae0e49c6a9f02"></a> 接口字段 `inputs/rope_theta` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-6eac059144791a"></a> 接口字段 `inputs/low_freq_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-8a8756c8d6da68"></a> 接口字段 `inputs/high_freq_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-319c3ee1778029"></a> 接口字段 `inputs/old_context_len` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-3a76231f3a63d6"></a> 接口字段 `outputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-878f07e16b2c52"></a> 接口字段 `outputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [llama31_rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/llama31_rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-4e0a6622fb7696"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-04c080c5b5cf9d"></a> 接口字段 `axes/num_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-1b56c2342daf97"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-c4bdcdd7320637"></a> 接口字段 `inputs/v_a` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-fcc7667cb4119a"></a> 接口字段 `inputs/s_a` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_heads']。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-eb162b2072b826"></a> 接口字段 `inputs/v_b` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-243c441175e3dc"></a> 接口字段 `inputs/s_b` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_heads']。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-e8c8af50de27ed"></a> 接口字段 `outputs/v_merged` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-73d2c72295bbca"></a> 接口字段 `outputs/s_merged` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_heads']。这是此接口声明的返回或输入表示。 [merge_state_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_h32_d128.json#L1)

<a id="source-efb9e9f34189a6"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [merge_state_in_place_h32_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/merge_state_in_place_h32_d128.json#L1)

[返回接口的参数、形状和实际转调（10）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
