# SM103 collective · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-b937d773651487"></a> **`::load_ab`**。

<a id="type-b937d773651487-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1040)

<a id="type-6ba906fb092336"></a> **`::load_ab`**。

<a id="type-6ba906fb092336-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1043)

<a id="type-fa445100c8b28d"></a> **`::load_ab`**。

<a id="type-fa445100c8b28d-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L906)

<a id="type-90e5624e1d0d8d"></a> **`::load_ab`**。

<a id="type-90e5624e1d0d8d-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L909)

<a id="type-a249c349bd24d8"></a> **`::load_ab`**。

<a id="type-a249c349bd24d8-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1040)

<a id="type-b74fe9cacd80d6"></a> **`::load_ab`**。

<a id="type-b74fe9cacd80d6-2a5f67"></a> 同步对象 `BarrierType` 随 `MainloopABPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L906)

<a id="type-7a89a732e275e8"></a> **`::load_sf`**。

<a id="type-7a89a732e275e8-dae874"></a> 同步对象 `BarrierType` 随 `MainloopSFPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1120)

<a id="type-ac40cc65c8d5b7"></a> **`::load_sf`**。

<a id="type-ac40cc65c8d5b7-dae874"></a> 同步对象 `BarrierType` 随 `MainloopSFPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1123)

<a id="type-031c01274730c4"></a> **`::load_sf`**。

<a id="type-031c01274730c4-dae874"></a> 同步对象 `BarrierType` 随 `MainloopSFPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L974)

<a id="type-bcaa3c3162f6d8"></a> **`::load_sf`**。

<a id="type-bcaa3c3162f6d8-dae874"></a> 同步对象 `BarrierType` 随 `MainloopSFPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L977)

<a id="type-465684cd24d820"></a> **`::load_sf`**。

<a id="type-465684cd24d820-dae874"></a> 同步对象 `BarrierType` 随 `MainloopSFPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1120)

<a id="type-8099ac6be89816"></a> **`::load_sf`**。

<a id="type-8099ac6be89816-dae874"></a> 同步对象 `BarrierType` 随 `MainloopSFPipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L974)

<a id="type-9291499c9228b5"></a> **`::mma_init`**。

<a id="type-9291499c9228b5-d9f1bf"></a> 矩阵乘加路径 `MmaIterShapeSFA` 在此特化采用 `decltype(sSFA_iter_shape)`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L945)

<a id="type-9291499c9228b5-47503a"></a> 矩阵乘加路径 `MmaIterShapeSFB` 在此特化采用 `decltype(sSFB_iter_shape)`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L946)

<a id="type-411db5085f8e5d"></a> **`::mma_init`**。

<a id="type-411db5085f8e5d-d9f1bf"></a> 矩阵乘加路径 `MmaIterShapeSFA` 在此特化采用 `decltype(sSFA_iter_shape)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L948)

<a id="type-411db5085f8e5d-47503a"></a> 矩阵乘加路径 `MmaIterShapeSFB` 在此特化采用 `decltype(sSFB_iter_shape)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L949)

<a id="type-6264b37e3e383c"></a> **`::mma_init`**。

<a id="type-6264b37e3e383c-d9f1bf"></a> 矩阵乘加路径 `MmaIterShapeSFA` 在此特化采用 `decltype(sSFA_iter_shape)`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L815)

<a id="type-6264b37e3e383c-47503a"></a> 矩阵乘加路径 `MmaIterShapeSFB` 在此特化采用 `decltype(sSFB_iter_shape)`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L816)

<a id="type-633efdadcb55cf"></a> **`::mma_init`**。

<a id="type-633efdadcb55cf-d9f1bf"></a> 矩阵乘加路径 `MmaIterShapeSFA` 在此特化采用 `decltype(sSFA_iter_shape)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L818)

<a id="type-633efdadcb55cf-47503a"></a> 矩阵乘加路径 `MmaIterShapeSFB` 在此特化采用 `decltype(sSFB_iter_shape)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L819)

<a id="type-a5c36a9f9a0afb"></a> **`::mma_init`**。

<a id="type-a5c36a9f9a0afb-d9f1bf"></a> 矩阵乘加路径 `MmaIterShapeSFA` 在此特化采用 `decltype(sSFA_iter_shape)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L945)

