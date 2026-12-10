# SM100 collective · 构建器与关联类型（3）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-99499d9f872cff"></a> **`CollectiveBuilder`**。

<a id="type-99499d9f872cff-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L82)

<a id="type-99499d9f872cff-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L83)

<a id="type-99499d9f872cff-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L85)

<a id="type-99499d9f872cff-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L86)

<a id="type-99499d9f872cff-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L96)

<a id="type-99499d9f872cff-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L99)

<a id="type-99499d9f872cff-c65788"></a> 共享内存侧类型 `SmemShapeA_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L106)

<a id="type-99499d9f872cff-1f9a70"></a> 共享内存侧类型 `SmemShapeA_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L107)

<a id="type-99499d9f872cff-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L110)

<a id="type-99499d9f872cff-873d1d"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShapeA_M, SmemShapeA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L112)

<a id="type-99499d9f872cff-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L115)

<a id="type-99499d9f872cff-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L121)

<a id="type-99499d9f872cff-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L122)

<a id="type-99499d9f872cff-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L123)

<a id="type-99499d9f872cff-25fa3a"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<SmemShapeA_M, BlockTileB_N, SmemShapeA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L142)

<a id="type-99499d9f872cff-95cb87"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineUmmaConsumerAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L143)

<a id="type-efa7a4c3c1cb63"></a> **`CollectiveBuilder`**。

<a id="type-efa7a4c3c1cb63-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L162)

<a id="type-efa7a4c3c1cb63-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L163)

<a id="type-efa7a4c3c1cb63-61c158"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L185)

<a id="type-efa7a4c3c1cb63-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L186)

<a id="type-efa7a4c3c1cb63-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L200)

<a id="type-efa7a4c3c1cb63-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L202)

<a id="type-efa7a4c3c1cb63-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L203)

<a id="type-efa7a4c3c1cb63-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L204)

<a id="type-efa7a4c3c1cb63-0042f1"></a> 元素或操作数表示 `ElementAMmaRaw_SmemAllocType` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L209)

<a id="type-efa7a4c3c1cb63-c21c07"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `sparse_elem<ElementAMmaSparsity{}, ElementAMmaRaw_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L210)

<a id="type-efa7a4c3c1cb63-ad80f3"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L211)

<a id="type-efa7a4c3c1cb63-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L214)

<a id="type-efa7a4c3c1cb63-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L215)

<a id="type-efa7a4c3c1cb63-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L218)

<a id="type-efa7a4c3c1cb63-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L221)

<a id="type-efa7a4c3c1cb63-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L224)

<a id="type-efa7a4c3c1cb63-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L227)

<a id="type-efa7a4c3c1cb63-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L230)

<a id="type-efa7a4c3c1cb63-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L233)

<a id="type-efa7a4c3c1cb63-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L236)

<a id="type-efa7a4c3c1cb63-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L237)

<a id="type-efa7a4c3c1cb63-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L242)

<a id="type-efa7a4c3c1cb63-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L243)

<a id="type-efa7a4c3c1cb63-6ca4ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector_sparse< UmmaMajorA, ElementAMmaRaw_SmemAllocType, BlockTileA_M, BlockTileA_K, ElementAMmaSparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L244)

<a id="type-efa7a4c3c1cb63-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L249)

<a id="type-efa7a4c3c1cb63-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L250)

<a id="type-efa7a4c3c1cb63-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L255)

<a id="type-efa7a4c3c1cb63-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L256)

<a id="type-efa7a4c3c1cb63-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L257)

<a id="type-efa7a4c3c1cb63-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L259)

<a id="type-efa7a4c3c1cb63-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L260)

<a id="type-efa7a4c3c1cb63-0353a3"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, Sm1xxBlkScaledConfig::deduce_layoutSFA()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L265)

<a id="type-efa7a4c3c1cb63-fc2b3d"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(gemm::TagToStrideB_t<GmemLayoutBTag>{}, Sm1xxBlkScaledConfig::deduce_layoutSFB()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L266)

<a id="type-efa7a4c3c1cb63-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L273)

<a id="type-9e8bc11473647c"></a> **`CollectiveBuilder`**。

<a id="type-9e8bc11473647c-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L319)

<a id="type-9e8bc11473647c-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L320)

<a id="type-9e8bc11473647c-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L338)

<a id="type-9e8bc11473647c-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L339)

<a id="type-9e8bc11473647c-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L340)

<a id="type-9e8bc11473647c-9a4f3d"></a> 元素或操作数表示 `ElementAMmaRaw_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMmaRaw> < 8, uint8_t, ElementAMmaRaw>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L344)

<a id="type-9e8bc11473647c-c21c07"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `sparse_elem<ElementAMmaSparsity{}, ElementAMmaRaw_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L345)

<a id="type-9e8bc11473647c-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L346)

<a id="type-9e8bc11473647c-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L349)

<a id="type-9e8bc11473647c-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L350)

<a id="type-9e8bc11473647c-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L353)

<a id="type-9e8bc11473647c-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L356)

<a id="type-9e8bc11473647c-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L359)

<a id="type-9e8bc11473647c-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L362)

<a id="type-9e8bc11473647c-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L363)

<a id="type-9e8bc11473647c-6ca4ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector_sparse< UmmaMajorA, ElementAMmaRaw_SmemAllocType, BlockTileA_M, BlockTileA_K, ElementAMmaSparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L364)

<a id="type-9e8bc11473647c-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L367)

<a id="type-9e8bc11473647c-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L370)

<a id="type-9e8bc11473647c-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L371)

<a id="type-9e8bc11473647c-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L372)

<a id="type-9e8bc11473647c-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L381)

<a id="type-51a2ae0b21ed43"></a> **`CollectiveBuilder`**。

<a id="type-51a2ae0b21ed43-cbcb41"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L147)

<a id="type-51a2ae0b21ed43-22d1c1"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L148)

<a id="type-51a2ae0b21ed43-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L153)

<a id="type-51a2ae0b21ed43-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L154)

<a id="type-51a2ae0b21ed43-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L157)

<a id="type-51a2ae0b21ed43-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L160)

<a id="type-51a2ae0b21ed43-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L163)

<a id="type-51a2ae0b21ed43-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L164)

<a id="type-51a2ae0b21ed43-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L166)

<a id="type-51a2ae0b21ed43-50f44f"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L169)

<a id="type-51a2ae0b21ed43-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L173)

<a id="type-51a2ae0b21ed43-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L174)

<a id="type-51a2ae0b21ed43-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L185)

<a id="type-51a2ae0b21ed43-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L186)

<a id="type-51a2ae0b21ed43-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L189)

<a id="type-51a2ae0b21ed43-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L191)

<a id="type-51a2ae0b21ed43-5db69d"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L194)

<a id="type-51a2ae0b21ed43-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L197)

<a id="type-51a2ae0b21ed43-0ec155"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_32dp32b32x`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L242)

<a id="type-115f874a5b28e0"></a> **`CollectiveBuilder`**。

<a id="type-115f874a5b28e0-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L314)

<a id="type-115f874a5b28e0-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L315)

<a id="type-115f874a5b28e0-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L333)

<a id="type-115f874a5b28e0-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L334)

<a id="type-115f874a5b28e0-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L335)

<a id="type-115f874a5b28e0-9a4f3d"></a> 元素或操作数表示 `ElementAMmaRaw_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMmaRaw> < 8, uint8_t, ElementAMmaRaw>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L339)

<a id="type-115f874a5b28e0-c21c07"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `sparse_elem<ElementAMmaSparsity{}, ElementAMmaRaw_SmemAllocType>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L340)

<a id="type-115f874a5b28e0-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L341)

<a id="type-115f874a5b28e0-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L344)

<a id="type-115f874a5b28e0-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L345)

<a id="type-115f874a5b28e0-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L348)

<a id="type-115f874a5b28e0-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L351)

<a id="type-115f874a5b28e0-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L354)

<a id="type-115f874a5b28e0-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L357)

<a id="type-115f874a5b28e0-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L358)

<a id="type-115f874a5b28e0-6ca4ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector_sparse< UmmaMajorA, ElementAMmaRaw_SmemAllocType, BlockTileA_M, BlockTileA_K, ElementAMmaSparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L359)

<a id="type-115f874a5b28e0-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L362)

<a id="type-115f874a5b28e0-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L365)

<a id="type-115f874a5b28e0-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L366)

<a id="type-115f874a5b28e0-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L367)

<a id="type-115f874a5b28e0-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L376)

<a id="type-949986df6126ff"></a> **`CollectiveBuilder`**。

<a id="type-949986df6126ff-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L79)

<a id="type-949986df6126ff-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L80)

<a id="type-949986df6126ff-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L82)

<a id="type-949986df6126ff-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L83)

<a id="type-949986df6126ff-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L93)

<a id="type-949986df6126ff-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L96)

<a id="type-949986df6126ff-c65788"></a> 共享内存侧类型 `SmemShapeA_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L103)

<a id="type-949986df6126ff-1f9a70"></a> 共享内存侧类型 `SmemShapeA_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L104)

<a id="type-949986df6126ff-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L107)

<a id="type-949986df6126ff-873d1d"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShapeA_M, SmemShapeA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L109)

<a id="type-949986df6126ff-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L112)

<a id="type-949986df6126ff-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L118)

<a id="type-949986df6126ff-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L119)

<a id="type-949986df6126ff-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L120)

<a id="type-949986df6126ff-25fa3a"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<SmemShapeA_M, BlockTileB_N, SmemShapeA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L140)

<a id="type-949986df6126ff-95cb87"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineUmmaConsumerAsync<1>::SharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L141)

<a id="type-032f9dcd52caca"></a> **`CollectiveBuilder`**。

<a id="type-032f9dcd52caca-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L93)

<a id="type-032f9dcd52caca-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L94)

<a id="type-032f9dcd52caca-1e3c4a"></a> tile 几何 `TileShape_MNK` 在此特化采用 `decltype(take<0,3>(TileShape_MNKL{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L96)

<a id="type-032f9dcd52caca-c5b4c1"></a> 矩阵乘加路径 `TiledMmaSchedule` 在此特化采用 `decltype(get_tiled_mma_schedule())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L111)

<a id="type-032f9dcd52caca-3eb626"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(detail::sm100_make_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, ClusterShape_MNK, UmmaMajorA, UmmaMajorB, TiledMmaSchedule>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L112)

<a id="type-032f9dcd52caca-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L119)

<a id="type-032f9dcd52caca-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L122)

<a id="type-032f9dcd52caca-c57cdd"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(get_tma_atom_A())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L156)

<a id="type-032f9dcd52caca-ba04c0"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(get_tma_atom_B())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L157)

<a id="type-032f9dcd52caca-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L159)

<a id="type-032f9dcd52caca-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L160)

<a id="type-032f9dcd52caca-c33e52"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L161)

<a id="type-032f9dcd52caca-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L164)

<a id="type-032f9dcd52caca-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L165)

<a id="type-032f9dcd52caca-07cb8b"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L166)

<a id="type-032f9dcd52caca-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L199)

<a id="type-7bc2bc6ae7d2e4"></a> **`CollectiveBuilder`**。

<a id="type-7bc2bc6ae7d2e4-56f0f4"></a> 矩阵乘加路径 `TiledMmaPair` 在此特化采用 `gemm::collective::detail::Sm100CollectiveMmaPlanarComplexTiledMmaType<TiledMma, TiledMmaANeg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L91)

<a id="type-7bc2bc6ae7d2e4-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L97)

<a id="type-7bc2bc6ae7d2e4-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L100)

<a id="type-7bc2bc6ae7d2e4-05525b"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm100_cluster_shape_to_tma_atom_A(ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L103)

<a id="type-7bc2bc6ae7d2e4-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L105)

<a id="type-7bc2bc6ae7d2e4-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L106)

<a id="type-7bc2bc6ae7d2e4-a9ae16"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L107)

<a id="type-7bc2bc6ae7d2e4-b8cb2c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm100_cluster_shape_to_tma_atom_B(ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L110)

<a id="type-7bc2bc6ae7d2e4-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L112)

<a id="type-7bc2bc6ae7d2e4-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L113)

<a id="type-7bc2bc6ae7d2e4-93c4b0"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L114)

<a id="type-7bc2bc6ae7d2e4-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L136)

<a id="type-7bc2bc6ae7d2e4-b845d1"></a> 元素或操作数表示 `ComplexElementA` 在此特化采用 `complex<ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L139)

<a id="type-7bc2bc6ae7d2e4-b1f2aa"></a> 元素或操作数表示 `ComplexElementB` 在此特化采用 `complex<ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L140)

<a id="type-7bc2bc6ae7d2e4-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L142)

<a id="type-cbce4de04c7d9a"></a> **`CollectiveBuilder`**。

<a id="type-cbce4de04c7d9a-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L125)

<a id="type-cbce4de04c7d9a-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L126)

<a id="type-cbce4de04c7d9a-7eb994"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA, UseMxf8f6f4>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L149)

<a id="type-cbce4de04c7d9a-0fb7b5"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB, UseMxf8f6f4>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L150)

<a id="type-cbce4de04c7d9a-97d3c4"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L159)

<a id="type-cbce4de04c7d9a-2f20fd"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<UseMxf8f6f4, uint8_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L160)

<a id="type-cbce4de04c7d9a-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L168)

<a id="type-cbce4de04c7d9a-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L171)

<a id="type-cbce4de04c7d9a-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L174)

<a id="type-cbce4de04c7d9a-c65788"></a> 共享内存侧类型 `SmemShapeA_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L181)

<a id="type-cbce4de04c7d9a-1f9a70"></a> 共享内存侧类型 `SmemShapeA_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L182)

<a id="type-cbce4de04c7d9a-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L185)

<a id="type-cbce4de04c7d9a-873d1d"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShapeA_M, SmemShapeA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L187)

<a id="type-cbce4de04c7d9a-23c8d2"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof_bits<ElementB>::value) * AlignmentB / 8>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L190)

<a id="type-cbce4de04c7d9a-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L196)

<a id="type-cbce4de04c7d9a-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L197)

<a id="type-cbce4de04c7d9a-0bdca2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L198)

<a id="type-cbce4de04c7d9a-18886b"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L201)

<a id="type-cbce4de04c7d9a-be6b7c"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_SFB( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L203)

<a id="type-cbce4de04c7d9a-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L206)

<a id="type-cbce4de04c7d9a-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L207)

<a id="type-cbce4de04c7d9a-5e41cd"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFA(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L209)

<a id="type-cbce4de04c7d9a-a9c1f2"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_smem_layoutSFB(TiledMma{}, TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L210)

<a id="type-cbce4de04c7d9a-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L211)

<a id="type-cbce4de04c7d9a-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L212)

<a id="type-cbce4de04c7d9a-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L217)

<a id="type-cbce4de04c7d9a-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L218)

<a id="type-cbce4de04c7d9a-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L219)

<a id="type-cbce4de04c7d9a-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L220)

<a id="type-cbce4de04c7d9a-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L221)

<a id="type-cbce4de04c7d9a-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L222)

<a id="type-cbce4de04c7d9a-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L223)

<a id="type-cbce4de04c7d9a-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L224)

<a id="type-cbce4de04c7d9a-25fa3a"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<SmemShapeA_M, BlockTileB_N, SmemShapeA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L243)

<a id="type-99aae2bfb0b0f8"></a> **`CollectiveBuilder`**。

<a id="type-99aae2bfb0b0f8-56f0f4"></a> 矩阵乘加路径 `TiledMmaPair` 在此特化采用 `gemm::collective::detail::Sm100CollectiveMmaPlanarComplexTiledMmaType<TiledMma, TiledMmaANeg>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L91)

<a id="type-99aae2bfb0b0f8-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L97)

<a id="type-99aae2bfb0b0f8-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L100)

<a id="type-99aae2bfb0b0f8-05525b"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm100_cluster_shape_to_tma_atom_A(ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L103)

<a id="type-99aae2bfb0b0f8-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L105)

<a id="type-99aae2bfb0b0f8-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L106)

<a id="type-99aae2bfb0b0f8-a9ae16"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L107)

<a id="type-99aae2bfb0b0f8-b8cb2c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm100_cluster_shape_to_tma_atom_B(ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L110)

<a id="type-99aae2bfb0b0f8-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L112)

<a id="type-99aae2bfb0b0f8-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L113)

<a id="type-99aae2bfb0b0f8-93c4b0"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L114)

<a id="type-99aae2bfb0b0f8-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L138)

<a id="type-99aae2bfb0b0f8-b845d1"></a> 元素或操作数表示 `ComplexElementA` 在此特化采用 `complex<ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L141)

<a id="type-99aae2bfb0b0f8-b1f2aa"></a> 元素或操作数表示 `ComplexElementB` 在此特化采用 `complex<ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L142)

<a id="type-99aae2bfb0b0f8-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L144)

<a id="type-708a82dd2cf226"></a> **`CollectiveBuilder`**。

<a id="type-708a82dd2cf226-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L201)

<a id="type-708a82dd2cf226-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L202)

