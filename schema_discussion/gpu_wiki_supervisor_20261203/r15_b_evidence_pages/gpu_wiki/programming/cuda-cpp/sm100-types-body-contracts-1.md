# SM100 · 类型如何绑定到实现（1）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-c8556df244e82c"></a> 在 `run_mha_fwd_` 实例中显式绑定 `100, cutlass::bfloat16_t, 128, 128, false, false, false, false`。对 attention 检查 head_dim、dtype 和布尔开关是否与调用一致；模板实例登记不能代替实际后端分发。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/instantiations/flash_fwd_hdim128_bf16_sm100.cu#L8)

<a id="body-ddf963abcd32a9"></a> `CollectiveBuilder`。`GmemTiledCopyB` 通过 `size` 计算所选 mode 大小。参与该映射的实参包括 `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L198)

<a id="body-2dad12833bb233"></a> `CollectiveBuilder`。`GmemTiledCopyB` 通过 `size` 计算所选 mode 大小。参与该映射的实参包括 `TileShape_MNK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L118)

<a id="body-7007a97f804b93"></a> `CollectiveBuilder`。`SmemLayout` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `cutlass::detail::is_major<0>(GmemStrideTypeD{})`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<_1, EpiTileM>>`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<EpiTileN, _1>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1757)

<a id="body-dcb9fc2c72b1a5"></a> `CollectiveBuilder`。`SmemLayout` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `cutlass::detail::is_major<0>(GmemStrideTypeD{})`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<_1, EpiTileM>>`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<EpiTileN, _1>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1756)

<a id="body-c318963677ce45"></a> `CollectiveBuilder`。`SmemLayout` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `cutlass::detail::is_major<0>(GmemStrideTypeD{})`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<_1, EpiTileM>>`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<EpiTileN, _1>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1757)

<a id="body-115dfea2ddd6c5"></a> `CollectiveBuilder`。`SmemLayout` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `cutlass::detail::is_major<0>(GmemStrideTypeD{})`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<_1, EpiTileM>>`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<EpiTileN, _1>>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1811)

<a id="body-b7824298c91ce6"></a> `CollectiveBuilder`。`SmemLayout` 通过 `conditional_t` 用逻辑坐标计算实际偏移，模板实参按此版声明的顺序为 `cutlass::detail::is_major<0>(GmemStrideTypeD{})`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<_1, EpiTileM>>`, `cute::Layout<cute::Shape<EpiTileM, EpiTileN>, cute::Stride<EpiTileN, _1>>`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1790)

<a id="body-8346f84890cbed"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L198)

<a id="body-aa289ff5167c70"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L152)

<a id="body-e4c8df3467f27b"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L198)

<a id="body-4259ec0a236078"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L146)

<a id="body-ce7dc84b63335a"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L198)

<a id="body-0533f59660306d"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L153)

<a id="body-5a756d9f273b6a"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L149)

<a id="body-f5901fda25c584"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L152)

<a id="body-385711c760bdbb"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L140)

<a id="body-d3a246fe123155"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L145)

<a id="body-b498870382cf3b"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L152)

<a id="body-54fc053b81a342"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L152)

<a id="body-cb44e97fdd5cc9"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L193)

<a id="body-7f5c0c35c9425a"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L140)

<a id="body-842a427f0bf128"></a> `CollectiveBuilder`。`TiledMma` 通过 `TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementPairA`, `ElementPairB`, `ElementAccumulator`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `Instr`, `KernelScheduleType`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L633)

<a id="body-9cb903f4ea5a16"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L148)

<a id="body-ad926fb45433d3"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L146)

<a id="body-2b870c3686aeab"></a> `CollectiveEpilogue`。`SmemLayoutC` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomC`, `StagesC`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L139)

<a id="body-8f4d39906878d4"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L152)

<a id="body-a87091617a0b4d"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L150)

<a id="body-1448a17b06bded"></a> `CollectiveEpilogue`。`SmemLayoutD` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomD`, `StagesC`, `StagesD`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_planar_complex_tma_warpspecialized.hpp#L143)

<a id="body-e21cd16d1da8d4"></a> `CollectiveMma`。`LoadShapeB_NK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `TileShape`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L123)

<a id="body-4583c8665f15a6"></a> `CollectiveMma`。`LoadShapeB_NK` 通过 `make_shape` 组装嵌套 shape。参与该映射的实参包括 `TileShape`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L130)

<a id="body-8fd88130d331e6"></a> `CollectiveMma`。`LoadSmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `LoadShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L185)

