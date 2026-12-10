# PORTABLE · 被选中的实际类型（3）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-1a468b23971c151"></a> `AgentBlockSort`。模板 `BlockLoadItems` 选择 `BlockLoadType`；实例参数依此版声明顺序为 `Policy`, `ItemsLoadIt`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L90)

<a id="contract-db9ce2139dfcea7"></a> `AgentBlockSort`。模板 `BlockLoadKeys` 选择 `BlockLoadType`；实例参数依此版声明顺序为 `Policy`, `KeysLoadIt`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L89)

<a id="contract-f6624b26b36d19b"></a> `AgentBlockSort`。模板 `BlockMergeSortT` 选择 `BlockMergeSort`；实例参数依此版声明顺序为 `KeyT`, `Policy::BLOCK_THREADS`, `Policy::ITEMS_PER_THREAD`, `ValueT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L84)

<a id="contract-7eb54aed54f7b59"></a> `AgentBlockSort`。模板 `BlockStoreItemsIt` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `ValueIteratorT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L93)

<a id="contract-f548e8c286610f6"></a> `AgentBlockSort`。模板 `BlockStoreItemsRaw` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `ValueT*`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L95)

<a id="contract-fc608b42f920974"></a> `AgentBlockSort`。模板 `BlockStoreKeysIt` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `KeyIteratorT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L92)

<a id="contract-24f5b1fd0c45f28"></a> `AgentBlockSort`。模板 `BlockStoreKeysRaw` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `KeyT*`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L94)

<a id="contract-db90a9cb92a3134"></a> `AgentDifference`。模板 `BlockAdjacentDifferenceT` 选择 `BlockAdjacentDifference`；实例参数依此版声明顺序为 `InputT`, `Policy::BLOCK_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L61)

<a id="contract-fac79e8aea2b308"></a> `AgentDifference`。模板 `BlockLoad` 选择 `BlockLoadType`；实例参数依此版声明顺序为 `Policy`, `LoadIt`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L58)

<a id="contract-5172f007a3e2c7d"></a> `AgentDifference`。模板 `BlockStore` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `OutputIteratorT`, `OutputT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_adjacent_difference.cuh#L59)

<a id="contract-f54f81eb0ceb278"></a> `AgentHistogram`。模板 `BlockLoadPixelT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `PixelT`, `block_threads`, `pixels_per_thread`, `AgentHistogramPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L207)

<a id="contract-c7d2d7bd6367999"></a> `AgentHistogram`。模板 `BlockLoadSampleT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `SampleT`, `block_threads`, `samples_per_thread`, `AgentHistogramPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L206)

<a id="contract-13dc8d80c11dad1"></a> `AgentHistogram`。模板 `BlockLoadVecT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `VecT`, `block_threads`, `vecs_per_thread`, `AgentHistogramPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_histogram.cuh#L208)

<a id="contract-aa27703779897b0"></a> `AgentMerge`。模板 `BlockStoreItemsPing` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `ItemsOutputPingIt`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L427)

<a id="contract-3658117a0f489d3"></a> `AgentMerge`。模板 `BlockStoreItemsPong` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `ItemsOutputPongIt`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L425)

<a id="contract-4ab7738cc3b1b39"></a> `AgentMerge`。模板 `BlockStoreKeysPing` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `KeysOutputPingIt`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L426)

<a id="contract-e6e4d9dbb381e61"></a> `AgentMerge`。模板 `BlockStoreKeysPong` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `KeysOutputPongIt`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge_sort.cuh#L424)

<a id="contract-2f229432c3fc292"></a> `AgentScan`。模板 `BlockLoadT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `AccumT`, `AgentScanPolicyT::BLOCK_THREADS`, `AgentScanPolicyT::ITEMS_PER_THREAD`, `AgentScanPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan.cuh#L184)

<a id="contract-57a68f564e2f648"></a> `AgentScan`。模板 `BlockScanT` 选择 `BlockScan`；实例参数依此版声明顺序为 `AccumT`, `AgentScanPolicyT::BLOCK_THREADS`, `AgentScanPolicyT::SCAN_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan.cuh#L198)

