# SM120 · 类型如何绑定到实现（1）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-d9b5e82388c3a1"></a> `BlockScaledConfig`。`sSFK_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L100)

<a id="body-77d287d225c6ef"></a> `BlockScaledConfig`。`sSFQ_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L78)

<a id="body-c532b9ce13e89c"></a> `BlockScaledConfig`。`sSFVt_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/quantization/fp4_layout.h#L122)

<a id="body-5f313ecd0a2023"></a> `CollectiveBuilder`。`KernelSchedule` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `IsCooperative`, `KernelTmaWarpSpecializedCooperativeSm120<SchedulerPipelineStageCount>`, `KernelTmaWarpSpecializedPingpongSm120<SchedulerPipelineStageCount>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L136)

<a id="body-e45bc5273e7600"></a> `CollectiveBuilder`。`KernelSchedule` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `IsCooperative`, `KernelTmaWarpSpecializedCooperativeSm120<SchedulerPipelineStageCount>`, `KernelTmaWarpSpecializedPingpongSm120<SchedulerPipelineStageCount>`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L142)

<a id="body-481954e3564149"></a> `CollectiveBuilder`。`KernelSchedule` 通过 `conditional_t` 设置任务调度，模板实参按此版声明的顺序为 `IsCooperative`, `KernelTmaWarpSpecializedCooperativeSm120<SchedulerPipelineStageCount>`, `KernelTmaWarpSpecializedPingpongSm120<SchedulerPipelineStageCount>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L142)

<a id="body-c7a097055789ec"></a> `CollectiveBuilder`。`sSF_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L202)

<a id="body-fdc1eb22fa3a5d"></a> `CollectiveBuilder`。`sSF_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L288)

<a id="body-7a208cb93f83f3"></a> `CollectiveBuilder`。`sSF_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L195)

<a id="body-d65471531dad7b"></a> `CollectiveBuilder`。`sSF_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L195)

<a id="body-5e80818bb4b629"></a> `CollectiveBuilder`。`sSF_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L195)

<a id="body-9829169e462f93"></a> `CollectiveBuilder`。`sSF_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L195)

<a id="body-6dcc4fe5c86c19"></a> `CollectiveBuilder`。`sSF_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L288)

<a id="body-f72e0fd1d0fa69"></a> `CollectiveBuilder`。`sSF_shapeK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `Blk_SF`, `MMA_NSF`, `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L288)

<a id="body-50914ed91da6f6"></a> `CollectiveMainloopFwd`。`LayoutDS` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomDS`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/mainloop.cuh#L56)

<a id="body-4120c228089e5d"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm120BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(InternalLayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(InternalLayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L146)

<a id="body-e1f97c940e9161"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm120BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(InternalLayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(InternalLayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L146)

<a id="body-08bc88d1d883b6"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm120BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(InternalLayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(InternalLayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L146)

<a id="body-da21a6b41a6fd1"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm120BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(InternalLayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(InternalLayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L146)

<a id="body-62d0ea23cd8ad6"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm120BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(LayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(LayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L140)

<a id="body-529d35f4bbca64"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm120BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(LayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(LayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L140)

<a id="body-25f3a0569401f5"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm120BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(LayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(LayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L140)

<a id="body-71ade2f01edd12"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm120BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(LayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(LayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L140)

<a id="body-28fcff40551f9a"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `StagesA`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L201)

<a id="body-474b3e31a73279"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `StagesA`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L171)

<a id="body-6e7b575bb62542"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `StagesA`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L202)

<a id="body-3c439e9e8ad58e"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `StagesA`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L171)

<a id="body-c131f9f718ba9b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `StagesA`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L171)

<a id="body-02ae01894c1219"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `StagesA`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L202)

<a id="body-13298ed4f52d88"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `StagesA`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L202)

<a id="body-3f423e1e098063"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L140)

<a id="body-ead6e76cc61e90"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L163)

<a id="body-c5df26c4c7cd79"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L190)

<a id="body-7b3bfeb1b016ab"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L190)

<a id="body-d169d3a4389b4a"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L140)

<a id="body-5894a9c1f0e016"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L185)

<a id="body-27fb646e4aa3e5"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L190)

