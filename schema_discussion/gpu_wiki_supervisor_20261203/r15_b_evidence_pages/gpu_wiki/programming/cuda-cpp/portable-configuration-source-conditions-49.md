# PORTABLE · 内核配置如何取值（49）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-cf5ab060289f8"></a> `DefaultMmaCoreWithAccessSize`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L284)

<a id="rule-bda53f9446fde"></a> `DefaultMmaFromSharedMemory`。流水级数 `kStages` 取 `cutlass::const_min(Stages, kStagesMax)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1447)

<a id="rule-30b6fc4218de8"></a> `DefaultMmaFromSharedMemory`。流水级数 `kStages` 取 `cutlass::const_min(Stages, kStagesMax)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1447)

<a id="rule-2af1073e47b0b"></a> `DefaultMmaFromSharedMemory`。流水级数 `kStages` 取 `cutlass::const_min(Stages, kStagesMax)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1447)

<a id="rule-767ff49cad10f"></a> `DefaultSparseGemmWithVisitor`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_sparse_with_visitor.h#L170)

<a id="rule-c878fd433716e"></a> `DefaultSparseGemmWithVisitor`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_sparse_with_visitor.h#L170)

<a id="rule-6e87b958c7926"></a> `DefaultWarpIteratorAFromSharedMemory`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L88)

<a id="rule-e4bda4f038eba"></a> `DefaultWarpIteratorAFromSharedMemory`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L88)

<a id="rule-19eb5c32b284c"></a> `DefaultWarpIteratorAFromSharedMemory`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L88)

<a id="rule-23dc0dc8d1fb7"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L133)

<a id="rule-bab3ff7323144"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L133)

<a id="rule-cf087fb6ac42c"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<1, 1, 1>, RegularWarpIterator, Policy>`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L133)

<a id="rule-6604c8c756897"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<16, 16, 4>, RegularWarpIterator, Policy>`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L110)

<a id="rule-76c0ce67cbe86"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<16, 16, 4>, RegularWarpIterator, Policy>`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L110)

<a id="rule-09a2552b6493c"></a> `DefaultWarpIteratorAFromSharedMemory< WarpShape, cutlass::gemm::GemmShape<16, 16, 4>, RegularWarpIterator, Policy>`。warp 数 `kWarpSize` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/iterators/default_warp_iterator_from_smem.h#L110)

<a id="rule-8ebd80d64b497"></a> `DependentPythonOperator.specialize`。数据类型 `arg_dtypes` 取 `[]`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/cuda/coop/_types.py#L387)

<a id="rule-3fd2a862f7990"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileP` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kP`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L659)

<a id="rule-1871080c69104"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileP` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kP`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L887)

<a id="rule-f020e7928f7c3"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileP` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kP`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L659)

<a id="rule-3b9929ddf4a94"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileP` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kP`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L887)

<a id="rule-6fe0627a6dc22"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileP` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kP`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L659)

<a id="rule-a3cba29f94cd6"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileP` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kP`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L887)

<a id="rule-70555b206ec1c"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileQ` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kQ`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L660)

<a id="rule-7d00675980824"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileQ` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kQ`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L888)

<a id="rule-dcf7cebdc9c80"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileQ` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kQ`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L660)

<a id="rule-6cf64934af47d"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileQ` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kQ`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L888)

<a id="rule-08d909228121f"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileQ` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kQ`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L660)

<a id="rule-803fe88834389"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。tile 配置 `TileQ` 取 `cutlass::conv::threadblock::detail::SimtWarpShape<WarpShape::kM, WarpNumThreadsM>::kQ`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L888)

<a id="rule-052b8d620d8c4"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L662)

<a id="rule-544b4415649e4"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L893)

<a id="rule-8ca64011551e6"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L662)

<a id="rule-7b50c7c59ae55"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L893)

<a id="rule-758f4994035b1"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L662)

<a id="rule-1157306e5145d"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L893)

<a id="rule-54c3cfdf2f0a5"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L663)

<a id="rule-f8dc486a9d5a9"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L894)

<a id="rule-767aed925b654"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L663)

<a id="rule-cd57570560704"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L894)

<a id="rule-d9d527f1c7125"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L663)

<a id="rule-68de51c63c5ab"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L894)

<a id="rule-20f045f76d81f"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程布局 `GroupsPerThread` 取 `sizeof(ElementB) > 1 ? 2 : 4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L650)

<a id="rule-7c74f42de07a1"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程布局 `GroupsPerThread` 取 `sizeof(ElementB) > 1 ? 2 : 4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L882)