<a id="contract-b42d0a670dcdc5e"></a> `AgentScan`。模板 `BlockStoreT` 选择 `BlockStore`；实例参数依此版声明顺序为 `AccumT`, `AgentScanPolicyT::BLOCK_THREADS`, `AgentScanPolicyT::ITEMS_PER_THREAD`, `AgentScanPolicyT::STORE_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan.cuh#L191)

<a id="contract-20a892b1eded86e"></a> `AgentScanByKey`。模板 `BlockLoadKeysT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `KeyT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `AgentScanByKeyPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L147)

<a id="contract-80be37a3acb7eb9"></a> `AgentScanByKey`。模板 `BlockLoadValuesT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `AccumT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `AgentScanByKeyPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L149)

<a id="contract-efac2b6ccdbe149"></a> `AgentScanByKey`。模板 `BlockScanT` 选择 `BlockScan`；实例参数依此版声明顺序为 `FlagValuePairT`, `BLOCK_THREADS`, `AgentScanByKeyPolicyT::SCAN_ALGORITHM`, `1`, `1`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L159)

<a id="contract-b0b32bfcbbfc8e6"></a> `AgentScanByKey`。模板 `BlockStoreValuesT` 选择 `BlockStore`；实例参数依此版声明顺序为 `AccumT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `AgentScanByKeyPolicyT::STORE_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_scan_by_key.cuh#L151)

<a id="contract-b23c77ccd0e8ecc"></a> `AgentScanT`。模板 `AgentScanT` 选择 `AgentScan`；实例参数依此版声明顺序为 `ScanPolicyT`, `InputIteratorT`, `OutputIteratorT`, `ScanOpT`, `RealInitValueT`, `OffsetT`, `AccumT`, `ForceInclusive`, `true`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_scan.cuh#L152)

<a id="contract-5cce78c9215122c"></a> `AgentSegmentedRadixSort`。模板 `BlockDownsweepT` 选择 `AgentRadixSortDownsweep`；实例参数依此版声明顺序为 `SegmentedPolicyT`, `IsDescending`, `KeyT`, `ValueT`, `OffsetT`, `DecomposerT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_radix_sort.cuh#L67)

<a id="contract-8e6ee2c8c1f0bce"></a> `AgentSegmentedRadixSort`。模板 `BlockKeyLoadT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `KeyT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `SegmentedPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_radix_sort.cuh#L82)

<a id="contract-58a8b648c0b012e"></a> `AgentSegmentedRadixSort`。模板 `BlockRadixSortT` 选择 `BlockRadixSort`；实例参数依此版声明顺序为 `KeyT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `ValueT`, `RADIX_BITS`, `(SegmentedPolicyT::RANK_ALGORITHM == RADIX_RANK_MEMOIZE)`, `SegmentedPolicyT::SCAN_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_radix_sort.cuh#L73)

<a id="contract-a51cb8457bf23d4"></a> `AgentSegmentedRadixSort`。模板 `BlockUpsweepT` 选择 `AgentRadixSortUpsweep`；实例参数依此版声明顺序为 `SegmentedPolicyT`, `KeyT`, `OffsetT`, `DecomposerT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_radix_sort.cuh#L65)

<a id="contract-577fd39720ccfdf"></a> `AgentSegmentedRadixSort`。模板 `BlockValueLoadT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `ValueT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `SegmentedPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_radix_sort.cuh#L84)

<a id="contract-55879ac1efa1fbe"></a> `AgentSelectIf`。模板 `BlockLoadFlags` 选择 `BlockLoad`；实例参数依此版声明顺序为 `FlagT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `AgentSelectIfPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_select_if.cuh#L287)

<a id="contract-05b8352c96f79da"></a> `AgentSelectIf`。模板 `BlockLoadT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `InputT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `AgentSelectIfPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_select_if.cuh#L284)

<a id="contract-5e1bcb53b363ac9"></a> `AgentSelectIf`。模板 `BlockScanT` 选择 `BlockScan`；实例参数依此版声明顺序为 `OffsetT`, `BLOCK_THREADS`, `AgentSelectIfPolicyT::SCAN_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_select_if.cuh#L293)

<a id="contract-a84b5b185f77b2e"></a> `AgentThreeWayPartition`。模板 `BlockLoadT` 选择 `BlockLoad`；实例参数依此版声明顺序为 `InputT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `PolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L193)

<a id="contract-4778df57835c24a"></a> `AgentThreeWayPartition`。模板 `BlockScanT` 选择 `BlockScan`；实例参数依此版声明顺序为 `AccumPackT`, `BLOCK_THREADS`, `PolicyT::SCAN_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_three_way_partition.cuh#L196)