<a id="type-708a82dd2cf226-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L220)

<a id="type-708a82dd2cf226-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L221)

<a id="type-708a82dd2cf226-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L225)

<a id="type-708a82dd2cf226-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L226)

<a id="type-708a82dd2cf226-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L229)

<a id="type-708a82dd2cf226-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L232)

<a id="type-708a82dd2cf226-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L235)

<a id="type-708a82dd2cf226-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L236)

<a id="type-708a82dd2cf226-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L237)

<a id="type-708a82dd2cf226-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L238)

<a id="type-708a82dd2cf226-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L243)

<a id="type-708a82dd2cf226-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L244)

<a id="type-708a82dd2cf226-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L245)

<a id="type-708a82dd2cf226-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L247)

<a id="type-708a82dd2cf226-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L249)

<a id="type-708a82dd2cf226-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L252)

<a id="type-708a82dd2cf226-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L254)

<a id="type-708a82dd2cf226-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L268)

<a id="type-708a82dd2cf226-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L284)

<a id="type-708a82dd2cf226-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L285)

<a id="type-e57c5eaae796af"></a> **`CollectiveBuilder`**。

<a id="type-e57c5eaae796af-6950df"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L281)

<a id="type-e57c5eaae796af-fdc8fb"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L282)

<a id="type-e57c5eaae796af-0207dd"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L283)

<a id="type-e57c5eaae796af-1be023"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L284)

<a id="type-e57c5eaae796af-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L297)

<a id="type-e57c5eaae796af-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L298)

<a id="type-e57c5eaae796af-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L315)

<a id="type-e57c5eaae796af-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L316)

<a id="type-e57c5eaae796af-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L320)

<a id="type-e57c5eaae796af-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L321)

<a id="type-e57c5eaae796af-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L324)

<a id="type-e57c5eaae796af-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L327)

<a id="type-e57c5eaae796af-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L330)

<a id="type-e57c5eaae796af-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L331)

<a id="type-e57c5eaae796af-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L332)

<a id="type-e57c5eaae796af-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L333)

<a id="type-e57c5eaae796af-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L337)

<a id="type-e57c5eaae796af-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L338)

<a id="type-e57c5eaae796af-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L339)

<a id="type-e57c5eaae796af-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L341)

<a id="type-e57c5eaae796af-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L343)

<a id="type-e57c5eaae796af-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L346)

<a id="type-e57c5eaae796af-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L348)

<a id="type-e57c5eaae796af-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L360)

<a id="type-e57c5eaae796af-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L379)

<a id="type-e57c5eaae796af-3b4291"></a> 主循环路径 `MainloopABPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L380)

<a id="type-e57c5eaae796af-7c620e"></a> 主循环路径 `MainloopSFPipelineStorage` 在此特化采用 `typename PipelineAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L381)

<a id="type-e57c5eaae796af-5befda"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFA< ElementAccumulator, remove_pointer_t<GmemLayoutSFATag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L391)

<a id="type-e57c5eaae796af-b62a46"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFB< ElementAccumulator, remove_pointer_t<GmemLayoutSFBTag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L395)

<a id="type-e57c5eaae796af-2010af"></a> `BlockTileScale_M` 的编译期表示在该实例绑定为 `Int<size<0>(TileShape_MNK{}) / ScaleGranularityM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L400)

<a id="type-e57c5eaae796af-ae1e2d"></a> `BlockTileScale_N` 的编译期表示在该实例绑定为 `Int<size<1>(TileShape_MNK{}) / ScaleGranularityN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L401)

<a id="type-e57c5eaae796af-813f03"></a> `BlockTileScale_K` 的编译期表示在该实例绑定为 `Int<size<2>(TileShape_MNK{}) / ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L402)

<a id="type-e57c5eaae796af-8620e0"></a> `ScaleTileShape` 的形状在该实例绑定为 `Shape<BlockTileScale_M, BlockTileScale_N, BlockTileScale_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L404)

<a id="type-3a8b47cdb8aa6a"></a> **`CollectiveBuilder`**。

<a id="type-3a8b47cdb8aa6a-0c7a15"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `complex<tfloat32_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L116)

<a id="type-3a8b47cdb8aa6a-952095"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `complex<tfloat32_t>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L117)

<a id="type-3a8b47cdb8aa6a-b053ee"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(detail::sm100_make_trivial_interleaved_complex_tf32_tiled_mma< TileShape_MNK,ClusterShape_MNK,BuilderScheduleTag>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L122)

<a id="type-3a8b47cdb8aa6a-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L129)

<a id="type-3a8b47cdb8aa6a-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L132)

<a id="type-3a8b47cdb8aa6a-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L135)

<a id="type-3a8b47cdb8aa6a-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L137)

<a id="type-3a8b47cdb8aa6a-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L138)

<a id="type-3a8b47cdb8aa6a-0083b5"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L140)

<a id="type-3a8b47cdb8aa6a-41ce42"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UMMA::Major::K, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L142)

<a id="type-3a8b47cdb8aa6a-84180c"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::Sm100CollectiveMmaComplexLayoutAtomType<SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L144)

<a id="type-3a8b47cdb8aa6a-d33908"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L155)

<a id="type-3a8b47cdb8aa6a-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L157)

<a id="type-3a8b47cdb8aa6a-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L158)

<a id="type-3a8b47cdb8aa6a-4a61e2"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L160)

<a id="type-3a8b47cdb8aa6a-26db81"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UMMA::Major::K, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L162)

<a id="type-3a8b47cdb8aa6a-6d0bb0"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::Sm100CollectiveMmaComplexLayoutAtomType<SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L164)

<a id="type-3a8b47cdb8aa6a-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L216)

<a id="type-3a8b47cdb8aa6a-d64b9c"></a> 拷贝操作或分片 `AccumulatorCopyAtom` 在此特化采用 `SM100_TMEM_LOAD_16dp256b1x`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L224)

<a id="type-72611577ac67dc"></a> **`CollectiveBuilder`**。

<a id="type-72611577ac67dc-6950df"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L281)

<a id="type-72611577ac67dc-fdc8fb"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L282)

<a id="type-72611577ac67dc-0207dd"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L283)

<a id="type-72611577ac67dc-1be023"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L284)

<a id="type-72611577ac67dc-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L297)

<a id="type-72611577ac67dc-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L298)

<a id="type-72611577ac67dc-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L315)

<a id="type-72611577ac67dc-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L316)

<a id="type-72611577ac67dc-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L320)

<a id="type-72611577ac67dc-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L321)

<a id="type-72611577ac67dc-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L324)

<a id="type-72611577ac67dc-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L327)

<a id="type-72611577ac67dc-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L330)

<a id="type-72611577ac67dc-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L331)

<a id="type-72611577ac67dc-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L332)

<a id="type-72611577ac67dc-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L333)

<a id="type-72611577ac67dc-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L337)

<a id="type-72611577ac67dc-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L338)

<a id="type-72611577ac67dc-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L339)

<a id="type-72611577ac67dc-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L341)

<a id="type-72611577ac67dc-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L343)

<a id="type-72611577ac67dc-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L346)

<a id="type-72611577ac67dc-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L348)

<a id="type-72611577ac67dc-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L360)

<a id="type-72611577ac67dc-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L379)

<a id="type-72611577ac67dc-3b4291"></a> 主循环路径 `MainloopABPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L380)

<a id="type-72611577ac67dc-7c620e"></a> 主循环路径 `MainloopSFPipelineStorage` 在此特化采用 `typename PipelineAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L381)

<a id="type-72611577ac67dc-5befda"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFA< ElementAccumulator, remove_pointer_t<GmemLayoutSFATag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L391)

<a id="type-72611577ac67dc-b62a46"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFB< ElementAccumulator, remove_pointer_t<GmemLayoutSFBTag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L395)

<a id="type-72611577ac67dc-2010af"></a> `BlockTileScale_M` 的编译期表示在该实例绑定为 `Int<size<0>(TileShape_MNK{}) / ScaleGranularityM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L400)

<a id="type-72611577ac67dc-ae1e2d"></a> `BlockTileScale_N` 的编译期表示在该实例绑定为 `Int<size<1>(TileShape_MNK{}) / ScaleGranularityN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L401)

<a id="type-72611577ac67dc-813f03"></a> `BlockTileScale_K` 的编译期表示在该实例绑定为 `Int<size<2>(TileShape_MNK{}) / ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L402)

<a id="type-72611577ac67dc-8620e0"></a> `ScaleTileShape` 的形状在该实例绑定为 `Shape<BlockTileScale_M, BlockTileScale_N, BlockTileScale_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L404)

<a id="type-fdfb62e168b016"></a> **`CollectiveBuilder`**。

<a id="type-fdfb62e168b016-d0e2fc"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, GmemLayoutATagTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L186)

<a id="type-fdfb62e168b016-27232a"></a> 全局内存映射 `GmemLayoutScaleTag` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, GmemLayoutATagTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L187)

<a id="type-fdfb62e168b016-048f6d"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L194)

<a id="type-fdfb62e168b016-99040b"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L195)

<a id="type-fdfb62e168b016-1e3804"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsMixedInput && IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L205)

<a id="type-fdfb62e168b016-41e168"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<IsMixedInput && !IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L206)

<a id="type-fdfb62e168b016-223654"></a> 元素或操作数表示 `ElementMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L211)

<a id="type-fdfb62e168b016-a63c72"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `ElementMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L214)

<a id="type-fdfb62e168b016-401ccd"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `ElementMma`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L215)

<a id="type-fdfb62e168b016-01839e"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L218)

<a id="type-fdfb62e168b016-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L224)

<a id="type-fdfb62e168b016-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L225)

<a id="type-fdfb62e168b016-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L228)

<a id="type-fdfb62e168b016-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L231)

<a id="type-fdfb62e168b016-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L234)

<a id="type-fdfb62e168b016-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L235)

<a id="type-fdfb62e168b016-cbec16"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(size<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L237)

<a id="type-fdfb62e168b016-b8cb2c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm100_cluster_shape_to_tma_atom_B(ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L238)

<a id="type-fdfb62e168b016-b73843"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementA, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L241)

<a id="type-fdfb62e168b016-50f44f"></a> 共享内存映射 `SmemLayoutAtomACompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorA, ElementAMma, BlockTileA_M, BlockTileA_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L243)

<a id="type-fdfb62e168b016-5ada26"></a> 共享内存映射 `SmemLayoutAtomPairA` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomA, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L244)

<a id="type-fdfb62e168b016-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L254)

<a id="type-fdfb62e168b016-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L255)

<a id="type-fdfb62e168b016-b4caaa"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementB, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L258)

<a id="type-fdfb62e168b016-5db69d"></a> 共享内存映射 `SmemLayoutAtomBCompute` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector<UmmaMajorB, ElementBMma, BlockTileB_N, BlockTileB_K>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L260)

<a id="type-fdfb62e168b016-dd8626"></a> 共享内存映射 `SmemLayoutAtomPairB` 在此特化采用 `gemm::collective::detail::CollectiveMmaEmulatedLayoutAtomType< SmemLayoutAtomB, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L261)

<a id="type-fdfb62e168b016-b880c0"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `gemm::TagToStrideA_t<GmemLayoutScaleTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L270)

<a id="type-fdfb62e168b016-61e28d"></a> `VoidShapeScale` 的形状在该实例绑定为 `Shape<Shape<Int<128>, _1>, Shape<Int<64>, _1>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L272)

<a id="type-fdfb62e168b016-2fdf1c"></a> `VoidStrideScale` 的步幅描述在该实例绑定为 `Stride<Stride<_0,_1>,Stride<_0, _1>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L273)

<a id="type-fdfb62e168b016-09da20"></a> `VoidLayoutScale` 的坐标映射在该实例绑定为 `Layout<VoidShapeScale, VoidStrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L274)

<a id="type-fdfb62e168b016-8ea68a"></a> 坐标到存储偏移的映射 `NonVoidLayoutScale` 在此特化采用 `conditional_t< is_void_v<LayoutScale>, VoidLayoutScale, LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L276)

<a id="type-fdfb62e168b016-fe1dde"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, NonVoidLayoutScale{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L279)

<a id="type-d7b963a5bcc442"></a> **`CollectiveBuilder`**。

<a id="type-d7b963a5bcc442-6950df"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L283)

<a id="type-d7b963a5bcc442-fdc8fb"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L284)

<a id="type-d7b963a5bcc442-0207dd"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L285)

<a id="type-d7b963a5bcc442-1be023"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L286)

<a id="type-d7b963a5bcc442-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L299)

<a id="type-d7b963a5bcc442-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L300)

<a id="type-d7b963a5bcc442-ce97f0"></a> 元素或操作数表示 `ElementAMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementAMma> < 8, uint8_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L317)

<a id="type-d7b963a5bcc442-28220b"></a> 元素或操作数表示 `ElementBMma_SmemAllocType` 在此特化采用 `conditional_t<sizeof_bits_v<ElementBMma> < 8, uint8_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L318)

<a id="type-d7b963a5bcc442-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L322)

<a id="type-d7b963a5bcc442-d8521b"></a> tile 几何 `CtaTileShape_MNK` 在此特化采用 `decltype(shape_div(TileShape_MNK{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L323)

<a id="type-d7b963a5bcc442-3442b1"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L326)

<a id="type-d7b963a5bcc442-14b766"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape_MNK{}), size<2>(TileShape_MNK{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L329)

<a id="type-d7b963a5bcc442-f7d8f8"></a> tile 的表示 `BlockTileA_M` 在此特化采用 `decltype(size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L332)

<a id="type-d7b963a5bcc442-bf071f"></a> tile 的表示 `BlockTileA_K` 在此特化采用 `decltype(size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L333)

<a id="type-d7b963a5bcc442-1fb11c"></a> tile 的表示 `BlockTileB_N` 在此特化采用 `decltype(size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L334)

<a id="type-d7b963a5bcc442-d40e0d"></a> tile 的表示 `BlockTileB_K` 在此特化采用 `decltype(size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L335)

<a id="type-d7b963a5bcc442-45f432"></a> 共享内存侧类型 `SmemShape_M` 在此特化采用 `decltype(shape_div(shape<0>(TileShape_MNK{}), shape_div(shape<0>(TileShape_MNK{}), size<0>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L339)

<a id="type-d7b963a5bcc442-fede46"></a> 共享内存侧类型 `SmemShape_N` 在此特化采用 `decltype(shape_div(shape<1>(TileShape_MNK{}), shape_div(shape<1>(TileShape_MNK{}), size<1>(TileShape_MNK{}) / size(AtomThrID{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L340)

<a id="type-d7b963a5bcc442-ef467c"></a> 共享内存侧类型 `SmemShape_K` 在此特化采用 `decltype(get<2>(TileShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L341)

<a id="type-d7b963a5bcc442-61030a"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_A( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L343)

<a id="type-d7b963a5bcc442-3b4f1a"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(gemm::collective::detail::sm100_cluster_shape_to_tma_atom_B( ClusterShape_MNK{}, AtomThrID{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L345)

<a id="type-d7b963a5bcc442-3a4083"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorA, ElementAMma_SmemAllocType, SmemShape_M, SmemShape_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L348)

<a id="type-d7b963a5bcc442-48f427"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::sm100_smem_selector< UmmaMajorB, ElementBMma_SmemAllocType, SmemShape_N, SmemShape_K>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L350)

<a id="type-d7b963a5bcc442-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L362)

<a id="type-d7b963a5bcc442-d515a1"></a> `SmemTileShape` 的形状在该实例绑定为 `Shape<BlockTileA_M, BlockTileB_N, BlockTileA_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L381)

<a id="type-d7b963a5bcc442-3b4291"></a> 主循环路径 `MainloopABPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L382)

<a id="type-d7b963a5bcc442-7c620e"></a> 主循环路径 `MainloopSFPipelineStorage` 在此特化采用 `typename PipelineAsync<1>::SharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L383)

<a id="type-d7b963a5bcc442-5befda"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFA< ElementAccumulator, remove_pointer_t<GmemLayoutSFATag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L393)

<a id="type-d7b963a5bcc442-b62a46"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `decltype(detail::sm100_make_simt_gmem_tiled_copy_SFB< ElementAccumulator, remove_pointer_t<GmemLayoutSFBTag>, CtaTileShape_MNK>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L397)

<a id="type-d7b963a5bcc442-2010af"></a> `BlockTileScale_M` 的编译期表示在该实例绑定为 `Int<size<0>(TileShape_MNK{}) / ScaleGranularityM>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L402)

<a id="type-d7b963a5bcc442-ae1e2d"></a> `BlockTileScale_N` 的编译期表示在该实例绑定为 `Int<size<1>(TileShape_MNK{}) / ScaleGranularityN>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L403)

<a id="type-d7b963a5bcc442-813f03"></a> `BlockTileScale_K` 的编译期表示在该实例绑定为 `Int<size<2>(TileShape_MNK{}) / ScaleGranularityK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L404)

