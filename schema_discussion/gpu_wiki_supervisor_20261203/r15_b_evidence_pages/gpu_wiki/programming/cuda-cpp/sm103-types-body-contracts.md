# SM103 · 类型如何绑定到实现

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-f50cc42c5fc6cf"></a> `CollectiveBuilder`。`TiledMma` 通过 `Sm103TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementAMma`, `ElementBMma`, `ElementAccumulator`, `ElementSF`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `SFVectorSize`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L390)

<a id="body-e32eab51af93bd"></a> `CollectiveBuilder`。`TiledMma` 通过 `Sm103TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementAMma`, `ElementBMma`, `ElementAccumulator`, `ElementSF`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `SFVectorSize`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L390)

<a id="body-e61ce7fcb6709f"></a> `CollectiveBuilder`。`TiledMma` 通过 `Sm103TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementAMma`, `ElementBMma`, `ElementAccumulator`, `ElementSF`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `SFVectorSize`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L387)

<a id="body-81dd23d28dce45"></a> `CollectiveBuilder`。`TiledMma` 通过 `Sm103TrivialBlockscaledMma` 计算或选择参与的 tile，模板实参按此版声明的顺序为 `ElementAMma`, `ElementBMma`, `ElementAccumulator`, `ElementSF`, `TileShape_MNK`, `ClusterShape_MNK`, `UmmaMajorA`, `UmmaMajorB`, `SFVectorSize`, `BuilderScheduleTag`, `is_2sm`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L390)

<a id="body-e91beac526bbb5"></a> `CollectiveMma`。`SmemLayoutA_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `StrideA`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L231)

<a id="body-61dc66b26873a9"></a> `CollectiveMma`。`SmemLayoutA_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `StrideA`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L234)

<a id="body-3a9aefde5d2c6d"></a> `CollectiveMma`。`SmemLayoutA_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `StrideA`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L231)

<a id="body-a2bf33ba9ff8f5"></a> `CollectiveMma`。`SmemLayoutA_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L233)

<a id="body-8fd6e66cb7f77c"></a> `CollectiveMma`。`SmemLayoutA_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L236)

<a id="body-828f8c91037b43"></a> `CollectiveMma`。`SmemLayoutA_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L233)

<a id="body-90bf626ed78140"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `StrideA`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L227)

<a id="body-d390a9a00c50f3"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `StrideA`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L230)

<a id="body-a1ddb7bb82f330"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `StrideA`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L227)

<a id="body-a7cfc16b29bb19"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L229)

<a id="body-75b391517c03e7"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L232)

<a id="body-1bffc38fbacfff"></a> `CollectiveMma`。`SmemLayoutA` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomA`, `CtaShape_MNK`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L229)

<a id="body-06757770f2be4a"></a> `CollectiveMma`。`SmemLayoutB_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `StrideB`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L240)

<a id="body-0313c364cd8e2b"></a> `CollectiveMma`。`SmemLayoutB_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `StrideB`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L243)

<a id="body-5ea864456bcb00"></a> `CollectiveMma`。`SmemLayoutB_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `StrideB`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L240)

<a id="body-d3b290cca7b39b"></a> `CollectiveMma`。`SmemLayoutB_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L242)

<a id="body-154f78cd13d016"></a> `CollectiveMma`。`SmemLayoutB_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L245)

<a id="body-c3e9c21f94f8c0"></a> `CollectiveMma`。`SmemLayoutB_tma` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L242)

<a id="body-353b8d9b56b59b"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `StrideB`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L236)

<a id="body-6157d31903f5a6"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `StrideB`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L239)

<a id="body-8dac722ef81b01"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `StrideB`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L236)

<a id="body-e7dbb570a50f36"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L238)

<a id="body-5804f7e35035c5"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L241)

<a id="body-88c47db2e61b27"></a> `CollectiveMma`。`SmemLayoutB` 通过 `tile_to_mma_shape` 把基础 atom 布局铺到选定的 MMA 几何。参与该映射的实参包括 `SmemLayoutAtomB`, `CtaShape_MNK`, `TiledMma`, `_16`, `_1`, `_8`, `_2`, `_3`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L238)

