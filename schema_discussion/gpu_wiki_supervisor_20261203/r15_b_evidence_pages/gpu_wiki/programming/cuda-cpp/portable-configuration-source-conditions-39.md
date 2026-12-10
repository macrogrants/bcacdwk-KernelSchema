# PORTABLE · 内核配置如何取值（39）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c7ce0eeecae90"></a> `AgentRadixSortHistogramPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_histogram.cuh#L42)

<a id="rule-a6c364a7cdbc1"></a> `AgentRadixSortOnesweep`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L136)

<a id="rule-21771e938b7e6"></a> `AgentRadixSortOnesweep`。warp 数 `BLOCK_WARPS` 取 `BLOCK_THREADS / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L142)

<a id="rule-d268e2306d131"></a> `AgentRadixSortOnesweep`。warp 配置 `WARP_MASK` 取 `~0`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L143)

<a id="rule-22a256beb30d3"></a> `AgentRadixSortOnesweep`。线程布局 `BINS_PER_THREAD` 取 `(RADIX_DIGITS + BLOCK_THREADS - 1) / BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L139)

<a id="rule-bb01a3bdbd018"></a> `AgentRadixSortOnesweep`。线程布局 `ITEMS_PER_THREAD` 取 `AgentRadixSortOnesweepPolicy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L132)

<a id="rule-8638de30633c8"></a> `AgentRadixSortOnesweep`。线程数 `BLOCK_THREADS` 取 `AgentRadixSortOnesweepPolicy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L134)

<a id="rule-5e72c8ddf3831"></a> `AgentRadixSortOnesweep`。线程数 `WARP_THREADS` 取 `warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_onesweep.cuh#L141)

<a id="rule-fce44c2d607ed"></a> `AgentRadixSortUpsweep`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * KEYS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_upsweep.cuh#L149)

<a id="rule-8f2b682253a90"></a> `AgentRadixSortUpsweep`。warp 数 `WARPS` 取 `(BLOCK_THREADS + WARP_THREADS - 1) / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_upsweep.cuh#L147)

<a id="rule-ce15654317d1b"></a> `AgentRadixSortUpsweep`。warp 配置 `LANES_PER_WARP` 取 `::cuda::std::max(1, (COUNTER_LANES + WARPS - 1) / WARPS)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_upsweep.cuh#L164)

<a id="rule-39d050361be96"></a> `AgentRadixSortUpsweep`。线程布局 `KEYS_PER_THREAD` 取 `AgentRadixSortUpsweepPolicy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_upsweep.cuh#L141)

<a id="rule-011a4f5700a4f"></a> `AgentRadixSortUpsweep`。线程数 `BLOCK_THREADS` 取 `AgentRadixSortUpsweepPolicy::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_upsweep.cuh#L140)

<a id="rule-cf06765975e42"></a> `AgentRadixSortUpsweep`。线程数 `LOG_WARP_THREADS` 取 `log2_warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_upsweep.cuh#L145)

<a id="rule-669412cd39d49"></a> `AgentRadixSortUpsweep`。线程数 `WARP_THREADS` 取 `1 << LOG_WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_radix_sort_upsweep.cuh#L146)

<a id="rule-6be621380c43b"></a> `AgentReduceByKey`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce_by_key.cuh#L202)

<a id="rule-9d6b948cc7815"></a> `AgentReduceByKey`。流配置 `is_streaming_invocation` 取 `!::cuda::std::is_same_v<StreamingContextT, NullType>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce_by_key.cuh#L144)

<a id="rule-9ebf48d1d7584"></a> `AgentReduceByKey`。线程布局 `ITEMS_PER_THREAD` 取 `AgentReduceByKeyPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce_by_key.cuh#L201)

<a id="rule-ea3e728e91b71"></a> `AgentReduceByKey`。线程数 `BLOCK_THREADS` 取 `AgentReduceByKeyPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce_by_key.cuh#L200)

<a id="rule-728eb0688a028"></a> `AgentReduceImpl`。tile 配置 `TILE_ITEMS` 取 `NumThreads * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce.cuh#L206)

<a id="rule-fbba70203f5f1"></a> `AgentReduceImpl`。线程布局 `ITEMS_PER_THREAD` 取 `AgentReducePolicy::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce.cuh#L205)

<a id="rule-397cbb6dbb2b8"></a> `AgentRle`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L171)

<a id="rule-486bc3ca7120e"></a> `AgentRle`。warp 数 `ACTIVE_EXCHANGE_WARPS` 取 `(STORE_WARP_TIME_SLICING) ? 1 : WARPS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L181)

<a id="rule-de111b1f5c884"></a> `AgentRle`。warp 数 `WARPS` 取 `(BLOCK_THREADS + WARP_THREADS - 1) / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L172)

