# 接口的参数、形状和实际转调（17）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-a15d35ad87ca00"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [segment_gemm_run_k128_n64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/segment_gemm_run_k128_n64.json#L1)

<a id="source-64c4a2e9a0cedd"></a> 接口字段 `inputs/x` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_rows', 'K']。这是此接口声明的返回或输入表示。 [segment_gemm_run_k128_n64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/segment_gemm_run_k128_n64.json#L1)

<a id="source-7d064efb4e15bf"></a> 接口字段 `inputs/weights` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'K', 'N']。这是此接口声明的返回或输入表示。 [segment_gemm_run_k128_n64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/segment_gemm_run_k128_n64.json#L1)

<a id="source-308b7745114fca"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_rows', 'N']。这是此接口声明的返回或输入表示。 [segment_gemm_run_k128_n64.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/segment_gemm_run_k128_n64.json#L1)

<a id="source-deac6f08320a33"></a> 接口字段 `axes/num_tokens` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [silu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/silu_and_mul_h16384.json#L1)

<a id="source-527669b0c41193"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [silu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/silu_and_mul_h16384.json#L1)

<a id="source-5a980d2498a1e1"></a> 接口字段 `axes/hidden_div_2` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [silu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/silu_and_mul_h16384.json#L1)

<a id="source-4dec0b971674fe"></a> 接口字段 `inputs/input` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'hidden_size']。这是此接口声明的返回或输入表示。 [silu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/silu_and_mul_h16384.json#L1)

<a id="source-47ad1730d9f882"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'hidden_div_2']。这是此接口声明的返回或输入表示。 [silu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/silu_and_mul_h16384.json#L1)

<a id="source-385472026a06cb"></a> 接口字段 `axes/num_qo_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [single_decode_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_decode_h32_kv8_d128.json#L1)

<a id="source-0471b4be8d2e46"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [single_decode_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_decode_h32_kv8_d128.json#L1)

<a id="source-8aee65b0c428cb"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [single_decode_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_decode_h32_kv8_d128.json#L1)

<a id="source-29791e4e049693"></a> 接口字段 `axes/kv_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [single_decode_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_decode_h32_kv8_d128.json#L1)

<a id="source-12e8a4f6f88542"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [single_decode_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_decode_h32_kv8_d128.json#L1)

<a id="source-8a599f27a7923f"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['kv_len', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [single_decode_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_decode_h32_kv8_d128.json#L1)

<a id="source-8d3351e933072f"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['kv_len', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [single_decode_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_decode_h32_kv8_d128.json#L1)

<a id="source-f76d6494f4b29e"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [single_decode_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_decode_h32_kv8_d128.json#L1)

<a id="source-3794dc52b3062e"></a> 接口字段 `axes/num_qo_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-c830279802ddd0"></a> 接口字段 `axes/num_kv_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-d22c2c8e4ee7de"></a> 接口字段 `axes/head_dim` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-d4f90ba076a1c2"></a> 接口字段 `axes/qo_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-5ae2db30321ba0"></a> 接口字段 `axes/kv_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-c9dae265d589c0"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['qo_len', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-2d821ef734d963"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['kv_len', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-299b78373f9358"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['kv_len', 'num_kv_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-cc36884bb6a481"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['qo_len', 'num_qo_heads', 'head_dim']。这是此接口声明的返回或输入表示。 [single_prefill_h32_kv8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/single_prefill_h32_kv8_d128.json#L1)

<a id="source-b881261ac620f6"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [softmax_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/softmax_v32000.json#L1)

<a id="source-dfd5efff2ec0a7"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [softmax_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/softmax_v32000.json#L1)

<a id="source-fb3a1637bee67c"></a> 接口字段 `inputs/logits` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [softmax_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/softmax_v32000.json#L1)

<a id="source-2b9ff973854ad9"></a> 接口字段 `inputs/temperature` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [softmax_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/softmax_v32000.json#L1)

<a id="source-16e5db2ceb0784"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [softmax_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/softmax_v32000.json#L1)

<a id="source-6f67308cd83a35"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_mask_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_mask_logits_v32000.json#L1)

<a id="source-bf96437dbef4e9"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_k_mask_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_mask_logits_v32000.json#L1)

<a id="source-f68cccd1a87aa1"></a> 接口字段 `inputs/logits` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_mask_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_mask_logits_v32000.json#L1)

<a id="source-cb922f813d9b26"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [top_k_mask_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_mask_logits_v32000.json#L1)

<a id="source-6b316cc2a087c7"></a> 接口字段 `outputs/masked_logits` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_mask_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_mask_logits_v32000.json#L1)

<a id="source-be6a3f984cee5f"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v128256.json#L1)

<a id="source-144274bcafa5af"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v128256.json#L1)

<a id="source-cdc55713ae9bd5"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v128256.json#L1)

<a id="source-36159cc8b41e97"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v128256.json#L1)

<a id="source-d368a241b55926"></a> 接口字段 `outputs/renormalized` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v128256.json#L1)

<a id="source-ed3f571e718eed"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v151936.json#L1)

<a id="source-5a64165a313ddd"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v151936.json#L1)

<a id="source-255640edff9e2c"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v151936.json#L1)

<a id="source-45445118f82cd8"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v151936.json#L1)

<a id="source-25c7e373f13842"></a> 接口字段 `outputs/renormalized` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v151936.json#L1)

<a id="source-36b3072629772c"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v32000.json#L1)

<a id="source-d8b2af6e6a8f00"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v32000.json#L1)

<a id="source-a48d79ff398c6e"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v32000.json#L1)

<a id="source-76799373b58ef6"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v32000.json#L1)

<a id="source-b711fe06096b2c"></a> 接口字段 `outputs/renormalized` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_renorm_probs_v32000.json#L1)

<a id="source-ac728762177654"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_sampling_v128256.json#L1)

<a id="source-c36648aafea169"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_k_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_sampling_v128256.json#L1)

<a id="source-503a2f7c507204"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_sampling_v128256.json#L1)

<a id="source-76d84e7a7d346e"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_sampling_v128256.json#L1)

<a id="source-4d091d880fe622"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int64 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_sampling_v128256.json#L1)

<a id="source-9b525dfe3c0782"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_from_logits_v32000.json#L1)

<a id="source-6a0ca8b86abbe2"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_from_logits_v32000.json#L1)

<a id="source-6438702115a744"></a> 接口字段 `axes/num_indices` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_from_logits_v32000.json#L1)

<a id="source-9cbe9dd57b094c"></a> 接口字段 `inputs/logits` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_from_logits_v32000.json#L1)

<a id="source-b697a502d4a0ff"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_from_logits_v32000.json#L1)

<a id="source-c1e22ba09d6c6e"></a> 接口字段 `inputs/top_p` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_from_logits_v32000.json#L1)

<a id="source-60bc6ec5c16566"></a> 接口字段 `inputs/indices` 采用的 dtype、形状或元素类型为 unknown | ['num_indices']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_from_logits_v32000.json#L1)

<a id="source-02a62a1cad3809"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_from_logits_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_from_logits_v32000.json#L1)

<a id="source-c8c53c7172ca18"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v128256.json#L1)

<a id="source-1ccc1edf6ecabf"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v128256.json#L1)

<a id="source-64df37cbe95543"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v128256.json#L1)

<a id="source-3e6a81e8dfa685"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v128256.json#L1)

<a id="source-19f5c7177709f5"></a> 接口字段 `inputs/top_p` 采用的 dtype、形状或元素类型为 float32 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v128256.json#L1)

<a id="source-eff6866b896d01"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int64 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v128256.json#L1)

<a id="source-c5b1925d35c903"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v151936.json#L1)

<a id="source-ee91c862b5ea31"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v151936.json#L1)

<a id="source-c1b5761ac65c5f"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v151936.json#L1)

<a id="source-fa50d55179ebb7"></a> 接口字段 `inputs/top_k` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v151936.json#L1)

<a id="source-464a1681e4e257"></a> 接口字段 `inputs/top_p` 采用的 dtype、形状或元素类型为 float32 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v151936.json#L1)

<a id="source-3abff9d7309a79"></a> 接口字段 `outputs/samples` 采用的 dtype、形状或元素类型为 int64 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_k_top_p_sampling_v151936.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_k_top_p_sampling_v151936.json#L1)

<a id="source-a8fd1146453a31"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_p_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_renorm_probs_v32000.json#L1)

<a id="source-6500c029c34d21"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_p_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_renorm_probs_v32000.json#L1)

<a id="source-521eaf4f45c086"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_p_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_renorm_probs_v32000.json#L1)

<a id="source-ebea6802533d6d"></a> 接口字段 `inputs/top_p` 采用的 dtype、形状或元素类型为 float32。这是此接口声明的返回或输入表示。 [top_p_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_renorm_probs_v32000.json#L1)

<a id="source-3fdaa73772b338"></a> 接口字段 `outputs/renormalized` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_p_renorm_probs_v32000.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_renorm_probs_v32000.json#L1)

<a id="source-11b53d5d92e22d"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v128256.json#L1)

<a id="source-07a360330074cd"></a> 接口字段 `axes/vocab_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v128256.json#L1)

<a id="source-5935ef60f34323"></a> 接口字段 `inputs/probs` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'vocab_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v128256.json#L1)

<a id="source-cf5f2205b6ab63"></a> 接口字段 `inputs/top_p` 采用的 dtype、形状或元素类型为 float32 | ['batch_size']。这是此接口声明的返回或输入表示。 [top_p_sampling_v128256.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/top_p_sampling_v128256.json#L1)

[返回接口的参数、形状和实际转调（17）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
