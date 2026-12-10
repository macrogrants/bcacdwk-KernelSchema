# PORTABLE · 输入与测试条件（94）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f70db0701edeb"></a> `test_top_k_mask_logits`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L623)

<a id="rule-855f03e66e27b"></a> `test_top_k_mask_logits`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L626)

<a id="rule-63e7f62edf68c"></a> `test_top_k_mask_logits`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L635)

<a id="rule-01de6c35dc89e"></a> `test_top_k_mask_logits`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L625)

<a id="rule-95e278d7ad953"></a> `test_top_k_mask_logits`。测试把 `'neginf_input'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L634)

<a id="rule-d5b9238421963"></a> `test_top_k_mask_logits`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L624)

<a id="rule-ba8d29ec62da5"></a> `test_top_k_mask_logits_mixed_k_persistent_loop`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L707)

<a id="rule-77a18e9ad96e3"></a> `test_top_k_mask_logits_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=128), dict(batch_size=3, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_top_k_mask_logits_reference_correctness.py#L12)

<a id="rule-93decba776b66"></a> `test_top_k_page_table_transform`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L503)

<a id="rule-cb77ada2d5562"></a> `test_top_k_page_table_transform`。测试把 `'k'` 轮换为 `[64, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L502)

<a id="rule-deb6bcd1df126"></a> `test_top_k_page_table_transform`。测试把 `'max_len'` 轮换为 `[1024, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L501)

<a id="rule-0b9660a71fea1"></a> `test_top_k_page_table_transform`。测试把 `'num_rows'` 轮换为 `[1, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L500)

<a id="rule-2161ecac7f14e"></a> `test_top_k_ragged_transform`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L544)

<a id="rule-030d82d859c6e"></a> `test_top_k_ragged_transform`。测试把 `'k'` 轮换为 `[64, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L543)

<a id="rule-e64b0a2c7d037"></a> `test_top_k_ragged_transform`。测试把 `'max_len'` 轮换为 `[1024, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L542)

<a id="rule-c1c16bdbab15e"></a> `test_top_k_ragged_transform`。测试把 `'num_rows'` 轮换为 `[1, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L541)

<a id="rule-7d408bd177e67"></a> `test_top_k_ragged_transform_out_of_length`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L671)

<a id="rule-6c30a03fc42ed"></a> `test_top_k_ragged_transform_out_of_length`。测试把 `'k'` 轮换为 `[64, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L670)

<a id="rule-eef361293863c"></a> `test_top_k_ragged_transform_out_of_length`。测试把 `'max_len'` 轮换为 `[1024, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L669)

<a id="rule-eb8c5c4d6d971"></a> `test_top_k_ragged_transform_out_of_length`。测试把 `'num_rows'` 轮换为 `[1, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L668)

<a id="rule-4d91018c5d923"></a> `test_top_k_renorm_probs`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L481)

<a id="rule-491ad52393c3a"></a> `test_top_k_renorm_probs`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L484)

<a id="rule-15527fe05254c"></a> `test_top_k_renorm_probs`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L492)

<a id="rule-33aecc34f9fe6"></a> `test_top_k_renorm_probs`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L483)

<a id="rule-03fbd52931b81"></a> `test_top_k_renorm_probs`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L482)

<a id="rule-4782e20e810f1"></a> `test_top_k_renorm_probs_mixed_k_persistent_loop`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L546)

<a id="rule-1af94a55c5a5a"></a> `test_top_k_renorm_probs_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=128), dict(batch_size=3, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_top_k_renorm_probs_reference_correctness.py#L12)

<a id="rule-304498c56b212"></a> `test_top_k_sampling`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L247)

<a id="rule-40651019aa649"></a> `test_top_k_sampling`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L249)

<a id="rule-3743714d69249"></a> `test_top_k_sampling`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L248)

<a id="rule-57cf7e7482aeb"></a> `test_top_k_sampling_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L145)

<a id="rule-c1e596d23ce9f"></a> `test_top_k_sampling_freq`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L153)

<a id="rule-b73dbdf91b676"></a> `test_top_k_sampling_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L144)

<a id="rule-06c05b07f69b3"></a> `test_top_k_sampling_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=128), dict(batch_size=4, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_top_k_sampling_reference_correctness.py#L11)

<a id="rule-1bfb2741636f8"></a> `test_top_k_sampling_with_variable_k`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L269)

<a id="rule-6556560aa8942"></a> `test_top_k_sampling_with_variable_k`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L271)

<a id="rule-afcdbe57c951a"></a> `test_top_k_sampling_with_variable_k`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L270)

<a id="rule-202781bed3087"></a> `test_top_k_single_batch`。测试把 `'k'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L201)