<a id="type-d7b963a5bcc442-8620e0"></a> `ScaleTileShape` 的形状在该实例绑定为 `Shape<BlockTileScale_M, BlockTileScale_N, BlockTileScale_K>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L406)

<a id="type-b336afc20d1c48"></a> **`CollectiveConv`**。

<a id="type-b336afc20d1c48-0b6a16"></a> tile 几何 `TileShape` 在此特化采用 `decltype(take<0,3>(TileShapeMNKL_{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L100)

<a id="type-b336afc20d1c48-09a15d"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `TileTraitsA_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L105)

<a id="type-b336afc20d1c48-d5616c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `TileTraitsB_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L106)

<a id="type-b336afc20d1c48-4228cb"></a> 共享内存映射 `SmemLayoutAtomA` 随 `TileTraitsA_` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L107)

<a id="type-b336afc20d1c48-67c495"></a> 共享内存映射 `SmemLayoutAtomB` 随 `TileTraitsB_` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L108)

<a id="type-b336afc20d1c48-5c0eef"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L119)

<a id="type-b336afc20d1c48-136b51"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L120)

<a id="type-b336afc20d1c48-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L122)

<a id="type-b336afc20d1c48-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L123)

<a id="type-b336afc20d1c48-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L126)

<a id="type-b336afc20d1c48-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L128)

<a id="type-b336afc20d1c48-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L132)

<a id="type-b336afc20d1c48-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L139)

<a id="type-b336afc20d1c48-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L142)

<a id="type-b336afc20d1c48-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L143)

<a id="type-b336afc20d1c48-866816"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomA{}, append(MmaShapeA_MK{}, Int<DispatchPolicy::Stages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L159)

<a id="type-b336afc20d1c48-6d3a7f"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomB{}, append(MmaShapeB_NK{}, Int<DispatchPolicy::Stages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L163)

<a id="type-50dfe35852ab2a"></a> **`CollectiveConv`**。

<a id="type-50dfe35852ab2a-0b6a16"></a> tile 几何 `TileShape` 在此特化采用 `decltype(take<0,3>(TileShapeMNKL_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L91)

<a id="type-50dfe35852ab2a-09a15d"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `TileTraitsA_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L96)

<a id="type-50dfe35852ab2a-d5616c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `TileTraitsB_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L97)

<a id="type-50dfe35852ab2a-4228cb"></a> 共享内存映射 `SmemLayoutAtomA` 随 `TileTraitsA_` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L98)

<a id="type-50dfe35852ab2a-67c495"></a> 共享内存映射 `SmemLayoutAtomB` 随 `TileTraitsB_` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L99)

<a id="type-50dfe35852ab2a-5c0eef"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L110)

<a id="type-50dfe35852ab2a-136b51"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L111)

<a id="type-50dfe35852ab2a-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L113)

<a id="type-50dfe35852ab2a-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L114)

<a id="type-50dfe35852ab2a-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L117)

<a id="type-50dfe35852ab2a-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L119)

<a id="type-50dfe35852ab2a-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L123)

<a id="type-50dfe35852ab2a-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L130)

<a id="type-50dfe35852ab2a-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L133)

<a id="type-50dfe35852ab2a-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L134)

<a id="type-50dfe35852ab2a-866816"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomA{}, append(MmaShapeA_MK{}, Int<DispatchPolicy::Stages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L150)

<a id="type-50dfe35852ab2a-6d3a7f"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomB{}, append(MmaShapeB_NK{}, Int<DispatchPolicy::Stages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L154)

<a id="type-0bce525ced3b53"></a> **`CollectiveConv`**。

<a id="type-0bce525ced3b53-0b6a16"></a> tile 几何 `TileShape` 在此特化采用 `decltype(take<0,3>(TileShapeMNKL_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L103)

<a id="type-0bce525ced3b53-09a15d"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `TileTraitsA_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L108)

<a id="type-0bce525ced3b53-d5616c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `TileTraitsB_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L109)

<a id="type-0bce525ced3b53-4228cb"></a> 共享内存映射 `SmemLayoutAtomA` 随 `TileTraitsA_` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L110)

<a id="type-0bce525ced3b53-67c495"></a> 共享内存映射 `SmemLayoutAtomB` 随 `TileTraitsB_` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L111)

<a id="type-0bce525ced3b53-5c0eef"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L122)

<a id="type-0bce525ced3b53-136b51"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L123)

<a id="type-0bce525ced3b53-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L125)

<a id="type-0bce525ced3b53-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L126)

<a id="type-0bce525ced3b53-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L129)

<a id="type-0bce525ced3b53-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L131)

<a id="type-0bce525ced3b53-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L135)

<a id="type-0bce525ced3b53-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L142)

<a id="type-0bce525ced3b53-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L145)

<a id="type-0bce525ced3b53-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L146)

<a id="type-0bce525ced3b53-866816"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomA{}, append(MmaShapeA_MK{}, Int<DispatchPolicy::Stages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L162)

<a id="type-0bce525ced3b53-6d3a7f"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomB{}, append(MmaShapeB_NK{}, Int<DispatchPolicy::Stages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L166)

<a id="type-9f812832f80386"></a> **`CollectiveConv`**。

<a id="type-9f812832f80386-0b6a16"></a> tile 几何 `TileShape` 在此特化采用 `decltype(take<0,3>(TileShapeMNKL_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L100)

<a id="type-9f812832f80386-09a15d"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `TileTraitsA_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L105)

<a id="type-9f812832f80386-d5616c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `TileTraitsB_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L106)

<a id="type-9f812832f80386-4228cb"></a> 共享内存映射 `SmemLayoutAtomA` 随 `TileTraitsA_` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L107)

<a id="type-9f812832f80386-67c495"></a> 共享内存映射 `SmemLayoutAtomB` 随 `TileTraitsB_` 的关联类型 `SmemLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L108)

<a id="type-9f812832f80386-5c0eef"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L119)

<a id="type-9f812832f80386-136b51"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L120)

<a id="type-9f812832f80386-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L122)

<a id="type-9f812832f80386-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L123)

<a id="type-9f812832f80386-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L126)

<a id="type-9f812832f80386-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L128)

<a id="type-9f812832f80386-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L132)

<a id="type-9f812832f80386-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L139)

<a id="type-9f812832f80386-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L142)

<a id="type-9f812832f80386-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L143)

<a id="type-9f812832f80386-866816"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomA{}, append(MmaShapeA_MK{}, Int<DispatchPolicy::Stages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L159)

<a id="type-9f812832f80386-6d3a7f"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomB{}, append(MmaShapeB_NK{}, Int<DispatchPolicy::Stages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L163)

<a id="type-f7c416d2f11a5b"></a> **`CollectiveMma`**。

<a id="type-f7c416d2f11a5b-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L105)

<a id="type-f7c416d2f11a5b-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L115)

<a id="type-f7c416d2f11a5b-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L117)

<a id="type-f7c416d2f11a5b-69dc23"></a> 元素或操作数表示 `ElementSFA` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L118)

<a id="type-f7c416d2f11a5b-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L120)

<a id="type-f7c416d2f11a5b-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L122)

<a id="type-f7c416d2f11a5b-d70e65"></a> 元素或操作数表示 `ElementSFB` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L123)

<a id="type-f7c416d2f11a5b-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L153)

<a id="type-f7c416d2f11a5b-3e265a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L159)

<a id="type-f7c416d2f11a5b-278034"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L160)

<a id="type-f7c416d2f11a5b-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L163)

<a id="type-f7c416d2f11a5b-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L164)

<a id="type-f7c416d2f11a5b-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L177)

<a id="type-f7c416d2f11a5b-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L178)

<a id="type-f7c416d2f11a5b-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L179)

<a id="type-f7c416d2f11a5b-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L180)

<a id="type-f7c416d2f11a5b-986d97"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L189)

<a id="type-f7c416d2f11a5b-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L193)

<a id="type-f7c416d2f11a5b-6e36f6"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L195)

<a id="type-f7c416d2f11a5b-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L196)

<a id="type-f7c416d2f11a5b-20cfd3"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync< AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L198)

<a id="type-f7c416d2f11a5b-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L201)

<a id="type-f7c416d2f11a5b-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L261)

<a id="type-f7c416d2f11a5b-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L262)

<a id="type-f7c416d2f11a5b-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L267)

<a id="type-f7c416d2f11a5b-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L268)

<a id="type-f7c416d2f11a5b-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L270)

<a id="type-f7c416d2f11a5b-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L271)

<a id="type-f7c416d2f11a5b-184c14"></a> 共享内存映射 `SmemLayoutScaleA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L276)

<a id="type-f7c416d2f11a5b-26ef16"></a> 共享内存映射 `SmemLayoutScaleB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L280)

<a id="type-92bfce8dd700dd"></a> **`CollectiveMma`**。

<a id="type-92bfce8dd700dd-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L105)

<a id="type-92bfce8dd700dd-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L113)

<a id="type-92bfce8dd700dd-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L124)

<a id="type-92bfce8dd700dd-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L129)

<a id="type-92bfce8dd700dd-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L130)

<a id="type-92bfce8dd700dd-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L137)

<a id="type-92bfce8dd700dd-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L142)

<a id="type-92bfce8dd700dd-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L143)

<a id="type-92bfce8dd700dd-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L147)

<a id="type-92bfce8dd700dd-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L148)

<a id="type-92bfce8dd700dd-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L174)

<a id="type-92bfce8dd700dd-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L175)

<a id="type-92bfce8dd700dd-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L180)

<a id="type-92bfce8dd700dd-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L181)

<a id="type-92bfce8dd700dd-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L182)

<a id="type-92bfce8dd700dd-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L183)

<a id="type-92bfce8dd700dd-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L185)

<a id="type-92bfce8dd700dd-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L186)

<a id="type-92bfce8dd700dd-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L187)

<a id="type-92bfce8dd700dd-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L188)

<a id="type-92bfce8dd700dd-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L196)

<a id="type-92bfce8dd700dd-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L200)

<a id="type-92bfce8dd700dd-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L229)

<a id="type-92bfce8dd700dd-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L233)

<a id="type-92bfce8dd700dd-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L256)

<a id="type-92bfce8dd700dd-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L257)

<a id="type-92bfce8dd700dd-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L262)

<a id="type-92bfce8dd700dd-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L263)

<a id="type-92bfce8dd700dd-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L265)

<a id="type-92bfce8dd700dd-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L266)

<a id="type-cabc06d48b9ab8"></a> **`CollectiveMma`**。

<a id="type-cabc06d48b9ab8-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L117)

<a id="type-cabc06d48b9ab8-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L131)

<a id="type-cabc06d48b9ab8-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L134)

<a id="type-cabc06d48b9ab8-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L135)

<a id="type-cabc06d48b9ab8-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L138)

<a id="type-cabc06d48b9ab8-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L140)

<a id="type-cabc06d48b9ab8-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L141)

<a id="type-cabc06d48b9ab8-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L142)

<a id="type-cabc06d48b9ab8-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L144)

<a id="type-cabc06d48b9ab8-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L146)

<a id="type-cabc06d48b9ab8-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L147)

<a id="type-cabc06d48b9ab8-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L148)

<a id="type-cabc06d48b9ab8-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L170)

<a id="type-cabc06d48b9ab8-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L173)

<a id="type-cabc06d48b9ab8-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L175)

<a id="type-cabc06d48b9ab8-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L178)

<a id="type-cabc06d48b9ab8-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L200)

<a id="type-cabc06d48b9ab8-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L201)

<a id="type-cabc06d48b9ab8-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L202)

<a id="type-cabc06d48b9ab8-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L203)

<a id="type-f9b7057fe746fc"></a> **`CollectiveMma`**。

<a id="type-f9b7057fe746fc-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L108)

<a id="type-f9b7057fe746fc-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L122)

<a id="type-f9b7057fe746fc-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L125)

<a id="type-f9b7057fe746fc-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L126)

<a id="type-f9b7057fe746fc-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L134)

<a id="type-f9b7057fe746fc-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L136)

<a id="type-f9b7057fe746fc-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L138)

<a id="type-f9b7057fe746fc-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L140)

<a id="type-f9b7057fe746fc-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L163)

<a id="type-f9b7057fe746fc-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L167)

<a id="type-f9b7057fe746fc-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L215)

<a id="type-f9b7057fe746fc-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L216)

<a id="type-f9b7057fe746fc-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L221)

<a id="type-f9b7057fe746fc-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L222)

<a id="type-f9b7057fe746fc-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L224)

<a id="type-f9b7057fe746fc-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L225)

<a id="type-ebf63e0351c524"></a> **`CollectiveMma`**。

<a id="type-ebf63e0351c524-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L102)

<a id="type-ebf63e0351c524-15b2ea"></a> 矩阵乘加路径 `TiledMma_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L117)

<a id="type-ebf63e0351c524-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L129)

<a id="type-ebf63e0351c524-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L130)

<a id="type-ebf63e0351c524-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L135)

<a id="type-ebf63e0351c524-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L140)

<a id="type-ebf63e0351c524-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L141)

<a id="type-ebf63e0351c524-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L148)

<a id="type-ebf63e0351c524-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L163)

<a id="type-ebf63e0351c524-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="type-ebf63e0351c524-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L179)

<a id="type-ebf63e0351c524-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L180)

<a id="type-ebf63e0351c524-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L186)

<a id="type-ebf63e0351c524-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L187)

<a id="type-ebf63e0351c524-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L188)

<a id="type-ebf63e0351c524-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L189)

<a id="type-ebf63e0351c524-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L191)

<a id="type-ebf63e0351c524-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L192)

<a id="type-ebf63e0351c524-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L193)

<a id="type-ebf63e0351c524-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L194)

<a id="type-ebf63e0351c524-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L202)

<a id="type-ebf63e0351c524-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L203)

<a id="type-ebf63e0351c524-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L205)

<a id="type-ebf63e0351c524-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-ebf63e0351c524-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L243)

<a id="type-ebf63e0351c524-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L247)

<a id="type-ebf63e0351c524-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L259)

<a id="type-ebf63e0351c524-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L264)

<a id="type-ebf63e0351c524-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L265)

<a id="type-ebf63e0351c524-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L267)

<a id="type-ebf63e0351c524-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L268)

<a id="type-dc92ca8b1755de"></a> **`CollectiveMma`**。

<a id="type-dc92ca8b1755de-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L117)

<a id="type-dc92ca8b1755de-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L131)

<a id="type-dc92ca8b1755de-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L134)

<a id="type-dc92ca8b1755de-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L135)

<a id="type-dc92ca8b1755de-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L138)

<a id="type-dc92ca8b1755de-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L140)

<a id="type-dc92ca8b1755de-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L141)

<a id="type-dc92ca8b1755de-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L142)

<a id="type-dc92ca8b1755de-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L144)

<a id="type-dc92ca8b1755de-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L146)

<a id="type-dc92ca8b1755de-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L147)

<a id="type-dc92ca8b1755de-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L148)

<a id="type-dc92ca8b1755de-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L170)

<a id="type-dc92ca8b1755de-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L173)

<a id="type-dc92ca8b1755de-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L175)

<a id="type-dc92ca8b1755de-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L178)

<a id="type-dc92ca8b1755de-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L205)

<a id="type-dc92ca8b1755de-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L206)

<a id="type-dc92ca8b1755de-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L207)

<a id="type-dc92ca8b1755de-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L208)

<a id="type-37cd2737536502"></a> **`CollectiveMma`**。

<a id="type-37cd2737536502-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L104)

<a id="type-37cd2737536502-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L119)

<a id="type-37cd2737536502-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L122)

<a id="type-37cd2737536502-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L123)

<a id="type-37cd2737536502-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L129)

<a id="type-37cd2737536502-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L130)

<a id="type-37cd2737536502-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L137)

<a id="type-37cd2737536502-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L143)

<a id="type-37cd2737536502-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L144)

<a id="type-37cd2737536502-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L145)

<a id="type-37cd2737536502-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L172)

<a id="type-37cd2737536502-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L173)

<a id="type-37cd2737536502-88447f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaSparseUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L180)

<a id="type-37cd2737536502-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L184)

<a id="type-37cd2737536502-856c0d"></a> tile 几何 `TileShapeE` 在此特化采用 `decltype(replace<2>(TileShape{}, lcm(size<2>(TileShape{}), typename SparseConfig::TensorEAtomK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L190)

<a id="type-37cd2737536502-2a052b"></a> MMA 几何 `MmaShapeE_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShapeE{}), size<2>(TileShapeE{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L191)

<a id="type-37cd2737536502-390143"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomE{}, append(MmaShapeE_MK{}, Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L216)

<a id="type-37cd2737536502-994a85"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMmaRaw>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L246)

<a id="type-37cd2737536502-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L250)

<a id="type-37cd2737536502-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L259)

<a id="type-37cd2737536502-69a0dd"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, uint_bit_t<sizeof_bits_v<ElementB>>, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L262)

<a id="type-5733fbb6486e21"></a> **`CollectiveMma`**。

<a id="type-5733fbb6486e21-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L132)

<a id="type-5733fbb6486e21-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L147)

