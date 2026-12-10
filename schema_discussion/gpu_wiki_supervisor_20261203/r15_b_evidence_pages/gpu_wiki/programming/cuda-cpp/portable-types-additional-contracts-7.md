# PORTABLE · 被选中的实际类型（7）

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-0c511ffbb3a2744"></a> `TestbedConv3d`。模板 `ReductionDevice` 选择 `ReduceSplitK`；实例参数依此版声明顺序为 `ReductionKernel`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_testbed.h#L93)

<a id="contract-0dfdc62568115b6"></a> `TestbedGrouped`。模板 `ThreadblockSwizzle` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/38_syr2k_grouped/syr2k_grouped.cu#L1373)

<a id="contract-5a4039ac69d05e9"></a> `TestbedGrouped`。模板 `ThreadblockSwizzle` 选择 `GemmIdentityThreadblockSwizzle`；实例参数依此版声明顺序为 ``。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/38_syr2k_grouped/syr2k_grouped.cu#L1373)

<a id="contract-8816a63ff08aa65"></a> `ThreadblockSwizzleStreamK`。`StreamkFeature` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/threadblock_swizzle_streamk.h#L65)

<a id="contract-fd32c970b51ecc0"></a> `ThreadblockSwizzleStreamK`。`StreamkFeature` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/threadblock_swizzle_streamk.h#L65)

<a id="contract-b5699d361cdb162"></a> `ThreadblockSwizzleStreamK`。`StreamkFeature` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/threadblock_swizzle_streamk.h#L65)

<a id="contract-f9ff714c526ff01"></a> `ThreadblockSwizzleStreamK`。`StreamkFeature` 绑定 `void`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/threadblock_swizzle_streamk.h#L75)

<a id="contract-e9f52b51122ad72"></a> `TransformAfterLDG`。模板 `TransformAfterLDG` 选择 `FastInterleavedAndBiasedNumericArrayConverter`；实例参数依此版声明顺序为 `MmaOperator::ArchMmaOperator::ElementB`, `IteratorB::Element`, `IteratorB::Fragment::kElements`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma.h#L47)

<a id="contract-1441fb967fa4f72"></a> `TransformAfterLDG`。模板 `TransformAfterLDG` 选择 `NumericArrayConverter`；实例参数依此版声明顺序为 `IteratorB::Element`, `IteratorB::Element`, `IteratorB::Fragment::kElements`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma.h#L65)

<a id="contract-8834d41c6a42e60"></a> `TransformAfterLDS`。模板 `TransformAfterLDS` 选择 `FastInterleavedAndBiasedNumericArrayConverter`；实例参数依此版声明顺序为 `MmaOperator::ArchMmaOperator::ElementB`, `TransformAfterLDG::result_type::Element`, `MmaOperator::FragmentB::kElements`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma.h#L69)

<a id="contract-0f67def3f9bbe1b"></a> `TransformAfterLDS`。模板 `TransformAfterLDS` 选择 `NumericArrayConverter`；实例参数依此版声明顺序为 `MmaOperator::ArchMmaOperator::ElementB`, `MmaOperator::ArchMmaOperator::ElementB`, `MmaOperator::FragmentB::kElements`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_dq_mma.h#L52)

<a id="contract-019eb0a0159a83e"></a> `Uninitialized`。模板 `DeviceWord` 选择 `UnitWord`；实例参数依此版声明顺序为 `T`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_type.cuh#L648)

<a id="contract-42ca95b743e0f7a"></a> `UpdateFusionArgs`。模板 `problem_shape_type` 选择 `ConvProblemShape`；实例参数依此版声明顺序为 `conv_op`, `num_spatial_dims`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L598)

<a id="contract-51c1b4eeb10d92c"></a> `UpdateFusionArgs`。模板 `problem_shape_type` 选择 `ConvProblemShape`；实例参数依此版声明顺序为 `conv_op`, `num_spatial_dims`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/conv_operation_3x.hpp#L831)

<a id="contract-2efb16d59e8d170"></a> `UpdateFusionArgs`。模板 `problem_shape_type` 选择 `ConvProblemShape`；实例参数依此版声明顺序为 `conv_op`, `num_spatial_dims`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L598)

<a id="contract-0b4e429ee6df30d"></a> `UpdateFusionArgs`。模板 `problem_shape_type` 选择 `ConvProblemShape`；实例参数依此版声明顺序为 `conv_op`, `num_spatial_dims`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/conv_operation_3x.hpp#L831)

<a id="contract-ddf54bbdbe5cfde"></a> `WarpExchange`。模板 `InternalWarpExchange` 选择 `InternalWarpExchangeImpl`；实例参数依此版声明顺序为 `InputT`, `ITEMS_PER_THREAD`, `LOGICAL_WARP_THREADS`, `WARP_EXCHANGE_ALGORITHM`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_exchange.cuh#L119)