<a id="rule-b3d71520ae279"></a> `test_top_k_single_batch`。测试把 `'tie_break'` 轮换为 `[flashinfer.TopKTieBreak.NONE, flashinfer.TopKTieBreak.SMALL, flashinfer.TopKTieBreak.LARGE]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L202)

<a id="rule-3658bc64b8f8e"></a> `test_top_k_single_batch`。测试把 `'vocab_size'` 轮换为 `[32000, 65536]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L200)

<a id="rule-c7e9e7c93b25b"></a> `test_top_k_sorted`。测试把 `'batch_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L151)

<a id="rule-e6b2f5ed0b44c"></a> `test_top_k_sorted`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L154)

<a id="rule-eb843c0c6d5a2"></a> `test_top_k_sorted`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L153)

<a id="rule-a729ce2d0cb15"></a> `test_top_k_sorted`。测试把 `'tie_break'` 轮换为 `[flashinfer.TopKTieBreak.NONE, flashinfer.TopKTieBreak.SMALL, flashinfer.TopKTieBreak.LARGE]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L155)

<a id="rule-483d195f1069b"></a> `test_top_k_sorted`。测试把 `'vocab_size'` 轮换为 `[32000, 65536]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L152)

<a id="rule-7cb2dbe602faa"></a> `test_top_k_tie_break_modes`。测试把 `('algo', 'batch_size', 'vocab_size', 'k')` 轮换为 `[('filtered', 2, 128 * 1024, 2048), ('filtered', 1, 1024 * 1024, 1024), ('filtered', 74, 16 * 1024, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2031)

<a id="rule-23fe5cebd91c4"></a> `test_top_k_tie_break_modes_transform_apis`。测试把 `('algo', 'num_rows', 'max_len', 'k')` 轮换为 `[('filtered', 2, 128 * 1024, 2048), ('filtered', 1, 1024 * 1024, 1024), ('filtered', 74, 16 * 1024, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2082)

<a id="rule-3166f45a25069"></a> `test_top_k_top_p_joint_sampling_from_logits`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L396)

<a id="rule-2cc8cc03f0151"></a> `test_top_k_top_p_joint_sampling_from_logits`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L398)

<a id="rule-209af15c7b060"></a> `test_top_k_top_p_joint_sampling_from_logits`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L397)

<a id="rule-86902514859ce"></a> `test_top_k_top_p_joint_sampling_from_probs`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L320)

<a id="rule-f4d31735c5960"></a> `test_top_k_top_p_joint_sampling_from_probs`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L322)

<a id="rule-75b55b09de42c"></a> `test_top_k_top_p_joint_sampling_from_probs`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L321)

<a id="rule-e5b648a3489bf"></a> `test_top_k_top_p_sampling_from_logits_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=64), dict(batch_size=4, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_top_k_top_p_sampling_from_logits_reference_correctness.py#L11)

<a id="rule-30d2f151fc5eb"></a> `test_top_k_top_p_sampling_from_probs_logits_alignment`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L362)

<a id="rule-64455d2457647"></a> `test_top_k_top_p_sampling_from_probs_logits_alignment`。测试把 `'k'` 轮换为 `[100]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L364)

<a id="rule-2836d62df3db1"></a> `test_top_k_top_p_sampling_from_probs_logits_alignment`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L365)

<a id="rule-290ab7ba6bb58"></a> `test_top_k_top_p_sampling_from_probs_logits_alignment`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L363)

<a id="rule-e64ab6b9ce6a0"></a> `test_top_k_top_p_sampling_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=128), dict(batch_size=4, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_top_k_top_p_sampling_reference_correctness.py#L11)

<a id="rule-6daf773c89668"></a> `test_top_k_transform_deterministic_k1_remap`。测试把 `'transform_mode'` 轮换为 `['page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2445)

<a id="rule-ef1ea9335195a"></a> `test_top_k_transform_deterministic_repeatability`。测试把 `'transform_mode'` 轮换为 `['page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2414)

<a id="rule-64af9f5641ad8"></a> `test_top_k_transform_deterministic_repeatability_multi_cta_all_equal`。测试把 `'transform_mode'` 轮换为 `['page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2291)

<a id="rule-c6528af411718"></a> `test_top_k_transform_deterministic_repeatability_tie_heavy_by_algo`。测试把 `'algo'` 轮换为 `['filtered', 'multi_cta']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2355)

<a id="rule-a01b912771b09"></a> `test_top_k_transform_deterministic_repeatability_tie_heavy_by_algo`。测试把 `'transform_mode'` 轮换为 `['page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2356)

<a id="rule-b3eb83941c442"></a> `test_top_k_transform_filtered_deterministic_valid_selection_under_ties`。测试把 `'transform_mode'` 轮换为 `['page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2259)

<a id="rule-210e24731ed59"></a> `test_top_k_transform_filtered_deterministic_valid_selection_under_ties`。测试把 `('pattern', 'k')` 轮换为 `[('all_equal', 8), ('pivot_tie', 6)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2260)

<a id="rule-7c05407a69270"></a> `test_top_k_transform_multi_cta_deterministic_trivial_lengths`。测试把 `'transform_mode'` 轮换为 `['page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2214)

<a id="rule-267bcdd87e358"></a> `test_top_k_transform_with_row_starts`。测试把 `'algo'` 轮换为 `['multi_cta', 'filtered']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L582)

<a id="rule-64f17e165c063"></a> `test_top_k_transform_with_row_starts`。测试把 `'dsa_graph_safe'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L583)

<a id="rule-1e67672f9ba63"></a> `test_top_k_transform_with_row_starts`。测试把 `'num_rows,max_len,k'` 轮换为 `[(2, 128 * 1024, 2048), (1, 256 * 1024, 1024), (74, 16 * 1024, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L584)

<a id="rule-bea207d66cbf2"></a> `test_top_p_renorm_probs`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L425)

<a id="rule-647e424b2796c"></a> `test_top_p_renorm_probs`。测试把 `'p'` 轮换为 `[0.1, 0.5, 0.9, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L427)

<a id="rule-b402fbef61bea"></a> `test_top_p_renorm_probs`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L426)

<a id="rule-8905542fcd15a"></a> `test_top_p_renorm_probs_per_request`。测试把 `'batch_size'` 轮换为 `[4, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L451)

<a id="rule-5e9c37172467a"></a> `test_top_p_renorm_probs_per_request`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L452)

<a id="rule-dec347789c0c9"></a> `test_top_p_renorm_probs_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=128), dict(batch_size=3, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_top_p_renorm_probs_reference_correctness.py#L12)

<a id="rule-50b7ec3220fc5"></a> `test_top_p_sampling`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L227)

