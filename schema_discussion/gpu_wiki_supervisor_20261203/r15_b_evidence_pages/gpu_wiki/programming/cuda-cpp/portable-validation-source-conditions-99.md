# PORTABLE · 输入与测试条件（99）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-612af4ecc6e8e"></a> `test_xqa`。测试把 `'input_type'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L129)

<a id="rule-9cb1c28d6574c"></a> `test_xqa`。测试把 `'kv_layout'` 轮换为 `['NHD', 'HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L152)

<a id="rule-ea5821732e51a"></a> `test_xqa`。测试把 `'nb_k_heads'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L148)

<a id="rule-1ab8bd992e13c"></a> `test_xqa`。测试把 `'q_scale'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L153)

<a id="rule-2bf35a53f3ddf"></a> `test_xqa`。测试把 `'tokens_per_page'` 轮换为 `[16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L149)

<a id="rule-0a12305d4c5b0"></a> `test_xqa`。测试把 `'use_attention_sinks'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L130)

<a id="rule-b00938f18ec0e"></a> `test_xqa`。测试把 `'use_sliding_window'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L128)

<a id="rule-da5647a7ff85c"></a> `test_xqa`。测试把 `'valid_elems_per_head'` 轮换为 `[32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L150)

<a id="rule-31579341f7626"></a> `test_xqa_batch_decode`。测试把 `'batch_size,q_len_per_req,page_size,num_kv_heads,head_grp_size'` 轮换为 `[(4, 4, 64, 4, 2), (4, 2, 16, 2, 4), (4, 3, 32, 2, 6), (4, 1, 16, 2, 1), (4, 1, 32, 2, 5), (128, 1, 64, 2, 6), (256, 1, 64, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L397)

<a id="rule-ae618a44d21dc"></a> `test_xqa_batch_decode`。测试把 `'enable_pdl'` 轮换为 `[True, False, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L421)

<a id="rule-7ab2d5aaba2b0"></a> `test_xqa_batch_decode`。测试把 `'enable_sink'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L422)

<a id="rule-c5f8b116f4f57"></a> `test_xqa_batch_decode`。测试把 `'kv_layout'` 轮换为 `['NHD', 'HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L424)

<a id="rule-902bb7f0381ed"></a> `test_xqa_batch_decode`。测试把 `'max_in_kv_len'` 轮换为 `[110]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L423)

<a id="rule-7158b0751277d"></a> `test_xqa_batch_decode`。测试把 `'window_left'` 轮换为 `[-1, 127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L409)

<a id="rule-173b5a0bf64d3"></a> `test_xqa_batch_decode_nvfp4_kv`。测试把 `'batch_size,q_len_per_req,page_size,num_kv_heads,head_grp_size'` 轮换为 `[(4, 4, 64, 4, 2), (1, 1, 64, 2, 4), (1, 1, 64, 2, 8), (1, 1, 128, 2, 4)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L586)

<a id="rule-26aceba9e3bbb"></a> `test_xqa_batch_decode_nvfp4_kv`。测试把 `'enable_pdl'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L603)

<a id="rule-aa034f0e7100d"></a> `test_xqa_batch_decode_nvfp4_kv`。测试把 `'enable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L604)

<a id="rule-179d2c0591ca7"></a> `test_xqa_batch_decode_nvfp4_kv`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L609)

<a id="rule-4e7afa8ce6e4c"></a> `test_xqa_batch_decode_nvfp4_kv`。测试把 `'max_in_kv_len'` 轮换为 `[300]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L608)

<a id="rule-9ed313f8abc96"></a> `test_xqa_batch_decode_nvfp4_kv`。测试把 `'q_dtype,kv_dtype,o_dtype'` 轮换为 `[('fp16', 'nvfp4', 'fp16'), ('bf16', 'nvfp4', 'bf16')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L596)

