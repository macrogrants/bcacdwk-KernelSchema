# PORTABLE · 内核配置如何取值（125）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7e71cb8f05843"></a> `test_block_merge_sort`。tile 配置 `items_per_tile` 取 `num_threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L52)

<a id="rule-37bac106a13c9"></a> `test_block_merge_sort`。尺寸 `tile_size` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort_api.py#L47)

<a id="rule-84df68314f305"></a> `test_block_merge_sort`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort_api.py#L23)

<a id="rule-240e05c6c5107"></a> `test_block_merge_sort`。线程数 `num_threads_per_block` 取 `threads_per_block if type(threads_per_block) is int else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L26)

<a id="rule-1ea0043abf81e"></a> `test_block_merge_sort`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort_api.py#L24)

<a id="rule-7fcd9725fd212"></a> `test_block_merge_sort_descending`。tile 配置 `items_per_tile` 取 `num_threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L104)

<a id="rule-5e2ba8c1d1782"></a> `test_block_merge_sort_descending`。线程数 `num_threads_per_block` 取 `threads_per_block if type(threads_per_block) is int else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L78)

<a id="rule-cc22d4989a22c"></a> `test_block_merge_sort_user_defined_type`。tile 配置 `items_per_tile` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L126)

<a id="rule-1d9ccf28acd07"></a> `test_block_merge_sort_user_defined_type`。tile 配置 `items_per_tile` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L151)

<a id="rule-f9dc2b865bd32"></a> `test_block_merge_sort_user_defined_type`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L124)

<a id="rule-5628b80b36afc"></a> `test_block_merge_sort_user_defined_type`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_merge_sort.py#L125)

<a id="rule-3cf7b82c96833"></a> `test_block_radix_sort`。tile 配置 `items_per_tile` 取 `threads_per_block * items_per_thread if type(threads_per_block) is int else reduce(mul, threads_per_block) * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L71)

<a id="rule-095e087dca681"></a> `test_block_radix_sort`。尺寸 `tile_size` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort_api.py#L43)

<a id="rule-23a76583ff3b1"></a> `test_block_radix_sort`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort_api.py#L19)

<a id="rule-a019bdb207527"></a> `test_block_radix_sort`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort_api.py#L20)

<a id="rule-0f51c22d54933"></a> `test_block_radix_sort_descending`。tile 配置 `items_per_tile` 取 `num_threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L48)

<a id="rule-ec0aea49a57ad"></a> `test_block_radix_sort_descending`。尺寸 `tile_size` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort_api.py#L80)

<a id="rule-fb38b81fcf27f"></a> `test_block_radix_sort_descending`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort_api.py#L56)

<a id="rule-c00765c248dcb"></a> `test_block_radix_sort_descending`。线程数 `num_threads_per_block` 取 `threads_per_block if type(threads_per_block) is int else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L25)

<a id="rule-e2d69739ff3d2"></a> `test_block_radix_sort_descending`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort_api.py#L57)

<a id="rule-f1d231f98a95c"></a> `test_block_radix_sort_mangling`。tile 配置 `items_per_tile` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L151)

<a id="rule-c84b5105044fd"></a> `test_block_radix_sort_mangling`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L150)

<a id="rule-1c325d8ce2bfd"></a> `test_block_radix_sort_mangling`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L149)