<a id="type-a5c36a9f9a0afb-47503a"></a> 矩阵乘加路径 `MmaIterShapeSFB` 在此特化采用 `decltype(sSFB_iter_shape)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L946)

<a id="type-f6e696ebf41769"></a> **`::mma_init`**。

<a id="type-f6e696ebf41769-d9f1bf"></a> 矩阵乘加路径 `MmaIterShapeSFA` 在此特化采用 `decltype(sSFA_iter_shape)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L815)

<a id="type-f6e696ebf41769-47503a"></a> 矩阵乘加路径 `MmaIterShapeSFB` 在此特化采用 `decltype(sSFB_iter_shape)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L816)

<a id="type-4f166cc2d634f2"></a> **`::sm103_make_blockscaled_1sm_tiled_mma`**。

<a id="type-4f166cc2d634f2-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L104)

<a id="type-98257b1c784c48"></a> **`::sm103_make_blockscaled_1sm_tiled_mma`**。

<a id="type-98257b1c784c48-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L104)

<a id="type-da60ed23251907"></a> **`::sm103_make_blockscaled_1sm_tiled_mma`**。

<a id="type-da60ed23251907-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L104)

<a id="type-277e9519c3ea22"></a> **`::sm103_make_blockscaled_1sm_tiled_mma`**。

<a id="type-277e9519c3ea22-1bf12d"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<ClusterShape_MNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L104)

<a id="type-c865f62584ae4b"></a> **`::sm103_make_blockscaled_2sm_tiled_mma`**。

<a id="type-c865f62584ae4b-62d7bb"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<decltype(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L135)

<a id="type-d48eb3aaee0bf1"></a> **`::sm103_make_blockscaled_2sm_tiled_mma`**。

<a id="type-d48eb3aaee0bf1-62d7bb"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<decltype(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L135)

<a id="type-781b08bcf8cdc6"></a> **`::sm103_make_blockscaled_2sm_tiled_mma`**。

<a id="type-781b08bcf8cdc6-62d7bb"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<decltype(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L135)

<a id="type-a7e63d2d704668"></a> **`::sm103_make_blockscaled_2sm_tiled_mma`**。

<a id="type-a7e63d2d704668-62d7bb"></a> `AtomLayout_MNK` 的坐标映射在该实例绑定为 `Layout<decltype(shape_div(ClusterShape_MNK{}, Shape<_2,_1,_1>{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L135)

<a id="type-411d413312a3ca"></a> **`CollectiveBuilder`**。

<a id="type-411d413312a3ca-86a48c"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, false /*UseQmma=false*/>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L381)

<a id="type-411d413312a3ca-891f87"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, false /*UseQmma=false*/>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L382)

<a id="type-411d413312a3ca-3b9469"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L395)

<a id="type-411d413312a3ca-6eb8a4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L397)

<a id="type-411d413312a3ca-f68807"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L399)

<a id="type-411d413312a3ca-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L403)

<a id="type-411d413312a3ca-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L406)

<a id="type-411d413312a3ca-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L409)

<a id="type-411d413312a3ca-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L412)

<a id="type-411d413312a3ca-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L415)

<a id="type-411d413312a3ca-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L418)

<a id="type-411d413312a3ca-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L421)

<a id="type-411d413312a3ca-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L422)

<a id="type-411d413312a3ca-107628"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `UMMA::Layout_K_SW128_Atom<ElementAMma_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L427)

<a id="type-411d413312a3ca-145cf9"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(detail::sm103_sfa_smem_atom_layout<Sm1xxBlkScaledConfig,MmaShapeA_MK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L431)

<a id="type-411d413312a3ca-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L432)

<a id="type-411d413312a3ca-22f898"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `UMMA::Layout_K_SW128_Atom<ElementBMma_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L438)

<a id="type-411d413312a3ca-60b691"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(detail::sm103_sfb_smem_atom_layout<Sm1xxBlkScaledConfig,decltype(select<1,2>(TileShape_MNK{})),SFVectorSize>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L442)

