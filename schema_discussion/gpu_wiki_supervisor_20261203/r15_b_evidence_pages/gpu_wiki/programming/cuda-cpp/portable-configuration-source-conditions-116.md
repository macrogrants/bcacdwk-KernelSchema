# PORTABLE · 内核配置如何取值（116）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f714f846a54e2"></a> `params_t`。尺寸 `tile_size` 取 `logical_warp_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L213)

<a id="rule-b2ba136fc9012"></a> `params_t`。尺寸 `tile_size` 取 `logical_warp_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L168)

<a id="rule-316df58c1f3bb"></a> `params_t`。尺寸 `tile_size` 取 `threads_in_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_adjacent_difference.cu#L328)

<a id="rule-691da0bf7834f"></a> `params_t`。尺寸 `tile_size` 取 `threads_in_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L369)

<a id="rule-1cbdc4c9c70f3"></a> `params_t`。尺寸 `tile_size` 取 `threads_in_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L390)

<a id="rule-cf889b264132d"></a> `params_t`。尺寸 `tile_size` 取 `total_warps * logical_warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L341)

<a id="rule-0077d04730c1c"></a> `params_t`。尺寸 `tile_size` 取 `total_warps * logical_warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L189)

<a id="rule-3a348024142af"></a> `params_t`。尺寸 `tile_size` 取 `total_warps * logical_warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L262)

<a id="rule-0976117df5e49"></a> `params_t`。数量 `num_samples` 取 `threads_in_block * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_histogram.cu#L66)

<a id="rule-6165ab4823304"></a> `params_t`。线程布局 `decoded_items_per_thread` 取 `DecodedItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L467)

<a id="rule-f794149f892ef"></a> `params_t`。线程布局 `items_per_thread` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L262)

<a id="rule-20bcda3fef124"></a> `params_t`。线程布局 `items_per_thread` 取 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L290)

<a id="rule-fbb558209f9fd"></a> `params_t`。线程布局 `items_per_thread` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_adjacent_difference.cu#L326)

<a id="rule-a6c396a10cd64"></a> `params_t`。线程布局 `items_per_thread` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L321)

<a id="rule-7e23a7e1c6487"></a> `params_t`。线程布局 `items_per_thread` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L363)

<a id="rule-a9b6dd171ee08"></a> `params_t`。线程布局 `items_per_thread` 取 `2`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L388)

<a id="rule-e98c8c9f7c424"></a> `params_t`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L439)

<a id="rule-426e909bb5f6a"></a> `params_t`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L463)

<a id="rule-1a88fa9cb3208"></a> `params_t`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L487)

<a id="rule-a3dad1b5e28a3"></a> `params_t`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L517)

<a id="rule-faa0c19d628f4"></a> `params_t`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L545)

<a id="rule-8afdcaf1a71f8"></a> `params_t`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L583)

<a id="rule-f4612e68a7679"></a> `params_t`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L621)

<a id="rule-2dce11e86a05c"></a> `params_t`。线程布局 `items_per_thread` 取 `3`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L663)

<a id="rule-6fc2ff961a0b4"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L176)

<a id="rule-9c4c8ed137b37"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L189)

<a id="rule-29d71e92e6261"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L230)

<a id="rule-b09703e95b43f"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L242)

<a id="rule-78fcc3c9c32c0"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L214)

<a id="rule-f41e9cd072a1f"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L235)

<a id="rule-80035dfa232ab"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_adjacent_difference.cu#L214)

<a id="rule-32df48d2fccff"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_histogram.cu#L63)

<a id="rule-ae803b5271f18"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L119)

<a id="rule-d130c1e794a65"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L199)

<a id="rule-44b58ea164ee7"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L179)

<a id="rule-5cb7e6f8de7f5"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L130)

<a id="rule-169469538ea94"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L176)

<a id="rule-31074a0219cb7"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L133)

<a id="rule-75a02c44c0ec8"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange_shfl.cu#L19)

<a id="rule-fc57db6c63794"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L54)

<a id="rule-ccfcb4c9d2c37"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L57)

<a id="rule-e1b1116399834"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange_smem.cu#L35)

<a id="rule-aed91b01be16a"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L210)

<a id="rule-78d8d03bf8b64"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L373)

<a id="rule-d6d78d684a633"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L165)

<a id="rule-0ab3e5ace0b70"></a> `params_t`。线程布局 `items_per_thread` 取 `c2h::get<3, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L386)

<a id="rule-b09eb0b9d252f"></a> `params_t`。线程布局 `runs_per_thread` 取 `RunsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L466)

<a id="rule-983eb48456d67"></a> `params_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::logical_warp_threads - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L413)

<a id="rule-2a04c7bf1392c"></a> `params_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::logical_warp_threads - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L478)

<a id="rule-0441a2d73470b"></a> `params_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::logical_warp_threads - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L557)

<a id="rule-a72c4debf780a"></a> `params_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::threads_in_block - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L261)

<a id="rule-0171c1656db46"></a> `params_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, params::threads_in_block - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L309)