<a id="rule-09757ffab101f"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程布局 `GroupsPerThread` 取 `sizeof(ElementB) > 1 ? 2 : 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L650)

<a id="rule-35fd89ac00df8"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程布局 `GroupsPerThread` 取 `sizeof(ElementB) > 1 ? 2 : 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L882)

<a id="rule-88c6a02063ab5"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程布局 `GroupsPerThread` 取 `sizeof(ElementB) > 1 ? 2 : 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L650)

<a id="rule-ef20f7c7ed1de"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程布局 `GroupsPerThread` 取 `sizeof(ElementB) > 1 ? 2 : 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L882)

<a id="rule-59337baab7c5f"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `kWarpSize / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L653)

<a id="rule-eb084b0bee02f"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `kWarpSize / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L885)

<a id="rule-af1ea8c5397cd"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `kWarpSize / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L653)

<a id="rule-ae19951ad4c83"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `kWarpSize / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L885)

<a id="rule-2696595abacc4"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `kWarpSize / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L653)

<a id="rule-4a2f6ef152d83"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `kWarpSize / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L885)

<a id="rule-0fa6f23a5339a"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `cutlass::const_min(WarpShape::kN / GroupsPerThread, kWarpSize)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L652)

<a id="rule-20828ff2c6821"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `cutlass::const_min(WarpShape::kN / GroupsPerThread, kWarpSize)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L884)

<a id="rule-acf8fd8ddd153"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `cutlass::const_min(WarpShape::kN / GroupsPerThread, kWarpSize)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L652)

<a id="rule-5a283bf19b41b"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `cutlass::const_min(WarpShape::kN / GroupsPerThread, kWarpSize)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L884)

<a id="rule-a8aa52b341933"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `cutlass::const_min(WarpShape::kN / GroupsPerThread, kWarpSize)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L652)

<a id="rule-5dd8d4534f2f5"></a> `DepthwiseDirectConvMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `cutlass::const_min(WarpShape::kN / GroupsPerThread, kWarpSize)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L884)

<a id="rule-58894459f691a"></a> `DepthwiseMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L455)

<a id="rule-58c3c5ca15fd4"></a> `DepthwiseMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L455)

<a id="rule-3fa808955981d"></a> `DepthwiseMmaCoreWithLaneAccessSize`。坐标布局 `LaneLayout` 取 `ThreadTileM > 4 && ThreadTileN > 4 ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L455)

<a id="rule-14f0c3d18bff7"></a> `DepthwiseMmaCoreWithLaneAccessSize`。数量 `numElementsA` 取 `kLaneAccessSizeA / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L456)

<a id="rule-f8e4de98fc783"></a> `DepthwiseMmaCoreWithLaneAccessSize`。数量 `numElementsA` 取 `kLaneAccessSizeA / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L456)

<a id="rule-e0e107bc5162e"></a> `DepthwiseMmaCoreWithLaneAccessSize`。数量 `numElementsA` 取 `kLaneAccessSizeA / sizeof_bits<ElementA>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L456)

<a id="rule-5654a1b1e2832"></a> `DepthwiseMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L457)

<a id="rule-f69c679e842df"></a> `DepthwiseMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L457)

<a id="rule-9657a17e99305"></a> `DepthwiseMmaCoreWithLaneAccessSize`。数量 `numElementsB` 取 `kLaneAccessSizeB / sizeof_bits<ElementB>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L457)

<a id="rule-4719a8601d9dc"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L451)

<a id="rule-5e51e44bfb82e"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L451)

<a id="rule-90069184802e4"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程布局 `ThreadTileM` 取 `WarpShape::kM / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L451)

<a id="rule-9f90aa3e5d613"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L452)

<a id="rule-6dff73942e0ab"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L452)

<a id="rule-4a108a7cfa8b3"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程布局 `ThreadTileN` 取 `WarpShape::kN / WarpNumThreadsN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L452)

<a id="rule-82175d7de9b92"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `cutlass::gemm::threadblock::detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L449)

<a id="rule-d920e2508d164"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `cutlass::gemm::threadblock::detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L449)

<a id="rule-f86b7345320f6"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsM` 取 `cutlass::gemm::threadblock::detail::simt_get_warp_threads_m<WarpShape>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L449)

<a id="rule-842be3bec7f20"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L450)

<a id="rule-8d7a0e6e47a03"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L450)