<a id="type-411d413312a3ca-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L443)

<a id="type-411d413312a3ca-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L450)

<a id="type-411d413312a3ca-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L451)

<a id="type-411d413312a3ca-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L452)

<a id="type-411d413312a3ca-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L453)

<a id="type-411d413312a3ca-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L454)

<a id="type-411d413312a3ca-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L455)

<a id="type-411d413312a3ca-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L456)

<a id="type-411d413312a3ca-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L457)

<a id="type-411d413312a3ca-f3a77c"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<Int<MMA_M>, Int<MMA_N/size(AtomThrID{})>, _128>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L502)

<a id="type-969fb69f28b1fb"></a> **`CollectiveBuilder`**。

<a id="type-969fb69f28b1fb-86a48c"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, false /*UseQmma=false*/>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L381)

<a id="type-969fb69f28b1fb-891f87"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, false /*UseQmma=false*/>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L382)

<a id="type-969fb69f28b1fb-3b9469"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L395)

<a id="type-969fb69f28b1fb-6eb8a4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L397)

<a id="type-969fb69f28b1fb-f68807"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L399)

<a id="type-969fb69f28b1fb-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L403)

<a id="type-969fb69f28b1fb-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L406)

<a id="type-969fb69f28b1fb-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L409)

<a id="type-969fb69f28b1fb-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L412)

<a id="type-969fb69f28b1fb-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L415)

<a id="type-969fb69f28b1fb-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L418)

<a id="type-969fb69f28b1fb-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L421)

<a id="type-969fb69f28b1fb-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L422)

<a id="type-969fb69f28b1fb-107628"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `UMMA::Layout_K_SW128_Atom<ElementAMma_SmemAllocType>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L427)

<a id="type-969fb69f28b1fb-145cf9"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(detail::sm103_sfa_smem_atom_layout<Sm1xxBlkScaledConfig,MmaShapeA_MK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L431)

<a id="type-969fb69f28b1fb-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L432)

<a id="type-969fb69f28b1fb-22f898"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `UMMA::Layout_K_SW128_Atom<ElementBMma_SmemAllocType>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L438)

<a id="type-969fb69f28b1fb-60b691"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(detail::sm103_sfb_smem_atom_layout<Sm1xxBlkScaledConfig,decltype(select<1,2>(TileShape_MNK{})),SFVectorSize>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L442)

<a id="type-969fb69f28b1fb-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L443)

<a id="type-969fb69f28b1fb-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L450)

<a id="type-969fb69f28b1fb-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L451)

<a id="type-969fb69f28b1fb-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L452)

<a id="type-969fb69f28b1fb-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L453)

<a id="type-969fb69f28b1fb-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L454)

<a id="type-969fb69f28b1fb-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L455)

<a id="type-969fb69f28b1fb-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L456)

<a id="type-969fb69f28b1fb-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L457)

<a id="type-969fb69f28b1fb-f3a77c"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<Int<MMA_M>, Int<MMA_N/size(AtomThrID{})>, _128>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L504)

<a id="type-e310aba4ef8af7"></a> **`CollectiveBuilder`**。

<a id="type-e310aba4ef8af7-86a48c"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, false /*UseQmma=false*/>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L378)

<a id="type-e310aba4ef8af7-891f87"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, false /*UseQmma=false*/>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L379)

<a id="type-e310aba4ef8af7-3b9469"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L392)

<a id="type-e310aba4ef8af7-6eb8a4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L394)

<a id="type-e310aba4ef8af7-f68807"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L396)

<a id="type-e310aba4ef8af7-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L400)

<a id="type-e310aba4ef8af7-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L403)

<a id="type-e310aba4ef8af7-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L406)

<a id="type-e310aba4ef8af7-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L409)

<a id="type-e310aba4ef8af7-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L412)

<a id="type-e310aba4ef8af7-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L415)

<a id="type-e310aba4ef8af7-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L418)

<a id="type-e310aba4ef8af7-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L419)