<a id="rule-e298714324d6c"></a> `test_xqa_batch_decode_nvfp4_kv`。测试把 `'sf_layout'` 轮换为 `['stacked', 'separate']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L617)

<a id="rule-744678c04611f"></a> `test_xqa_batch_decode_nvfp4_kv`。测试把 `'window_left'` 轮换为 `[-1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_batch_decode.py#L595)

<a id="rule-ec18ba5ced3f4"></a> `test_xqa_mla`。测试把 `'batch_size'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L476)

<a id="rule-d89ce7d2ff406"></a> `test_xqa_mla`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L474)

<a id="rule-a860d56cce630"></a> `test_xqa_mla`。测试把 `'kv_scale'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L472)

<a id="rule-e151999324340"></a> `test_xqa_mla`。测试把 `'q_scale'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L473)

<a id="rule-cb2f60142d1be"></a> `test_xqa_mla`。测试把 `'seq_len'` 轮换为 `[2, 15, 256, 514, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L475)

<a id="rule-31a6db8c770ed"></a> `test_xqa_mla`。测试把 `'tokens_per_page'` 轮换为 `[32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa.py#L477)

<a id="rule-03f3abf7cc736"></a> `test_xqa_mla_batch_decode`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 16, 32, 64, 128, 256, 512, 768, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L12)

<a id="rule-b0c2c705c7856"></a> `test_xqa_mla_batch_decode`。测试把 `'enable_pdl'` 轮换为 `[True, False, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L18)

<a id="rule-8b1e06f22c151"></a> `test_xqa_mla_batch_decode`。测试把 `'page_size'` 轮换为 `[32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L17)

<a id="rule-b302f17a16aac"></a> `test_xqa_mla_batch_decode`。测试把 `'scale'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_batch_decode.py#L16)

<a id="rule-bee5b31f99516"></a> `test_xqa_mla_batch_decode_bf16`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 16, 32, 64, 128, 256, 512, 768, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L23)

<a id="rule-1a579933cecb2"></a> `test_xqa_mla_batch_decode_bf16`。测试把 `'enable_pdl'` 轮换为 `[True, False, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L29)

<a id="rule-d70ddb5cd3a86"></a> `test_xqa_mla_batch_decode_bf16`。测试把 `'page_size'` 轮换为 `[32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L28)

<a id="rule-750732527f04d"></a> `test_xqa_mla_batch_decode_bf16`。测试把 `'scale'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_xqa_mla_bf16.py#L27)

<a id="rule-6bdecd0d6ff3d"></a> `test_xqa_mla_reference_correctness`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_xqa_mla_reference_correctness.py#L47)

<a id="rule-07a3968ca48e2"></a> `test_xqa_reference_correctness`。读取当前目标设备的属性，用于本函数的资源判定；该处查询本身没有记录属性实值。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_xqa_reference_correctness.py#L46)

<a id="rule-c151db297d584"></a> `test_zero_gate`。测试把 `'seq_lens'` 轮换为 `[[64, 128], [100, 200, 64]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L525)

<a id="rule-0c083b2fee110"></a> `test_zip_iterator_basic`。测试把 `'num_items'` 轮换为 `[10, 1000, 100000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L17)

<a id="rule-ec3a081b09a64"></a> `test_zip_iterator_n_iterators`。测试把 `'num_items'` 轮换为 `[10, 1000, 100000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L110)

<a id="rule-a1d6903d9c934"></a> `test_zip_iterator_single_iterator`。测试把 `'num_items'` 轮换为 `[10, 1000, 100000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L145)

<a id="rule-c57865c8d6eca"></a> `test_zip_iterator_with_counting_iterator`。测试把 `'num_items'` 轮换为 `[10, 1000, 100000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L45)

<a id="rule-f6b9fc1dfe540"></a> `test_zip_iterator_with_counting_iterator_and_transform`。测试把 `'num_items'` 轮换为 `[10, 1000, 100000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L74)

<a id="rule-f3bf63857718c"></a> `test_zip_iterator_with_scan`。测试把 `'num_items'` 轮换为 `[10, 1000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L205)