<a id="rule-7791ba46a5c47"></a> `test_top_p_sampling`。测试把 `'p'` 轮换为 `[0.1, 0.5, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L229)

<a id="rule-f127392aac678"></a> `test_top_p_sampling`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L228)

<a id="rule-03b1d1cc3e293"></a> `test_top_p_sampling_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L110)

<a id="rule-22738e22daadf"></a> `test_top_p_sampling_freq`。测试把 `'p'` 轮换为 `[0.1, 0.5, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L118)

<a id="rule-bcfcff62023fa"></a> `test_top_p_sampling_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L109)

<a id="rule-c35ab9b093509"></a> `test_top_p_sampling_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=128), dict(batch_size=4, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_top_p_sampling_reference_correctness.py#L11)

<a id="rule-dc506c11cf2e3"></a> `test_topk`。测试把 `'M'` 轮换为 `[1, 37, 199]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_topk.py#L26)

<a id="rule-673eb39aea114"></a> `test_topk`。测试把 `'N, k'` 轮换为 `[(64, 16), (128, 32), (256, 16), (512, 32), (1024, 32), (4096, 32), (4096, 64), (4096, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_topk.py#L21)

<a id="rule-863bb07b2f3aa"></a> `test_topk`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_topk.py#L19)

<a id="rule-e40dd415894d3"></a> `test_topk`。测试把 `'softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_topk.py#L28)

<a id="rule-397e459169e0f"></a> `test_topk`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_topk.py#L30)

<a id="rule-7d94149d60107"></a> `test_topk_clusters_exact_correctness`。测试把 `'batch_size'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2532)

<a id="rule-38255be521e7f"></a> `test_topk_clusters_exact_correctness`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2535)

<a id="rule-eba16b1f89e28"></a> `test_topk_clusters_exact_correctness`。测试把 `'k'` 轮换为 `[256, 1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2534)

<a id="rule-71510630da5b8"></a> `test_topk_clusters_exact_correctness`。测试把 `'out_dtype'` 轮换为 `[torch.int32, torch.int64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2537)

<a id="rule-02c3ee1fbfb6a"></a> `test_topk_clusters_exact_correctness`。测试把 `'output_values'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2536)

<a id="rule-5725be3c3a4d5"></a> `test_topk_clusters_exact_correctness`。测试把 `'seq_len'` 轮换为 `[4096, 16384, 65536]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2533)

<a id="rule-88a7ed9c59e39"></a> `test_topk_clusters_exact_variable_seq_lens`。测试把 `'batch_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2586)

<a id="rule-0f6bd531735a9"></a> `test_topk_clusters_exact_variable_seq_lens`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2589)

<a id="rule-a322e28e6d819"></a> `test_topk_clusters_exact_variable_seq_lens`。测试把 `'k'` 轮换为 `[256, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2588)

<a id="rule-33854b400a1e3"></a> `test_topk_clusters_exact_variable_seq_lens`。测试把 `'seq_len'` 轮换为 `[4096, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2587)

<a id="rule-0dcba4e4641bf"></a> `test_topk_clusters_page_table_transform`。测试把 `'dtype'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2633)

<a id="rule-6f9894b01a005"></a> `test_topk_clusters_page_table_transform`。测试把 `'k'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L2632)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