<a id="type-e310aba4ef8af7-107628"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `UMMA::Layout_K_SW128_Atom<ElementAMma_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L424)

<a id="type-e310aba4ef8af7-145cf9"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(detail::sm103_sfa_smem_atom_layout<Sm1xxBlkScaledConfig,MmaShapeA_MK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L428)

<a id="type-e310aba4ef8af7-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L429)

<a id="type-e310aba4ef8af7-22f898"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `UMMA::Layout_K_SW128_Atom<ElementBMma_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L435)

<a id="type-e310aba4ef8af7-60b691"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(detail::sm103_sfb_smem_atom_layout<Sm1xxBlkScaledConfig,decltype(select<1,2>(TileShape_MNK{})),SFVectorSize>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L439)

<a id="type-e310aba4ef8af7-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L440)

<a id="type-e310aba4ef8af7-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L447)

<a id="type-e310aba4ef8af7-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L448)

<a id="type-e310aba4ef8af7-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L449)

<a id="type-e310aba4ef8af7-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L450)

<a id="type-e310aba4ef8af7-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L451)

<a id="type-e310aba4ef8af7-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L452)

<a id="type-e310aba4ef8af7-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L453)

<a id="type-e310aba4ef8af7-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L454)

<a id="type-e310aba4ef8af7-f3a77c"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<Int<MMA_M>, Int<MMA_N/size(AtomThrID{})>, _128>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L500)

<a id="type-2f8729ed3690d9"></a> **`CollectiveBuilder`**。

<a id="type-2f8729ed3690d9-86a48c"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, false /*UseQmma=false*/>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L381)

<a id="type-2f8729ed3690d9-891f87"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, false /*UseQmma=false*/>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L382)

<a id="type-2f8729ed3690d9-3b9469"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L395)

<a id="type-2f8729ed3690d9-6eb8a4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L397)

<a id="type-2f8729ed3690d9-f68807"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L399)

<a id="type-2f8729ed3690d9-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L403)

<a id="type-2f8729ed3690d9-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L406)

<a id="type-2f8729ed3690d9-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L409)

<a id="type-2f8729ed3690d9-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L412)

<a id="type-2f8729ed3690d9-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L415)

<a id="type-2f8729ed3690d9-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L418)

<a id="type-2f8729ed3690d9-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L421)

<a id="type-2f8729ed3690d9-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L422)

<a id="type-2f8729ed3690d9-107628"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `UMMA::Layout_K_SW128_Atom<ElementAMma_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L427)

<a id="type-2f8729ed3690d9-145cf9"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(detail::sm103_sfa_smem_atom_layout<Sm1xxBlkScaledConfig,MmaShapeA_MK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L431)

<a id="type-2f8729ed3690d9-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L432)

<a id="type-2f8729ed3690d9-22f898"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `UMMA::Layout_K_SW128_Atom<ElementBMma_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L438)

<a id="type-2f8729ed3690d9-60b691"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(detail::sm103_sfb_smem_atom_layout<Sm1xxBlkScaledConfig,decltype(select<1,2>(TileShape_MNK{})),SFVectorSize>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L442)

<a id="type-2f8729ed3690d9-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L443)

<a id="type-2f8729ed3690d9-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L450)

<a id="type-2f8729ed3690d9-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L451)

<a id="type-2f8729ed3690d9-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L452)

<a id="type-2f8729ed3690d9-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L453)

<a id="type-2f8729ed3690d9-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L454)

<a id="type-2f8729ed3690d9-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L455)

<a id="type-2f8729ed3690d9-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L456)

<a id="type-2f8729ed3690d9-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L457)

<a id="type-2f8729ed3690d9-f3a77c"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<Int<MMA_M>, Int<MMA_N/size(AtomThrID{})>, _128>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L504)

<a id="type-d645dad8e16f0b"></a> **`CollectiveMma`**。

<a id="type-d645dad8e16f0b-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L112)

<a id="type-d645dad8e16f0b-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L124)

<a id="type-d645dad8e16f0b-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L136)

<a id="type-d645dad8e16f0b-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L140)

<a id="type-d645dad8e16f0b-f02e56"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L141)

<a id="type-d645dad8e16f0b-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L147)