<a id="rule-e751466dbdfc5"></a> `test_zip_iterator_with_transform`。测试把 `'num_items'` 轮换为 `[10, 1000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L171)

<a id="rule-994a38fde2e25"></a> `tgv_gemm_sm100`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.device != a.device)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1589)

<a id="rule-f62b0992ff12e"></a> `tgv_gemm_sm100`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.dtype != a.dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1593)

<a id="rule-ed76995be3b5d"></a> `tgv_gemm_sm100`。抛出 `ValueError` 的分支条件为 `(非（out is None）) and (out.shape != (a.shape[0], b.shape[1]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1585)

<a id="rule-0729f8ba0d15d"></a> `tgv_gemm_sm100`。抛出 `ValueError` 的分支条件为 `a.dtype` 不属于 `[torch.bfloat16, torch.float16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1568)

<a id="rule-aa3fec100a631"></a> `tgv_gemm_sm100`。抛出 `ValueError` 的分支条件为 `a.dtype` 不等于 `b.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1573)

<a id="rule-1beab34bd8ab0"></a> `tgv_gemm_sm100`。抛出 `ValueError` 的分支条件为 以下条件不成立（`_match_sm_version(a.device, ['100', '103'])`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L1564)

<a id="rule-5feaa6d84b727"></a> `time_kernel`。断言要求 `prev_tokens.device.type` 等于 `'cuda'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L525)

<a id="rule-f13bbb2b1578b"></a> `time_kernel`。断言要求 `prev_tokens.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L539)

<a id="rule-ca89c673290f1"></a> `time_kernel`。断言要求 `prev_tokens.shape` 等于 `(inputs.batch,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L528)

<a id="rule-909d98587404e"></a> `time_kernel`。断言要求 （`pt_min` 至少为 `0`） 且 （`pt_max` 不超过 `inputs.max_window`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_checkpointing_ssu.py#L534)

<a id="rule-62100b2189ecb"></a> `to_cccl_value_state`。分支 `isinstance(array_or_struct, np.ndarray)`。断言要求 `array_or_struct.flags.contiguous`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/compute/_cccl_interop.py#L144)

<a id="rule-8b3ab7e5fce7c"></a> `transform_sf_into_required_layout`。抛出 `NotImplementedError` 的分支条件为 （`sf.dtype` 等于 `torch.float`） 且 （`gran` 等于 `(1, 128)`） 且 （`get_device_arch()` 等于 `'90a'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L219)

<a id="rule-5cc6b59d3823d"></a> `transform_sf_into_required_layout`。抛出 `NotImplementedError` 的分支条件为 （`sf.dtype` 等于 `torch.float`） 且 （`gran` 等于 `(128, 128)`） 且 （`get_device_arch()` 等于 `'90a'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L240)

<a id="rule-a0c42ccfe0817"></a> `transpose_layout`。抛出 `ValueError` 的分支条件为 `(非（layout == LayoutType.ColumnMajor）) and (非（layout == LayoutType.RowMajor）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/backend/gemm_operation.py#L135)

<a id="rule-e696e6c51893b"></a> `transpose_layout`。抛出 `ValueError` 的分支条件为 `(非（layout == LayoutType.ColumnMajor）) and (非（layout == LayoutType.RowMajor）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/backend/gemm_operation.py#L138)

<a id="rule-16d8e9a041295"></a> `transpose_layout`。抛出 `ValueError` 的分支条件为 `(非（layout == LayoutType.ColumnMajor）) and (非（layout == LayoutType.RowMajor）)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/backend/gemm_operation.py#L138)

<a id="rule-f68f5acd672a4"></a> `triton_philox_offsets`。断言要求 `offsets.dtype` 等于 `torch.int64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L80)

<a id="rule-59b64d1ecf979"></a> `triton_stochastic_round`。断言要求 `fp32_values.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L125)

<a id="rule-d1c37e82650ea"></a> `triton_stochastic_round`。断言要求 `n % 2` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L129)