<a id="body-07aea3889cc698"></a> `CollectiveMma`。`LoadSmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `LoadShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L182)

<a id="body-1dc4ab3b4f1baf"></a> `CollectiveMma`。`LoadSmemLayoutA` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomA`, `LoadShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L182)

<a id="body-ff31b89dcfdcb9"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L236)

<a id="body-743c475c6dd940"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L195)

<a id="body-696bd8d4075e76"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L236)

<a id="body-119cac8871746f"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L195)

<a id="body-ac348233524fce"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L236)

<a id="body-b1089b5f56088b"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L198)

<a id="body-07608d26da93a7"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L195)

<a id="body-f3d432cfeb2df9"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L239)

<a id="body-fb28dc0870b659"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L195)

<a id="body-be8bd729c59b4d"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L195)

<a id="body-410967c0652d84"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L192)

<a id="body-d8aa8dfaf6c40c"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L192)

<a id="body-680bb1aa2c0028"></a> `CollectiveMma`。`LoadSmemLayoutB` 通过 `tile_to_shape` 重复基础布局直至给定 shape。参与该映射的实参包括 `SmemLayoutAtomB`, `LoadShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L237)

<a id="body-047ba2b50c6104"></a> `CollectiveMma`。`MmaSmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L180)

<a id="body-85adf494c8a333"></a> `CollectiveMma`。`MmaSmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L177)

<a id="body-edba40daf04473"></a> `CollectiveMma`。`MmaSmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `MmaShapeA_MK`, `Stages`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L177)

<a id="body-4a8567091cdb35"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L231)

<a id="body-a6a25e7d0a290f"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L190)

<a id="body-59e464d4a37a15"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L231)

<a id="body-8c78a40bfb769a"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L190)

<a id="body-bc481d25b952f3"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L231)

<a id="body-611374226d992f"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L193)

<a id="body-9e3082b2262946"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L190)

<a id="body-13a246737b6933"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L234)

<a id="body-9a169d2d5dd1fb"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L190)

<a id="body-d007ab710924f2"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L190)

<a id="body-5d1b9c34ece3d2"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L187)

<a id="body-e49800e5ead35b"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L187)

<a id="body-6e2ec7625ddbee"></a> `CollectiveMma`。`MmaSmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `MmaShapeB_NK`, `Stages`, `StrideB`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L232)

<a id="body-ffefd62daacb51"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm100BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(InternalLayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(InternalLayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L168)

<a id="body-aa3be55aa20fea"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm100BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(InternalLayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(InternalLayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L171)

<a id="body-680fba84d44e4d"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm100BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(InternalLayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(InternalLayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L168)

<a id="body-d03f7cbda76680"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm100BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(LayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(LayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L144)

<a id="body-3e47545502c663"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm100BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(LayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(LayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L144)

<a id="body-071fe8f22700c5"></a> `CollectiveMma`。`ScaleConfig` 通过 `Sm100BlockwiseScaleConfig` 决定缩放表示或分组，模板实参按此版声明的顺序为 `ScaleGranularityM`, `ScaleGranularityN`, `ScaleGranularityK`, `size<0,1>(LayoutSFA{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`, `size<0,1>(LayoutSFB{}.stride()) == 1 ? UMMA::Major::MN : UMMA::Major::K`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L147)

<a id="body-b841ef13553766"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L317)

<a id="body-905de35fa864fc"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L318)

<a id="body-d69a882abcc4ba"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L315)

<a id="body-8c468956340a1d"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`, `StrideA`, `_2`, `_1`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L315)

<a id="body-b51ed977878e66"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L225)

<a id="body-770eecfcd692bc"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L230)

<a id="body-61d9cf62c3b4be"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L244)

<a id="body-162df840921fa4"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L241)

<a id="body-43cc73448d8563"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L212)

<a id="body-0544e31e537ce3"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L240)

<a id="body-4bddcc6c4543b7"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L236)

<a id="body-56927b5a439cfb"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L236)

<a id="body-d8bfb37ef4e9f8"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L237)

<a id="body-94340590401f13"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L233)

<a id="body-b97206b6996e9a"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L239)

<a id="body-d7ddd3543bafe6"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L223)

<a id="body-7a9637cd458d01"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L236)

<a id="body-0ed7ffbea987d4"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L226)

<a id="body-58968c86e45e71"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L225)

<a id="body-9bc0c02dee4225"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L226)

<a id="body-72c12ade94b989"></a> `CollectiveMma`。`SmemLayoutACompute` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomACompute`, `CtaShapeA_MK`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L215)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