<a id="type-d645dad8e16f0b-592339"></a> 矩阵原子类型 `MMA_SF_Tiler` 在此特化采用 `decltype(make_tile(shape<0>(CtaShape_MNK{}), Int<CTA_N_SF>{}, Int<shape<2>(CtaShape_MNK{})/SF_BUFFERS_PER_TILE_K>{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L152)

<a id="type-d645dad8e16f0b-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L156)

<a id="type-d645dad8e16f0b-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L157)

<a id="type-d645dad8e16f0b-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L168)

<a id="type-d645dad8e16f0b-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L171)

<a id="type-d645dad8e16f0b-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L185)

<a id="type-d645dad8e16f0b-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L186)

<a id="type-d645dad8e16f0b-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L187)

<a id="type-d645dad8e16f0b-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L188)

<a id="type-d645dad8e16f0b-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L192)

<a id="type-d645dad8e16f0b-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L193)

<a id="type-d645dad8e16f0b-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L194)

<a id="type-d645dad8e16f0b-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L195)

<a id="type-d645dad8e16f0b-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L197)

<a id="type-d645dad8e16f0b-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L198)

<a id="type-d645dad8e16f0b-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L199)

<a id="type-d645dad8e16f0b-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L200)

<a id="type-d645dad8e16f0b-d8bdb3"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadABPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L208)

<a id="type-d645dad8e16f0b-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L212)

<a id="type-d645dad8e16f0b-40f125"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadSFPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L214)

<a id="type-d645dad8e16f0b-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L218)

<a id="type-d645dad8e16f0b-874e32"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L278)

<a id="type-d645dad8e16f0b-1906b3"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L279)

<a id="type-d645dad8e16f0b-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L284)

<a id="type-d645dad8e16f0b-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L285)

<a id="type-d645dad8e16f0b-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L287)

<a id="type-d645dad8e16f0b-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L288)

<a id="type-79996b28d7d9b8"></a> **`CollectiveMma`**。

<a id="type-79996b28d7d9b8-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L114)

<a id="type-79996b28d7d9b8-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L127)

<a id="type-79996b28d7d9b8-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L139)

<a id="type-79996b28d7d9b8-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L143)

<a id="type-79996b28d7d9b8-f02e56"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L144)

<a id="type-79996b28d7d9b8-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L150)

<a id="type-79996b28d7d9b8-592339"></a> 矩阵原子类型 `MMA_SF_Tiler` 在此特化采用 `decltype(make_tile(shape<0>(CtaShape_MNK{}), Int<CTA_N_SF>{}, Int<shape<2>(CtaShape_MNK{})/SF_BUFFERS_PER_TILE_K>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L155)

<a id="type-79996b28d7d9b8-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L159)

<a id="type-79996b28d7d9b8-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L160)

<a id="type-79996b28d7d9b8-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L171)

<a id="type-79996b28d7d9b8-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L174)

<a id="type-79996b28d7d9b8-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L188)

<a id="type-79996b28d7d9b8-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L189)

<a id="type-79996b28d7d9b8-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L190)

<a id="type-79996b28d7d9b8-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L191)

<a id="type-79996b28d7d9b8-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L195)

<a id="type-79996b28d7d9b8-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L196)

<a id="type-79996b28d7d9b8-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L197)

<a id="type-79996b28d7d9b8-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L198)

<a id="type-79996b28d7d9b8-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L200)

<a id="type-79996b28d7d9b8-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L201)

<a id="type-79996b28d7d9b8-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L202)

<a id="type-79996b28d7d9b8-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L203)

<a id="type-79996b28d7d9b8-d8bdb3"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadABPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L211)

<a id="type-79996b28d7d9b8-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L215)

<a id="type-79996b28d7d9b8-40f125"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadSFPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L217)

<a id="type-79996b28d7d9b8-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L221)

<a id="type-79996b28d7d9b8-874e32"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L281)

<a id="type-79996b28d7d9b8-1906b3"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L282)

<a id="type-79996b28d7d9b8-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L287)

<a id="type-79996b28d7d9b8-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L288)

<a id="type-79996b28d7d9b8-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L290)

<a id="type-79996b28d7d9b8-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L291)

<a id="type-7084fedda252b4"></a> **`CollectiveMma`**。