<a id="type-5733fbb6486e21-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L150)

<a id="type-5733fbb6486e21-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L151)

<a id="type-5733fbb6486e21-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L154)

<a id="type-5733fbb6486e21-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L156)

<a id="type-5733fbb6486e21-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L157)

<a id="type-5733fbb6486e21-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L159)

<a id="type-5733fbb6486e21-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L161)

<a id="type-5733fbb6486e21-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L162)

<a id="type-5733fbb6486e21-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L184)

<a id="type-5733fbb6486e21-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L187)

<a id="type-5733fbb6486e21-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L189)

<a id="type-5733fbb6486e21-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L192)

<a id="type-5733fbb6486e21-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L219)

<a id="type-5733fbb6486e21-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L220)

<a id="type-5733fbb6486e21-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L221)

<a id="type-5733fbb6486e21-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L222)

<a id="type-1b82d52a8878a2"></a> **`CollectiveMma`**。

<a id="type-1b82d52a8878a2-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L130)

<a id="type-1b82d52a8878a2-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L144)

<a id="type-1b82d52a8878a2-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L147)

<a id="type-1b82d52a8878a2-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L148)

<a id="type-1b82d52a8878a2-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L151)

<a id="type-1b82d52a8878a2-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L153)

<a id="type-1b82d52a8878a2-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L154)

<a id="type-1b82d52a8878a2-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L156)

<a id="type-1b82d52a8878a2-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L158)

<a id="type-1b82d52a8878a2-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L159)

<a id="type-1b82d52a8878a2-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L181)

<a id="type-1b82d52a8878a2-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L184)

<a id="type-1b82d52a8878a2-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L186)

<a id="type-1b82d52a8878a2-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L189)

<a id="type-1b82d52a8878a2-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L216)

<a id="type-1b82d52a8878a2-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L217)

<a id="type-1b82d52a8878a2-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L218)

<a id="type-1b82d52a8878a2-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L219)

<a id="type-edc85b9a71394e"></a> **`CollectiveMma`**。

<a id="type-edc85b9a71394e-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L105)

<a id="type-edc85b9a71394e-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L114)

<a id="type-edc85b9a71394e-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L125)

<a id="type-edc85b9a71394e-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L130)

<a id="type-edc85b9a71394e-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L131)

<a id="type-edc85b9a71394e-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L138)

<a id="type-edc85b9a71394e-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L143)

<a id="type-edc85b9a71394e-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L144)

<a id="type-edc85b9a71394e-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L148)

<a id="type-edc85b9a71394e-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L149)

<a id="type-edc85b9a71394e-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L160)

<a id="type-edc85b9a71394e-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L164)

<a id="type-edc85b9a71394e-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L177)

<a id="type-edc85b9a71394e-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L178)

<a id="type-edc85b9a71394e-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L179)

<a id="type-edc85b9a71394e-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L180)

<a id="type-edc85b9a71394e-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L185)

<a id="type-edc85b9a71394e-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L186)

<a id="type-edc85b9a71394e-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L187)

<a id="type-edc85b9a71394e-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L188)

<a id="type-edc85b9a71394e-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L190)

<a id="type-edc85b9a71394e-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L191)

<a id="type-edc85b9a71394e-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L192)

<a id="type-edc85b9a71394e-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L193)

<a id="type-edc85b9a71394e-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L201)

<a id="type-edc85b9a71394e-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L205)

<a id="type-edc85b9a71394e-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L234)

<a id="type-edc85b9a71394e-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L238)

<a id="type-edc85b9a71394e-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L262)

<a id="type-edc85b9a71394e-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L263)

<a id="type-edc85b9a71394e-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L268)

<a id="type-edc85b9a71394e-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L269)

<a id="type-edc85b9a71394e-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L271)

<a id="type-edc85b9a71394e-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L272)

<a id="type-d8a58c25552b38"></a> **`CollectiveMma`**。

<a id="type-d8a58c25552b38-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L103)

<a id="type-d8a58c25552b38-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L117)

<a id="type-d8a58c25552b38-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L120)

<a id="type-d8a58c25552b38-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L121)

<a id="type-d8a58c25552b38-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L124)

<a id="type-d8a58c25552b38-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L126)

<a id="type-d8a58c25552b38-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L127)

<a id="type-d8a58c25552b38-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L128)

<a id="type-d8a58c25552b38-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L130)

<a id="type-d8a58c25552b38-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L132)

<a id="type-d8a58c25552b38-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L133)

<a id="type-d8a58c25552b38-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L134)

<a id="type-d8a58c25552b38-3e265a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(CtaShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L175)

<a id="type-d8a58c25552b38-278034"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(CtaShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L176)

<a id="type-d8a58c25552b38-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L180)

<a id="type-d8a58c25552b38-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L181)

<a id="type-d8a58c25552b38-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L182)

<a id="type-d8a58c25552b38-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L183)

<a id="type-d8a58c25552b38-986d97"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L201)

<a id="type-d8a58c25552b38-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L205)

<a id="type-d8a58c25552b38-6e36f6"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L207)

<a id="type-d8a58c25552b38-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L208)

<a id="type-d8a58c25552b38-20cfd3"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync< AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L210)

<a id="type-d8a58c25552b38-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L213)

<a id="type-d8a58c25552b38-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L264)

<a id="type-d8a58c25552b38-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L265)

<a id="type-d8a58c25552b38-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L270)

<a id="type-d8a58c25552b38-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L271)

<a id="type-d8a58c25552b38-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L273)

<a id="type-d8a58c25552b38-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L274)

<a id="type-d8a58c25552b38-184c14"></a> 共享内存映射 `SmemLayoutScaleA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L279)

<a id="type-d8a58c25552b38-26ef16"></a> 共享内存映射 `SmemLayoutScaleB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L283)

<a id="type-d628dc9bd3d7f1"></a> **`CollectiveMma`**。

<a id="type-d628dc9bd3d7f1-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L102)

<a id="type-d628dc9bd3d7f1-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L122)

<a id="type-d628dc9bd3d7f1-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L123)

<a id="type-d628dc9bd3d7f1-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L128)

<a id="type-d628dc9bd3d7f1-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L131)

<a id="type-d628dc9bd3d7f1-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L134)

<a id="type-d628dc9bd3d7f1-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L157)

<a id="type-d628dc9bd3d7f1-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L158)

<a id="type-d628dc9bd3d7f1-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L160)

<a id="type-d628dc9bd3d7f1-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="type-d628dc9bd3d7f1-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-d628dc9bd3d7f1-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L211)

<a id="type-d628dc9bd3d7f1-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L212)

<a id="type-d628dc9bd3d7f1-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="type-d628dc9bd3d7f1-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L215)

<a id="type-bacd4e08b60877"></a> **`CollectiveMma`**。

<a id="type-bacd4e08b60877-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L106)

<a id="type-bacd4e08b60877-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L120)

<a id="type-bacd4e08b60877-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L123)

<a id="type-bacd4e08b60877-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L124)

<a id="type-bacd4e08b60877-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L132)

<a id="type-bacd4e08b60877-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L134)

<a id="type-bacd4e08b60877-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L136)

<a id="type-bacd4e08b60877-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L138)

<a id="type-bacd4e08b60877-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L161)

<a id="type-bacd4e08b60877-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L165)

<a id="type-bacd4e08b60877-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L213)

<a id="type-bacd4e08b60877-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L214)

<a id="type-bacd4e08b60877-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L219)

<a id="type-bacd4e08b60877-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L220)

<a id="type-bacd4e08b60877-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L222)

<a id="type-bacd4e08b60877-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L223)

<a id="type-ec7e815010c34f"></a> **`CollectiveMma`**。

<a id="type-ec7e815010c34f-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L114)

<a id="type-ec7e815010c34f-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L117)

<a id="type-ec7e815010c34f-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L122)

<a id="type-ec7e815010c34f-94f102"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L123)

<a id="type-ec7e815010c34f-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L124)

<a id="type-ec7e815010c34f-c26888"></a> 元素或操作数表示 `ElementBMmaRaw` 随 `ElementBMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L125)

<a id="type-ec7e815010c34f-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L140)

<a id="type-ec7e815010c34f-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L149)

<a id="type-ec7e815010c34f-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L152)

<a id="type-ec7e815010c34f-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L153)

<a id="type-ec7e815010c34f-d50e36"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::TransformationPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L162)

<a id="type-ec7e815010c34f-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L165)

<a id="type-ec7e815010c34f-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L167)

<a id="type-ec7e815010c34f-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L170)

<a id="type-ec7e815010c34f-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L189)

<a id="type-ec7e815010c34f-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L190)

<a id="type-ec7e815010c34f-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L191)

<a id="type-ec7e815010c34f-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L192)

<a id="type-ec7e815010c34f-ee72a5"></a> 共享内存映射 `SmemLayoutBCompute` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomBCompute{}, append(CtaShapeB_NK{}, Int<DispatchPolicy::TransformationPipelineStageCount>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_tf32.hpp#L221)

<a id="type-9b6788919995ad"></a> **`CollectiveMma`**。

<a id="type-9b6788919995ad-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L107)

<a id="type-9b6788919995ad-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L122)

<a id="type-9b6788919995ad-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L125)

<a id="type-9b6788919995ad-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L126)

<a id="type-9b6788919995ad-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L129)

<a id="type-9b6788919995ad-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L132)

<a id="type-9b6788919995ad-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L156)

<a id="type-9b6788919995ad-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L160)

<a id="type-9b6788919995ad-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L208)

<a id="type-9b6788919995ad-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L209)

<a id="type-9b6788919995ad-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L214)

<a id="type-9b6788919995ad-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L215)

<a id="type-9b6788919995ad-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L217)

<a id="type-9b6788919995ad-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L218)

<a id="type-f97878f3ab7e25"></a> **`CollectiveMma`**。

<a id="type-f97878f3ab7e25-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L105)

<a id="type-f97878f3ab7e25-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L120)

<a id="type-f97878f3ab7e25-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L123)

<a id="type-f97878f3ab7e25-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L124)

<a id="type-f97878f3ab7e25-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L127)

<a id="type-f97878f3ab7e25-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L129)

<a id="type-f97878f3ab7e25-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L130)

<a id="type-f97878f3ab7e25-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L131)

<a id="type-f97878f3ab7e25-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L133)

<a id="type-f97878f3ab7e25-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L135)

<a id="type-f97878f3ab7e25-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L136)

<a id="type-f97878f3ab7e25-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L137)

<a id="type-f97878f3ab7e25-3e265a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L178)

<a id="type-f97878f3ab7e25-278034"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L179)

<a id="type-f97878f3ab7e25-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L183)

<a id="type-f97878f3ab7e25-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L184)

<a id="type-f97878f3ab7e25-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L185)

<a id="type-f97878f3ab7e25-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L186)

<a id="type-f97878f3ab7e25-986d97"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L204)

<a id="type-f97878f3ab7e25-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L208)

<a id="type-f97878f3ab7e25-6e36f6"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L210)

<a id="type-f97878f3ab7e25-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L211)

<a id="type-f97878f3ab7e25-20cfd3"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync< AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L213)

<a id="type-f97878f3ab7e25-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L216)

<a id="type-f97878f3ab7e25-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L267)

<a id="type-f97878f3ab7e25-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L268)

<a id="type-f97878f3ab7e25-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L273)

<a id="type-f97878f3ab7e25-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L274)

<a id="type-f97878f3ab7e25-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L276)

<a id="type-f97878f3ab7e25-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L277)

<a id="type-f97878f3ab7e25-184c14"></a> 共享内存映射 `SmemLayoutScaleA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L282)

<a id="type-f97878f3ab7e25-26ef16"></a> 共享内存映射 `SmemLayoutScaleB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L286)

<a id="type-d3270ac516f1de"></a> **`CollectiveMma`**。

<a id="type-d3270ac516f1de-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L102)

<a id="type-d3270ac516f1de-15b2ea"></a> 矩阵乘加路径 `TiledMma_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L117)

<a id="type-d3270ac516f1de-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L129)

<a id="type-d3270ac516f1de-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L130)

<a id="type-d3270ac516f1de-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L135)

<a id="type-d3270ac516f1de-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L140)

<a id="type-d3270ac516f1de-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L141)

<a id="type-d3270ac516f1de-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L148)

<a id="type-d3270ac516f1de-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L163)

<a id="type-d3270ac516f1de-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="type-d3270ac516f1de-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L179)

<a id="type-d3270ac516f1de-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L180)

<a id="type-d3270ac516f1de-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L186)

<a id="type-d3270ac516f1de-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L187)

<a id="type-d3270ac516f1de-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L188)

<a id="type-d3270ac516f1de-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L189)

<a id="type-d3270ac516f1de-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L191)

<a id="type-d3270ac516f1de-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L192)

<a id="type-d3270ac516f1de-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L193)

<a id="type-d3270ac516f1de-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L194)

<a id="type-d3270ac516f1de-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L202)

<a id="type-d3270ac516f1de-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L203)

<a id="type-d3270ac516f1de-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L205)

<a id="type-d3270ac516f1de-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-d3270ac516f1de-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L243)

<a id="type-d3270ac516f1de-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L247)

<a id="type-d3270ac516f1de-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L259)

<a id="type-d3270ac516f1de-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L264)

<a id="type-d3270ac516f1de-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L265)

<a id="type-d3270ac516f1de-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L267)

<a id="type-d3270ac516f1de-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L268)

<a id="type-8aa9be7ba74538"></a> **`CollectiveMma`**。

<a id="type-8aa9be7ba74538-0f5a83"></a> 矩阵乘加路径 `TiledMma` 随 `TiledMmaPair` 的关联类型 `TiledMmaAPosAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L115)

<a id="type-8aa9be7ba74538-01d01e"></a> 矩阵乘加路径 `TiledMmaANeg` 随 `TiledMmaPair` 的关联类型 `TiledMmaANegAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L116)

<a id="type-8aa9be7ba74538-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L117)

<a id="type-8aa9be7ba74538-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L131)

<a id="type-8aa9be7ba74538-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L134)

<a id="type-8aa9be7ba74538-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L135)

<a id="type-8aa9be7ba74538-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L138)

<a id="type-8aa9be7ba74538-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L141)

<a id="type-8aa9be7ba74538-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L154)

<a id="type-8aa9be7ba74538-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L158)

<a id="type-7ce6554ee0ced1"></a> **`CollectiveMma`**。

<a id="type-7ce6554ee0ced1-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L105)

<a id="type-7ce6554ee0ced1-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L115)

<a id="type-7ce6554ee0ced1-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L117)

<a id="type-7ce6554ee0ced1-69dc23"></a> 元素或操作数表示 `ElementSFA` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L118)

<a id="type-7ce6554ee0ced1-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L120)

<a id="type-7ce6554ee0ced1-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L122)

<a id="type-7ce6554ee0ced1-d70e65"></a> 元素或操作数表示 `ElementSFB` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L123)

<a id="type-7ce6554ee0ced1-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L153)

<a id="type-7ce6554ee0ced1-3e265a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(CtaShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L159)

<a id="type-7ce6554ee0ced1-278034"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(CtaShape_MNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L160)

<a id="type-7ce6554ee0ced1-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L163)

<a id="type-7ce6554ee0ced1-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L164)

<a id="type-7ce6554ee0ced1-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L177)

<a id="type-7ce6554ee0ced1-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L178)

<a id="type-7ce6554ee0ced1-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L179)

<a id="type-7ce6554ee0ced1-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L180)

<a id="type-7ce6554ee0ced1-986d97"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L189)

<a id="type-7ce6554ee0ced1-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L193)

<a id="type-7ce6554ee0ced1-6e36f6"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L195)

<a id="type-7ce6554ee0ced1-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L196)

<a id="type-7ce6554ee0ced1-20cfd3"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync< AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L198)

<a id="type-7ce6554ee0ced1-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L201)

<a id="type-7ce6554ee0ced1-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L261)

<a id="type-7ce6554ee0ced1-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L262)

<a id="type-7ce6554ee0ced1-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L267)

<a id="type-7ce6554ee0ced1-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L268)

<a id="type-7ce6554ee0ced1-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L270)

<a id="type-7ce6554ee0ced1-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L271)

<a id="type-7ce6554ee0ced1-184c14"></a> 共享内存映射 `SmemLayoutScaleA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L276)

<a id="type-7ce6554ee0ced1-26ef16"></a> 共享内存映射 `SmemLayoutScaleB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L280)

<a id="type-513f4ac4e00209"></a> **`CollectiveMma`**。

<a id="type-513f4ac4e00209-0f5a83"></a> 矩阵乘加路径 `TiledMma` 随 `TiledMmaPair` 的关联类型 `TiledMmaAPosAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L109)

<a id="type-513f4ac4e00209-01d01e"></a> 矩阵乘加路径 `TiledMmaANeg` 随 `TiledMmaPair` 的关联类型 `TiledMmaANegAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L110)

<a id="type-513f4ac4e00209-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L111)

<a id="type-513f4ac4e00209-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L125)

