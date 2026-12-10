# PORTABLE · 输入与测试条件（59）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-43030b6cdcdf4"></a> `test_attention_prefill_sigmoid_bias`。测试把 `'bias'` 轮换为 `[-5.0, -2.0, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L509)

<a id="rule-54e7a6ddb02ef"></a> `test_attention_prefill_sigmoid_tanh`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `FUSION_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L567)

<a id="rule-aa254f7981664"></a> `test_attention_prefill_sigmoid_tanh`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L568)

<a id="rule-f9928e5421d91"></a> `test_attention_prefill_sigmoid_tanh_bias`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `[(1, 128, 128), (9, 256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L618)

<a id="rule-72748a7c8c8e8"></a> `test_attention_prefill_sigmoid_tanh_bias`。测试把 `'bias'` 轮换为 `[-5.0, -2.0, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L625)

<a id="rule-88262ef8aa717"></a> `test_attention_prefill_sliding_window`。测试把 `'batch_size,qo_len,kv_len,window_left'` 轮换为 `SLIDING_WINDOW_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L863)

<a id="rule-09d1b8606e718"></a> `test_attention_prefill_soft_capping_small_cap`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `SOFTCAP_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1593)

<a id="rule-c7b0eefd8b9a5"></a> `test_attention_prefill_soft_capping_small_cap`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1594)

<a id="rule-2b0479e1ce876"></a> `test_attention_prefill_varlen`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L322)

<a id="rule-1d4ef3c5d483f"></a> `test_attention_prefill_varlen`。测试把 `'indptr'` 轮换为 `VARLEN_INDPTR_PARAMS_COMPACT`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L320)

<a id="rule-26bdee729fc40"></a> `test_attention_prefill_varlen`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L321)

<a id="rule-e278938947e9b"></a> `test_attention_prefill_varlen_attention_sink`。测试把 `'indptr'` 轮换为 `VARLEN_FUSION_INDPTRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1147)

<a id="rule-286d564ea0731"></a> `test_attention_prefill_varlen_logits_transform`。测试把 `'indptr'` 轮换为 `VARLEN_FUSION_INDPTRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1012)

<a id="rule-e06edcebafd22"></a> `test_attention_prefill_varlen_sigmoid_tanh`。测试把 `'indptr'` 轮换为 `VARLEN_FUSION_INDPTRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1066)

<a id="rule-b1d1a2799ca94"></a> `test_attention_sink`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L155)

<a id="rule-d905663fd0d2e"></a> `test_attention_sink`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L149)

<a id="rule-ae46028e39780"></a> `test_attention_sink`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L154)

<a id="rule-3dba541a01d09"></a> `test_attention_sink`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L148)

<a id="rule-c348191d7d4f9"></a> `test_attention_sink`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L152)

<a id="rule-649e7b96ddd0d"></a> `test_attention_sink`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L151)

<a id="rule-eb0aa6422f560"></a> `test_attention_sink`。测试把 `'seq_len'` 轮换为 `[1, 4, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L150)

<a id="rule-4368fac5a9d34"></a> `test_attention_sink`。测试把 `'window_left'` 轮换为 `[-1, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L153)

<a id="rule-03ec187220c16"></a> `test_attention_sink_chunk_prefill`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L624)

<a id="rule-8c5a8483deadb"></a> `test_attention_sink_chunk_prefill`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L617)

<a id="rule-ec7c80a984bac"></a> `test_attention_sink_chunk_prefill`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L623)

<a id="rule-9eeee38c3d4e8"></a> `test_attention_sink_chunk_prefill`。测试把 `'chunk_size'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L618)

<a id="rule-aa27a1990ee7e"></a> `test_attention_sink_chunk_prefill`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L616)

<a id="rule-b50ee14866b07"></a> `test_attention_sink_chunk_prefill`。测试把 `'historical_len'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L619)

<a id="rule-a5dfef033d71e"></a> `test_attention_sink_chunk_prefill`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L621)

<a id="rule-61e006a129aa1"></a> `test_attention_sink_chunk_prefill`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L620)

