# PORTABLE cub · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-b702edd86637e5"></a> **`pytorch`**。条件 `编译分支 TUNE_T`。

<a id="type-b702edd86637e5-c69ed5"></a> 元素表示 `element_types` 在此特化采用 `nvbench::type_list<TUNE_T>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/pytorch.cu#L19)

<a id="type-44a105205ef680"></a> **`babelstream`**。条件 `编译分支 TUNE_T`。

<a id="type-44a105205ef680-c69ed5"></a> 元素表示 `element_types` 在此特化采用 `nvbench::type_list<TUNE_T>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/babelstream.cu#L19)

<a id="type-483820a4b11289"></a> **`babelstream`**。条件 `编译分支 TUNE_T，前项的 else 分支`。

<a id="type-483820a4b11289-994c29"></a> 元素表示 `element_types` 在此特化采用 `nvbench::type_list<std::int8_t, std::int16_t, float, double # ifdef NVBENCH_HELPER_HAS_I128 , __int128 # endif >`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/babelstream.cu#L21)

<a id="type-0921da46e97a84"></a> **`::cudaError_t PtxVersionUncached`**。条件 `编译分支 !_CCCL_COMPILER(NVRTC)`。

<a id="type-0921da46e97a84-efdad7"></a> 最终 kernel 类型 `EmptyKernelPtr` 在此特化采用 `void (*)()`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_device.cuh#L280)

<a id="type-b6b9be8e5ad927"></a> **`::namespace detail::three_way_partition`**。

<a id="type-b6b9be8e5ad927-643111"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `cub::ScanTileState<AccumPackT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_three_way_partition.cuh#L28)

<a id="type-e68f05fb0518f2"></a> **`AgentBatchMemcpy::namespace detail::batch_memcpy`**。

<a id="type-e68f05fb0518f2-1e71a6"></a> tile 的表示 `BlockBLevTileCountScanT` 在此特化采用 `cub::BlockScan<BlockOffsetT, static_cast<int32_t>(BLOCK_THREADS)>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L600)

<a id="type-e68f05fb0518f2-5a0cda"></a> 运算类型 `BLevBlockScanPrefixCallbackOpT` 在此特化采用 `TilePrefixCallbackOp<BlockOffsetT, ::cuda::std::plus<>, BLevBlockOffsetTileState, typename AgentMemcpySmallBuffersPolicyT::block_delay_constructor>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batch_memcpy.cuh#L621)

<a id="type-30da0f1908fe4f"></a> **`AgentHistogram`**。

<a id="type-30da0f1908fe4f-444d12"></a> 访问器类型与遍历方向 `WrappedSampleIteratorT` 在此特化采用 `::cuda::std::_If<::cuda::std::is_pointer_v<SampleIteratorT>, CacheModifiedInputIterator<load_modifier, SampleT, OffsetT>, SampleIteratorT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L200)

<a id="type-e7cad655778cfb"></a> **`AgentRle`**。

<a id="type-e7cad655778cfb-fa381f"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ReduceByKeyScanTileState<LengthT, OffsetT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L164)

<a id="type-e7cad655778cfb-ef524b"></a> tile 的表示 `TilePrefixCallbackOpT` 在此特化采用 `TilePrefixCallbackOp<LengthOffsetPair, ReduceBySegmentOpT, ScanTileStateT, DelayConstructorT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_rle.cuh#L236)

<a id="type-da897f7a73bbec"></a> **`AgentScan`**。

<a id="type-da897f7a73bbec-4e330b"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ScanTileState<AccumT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan.cuh#L164)

<a id="type-da897f7a73bbec-ac81a7"></a> tile 的表示 `TilePrefixCallbackOpT` 在此特化采用 `TilePrefixCallbackOp<AccumT, ScanOpT, ScanTileStateT, DelayConstructorT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan.cuh#L202)

<a id="type-f69861accbe538"></a> **`AgentScanByKey`**。

<a id="type-f69861accbe538-2b386c"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ReduceByKeyScanTileState<AccumT, int>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L128)