<a id="body-e00a22701d8f3f"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L163)

<a id="body-fb9ef0031a286b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L185)

<a id="body-f9b914b8d0b77b"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L140)

<a id="body-d65db948d95ae2"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L185)

<a id="body-58f29e9dad8bad"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L163)

<a id="body-f09934b899ba58"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L190)

<a id="body-c5defebe755832"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L163)

<a id="body-b176ba442b0ec2"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L185)

<a id="body-d61729d0113e06"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L169)

<a id="body-a622134b723c26"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L145)

<a id="body-c1ff9e4c4096fb"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L169)

<a id="body-34d24ef6c42227"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L169)

<a id="body-f9717e13227827"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L169)

<a id="body-a3bd8a28f630d1"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShapeB`, `StagesB`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L205)

<a id="body-c3010139f1818c"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShapeB`, `StagesB`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L175)

<a id="body-88f34976fa616f"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShapeB`, `StagesB`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L206)

<a id="body-2c6154c4596fe6"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShapeB`, `StagesB`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L175)

<a id="body-ef572dd7e39204"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShapeB`, `StagesB`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L175)

<a id="body-308a505e8bdc61"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShapeB`, `StagesB`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L206)

<a id="body-1195a9dab32b6f"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShapeB`, `StagesB`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L206)

<a id="body-5a083a8c27f5c6"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L144)

<a id="body-cef3e8301554ba"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L167)

<a id="body-fde6bf9c2313d7"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L194)

<a id="body-a0aefe31f1bd1f"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L194)

<a id="body-ad4cfe7ab828cf"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L144)

<a id="body-23d331feb09e9e"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L189)

<a id="body-9390a6666f706e"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L194)

<a id="body-5bdcd2d4717e4b"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L167)

<a id="body-51b40cbda31a64"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L189)

<a id="body-15253f41d92cac"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L144)

<a id="body-fb599b6779e8f1"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L189)

<a id="body-a5c6a72b9311f5"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L167)

<a id="body-7ac4c45f15a856"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L194)

<a id="body-8ed326b7d6c8ec"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L167)

<a id="body-ba75e4b4345d72"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L189)

<a id="body-804e28eeaa4f9e"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L173)

<a id="body-6187cd0411bd6d"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L149)

<a id="body-3a7f8853840e45"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L173)

<a id="body-bdc485cd5ed225"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L173)

<a id="body-4a25548e751c12"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `TileShape`, `Stages`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L173)

<a id="body-402b9d24ff2c09"></a> `CollectiveMma`。`SmemLayoutE` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomE`, `TileShape`, `StagesE`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L270)

<a id="body-59f1bda2ad1abe"></a> `CollectiveMma`。`SmemLayoutE` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomE`, `TileShape`, `StagesE`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L230)

<a id="body-21a009d9f0d225"></a> `CollectiveMma`。`SmemLayoutE` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomE`, `TileShape`, `StagesE`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L271)

<a id="body-9c2e1032225c40"></a> `CollectiveMma`。`SmemLayoutE` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomE`, `TileShape`, `StagesE`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L230)

<a id="body-49a85bcb5a5c03"></a> `CollectiveMma`。`SmemLayoutE` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomE`, `TileShape`, `StagesE`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L230)

<a id="body-8153b1b4dd53ec"></a> `CollectiveMma`。`SmemLayoutE` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomE`, `TileShape`, `StagesE`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L271)

<a id="body-1a1bf22a7bab81"></a> `CollectiveMma`。`SmemLayoutE` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomE`, `TileShape`, `StagesE`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L271)

<a id="body-c45c81ccdd9902"></a> `DeviceGemmMxfp8GemmSm120_`。`Arch` 在编译时由 `cutlass::arch` 的 `Sm120` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm120.h#L84)

<a id="body-fdd479fcc191bf"></a> `MMA_Traits`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L401)

<a id="body-5f0c4e9bccdae3"></a> `MMA_Traits`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/common/cute_extension.h#L428)

<a id="body-d97efa69c532e4"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L483)

<a id="body-30cde3d9a1a090"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L553)

<a id="body-08fc61016bcb1b"></a> `Params`。`AtomShape_MNK` 在编译时由 `Atom` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L588)

[返回SM120 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
