# 接口的参数、形状和实际转调（9）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-6d9f167f1d8feb"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_fp8_nt_groupwise_n1536_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_nt_groupwise_n1536_k7168.json#L1)

<a id="source-ab0008834dbba1"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_fp8_nt_groupwise_n1536_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_nt_groupwise_n1536_k7168.json#L1)

<a id="source-66618195c4d7e8"></a> 接口字段 `axes/K_div_block` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemm_fp8_nt_groupwise_n1536_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_nt_groupwise_n1536_k7168.json#L1)

<a id="source-7dd8818a905cce"></a> 接口字段 `axes/N_div_block` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemm_fp8_nt_groupwise_n1536_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_nt_groupwise_n1536_k7168.json#L1)

<a id="source-ce8948c6bbcb7d"></a> 接口字段 `inputs/a` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['M', 'K']。这是此接口声明的返回或输入表示。 [gemm_fp8_nt_groupwise_n1536_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_nt_groupwise_n1536_k7168.json#L1)

<a id="source-2c66ebf91d118d"></a> 接口字段 `inputs/b` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['N', 'K']。这是此接口声明的返回或输入表示。 [gemm_fp8_nt_groupwise_n1536_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_nt_groupwise_n1536_k7168.json#L1)

<a id="source-355121510e073e"></a> 接口字段 `outputs/out` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'N']。这是此接口声明的返回或输入表示。 [gemm_fp8_nt_groupwise_n1536_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_nt_groupwise_n1536_k7168.json#L1)

<a id="source-4270c6880517cf"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemm_mxfp8_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_mxfp8_N4096_K4096.json#L1)

<a id="source-c3a5c495c7e0f1"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_mxfp8_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_mxfp8_N4096_K4096.json#L1)

<a id="source-58ca2496f570ce"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_mxfp8_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_mxfp8_N4096_K4096.json#L1)

<a id="source-30b70f070ac1f7"></a> 接口字段 `inputs/A` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['M', 'K']。这是此接口声明的返回或输入表示。 [gemm_mxfp8_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_mxfp8_N4096_K4096.json#L1)

<a id="source-d29d7a9b8323f1"></a> 接口字段 `inputs/B` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['K', 'N']。这是此接口声明的返回或输入表示。 [gemm_mxfp8_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_mxfp8_N4096_K4096.json#L1)

<a id="source-392f4ba15011ef"></a> 接口字段 `outputs/C` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'N']。这是此接口声明的返回或输入表示。 [gemm_mxfp8_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_mxfp8_N4096_K4096.json#L1)

<a id="source-945452efb73fb0"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemma_fused_add_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_fused_add_rmsnorm_h4608.json#L1)

<a id="source-db98e7a545c557"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemma_fused_add_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_fused_add_rmsnorm_h4608.json#L1)

<a id="source-c86d845fb6819b"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [gemma_fused_add_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_fused_add_rmsnorm_h4608.json#L1)

<a id="source-b960494f1aea1c"></a> 接口字段 `inputs/residual` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [gemma_fused_add_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_fused_add_rmsnorm_h4608.json#L1)

<a id="source-9bcb808e3479e4"></a> 接口字段 `inputs/weight` 采用的 dtype、形状或元素类型为 bfloat16 | ['hidden_size']。这是此接口声明的返回或输入表示。 [gemma_fused_add_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_fused_add_rmsnorm_h4608.json#L1)

<a id="source-47e2dc6ea68317"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [gemma_fused_add_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_fused_add_rmsnorm_h4608.json#L1)

<a id="source-aab01e499fbe10"></a> 接口字段 `outputs/residual` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [gemma_fused_add_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_fused_add_rmsnorm_h4608.json#L1)

<a id="source-08a84ad9ab043a"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemma_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_rmsnorm_h4608.json#L1)

<a id="source-2fda9122ac3de4"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemma_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_rmsnorm_h4608.json#L1)

<a id="source-269d9a37abf39c"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [gemma_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_rmsnorm_h4608.json#L1)

<a id="source-d4d310b442f48d"></a> 接口字段 `inputs/weight` 采用的 dtype、形状或元素类型为 bfloat16 | ['hidden_size']。这是此接口声明的返回或输入表示。 [gemma_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_rmsnorm_h4608.json#L1)

<a id="source-9eb3b0502dd634"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [gemma_rmsnorm_h4608.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemma_rmsnorm_h4608.json#L1)

<a id="source-f1fa565135939a"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-6cfb177731a97c"></a> 接口字段 `axes/num_qo_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-baa59fdd028eb0"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-5b9a98389a1aeb"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-5abc527824b74e"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-b98d094f5b2370"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-f32d13e88dd137"></a> 接口字段 `axes/len_indptr` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-43d7efc7ed3f7d"></a> 接口字段 `axes/num_kv_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-7b1f44dba0acdd"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-5796a68815ad8a"></a> 接口字段 `inputs/k_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-1a5b313232a492"></a> 接口字段 `inputs/v_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-1f33e66acc0f44"></a> 接口字段 `inputs/kv_indptr` 采用的 dtype、形状或元素类型为 unknown | ['len_indptr']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-464d2aa405db35"></a> 接口字段 `inputs/kv_indices` 采用的 dtype、形状或元素类型为 unknown | ['num_kv_indices']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-3b8f8c0281e93a"></a> 接口字段 `inputs/return_lse` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-a9bafa5634db6e"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-15e3018dfca443"></a> 接口字段 `outputs/lse` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'num_qo_heads']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

<a id="source-471902dd88640e"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-4a388258fcdfdc"></a> 接口字段 `axes/num_qo_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-f092b5278971c2"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-50ce8bd130cb65"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-b530d122ed832c"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-a5636f44626708"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-bba55e290e79c3"></a> 接口字段 `axes/len_indptr` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-5fa18b45554ebf"></a> 接口字段 `axes/num_kv_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-5af7f717aa8842"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-b31f9f62c53a32"></a> 接口字段 `inputs/k_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-19ed848870edc3"></a> 接口字段 `inputs/v_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-630d9513f1b776"></a> 接口字段 `inputs/kv_indptr` 采用的 dtype、形状或元素类型为 unknown | ['len_indptr']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-7dd779f16e46cd"></a> 接口字段 `inputs/kv_indices` 采用的 dtype、形状或元素类型为 unknown | ['num_kv_indices']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-293cc9bfe2e04a"></a> 接口字段 `inputs/return_lse` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-263693dc64eba3"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-9547765443823a"></a> 接口字段 `outputs/lse` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'num_qo_heads']。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_decode_h32_kv8_d128_ps64.json#L1)

<a id="source-5548a2776c5472"></a> 接口字段 `axes/num_qo_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-fecc53c37e5d5b"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-5e9503772ab2d2"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-309968d87cafa4"></a> 接口字段 `axes/page_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-b6fcca875f269b"></a> 接口字段 `axes/len_indptr` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-9eda2f2582efd1"></a> 接口字段 `axes/total_q` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-2b8121689dce74"></a> 接口字段 `axes/num_kv_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-bc84a4b876a118"></a> 接口字段 `axes/num_pages` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-d974ccffe53c11"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_q', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-3a0db2b0bb3add"></a> 接口字段 `inputs/k_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-d55d58839b013f"></a> 接口字段 `inputs/v_cache` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_pages', 'page_size', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-189de18761eaaf"></a> 接口字段 `inputs/qo_indptr` 采用的 dtype、形状或元素类型为 unknown | ['len_indptr']。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-9ed738db5bf838"></a> 接口字段 `inputs/kv_indptr` 采用的 dtype、形状或元素类型为 unknown | ['len_indptr']。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-3be1ed4f95d9d8"></a> 接口字段 `inputs/kv_indices` 采用的 dtype、形状或元素类型为 unknown | ['num_kv_indices']。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-e9900a3c31fa70"></a> 接口字段 `inputs/return_lse` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-1a9c51b8368bf0"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_q', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-b5a9bb90b64e90"></a> 接口字段 `outputs/lse` 采用的 dtype、形状或元素类型为 float32 | ['total_q', 'num_qo_heads']。这是此接口声明的返回或输入表示。 [gqa_paged_prefill_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_paged_prefill_h32_kv8_d128_ps16.json#L1)

<a id="source-d2d934665ae4c0"></a> 接口字段 `axes/num_qo_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-288191cfd7775b"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-82277e46e23584"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-1f0772d43c6424"></a> 接口字段 `axes/len_indptr` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-52477d61f47d0e"></a> 接口字段 `axes/total_q` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-4b375bd93be064"></a> 接口字段 `axes/total_kv` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-d86ae1fd43275c"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_q', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-61ada123c89930"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_kv', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-6d4be1fa2427e9"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_kv', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-2da6ebded87bc2"></a> 接口字段 `inputs/qo_indptr` 采用的 dtype、形状或元素类型为 unknown | ['len_indptr']。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

<a id="source-68f8dbd9b8b577"></a> 接口字段 `inputs/kv_indptr` 采用的 dtype、形状或元素类型为 unknown | ['len_indptr']。这是此接口声明的返回或输入表示。 [gqa_ragged_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gqa_ragged_h32_kv8_d128.json#L1)

[返回接口的参数、形状和实际转调（9）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