<a id="contract-9287ebf4e05d00d"></a> `WarpMergeSort`。模板 `BlockMergeSortStrategyT` 选择 `BlockMergeSortStrategy`；实例参数依此版声明顺序为 `KeyT`, `ValueT`, `LOGICAL_WARP_THREADS`, `ITEMS_PER_THREAD`, `WarpMergeSort`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_merge_sort.cuh#L114)

<a id="contract-71fde4b0b0a20f8"></a> `_CCCL_DECLSPEC_EMPTY_BASES`。模板 `__stream_holder` 选择 `__policy_stream_holder`；实例参数依此版声明顺序为 `__cuda_policy_with_stream<_Policy>`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__execution/policy.h#L94)

<a id="contract-3517192c35c81c9"></a> `__make_dextents`。模板 `__make_dextents_t` 选择 `__make_dextents`；实例参数依此版声明顺序为 `_IndexType`, `_Rank`, `_Extents`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__mdspan/extents.h#L652)

<a id="contract-10e7872f35b0794"></a> `__make_dextents`。模板 `dextents` 选择 `__make_dextents_t`；实例参数依此版声明顺序为 `_IndexType`, `_Rank`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__mdspan/extents.h#L669)

<a id="contract-431154c050adc32"></a> `__transposed_layout`。模板 `__layout_type` 选择 `__transposed_layout`；实例参数依此版声明顺序为 `_Layout`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/transposed.h#L302)

<a id="contract-2e64bc0357e9489"></a> `__transposed_layout`。模板 `__layout_type` 选择 `layout_transpose`；实例参数依此版声明顺序为 `_Layout`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/transposed.h#L229)

<a id="contract-4204272a9573adf"></a> `agent_batched_topk_worker_per_segment`。模板 `block_load_keys_t` 选择 `BlockLoad`；实例参数依此版声明顺序为 `key_t`, `block_threads`, `items_per_thread`, `ActivePolicyT::load_algorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L72)

<a id="contract-da9e771cc1e9395"></a> `agent_batched_topk_worker_per_segment`。模板 `block_load_vals_t` 选择 `BlockLoad`；实例参数依此版声明顺序为 `value_t`, `block_threads`, `items_per_thread`, `ActivePolicyT::load_algorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L73)

<a id="contract-7bfd9cb4695ba6d"></a> `agent_batched_topk_worker_per_segment`。模板 `block_store_keys_t` 选择 `BlockStore`；实例参数依此版声明顺序为 `key_t`, `block_threads`, `items_per_thread`, `ActivePolicyT::store_algorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L79)

<a id="contract-fe02eb21946c14b"></a> `agent_batched_topk_worker_per_segment`。模板 `block_store_vals_t` 选择 `BlockStore`；实例参数依此版声明顺序为 `value_t`, `block_threads`, `items_per_thread`, `ActivePolicyT::store_algorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_batched_topk.cuh#L80)

<a id="contract-d752fa16bfbf76f"></a> `agent_segmented_scan`。模板 `block_load_t` 选择 `BlockLoad`；实例参数依此版声明顺序为 `AccumT`, `block_threads`, `items_per_thread`, `AgentSegmentedScanPolicyT::load_algorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_scan.cuh#L140)

<a id="contract-bce519f576a5cc4"></a> `agent_segmented_scan`。模板 `block_scan_t` 选择 `BlockScan`；实例参数依此版声明顺序为 `AccumT`, `block_threads`, `AgentSegmentedScanPolicyT::scan_algorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_scan.cuh#L142)

<a id="contract-6022c46a81973f9"></a> `agent_segmented_scan`。模板 `block_store_t` 选择 `BlockStore`；实例参数依此版声明顺序为 `AccumT`, `block_threads`, `items_per_thread`, `AgentSegmentedScanPolicyT::store_algorithm`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_segmented_scan.cuh#L141)

<a id="contract-3ff698f276bd74d"></a> `agent_t`。模板 `block_store_items` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `ItemsOutputIt`, `item_type`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L79)

<a id="contract-40e31dcd78738cd"></a> `agent_t`。模板 `block_store_keys` 选择 `BlockStoreType`；实例参数依此版声明顺序为 `Policy`, `KeysOutputIt`, `key_type`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/agent/agent_merge.cuh#L78)

<a id="contract-ed1ecd7c0d16109"></a> `alignas`。模板 `WarpAcc` 选择 `WarpAccT`；实例参数依此版声明顺序为 `warpTile.y`, `warpTile.x`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L460)

<a id="contract-378d72de424b662"></a> `benchmark_op_t`。模板 `WarpReduce` 选择 `WarpReduce`；实例参数依此版声明顺序为 `T`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/warp_reduce_base.cuh#L17)

