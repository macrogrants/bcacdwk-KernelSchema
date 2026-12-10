# 接口的参数、形状和实际转调（13）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-1c7d00cbbf2c4c"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-51b9657365e4c2"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0388c518f0c1d9"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 uint8 | ['seq_len', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-38bc7a6bafa5d3"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-9c000270ed0ca8"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b13d150bef655e"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-eba5603fb1889e"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-8652b2993063f4"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-6932f55fd3b130"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-9b47fdd0afb261"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-279c77cac3551e"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-230279eb004ac1"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-df6d5021a93311"></a> 接口字段 `axes/num_packed_hidden` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-d010229c39fc32"></a> 接口字段 `axes/num_fp4_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7a22666530ab00"></a> 接口字段 `axes/num_packed_intermediate` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-cdbe0f0c155ee7"></a> 接口字段 `axes/num_fp4_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-cc2d655e86eef4"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4a13ccb23370e0"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ecbeb735a99a43"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 uint8 | ['seq_len', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-477091e719fce2"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-07c230edd44798"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1ac7b9b035d217"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-62a7cb24634095"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-9180b1805c12b1"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ccfd44dfe36d40"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-209ea773efba9c"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1f36a959ab795f"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-551908f52aee31"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ce70e155bcfc8a"></a> 接口字段 `axes/num_packed_hidden` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-53cbb4c46f308c"></a> 接口字段 `axes/num_fp4_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-c923e66871a46f"></a> 接口字段 `axes/num_packed_intermediate` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-bb17c4d1b7d7b6"></a> 接口字段 `axes/num_fp4_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-697e2abf8c2bbb"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-3594bb1fa33c1b"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-e1098f747fd707"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 uint8 | ['seq_len', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7fb5455c95c284"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-edeb80397007c0"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0006c28922984e"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-538319318068aa"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-366d7e6bc2483b"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4adc16998b39fd"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-f34972661f5889"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-35be3382563937"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b906bd7ef0d7e2"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-079d30b94dc209"></a> 接口字段 `axes/num_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-c8fdbec5b25a45"></a> 接口字段 `axes/num_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ac08de7648ac03"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b5a43a91918833"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-31efe8826d5cdd"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-9e6136e750b72f"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-fb56c3e04b0f5a"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-3580dafba47d14"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-3950a0c815c55b"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-8eda29c5fa572d"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-4b6f2ce11e194d"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-e6f85130cf4fd3"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-e7aa4f1d1b259d"></a> 接口字段 `axes/n_group` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-c0866ac1ba2233"></a> 接口字段 `axes/topk_group` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-c3a0335da97212"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-a890593e540dd0"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-40ff7d54c86f41"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-c08fe7c62c1f74"></a> 接口字段 `axes/num_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-411d727490be38"></a> 接口字段 `axes/num_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-067223fe0bcd81"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-9a956a886f3f76"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-69f26fee17240f"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-e93dc94c645625"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-8612ff01505775"></a> 接口字段 `inputs/n_group` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-841a7493cd5891"></a> 接口字段 `inputs/topk_group` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-71f80d027e5d3d"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-789c058cfc81f9"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-b9855f0198659f"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-c395c028369de6"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-fcafa60f7313c6"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-8d6967954b3de0"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-c80ab5b76375d1"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-35b53cb6797ce4"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-ed096a60673736"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-67d5a4f5b6df96"></a> 接口字段 `axes/num_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-9f5c81d82c62bf"></a> 接口字段 `axes/num_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-f2ae1ad1b0abdb"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 float32 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-c731d984521ae9"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-fffbafc2ad4b2d"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-9517e0df4c1f91"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-16aa2f1b2f48b9"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

[返回接口的参数、形状和实际转调（13）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