<a id="type-513f4ac4e00209-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L128)

<a id="type-513f4ac4e00209-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L129)

<a id="type-513f4ac4e00209-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L137)

<a id="type-513f4ac4e00209-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L139)

<a id="type-513f4ac4e00209-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L141)

<a id="type-513f4ac4e00209-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L143)

<a id="type-513f4ac4e00209-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L155)

<a id="type-513f4ac4e00209-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L159)

<a id="type-9a6b338011281b"></a> **`CollectiveMma`**。

<a id="type-9a6b338011281b-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L120)

<a id="type-9a6b338011281b-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L123)

<a id="type-9a6b338011281b-b4a11f"></a> 元素或操作数表示 `ElementAccumulatorRaw` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L127)

<a id="type-9a6b338011281b-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L132)

<a id="type-9a6b338011281b-94f102"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L133)

<a id="type-9a6b338011281b-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L134)

<a id="type-9a6b338011281b-c26888"></a> 元素或操作数表示 `ElementBMmaRaw` 随 `ElementBMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L135)

<a id="type-9a6b338011281b-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L153)

<a id="type-9a6b338011281b-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L165)

<a id="type-9a6b338011281b-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L168)

<a id="type-9a6b338011281b-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L169)

<a id="type-9a6b338011281b-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L178)

<a id="type-9a6b338011281b-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L181)

<a id="type-9a6b338011281b-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L183)

<a id="type-9a6b338011281b-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L186)

<a id="type-9a6b338011281b-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L215)

<a id="type-9a6b338011281b-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L216)

<a id="type-9a6b338011281b-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L217)

<a id="type-9a6b338011281b-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L218)

<a id="type-5ede5f168169c2"></a> **`CollectiveMma`**。

<a id="type-5ede5f168169c2-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L105)

<a id="type-5ede5f168169c2-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L119)

<a id="type-5ede5f168169c2-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L122)

<a id="type-5ede5f168169c2-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L123)

<a id="type-5ede5f168169c2-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L126)

<a id="type-5ede5f168169c2-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L129)

<a id="type-5ede5f168169c2-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L153)

<a id="type-5ede5f168169c2-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L157)

<a id="type-5ede5f168169c2-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L205)

<a id="type-5ede5f168169c2-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L206)

<a id="type-5ede5f168169c2-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L211)

<a id="type-5ede5f168169c2-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L212)

<a id="type-5ede5f168169c2-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L214)

<a id="type-5ede5f168169c2-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized.hpp#L215)

<a id="type-82f64b10f1224c"></a> **`CollectiveMma`**。

<a id="type-82f64b10f1224c-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L102)

<a id="type-82f64b10f1224c-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L121)

<a id="type-82f64b10f1224c-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L122)

<a id="type-82f64b10f1224c-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L127)

<a id="type-82f64b10f1224c-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L130)

<a id="type-82f64b10f1224c-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L133)

<a id="type-82f64b10f1224c-37b30c"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L156)

<a id="type-82f64b10f1224c-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L157)

<a id="type-82f64b10f1224c-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L209)

<a id="type-82f64b10f1224c-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L210)

<a id="type-82f64b10f1224c-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L212)

<a id="type-82f64b10f1224c-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_cpasync_warpspecialized.hpp#L213)

<a id="type-e38c25a9fca768"></a> **`CollectiveMma`**。

<a id="type-e38c25a9fca768-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L130)

<a id="type-e38c25a9fca768-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L144)

<a id="type-e38c25a9fca768-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L147)

<a id="type-e38c25a9fca768-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L148)

<a id="type-e38c25a9fca768-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L151)

<a id="type-e38c25a9fca768-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L153)

<a id="type-e38c25a9fca768-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L154)

<a id="type-e38c25a9fca768-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L156)

<a id="type-e38c25a9fca768-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L158)

<a id="type-e38c25a9fca768-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L159)

<a id="type-e38c25a9fca768-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L181)

<a id="type-e38c25a9fca768-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L184)

<a id="type-e38c25a9fca768-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L186)

<a id="type-e38c25a9fca768-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L189)

<a id="type-e38c25a9fca768-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L211)

<a id="type-e38c25a9fca768-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L212)

<a id="type-e38c25a9fca768-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L213)

<a id="type-e38c25a9fca768-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L214)

<a id="type-e4dc51c3d32609"></a> **`CollectiveMma`**。

<a id="type-e4dc51c3d32609-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L130)

<a id="type-e4dc51c3d32609-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L144)

<a id="type-e4dc51c3d32609-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L147)

<a id="type-e4dc51c3d32609-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L148)

<a id="type-e4dc51c3d32609-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L151)

<a id="type-e4dc51c3d32609-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L153)

<a id="type-e4dc51c3d32609-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L154)

<a id="type-e4dc51c3d32609-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L156)

<a id="type-e4dc51c3d32609-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L158)

<a id="type-e4dc51c3d32609-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L159)

<a id="type-e4dc51c3d32609-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L181)

<a id="type-e4dc51c3d32609-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L184)

<a id="type-e4dc51c3d32609-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L186)

<a id="type-e4dc51c3d32609-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L189)

<a id="type-e4dc51c3d32609-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L211)

<a id="type-e4dc51c3d32609-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L212)

<a id="type-e4dc51c3d32609-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L213)

<a id="type-e4dc51c3d32609-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L214)

<a id="type-2f432dcc1a0356"></a> **`CollectiveMma`**。

<a id="type-2f432dcc1a0356-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L112)

<a id="type-2f432dcc1a0356-6bd09c"></a> 任务分发或静态调度 `KernelSchedule` 随 `DispatchPolicy` 的关联类型 `Schedule` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L121)

<a id="type-2f432dcc1a0356-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L123)

<a id="type-2f432dcc1a0356-d061c3"></a> 元素或操作数表示 `ElementScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L140)

<a id="type-2f432dcc1a0356-3b919f"></a> 元素或操作数表示 `ElementScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L141)

<a id="type-2f432dcc1a0356-0b62fc"></a> 元素或操作数表示 `ElementZeroA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L142)

<a id="type-2f432dcc1a0356-8cb3e4"></a> 元素或操作数表示 `ElementZeroB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L143)

<a id="type-2f432dcc1a0356-919959"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ElementScaleA, ElementScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L153)

<a id="type-2f432dcc1a0356-66f650"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ElementZeroA, ElementZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L154)

<a id="type-2f432dcc1a0356-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L156)

<a id="type-2f432dcc1a0356-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L157)

<a id="type-2f432dcc1a0356-106664"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L160)

<a id="type-2f432dcc1a0356-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L161)

<a id="type-2f432dcc1a0356-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L163)

<a id="type-2f432dcc1a0356-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L176)

<a id="type-2f432dcc1a0356-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L177)

<a id="type-2f432dcc1a0356-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L179)

<a id="type-2f432dcc1a0356-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L180)

<a id="type-2f432dcc1a0356-41d6f7"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `GmemTiledCopyA_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L186)

<a id="type-2f432dcc1a0356-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L192)

<a id="type-2f432dcc1a0356-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L194)

<a id="type-2f432dcc1a0356-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L195)

<a id="type-2f432dcc1a0356-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L196)

<a id="type-2f432dcc1a0356-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L197)

<a id="type-2f432dcc1a0356-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L206)

<a id="type-2f432dcc1a0356-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L207)

<a id="type-2f432dcc1a0356-42efee"></a> 共享内存映射 `InternalSmemLayoutAtomACompute` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomACompute, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L208)

<a id="type-2f432dcc1a0356-b3a3a2"></a> 共享内存映射 `InternalSmemLayoutAtomBCompute` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomBCompute, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L209)

<a id="type-2f432dcc1a0356-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L220)

<a id="type-2f432dcc1a0356-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L221)

<a id="type-2f432dcc1a0356-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L222)

<a id="type-2f432dcc1a0356-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L223)

<a id="type-2f432dcc1a0356-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L224)

<a id="type-2f432dcc1a0356-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L225)

<a id="type-2f432dcc1a0356-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L226)

<a id="type-2f432dcc1a0356-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L227)

<a id="type-2f432dcc1a0356-6b0759"></a> 坐标步长 `InternalSwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, InternalStrideA, InternalStrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L228)

<a id="type-2f432dcc1a0356-65dd51"></a> 坐标步长 `InternalSwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, InternalStrideB, InternalStrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L229)

<a id="type-2f432dcc1a0356-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L237)

<a id="type-2f432dcc1a0356-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L238)

<a id="type-2f432dcc1a0356-4f730d"></a> 矩阵乘加路径 `Load2MmaPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Load2TransformPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L249)

<a id="type-2f432dcc1a0356-6b1dd4"></a> 矩阵乘加路径 `Load2MmaPipelineState` 随 `Load2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L253)

<a id="type-2f432dcc1a0356-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L255)

<a id="type-2f432dcc1a0356-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L258)

<a id="type-2f432dcc1a0356-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L260)

<a id="type-2f432dcc1a0356-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L263)

<a id="type-2f432dcc1a0356-06c0ea"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100MixedInputBlockwiseScaleConfig< ScaleGranularityMN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L268)

<a id="type-2f432dcc1a0356-59769e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `conditional_t<!SwapAB, decltype(make_shape(size<0>(TileShape{}), size<2>(TileShape{}))), decltype(make_shape(size<1>(TileShape{}), size<2>(TileShape{})))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L272)

<a id="type-2f432dcc1a0356-2713b4"></a> 共享内存映射 `SmemLayoutAtomScale` 在此特化采用 `decltype(ScaleConfig::smem_atom_layout_scale(ScaleTileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L280)

<a id="type-6f5617f0f7de24"></a> **`CollectiveMma`**。

<a id="type-6f5617f0f7de24-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L107)

<a id="type-6f5617f0f7de24-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L118)

<a id="type-6f5617f0f7de24-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L120)

<a id="type-6f5617f0f7de24-69dc23"></a> 元素或操作数表示 `ElementSFA` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L121)

<a id="type-6f5617f0f7de24-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L123)

<a id="type-6f5617f0f7de24-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L125)

<a id="type-6f5617f0f7de24-d70e65"></a> 元素或操作数表示 `ElementSFB` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L126)

<a id="type-6f5617f0f7de24-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L156)

<a id="type-6f5617f0f7de24-3e265a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L162)

<a id="type-6f5617f0f7de24-278034"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L163)

<a id="type-6f5617f0f7de24-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L166)

<a id="type-6f5617f0f7de24-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L167)

<a id="type-6f5617f0f7de24-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L180)

<a id="type-6f5617f0f7de24-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L181)

<a id="type-6f5617f0f7de24-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L182)

<a id="type-6f5617f0f7de24-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L183)

<a id="type-6f5617f0f7de24-986d97"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L192)

<a id="type-6f5617f0f7de24-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L196)

<a id="type-6f5617f0f7de24-6e36f6"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L198)

<a id="type-6f5617f0f7de24-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L199)

<a id="type-6f5617f0f7de24-20cfd3"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync< AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L201)

<a id="type-6f5617f0f7de24-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L204)

<a id="type-6f5617f0f7de24-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L264)

<a id="type-6f5617f0f7de24-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L265)

<a id="type-6f5617f0f7de24-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L270)

<a id="type-6f5617f0f7de24-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L271)

<a id="type-6f5617f0f7de24-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L273)

<a id="type-6f5617f0f7de24-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L274)

<a id="type-6f5617f0f7de24-184c14"></a> 共享内存映射 `SmemLayoutScaleA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L279)

<a id="type-6f5617f0f7de24-26ef16"></a> 共享内存映射 `SmemLayoutScaleB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L283)

<a id="type-1b8d7d94b966e3"></a> **`CollectiveMma`**。

<a id="type-1b8d7d94b966e3-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L131)

<a id="type-1b8d7d94b966e3-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L145)

<a id="type-1b8d7d94b966e3-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L148)

<a id="type-1b8d7d94b966e3-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L149)

<a id="type-1b8d7d94b966e3-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L152)

<a id="type-1b8d7d94b966e3-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L154)

<a id="type-1b8d7d94b966e3-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L155)

<a id="type-1b8d7d94b966e3-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L157)

<a id="type-1b8d7d94b966e3-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L159)

<a id="type-1b8d7d94b966e3-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L160)

<a id="type-1b8d7d94b966e3-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L182)

<a id="type-1b8d7d94b966e3-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L185)

<a id="type-1b8d7d94b966e3-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L187)

<a id="type-1b8d7d94b966e3-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L190)

<a id="type-1b8d7d94b966e3-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L212)

<a id="type-1b8d7d94b966e3-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L213)

<a id="type-1b8d7d94b966e3-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L214)

<a id="type-1b8d7d94b966e3-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_warpspecialized_emulated.hpp#L215)

<a id="type-189965435d36f9"></a> **`CollectiveMma`**。

<a id="type-189965435d36f9-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L119)

<a id="type-189965435d36f9-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L134)

<a id="type-189965435d36f9-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L137)

<a id="type-189965435d36f9-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L138)

<a id="type-189965435d36f9-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L141)

<a id="type-189965435d36f9-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L143)

<a id="type-189965435d36f9-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L144)

<a id="type-189965435d36f9-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L145)

<a id="type-189965435d36f9-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L147)

<a id="type-189965435d36f9-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L149)

<a id="type-189965435d36f9-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L150)

<a id="type-189965435d36f9-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L151)

<a id="type-189965435d36f9-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L173)

<a id="type-189965435d36f9-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L176)

<a id="type-189965435d36f9-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L178)

<a id="type-189965435d36f9-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L181)

<a id="type-189965435d36f9-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L208)

<a id="type-189965435d36f9-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L209)

<a id="type-189965435d36f9-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L210)

<a id="type-189965435d36f9-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L211)

<a id="type-dda62f120c23e9"></a> **`CollectiveMma`**。

<a id="type-dda62f120c23e9-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L105)

<a id="type-dda62f120c23e9-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L113)

<a id="type-dda62f120c23e9-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L124)

<a id="type-dda62f120c23e9-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L129)

<a id="type-dda62f120c23e9-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L130)

<a id="type-dda62f120c23e9-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L137)

<a id="type-dda62f120c23e9-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L142)

<a id="type-dda62f120c23e9-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L143)

<a id="type-dda62f120c23e9-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L147)

<a id="type-dda62f120c23e9-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L148)

<a id="type-dda62f120c23e9-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L174)

<a id="type-dda62f120c23e9-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L175)

<a id="type-dda62f120c23e9-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L180)

<a id="type-dda62f120c23e9-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L181)

<a id="type-dda62f120c23e9-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L182)

<a id="type-dda62f120c23e9-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L183)

<a id="type-dda62f120c23e9-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L185)

<a id="type-dda62f120c23e9-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L186)

<a id="type-dda62f120c23e9-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L187)

<a id="type-dda62f120c23e9-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L188)

<a id="type-dda62f120c23e9-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L196)

<a id="type-dda62f120c23e9-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L200)

<a id="type-dda62f120c23e9-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L229)

<a id="type-dda62f120c23e9-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L233)

<a id="type-dda62f120c23e9-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L256)

<a id="type-dda62f120c23e9-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L257)

<a id="type-dda62f120c23e9-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L262)

<a id="type-dda62f120c23e9-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L263)

<a id="type-dda62f120c23e9-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L265)

<a id="type-dda62f120c23e9-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_warpspecialized.hpp#L266)

<a id="type-ceef0c62b57b77"></a> **`CollectiveMma`**。

<a id="type-ceef0c62b57b77-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L110)

<a id="type-ceef0c62b57b77-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L119)

<a id="type-ceef0c62b57b77-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L130)

<a id="type-ceef0c62b57b77-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L134)

<a id="type-ceef0c62b57b77-716e40"></a> 缩放表示 `Sm100BlkScaledConfig` 在此特化采用 `detail::Sm100BlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L135)

<a id="type-ceef0c62b57b77-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L141)

<a id="type-ceef0c62b57b77-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L146)

<a id="type-ceef0c62b57b77-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L147)

<a id="type-ceef0c62b57b77-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L151)

<a id="type-ceef0c62b57b77-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L152)

<a id="type-ceef0c62b57b77-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L163)

<a id="type-ceef0c62b57b77-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L167)

<a id="type-ceef0c62b57b77-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L181)

<a id="type-ceef0c62b57b77-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L182)

<a id="type-ceef0c62b57b77-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L183)

<a id="type-ceef0c62b57b77-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L184)

<a id="type-ceef0c62b57b77-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L189)

<a id="type-ceef0c62b57b77-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L190)

<a id="type-ceef0c62b57b77-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L191)

<a id="type-ceef0c62b57b77-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L192)

<a id="type-ceef0c62b57b77-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L194)

<a id="type-ceef0c62b57b77-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L195)

<a id="type-ceef0c62b57b77-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L196)

<a id="type-ceef0c62b57b77-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L197)

<a id="type-ceef0c62b57b77-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L205)

<a id="type-ceef0c62b57b77-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L209)

<a id="type-ceef0c62b57b77-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L242)