<a id="type-7084fedda252b4-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L112)

<a id="type-7084fedda252b4-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L124)

<a id="type-7084fedda252b4-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L136)

<a id="type-7084fedda252b4-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L140)

<a id="type-7084fedda252b4-f02e56"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L141)

<a id="type-7084fedda252b4-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L147)

<a id="type-7084fedda252b4-592339"></a> 矩阵原子类型 `MMA_SF_Tiler` 在此特化采用 `decltype(make_tile(shape<0>(CtaShape_MNK{}), Int<CTA_N_SF>{}, Int<shape<2>(CtaShape_MNK{})/SF_BUFFERS_PER_TILE_K>{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L152)

<a id="type-7084fedda252b4-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L156)

<a id="type-7084fedda252b4-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L157)

<a id="type-7084fedda252b4-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L184)

<a id="type-7084fedda252b4-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L185)

<a id="type-7084fedda252b4-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L190)

<a id="type-7084fedda252b4-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L191)

<a id="type-7084fedda252b4-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L192)

<a id="type-7084fedda252b4-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L193)

<a id="type-7084fedda252b4-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L195)

<a id="type-7084fedda252b4-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L196)

<a id="type-7084fedda252b4-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L197)

<a id="type-7084fedda252b4-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L198)

<a id="type-7084fedda252b4-d8bdb3"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadABPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L206)

<a id="type-7084fedda252b4-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L210)

<a id="type-7084fedda252b4-40f125"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadSFPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L212)

<a id="type-7084fedda252b4-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L216)

<a id="type-7084fedda252b4-874e32"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L275)

<a id="type-7084fedda252b4-1906b3"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L276)

<a id="type-7084fedda252b4-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L281)

<a id="type-7084fedda252b4-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L282)

<a id="type-7084fedda252b4-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L284)

<a id="type-7084fedda252b4-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L285)

<a id="type-00ba2b1638cd4c"></a> **`CollectiveMma`**。

<a id="type-00ba2b1638cd4c-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L114)

<a id="type-00ba2b1638cd4c-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L127)

<a id="type-00ba2b1638cd4c-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L139)

<a id="type-00ba2b1638cd4c-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L143)

<a id="type-00ba2b1638cd4c-f02e56"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L144)

<a id="type-00ba2b1638cd4c-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L150)

<a id="type-00ba2b1638cd4c-592339"></a> 矩阵原子类型 `MMA_SF_Tiler` 在此特化采用 `decltype(make_tile(shape<0>(CtaShape_MNK{}), Int<CTA_N_SF>{}, Int<shape<2>(CtaShape_MNK{})/SF_BUFFERS_PER_TILE_K>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L155)

<a id="type-00ba2b1638cd4c-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L159)

<a id="type-00ba2b1638cd4c-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L160)

<a id="type-00ba2b1638cd4c-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L187)

<a id="type-00ba2b1638cd4c-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L188)

<a id="type-00ba2b1638cd4c-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L193)

<a id="type-00ba2b1638cd4c-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L194)

<a id="type-00ba2b1638cd4c-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L195)

<a id="type-00ba2b1638cd4c-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L196)

<a id="type-00ba2b1638cd4c-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L198)

<a id="type-00ba2b1638cd4c-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L199)

<a id="type-00ba2b1638cd4c-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L200)

<a id="type-00ba2b1638cd4c-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L201)

<a id="type-00ba2b1638cd4c-d8bdb3"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadABPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L209)

<a id="type-00ba2b1638cd4c-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L213)

<a id="type-00ba2b1638cd4c-40f125"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadSFPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L215)

<a id="type-00ba2b1638cd4c-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L219)

<a id="type-00ba2b1638cd4c-874e32"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L278)

<a id="type-00ba2b1638cd4c-1906b3"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L279)

<a id="type-00ba2b1638cd4c-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L284)

<a id="type-00ba2b1638cd4c-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L285)

<a id="type-00ba2b1638cd4c-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L287)

<a id="type-00ba2b1638cd4c-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L288)

<a id="type-0ba2e3c124a431"></a> **`CollectiveMma`**。