<a id="contract-365ae1ece7368e2"></a> `AgentTopK`。模板 `block_load_input_t` 选择 `BlockLoad`；实例参数依此版声明顺序为 `key_in_t`, `block_threads`, `items_per_thread`, `AgentTopKPolicyT::load_algorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L193)

<a id="contract-2f74fbb45e447ed"></a> `AgentTopK`。模板 `block_scan_t` 选择 `BlockScan`；实例参数依此版声明顺序为 `OffsetT`, `block_threads`, `AgentTopKPolicyT::SCAN_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_topk.cuh#L196)

<a id="contract-16cb1a2227eaf4f"></a> `AgentUniqueByKey`。模板 `BlockLoadKeys` 选择 `BlockLoad`；实例参数依此版声明顺序为 `KeyT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `AgentUniqueByKeyPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L154)

<a id="contract-54cb25893d6f63c"></a> `AgentUniqueByKey`。模板 `BlockLoadValues` 选择 `BlockLoad`；实例参数依此版声明顺序为 `ValueT`, `BLOCK_THREADS`, `ITEMS_PER_THREAD`, `AgentUniqueByKeyPolicyT::LOAD_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L157)

<a id="contract-4a7504d3c8d4c5d"></a> `AgentUniqueByKey`。模板 `BlockScanT` 选择 `BlockScan`；实例参数依此版声明顺序为 `OffsetT`, `BLOCK_THREADS`, `AgentUniqueByKeyPolicyT::SCAN_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_unique_by_key.cuh#L163)

<a id="contract-018bd9d466b52ef"></a> `AllocationMap`。模板 `AllocationMap` 选择 `map`；实例参数依此版声明顺序为 `std::string`, `DeviceAllocation *`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/device_context.h#L59)

<a id="contract-17c59f11c0c29a9"></a> `AllocationMap`。模板 `AllocationMap` 选择 `map`；实例参数依此版声明顺序为 `std::string`, `DeviceAllocation *`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/device_context.h#L59)

<a id="contract-528e0e84042f31d"></a> `AllocationMap`。模板 `AllocationMap` 选择 `map`；实例参数依此版声明顺序为 `std::string`, `DeviceAllocation *`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/profiler/include/cutlass/profiler/device_context.h#L59)

<a id="contract-a4bbd4d49b26a81"></a> `Array`。`Array` 的每个数组包含 `N` 个 `T`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/aligned_buffer.h#L83)

<a id="contract-6547cf6e95c7ccc"></a> `Array`。`Array` 的每个数组包含 `N` 个 `T`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/aligned_buffer.h#L83)

<a id="contract-62b26d54b734248"></a> `Array`。`Array` 的每个数组包含 `N` 个 `T`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/aligned_buffer.h#L83)

<a id="contract-d3182618a7be949"></a> `ArrayType`。`ArrayType` 的每个数组包含 `static_size_v<Input>` 个 `CastType`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/array_utils.cuh#L39)

<a id="contract-55e4daab09fdd08"></a> `AsyncHorizontalStorage`。模板 `packed_tile_t` 选择 `PackedAligned`；实例参数依此版声明顺序为 `state_t`, `elemsPerTileMember`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_async_horizontal.cuh#L162)

<a id="contract-b0850799b362371"></a> `AttentionBackwardKernel`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_backward.h#L261)

<a id="contract-669ad4aa4fe1bb5"></a> `AttentionBackwardKernel`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_backward.h#L261)

<a id="contract-fd1050ce5850f30"></a> `AttentionKernel`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/kernel_forward.h#L138)

<a id="contract-9ac5e5454c19b84"></a> `AttentionKernel`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/kernel_forward.h#L138)

<a id="contract-7ac0615b1d5a3a4"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1516)

<a id="contract-468c7597515fba4"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1662)

<a id="contract-c631243cfcbf472"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1846)

<a id="contract-eb1f96fd72f661a"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1516)

<a id="contract-415edb8a3ceb06b"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1662)

<a id="contract-2dca1a703cc72d6"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1846)