<a id="rule-627f46c66ba12"></a> `test_attention_sink_chunk_prefill`。测试把 `'window_left'` 轮换为 `[-1, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L622)

<a id="rule-239bcbc978230"></a> `test_attention_sink_incremental_generation`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L358)

<a id="rule-600a618b60d68"></a> `test_attention_sink_incremental_generation`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L351)

<a id="rule-d361a5b27195a"></a> `test_attention_sink_incremental_generation`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L357)

<a id="rule-3b828948db9f1"></a> `test_attention_sink_incremental_generation`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L350)

<a id="rule-59db69291937d"></a> `test_attention_sink_incremental_generation`。测试把 `'initial_seq_len'` 轮换为 `[32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L352)

<a id="rule-3526db130d567"></a> `test_attention_sink_incremental_generation`。测试把 `'num_generation_steps'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L353)

<a id="rule-c93babb63a061"></a> `test_attention_sink_incremental_generation`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L355)

<a id="rule-276193443ccd5"></a> `test_attention_sink_incremental_generation`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L354)

<a id="rule-ea9b6c8a445a0"></a> `test_attention_sink_incremental_generation`。测试把 `'window_left'` 轮换为 `[-1, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L356)

<a id="rule-225b49fd7abe1"></a> `test_attention_sink_varlen`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L888)

<a id="rule-e7eba6a23178b"></a> `test_attention_sink_varlen`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L887)

<a id="rule-8aeb4b6275874"></a> `test_attention_sink_varlen`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L856)

<a id="rule-e7542fddbc9a1"></a> `test_attention_sink_varlen`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L885)

<a id="rule-f03422ea5f1e1"></a> `test_attention_sink_varlen`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L884)

<a id="rule-33a522585269c"></a> `test_attention_sink_varlen`。测试把 `'window_left'` 轮换为 `[-1, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_attention_sink.py#L886)

<a id="rule-e0dd6653cc973"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L89)

<a id="rule-3086692898216"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'num_batch'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L86)

<a id="rule-58d43fc4405a4"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'num_dim_qk'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L92)

<a id="rule-baa86c98d8318"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'num_dim_v'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L93)

<a id="rule-e7d9371c48a31"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'num_head_kv'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L91)

<a id="rule-1cd6182ac6475"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'num_head_q'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L90)

<a id="rule-a52e228a883c6"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'num_seq_kv'` 轮换为 `[1500, 3000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L88)

<a id="rule-a98ab3907acd3"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'num_seq_q'` 轮换为 `[100, 500, 1000, 1500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L87)

<a id="rule-0ba0958d72b3b"></a> `test_attention_with_kvcache_prefill_bf16`。测试把 `'use_output'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_prefill_bf16.py#L94)

<a id="rule-05dfa64331bd3"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L96)

<a id="rule-7dbd34f098038"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'kv_layout'` 轮换为 `['nhd', 'hnd']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L92)

<a id="rule-7a511f41cbba9"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'num_batch'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L93)

<a id="rule-5b8b98e8a4c65"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'num_dim_qk'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L99)

<a id="rule-674a89725ec82"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'num_dim_v'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L100)

<a id="rule-25f029b15262a"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'num_head_kv'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L98)

<a id="rule-dd20557b99efc"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'num_head_q'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L97)

<a id="rule-35e4c0e8bb299"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'num_seq_kv'` 轮换为 `[3904]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L95)

<a id="rule-c1ab5ce261be7"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'num_seq_q'` 轮换为 `[100, 500, 1000, 1500, 3904]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L94)

<a id="rule-a170301ab8842"></a> `test_attention_with_kvcache_prefill_fp8`。测试把 `'use_output'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qpertoken_perhead_kvpertensor_prefill_fp8.py#L101)

<a id="rule-c7fc15c265c3b"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L110)

<a id="rule-011b69d18d9bb"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'kv_layout'` 轮换为 `['nhd', 'hnd']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L106)

<a id="rule-fe756ae4c2931"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_batch'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L107)

<a id="rule-bc0d48ec87fe4"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_dim_qk'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L113)

<a id="rule-01efac3313160"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_dim_v'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L114)

<a id="rule-192a367c24054"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_head_kv'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L112)

<a id="rule-73c833f3f1c8f"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_head_q'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L111)

<a id="rule-6124b97c5d71e"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_seq_kv'` 轮换为 `[3904]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L109)

<a id="rule-5e8b8361ea3d4"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'num_seq_q'` 轮换为 `[3904]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L108)

<a id="rule-5199004aa8c5e"></a> `test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8`。测试把 `'use_output'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_with_kvcache_qkpertoken_perhead_vperhead_prefill_fp8.py#L115)