<a id="type-f69861accbe538-9c715c"></a> tile 的表示 `TilePrefixCallbackT` 在此特化采用 `TilePrefixCallbackOp<FlagValuePairT, ReduceBySegmentOpT, ScanTileStateT, DelayConstructorT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L156)

<a id="type-960ae205445608"></a> **`AgentSelectIf`**。

<a id="type-960ae205445608-6a96e2"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ScanTileState<OffsetT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_select_if.cuh#L217)

<a id="type-960ae205445608-93a942"></a> tile 的表示 `MemoryOrderedTileStateT` 在此特化采用 `tile_state_with_memory_order<ScanTileStateT, memory_order>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_select_if.cuh#L236)

<a id="type-960ae205445608-99f35a"></a> tile 的表示 `TilePrefixCallbackOpT` 在此特化采用 `TilePrefixCallbackOp<OffsetT, ::cuda::std::plus<>, MemoryOrderedTileStateT, DelayConstructorT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_select_if.cuh#L297)

<a id="type-732e73a58f387f"></a> **`AgentThreeWayPartition`**。

<a id="type-732e73a58f387f-643111"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `cub::ScanTileState<AccumPackT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L180)

<a id="type-732e73a58f387f-af7e35"></a> tile 的表示 `TilePrefixCallbackOpT` 在此特化采用 `cub::TilePrefixCallbackOp<AccumPackT, ::cuda::std::plus<>, ScanTileStateT, DelayConstructorT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L200)

<a id="type-d5b9731e1d5698"></a> **`AgentUniqueByKey`**。

<a id="type-d5b9731e1d5698-6a96e2"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ScanTileState<OffsetT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L130)

<a id="type-d5b9731e1d5698-396253"></a> tile 的表示 `TilePrefixCallback` 在此特化采用 `cub::TilePrefixCallbackOp<OffsetT, ::cuda::std::plus<>, ScanTileStateT, DelayConstructorT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L167)

<a id="type-e9e1ae53f02326"></a> **`BlockScanRaking::namespace`**。

<a id="type-e9e1ae53f02326-3b63d1"></a> 坐标到存储偏移的映射 `BlockRakingLayout` 在此特化采用 `BlockRakingLayout<T, BLOCK_THREADS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_raking.cuh#L64)

<a id="type-fc6d3189c8f477"></a> **`DeviceRleDispatch`**。

<a id="type-fc6d3189c8f477-98e9c8"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ReduceByKeyScanTileState<length_t, local_offset_t>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_rle.cuh#L271)

<a id="type-63376b19ae881d"></a> **`DeviceScanKernelSource::namespace detail::scan`**。

<a id="type-63376b19ae881d-77bf02"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `typename cub::ScanTileState<AccumT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan.cuh#L58)

<a id="type-a97c54856686fa"></a> **`DispatchBatchMemcpy`**。

<a id="type-a97c54856686fa-33f8a4"></a> tile 的表示 `BufferPartitionScanTileStateT` 在此特化采用 `typename cub::ScanTileState<per_invocation_buffer_offset_t>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L292)

<a id="type-a97c54856686fa-bb120b"></a> tile 的表示 `BufferTileOffsetScanStateT` 在此特化采用 `typename cub::ScanTileState<BlockOffsetT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L296)

<a id="type-d7a6c1b18ced56"></a> **`DispatchBatchMemcpy::Invoke`**。

<a id="type-d7a6c1b18ced56-c3ed9f"></a> tile 的表示 `BLevBufferOffsetTileState` 在此特化采用 `cub::ScanTileState<per_invocation_buffer_offset_t>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L344)

<a id="type-d7a6c1b18ced56-a62a1c"></a> tile 的表示 `BLevBlockOffsetTileState` 在此特化采用 `cub::ScanTileState<BlockOffsetT>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L348)

<a id="type-d7a6c1b18ced56-e096f0"></a> tile 的表示 `BlevBufferTileOffsetsOutItT` 在此特化采用 `BlockOffsetT*`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L396)