<a id="type-ceef0c62b57b77-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L246)

<a id="type-ceef0c62b57b77-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L270)

<a id="type-ceef0c62b57b77-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L271)

<a id="type-ceef0c62b57b77-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L276)

<a id="type-ceef0c62b57b77-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L277)

<a id="type-ceef0c62b57b77-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L279)

<a id="type-ceef0c62b57b77-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L280)

<a id="type-e78651e2915022"></a> **`CollectiveMma`**。

<a id="type-e78651e2915022-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L103)

<a id="type-e78651e2915022-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L117)

<a id="type-e78651e2915022-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L120)

<a id="type-e78651e2915022-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L121)

<a id="type-e78651e2915022-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L124)

<a id="type-e78651e2915022-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L126)

<a id="type-e78651e2915022-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L127)

<a id="type-e78651e2915022-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L128)

<a id="type-e78651e2915022-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L130)

<a id="type-e78651e2915022-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L132)

<a id="type-e78651e2915022-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L133)

<a id="type-e78651e2915022-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L134)

<a id="type-e78651e2915022-3e265a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L175)

<a id="type-e78651e2915022-278034"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(CtaShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L176)

<a id="type-e78651e2915022-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L180)

<a id="type-e78651e2915022-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L181)

<a id="type-e78651e2915022-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L182)

<a id="type-e78651e2915022-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L183)

<a id="type-e78651e2915022-986d97"></a> 主循环路径 `MainloopABPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L201)

<a id="type-e78651e2915022-c8acfd"></a> 主循环路径 `MainloopABPipelineState` 随 `MainloopABPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L205)

<a id="type-e78651e2915022-6e36f6"></a> 主循环路径 `MainloopSFPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L207)

<a id="type-e78651e2915022-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L208)

<a id="type-e78651e2915022-20cfd3"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync< AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L210)

<a id="type-e78651e2915022-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L213)

<a id="type-e78651e2915022-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L264)

<a id="type-e78651e2915022-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L265)

<a id="type-e78651e2915022-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L270)

<a id="type-e78651e2915022-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L271)

<a id="type-e78651e2915022-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L273)

<a id="type-e78651e2915022-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L274)

<a id="type-e78651e2915022-184c14"></a> 共享内存映射 `SmemLayoutScaleA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L279)

<a id="type-e78651e2915022-26ef16"></a> 共享内存映射 `SmemLayoutScaleB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L283)

<a id="type-dbf9d5ad4ffddb"></a> **`CollectiveMma`**。

<a id="type-dbf9d5ad4ffddb-b4a11f"></a> 元素或操作数表示 `ElementAccumulatorRaw` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L125)

<a id="type-dbf9d5ad4ffddb-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L130)

<a id="type-dbf9d5ad4ffddb-94f102"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L131)

<a id="type-dbf9d5ad4ffddb-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L132)

<a id="type-dbf9d5ad4ffddb-c26888"></a> 元素或操作数表示 `ElementBMmaRaw` 随 `ElementBMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L133)

<a id="type-dbf9d5ad4ffddb-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L151)

<a id="type-dbf9d5ad4ffddb-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L164)

<a id="type-dbf9d5ad4ffddb-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L167)

<a id="type-dbf9d5ad4ffddb-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L168)

<a id="type-dbf9d5ad4ffddb-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L177)

<a id="type-dbf9d5ad4ffddb-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L180)

<a id="type-dbf9d5ad4ffddb-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L182)

<a id="type-dbf9d5ad4ffddb-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L185)

<a id="type-dbf9d5ad4ffddb-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L214)

<a id="type-dbf9d5ad4ffddb-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L215)

<a id="type-dbf9d5ad4ffddb-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L216)

<a id="type-dbf9d5ad4ffddb-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L217)

<a id="type-2f31dfd8b1e5d2"></a> **`CollectiveMma`**。

<a id="type-2f31dfd8b1e5d2-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L114)

<a id="type-2f31dfd8b1e5d2-6bd09c"></a> 任务分发或静态调度 `KernelSchedule` 随 `DispatchPolicy` 的关联类型 `Schedule` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L124)

<a id="type-2f31dfd8b1e5d2-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L126)

<a id="type-2f31dfd8b1e5d2-d061c3"></a> 元素或操作数表示 `ElementScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L143)

<a id="type-2f31dfd8b1e5d2-3b919f"></a> 元素或操作数表示 `ElementScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L144)

<a id="type-2f31dfd8b1e5d2-0b62fc"></a> 元素或操作数表示 `ElementZeroA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L145)

<a id="type-2f31dfd8b1e5d2-8cb3e4"></a> 元素或操作数表示 `ElementZeroB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L146)

<a id="type-2f31dfd8b1e5d2-919959"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ElementScaleA, ElementScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L156)

<a id="type-2f31dfd8b1e5d2-66f650"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ElementZeroA, ElementZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L157)

<a id="type-2f31dfd8b1e5d2-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L159)

<a id="type-2f31dfd8b1e5d2-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L160)

<a id="type-2f31dfd8b1e5d2-106664"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L163)

<a id="type-2f31dfd8b1e5d2-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L164)

<a id="type-2f31dfd8b1e5d2-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L166)

<a id="type-2f31dfd8b1e5d2-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L179)

<a id="type-2f31dfd8b1e5d2-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L180)

<a id="type-2f31dfd8b1e5d2-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L182)

<a id="type-2f31dfd8b1e5d2-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L183)

<a id="type-2f31dfd8b1e5d2-41d6f7"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `GmemTiledCopyA_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L189)

<a id="type-2f31dfd8b1e5d2-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L195)

<a id="type-2f31dfd8b1e5d2-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L197)

<a id="type-2f31dfd8b1e5d2-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L198)

<a id="type-2f31dfd8b1e5d2-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L199)

<a id="type-2f31dfd8b1e5d2-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L200)

<a id="type-2f31dfd8b1e5d2-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L209)

<a id="type-2f31dfd8b1e5d2-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L210)

<a id="type-2f31dfd8b1e5d2-42efee"></a> 共享内存映射 `InternalSmemLayoutAtomACompute` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomACompute, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L211)

<a id="type-2f31dfd8b1e5d2-b3a3a2"></a> 共享内存映射 `InternalSmemLayoutAtomBCompute` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomBCompute, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L212)

<a id="type-2f31dfd8b1e5d2-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L223)

<a id="type-2f31dfd8b1e5d2-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L224)

<a id="type-2f31dfd8b1e5d2-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L225)

<a id="type-2f31dfd8b1e5d2-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L226)

<a id="type-2f31dfd8b1e5d2-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L227)

<a id="type-2f31dfd8b1e5d2-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L228)

<a id="type-2f31dfd8b1e5d2-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L229)

<a id="type-2f31dfd8b1e5d2-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L230)

<a id="type-2f31dfd8b1e5d2-6b0759"></a> 坐标步长 `InternalSwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, InternalStrideA, InternalStrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L231)

<a id="type-2f31dfd8b1e5d2-65dd51"></a> 坐标步长 `InternalSwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, InternalStrideB, InternalStrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L232)

<a id="type-2f31dfd8b1e5d2-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L240)

<a id="type-2f31dfd8b1e5d2-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L241)

<a id="type-2f31dfd8b1e5d2-4f730d"></a> 矩阵乘加路径 `Load2MmaPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Load2TransformPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L252)

<a id="type-2f31dfd8b1e5d2-6b1dd4"></a> 矩阵乘加路径 `Load2MmaPipelineState` 随 `Load2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L256)

<a id="type-2f31dfd8b1e5d2-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L258)

<a id="type-2f31dfd8b1e5d2-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L261)

<a id="type-2f31dfd8b1e5d2-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L263)

<a id="type-2f31dfd8b1e5d2-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L266)

<a id="type-2f31dfd8b1e5d2-06c0ea"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100MixedInputBlockwiseScaleConfig< ScaleGranularityMN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L270)

<a id="type-2f31dfd8b1e5d2-59769e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `conditional_t<!SwapAB, decltype(make_shape(size<0>(TileShape{}), size<2>(TileShape{}))), decltype(make_shape(size<1>(TileShape{}), size<2>(TileShape{})))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L274)

<a id="type-2f31dfd8b1e5d2-9b98b0"></a> 共享内存映射 `SmemLayoutAtomScaleFull` 在此特化采用 `decltype(ScaleConfig::smem_atom_layout_scale(ScaleTileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L278)

<a id="type-2f31dfd8b1e5d2-8b2ca6"></a> 共享内存映射 `SmemLayoutAtomScale` 在此特化采用 `decltype(slice(make_coord(make_coord(_,0),make_coord(_,0)), SmemLayoutAtomScaleFull{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L281)

<a id="type-4d35901c952e2a"></a> **`CollectiveMma`**。

<a id="type-4d35901c952e2a-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L102)

<a id="type-4d35901c952e2a-15b2ea"></a> 矩阵乘加路径 `TiledMma_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L117)

<a id="type-4d35901c952e2a-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L129)

<a id="type-4d35901c952e2a-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L130)

<a id="type-4d35901c952e2a-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L135)

<a id="type-4d35901c952e2a-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L140)

<a id="type-4d35901c952e2a-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L141)

<a id="type-4d35901c952e2a-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L148)

<a id="type-4d35901c952e2a-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L163)

<a id="type-4d35901c952e2a-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="type-4d35901c952e2a-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L179)

<a id="type-4d35901c952e2a-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L180)

<a id="type-4d35901c952e2a-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L186)

<a id="type-4d35901c952e2a-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L187)

<a id="type-4d35901c952e2a-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L188)

<a id="type-4d35901c952e2a-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L189)

<a id="type-4d35901c952e2a-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L191)

<a id="type-4d35901c952e2a-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L192)

<a id="type-4d35901c952e2a-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L193)

<a id="type-4d35901c952e2a-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L194)

<a id="type-4d35901c952e2a-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L202)

<a id="type-4d35901c952e2a-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L203)

<a id="type-4d35901c952e2a-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L205)

<a id="type-4d35901c952e2a-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-4d35901c952e2a-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L243)

<a id="type-4d35901c952e2a-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L247)

<a id="type-4d35901c952e2a-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L259)

<a id="type-4d35901c952e2a-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L264)

<a id="type-4d35901c952e2a-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L265)

<a id="type-4d35901c952e2a-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L267)

<a id="type-4d35901c952e2a-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L268)

<a id="type-1a97d1793dd48a"></a> **`CollectiveMma`**。

<a id="type-1a97d1793dd48a-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L109)

<a id="type-1a97d1793dd48a-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L119)

<a id="type-1a97d1793dd48a-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L130)

<a id="type-1a97d1793dd48a-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L135)

<a id="type-1a97d1793dd48a-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L136)

<a id="type-1a97d1793dd48a-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L143)

<a id="type-1a97d1793dd48a-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L148)

<a id="type-1a97d1793dd48a-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L149)

<a id="type-1a97d1793dd48a-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L158)

<a id="type-1a97d1793dd48a-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L159)

<a id="type-1a97d1793dd48a-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L170)

<a id="type-1a97d1793dd48a-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L174)

<a id="type-1a97d1793dd48a-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L187)

<a id="type-1a97d1793dd48a-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L188)

<a id="type-1a97d1793dd48a-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L189)

<a id="type-1a97d1793dd48a-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L190)

<a id="type-1a97d1793dd48a-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L195)

<a id="type-1a97d1793dd48a-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L196)

<a id="type-1a97d1793dd48a-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L197)

<a id="type-1a97d1793dd48a-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L198)

<a id="type-1a97d1793dd48a-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L200)

<a id="type-1a97d1793dd48a-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L201)

<a id="type-1a97d1793dd48a-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L202)

<a id="type-1a97d1793dd48a-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L203)

<a id="type-1a97d1793dd48a-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L211)

<a id="type-1a97d1793dd48a-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L215)

<a id="type-1a97d1793dd48a-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L244)

<a id="type-1a97d1793dd48a-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L248)

<a id="type-1a97d1793dd48a-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L272)

<a id="type-1a97d1793dd48a-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L273)

<a id="type-1a97d1793dd48a-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L278)

<a id="type-1a97d1793dd48a-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L279)

<a id="type-1a97d1793dd48a-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L281)

<a id="type-1a97d1793dd48a-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L282)

<a id="type-904455a7bc907c"></a> **`CollectiveMma`**。

<a id="type-904455a7bc907c-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L104)

<a id="type-904455a7bc907c-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L125)

<a id="type-904455a7bc907c-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L126)

<a id="type-904455a7bc907c-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L131)

<a id="type-904455a7bc907c-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L134)

<a id="type-904455a7bc907c-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L137)

<a id="type-904455a7bc907c-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L160)

<a id="type-904455a7bc907c-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="type-904455a7bc907c-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L163)

<a id="type-904455a7bc907c-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="type-904455a7bc907c-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L209)

<a id="type-904455a7bc907c-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="type-904455a7bc907c-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L215)

<a id="type-904455a7bc907c-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L217)

<a id="type-904455a7bc907c-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L218)

<a id="type-448cda1d65fa96"></a> **`CollectiveMma`**。

<a id="type-448cda1d65fa96-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L112)

<a id="type-448cda1d65fa96-6bd09c"></a> 任务分发或静态调度 `KernelSchedule` 随 `DispatchPolicy` 的关联类型 `Schedule` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L121)

<a id="type-448cda1d65fa96-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L123)

<a id="type-448cda1d65fa96-d061c3"></a> 元素或操作数表示 `ElementScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L140)

<a id="type-448cda1d65fa96-3b919f"></a> 元素或操作数表示 `ElementScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L141)

<a id="type-448cda1d65fa96-0b62fc"></a> 元素或操作数表示 `ElementZeroA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementAOptionalTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L142)

<a id="type-448cda1d65fa96-8cb3e4"></a> 元素或操作数表示 `ElementZeroB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementBOptionalTuple>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L143)

<a id="type-448cda1d65fa96-919959"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ElementScaleA, ElementScaleB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L153)

<a id="type-448cda1d65fa96-66f650"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ElementZeroA, ElementZeroB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L154)

<a id="type-448cda1d65fa96-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L156)

<a id="type-448cda1d65fa96-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L157)

<a id="type-448cda1d65fa96-106664"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L160)

<a id="type-448cda1d65fa96-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L161)

<a id="type-448cda1d65fa96-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L163)

<a id="type-448cda1d65fa96-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L176)

<a id="type-448cda1d65fa96-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L177)

<a id="type-448cda1d65fa96-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L179)

<a id="type-448cda1d65fa96-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L180)

<a id="type-448cda1d65fa96-41d6f7"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `GmemTiledCopyA_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L186)

<a id="type-448cda1d65fa96-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L192)

<a id="type-448cda1d65fa96-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L194)

<a id="type-448cda1d65fa96-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L195)

<a id="type-448cda1d65fa96-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L196)

<a id="type-448cda1d65fa96-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L197)

<a id="type-448cda1d65fa96-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L206)

<a id="type-448cda1d65fa96-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L207)

<a id="type-448cda1d65fa96-42efee"></a> 共享内存映射 `InternalSmemLayoutAtomACompute` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomACompute, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L208)

<a id="type-448cda1d65fa96-b3a3a2"></a> 共享内存映射 `InternalSmemLayoutAtomBCompute` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomBCompute, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L209)

<a id="type-448cda1d65fa96-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L220)

<a id="type-448cda1d65fa96-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L221)

<a id="type-448cda1d65fa96-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L222)

<a id="type-448cda1d65fa96-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L223)

<a id="type-448cda1d65fa96-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L224)

<a id="type-448cda1d65fa96-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L225)

<a id="type-448cda1d65fa96-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L226)

<a id="type-448cda1d65fa96-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L227)

<a id="type-448cda1d65fa96-6b0759"></a> 坐标步长 `InternalSwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, InternalStrideA, InternalStrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L228)

<a id="type-448cda1d65fa96-65dd51"></a> 坐标步长 `InternalSwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, InternalStrideB, InternalStrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L229)

<a id="type-448cda1d65fa96-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L237)

<a id="type-448cda1d65fa96-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L238)

<a id="type-448cda1d65fa96-4f730d"></a> 矩阵乘加路径 `Load2MmaPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Load2TransformPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L249)

<a id="type-448cda1d65fa96-6b1dd4"></a> 矩阵乘加路径 `Load2MmaPipelineState` 随 `Load2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L253)

<a id="type-448cda1d65fa96-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L255)

<a id="type-448cda1d65fa96-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L258)

<a id="type-448cda1d65fa96-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L260)

<a id="type-448cda1d65fa96-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L263)

<a id="type-448cda1d65fa96-06c0ea"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100MixedInputBlockwiseScaleConfig< ScaleGranularityMN, ScaleGranularityK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L267)

<a id="type-448cda1d65fa96-59769e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `conditional_t<!SwapAB, decltype(make_shape(size<0>(TileShape{}), size<2>(TileShape{}))), decltype(make_shape(size<1>(TileShape{}), size<2>(TileShape{})))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L271)