<a id="type-0ba2e3c124a431-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L112)

<a id="type-0ba2e3c124a431-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L124)

<a id="type-0ba2e3c124a431-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L136)

<a id="type-0ba2e3c124a431-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L140)

<a id="type-0ba2e3c124a431-f02e56"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L141)

<a id="type-0ba2e3c124a431-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L147)

<a id="type-0ba2e3c124a431-592339"></a> 矩阵原子类型 `MMA_SF_Tiler` 在此特化采用 `decltype(make_tile(shape<0>(CtaShape_MNK{}), Int<CTA_N_SF>{}, Int<shape<2>(CtaShape_MNK{})/SF_BUFFERS_PER_TILE_K>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L152)

<a id="type-0ba2e3c124a431-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L156)

<a id="type-0ba2e3c124a431-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L157)

<a id="type-0ba2e3c124a431-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L168)

<a id="type-0ba2e3c124a431-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L171)

<a id="type-0ba2e3c124a431-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L185)

<a id="type-0ba2e3c124a431-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L186)

<a id="type-0ba2e3c124a431-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L187)

<a id="type-0ba2e3c124a431-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L188)

<a id="type-0ba2e3c124a431-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L192)

<a id="type-0ba2e3c124a431-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L193)

<a id="type-0ba2e3c124a431-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L194)

<a id="type-0ba2e3c124a431-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L195)

<a id="type-0ba2e3c124a431-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L197)

<a id="type-0ba2e3c124a431-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L198)

<a id="type-0ba2e3c124a431-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L199)

<a id="type-0ba2e3c124a431-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L200)

<a id="type-0ba2e3c124a431-d8bdb3"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadABPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L208)

<a id="type-0ba2e3c124a431-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L212)

<a id="type-0ba2e3c124a431-40f125"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadSFPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L214)

<a id="type-0ba2e3c124a431-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L218)

<a id="type-0ba2e3c124a431-874e32"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L278)

<a id="type-0ba2e3c124a431-1906b3"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L279)

<a id="type-0ba2e3c124a431-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L284)

<a id="type-0ba2e3c124a431-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L285)

<a id="type-0ba2e3c124a431-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L287)

<a id="type-0ba2e3c124a431-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L288)

<a id="type-10933699578e8c"></a> **`CollectiveMma`**。

<a id="type-10933699578e8c-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L112)

<a id="type-10933699578e8c-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L124)

<a id="type-10933699578e8c-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L136)

<a id="type-10933699578e8c-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L140)

<a id="type-10933699578e8c-f02e56"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm103BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L141)

<a id="type-10933699578e8c-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L147)

<a id="type-10933699578e8c-592339"></a> 矩阵原子类型 `MMA_SF_Tiler` 在此特化采用 `decltype(make_tile(shape<0>(CtaShape_MNK{}), Int<CTA_N_SF>{}, Int<shape<2>(CtaShape_MNK{})/SF_BUFFERS_PER_TILE_K>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L152)

<a id="type-10933699578e8c-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L156)

<a id="type-10933699578e8c-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L157)

<a id="type-10933699578e8c-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L184)

<a id="type-10933699578e8c-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L185)

<a id="type-10933699578e8c-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L190)

<a id="type-10933699578e8c-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L191)

<a id="type-10933699578e8c-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L192)

<a id="type-10933699578e8c-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L193)

<a id="type-10933699578e8c-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L195)

<a id="type-10933699578e8c-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L196)

<a id="type-10933699578e8c-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L197)

<a id="type-10933699578e8c-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L198)

<a id="type-10933699578e8c-d8bdb3"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadABPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L206)

<a id="type-10933699578e8c-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L210)

<a id="type-10933699578e8c-40f125"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::LoadSFPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L212)

<a id="type-10933699578e8c-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L216)

<a id="type-10933699578e8c-874e32"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L275)

<a id="type-10933699578e8c-1906b3"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L276)

<a id="type-10933699578e8c-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L281)

<a id="type-10933699578e8c-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L282)

<a id="type-10933699578e8c-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L284)

<a id="type-10933699578e8c-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L285)

[返回SM103 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-1398c80b3)
