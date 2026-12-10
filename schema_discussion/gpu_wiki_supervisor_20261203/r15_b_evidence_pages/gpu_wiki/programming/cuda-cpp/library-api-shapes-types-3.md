# 接口的参数、形状和实际转调（3）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-225378e69a70bb"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'num_fp4_hidden_bloc。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-487b930a823ff2"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'num_fp4_intermediate_b。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-bdaed0f55ab557"></a> 接口字段 `inputs/output1_scale_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-0b06d9ef264e3d"></a> 接口字段 `inputs/output1_scale_gate_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-8d4a29071b309c"></a> 接口字段 `inputs/output2_scale_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-668fd60b648580"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'num_fp4_hidden_blocks']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-46ae92a2c4c161"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'num_fp4_hidden_bloc。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b0d1187021b4a6"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'num_fp4_intermediate_b。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-01c61ae09ba507"></a> 接口字段 `inputs/output1_scale_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0f2bbd836e1462"></a> 接口字段 `inputs/output1_scale_gate_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-7349876aab05a3"></a> 接口字段 `inputs/output2_scale_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-949b8f9a879841"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'num_fp4_hidden_blocks']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0dc9b261c1bf31"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'num_fp4_hidden_bloc。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-45a5c7eeef2d9f"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'num_fp4_intermediate_b。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-11782b3a808f02"></a> 接口字段 `inputs/output1_scale_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-cb5f229d5088f2"></a> 接口字段 `inputs/output1_scale_gate_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-b521167ad20745"></a> 接口字段 `inputs/output2_scale_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-088dfa735dc054"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['seq_len', 'num_fp4_hidden_blocks']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-c59d59e602b8cf"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'gemm1_out_size', 'num_fp4_hidden_bloc。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-0735a59edaf392"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['num_local_experts', 'hidden_size', 'num_fp4_intermediate_b。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-e773417d4df615"></a> 接口字段 `inputs/output1_scale_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-20971233449c3d"></a> 接口字段 `inputs/output1_scale_gate_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-36bb4bcb4c2204"></a> 接口字段 `inputs/output2_scale_scalar` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts']。这是此接口声明的返回或输入表示。 [moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp4_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-f4d539e6635114"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_hidden_blocks', 'seq_len']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-bd27df64769bd6"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_gemm1_out_blocks', 'num_hidden_bl。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-89d626e299d7c5"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_hidden_blocks', 'num_intermediate。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_default_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-e5bf590f091bc6"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_hidden_blocks', 'seq_len']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-fc9f1f8ed1ae20"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_gemm1_out_blocks', 'num_hidden_bl。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-6797582806adcc"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_hidden_blocks', 'num_intermediate。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_ds_routing_topk8_ng8_kg4_e32_h7168_i2048.json#L1)

<a id="source-e9f4924afeae29"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_hidden_blocks', 'seq_len']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-12534eb7fbef4b"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_gemm1_out_blocks', 'num_hidden_bl。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-fddd1b641bf889"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_hidden_blocks', 'num_intermediate。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_llama4_routing_topk1_e32_h7168_i2048.json#L1)