<a id="contract-7df66349d9c4d67"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1516)

<a id="contract-83d3e78df7876aa"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1662)

<a id="contract-83466ec045690f8"></a> `B2bGemm`。`lse_scalar_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1846)

<a id="contract-26631b2c3844a52"></a> `BaseTestbed`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L507)

<a id="contract-07d54ff1f18185d"></a> `BaseTestbed`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L507)

<a id="contract-58aba83a45231b7"></a> `BaseTestbed`。模板 `DeviceGemmReference` 选择 `Gemm`；实例参数依此版声明顺序为 `ElementA`, `LayoutA`, `ElementB`, `LayoutB`, `ElementC`, `LayoutC`, `ElementAccumulator`, `ElementAccumulator`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/64_ada_fp8_gemm_grouped/ada_fp8_gemm_grouped.cu#L507)

<a id="contract-49778fcdbaf461d"></a> `BinaryOpT`。模板 `WarpLoadItemsT` 选择 `WarpLoad`；实例参数依此版声明顺序为 `ValueT`, `PolicyT::ITEMS_PER_THREAD`, `PolicyT::LOAD_ALGORITHM`, `PolicyT::WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L196)

<a id="contract-4943a63f9862345"></a> `BinaryOpT`。模板 `WarpLoadKeysT` 选择 `WarpLoad`；实例参数依此版声明顺序为 `KeyT`, `PolicyT::ITEMS_PER_THREAD`, `PolicyT::LOAD_ALGORITHM`, `PolicyT::WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L195)

<a id="contract-2bbebeb01b68e84"></a> `BinaryOpT`。模板 `WarpMergeSortT` 选择 `WarpMergeSort`；实例参数依此版声明顺序为 `KeyT`, `PolicyT::ITEMS_PER_THREAD`, `PolicyT::WARP_THREADS`, `ValueT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L190)

<a id="contract-615e23b7894c4a4"></a> `BinaryOpT`。模板 `WarpStoreItemsT` 选择 `WarpStore`；实例参数依此版声明顺序为 `ValueT`, `PolicyT::ITEMS_PER_THREAD`, `PolicyT::STORE_ALGORITHM`, `PolicyT::WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L201)

<a id="contract-427efcf0a3857ca"></a> `BinaryOpT`。模板 `WarpStoreKeysT` 选择 `WarpStore`；实例参数依此版声明顺序为 `KeyT`, `PolicyT::ITEMS_PER_THREAD`, `PolicyT::STORE_ALGORITHM`, `PolicyT::WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_sub_warp_merge_sort.cuh#L199)

<a id="contract-bd2d6b42a933dbb"></a> `BlockRadixSort`。模板 `AscendingBlockRadixRank` 选择 `BlockRadixRank`；实例参数依此版声明顺序为 `BlockDimX`, `RadixBits`, `false`, `MemoizeOuterScan`, `InnerScanAlgorithm`, `SMemConfig`, `BlockDimY`, `BlockDimZ`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_radix_sort.cuh#L250)

<a id="contract-d42266b2dda5ce0"></a> `BlockReduce`。模板 `WarpReductionsNondeterministic` 选择 `BlockReduceWarpReductions`；实例参数依此版声明顺序为 `T`, `BlockDimX`, `BlockDimY`, `BlockDimZ`, `false`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_reduce.cuh#L279)

<a id="contract-177509c581ed62d"></a> `BlockReduce`。模板 `WarpReductions` 选择 `BlockReduceWarpReductions`；实例参数依此版声明顺序为 `T`, `BlockDimX`, `BlockDimY`, `BlockDimZ`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_reduce.cuh#L278)

<a id="contract-0919cb2887b4407"></a> `BlockReduceRaking`。模板 `WarpReduce` 选择 `WarpReduce`；实例参数依此版声明顺序为 `T`, `BlockRakingLayout::RAKING_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking.cuh#L69)

<a id="contract-f397eb52d4819f4"></a> `BlockReduceRakingCommutativeOnly`。模板 `WarpReduce` 选择 `WarpReduce`；实例参数依此版声明顺序为 `T`, `RAKING_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_raking_commutative_only.cuh#L77)