<a id="rule-53100c821bc99"></a> `DepthwiseMmaCoreWithLaneAccessSize`。线程数 `WarpNumThreadsN` 取 `kWarpSize / WarpNumThreadsM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/depthwise_mma_core_with_lane_access_size.h#L450)

<a id="rule-256ebea80b347"></a> `DeviceFor::ForEachInLayout`。坐标布局 `is_layout_right` 取 `::cuda::std::__is_cuda_std_layout_right_mapping_v<LayoutMapping>`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_for.cuh#L1069)

<a id="rule-2cd7f53b9f745"></a> `DeviceRleDispatch`。线程数 `init_kernel_threads` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_rle.cuh#L268)

<a id="rule-5e28fbdb7f210"></a> `DeviceRleDispatch::Invoke`。尺寸 `tile_size` 取 `static_cast<global_offset_t>(block_threads * items_per_thread)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_rle.cuh#L332)

<a id="rule-70970ccb8d7c3"></a> `DeviceRleDispatch::Invoke`。线程布局 `items_per_thread` 取 `ActivePolicyT::RleSweepPolicyT::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_rle.cuh#L331)

<a id="rule-99e7a03a39fc7"></a> `DeviceRleDispatch::Invoke`。线程数 `block_threads` 取 `ActivePolicyT::RleSweepPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_rle.cuh#L330)

<a id="rule-2be5d998228e3"></a> `DispatchAdjacentDifference::Invoke`。tile 配置 `num_tiles` 取 `static_cast<int>(::cuda::ceil_div(num_items, tile_size))`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_adjacent_difference.cuh#L138)

<a id="rule-379ba22f3af15"></a> `DispatchAdjacentDifference::Invoke`。尺寸 `tile_size` 取 `AdjacentDifferencePolicyT::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_adjacent_difference.cuh#L137)

<a id="rule-90996ac506ef2"></a> `DispatchAdjacentDifference::Invoke`。分支 `条件分支 (AliasOpt == MayAlias::Yes)`。块配置 `init_block_size` 取 `AgentDifferenceInitT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_adjacent_difference.cuh#L177)

<a id="rule-c0020ab089588"></a> `DispatchBatchMemcpy::Invoke`。线程数 `BLEV_BLOCK_THREADS` 取 `ActivePolicyT::AgentLargeBufferPolicyT::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L492)

<a id="rule-16ad3df24931c"></a> `DispatchFixedSizeSegmentedReduce::InvokePasses`。tile 配置 `medium_items_per_tile` 取 `ActivePolicyT::MediumReducePolicy::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_fixed_size_segmented_reduce.cuh#L184)

<a id="rule-8680a9180b41d"></a> `DispatchFixedSizeSegmentedReduce::InvokePasses`。tile 配置 `small_items_per_tile` 取 `ActivePolicyT::SmallReducePolicy::ITEMS_PER_TILE`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_fixed_size_segmented_reduce.cuh#L183)

<a id="rule-ee13e9da36e4e"></a> `DispatchMergeSort::Invoke`。线程数 `threads_per_partition_block` 取 `256`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_merge_sort.cuh#L311)

<a id="rule-fb75ca9d27228"></a> `DispatchRadixSort::__invoke_onesweep`。tile 配置 `ONESWEEP_TILE_ITEMS` 取 `ONESWEEP_ITEMS_PER_THREAD * ONESWEEP_BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L642)

<a id="rule-d457d0e4d390d"></a> `DispatchRadixSort::__invoke_onesweep`。线程布局 `ONESWEEP_ITEMS_PER_THREAD` 取 `policy.onesweep.items_per_thread`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L640)

<a id="rule-5a0be4cfd032b"></a> `DispatchRadixSort::__invoke_onesweep`。线程数 `HISTO_BLOCK_THREADS` 取 `policy.histogram.block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L709)

<a id="rule-9b1ccc20f7f51"></a> `DispatchRadixSort::__invoke_onesweep`。线程数 `ONESWEEP_BLOCK_THREADS` 取 `policy.onesweep.block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L641)

<a id="rule-745f95703f1b9"></a> `DispatchRadixSort::__invoke_onesweep`。线程数 `SCAN_BLOCK_THREADS` 取 `policy.exclusive_sum.block_threads`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L744)

<a id="rule-8f52d7478b164"></a> `DispatchReduceByKey`。线程数 `INIT_KERNEL_THREADS` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_by_key.cuh#L302)

<a id="rule-bb6cdfbd59d3d"></a> `DispatchReduceByKey::Invoke`。线程布局 `items_per_thread` 取 `vsmem_helper_t::agent_policy_t::ITEMS_PER_THREAD`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_by_key.cuh#L367)

<a id="rule-23effa49d80dc"></a> `DispatchReduceByKey::Invoke`。线程数 `block_threads` 取 `vsmem_helper_t::agent_policy_t::BLOCK_THREADS`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_by_key.cuh#L366)

<a id="rule-2a866ea5f709e"></a> `DispatchScan`。线程数 `INIT_KERNEL_THREADS` 取 `128`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan.cuh#L147)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