<a id="rule-7b9f102008809"></a> `AgentRle`。warp 配置 `STORE_WARP_TIME_SLICING` 取 `AgentRlePolicyT::STORE_WARP_TIME_SLICING`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L180)

<a id="rule-e577f5ece7dd0"></a> `AgentRle`。warp 配置 `WARP_ITEMS` 取 `WARP_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L170)

<a id="rule-76f326b36430b"></a> `AgentRle`。流配置 `is_streaming_invocation` 取 `!::cuda::std::is_same_v<StreamingContextT, NullType>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L148)

<a id="rule-a8e3a4eafc6fd"></a> `AgentRle`。线程布局 `ITEMS_PER_THREAD` 取 `AgentRlePolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L169)

<a id="rule-889af67f09a46"></a> `AgentRle`。线程数 `BLOCK_THREADS` 取 `AgentRlePolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L168)

<a id="rule-503c83ffd6177"></a> `AgentRle`。线程数 `WARP_THREADS` 取 `warp_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L167)

<a id="rule-77108854ed81a"></a> `AgentScan`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan.cuh#L181)

<a id="rule-a47c2effc9419"></a> `AgentScan`。线程布局 `ITEMS_PER_THREAD` 取 `AgentScanPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan.cuh#L180)

<a id="rule-cdc4718e82b1d"></a> `AgentScan`。线程数 `BLOCK_THREADS` 取 `AgentScanPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan.cuh#L179)

<a id="rule-d800f504af724"></a> `AgentScanByKey`。tile 配置 `ITEMS_PER_TILE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L135)

<a id="rule-d505d29517f9f"></a> `AgentScanByKey`。线程布局 `ITEMS_PER_THREAD` 取 `AgentScanByKeyPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L134)

<a id="rule-1a5adbf418c86"></a> `AgentScanByKey`。线程数 `BLOCK_THREADS` 取 `AgentScanByKeyPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L133)

<a id="rule-651317fc729bb"></a> `AgentSegmentedRadixSort::namespace detail::radix_sort`。线程布局 `BINS_TRACKED_PER_THREAD` 取 `BlockDownsweepT::BINS_TRACKED_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_radix_sort.cuh#L70)

<a id="rule-3fe4cf0657905"></a> `AgentSegmentedRadixSort::namespace detail::radix_sort`。线程布局 `ITEMS_PER_THREAD` 取 `SegmentedPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_radix_sort.cuh#L55)

<a id="rule-ef1debf663882"></a> `AgentSegmentedRadixSort::namespace detail::radix_sort`。线程数 `BLOCK_THREADS` 取 `SegmentedPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_radix_sort.cuh#L56)

<a id="rule-ae537bcba9565"></a> `AgentSubWarpMergeSortPolicy`。tile 配置 `ITEMS_PER_TILE` 取 `WARP_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L38)

<a id="rule-ed1da0b6f2397"></a> `AgentSubWarpMergeSortPolicy`。块配置 `SEGMENTS_PER_BLOCK` 取 `BLOCK_THREADS / WARP_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L39)

<a id="rule-410a708689f10"></a> `AgentSubWarpMergeSortPolicy`。线程布局 `ITEMS_PER_THREAD` 取 `ItemsPerThreadArg`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L37)

<a id="rule-a18a552eec1bb"></a> `AgentSubWarpMergeSortPolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreadsArg`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L35)

<a id="rule-8587f912e3680"></a> `AgentSubWarpMergeSortPolicy`。线程数 `WARP_THREADS` 取 `WarpThreadsArg`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L36)

<a id="rule-1bbe62aa55e5b"></a> `AgentTestBlockRunLengthDecode`。块配置 `RUNS_PER_BLOCK` 取 `RUNS_PER_THREAD * BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L50)

<a id="rule-782fbc24a1a1f"></a> `AgentTestBlockRunLengthDecode`。线程数 `BLOCK_THREADS` 取 `BLOCK_DIM_X * BLOCK_DIM_Y * BLOCK_DIM_Z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L49)

<a id="rule-0f11d2634e0c8"></a> `AgentThreeWayPartition`。tile 配置 `TILE_ITEMS` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L185)

<a id="rule-9450ada7eaea3"></a> `AgentThreeWayPartition`。线程布局 `ITEMS_PER_THREAD` 取 `PolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L184)