<a id="rule-5036700e24538"></a> `test_attn_fp8_sm90`。测试把 `'block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L449)

<a id="rule-a72d915b64434"></a> `test_attn_fp8_sm90`。测试把 `'block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L266)

<a id="rule-bf000ffb89169"></a> `test_attn_fp8_sm90`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L451)

<a id="rule-33d464d15ce03"></a> `test_attn_fp8_sm90`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L268)

<a id="rule-117a5d16e4984"></a> `test_attn_fp8_sm90`。测试把 `'kv_head_q_head'` 轮换为 `[(1, 8), (4, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L450)

<a id="rule-fe6936219ee5c"></a> `test_attn_fp8_sm90`。测试把 `'kv_head_q_head'` 轮换为 `[(1, 8), (4, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L267)

<a id="rule-8878e5911c2e3"></a> `test_attn_fp8_sm90`。测试把 `'kvcache_shape'` 轮换为 `['NHD', 'HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L456)

<a id="rule-9672ef40719d6"></a> `test_attn_fp8_sm90`。测试把 `'kvcache_shape'` 轮换为 `['NHD', 'HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L273)

<a id="rule-6abc3643829ae"></a> `test_attn_fp8_sm90`。测试把 `'max_seq_kv'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L448)

<a id="rule-b395f2a5e05ab"></a> `test_attn_fp8_sm90`。测试把 `'max_seq_kv'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L265)

<a id="rule-eb85178a67e92"></a> `test_attn_fp8_sm90`。测试把 `'new_kv_included'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L452)

<a id="rule-1256df446b8c1"></a> `test_attn_fp8_sm90`。测试把 `'new_kv_included'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L269)

<a id="rule-106632e4e832f"></a> `test_attn_fp8_sm90`。测试把 `'num_batch'` 轮换为 `[1, 16, 200]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L446)

<a id="rule-bb79668d7327b"></a> `test_attn_fp8_sm90`。测试把 `'num_batch'` 轮换为 `[1, 16, 200]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L263)

<a id="rule-5c6e1be049189"></a> `test_attn_fp8_sm90`。测试把 `'num_seq_q'` 轮换为 `[1, 2, 3, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L447)

<a id="rule-be48dc8941be8"></a> `test_attn_fp8_sm90`。测试把 `'num_seq_q'` 轮换为 `[1, 2, 3, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L264)

<a id="rule-eb58efb568664"></a> `test_attn_fp8_sm90`。测试把 `'splitk'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L454)

<a id="rule-b50af1d807eb9"></a> `test_attn_fp8_sm90`。测试把 `'splitk'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L271)

<a id="rule-8e5da011fb62b"></a> `test_attn_fp8_sm90`。测试把 `'use_dynamic_sched'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L455)

<a id="rule-c284572cbc39b"></a> `test_attn_fp8_sm90`。测试把 `'use_dynamic_sched'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L272)

<a id="rule-2c74fb18c358f"></a> `test_attn_fp8_sm90`。测试把 `'use_output'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qkpertoken_perhead_vperhead_fp8.py#L453)

<a id="rule-50ebbe8ba7e37"></a> `test_attn_fp8_sm90`。测试把 `'use_output'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_qpertoken_perhead_kvpertensor_fp8.py#L270)

<a id="rule-b6b6a6958a40a"></a> `test_attn_parallel`。测试把 `'attn_type'` 轮换为 `['flash-attn3', 'cutlass']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L139)

<a id="rule-52085482533c0"></a> `test_attn_parallel`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L137)

<a id="rule-80018f0191c61"></a> `test_attn_parallel`。测试把 `'num_heads'` 轮换为 `[24]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L135)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