<a id="contract-79900cd270c8284"></a> `cde`。模板 `packed_tile_t` 选择 `PackedAligned`；实例参数依此版声明顺序为 `state_t`, `elemsPerTileMember`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_selective_state_update_mtp_horizontal.cuh#L186)

<a id="contract-4fdb2d6b073238b"></a> `cg`。类型 `DTypeQKAccum_D` 由 `USE_FP16_QK_REDUCTION && std::is_same_v<DTypeQ_D, half>` 选择。条件为真用 `half`，为假用 `float`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L247)

<a id="contract-b0f25367b16ecc1"></a> `cg`。类型 `DTypeQKAccum_D` 由 `USE_FP16_QK_REDUCTION && std::is_same_v<DTypeQ_D, half>` 选择。条件为真用 `half`，为假用 `float`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L217)

<a id="contract-ebd0ca65f921ff3"></a> `cg`。类型 `DTypeQKAccum_P` 由 `USE_FP16_QK_REDUCTION && std::is_same_v<DTypeQ_P, half>` 选择。条件为真用 `half`，为假用 `float`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L277)

<a id="contract-e7fb699b84c1364"></a> `cg`。类型 `DTypeQKAccum_P` 由 `USE_FP16_QK_REDUCTION && std::is_same_v<DTypeQ_P, half>` 选择。条件为真用 `half`，为假用 `float`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L197)

<a id="contract-6cbbcb8f901d286"></a> `custom_max_op`。模板 `warp_scan_t` 选择 `WarpScan`；实例参数依此版声明顺序为 `int`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_api.cu#L165)

<a id="contract-60262c338cccb38"></a> `custom_sum_op`。模板 `warp_scan_t` 选择 `WarpScan`；实例参数依此版声明顺序为 `int`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_api.cu#L243)

<a id="contract-7c7fdd5ea49ad27"></a> `cutlass_dtype`。模板 `cutlass_dtype_t` 选择 `cutlass_dtype`；实例参数依此版声明顺序为 `T`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/cutlass_utils.cuh#L92)

<a id="contract-0ff6b417f8a7eff"></a> `cutlass_kernels`。模板 `MixedGemmArchTraits` 选择 `MixedGemmArchTraits`；实例参数依此版声明顺序为 `CutlassActivationType`, `CutlassWeightType`, `arch`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L91)

<a id="contract-a048e2a8566ad5f"></a> `detail`。`UnpackedType` 的每个数组包含 `simd_ratio` 个 `T`。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_reduce.cuh#L351)

<a id="contract-a915c581c259f49"></a> `detail`。模板 `BlockUpsweepT` 选择 `AgentRadixSortUpsweep`；实例参数依此版声明顺序为 `SegmentedPolicyT`, `KeyT`, `SegmentSizeT`, `DecomposerT`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_segmented_radix_sort.cuh#L125)

<a id="contract-43a5c4c775d3f1e"></a> `detail`。模板 `DeviceWord` 选择 `UnitWord`；实例参数依此版声明顺序为 `T`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_load.cuh#L315)

<a id="contract-517f9346686abb3"></a> `detail`。模板 `InternalWarpExchangeImpl` 选择 `_If`；实例参数依此版声明顺序为 `WARP_EXCHANGE_ALGORITHM == WARP_EXCHANGE_SMEM`, `WarpExchangeSmem<InputT, ITEMS_PER_THREAD, LOGICAL_WARP_THREADS>`, `WarpExchangeShfl<InputT, ITEMS_PER_THREAD, LOGICAL_WARP_THREADS>`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_exchange.cuh#L40)

<a id="contract-dd267f8fab188ea"></a> `device_attributes`。模板 `pci_device_id_t` 选择 `__dev_attr`；实例参数依此版声明顺序为 `::cudaDevAttrPciDeviceId`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/attributes.h#L554)

<a id="contract-702a89fdc9f709a"></a> `device_attributes`。模板 `warp_size_t` 选择 `__dev_attr`；实例参数依此版声明顺序为 `::cudaDevAttrWarpSize`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/attributes.h#L334)

<a id="contract-15e57cf2bb315a1"></a> `device_type`。`device_type` 绑定 `double`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L158)

<a id="contract-4ec3624e31ff853"></a> `device_type`。`device_type` 绑定 `double`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L158)

<a id="contract-734b5ecffb0742d"></a> `device_type`。`device_type` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L146)

<a id="contract-e5bea849c4fb60f"></a> `device_type`。`device_type` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L146)

<a id="contract-ccc86cc653f3e6d"></a> `device_type`。`device_type` 绑定 `half_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L132)

<a id="contract-2e22353aeb9e58d"></a> `device_type`。`device_type` 绑定 `half_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L132)

<a id="contract-d5f70efe7b5fd0e"></a> `device_type`。`device_type` 绑定 `int64_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L108)

<a id="contract-dc7e3aa5efc59cf"></a> `device_type`。`device_type` 绑定 `int64_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L108)

