# 接口的参数、形状和实际转调（14）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-c0b9832050a66b"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-14f6e55d14971a"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-f48a96ba42a780"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-a703067c4aa577"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-a881dfcc0e9d7f"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-c4a0d41dbb7cb0"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-057cfd35a6e9ee"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b714e27cae532c"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-f5f310a454461b"></a> 接口字段 `axes/num_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-34fad0ac1c65d0"></a> 接口字段 `axes/num_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-eefe165344ca90"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-632a3d9c8adc70"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-d86c64fb9485eb"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-9d96e9786be2ce"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4c5a1329857f2a"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-78ae9c6bf6fdef"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-233560e556c7ab"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ecd93152a60398"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0ff449f3631f39"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-a88fa3cbbd42c1"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-e1b49b8bb72b5f"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1f8f227aae431d"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-5ef7819ca12b8a"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-39d0a4159d2a13"></a> 接口字段 `axes/num_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-d828f0d7ff66d7"></a> 接口字段 `axes/num_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-cc43f9b9be189e"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-a1bc386bbbd15c"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4b420f4e84db8e"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ac0ffa3e810379"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-386d4b9ff1d4e9"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7b59dcb4de21a2"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-f470afc576e80b"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7eaec251e895cc"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-8a6db11253a181"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0fccd9f9e75b69"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-2708be5b6c0cc0"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-e1e0a88561804f"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-3fff0ddec8a673"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-377e373f5db5d4"></a> 接口字段 `axes/num_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-868f67ba6978b8"></a> 接口字段 `axes/num_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-9dec197c81a2bb"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-34aa33a42e58ae"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4eee53ecce048c"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1e0edb479364c6"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-066e7dd8b318fd"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ae887c46792701"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-dd2b37fccd94b1"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1a03de425fab5b"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp4_quantize_k4096.json#L1)

<a id="source-81650d1961f852"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mxfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp4_quantize_k4096.json#L1)

<a id="source-12b8ed55e73bb1"></a> 接口字段 `axes/K_packed` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp4_quantize_k4096.json#L1)

<a id="source-b89c57c033d37e"></a> 接口字段 `axes/one` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp4_quantize_k4096.json#L1)

<a id="source-f45c3ca836cb6b"></a> 接口字段 `inputs/a` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [mxfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp4_quantize_k4096.json#L1)

<a id="source-b15d0e8210f5ab"></a> 接口字段 `outputs/quantized` 采用的 dtype、形状或元素类型为 uint8 | ['M', 'K_packed']。这是此接口声明的返回或输入表示。 [mxfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp4_quantize_k4096.json#L1)

<a id="source-2d50a601f16d6d"></a> 接口字段 `axes/B` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-f33ccd8749c3ac"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-dda497b673856a"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-27e9f38c097519"></a> 接口字段 `axes/padded_K` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-2beba0529a97b4"></a> 接口字段 `axes/rm` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-b216f15e8d1db5"></a> 接口字段 `axes/rk` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-af9400c4c6a59b"></a> 接口字段 `axes/m32` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-36917e82d8025e"></a> 接口字段 `axes/m4` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-f6c79e1c144531"></a> 接口字段 `axes/k4` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-5c10d4f71aaaf8"></a> 接口字段 `inputs/a` 采用的 dtype、形状或元素类型为 bfloat16 | ['B', 'M', 'K']。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-a9efd5a6c29c8d"></a> 接口字段 `inputs/mask` 采用的 dtype、形状或元素类型为 int32 | ['B']。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-deab40d77dbfe3"></a> 接口字段 `outputs/x_q` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['M', 'padded_K', 'B']。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-37c22f0cf59738"></a> 接口字段 `outputs/sf` 采用的 dtype、形状或元素类型为 uint8 | ['m32', 'm4', 'rm', 'k4', 'rk', 'B']。这是此接口声明的返回或输入表示。 [mxfp8_grouped_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_grouped_quantize_k4096.json#L1)

<a id="source-8e827bc3619909"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_quantize_k4096.json#L1)

<a id="source-eb074307ce94f3"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mxfp8_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_quantize_k4096.json#L1)

<a id="source-4282164d6135c9"></a> 接口字段 `inputs/input` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [mxfp8_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_quantize_k4096.json#L1)

<a id="source-848a767fed4a02"></a> 接口字段 `outputs/quantized` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['M', 'K']。这是此接口声明的返回或输入表示。 [mxfp8_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_quantize_k4096.json#L1)

<a id="source-f45f59d5400a1e"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-741b7166d759db"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-4ccda32ab63bff"></a> 接口字段 `axes/K_packed` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-c7bdceb7c3e23f"></a> 接口字段 `axes/one` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-714fe635a2eae7"></a> 接口字段 `inputs/a` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-5e3ccda41e839a"></a> 接口字段 `inputs/a_global_sf` 采用的 dtype、形状或元素类型为 float32 | ['one']。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-7f4db54d36ba67"></a> 接口字段 `inputs/sf_vec_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-1ff3b346b3b257"></a> 接口字段 `outputs/quantized` 采用的 dtype、形状或元素类型为 uint8 | ['M', 'K_packed']。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-6dafe9eb5b2a9a"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rmsnorm_h4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h4096.json#L1)

<a id="source-0185aaaff0045f"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rmsnorm_h4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h4096.json#L1)

<a id="source-6142d9a0dceb73"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_h4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h4096.json#L1)

<a id="source-4bd6047b67c678"></a> 接口字段 `inputs/weight` 采用的 dtype、形状或元素类型为 bfloat16 | ['hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_h4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h4096.json#L1)

<a id="source-bd5c0fb59fb61e"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'hidden_size']。这是此接口声明的返回或输入表示。 [rmsnorm_h4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h4096.json#L1)

<a id="source-b98968d9b78b7b"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [rmsnorm_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h7168.json#L1)

<a id="source-57680182837890"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [rmsnorm_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_h7168.json#L1)

[返回接口的参数、形状和实际转调（14）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