<a id="type-448cda1d65fa96-9b98b0"></a> 共享内存映射 `SmemLayoutAtomScaleFull` 在此特化采用 `decltype(ScaleConfig::smem_atom_layout_scale(ScaleTileShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L275)

<a id="type-448cda1d65fa96-8b2ca6"></a> 共享内存映射 `SmemLayoutAtomScale` 在此特化采用 `decltype(slice(make_coord(make_coord(_,0),make_coord(_,0)), SmemLayoutAtomScaleFull{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L278)

<a id="type-1d123c2241c2df"></a> **`CollectiveMma`**。

<a id="type-1d123c2241c2df-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L108)

<a id="type-1d123c2241c2df-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L122)

<a id="type-1d123c2241c2df-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L125)

<a id="type-1d123c2241c2df-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L126)

<a id="type-1d123c2241c2df-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L134)

<a id="type-1d123c2241c2df-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L136)

<a id="type-1d123c2241c2df-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L138)

<a id="type-1d123c2241c2df-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L140)

<a id="type-1d123c2241c2df-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L163)

<a id="type-1d123c2241c2df-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L167)

<a id="type-1d123c2241c2df-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L215)

<a id="type-1d123c2241c2df-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L216)

<a id="type-1d123c2241c2df-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L221)

<a id="type-1d123c2241c2df-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L222)

<a id="type-1d123c2241c2df-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L224)

<a id="type-1d123c2241c2df-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L225)

<a id="type-d2193244960f48"></a> **`CollectiveMma`**。

<a id="type-d2193244960f48-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L105)

<a id="type-d2193244960f48-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L114)

<a id="type-d2193244960f48-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L125)

<a id="type-d2193244960f48-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L130)

<a id="type-d2193244960f48-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L131)

<a id="type-d2193244960f48-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L138)

<a id="type-d2193244960f48-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L143)

<a id="type-d2193244960f48-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L144)

<a id="type-d2193244960f48-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L153)

<a id="type-d2193244960f48-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L154)

<a id="type-d2193244960f48-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L165)

<a id="type-d2193244960f48-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L169)

<a id="type-d2193244960f48-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L182)

<a id="type-d2193244960f48-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L183)

<a id="type-d2193244960f48-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L184)

<a id="type-d2193244960f48-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L185)

<a id="type-d2193244960f48-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L190)

<a id="type-d2193244960f48-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L191)

<a id="type-d2193244960f48-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L192)

<a id="type-d2193244960f48-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L193)

<a id="type-d2193244960f48-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L195)

<a id="type-d2193244960f48-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L196)

<a id="type-d2193244960f48-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L197)

<a id="type-d2193244960f48-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L198)

<a id="type-d2193244960f48-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L206)

<a id="type-d2193244960f48-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L210)

<a id="type-d2193244960f48-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L239)

<a id="type-d2193244960f48-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L243)

<a id="type-d2193244960f48-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L267)

<a id="type-d2193244960f48-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L268)

<a id="type-d2193244960f48-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L273)

<a id="type-d2193244960f48-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L274)

<a id="type-d2193244960f48-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L276)

<a id="type-d2193244960f48-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L277)

<a id="type-bf65a4e4870e71"></a> **`CollectiveMma`**。

<a id="type-bf65a4e4870e71-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L107)

<a id="type-bf65a4e4870e71-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L116)

<a id="type-bf65a4e4870e71-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L127)

<a id="type-bf65a4e4870e71-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L132)

<a id="type-bf65a4e4870e71-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L133)

<a id="type-bf65a4e4870e71-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L140)

<a id="type-bf65a4e4870e71-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L145)

<a id="type-bf65a4e4870e71-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L146)

<a id="type-bf65a4e4870e71-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L155)

<a id="type-bf65a4e4870e71-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L156)

<a id="type-bf65a4e4870e71-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L167)

<a id="type-bf65a4e4870e71-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L171)

<a id="type-bf65a4e4870e71-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L184)

<a id="type-bf65a4e4870e71-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L185)

<a id="type-bf65a4e4870e71-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L186)

<a id="type-bf65a4e4870e71-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L187)

<a id="type-bf65a4e4870e71-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L192)

<a id="type-bf65a4e4870e71-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L193)

<a id="type-bf65a4e4870e71-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L194)

<a id="type-bf65a4e4870e71-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L195)

<a id="type-bf65a4e4870e71-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L197)

<a id="type-bf65a4e4870e71-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L198)

<a id="type-bf65a4e4870e71-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L199)

<a id="type-bf65a4e4870e71-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L200)

<a id="type-bf65a4e4870e71-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L208)

<a id="type-bf65a4e4870e71-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L212)

<a id="type-bf65a4e4870e71-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L241)

<a id="type-bf65a4e4870e71-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L245)

<a id="type-bf65a4e4870e71-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L269)

<a id="type-bf65a4e4870e71-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L270)

<a id="type-bf65a4e4870e71-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L275)

<a id="type-bf65a4e4870e71-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L276)

<a id="type-bf65a4e4870e71-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L278)

<a id="type-bf65a4e4870e71-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L279)

<a id="type-ca83443d3371a6"></a> **`CollectiveMma`**。

<a id="type-ca83443d3371a6-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L133)

<a id="type-ca83443d3371a6-94f102"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L134)

<a id="type-ca83443d3371a6-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L135)

<a id="type-ca83443d3371a6-c26888"></a> 元素或操作数表示 `ElementBMmaRaw` 随 `ElementBMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L136)

<a id="type-ca83443d3371a6-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L151)

<a id="type-ca83443d3371a6-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L160)

<a id="type-ca83443d3371a6-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L163)

<a id="type-ca83443d3371a6-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L164)

<a id="type-ca83443d3371a6-d50e36"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::TransformationPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L173)

<a id="type-ca83443d3371a6-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L176)

<a id="type-ca83443d3371a6-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L178)

<a id="type-ca83443d3371a6-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L181)

<a id="type-ca83443d3371a6-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L200)

<a id="type-ca83443d3371a6-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L201)

<a id="type-ca83443d3371a6-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L202)

<a id="type-ca83443d3371a6-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L203)

<a id="type-ca83443d3371a6-ee72a5"></a> 共享内存映射 `SmemLayoutBCompute` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomBCompute{}, append(CtaShapeB_NK{}, Int<DispatchPolicy::TransformationPipelineStageCount>{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_tf32.hpp#L232)

<a id="type-fb614d14d0b9b4"></a> **`CollectiveMma`**。

<a id="type-fb614d14d0b9b4-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L106)

<a id="type-fb614d14d0b9b4-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L121)

<a id="type-fb614d14d0b9b4-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L122)

<a id="type-fb614d14d0b9b4-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L128)

<a id="type-fb614d14d0b9b4-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L131)

<a id="type-fb614d14d0b9b4-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L134)

<a id="type-fb614d14d0b9b4-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L157)

<a id="type-fb614d14d0b9b4-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L158)

<a id="type-fb614d14d0b9b4-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L160)

<a id="type-fb614d14d0b9b4-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="type-fb614d14d0b9b4-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-fb614d14d0b9b4-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L211)

<a id="type-fb614d14d0b9b4-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L212)

<a id="type-fb614d14d0b9b4-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L214)

<a id="type-fb614d14d0b9b4-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L215)

<a id="type-c36674a6020425"></a> **`CollectiveMma`**。

<a id="type-c36674a6020425-b4a11f"></a> 元素或操作数表示 `ElementAccumulatorRaw` 随 `TiledMma` 的关联类型 `ValTypeC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L123)

<a id="type-c36674a6020425-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L128)

<a id="type-c36674a6020425-94f102"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L129)

<a id="type-c36674a6020425-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L130)

<a id="type-c36674a6020425-c26888"></a> 元素或操作数表示 `ElementBMmaRaw` 随 `ElementBMma` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L131)

<a id="type-c36674a6020425-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L149)

<a id="type-c36674a6020425-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L161)

<a id="type-c36674a6020425-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L164)

<a id="type-c36674a6020425-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L165)

<a id="type-c36674a6020425-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L174)

<a id="type-c36674a6020425-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L177)

<a id="type-c36674a6020425-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L179)

<a id="type-c36674a6020425-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L182)

<a id="type-c36674a6020425-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L211)

<a id="type-c36674a6020425-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L212)

<a id="type-c36674a6020425-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L213)

<a id="type-c36674a6020425-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_interleaved_complex_emulated.hpp#L214)

<a id="type-36a1beda673f74"></a> **`CollectiveMma`**。

<a id="type-36a1beda673f74-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L110)

<a id="type-36a1beda673f74-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L125)

<a id="type-36a1beda673f74-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L128)

<a id="type-36a1beda673f74-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L129)

<a id="type-36a1beda673f74-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L137)

<a id="type-36a1beda673f74-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L139)

<a id="type-36a1beda673f74-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L141)

<a id="type-36a1beda673f74-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L143)

<a id="type-36a1beda673f74-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L166)

<a id="type-36a1beda673f74-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L170)

<a id="type-36a1beda673f74-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L218)

<a id="type-36a1beda673f74-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L219)

<a id="type-36a1beda673f74-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L224)

<a id="type-36a1beda673f74-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L225)

<a id="type-36a1beda673f74-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L227)

<a id="type-36a1beda673f74-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_rcggemm.hpp#L228)

<a id="type-561e819063d9f9"></a> **`CollectiveMma`**。

<a id="type-561e819063d9f9-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L107)

<a id="type-561e819063d9f9-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L116)

<a id="type-561e819063d9f9-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L127)

<a id="type-561e819063d9f9-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L132)

<a id="type-561e819063d9f9-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L133)

<a id="type-561e819063d9f9-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L140)

<a id="type-561e819063d9f9-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L145)

<a id="type-561e819063d9f9-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L146)

<a id="type-561e819063d9f9-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L155)

<a id="type-561e819063d9f9-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L156)

<a id="type-561e819063d9f9-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L167)

<a id="type-561e819063d9f9-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L171)

<a id="type-561e819063d9f9-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L184)

<a id="type-561e819063d9f9-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L185)

<a id="type-561e819063d9f9-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L186)

<a id="type-561e819063d9f9-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L187)

<a id="type-561e819063d9f9-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L192)

<a id="type-561e819063d9f9-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L193)

<a id="type-561e819063d9f9-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L194)

<a id="type-561e819063d9f9-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L195)

<a id="type-561e819063d9f9-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L197)

<a id="type-561e819063d9f9-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L198)

<a id="type-561e819063d9f9-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L199)

<a id="type-561e819063d9f9-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L200)

<a id="type-561e819063d9f9-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L208)

<a id="type-561e819063d9f9-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L212)

<a id="type-561e819063d9f9-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L241)

<a id="type-561e819063d9f9-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L245)

<a id="type-561e819063d9f9-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L269)

<a id="type-561e819063d9f9-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L270)

<a id="type-561e819063d9f9-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L275)

<a id="type-561e819063d9f9-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L276)

<a id="type-561e819063d9f9-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L278)

<a id="type-561e819063d9f9-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L279)

<a id="type-96d17a4427e7c5"></a> **`CollectiveMma`**。

<a id="type-96d17a4427e7c5-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L118)

<a id="type-96d17a4427e7c5-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L132)

<a id="type-96d17a4427e7c5-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L135)

<a id="type-96d17a4427e7c5-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L136)

<a id="type-96d17a4427e7c5-ee3477"></a> 元素或操作数表示 `PackedElementA` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L139)

<a id="type-96d17a4427e7c5-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L141)

<a id="type-96d17a4427e7c5-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L142)

<a id="type-96d17a4427e7c5-5decab"></a> 元素或操作数表示 `PackedElementAMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L143)

<a id="type-96d17a4427e7c5-5d7c99"></a> 元素或操作数表示 `PackedElementB` 在此特化采用 `float2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L145)

<a id="type-96d17a4427e7c5-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L147)

<a id="type-96d17a4427e7c5-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L148)

<a id="type-96d17a4427e7c5-eb166f"></a> 元素或操作数表示 `PackedElementBMma` 在此特化采用 `uint32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L149)

<a id="type-96d17a4427e7c5-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L171)

<a id="type-96d17a4427e7c5-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L174)

<a id="type-96d17a4427e7c5-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L176)

<a id="type-96d17a4427e7c5-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L179)

<a id="type-96d17a4427e7c5-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L201)

<a id="type-96d17a4427e7c5-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L202)

<a id="type-96d17a4427e7c5-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L203)

<a id="type-96d17a4427e7c5-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L204)

<a id="type-348401c8df3446"></a> **`CollectiveMma`**。

<a id="type-348401c8df3446-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L107)

<a id="type-348401c8df3446-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L121)

<a id="type-348401c8df3446-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L124)

<a id="type-348401c8df3446-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L125)

<a id="type-348401c8df3446-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L128)

<a id="type-348401c8df3446-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L130)

<a id="type-348401c8df3446-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L132)

<a id="type-348401c8df3446-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L134)

<a id="type-348401c8df3446-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L157)

<a id="type-348401c8df3446-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L161)

<a id="type-348401c8df3446-3bec33"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L209)

<a id="type-348401c8df3446-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L210)

<a id="type-348401c8df3446-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L215)

<a id="type-348401c8df3446-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L216)

<a id="type-348401c8df3446-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L218)

<a id="type-348401c8df3446-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized.hpp#L219)

<a id="type-530dd6ec3ccfa4"></a> **`CollectiveMma`**。

<a id="type-530dd6ec3ccfa4-d550ec"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma_::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L112)

<a id="type-530dd6ec3ccfa4-6bd09c"></a> 任务分发或静态调度 `KernelSchedule` 随 `DispatchPolicy` 的关联类型 `Schedule` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L121)

<a id="type-530dd6ec3ccfa4-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L123)

<a id="type-530dd6ec3ccfa4-d061c3"></a> 元素或操作数表示 `ElementScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L140)

<a id="type-530dd6ec3ccfa4-3b919f"></a> 元素或操作数表示 `ElementScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L141)

<a id="type-530dd6ec3ccfa4-0b62fc"></a> 元素或操作数表示 `ElementZeroA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L142)

<a id="type-530dd6ec3ccfa4-8cb3e4"></a> 元素或操作数表示 `ElementZeroB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<2, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L143)

<a id="type-530dd6ec3ccfa4-919959"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ElementScaleA, ElementScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L153)

<a id="type-530dd6ec3ccfa4-66f650"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ElementZeroA, ElementZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L154)

<a id="type-530dd6ec3ccfa4-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L156)

<a id="type-530dd6ec3ccfa4-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L157)

<a id="type-530dd6ec3ccfa4-106664"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L160)

<a id="type-530dd6ec3ccfa4-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L161)

<a id="type-530dd6ec3ccfa4-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L163)

<a id="type-530dd6ec3ccfa4-e49c44"></a> CTA tile `CtaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L176)

<a id="type-530dd6ec3ccfa4-d50f07"></a> CTA tile `CtaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L177)

<a id="type-530dd6ec3ccfa4-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L179)

<a id="type-530dd6ec3ccfa4-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L180)

<a id="type-530dd6ec3ccfa4-41d6f7"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `GmemTiledCopyA_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L186)

<a id="type-530dd6ec3ccfa4-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L192)

<a id="type-530dd6ec3ccfa4-16ff1a"></a> 共享内存映射 `SmemLayoutAtomA` 随 `SmemLayoutAtomsA` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L194)

<a id="type-530dd6ec3ccfa4-4284a0"></a> 共享内存映射 `SmemLayoutAtomACompute` 随 `SmemLayoutAtomsA` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L195)

<a id="type-530dd6ec3ccfa4-924279"></a> 共享内存映射 `SmemLayoutAtomB` 随 `SmemLayoutAtomsB` 的关联类型 `InputLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L196)

<a id="type-530dd6ec3ccfa4-7e9d31"></a> 共享内存映射 `SmemLayoutAtomBCompute` 随 `SmemLayoutAtomsB` 的关联类型 `ComputeLayoutAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L197)

<a id="type-530dd6ec3ccfa4-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L206)

<a id="type-530dd6ec3ccfa4-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L207)

<a id="type-530dd6ec3ccfa4-42efee"></a> 共享内存映射 `InternalSmemLayoutAtomACompute` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomACompute, SmemLayoutAtomBCompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L208)

<a id="type-530dd6ec3ccfa4-b3a3a2"></a> 共享内存映射 `InternalSmemLayoutAtomBCompute` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomBCompute, SmemLayoutAtomACompute>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L209)

<a id="type-530dd6ec3ccfa4-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L220)

<a id="type-530dd6ec3ccfa4-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L221)

<a id="type-530dd6ec3ccfa4-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L222)

<a id="type-530dd6ec3ccfa4-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L223)

<a id="type-530dd6ec3ccfa4-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L224)

<a id="type-530dd6ec3ccfa4-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L225)

<a id="type-530dd6ec3ccfa4-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L226)

<a id="type-530dd6ec3ccfa4-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L227)

