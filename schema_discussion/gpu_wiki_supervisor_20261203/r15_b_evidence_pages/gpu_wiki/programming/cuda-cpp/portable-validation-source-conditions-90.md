# PORTABLE · 输入与测试条件（90）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-983f350d97ec2"></a> `test_rope_norm_store_kv_fp8`。测试把 `'quant_policy'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L278)

<a id="rule-c7378abcb6556"></a> `test_rope_pos_ids`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L139)

<a id="rule-c4ad93d8c1348"></a> `test_rope_pos_ids`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L144)

<a id="rule-8581e1c8fcc71"></a> `test_rope_pos_ids`。测试把 `'idtype'` 轮换为 `[torch.int32, torch.int64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L149)

<a id="rule-f99e44d84a36a"></a> `test_rope_pos_ids`。测试把 `'inplace'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L147)

<a id="rule-095ce5cdbde8d"></a> `test_rope_pos_ids`。测试把 `'interleave'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L148)

<a id="rule-c26582a82e5dd"></a> `test_rope_pos_ids`。测试把 `'llama_version'` 轮换为 `['llama', 'llama31']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L145)

<a id="rule-50223b25a5cb8"></a> `test_rope_pos_ids`。测试把 `'num_kv_heads'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L142)

<a id="rule-ded99c81aa21b"></a> `test_rope_pos_ids`。测试把 `'num_qo_heads'` 轮换为 `[8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L141)

<a id="rule-dfee920c6e540"></a> `test_rope_pos_ids`。测试把 `'offset'` 轮换为 `[0, 15, 99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L143)

<a id="rule-f7b58b6510ff9"></a> `test_rope_pos_ids`。测试把 `'partial_rotary_factor'` 轮换为 `[0.25, 0.5, 0.75, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L146)

<a id="rule-19eeb50b6980a"></a> `test_rope_pos_ids`。测试把 `'qkv_len'` 轮换为 `[1, 4, 19, 204]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L140)

<a id="rule-19712a2f53b0a"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L835)

<a id="rule-915348e38e6ed"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。测试把 `'input_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L833)

<a id="rule-891c0fd200ce0"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。测试把 `'kv_layout'` 轮换为 `['NHD', 'HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L836)

<a id="rule-bca33a52c266d"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。测试把 `'num_existing_tokens'` 轮换为 `[10, 50]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L831)

<a id="rule-2d015df6b0f8b"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。测试把 `'num_new_tokens'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L832)

<a id="rule-40a5823675cca"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。测试把 `'page_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L837)

<a id="rule-d06cafd494230"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。测试把 `'quant_dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L834)

<a id="rule-8fa72840ec950"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。测试把 `'rope_idtype'` 轮换为 `[torch.int32, torch.int64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L838)

<a id="rule-b9ca45540bcb8"></a> `test_rope_quantize_fp8_append_paged_kv_cache_padding`。测试把 `'attention_type,num_qo_heads,num_kv_heads,rope_dim,no_rope_dim'` 轮换为 `[('gqa', 64, 8, 128, 0), ('mla', 128, 1, 64, 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1383)

<a id="rule-d4ed3bfa5c495"></a> `test_rope_quantize_fp8_append_paged_kv_cache_padding`。测试把 `'kv_layout'` 轮换为 `['NHD', 'HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1390)

<a id="rule-2a60d6346b5dc"></a> `test_rope_quantize_fp8_append_paged_kv_cache_padding`。测试把 `'page_size'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1391)

<a id="rule-765ef1214fea8"></a> `test_rotary`。测试把 `'rotary_emb_fraction'` 轮换为 `[0.5, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/layers/test_rotary.py#L20)

<a id="rule-4eb5a98690907"></a> `test_rotary`。测试把 `'seqlen_offset'` 轮换为 `[0, 711]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/layers/test_rotary.py#L19)

<a id="rule-f1b869bb58207"></a> `test_rotary_emb_compile`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L223)

<a id="rule-537717dd65276"></a> `test_rotary_emb_dim_dtype_grid`。测试把 `'conjugate'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L336)

<a id="rule-075538623f9f5"></a> `test_rotary_emb_dim_dtype_grid`。测试把 `'cossin_dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L333)

<a id="rule-8f825e6de9d7a"></a> `test_rotary_emb_dim_dtype_grid`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L335)

<a id="rule-a18d8e88361bc"></a> `test_rotary_emb_dim_dtype_grid`。测试把 `'x_dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L331)

<a id="rule-21e454ac68b41"></a> `test_rotary_emb_dim_dtype_grid`。测试把 `('headdim', 'rotary_dim')` 轮换为 `_rotary_grid_dim_pairs()`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L337)

<a id="rule-05bff8e18be47"></a> `test_rotary_emb_dim_multiple_of_8_validation`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L366)

<a id="rule-7ec71068a8ac8"></a> `test_rotary_emb_func`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L180)