<a id="rule-b739303358b9b"></a> `test_block_radix_sort_overloads_work`。tile 配置 `items_per_tile` 取 `threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L116)

<a id="rule-3026a22835900"></a> `test_block_radix_sort_overloads_work`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L115)

<a id="rule-20fca061ad041"></a> `test_block_radix_sort_overloads_work`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_radix_sort.py#L114)

<a id="rule-bb8b7a7c432da"></a> `test_block_reduction`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce_api.py#L22)

<a id="rule-821a938f90d21"></a> `test_block_reduction_array_global`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L329)

<a id="rule-94dc1a89fc7f0"></a> `test_block_reduction_array_local`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L265)

<a id="rule-da5b63ddb6308"></a> `test_block_reduction_of_integral_type`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L163)

<a id="rule-7e8e406b78415"></a> `test_block_reduction_of_user_defined_type`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L100)

<a id="rule-cb2ac17f97281"></a> `test_block_reduction_of_user_defined_type_without_temp_storage`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L39)

<a id="rule-40f2ad4c73b64"></a> `test_block_reduction_valid`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L212)

<a id="rule-5863fbf5ec23b"></a> `test_block_scale_interleave`。几何形状 `expected_shape` 取 `(padded_row, padded_col // sf_vec_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L264)

<a id="rule-7ae9b69840cc0"></a> `test_block_scale_interleave`。几何形状 `scale_shape` 取 `(m, n // sf_vec_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L247)

<a id="rule-cd8b6c76e2a70"></a> `test_block_scan_known_ops`。线程数 `num_threads` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L764)

<a id="rule-5a23627177a63"></a> `test_block_scan_user_defined_type`。数量 `num_elements` 取 `num_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L338)

<a id="rule-9f5ebec7a9aa1"></a> `test_block_scan_user_defined_type`。线程数 `num_threads` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L333)

<a id="rule-949829599cac2"></a> `test_block_scan_with_callable`。线程数 `num_threads` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L490)

<a id="rule-85b07307b0aa5"></a> `test_block_scan_with_prefix_op_multi_items`。线程数 `num_threads` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L665)

<a id="rule-f815fb19088c7"></a> `test_block_store`。tile 配置 `items_per_tile` 取 `num_threads_per_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_store.py#L62)

<a id="rule-faad93e37d09a"></a> `test_block_store`。线程数 `num_threads_per_block` 取 `threads_per_block if type(threads_per_block) is int else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_store.py#L36)

<a id="rule-aeadd1af452a6"></a> `test_block_sum`。tile 配置 `items_per_tile` 取 `num_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L153)

<a id="rule-b3823185d012d"></a> `test_block_sum`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L384)

<a id="rule-b2ed72aa21950"></a> `test_block_sum`。线程数 `num_threads` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L112)

<a id="rule-82dce85ec6b3b"></a> `test_block_sum`。线程数 `threads_per_block` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce_api.py#L46)

<a id="rule-e6d1c907bf647"></a> `test_block_sum_array_global`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L538)

<a id="rule-1cadc8fedb36b"></a> `test_block_sum_array_local`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L480)

<a id="rule-1168fcd1d1b23"></a> `test_block_sum_prefix_op`。tile 配置 `tile_items` 取 `num_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L195)

<a id="rule-9a53fed4f2792"></a> `test_block_sum_prefix_op`。数量 `num_elements` 取 `segment_size * num_segments`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L198)

<a id="rule-1e40953f90ad1"></a> `test_block_sum_prefix_op`。线程数 `num_threads` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L186)

<a id="rule-b5bda057060e0"></a> `test_block_sum_prefix_op.kernel`。tile 配置 `tile_offset` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L228)

<a id="rule-c7756be735503"></a> `test_block_sum_prefix_op.kernel`。分支 `非（item_offset < segment_size）`。线程布局 `thread_in[item]` 取 `0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_scan.py#L236)

<a id="rule-53db3cd6f41ee"></a> `test_block_sum_valid`。线程数 `num_threads_per_block` 取 `threads_per_block if isinstance(threads_per_block, int) else reduce(mul, threads_per_block)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_reduce.py#L430)

<a id="rule-ee4bf3b90b7b5"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。块配置 `block_mask_u8` 取 `None`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L179)

<a id="rule-1df292bb5aa11"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。块配置 `block_mask` 取 `None`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L178)

<a id="rule-211e1d38b2bd8"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。块配置 `block_size` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L133)