<a id="rule-a352ec8926155"></a> `params_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, threads_in_block - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L498)

<a id="rule-3f9b284a611f1"></a> `params_t`。线程布局 `target_thread_id` 取 `GENERATE_COPY(take(2, random(0, threads_in_block - 1)))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L638)

<a id="rule-06612165af344"></a> `params_t`。线程数 `cmake_threads_in_block` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L366)

<a id="rule-8d8b9a26939fc"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<0, TestType>()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L583)

<a id="rule-61544b8a13ba3"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<0, TestType>()`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L633)

<a id="rule-ad8ae0f492833"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange_shfl.cu#L18)

<a id="rule-2d60e20fdc8d2"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange_smem.cu#L34)

<a id="rule-3838b33f7fb5b"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L209)

<a id="rule-c13f3ebb594b8"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L372)

<a id="rule-f4087c8e0ea0a"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L338)

<a id="rule-20e532c71c647"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L186)

<a id="rule-24537d44bbd87"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_store.cu#L164)

<a id="rule-314d6c99dfe31"></a> `params_t`。线程数 `logical_warp_threads` 取 `c2h::get<1, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L260)

<a id="rule-69f8cfcd10472"></a> `params_t`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L177)

<a id="rule-8e1be735c5ee3"></a> `params_t`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L190)

<a id="rule-dc8d4211ae1c7"></a> `params_t`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L231)

<a id="rule-a935426cebf5c"></a> `params_t`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L243)

<a id="rule-8b603275b27ad"></a> `params_t`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L215)

<a id="rule-0ad08e0e41964"></a> `params_t`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L236)

<a id="rule-c19becae4b7a7"></a> `params_t`。线程数 `threads_in_block` 取 `block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L491)

<a id="rule-bdb5d39280a5d"></a> `params_t`。线程数 `threads_in_block` 取 `block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L521)

<a id="rule-9d2abfea8c6d5"></a> `params_t`。线程数 `threads_in_block` 取 `block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L549)

<a id="rule-34c8e380a8536"></a> `params_t`。线程数 `threads_in_block` 取 `block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L587)

<a id="rule-19781ee9581fa"></a> `params_t`。线程数 `threads_in_block` 取 `block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L625)

<a id="rule-4bbd7b2dceccd"></a> `params_t`。线程数 `threads_in_block` 取 `block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L667)

<a id="rule-a2a896ed9c62e"></a> `params_t`。线程数 `threads_in_block` 取 `block_dim_x * block_dim_y * block_dim_z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L180)

<a id="rule-c7acc9073e080"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_adjacent_difference.cu#L327)

<a id="rule-e1918ea2bb301"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L322)

<a id="rule-cd1b06a26f96c"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L389)

<a id="rule-295a11517e626"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_adjacent_difference.cu#L215)

<a id="rule-2f72d3c4716f9"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_histogram.cu#L64)

<a id="rule-a4e494c27e9b2"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L120)

<a id="rule-8211665b33014"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L200)

<a id="rule-5b1bc19d11e5a"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L180)

<a id="rule-bb1693c09a09e"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<2, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L134)

<a id="rule-c1d314e2deab2"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<3, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L55)

<a id="rule-9719a8cbbc66f"></a> `params_t`。线程数 `threads_in_block` 取 `c2h::get<3, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L58)

<a id="rule-3b989ffdeb224"></a> `params_t`。线程数 `threads_in_block` 取 `cmake_threads_in_block < 256 ? 512 : 1024`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L367)

<a id="rule-bc2a6050f40ce"></a> `params_t`。分支 `编译分支 IPT == 1`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L212)

<a id="rule-9a2fdf3bf7a4a"></a> `params_t`。分支 `编译分支 IPT == 1`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L262)

<a id="rule-1a0886e23c222"></a> `params_t`。分支 `编译分支 IPT == 1`。尺寸 `tile_size` 取 `items_per_thread * threads_in_block`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L260)

<a id="rule-bacca0ac7b5d8"></a> `params_t`。分支 `编译分支 IPT == 1`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L210)

<a id="rule-5ce28fb39653b"></a> `params_t`。分支 `编译分支 IPT == 1`。线程布局 `items_per_thread` 取 `4`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L260)

<a id="rule-fb6f7f9d12ebe"></a> `params_t`。分支 `编译分支 IPT == 1`。线程布局 `items_per_thread` 取 `c2h::get<0, TestType>::value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L257)

<a id="rule-c8d1521ca28c0"></a> `params_t`。分支 `编译分支 IPT == 1`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L211)

<a id="rule-9d513215694bd"></a> `params_t`。分支 `编译分支 IPT == 1`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L261)

<a id="rule-f9c1ac1a08cf5"></a> `params_t`。分支 `编译分支 IPT == 1`。线程数 `threads_in_block` 取 `64`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L259)

<a id="rule-b6b97c803ccc9"></a> `parse_args`。分支 `args.generate_repro_command`。MMA 组织 `args.repro_command` 取 `'python3 flashinfer_benchmark.py ' + ' '.join(line)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/flashinfer_benchmark.py#L284)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