<a id="source-32d95e07b57694"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_hidden_blocks', 'seq_len']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-bfa3d14668b25e"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_gemm1_out_blocks', 'num_hidden_bl。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-9a8c30e467064b"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_hidden_blocks', 'num_intermediate。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_naive_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-804c2b5bad7b20"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_hidden_blocks', 'seq_len']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-bca33a6d490d8e"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_gemm1_out_blocks', 'num_hidden_bl。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-c2561c5fd87617"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_hidden_blocks', 'num_intermediate。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_renormalize_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-8bfa29ad7381d7"></a> 接口字段 `inputs/hidden_states_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_hidden_blocks', 'seq_len']。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-197112162781ff"></a> 接口字段 `inputs/gemm1_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_gemm1_out_blocks', 'num_hidden_bl。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-47f80e92a8fa86"></a> 接口字段 `inputs/gemm2_weights_scale` 采用的 dtype、形状或元素类型为 float32 | ['num_local_experts', 'num_hidden_blocks', 'num_intermediate。这是此接口声明的返回或输入表示。 [moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/moe_fp8_block_scale_topk_routing_topk8_e32_h7168_i2048.json#L1)

<a id="source-57c1eb831e4378"></a> 接口字段 `axes/num_scale_elems` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp4_quantize_k4096.json#L1)

<a id="source-cd5babd31eaa98"></a> 接口字段 `outputs/scales` 采用的 dtype、形状或元素类型为 uint8 | ['num_scale_elems']。这是此接口声明的返回或输入表示。 [mxfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp4_quantize_k4096.json#L1)

<a id="source-00d7bd753df310"></a> 接口字段 `axes/num_scale_elems` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [mxfp8_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_quantize_k4096.json#L1)

<a id="source-0bb287e9123e51"></a> 接口字段 `outputs/scales` 采用的 dtype、形状或元素类型为 uint8 | ['num_scale_elems']。这是此接口声明的返回或输入表示。 [mxfp8_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/mxfp8_quantize_k4096.json#L1)

<a id="source-da85d3e1ccf06e"></a> 接口字段 `axes/num_scale_elems` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-89565d4464ef1b"></a> 接口字段 `outputs/scales` 采用的 dtype、形状或元素类型为 uint8 | ['num_scale_elems']。这是此接口声明的返回或输入表示。 [nvfp4_quantize_k4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/nvfp4_quantize_k4096.json#L1)

<a id="source-c611e37c871d5a"></a> 接口字段 `inputs/scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rmsnorm_quant_h7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rmsnorm_quant_h7168.json#L1)

<a id="source-d42507ec82fb87"></a> 接口字段 `inputs/rope_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_h32_kv8_d128.json#L1)

<a id="source-6b723e716088af"></a> 接口字段 `inputs/rope_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_inplace_h32_kv8_d128.json#L1)

<a id="source-eeec8abae41e83"></a> 接口字段 `inputs/rope_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_pos_ids_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_h32_kv8_d128.json#L1)

<a id="source-808f1a12ee88d8"></a> 接口字段 `inputs/rope_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_pos_ids_inplace_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_pos_ids_inplace_h32_kv8_d128.json#L1)

<a id="source-b2962b3de9a010"></a> 接口字段 `inputs/quant_scale_q` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-927c87cf4fd7c7"></a> 接口字段 `inputs/quant_scale_kv` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_append_paged_kv_cache_h8_kv2_rope64_ps16.json#L1)

<a id="source-2a56e2cf5c82c7"></a> 接口字段 `inputs/quant_scale_q` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-3a59b50a2b598b"></a> 接口字段 `inputs/quant_scale_kv` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h128_kv64_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h128_kv64_rope64.json#L1)

<a id="source-5c333a8ff0527f"></a> 接口字段 `inputs/quant_scale_q` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-cc38ab03d0c38b"></a> 接口字段 `inputs/quant_scale_kv` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [rope_quantize_fp8_h8_kv2_rope64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/rope_quantize_fp8_h8_kv2_rope64.json#L1)

<a id="source-e915603d8d772e"></a> 接口字段 `inputs/bmm1_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-6859e873f265f6"></a> 接口字段 `inputs/bmm2_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-1fde5043131321"></a> 接口字段 `inputs/skip_softmax_threshold_scale_factor` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/trtllm_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-4ba9d2d8c0608f"></a> 接口字段 `inputs/bmm1_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-f61bc136b81890"></a> 接口字段 `inputs/bmm2_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_h8_kv16_d128_ps2.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_h8_kv16_d128_ps2.json#L1)

<a id="source-f69acf1958b5b7"></a> 接口字段 `inputs/bmm1_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-ffd4bad8148beb"></a> 接口字段 `inputs/bmm2_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/xqa_batch_decode_mla_h128_d_qk576_ckv512_kpe64_nope512_ps64.json#L1)

<a id="source-dad0312e38695e"></a> 接口字段 `inputs/sm_scale` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [gqa_paged_decode_h32_kv8_d128_ps16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out_cudagraph/gqa_paged_decode_h32_kv8_d128_ps16.json#L1)

[返回接口的参数、形状和实际转调（3）专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
