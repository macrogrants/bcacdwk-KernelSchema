# 接口的参数、形状和实际转调（15）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-a9c81c66c86dbd"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h7168.json#L1)

<a id="source-2e2277fbd83435"></a> 接口字段 `inputs/weight` 采用的 dtype、形状或元素类型为 bfloat16 | ['hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h7168.json#L1)

<a id="source-e791540956fcad"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h7168.json#L1)

<a id="source-8e7f194c82fc6e"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_quant_h7168.json#L1)

<a id="source-207e5d701b83be"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_quant_h7168.json#L1)

<a id="source-c0a690f2567097"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_quant_h7168.json#L1)

<a id="source-cc33d6e6566ea8"></a> 接口字段 `inputs/weight` 采用的 dtype、形状或元素类型为 bfloat16 | ['hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_quant_h7168.json#L1)

<a id="source-75a30da2181ae8"></a> 接口字段 `outputs/out` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_quant_h7168.json#L1)

<a id="source-e23ff231fdf797"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-0244fb9775b52b"></a> 接口字段 `axes/num_q_heads_x_head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-eadee3d80b30a8"></a> 接口字段 `axes/num_k_heads_x_head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-48f824d1cfb828"></a> 接口字段 `axes/head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-add6534a5d0046"></a> 接口字段 `axes/max_seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-c9d176f266621d"></a> 接口字段 `axes/rotary_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-eaf496872c28b5"></a> 接口字段 `inputs/positions` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-be03d65f762275"></a> 接口字段 `inputs/query` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads_x_head_size']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-b587fab76223e5"></a> 接口字段 `inputs/key` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads_x_head_size']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-2d416c30afa390"></a> 接口字段 `inputs/head_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-15a8d03486f837"></a> 接口字段 `inputs/cos_sin_cache` 采用的 dtype、形状或元素类型为 float32 | ['max_seq_len', 'rotary_dim']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-231e296e9884b7"></a> 接口字段 `inputs/is_neox` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-25aac0c162424a"></a> 接口字段 `outputs/query_out` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads_x_head_size']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-36ccad50526706"></a> 接口字段 `outputs/key_out` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads_x_head_size']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_d128.json#L1)

<a id="source-fc86e2953029c2"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-91af7f2c6a92bd"></a> 接口字段 `axes/num_q_heads_x_head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-d8ef6018b50f9d"></a> 接口字段 `axes/num_k_heads_x_head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-de82d0fdf66514"></a> 接口字段 `axes/head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-9c374237e8133a"></a> 接口字段 `axes/max_seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-8009fc3deaa39c"></a> 接口字段 `axes/rotary_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-9c9f21be7b4c82"></a> 接口字段 `inputs/positions` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-1f1e697b531591"></a> 接口字段 `inputs/query` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads_x_head_size']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-1de9f69fb591a5"></a> 接口字段 `inputs/key` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads_x_head_size']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-359d0c6b4a21b7"></a> 接口字段 `inputs/head_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-92b7a27e2f734e"></a> 接口字段 `inputs/cos_sin_cache` 采用的 dtype、形状或元素类型为 float32 | ['max_seq_len', 'rotary_dim']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-b2c2819d233a01"></a> 接口字段 `inputs/is_neox` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-91aeb9cdd3b64b"></a> 接口字段 `outputs/query` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads_x_head_size']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-5cba5005430e46"></a> 接口字段 `outputs/key` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads_x_head_size']。这是此接口声明的返回或输入表示。 [rope_cos_sin_cache_inplace_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_cos_sin_cache_inplace_d128.json#L1)

<a id="source-0925db98df1187"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-d0ea77a9804e4e"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-6e0eb286b6798f"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-b39367c22a605b"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-aedcba72c9c0d5"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-34253520124e26"></a> 接口字段 `axes/batch_size_plus_1` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-92c243abb1aab8"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-f9c32429271261"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-9a58c2b9681e09"></a> 接口字段 `inputs/indptr` 采用的 dtype、形状或元素类型为 int32 | ['batch_size_plus_1']。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-8440eb6fb81ee6"></a> 接口字段 `inputs/offsets` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-4c3f58379cdb5d"></a> 接口字段 `inputs/rotary_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-5b90cf4de3fadb"></a> 接口字段 `inputs/interleave` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-35df7f57f9f24b"></a> 接口字段 `inputs/rope_theta` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-89318711ddd305"></a> 接口字段 `outputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-4bb598dcadda3c"></a> 接口字段 `outputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-8f4a90bd25a2c8"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-138adb1c161400"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-d79a7ed505688a"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-0d9a40c27756a4"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-3eb57f2adbf2c7"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-4a557f51ad997b"></a> 接口字段 `axes/batch_size_plus_1` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-89a52b523608b5"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-51f67f0a25a315"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-5b40c4d1dc5bc4"></a> 接口字段 `inputs/indptr` 采用的 dtype、形状或元素类型为 int32 | ['batch_size_plus_1']。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-82ea2492b32fc3"></a> 接口字段 `inputs/offsets` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-7cbeca573b4fa9"></a> 接口字段 `inputs/rotary_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-e9b615bb1deef2"></a> 接口字段 `inputs/interleave` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-6b66b9a4fcd676"></a> 接口字段 `inputs/rope_theta` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-e4a1a56c15ce23"></a> 接口字段 `outputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-d73ff09c7e0557"></a> 接口字段 `outputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-7d42dcbc622ef0"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-df03d243b2c360"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-4995da3f037e74"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-749c5fc482b62f"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-8dc386e6519923"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-b8f91c00d9e531"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-f2bc40b4f06425"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-7f9d3888cc87bb"></a> 接口字段 `inputs/rotary_dim` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-0a124797c55101"></a> 接口字段 `inputs/interleave` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-f6699a8800ba46"></a> 接口字段 `inputs/rope_theta` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-45eba899f6bf25"></a> 接口字段 `outputs/q_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-398ec78ffd5593"></a> 接口字段 `outputs/k_rope` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-887d66f6338285"></a> 接口字段 `axes/nnz` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-a4698c7f0c66f7"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-c2c538f8f73e8a"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-a3ce075242a08c"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-467cc2c95db03e"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_q_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-2f460c2e65578f"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['nnz', 'num_k_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-046b366a0c4293"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int32 | ['nnz']。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

[返回接口的参数、形状和实际转调（15）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
