# 接口的参数、形状和实际转调（2）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-d75bea5df7f7de"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-ab926e385d750d"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'gemm1_out_size', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-eef180757d0a9d"></a> 接口字段 `inputs/gemm1_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'gemm1_out_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-5621681c21fb74"></a> 接口字段 `inputs/gemm1_alpha` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-5c9cdadb97104d"></a> 接口字段 `inputs/gemm1_beta` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-7cb598c1738131"></a> 接口字段 `inputs/gemm1_clamp_limit` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-ddd866554c31bf"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'hidden_size', 'num_packed_intermediat。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-1b6ae346c0d9f7"></a> 接口字段 `inputs/gemm2_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-16da1b853d659a"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7f8f5298dc3473"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'gemm1_out_size', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-e1b40e8a5c1fec"></a> 接口字段 `inputs/gemm1_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'gemm1_out_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-2057a54b16ee79"></a> 接口字段 `inputs/gemm1_alpha` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-04038c964d7f76"></a> 接口字段 `inputs/gemm1_beta` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-82b8cc90136dd3"></a> 接口字段 `inputs/gemm1_clamp_limit` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-3b681b35edd725"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'hidden_size', 'num_packed_intermediat。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-edd2c9f7b64113"></a> 接口字段 `inputs/gemm2_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7331f678a9cd3d"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ad725688073016"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'gemm1_out_size', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4735d413f4f134"></a> 接口字段 `inputs/gemm1_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'gemm1_out_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-a213d20af7be3c"></a> 接口字段 `inputs/gemm1_alpha` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-3949c3adcf1f08"></a> 接口字段 `inputs/gemm1_beta` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-8049ade9ba80e5"></a> 接口字段 `inputs/gemm1_clamp_limit` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-52cc1cb21fea7c"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'hidden_size', 'num_packed_intermediat。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7b56bfa99aa56d"></a> 接口字段 `inputs/gemm2_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-571ea842ebad6f"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-592eb7a94330c6"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'gemm1_out_size', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-5fb335b5278bd5"></a> 接口字段 `inputs/gemm1_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'gemm1_out_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7c9b74d35192f5"></a> 接口字段 `inputs/gemm1_alpha` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-cf7d0f844b55a0"></a> 接口字段 `inputs/gemm1_beta` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b16f51c0564175"></a> 接口字段 `inputs/gemm1_clamp_limit` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1b51ea7d380589"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 uint8 | ['num_local_experts', 'hidden_size', 'num_packed_intermediat。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-6f1c917f78f416"></a> 接口字段 `inputs/gemm2_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_local_experts', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-03becbd87cf536"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-09a62780183bd5"></a> 接口字段 `axes/num_gemm1_out_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1e6f25476f4054"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-f200c4c2712260"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'intermediate_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-91475494caa10f"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-f89ccbd20b45bd"></a> 接口字段 `axes/num_gemm1_out_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-d62809cca383cb"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-54a4729a07c8d9"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'intermediate_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-6f46e935089b84"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-ed3db56e995540"></a> 接口字段 `axes/num_gemm1_out_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-872247573944b3"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-90e663da3d3424"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'intermediate_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-4253fcbd47b964"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-c34628683c0d7c"></a> 接口字段 `axes/num_gemm1_out_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-2d6947dafbf5fb"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-56f1afcee75d83"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'intermediate_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-bb4a2243a6b900"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-31d0542e8eebad"></a> 接口字段 `axes/num_gemm1_out_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b74ba25c62bfc8"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7f286a8ac8667f"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'intermediate_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-a18f34826a45b3"></a> 接口字段 `axes/gemm1_out_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-d810f4754c4e9d"></a> 接口字段 `axes/num_gemm1_out_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-f0e9b9563583df"></a> 接口字段 `inputs/gemm1_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1efe74008d3f19"></a> 接口字段 `inputs/gemm2_weights` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'intermediate_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

[返回接口的参数、形状和实际转调（2）专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
