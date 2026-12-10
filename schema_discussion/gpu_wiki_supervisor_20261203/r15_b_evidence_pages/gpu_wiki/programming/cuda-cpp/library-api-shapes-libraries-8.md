# 接口的参数、形状和实际转调（8）

先选与当前依赖相符的修订，再按参数和条件读本条。旧生成头、作者说明和实际运行分别记证。

<a id="source-c41b0ff7c678f6"></a> 接口字段 `axes/head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-d3ee939a7da6f3"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_q_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-1e7fbc6c8ca4e7"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_k_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-e36681140fe1d9"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_v_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-9903f1382716f9"></a> 接口字段 `inputs/state` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'num_v_heads', 'head_size', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-03ddab25b2ef73"></a> 接口字段 `inputs/A_log` 采用的 dtype、形状或元素类型为 float32 | ['num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-84b894e5f21a97"></a> 接口字段 `inputs/a` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-6000ccff4e4028"></a> 接口字段 `inputs/dt_bias` 采用的 dtype、形状或元素类型为 float32 | ['num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-0ab55b66f15164"></a> 接口字段 `inputs/b` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-eba58bbb13acbd"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_v_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-5f5ad1ade8fc0d"></a> 接口字段 `outputs/new_state` 采用的 dtype、形状或元素类型为 float32 | ['batch_size', 'num_v_heads', 'head_size', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_decode_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_decode_qk4_v8_d128.json#L1)

<a id="source-50df6e9764027f"></a> 接口字段 `axes/batch_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-ed5390689bf091"></a> 接口字段 `axes/seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-fe914ffff44dbd"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-933b90af3e6df5"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-a54b34d87fb17f"></a> 接口字段 `axes/num_v_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-3ae274ded1cf16"></a> 接口字段 `axes/head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-3821b652f90158"></a> 接口字段 `axes/pool_size` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-7a1238430fcd59"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_q_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-6bd67072c497a9"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_k_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-86ee7c78937b51"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_v_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-80cf1f2a542d44"></a> 接口字段 `inputs/initial_state` 采用的 dtype、形状或元素类型为 float32 | ['pool_size', 'num_v_heads', 'head_size', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-290f7a0f32e623"></a> 接口字段 `inputs/initial_state_indices` 采用的 dtype、形状或元素类型为 int32 | ['batch_size']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-660ab3461e8e79"></a> 接口字段 `inputs/A_log` 采用的 dtype、形状或元素类型为 float32 | ['num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-9465e869be9df9"></a> 接口字段 `inputs/a` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-e39ba65dde0635"></a> 接口字段 `inputs/dt_bias` 采用的 dtype、形状或元素类型为 float32 | ['num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-92275ac42d698e"></a> 接口字段 `inputs/b` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-1dd4067a02f659"></a> 接口字段 `inputs/intermediate_states_buffer` 采用的 dtype、形状或元素类型为 unknown | ['pool_size', 'seq_len', 'num_v_heads', 'head_size', 'head_s。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-79b831d6e826ff"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['batch_size', 'seq_len', 'num_v_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-14d84131995591"></a> 接口字段 `outputs/final_state` 采用的 dtype、形状或元素类型为 float32 | ['pool_size', 'num_v_heads', 'head_size', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_mtp_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_mtp_qk4_v8_d128.json#L1)

<a id="source-975d12122027a8"></a> 接口字段 `axes/total_seq_len` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-001553e1c8b9d6"></a> 接口字段 `axes/num_seqs` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-4d3264fc2e50da"></a> 接口字段 `axes/num_q_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-226cbaef801ddf"></a> 接口字段 `axes/num_k_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-1002bb7db7abf2"></a> 接口字段 `axes/num_v_heads` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-8345a8bf52350f"></a> 接口字段 `axes/head_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-d3e71b2cab91e1"></a> 接口字段 `axes/len_cu_seqlens` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-aefb6ce1416cfb"></a> 接口字段 `inputs/q` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_seq_len', 'num_q_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-030fd2cad2cdd7"></a> 接口字段 `inputs/k` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_seq_len', 'num_k_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-a789b3c0ad92af"></a> 接口字段 `inputs/v` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_seq_len', 'num_v_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-dc3cd3f4ccdb89"></a> 接口字段 `inputs/state` 采用的 dtype、形状或元素类型为 unknown | ['num_seqs', 'num_v_heads', 'head_size', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-4986b43a517d23"></a> 接口字段 `inputs/A_log` 采用的 dtype、形状或元素类型为 unknown | ['num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-6291e4ab0be9de"></a> 接口字段 `inputs/a` 采用的 dtype、形状或元素类型为 unknown | ['total_seq_len', 'num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-8af43a7f25669b"></a> 接口字段 `inputs/dt_bias` 采用的 dtype、形状或元素类型为 unknown | ['num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-82122a9666dd71"></a> 接口字段 `inputs/b` 采用的 dtype、形状或元素类型为 unknown | ['total_seq_len', 'num_v_heads']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-e7b8fd4456fd5b"></a> 接口字段 `inputs/cu_seqlens` 采用的 dtype、形状或元素类型为 int64 | ['len_cu_seqlens']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-34f35e9367110d"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['total_seq_len', 'num_v_heads', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-92e122779a280d"></a> 接口字段 `outputs/new_state` 采用的 dtype、形状或元素类型为 float32 | ['num_seqs', 'num_v_heads', 'head_size', 'head_size']。这是此接口声明的返回或输入表示。 [gdn_prefill_qk4_v8_d128.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gdn_prefill_qk4_v8_d128.json#L1)

<a id="source-d3f11f0536a52b"></a> 接口字段 `axes/num_tokens` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gelu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_and_mul_h16384.json#L1)

<a id="source-c7ae88d47b5907"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gelu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_and_mul_h16384.json#L1)

<a id="source-fda2973dcbe1f8"></a> 接口字段 `axes/hidden_div_2` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gelu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_and_mul_h16384.json#L1)

<a id="source-e42c545c41de9b"></a> 接口字段 `inputs/input` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'hidden_size']。这是此接口声明的返回或输入表示。 [gelu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_and_mul_h16384.json#L1)

<a id="source-4ed0239be33511"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'hidden_div_2']。这是此接口声明的返回或输入表示。 [gelu_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_and_mul_h16384.json#L1)

<a id="source-e45b162511500b"></a> 接口字段 `axes/num_tokens` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gelu_tanh_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_tanh_and_mul_h16384.json#L1)

<a id="source-9d2b6b0a45fbd0"></a> 接口字段 `axes/hidden_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gelu_tanh_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_tanh_and_mul_h16384.json#L1)

<a id="source-fdc50310c612f4"></a> 接口字段 `axes/hidden_div_2` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gelu_tanh_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_tanh_and_mul_h16384.json#L1)

<a id="source-2ab56f9674ff64"></a> 接口字段 `inputs/input` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'hidden_size']。这是此接口声明的返回或输入表示。 [gelu_tanh_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_tanh_and_mul_h16384.json#L1)

<a id="source-3c591362f04103"></a> 接口字段 `outputs/output` 采用的 dtype、形状或元素类型为 bfloat16 | ['num_tokens', 'hidden_div_2']。这是此接口声明的返回或输入表示。 [gelu_tanh_and_mul_h16384.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gelu_tanh_and_mul_h16384.json#L1)

<a id="source-50c02d272fabf3"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemm_bf16_N256_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N256_K7168.json#L1)

<a id="source-d57132074ab0d0"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_bf16_N256_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N256_K7168.json#L1)

<a id="source-f193d52e08eebd"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_bf16_N256_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N256_K7168.json#L1)

<a id="source-0b0107031f080d"></a> 接口字段 `inputs/A` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [gemm_bf16_N256_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N256_K7168.json#L1)

<a id="source-82102e1b7f9364"></a> 接口字段 `inputs/B` 采用的 dtype、形状或元素类型为 bfloat16 | ['K', 'N']。这是此接口声明的返回或输入表示。 [gemm_bf16_N256_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N256_K7168.json#L1)

<a id="source-94e601fa0c4552"></a> 接口字段 `outputs/C` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'N']。这是此接口声明的返回或输入表示。 [gemm_bf16_N256_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N256_K7168.json#L1)

<a id="source-40392324254eac"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemm_bf16_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N4096_K4096.json#L1)

<a id="source-9affd1c481f5bb"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_bf16_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N4096_K4096.json#L1)

<a id="source-a65c8692859a21"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_bf16_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N4096_K4096.json#L1)

<a id="source-eaa3c424fc19c7"></a> 接口字段 `inputs/A` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'K']。这是此接口声明的返回或输入表示。 [gemm_bf16_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N4096_K4096.json#L1)

<a id="source-963e9691a1a194"></a> 接口字段 `inputs/B` 采用的 dtype、形状或元素类型为 bfloat16 | ['K', 'N']。这是此接口声明的返回或输入表示。 [gemm_bf16_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N4096_K4096.json#L1)

<a id="source-a46b36f1f82d9f"></a> 接口字段 `outputs/C` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'N']。这是此接口声明的返回或输入表示。 [gemm_bf16_N4096_K4096.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_bf16_N4096_K4096.json#L1)

<a id="source-10247b635c27f8"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemm_fp4_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp4_N2048_K7168_block_size16.json#L1)

<a id="source-74d5572238df5c"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_fp4_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp4_N2048_K7168_block_size16.json#L1)

<a id="source-703b9366a6867a"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_fp4_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp4_N2048_K7168_block_size16.json#L1)

<a id="source-02a3bfaf242edd"></a> 接口字段 `axes/block_size` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_fp4_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp4_N2048_K7168_block_size16.json#L1)

<a id="source-153734245a820c"></a> 接口字段 `inputs/A` 采用的 dtype、形状或元素类型为 uint8 | ['M', 'K']。这是此接口声明的返回或输入表示。 [gemm_fp4_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp4_N2048_K7168_block_size16.json#L1)

<a id="source-3c92385e27a5a1"></a> 接口字段 `inputs/B` 采用的 dtype、形状或元素类型为 uint8 | ['K', 'N']。这是此接口声明的返回或输入表示。 [gemm_fp4_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp4_N2048_K7168_block_size16.json#L1)

<a id="source-e16ae4cef22d4f"></a> 接口字段 `inputs/block_size` 采用的 dtype、形状或元素类型为 int32。这是此接口声明的返回或输入表示。 [gemm_fp4_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp4_N2048_K7168_block_size16.json#L1)

<a id="source-b37e4ae477cff2"></a> 接口字段 `outputs/C` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'N']。这是此接口声明的返回或输入表示。 [gemm_fp4_N2048_K7168_block_size16.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp4_N2048_K7168_block_size16.json#L1)

<a id="source-5997f76219593a"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemm_fp8_N1536_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_N1536_K7168.json#L1)

<a id="source-5d534214978b71"></a> 接口字段 `axes/N` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_fp8_N1536_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_N1536_K7168.json#L1)

<a id="source-70f3e4807a8e6b"></a> 接口字段 `axes/K` 采用的 dtype、形状或元素类型为 const。这是此接口声明的返回或输入表示。 [gemm_fp8_N1536_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_N1536_K7168.json#L1)

<a id="source-bf4298db8529a9"></a> 接口字段 `inputs/A` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['M', 'K']。这是此接口声明的返回或输入表示。 [gemm_fp8_N1536_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_N1536_K7168.json#L1)

<a id="source-6ceaebfde90327"></a> 接口字段 `inputs/B` 采用的 dtype、形状或元素类型为 float8_e4m3fn | ['K_div_block_size', 'N', 'block_size']。这是此接口声明的返回或输入表示。 [gemm_fp8_N1536_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_N1536_K7168.json#L1)

<a id="source-2c882bee70cd5d"></a> 接口字段 `outputs/C` 采用的 dtype、形状或元素类型为 bfloat16 | ['M', 'N']。这是此接口声明的返回或输入表示。 [gemm_fp8_N1536_K7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_N1536_K7168.json#L1)

<a id="source-8efb9d2058a3cf"></a> 接口字段 `axes/M` 采用的 dtype、形状或元素类型为 var。这是此接口声明的返回或输入表示。 [gemm_fp8_nt_groupwise_n1536_k7168.json，1](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/fi_trace_out/gemm_fp8_nt_groupwise_n1536_k7168.json#L1)

[返回接口的参数、形状和实际转调（8）专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