<a id="rule-4f06f0333522a"></a> `AgentThreeWayPartition`。线程数 `BLOCK_THREADS` 取 `PolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L183)

<a id="rule-cbf670e1ae42d"></a> `AgentTopK::namespace detail::topk`。tile 配置 `tile_items` 取 `block_threads * items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L186)

<a id="rule-51444c89e33b7"></a> `AgentTopK::namespace detail::topk`。线程布局 `bins_per_thread` 取 `::cuda::ceil_div(num_buckets, block_threads)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L190)

<a id="rule-8c2088ef18721"></a> `AgentTopK::namespace detail::topk`。线程布局 `items_per_thread` 取 `AgentTopKPolicyT::items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L184)

<a id="rule-19f9e7ce3664a"></a> `AgentTopK::namespace detail::topk`。线程数 `block_threads` 取 `AgentTopKPolicyT::block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L183)

<a id="rule-cd223bb44a05d"></a> `AgentTopKPolicy::namespace detail::topk`。线程布局 `items_per_thread` 取 `ItemsPerThread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L52)

<a id="rule-124c3cc148537"></a> `AgentTopKPolicy::namespace detail::topk`。线程数 `block_threads` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L51)

<a id="rule-672ba22feb824"></a> `AgentUniqueByKey`。tile 配置 `ITEMS_PER_TILE` 取 `BLOCK_THREADS * ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L135)

<a id="rule-8065744f8ed1e"></a> `AgentUniqueByKey`。线程布局 `ITEMS_PER_THREAD` 取 `AgentUniqueByKeyPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L134)

<a id="rule-808f92d10efc3"></a> `AgentUniqueByKey`。线程数 `BLOCK_THREADS` 取 `AgentUniqueByKeyPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L133)

<a id="rule-06226c5f07f95"></a> `AgentWarpReducePolicy`。线程数 `BLOCK_THREADS` 取 `BlockThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce.cuh#L115)

<a id="rule-9ba0e513d313d"></a> `AgentWarpReducePolicy`。线程数 `WARP_THREADS` 取 `WarpThreads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_reduce.cuh#L109)

<a id="rule-b36de6ce57b6e"></a> `Algorithm.__init__`。对齐要求 `self._temp_storage_alignment` 取 `None`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/_types.py#L561)

<a id="rule-823ccc038c812"></a> `AllReduceFusionPattern`。参与组或分组 `kARResidualRMSNormOutPerTokenGroupFP8PackedQuant` 取 `9`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L93)

<a id="rule-b975bf1f08888"></a> `AllReduceFusionPattern`。参与组或分组 `kARResidualRMSNormPerTokenGroupFP8PackedQuant` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_ar.py#L91)

<a id="rule-3bc7dba677f6f"></a> `AllToAllChannelCommunicatorBase`。参与组或分组 `GROUP_COUNT_PER_BLOCK` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L64)

<a id="rule-f391e30a968c7"></a> `AllToAllChannelCommunicatorBase`。参与组或分组 `WARP_PER_GROUP` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L67)

<a id="rule-fb14f296f11cb"></a> `AllToAllChannelCommunicatorBase`。线程布局 `U64_DATA_REG_PER_THREAD` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L68)

<a id="rule-aba5e2a8f91db"></a> `AlphaProcessor`。缩放项 `CUMPROD_SCALE` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/alpha.py#L12)

<a id="rule-d504f1c6c013e"></a> `AlphaProcessor.run`。warp 大小 `WARP_SIZE` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/alpha.py#L23)

<a id="rule-299cd693d3ae7"></a> `AlphaProcessor.run`。分支 `非（cutlass.const_expr(channel2_neg_end_rcp)）`。缩放项 `vecs_32[lane_id, i, AlphaProcessor.CUMPROD_SCALE]` 取 `cumprod * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/alpha.py#L59)

<a id="rule-e85680b137a88"></a> `AmpereUnpredicatedFprop`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L91)

<a id="rule-5fe4b77091142"></a> `AmpereUnpredicatedFprop`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L91)

<a id="rule-1ef602ee48556"></a> `AmpereUnpredicatedFprop`。流水级数 `Stages` 取 `PIPE::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L79)

<a id="rule-32ff8fdeca564"></a> `AmpereUnpredicatedFprop`。流水级数 `Stages` 取 `PIPE::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L79)

<a id="rule-7ae54c3e77bdf"></a> `AmpereUnpredicatedFprop`。线程数 `MaxThreadsPerBlock` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L90)

<a id="rule-a1dfab5e8de7a"></a> `AmpereUnpredicatedFprop`。线程数 `MaxThreadsPerBlock` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L90)