<a id="contract-7f9db09b65fb628"></a> `BlockReduceWarpReductions`。模板 `WarpReduceInternal` 选择 `WarpReduce`；实例参数依此版声明顺序为 `T`, `logical_warp_size`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_reduce_warp_reductions.cuh#L69)

<a id="contract-2826f9c318b60fa"></a> `BlockScan`。模板 `InternalBlockScan` 选择 `_If`；实例参数依此版声明顺序为 `SAFE_ALGORITHM == BLOCK_SCAN_WARP_SCANS`, `WarpScans`, `Raking`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_scan.cuh#L232)

<a id="contract-9549aee687cac47"></a> `BlockScan`。模板 `WarpScans` 选择 `BlockScanWarpScans`；实例参数依此版声明顺序为 `T`, `BlockDimX`, `BlockDimY`, `BlockDimZ`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_scan.cuh#L227)

<a id="contract-2e32c1e9cd3981f"></a> `BlockScanRaking`。模板 `WarpScan` 选择 `WarpScan`；实例参数依此版声明顺序为 `T`, `RAKING_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_raking.cuh#L77)

<a id="contract-1c63983be57bfab"></a> `BlockScanWarpScans`。模板 `WarpAggregateScan` 选择 `WarpScan`；实例参数依此版声明顺序为 `T`, `WARPS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_warp_scans.cuh#L66)

<a id="contract-565713e98c44375"></a> `BlockScanWarpScans`。模板 `WarpScanT` 选择 `WarpScan`；实例参数依此版声明顺序为 `T`, `WARP_THREADS`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/specializations/block_scan_warp_scans.cuh#L63)

<a id="contract-a3a78ec1d06bb8b"></a> `BlockwiseGemmReferenceOperation`。模板 `BlockwiseConfig` 选择 `RuntimeBlockwiseScaleConfig`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/blockwise_gemm_reference_operation.h#L226)

<a id="contract-3b9196735191d85"></a> `BlockwiseGemmReferenceOperation`。模板 `BlockwiseConfig` 选择 `RuntimeBlockwiseScaleConfig`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/library/src/reference/blockwise_gemm_reference_operation.h#L226)

<a id="contract-bba564a3f14ca60"></a> `BlockwiseGemmReferenceOperation`。模板 `BlockwiseConfig` 选择 `RuntimeBlockwiseScaleConfig`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/blockwise_gemm_reference_operation.h#L226)

<a id="contract-37bca331ea72e72"></a> `ConstSubbyteReference`。类型 `CudaAtomicType` 由 `sizeof_bits<StorageUnit>::value == 16` 选择。条件为真用 `uint32_t`，为假用 `uint64_t`。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L1050)

<a id="contract-cb8e695e8c1c226"></a> `ConstSubbyteReference`。类型 `CudaAtomicType` 由 `sizeof_bits<StorageUnit>::value == 16` 选择。条件为真用 `uint32_t`，为假用 `uint64_t`。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/subbyte_reference.h#L1009)

<a id="contract-293bd35fc0b3a4c"></a> `ConstSubbyteReference`。类型 `CudaAtomicType` 由 `sizeof_bits<StorageUnit>::value == 16` 选择。条件为真用 `uint32_t`，为假用 `uint64_t`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/subbyte_reference.h#L1050)

<a id="contract-712d5f5306279b0"></a> `ConstSubbyteReference`。类型 `CudaAtomicType` 由 `sizeof_bits<StorageUnit>::value == 16` 选择。条件为真用 `uint32_t`，为假用 `uint64_t`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L1053)

<a id="contract-f4b260755e72d6a"></a> `ContractionKernel`。关联类型 `StrideA` 取 `cute::make_stride` 构成的结果。此特化绑定 `GMMA::Major::MN`, `GMMA::Major::K`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L87)

<a id="contract-cb244d109d0c1fe"></a> `ContractionKernel`。关联类型 `StrideA` 取 `cute::make_stride` 构成的结果。此特化绑定 `GMMA::Major::MN`, `GMMA::Major::K`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/kernel/thread/contraction.hpp#L87)

<a id="contract-a75831e0635be77"></a> `ContractionKernel`。关联类型 `StrideB` 取 `cute::make_stride` 构成的结果。此特化绑定 `GMMA::Major::MN`, `GMMA::Major::K`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/kernel/thread/contraction.hpp#L92)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