<a id="rule-d6fd646a8f2a0"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。块配置 `kvcache_blocks` 取 `(seqlens_kvcache + block_size - 1) // block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L156)

<a id="rule-d26e4e408d88f"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。块配置 `max_num_blocks` 取 `num_batch * ((num_seq + block_size - 1) // block_size) * 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L155)

<a id="rule-dc62a3bb4f475"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。缩放项 `kscale` 取 `torch.rand(1, dtype=torch.float32, device=device) + 0.5`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L147)

<a id="rule-036d85c132a30"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。缩放项 `qscale` 取 `torch.abs(torch.randn(num_batch, num_head_q, num_seq_q_pad, dtype=torch.float32, device=device)) / 10`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L141)

<a id="rule-02cf6b8fcd957"></a> `test_blocksparse_qpertoken_perhead_kvpertensor_fp8`。分支 `skip_ratio > 0`。tile 配置 `ntiles` 取 `(num_seq + BSA_BLOCK - 1) // BSA_BLOCK`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_blocksparse_qpertoken_perhead_kvpertensor_fp8.py#L181)

<a id="rule-353a9a2371f79"></a> `test_checkpoint_correctness`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L736)

<a id="rule-014747d06e05b"></a> `test_checkpoint_noop`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L767)

<a id="rule-949f3642b5c78"></a> `test_checkpointing_philox_rounding_unbiased`。分支 `非（is_quantized）`。缩放项 `scales_rounded` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3603)

<a id="rule-47c529ff6930c"></a> `test_checkpointing_ssu_determinism_across_launches`。缩放项 `scale_w` 取 `state_scale0.clone() if state_scale0 is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4730)

<a id="rule-6b8085bf25b0b"></a> `test_checkpointing_ssu_determinism_across_launches`。分支 `is_quantized`。缩放项 `encode_scale` 取 `quant_max / amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4676)

<a id="rule-6bf344abad795"></a> `test_checkpointing_ssu_determinism_across_launches`。分支 `非（is_quantized）`。缩放项 `state_scale0` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4685)

<a id="rule-3f72ff648f777"></a> `test_checkpointing_ssu_int8_smoke`。缩放项 `state_scale` 取 `torch.rand(cache_size, nheads, head_dim, device=device, dtype=torch.float32) * 0.1 + 0.01`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1611)

<a id="rule-e357831a8fed5"></a> `test_checkpointing_ssu_noncontig`。缩放项 `state_scale_ref` 取 `state0_scale.clone() if is_quantized else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4435)

<a id="rule-a6e9d7ac3477f"></a> `test_checkpointing_ssu_noncontig`。缩放项 `state_scale_test` 取 `state0_scale.clone() if is_quantized else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4506)

<a id="rule-341cdf5f8b299"></a> `test_checkpointing_ssu_noncontig`。分支 `非（is_quantized）`。缩放项 `state0_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4362)

<a id="rule-612735e3c529e"></a> `test_checkpointing_state_update`。缩放项 `test_scales` 取 `state0_scales.clone() if is_quantized else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3174)

<a id="rule-f1c29b192ef03"></a> `test_checkpointing_state_update`。分支 `非（is_quantized）`。缩放项 `state0_scales` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3055)

<a id="rule-eda873c1910eb"></a> `test_checkpointing_state_update_philox`。缩放项 `scales_no_round` 取 `state0_scales.clone() if is_quantized else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3447)

<a id="rule-ce9a2652ba911"></a> `test_checkpointing_state_update_philox`。缩放项 `scales_rounded` 取 `state0_scales.clone() if is_quantized else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3464)

<a id="rule-acd15b7eae2c5"></a> `test_checkpointing_state_update_philox`。分支 `非（is_quantized）`。缩放项 `state0_scales` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3416)

<a id="rule-2c09fb9b9c10b"></a> `test_choose_one_different_infer_tokens_same_bucket_get_same_cached_tactic.fake_profile`。分支 `num_tokens < bucket_start`。tile 配置 `target_tile_n` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L433)

<a id="rule-62650598d90ee"></a> `test_choose_one_different_infer_tokens_same_bucket_get_same_cached_tactic.fake_profile`。分支 `非（num_tokens < bucket_start）；bucket_start <= num_tokens < bucket_end`。tile 配置 `target_tile_n` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L435)