<a id="rule-8561770a888b6"></a> `test_rotary_emb_func`。测试把 `'dtype'` 轮换为 `[torch.float16] if not is_sm8x else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L48)

<a id="rule-8e307381081ca"></a> `test_rotary_emb_func`。测试把 `'inplace'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L58)

<a id="rule-373ece55bf97d"></a> `test_rotary_emb_func`。测试把 `'inplace'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L187)

<a id="rule-95e71c7ab98f8"></a> `test_rotary_emb_func`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L56)

<a id="rule-d135df1d0f493"></a> `test_rotary_emb_func`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L185)

<a id="rule-94719433292e9"></a> `test_rotary_emb_func`。测试把 `'rotary_fraction'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L54)

<a id="rule-e95080fcc35b9"></a> `test_rotary_emb_func`。测试把 `'rotary_fraction'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L183)

<a id="rule-814f75f6fcd61"></a> `test_rotary_emb_func`。测试把 `'seqlen_offsets_type'` 轮换为 `[0, int, torch.Tensor]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L52)

<a id="rule-1b86c042be36c"></a> `test_rotary_emb_func`。测试把 `'seqlen_offsets_type'` 轮换为 `[None, torch.Tensor]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L181)

<a id="rule-5478ff36cf9f5"></a> `test_rotary_emb_inplace_backward_no_copy`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L252)

<a id="rule-b1cb931fc1c81"></a> `test_rotary_emb_kv`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L830)

<a id="rule-3122e2a94311e"></a> `test_rotary_emb_kv`。测试把 `'dtype'` 轮换为 `[torch.float16] if not is_sm8x else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L171)

<a id="rule-50b060bd7dfa3"></a> `test_rotary_emb_kv`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L179)

<a id="rule-54ce93efdc3b0"></a> `test_rotary_emb_kv`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L833)

<a id="rule-ef417c554985a"></a> `test_rotary_emb_kv`。测试把 `'rotary_fraction'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L177)

<a id="rule-27fa29021011e"></a> `test_rotary_emb_kv`。测试把 `'rotary_fraction'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L832)

<a id="rule-035654cef0216"></a> `test_rotary_emb_kv`。测试把 `'seqlen_offsets_type'` 轮换为 `[0, int, torch.Tensor]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L175)

<a id="rule-5d0de17a227c6"></a> `test_rotary_emb_kv`。测试把 `'seqlen_offsets_type'` 轮换为 `[None, torch.Tensor]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L831)

<a id="rule-3384d0fdd4db5"></a> `test_rotary_emb_odd_nheads_block_h`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L458)

<a id="rule-8380ab61c5a29"></a> `test_rotary_emb_qkv`。测试把 `'compiled'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L103)

<a id="rule-c419d0aa0c216"></a> `test_rotary_emb_qkv`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L531)

<a id="rule-803ec3807fdf2"></a> `test_rotary_emb_qkv`。测试把 `'dtype'` 轮换为 `[torch.float16] if not is_sm8x else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L99)

<a id="rule-8b83aeb845f90"></a> `test_rotary_emb_qkv`。测试把 `'gqa'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L105)

<a id="rule-649cb889071dd"></a> `test_rotary_emb_qkv`。测试把 `'gqa'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L533)

<a id="rule-fd9fccd0589ef"></a> `test_rotary_emb_qkv`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L111)

<a id="rule-08aca1a6591f6"></a> `test_rotary_emb_qkv`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L536)

<a id="rule-34d55977070f6"></a> `test_rotary_emb_qkv`。测试把 `'rotary_fraction'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L109)

<a id="rule-477ccb437001d"></a> `test_rotary_emb_qkv`。测试把 `'rotary_fraction'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L535)

<a id="rule-bf04d14101f28"></a> `test_rotary_emb_qkv`。测试把 `'seqlen_offsets_type'` 轮换为 `[0, int, torch.Tensor]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L107)

<a id="rule-504ff8fb26b81"></a> `test_rotary_emb_qkv`。测试把 `'seqlen_offsets_type'` 轮换为 `[None, torch.Tensor]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L534)

<a id="rule-dfac74c13522b"></a> `test_rotary_emb_qkv`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L532)

<a id="rule-34a18d1091030"></a> `test_rotary_emb_qkv_compile_packed_then_gqa`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L616)

<a id="rule-90c3b76764052"></a> `test_rotary_emb_qkv_inplace_kernel_count`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L699)

<a id="rule-86ffb2f9476e4"></a> `test_rotary_emb_qkv_packed_reshape_backward_no_copy`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L768)

<a id="rule-e8052ffd2386a"></a> `test_rotary_emb_strided_cos_sin`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L425)

<a id="rule-604af1878c4d4"></a> `test_rotary_emb_strided_cos_sin`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L426)

<a id="rule-adb03cc3ada78"></a> `test_rotary_emb_strided_x_qkv_view`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L380)