<a id="rule-19f66243dbf48"></a> `triton_stochastic_round`。断言要求 `rand_bits.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L126)

<a id="rule-2965d076b3a16"></a> `triton_stochastic_round_e4m3`。断言要求 `fp32_values.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L175)

<a id="rule-e3cfcde75176a"></a> `triton_stochastic_round_e4m3`。断言要求 `n % 4` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L179)

<a id="rule-50445babdf5bb"></a> `triton_stochastic_round_e4m3`。断言要求 `rand_bits.dtype` 等于 `torch.int32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_philox_rounding.py#L176)

<a id="rule-117e509c48866"></a> `trtllm_allreduce_fusion`。分支 `not use_oneshot`。断言要求 `token_num` 大于 `world_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L1058)

<a id="rule-cf05528061954"></a> `trtllm_batch_context_with_kv_cache`。抛出 `NotImplementedError` 的分支条件为 （以下条件不成立（`causal`）） 且 （`window_left` 至少为 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4247)

<a id="rule-a02d46961af20"></a> `trtllm_batch_context_with_kv_cache`。抛出 `ValueError` 的分支条件为 `(out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))) and (非（isinstance(out, FP4Tensor)）) and (非（out is None）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4324)

<a id="rule-785d2f1987aed"></a> `trtllm_batch_context_with_kv_cache`。抛出 `ValueError` 的分支条件为 `(非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）) and (isinstance(out_dtype, torch.dtype) or out_dtype is None) and (out_dtype not in (query.dtype, torch.float16, torch.bfloat16))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4360)

<a id="rule-4320023609c5b"></a> `trtllm_batch_context_with_kv_cache`。抛出 `ValueError` 的分支条件为 `(非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）) and (非（isinstance(out_dtype, torch.dtype) or out_dtype is None）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4363)

<a id="rule-83aa3844b4ec5"></a> `trtllm_batch_context_with_kv_cache`。抛出 `ValueError` 的分支条件为 （（`k_cache.dtype` 等于 `torch.uint8`） 或 （`v_cache.dtype` 等于 `torch.uint8`）） 且 （`kv_cache_sf` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4268)

<a id="rule-d4c45658a2b13"></a> `trtllm_batch_context_with_kv_cache`。抛出 `ValueError` 的分支条件为 （（`out_dtype` 等于 `'nvfp4'`） 或 （（`out_dtype` 对象是 `None`） 且 （`isinstance(out, FP4Tensor)`））） 且 （（`o_sf_start_index` 小于 `0`） 或 （`o_sf_start_index + out.shape[0]` 大于 `out_scale_factor.shape[0]`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4345)

<a id="rule-fb62514639cdc"></a> `trtllm_batch_context_with_kv_cache`。分支 `isinstance(bmm1_scale, torch.Tensor)`。断言要求 `bmm1_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4366)

<a id="rule-5df3392058ffc"></a> `trtllm_batch_context_with_kv_cache`。分支 `isinstance(bmm2_scale, torch.Tensor)`。断言要求 `bmm2_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4369)

<a id="rule-4e0d4ae1c48ad"></a> `trtllm_batch_context_with_kv_cache`。分支 `out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `isinstance(out, torch.Tensor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4327)

<a id="rule-9a2eabf037d93"></a> `trtllm_batch_context_with_kv_cache`。分支 `out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `o_sf_scale` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4297)

<a id="rule-b264d6ff85b9d"></a> `trtllm_batch_context_with_kv_cache`。分支 `out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `o_sf_vec_size` 属于 `[None, 16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4298)

<a id="rule-677168c73b446"></a> `trtllm_batch_context_with_kv_cache`。分支 `out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `out_dtype` 等于 `'nvfp4'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4326)