<a id="rule-d583d9e0ff1a6"></a> `test_choose_one_different_infer_tokens_same_bucket_get_same_cached_tactic.fake_profile`。分支 `非（num_tokens < bucket_start）；非（bucket_start <= num_tokens < bucket_end）`。tile 配置 `target_tile_n` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L437)

<a id="rule-c10b6856a16fc"></a> `test_chunked_prefill`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L559)

<a id="rule-bc5705f89aafc"></a> `test_complex64_mlir_type_is_f64`。寄存器项 `ctx.allow_unregistered_dialects` 取 `True`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L503)

<a id="rule-b30421c2f7f9a"></a> `test_correctness_dpsk_fp8_fused_moe`。分支 `use_shuffled_weight`。tile 配置 `epilogue_tile_m` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L686)

<a id="rule-ac48d62d0e872"></a> `test_correctness_dpsk_fp8_fused_moe`。分支 `use_shuffled_weight；weight_layout == WeightLayout.BlockMajorK`。块配置 `block_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L703)

<a id="rule-a1605b17ae769"></a> `test_cp_delta_rule_e2e`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L842)

<a id="rule-4c070b83dd7d4"></a> `test_cp_delta_rule_e2e_with_initial_state`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L769)

<a id="rule-23d9357fcc6d1"></a> `test_cp_delta_rule_kernel_chain_long_small_bh_matches_non_cp_prefill`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L731)

<a id="rule-bd3dd097eee3f"></a> `test_cp_delta_rule_mn_precompute`。块配置 `block_size` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L290)

<a id="rule-c368b1ebe2c6c"></a> `test_cp_delta_rule_mn_precompute`。块配置 `num_t_blocks` 取 `(chunk_end - chunk_offset + block_size - 1) // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L336)

<a id="rule-d3ce3b9d66da5"></a> `test_cp_delta_rule_mn_precompute`。块配置 `t_block_offset` 取 `chunk_idx * (cp_chunk_len // block_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L337)

<a id="rule-f4f484026e288"></a> `test_cp_delta_rule_prefill_varlen_matches_non_cp_prefill`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L511)

<a id="rule-7c87a64f9c174"></a> `test_cp_delta_rule_prefill_varlen_matches_non_cp_prefill_unequal_heads`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L621)

<a id="rule-778bdd5ed31fc"></a> `test_cp_delta_rule_public_wrapper_matches_non_cp_prefill`。缩放项 `scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L938)

<a id="rule-2aedba0b660d5"></a> `test_cross_entropy_loss`。缩放项 `x_pt_scaled` 取 `x_pt.float() * logit_scale if logit_scale != 1.0 else x_pt.float()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L70)

<a id="rule-c7b436a859668"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。分支 `kv_layout == 'HND'`。几何形状 `kv_shape` 取 `[total_num_pages, 2, num_kv_heads, page_size, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L536)

<a id="rule-6848c9ae01b09"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。分支 `非（kv_layout == 'HND'）`。几何形状 `kv_shape` 取 `[total_num_pages, 2, page_size, num_kv_heads, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L538)

<a id="rule-262ccea2ed7f7"></a> `test_cudnn_batch_decode_reference_correctness`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_cudnn_batch_decode_reference_correctness.py#L67)

<a id="rule-dff386deedd03"></a> `test_cudnn_batch_prefill_reference_correctness`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_cudnn_batch_prefill_reference_correctness.py#L67)

<a id="rule-8d920adc0ad0f"></a> `test_cudnn_decode`。几何形状 `kv_cache_shape` 取 `(total_num_pages, 2, num_kv_heads, page_size, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_decode.py#L41)

<a id="rule-dfd4260bc03ab"></a> `test_cudnn_prefill`。几何形状 `kv_cache_shape` 取 `(total_num_pages, 2, num_kv_heads, page_size, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L62)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