<a id="rule-a594de7b4ac38"></a> `test_rotary_emb_strided_x_qkv_view`。测试把 `'inplace'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L381)

<a id="rule-22325d3bd3afe"></a> `test_rotary_emb_strided_x_qkv_view`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L382)

<a id="rule-ac6605758b327"></a> `test_rotary_emb_varlen_func`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L482)

<a id="rule-5674b9bcd754f"></a> `test_rotary_emb_varlen_func`。测试把 `'dtype'` 轮换为 `[torch.float16] if not is_sm8x else [torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L217)

<a id="rule-b3b3d3961f0e0"></a> `test_rotary_emb_varlen_func`。测试把 `'inplace'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L227)

<a id="rule-94195f48071ef"></a> `test_rotary_emb_varlen_func`。测试把 `'inplace'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L486)

<a id="rule-c3596982fb36b"></a> `test_rotary_emb_varlen_func`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L225)

<a id="rule-ad7e85ad9eedf"></a> `test_rotary_emb_varlen_func`。测试把 `'interleaved'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L485)

<a id="rule-a6cc4ed24f3ec"></a> `test_rotary_emb_varlen_func`。测试把 `'rotary_fraction'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L223)

<a id="rule-b8fac6edb292f"></a> `test_rotary_emb_varlen_func`。测试把 `'rotary_fraction'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L484)

<a id="rule-8f9f24676bee6"></a> `test_rotary_emb_varlen_func`。测试把 `'seqlen_offsets_type'` 轮换为 `[0, int, torch.Tensor]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/test_rotary.py#L221)

<a id="rule-7b47731317a66"></a> `test_rotary_emb_varlen_func`。测试把 `'seqlen_offsets_type'` 轮换为 `[None, torch.Tensor]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L483)

<a id="rule-c168f153e3e09"></a> `test_rotary_emb_vector_width_selection`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L299)

<a id="rule-80da31be77161"></a> `test_rotary_emb_vector_width_selection`。测试把 `('headdim', 'rotary_dim', 'x_offset')` 轮换为 `[(104, 64, 8), (96, 72, 0)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L300)

<a id="rule-a44c49be26b9a"></a> `test_rotary_interleaved`。测试把 `'rotary_emb_fraction'` 轮换为 `[0.5, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/layers/test_rotary.py#L94)

<a id="rule-36c2524eaab6b"></a> `test_rotary_interleaved`。测试把 `'seqlen_offset'` 轮换为 `[0, 711]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/layers/test_rotary.py#L93)

<a id="rule-138df9341b87d"></a> `test_round_to_nearest_bucket_floor`。测试把 `'x,expected'` 轮换为 `[(50, 100), (100, 100), (150, 100), (199, 100), (200, 200), (350, 200), (500, 500), (999, 500), (1000, 1000), (2000, 1000)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L487)

<a id="rule-e03435c42f735"></a> `test_routed_fused_moe`。测试把 `'hidden_size'` 轮换为 `[1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L55)

<a id="rule-65fbd556b38d6"></a> `test_routed_fused_moe`。测试把 `'intermediate_size'` 轮换为 `[1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L56)

<a id="rule-9e8ffe243ea59"></a> `test_routed_fused_moe`。测试把 `'num_experts'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L57)

<a id="rule-9bd56d132e678"></a> `test_routed_fused_moe`。测试把 `'num_tokens'` 轮换为 `[1, 8, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L54)

<a id="rule-433a7af01d650"></a> `test_routed_fused_moe`。测试把 `'top_k'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L58)

<a id="rule-5c65b4b303946"></a> `test_routed_fused_moe`。测试把 `'use_4over6'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L59)

<a id="rule-31c347e9d1eb6"></a> `test_routed_fused_moe`。测试把 `'weights_use_4over6'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L60)

<a id="rule-fcd87c348ef12"></a> `test_routing_dtype_flexibility`。测试把 `'activation_type'` 轮换为 `[ActivationType.Swiglu]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1349)

<a id="rule-bc9cf105fc2e7"></a> `test_routing_dtype_flexibility`。测试把 `'hidden_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1240)

<a id="rule-50319218e7db5"></a> `test_routing_dtype_flexibility`。测试把 `'intermediate_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1241)

<a id="rule-fce898b80fb92"></a> `test_routing_dtype_flexibility`。测试把 `'moe_impl'` 轮换为 `[pytest.param(FP8BlockScaleMoe(fp8_quantization_type=QuantMode.FP8_BLOCK_SCALE_DEEPSEEK), id='FP8_Block_DeepSeek')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1242)

<a id="rule-d4547c80dd684"></a> `test_routing_dtype_flexibility`。测试把 `'num_tokens'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1239)

<a id="rule-d2f0dd4e72d96"></a> `test_routing_dtype_flexibility`。测试把 `'routing_bias_dtype'` 轮换为 `[pytest.param(None, id='default_bias'), pytest.param(torch.float32, id='FP32_bias')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1357)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