<a id="contract-51aa2ebc63eb791"></a> `device_type`。`device_type` 绑定 `int8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L60)

<a id="contract-a155e01d49b61e7"></a> `device_type`。`device_type` 绑定 `int8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L60)

<a id="contract-66de7059ee575ab"></a> `device_type`。`device_type` 绑定 `uint64_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L120)

<a id="contract-643e9906382f44a"></a> `device_type`。`device_type` 绑定 `uint64_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L120)

<a id="contract-f3f4c59a6de125a"></a> `device_type`。`device_type` 绑定 `uint8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L72)

<a id="contract-6f47a9d85b5a9e5"></a> `device_type`。`device_type` 绑定 `uint8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L72)

<a id="contract-47e157074b29fa7"></a> `ep_kernels`。类型 `scale_t` 由 `kUseUE8M0` 选择。条件为真用 `uint8_t`，为假用 `float`。 [源中定义](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/nixl_ep_ll.cu#L90)

<a id="contract-245f91a9bf44562"></a> `exchange_data_t`。模板 `warp_exchange_t` 选择 `WarpExchange`；实例参数依此版声明顺序为 `InputT`, `ITEMS_PER_THREAD`, `LOGICAL_WARP_THREADS`, `Alg`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L59)

<a id="contract-5f358c3da178745"></a> `exchange_data_t`。模板 `warp_exchange_t` 选择 `WarpExchange`；实例参数依此版声明顺序为 `InputT`, `ITEMS_PER_THREAD`, `LOGICAL_WARP_THREADS`, `Alg`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L121)

<a id="contract-6067cb0f1d8a919"></a> `fn`。`accumulator_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env.cu#L178)

<a id="contract-c857fa5f963d8ca"></a> `fn`。`accumulator_t` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env.cu#L299)

<a id="contract-fa130e0731bc7eb"></a> `fp32`。`fp32` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/layer_norm/ln.h#L180)

<a id="contract-6c1b38b594ecc46"></a> `genericMoeGemmKernelLauncher`。模板 `MixedGemmArchTraits` 选择 `MixedGemmArchTraits`；实例参数依此版声明顺序为 `ElementType`, `CutlassWeightType`, `arch`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L116)

<a id="contract-bd4bb5bcdd3ebef"></a> `host_type`。`host_type` 绑定 `double`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L157)

<a id="contract-01fbdf5cd70204a"></a> `host_type`。`host_type` 绑定 `double`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L157)

<a id="contract-fd61cecc3cc0044"></a> `host_type`。`host_type` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L145)

<a id="contract-bf92cfdc1b9fb33"></a> `host_type`。`host_type` 绑定 `float`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L145)

<a id="contract-784c231aea649f4"></a> `host_type`。`host_type` 绑定 `half_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L131)

<a id="contract-ad99a21af3f2282"></a> `host_type`。`host_type` 绑定 `half_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L131)

<a id="contract-19f616d64c546e1"></a> `host_type`。`host_type` 绑定 `int64_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L107)

<a id="contract-3ce8a9b46ebe454"></a> `host_type`。`host_type` 绑定 `int64_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L107)

<a id="contract-41b324d0c8451be"></a> `host_type`。`host_type` 绑定 `int8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L59)

<a id="contract-dc9e623c4c059c9"></a> `host_type`。`host_type` 绑定 `int8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L59)

<a id="contract-5cdc83f18834bf1"></a> `host_type`。`host_type` 绑定 `uint64_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L119)

<a id="contract-b48714b4f05c5d7"></a> `host_type`。`host_type` 绑定 `uint64_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L119)

<a id="contract-84041e6207faec2"></a> `host_type`。`host_type` 绑定 `uint8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L71)

<a id="contract-516d149a68be612"></a> `host_type`。`host_type` 绑定 `uint8_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L71)

<a id="contract-f5660a454cc1884"></a> `index_t`。`index_t` 绑定 `int64_t`。整数下标的可表示范围取决于该位宽与有无符号。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/params.h#L20)

<a id="contract-f2980e451bdc598"></a> `index_t`。`index_t` 绑定 `int64_t`。整数下标的可表示范围取决于该位宽与有无符号。 [源中定义](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash.h#L22)

<a id="contract-8cbf3bc70216f45"></a> `integer_type`。`integer_type` 绑定 `int16_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L133)

<a id="contract-a84b86c1e01aef2"></a> `integer_type`。`integer_type` 绑定 `int16_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L177)

<a id="contract-64fc3d27d283bfb"></a> `integer_type`。`integer_type` 绑定 `int16_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/type_traits.h#L187)

<a id="contract-c88686716654aee"></a> `integer_type`。`integer_type` 绑定 `int16_t`。当前实例后续读写/类型转换必须保留此表示。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/type_traits.h#L133)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
