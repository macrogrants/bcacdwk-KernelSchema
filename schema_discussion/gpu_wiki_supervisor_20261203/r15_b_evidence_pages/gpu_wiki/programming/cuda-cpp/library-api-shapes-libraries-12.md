# 接口的参数、形状和实际转调（12）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-454ca51d097387"></a> 接口字段 `inputs/cos_sin_cache` 采用的 dtype、形状或元素类型为 float32 | ['max_seq_len', 'rotary_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-97aefef6a5b316"></a> 接口字段 `inputs/pos_ids` 采用的 dtype、形状或元素类型为 int64 | ['nnz']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-ef590d57a0d042"></a> 接口字段 `inputs/is_neox` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-8109fc0d94f55c"></a> 接口字段 `outputs/q_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-4e3d3c23059e7b"></a> 接口字段 `outputs/k_rope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-6279066303297f"></a> 接口字段 `outputs/q_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'num_q_heads', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-d2c9fbdc8e3bdf"></a> 接口字段 `outputs/k_nope_out` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['nnz', 'no_rope_dim']。这是此接口声明的返回或输入表示。 [mla_rope_quantize_fp8_h128_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mla_rope_quantize_fp8_h128_rope64.json#L1)

<a id="source-4b4ce140605d0f"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-709ad3e5ab2935"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-504cd11a68c6ea"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-05a84c9a68816a"></a> 接口字段 `axes/block_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-1c82ed6b51aea4"></a> 接口字段 `inputs/A` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-d4c597a2dcd082"></a> 接口字段 `inputs/B` 采用的 dtype、形状或元素类型为 uint8 | ['N', 'K_div_2']。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-6877ff612caecf"></a> 接口字段 `inputs/alpha` 采用的 dtype、形状或元素类型为 float32 | ['1']。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-5c511baaa2eb08"></a> 接口字段 `inputs/block_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-3cada6f95ef995"></a> 接口字段 `outputs/C` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'N']。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cudnn_N2048_K7168_block_size16.json#L1)

<a id="source-623ae55b64c697"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-3a5c28ebfe2f67"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-d6e4b672af415a"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-5c6c939dcd432d"></a> 接口字段 `axes/block_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-bc1c7eb7b75465"></a> 接口字段 `inputs/A` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-4c8b496e4d62c5"></a> 接口字段 `inputs/B` 采用的 dtype、形状或元素类型为 int32 | ['K_div_16', 'N_mul_2']。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-ec53b2a4b21656"></a> 接口字段 `inputs/alpha` 采用的 dtype、形状或元素类型为 float32 | ['1']。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-734dbca9426c89"></a> 接口字段 `inputs/block_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-b8e184683daf18"></a> 接口字段 `outputs/C` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'N']。这是此接口声明的返回或输入表示。 [mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mm_bf16_fp4_cute_dsl_N2048_K7168_block_size16.json#L1)

<a id="source-5d14e190484bc5"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-72e14a5a8294cc"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-51f315be4a45f8"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-cfabe628ada707"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1a3c72e42e1c3a"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-2598eb3e3349de"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ffe99f48f65cfb"></a> 接口字段 `axes/num_packed_hidden` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-39027310b65703"></a> 接口字段 `axes/num_fp4_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-44155eae3990a2"></a> 接口字段 `axes/num_packed_intermediate` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-50f366b3d7b12a"></a> 接口字段 `axes/num_fp4_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4b36ad9252ecb6"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-985a60eef5c2e2"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-ca8c30bc93d652"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 uint8 | ['seq_len', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-72f958c669748d"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-f68d2bc88066ea"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0f709c2916e558"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-76f05b21b54076"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-6eaf9e0acaeeb7"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-e648c7be166347"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-cac4c7590cb023"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-ca00d48cb58f65"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-a07472944d8f6a"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-0ac60328be2c61"></a> 接口字段 `axes/num_packed_hidden` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-a0ddea423de2b9"></a> 接口字段 `axes/num_fp4_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-c3c043dfbc6746"></a> 接口字段 `axes/num_packed_intermediate` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-1c2f62e6bfc380"></a> 接口字段 `axes/num_fp4_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-c85b93db29139f"></a> 接口字段 `axes/n_group` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-fb138c36b097dc"></a> 接口字段 `axes/topk_group` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-4910ef3b1b6fc9"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-a33bc63d010c1d"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-07ec83cccfcbe3"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 uint8 | ['seq_len', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-e07e480f58b6be"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-6b8e9685fd1f21"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-2ecdf095fd4c81"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_ds_routing_topk8_e32_h7168_i2048_ng8_kg4.json#L1)

<a id="source-ba0261cc4f3573"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-6019234d8860c2"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-eade57d9094974"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-1b29de946e18f9"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-0db677baac8f4c"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-357a15a1ac9219"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-6c984ffb0d60ef"></a> 接口字段 `axes/num_packed_hidden` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-cf81de9110aa81"></a> 接口字段 `axes/num_fp4_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-68ab6476637d46"></a> 接口字段 `axes/num_packed_intermediate` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-dd2ef4b9183459"></a> 接口字段 `axes/num_fp4_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-bb287cf572a786"></a> 接口字段 `inputs/routing_logits` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-3272ebe7925485"></a> 接口字段 `inputs/routing_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-da8e1535c4a0c9"></a> 接口字段 `inputs/hidden_states` 采用的 dtype、形状或元素类型为 uint8 | ['seq_len', 'num_packed_hidden']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-2f4c4e615d8760"></a> 接口字段 `inputs/local_expert_offset` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-d20d1903121171"></a> 接口字段 `inputs/routed_scaling_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-0327c5bb5b7d06"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['seq_len', 'hidden_size']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-047b1d7a6cbd6e"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-4aea3d7e1759f6"></a> 接口字段 `axes/num_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0340c52ef66daf"></a> 接口字段 `axes/top_k` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-8791ae1724308d"></a> 接口字段 `axes/num_local_experts` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-8d0f72cdaaa5db"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-1e7bdbfd22ffd6"></a> 接口字段 `axes/intermediate_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-63aad22f165498"></a> 接口字段 `axes/num_packed_hidden` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b2ffd932e38348"></a> 接口字段 `axes/num_fp4_hidden_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-a421d96d496cba"></a> 接口字段 `axes/num_packed_intermediate` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-eb9373a29ee9fc"></a> 接口字段 `axes/num_fp4_intermediate_blocks` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

[返回接口的参数、形状和实际转调（12）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