<a id="type-530dd6ec3ccfa4-6b0759"></a> 坐标步长 `InternalSwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, InternalStrideA, InternalStrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L228)

<a id="type-530dd6ec3ccfa4-65dd51"></a> 坐标步长 `InternalSwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, InternalStrideB, InternalStrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L229)

<a id="type-530dd6ec3ccfa4-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L237)

<a id="type-530dd6ec3ccfa4-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L238)

<a id="type-530dd6ec3ccfa4-4f730d"></a> 矩阵乘加路径 `Load2MmaPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Load2TransformPipelineStageCount, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L249)

<a id="type-530dd6ec3ccfa4-6b1dd4"></a> 矩阵乘加路径 `Load2MmaPipelineState` 随 `Load2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L253)

<a id="type-530dd6ec3ccfa4-f547cf"></a> 矩阵乘加路径 `Transform2MmaPipeline` 在此特化采用 `PipelineUmmaConsumerAsync< DispatchPolicy::Transform2MmaPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L255)

<a id="type-530dd6ec3ccfa4-d22cf6"></a> 矩阵乘加路径 `Transform2MmaPipelineState` 随 `Transform2MmaPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L258)

<a id="type-530dd6ec3ccfa4-9e05db"></a> 矩阵乘加路径 `Mma2AccumPipeline` 在此特化采用 `PipelineUmmaAsync< DispatchPolicy::Schedule::AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L260)

<a id="type-530dd6ec3ccfa4-2ffa3d"></a> 矩阵乘加路径 `Mma2AccumPipelineState` 随 `Mma2AccumPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L263)

<a id="type-530dd6ec3ccfa4-06c0ea"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100MixedInputBlockwiseScaleConfig< ScaleGranularityMN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L267)

<a id="type-530dd6ec3ccfa4-59769e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `conditional_t<!SwapAB, decltype(make_shape(size<0>(TileShape{}), size<2>(TileShape{}))), decltype(make_shape(size<1>(TileShape{}), size<2>(TileShape{})))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L271)

<a id="type-530dd6ec3ccfa4-9b98b0"></a> 共享内存映射 `SmemLayoutAtomScaleFull` 在此特化采用 `decltype(ScaleConfig::smem_atom_layout_scale(ScaleTileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L275)

<a id="type-530dd6ec3ccfa4-8b2ca6"></a> 共享内存映射 `SmemLayoutAtomScale` 在此特化采用 `decltype(slice(make_coord(make_coord(_,0),make_coord(_,0)), SmemLayoutAtomScaleFull{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L278)

<a id="type-7ed1041623f6d9"></a> **`CollectiveMma`**。

<a id="type-7ed1041623f6d9-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L106)

<a id="type-7ed1041623f6d9-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L114)

<a id="type-7ed1041623f6d9-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L125)

<a id="type-7ed1041623f6d9-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L129)

<a id="type-7ed1041623f6d9-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L130)

<a id="type-7ed1041623f6d9-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L137)

<a id="type-7ed1041623f6d9-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L147)

<a id="type-7ed1041623f6d9-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L148)

<a id="type-7ed1041623f6d9-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L162)

<a id="type-7ed1041623f6d9-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L163)

<a id="type-7ed1041623f6d9-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L168)

<a id="type-7ed1041623f6d9-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L169)

<a id="type-7ed1041623f6d9-407806"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L170)

<a id="type-7ed1041623f6d9-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L175)

<a id="type-7ed1041623f6d9-62fc0f"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<2>(LayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L189)

<a id="type-7ed1041623f6d9-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L190)

<a id="type-7ed1041623f6d9-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L195)

<a id="type-7ed1041623f6d9-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L196)

<a id="type-7ed1041623f6d9-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L197)

<a id="type-7ed1041623f6d9-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L198)

<a id="type-7ed1041623f6d9-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L202)

<a id="type-7ed1041623f6d9-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L203)

<a id="type-7ed1041623f6d9-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L204)

<a id="type-7ed1041623f6d9-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L205)

<a id="type-7ed1041623f6d9-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L225)

<a id="type-7ed1041623f6d9-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L226)

<a id="type-7ed1041623f6d9-88447f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaSparseUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L233)

<a id="type-7ed1041623f6d9-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L237)

<a id="type-7ed1041623f6d9-856c0d"></a> tile 几何 `TileShapeE` 在此特化采用 `decltype(replace<2>(TileShape{}, lcm(size<2>(TileShape{}), typename SparseConfig::TensorEAtomK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L243)

<a id="type-7ed1041623f6d9-2a052b"></a> MMA 几何 `MmaShapeE_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShapeE{}), size<2>(TileShapeE{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L244)

<a id="type-7ed1041623f6d9-390143"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomE{}, append(MmaShapeE_MK{}, Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L269)

<a id="type-7ed1041623f6d9-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L280)

<a id="type-7ed1041623f6d9-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L284)

<a id="type-7ed1041623f6d9-75afef"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementASparsity, conditional_t<IsF8F6F4, ElementAMmaRaw, ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L310)

<a id="type-7ed1041623f6d9-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L312)

<a id="type-7ed1041623f6d9-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L321)

<a id="type-7ed1041623f6d9-69a0dd"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, uint_bit_t<sizeof_bits_v<ElementB>>, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L324)

<a id="type-d9f40537a65c60"></a> **`CollectiveMma`**。

<a id="type-d9f40537a65c60-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L106)

<a id="type-d9f40537a65c60-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L122)

<a id="type-d9f40537a65c60-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L125)

<a id="type-d9f40537a65c60-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L126)

<a id="type-d9f40537a65c60-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L132)

<a id="type-d9f40537a65c60-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L133)

<a id="type-d9f40537a65c60-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L140)

<a id="type-d9f40537a65c60-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L146)

<a id="type-d9f40537a65c60-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L147)

<a id="type-d9f40537a65c60-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L148)

<a id="type-d9f40537a65c60-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L175)

<a id="type-d9f40537a65c60-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L176)

<a id="type-d9f40537a65c60-88447f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaSparseUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L183)

<a id="type-d9f40537a65c60-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L187)

<a id="type-d9f40537a65c60-856c0d"></a> tile 几何 `TileShapeE` 在此特化采用 `decltype(replace<2>(TileShape{}, lcm(size<2>(TileShape{}), typename SparseConfig::TensorEAtomK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L193)

<a id="type-d9f40537a65c60-2a052b"></a> MMA 几何 `MmaShapeE_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShapeE{}), size<2>(TileShapeE{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L194)

<a id="type-d9f40537a65c60-390143"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomE{}, append(MmaShapeE_MK{}, Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L219)

<a id="type-d9f40537a65c60-994a85"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementAMmaRaw>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L249)

<a id="type-d9f40537a65c60-3f1994"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L253)

<a id="type-d9f40537a65c60-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L262)

<a id="type-d9f40537a65c60-69a0dd"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, uint_bit_t<sizeof_bits_v<ElementB>>, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L265)

<a id="type-a06dd34d11b8fa"></a> **`CollectiveMma`**。

<a id="type-a06dd34d11b8fa-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L107)

<a id="type-a06dd34d11b8fa-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L117)

<a id="type-a06dd34d11b8fa-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L128)

<a id="type-a06dd34d11b8fa-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L133)

<a id="type-a06dd34d11b8fa-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L134)

<a id="type-a06dd34d11b8fa-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L141)

<a id="type-a06dd34d11b8fa-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L146)

<a id="type-a06dd34d11b8fa-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L147)

<a id="type-a06dd34d11b8fa-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L151)

<a id="type-a06dd34d11b8fa-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L152)

<a id="type-a06dd34d11b8fa-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L163)

<a id="type-a06dd34d11b8fa-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L167)

<a id="type-a06dd34d11b8fa-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L180)

<a id="type-a06dd34d11b8fa-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L181)

<a id="type-a06dd34d11b8fa-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L182)

<a id="type-a06dd34d11b8fa-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L183)

<a id="type-a06dd34d11b8fa-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L188)

<a id="type-a06dd34d11b8fa-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L189)

<a id="type-a06dd34d11b8fa-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L190)

<a id="type-a06dd34d11b8fa-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L191)

<a id="type-a06dd34d11b8fa-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L193)

<a id="type-a06dd34d11b8fa-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L194)

<a id="type-a06dd34d11b8fa-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L195)

<a id="type-a06dd34d11b8fa-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L196)

<a id="type-a06dd34d11b8fa-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L204)

<a id="type-a06dd34d11b8fa-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L208)

<a id="type-a06dd34d11b8fa-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L237)

<a id="type-a06dd34d11b8fa-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L241)

<a id="type-a06dd34d11b8fa-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L270)

<a id="type-a06dd34d11b8fa-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L271)

<a id="type-a06dd34d11b8fa-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L276)

<a id="type-a06dd34d11b8fa-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L277)

<a id="type-a06dd34d11b8fa-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L279)

<a id="type-a06dd34d11b8fa-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L280)

<a id="type-f8f7dbe71a73c3"></a> **`CollectiveMma`**。

<a id="type-f8f7dbe71a73c3-0f5a83"></a> 矩阵乘加路径 `TiledMma` 随 `TiledMmaPair` 的关联类型 `TiledMmaAPosAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L111)

<a id="type-f8f7dbe71a73c3-01d01e"></a> 矩阵乘加路径 `TiledMmaANeg` 随 `TiledMmaPair` 的关联类型 `TiledMmaANegAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L112)

<a id="type-f8f7dbe71a73c3-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L113)

<a id="type-f8f7dbe71a73c3-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L128)

<a id="type-f8f7dbe71a73c3-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L131)

<a id="type-f8f7dbe71a73c3-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L132)

<a id="type-f8f7dbe71a73c3-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L135)

<a id="type-f8f7dbe71a73c3-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L137)

<a id="type-f8f7dbe71a73c3-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L146)

<a id="type-f8f7dbe71a73c3-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L148)

<a id="type-f8f7dbe71a73c3-a964da"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L160)

<a id="type-f8f7dbe71a73c3-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_planar_complex.hpp#L164)

<a id="type-85b4c3b285e9df"></a> **`CollectiveMma`**。

<a id="type-85b4c3b285e9df-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L104)

<a id="type-85b4c3b285e9df-15b2ea"></a> 矩阵乘加路径 `TiledMma_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L120)

<a id="type-85b4c3b285e9df-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L132)

<a id="type-85b4c3b285e9df-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L133)

<a id="type-85b4c3b285e9df-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L138)

<a id="type-85b4c3b285e9df-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L143)

<a id="type-85b4c3b285e9df-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L144)

<a id="type-85b4c3b285e9df-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L151)

<a id="type-85b4c3b285e9df-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L166)

<a id="type-85b4c3b285e9df-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L169)

<a id="type-85b4c3b285e9df-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L182)

<a id="type-85b4c3b285e9df-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L183)

<a id="type-85b4c3b285e9df-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L189)

<a id="type-85b4c3b285e9df-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L190)

<a id="type-85b4c3b285e9df-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L191)

<a id="type-85b4c3b285e9df-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L192)

<a id="type-85b4c3b285e9df-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L194)

<a id="type-85b4c3b285e9df-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L195)

<a id="type-85b4c3b285e9df-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L196)

<a id="type-85b4c3b285e9df-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L197)

<a id="type-85b4c3b285e9df-bda6ce"></a> 主循环路径 `MainloopPipelineTMA` 在此特化采用 `PipelineTmaUmmaAsync<DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L205)

<a id="type-85b4c3b285e9df-418398"></a> 主循环路径 `MainloopPipelineTMAState` 随 `MainloopPipelineTMA` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-85b4c3b285e9df-40ed1c"></a> 主循环路径 `MainloopPipelineCpAsync` 在此特化采用 `PipelineUmmaConsumerAsync<DispatchPolicy::Stages, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L208)

<a id="type-85b4c3b285e9df-8c08ee"></a> 主循环路径 `MainloopPipelineCpAsyncState` 随 `MainloopPipelineCpAsync` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L209)

<a id="type-85b4c3b285e9df-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L246)

<a id="type-85b4c3b285e9df-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L250)

<a id="type-85b4c3b285e9df-44b028"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementAMma, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L262)

<a id="type-85b4c3b285e9df-d871f5"></a> 元素或操作数表示 `BitTypeElementA` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L267)

<a id="type-85b4c3b285e9df-692677"></a> 元素或操作数表示 `BitTypeElementB` 在此特化采用 `uint_bit_t<sizeof_bits_v<ElementB>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L268)

<a id="type-85b4c3b285e9df-c152ac"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, BitTypeElementA, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L270)

<a id="type-85b4c3b285e9df-b0a818"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, BitTypeElementB, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L271)

<a id="type-4e134fedc4f40f"></a> **`CollectiveMma`**。

<a id="type-4e134fedc4f40f-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L106)

<a id="type-4e134fedc4f40f-ce7448"></a> 矩阵原子类型 `TiledMMA_SF` 在此特化采用 `TiledMMA<MMA_Atom<typename TiledMma::MMA_ScaleFactor>, Layout<Shape<_1,_1,_1>>, Tile<Underscore,Underscore,Underscore>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L114)

<a id="type-4e134fedc4f40f-6dba37"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, AtomThrShapeMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L125)

<a id="type-4e134fedc4f40f-6efb31"></a> tile 几何 `ClusterTileShape` 在此特化采用 `decltype(make_shape(get<0>(TileShape{})*get<0>(ClusterShape{}),get<1>(TileShape{})*get<1>(ClusterShape{}),get<2>(TileShape{})*get<2>(ClusterShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L129)

<a id="type-4e134fedc4f40f-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L130)

<a id="type-4e134fedc4f40f-6a2163"></a> tile 几何 `TileShape_SF` 在此特化采用 `decltype(make_shape(get<0>(CtaShape_MNK{}), Int<CTA_N_SF>{} * shape<2>(typename TiledMma::ThrLayoutVMNK()), get<2>(TileShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L137)

<a id="type-4e134fedc4f40f-895137"></a> MMA 几何 `MmaShapeA_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L147)

<a id="type-4e134fedc4f40f-f9ebcd"></a> MMA 几何 `MmaShapeB_NK` 在此特化采用 `decltype(partition_shape_B(TiledMma{}, make_shape(size<1>(TileShape{}), size<2>(TileShape{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L148)

<a id="type-4e134fedc4f40f-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L162)

<a id="type-4e134fedc4f40f-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L163)

<a id="type-4e134fedc4f40f-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L168)

<a id="type-4e134fedc4f40f-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L169)

<a id="type-4e134fedc4f40f-407806"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L170)

<a id="type-4e134fedc4f40f-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L175)

<a id="type-4e134fedc4f40f-62fc0f"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<2>(LayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L189)

<a id="type-4e134fedc4f40f-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L190)

<a id="type-4e134fedc4f40f-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L195)

<a id="type-4e134fedc4f40f-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L196)

<a id="type-4e134fedc4f40f-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L197)

<a id="type-4e134fedc4f40f-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L198)

<a id="type-4e134fedc4f40f-8464ff"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L202)

<a id="type-4e134fedc4f40f-e8ee3a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L203)

<a id="type-4e134fedc4f40f-9bbe2f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L204)

<a id="type-4e134fedc4f40f-bee629"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L205)

<a id="type-4e134fedc4f40f-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L225)

<a id="type-4e134fedc4f40f-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L226)

<a id="type-4e134fedc4f40f-88447f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaSparseUmmaAsync< DispatchPolicy::Stages, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L233)

<a id="type-4e134fedc4f40f-c9f0ba"></a> 主循环路径 `MainloopPipelineState` 随 `MainloopPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L237)

<a id="type-4e134fedc4f40f-856c0d"></a> tile 几何 `TileShapeE` 在此特化采用 `decltype(replace<2>(TileShape{}, lcm(size<2>(TileShape{}), typename SparseConfig::TensorEAtomK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L243)

<a id="type-4e134fedc4f40f-2a052b"></a> MMA 几何 `MmaShapeE_MK` 在此特化采用 `decltype(partition_shape_A(TiledMma{}, make_shape(size<0>(TileShapeE{}), size<2>(TileShapeE{}))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L244)

<a id="type-4e134fedc4f40f-390143"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(UMMA::tile_to_mma_shape( SmemLayoutAtomE{}, append(MmaShapeE_MK{}, Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L269)

<a id="type-4e134fedc4f40f-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L280)

<a id="type-4e134fedc4f40f-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L284)

<a id="type-4e134fedc4f40f-75afef"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementASparsity, conditional_t<IsF8F6F4, ElementAMmaRaw, ElementA>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L310)

<a id="type-4e134fedc4f40f-e80f3f"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<IsF8F6F4, ElementBMma, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L312)

<a id="type-4e134fedc4f40f-6a6327"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `conditional_t<IsRuntimeDataTypeA, uint_bit_t<sizeof_bits_v<ElementA>>, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L321)

<a id="type-4e134fedc4f40f-69a0dd"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `conditional_t<IsRuntimeDataTypeB, uint_bit_t<sizeof_bits_v<ElementB>>, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L324)

[返回SM100 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