<a id="rule-f871044eab1ca"></a> `trtllm_batch_context_with_kv_cache`。分支 `out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `query.dtype` 等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4294)

<a id="rule-83a3d117112ff"></a> `trtllm_batch_context_with_kv_cache`。分支 `非（isinstance(kv_cache, tuple)）；非（kv_cache.shape[1] == 1）`。断言要求 `kv_cache.shape[1]` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4258)

<a id="rule-1d441def02854"></a> `trtllm_batch_context_with_kv_cache`。分支 `非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）；isinstance(out_dtype, torch.dtype) or out_dtype is None`。断言要求 `o_sf_scale` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4352)

<a id="rule-5080bf26a2fd7"></a> `trtllm_batch_context_with_kv_cache`。分支 `非（out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))）；isinstance(out_dtype, torch.dtype) or out_dtype is None`。断言要求 `o_sf_vec_size` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L4353)

<a id="rule-1914c2a05e3d3"></a> `trtllm_batch_decode_sparse_mla_dsv4`。抛出 `RuntimeError` 的分支条件为 `run_func` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1331)

<a id="rule-d2ce127fff209"></a> `trtllm_batch_decode_sparse_mla_dsv4`。抛出 `TypeError` 的分支条件为 （`isinstance(bmm1_scale, torch.Tensor)`） 且 （`bmm1_scale.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1243)

<a id="rule-e5c76b2956af9"></a> `trtllm_batch_decode_sparse_mla_dsv4`。抛出 `TypeError` 的分支条件为 （`isinstance(bmm2_scale, torch.Tensor)`） 且 （`bmm2_scale.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1251)

<a id="rule-13dae75e0668c"></a> `trtllm_batch_decode_sparse_mla_dsv4`。抛出 `ValueError` 的分支条件为 （`_validate_dsv4_sync_checks()`） 且 （`torch.any(seq_lens < q_lens).item()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1319)

<a id="rule-2515da48addb0"></a> `trtllm_batch_decode_sparse_mla_dsv4`。抛出 `ValueError` 的分支条件为 （`isinstance(bmm1_scale, torch.Tensor)`） 且 （`backend` 等于 `'sparse'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1239)

<a id="rule-799905693c809"></a> `trtllm_batch_decode_sparse_mla_dsv4`。抛出 `ValueError` 的分支条件为 （`isinstance(bmm2_scale, torch.Tensor)`） 且 （`backend` 等于 `'sparse'`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1247)

<a id="rule-911365ba2a597"></a> `trtllm_batch_decode_sparse_mla_dsv4`。抛出 `ValueError` 的分支条件为 （`sparse_topk_lens` 对象是 `None`） 或 （`compressed_kv_cache` 对象是 `None`） 或 （`seq_lens` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1280)

<a id="rule-7ade615544d83"></a> `trtllm_batch_decode_sparse_mla_dsv4`。抛出 `ValueError` 的分支条件为 （`swa_topk_lens` 对象不同于 `None`） 或 （`extra_sparse_indices` 对象不同于 `None`） 或 （`extra_sparse_topk_lens` 对象不同于 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L1275)

<a id="rule-6961e468a66dc"></a> `trtllm_batch_decode_with_kv_cache`。分支 `is_nvfp4_kvcache`。断言要求 （`k_block_scales.dtype` 等于 `torch.float8_e4m3fn`） 且 （`v_block_scales.dtype` 等于 `torch.float8_e4m3fn`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2719)

<a id="rule-bd03a28fcc8c8"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；isinstance(bmm1_scale, torch.Tensor)`。断言要求 `bmm1_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2872)

<a id="rule-a8d314cf94a03"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；isinstance(bmm2_scale, torch.Tensor)`。断言要求 `bmm2_scale.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2875)

<a id="rule-9dae062251493"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `isinstance(out, torch.Tensor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2831)

<a id="rule-5396f86de84df"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `o_sf_scale` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2801)

<a id="rule-687400acce716"></a> `trtllm_batch_decode_with_kv_cache`。分支 `非（backend == 'xqa'）；backend == 'trtllm-gen'；out_dtype == 'nvfp4' or (out_dtype is None and isinstance(out, FP4Tensor))`。断言要求 `o_sf_vec_size` 属于 `[None, 16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L2802)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