<a id="body-678d10ec5e01bd"></a> `CollectiveMma`。`SmemLayoutSFA` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L250)

<a id="body-3b93899cb91215"></a> `CollectiveMma`。`SmemLayoutSFA` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L253)

<a id="body-7d1ffeaf3d9709"></a> `CollectiveMma`。`SmemLayoutSFA` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L248)

<a id="body-51b1f40fee0d5b"></a> `CollectiveMma`。`SmemLayoutSFA` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L251)

<a id="body-909e382456d6aa"></a> `CollectiveMma`。`SmemLayoutSFA` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L250)

<a id="body-65e1ed33870e19"></a> `CollectiveMma`。`SmemLayoutSFA` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFA`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L248)

<a id="body-bd1855a38b98a1"></a> `CollectiveMma`。`SmemLayoutSFB` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L254)

<a id="body-7c2de89384bc82"></a> `CollectiveMma`。`SmemLayoutSFB` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L257)

<a id="body-96a1d32e40ccec"></a> `CollectiveMma`。`SmemLayoutSFB` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L252)

<a id="body-00ee5c389f5bc3"></a> `CollectiveMma`。`SmemLayoutSFB` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L255)

<a id="body-3e2efc730a0f93"></a> `CollectiveMma`。`SmemLayoutSFB` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L254)

<a id="body-315de7d2200a44"></a> `CollectiveMma`。`SmemLayoutSFB` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `SmemLayoutAtomSFB`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L252)

<a id="body-4a25acf949cdf6"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L244)

<a id="body-6b57f59f3a5668"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L244)

<a id="body-0b35b6d00a1290"></a> `MMA2SMConfig`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementA`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L244)

<a id="body-85e47bca1f61dd"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L245)

<a id="body-627fcf64890113"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L245)

<a id="body-0460a5eec12675"></a> `MMA2SMConfig`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementB`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L245)

<a id="body-f76ed13583a70b"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L247)

<a id="body-3232ddc9d60cee"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L247)

<a id="body-c8833a7f764a7a"></a> `MMA2SMConfig`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::ElementC`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L247)

<a id="body-c1b07797e3dc0c"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L248)

<a id="body-0dbb2dbf9c1ec3"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L248)

<a id="body-bc903daf88722e"></a> `MMA2SMConfig`。`HostTensorD` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::EpilogueOutputOp::ElementOutput`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L248)

<a id="body-4fbc05afbd6be4"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L246)

<a id="body-41846ef1662024"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L246)

<a id="body-63b31f7dfe0fd9"></a> `MMA2SMConfig`。`HostTensorSF` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `Gemm::GemmKernel::ElementSF`, `cutlass::layout::PackedVectorLayout`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L246)

<a id="body-6b087a6e58be05"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L350)

<a id="body-f4db3d2a173d10"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L353)

<a id="body-93915a5dbccae1"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L339)

<a id="body-887ba32439e52c"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L342)

<a id="body-383d844566e8f2"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L350)

<a id="body-68ffab8b4b15da"></a> `Params`。`ClusterLayoutSfb_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMMA_SF`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L339)

<a id="body-7abbb821655461"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L347)

<a id="body-56a1a2c633592d"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L350)

<a id="body-919533a67187c7"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L336)

<a id="body-c66a39279c7d85"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L339)

<a id="body-58afd61f3b43b9"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L347)

<a id="body-58a6ecb151aaad"></a> `Params`。`ClusterLayout_VMNK` 通过 `make_layout` 组合坐标嵌套、原布局与步长。参与该映射的实参包括 `ClusterShape`, `TiledMma`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L336)

<a id="body-f12dc5e19754e2"></a> `SMTypeAdapter_sm103`。`Arch` 在编译时由 `cutlass::arch` 的 `Sm103` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L111)

[返回SM103 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