<a id="type-42b8ae77a44b0c"></a> **`DispatchScanByKey`**。

<a id="type-42b8ae77a44b0c-4debe9"></a> tile 的表示 `ScanByKeyTileStateT` 在此特化采用 `ReduceByKeyScanTileState<AccumT, int>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan_by_key.cuh#L240)

<a id="type-2cc7f7a4919c4c"></a> **`DispatchSelectIf`**。

<a id="type-2cc7f7a4919c4c-a5f09a"></a> tile 的表示 `ScanTileStateT` 在此特化采用 `ScanTileState<per_partition_offset_t>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_select_if.cuh#L435)

<a id="type-7c6a667e592c5e"></a> **`ReduceByKeyScanTileState<ValueT, KeyT, true>`**。条件 `编译分支 _CCCL_DOXYGEN_INVOKED`。

<a id="type-7c6a667e592c5e-8d8160"></a> tile 的表示 `TileDescriptor` 在此特化采用 `::cuda::std::_If<sizeof(ValueT) == sizeof(KeyT), TileDescriptorBigStatus, TileDescriptorLittleStatus>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/single_pass_scan_operators.cuh#L1083)

<a id="type-a675056c55d303"></a> **`my_policy_hub::MaxPolicy`**。

<a id="type-a675056c55d303-15ee09"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, KeyT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, SINGLE_TILE_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_custom_policy_hub.cu#L69)

<a id="type-72b468e3a11927"></a> **`my_policy_hub::MaxPolicy`**。

<a id="type-72b468e3a11927-3b790c"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, DominantT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, SINGLE_TILE_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_custom_policy_hub.cu#L67)

<a id="type-9a3302ff58e05c"></a> **`policy_hub::OnesweepSmallKeyTunedPolicy::namespace detail::radix_sort`**。

<a id="type-9a3302ff58e05c-3b790c"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, DominantT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, SINGLE_TILE_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1712)

<a id="type-619230845b33dd"></a> **`policy_hub::Policy500::namespace detail::radix_sort`**。

<a id="type-619230845b33dd-3b790c"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, DominantT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, SINGLE_TILE_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1145)

<a id="type-42189cc49e38cf"></a> **`policy_hub::Policy600::namespace detail::radix_sort`**。

<a id="type-42189cc49e38cf-3b790c"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, DominantT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, SINGLE_TILE_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1238)

<a id="type-dad5d25a678b4b"></a> **`policy_hub::Policy610::namespace detail::radix_sort`**。

<a id="type-dad5d25a678b4b-3b790c"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, DominantT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, SINGLE_TILE_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1330)

<a id="type-9807bcf33340fc"></a> **`policy_hub::Policy620::namespace detail::radix_sort`**。

<a id="type-9807bcf33340fc-7bd37e"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, DominantT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, PRIMARY_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1421)

<a id="type-d4190448b2f580"></a> **`policy_hub::Policy700::namespace detail::radix_sort`**。

<a id="type-d4190448b2f580-3b790c"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, DominantT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, SINGLE_TILE_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1499)

<a id="type-86e77befac534a"></a> **`policy_hub::Policy800::namespace detail::radix_sort`**。

<a id="type-86e77befac534a-3b790c"></a> 策略类型 `SingleTilePolicy` 在此特化采用 `AgentRadixSortDownsweepPolicy< 256, 19, DominantT, BLOCK_LOAD_DIRECT, LOAD_LDG, RADIX_RANK_MEMOIZE, BLOCK_SCAN_WARP_SCANS, SINGLE_TILE_RADIX_BITS>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_radix_sort.cuh#L1592)

<a id="type-0168e433b8714b"></a> **`segment`**。

<a id="type-0168e433b8714b-1c622c"></a> 元素表示 `element_types` 在此特化采用 `c2h::type_list<primitive_t, segment>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_invalid.cu#L36)

[返回PORTABLE cub 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