<a id="rule-b7f3e2c3b7078"></a> `ArchOptions.__init__`。坐标布局 `layout_comb` 取 `(op.A.layout, op.B.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L330)

<a id="rule-d86298174eda1"></a> `ArchOptions.__init__`。坐标布局 `layout_comb` 取 `(op.A.layout, op.B.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L316)

<a id="rule-2bdd0dd7c4a96"></a> `ArchOptions.__init__`。坐标布局 `layout_comb` 取 `(op.A.layout, op.B.layout)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L316)

<a id="rule-2f9aa4be5ae11"></a> `ArchOptions.__init__`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L401)

<a id="rule-c8c260ba7ec7d"></a> `ArchOptions.__init__`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L387)

<a id="rule-6b9cdcb0d43e3"></a> `ArchOptions.__init__`。对齐要求 `alignment` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L387)

<a id="rule-12b68c8024d5d"></a> `ArchOptions.__init__`。分支 `非（operation_kind == cutlass_library.OperationKind.Gemm）；operation_kind == cutlass_library.OperationKind.Conv2d`。坐标布局 `layouts` 取 `[(cutlass_library.LayoutType.TensorNHWC, cutlass_library.LayoutType.TensorNHWC)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L395)

<a id="rule-18b713d123c2c"></a> `ArchOptions.__init__`。分支 `非（operation_kind == cutlass_library.OperationKind.Gemm）；operation_kind == cutlass_library.OperationKind.Conv2d`。坐标布局 `layouts` 取 `[(cutlass_library.LayoutType.TensorNHWC, cutlass_library.LayoutType.TensorNHWC)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L381)

<a id="rule-ad06f9edc17e0"></a> `ArchOptions.__init__`。分支 `非（operation_kind == cutlass_library.OperationKind.Gemm）；operation_kind == cutlass_library.OperationKind.Conv2d`。坐标布局 `layouts` 取 `[(cutlass_library.LayoutType.TensorNHWC, cutlass_library.LayoutType.TensorNHWC)]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L381)

<a id="rule-0ff7bad1ee4f3"></a> `ArchOptions.operations`。坐标布局 `layout_comb` 取 `(layout_a, layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L551)

<a id="rule-bd799fed9978e"></a> `ArchOptions.operations`。坐标布局 `layout_comb` 取 `(layout_a, layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L537)

<a id="rule-108dbd077263c"></a> `ArchOptions.operations`。坐标布局 `layout_comb` 取 `(layout_a, layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L537)

<a id="rule-7c43dc68e2b27"></a> `ArchOptions.supporting_opclasses`。坐标布局 `layout_comb` 取 `(layout_a, layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/library_defaults.py#L512)

<a id="rule-f8c909c1a638f"></a> `ArchOptions.supporting_opclasses`。坐标布局 `layout_comb` 取 `(layout_a, layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/library_defaults.py#L498)

<a id="rule-1b4ef57e6b272"></a> `ArchOptions.supporting_opclasses`。坐标布局 `layout_comb` 取 `(layout_a, layout_b)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/library_defaults.py#L498)

<a id="rule-f4e3bd0818527"></a> `AttentionBackwardKernel`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L273)

<a id="rule-2e0446fb50e76"></a> `AttentionBackwardKernel`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L273)

<a id="rule-11e95961afae0"></a> `AttentionBackwardKernel`。块配置 `kBlockSizeI` 取 `kBlockSizeI_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L267)

<a id="rule-ff2481db3dc6d"></a> `AttentionBackwardKernel`。块配置 `kBlockSizeI` 取 `kBlockSizeI_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L267)

<a id="rule-a52398e01d4fb"></a> `AttentionBackwardKernel`。块配置 `kBlockSizeJ` 取 `kBlockSizeJ_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L268)

<a id="rule-c05b413319c82"></a> `AttentionBackwardKernel`。块配置 `kBlockSizeJ` 取 `kBlockSizeJ_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L268)

<a id="rule-840d6c35e29d8"></a> `AttentionBackwardKernel`。对齐要求 `kMinimumAlignment` 取 `GemmType::kMinimumAlignment`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L320)

<a id="rule-74c7497b0dcfb"></a> `AttentionBackwardKernel`。对齐要求 `kMinimumAlignment` 取 `GemmType::kMinimumAlignment`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L320)

<a id="rule-79721a8d09fca"></a> `AttentionBackwardKernel`。线程数 `kNumThreads` 取 `kWarpSize * kNumWarpsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L303)

<a id="rule-d471a701480f9"></a> `AttentionBackwardKernel`。线程数 `kNumThreads` 取 `kWarpSize * kNumWarpsPerBlock`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L303)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
