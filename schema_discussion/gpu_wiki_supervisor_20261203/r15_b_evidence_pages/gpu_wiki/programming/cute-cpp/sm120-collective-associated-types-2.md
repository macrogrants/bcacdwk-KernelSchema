# SM120 collective · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bf252cd97d9be0"></a> **`::thrfrg_SFA`**。

<a id="type-bf252cd97d9be0-3ce396"></a> 坐标到存储偏移的映射 `AtomLayoutSFA_TV` 随 `Atom::Traits` 的关联类型 `SFALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L427)

<a id="type-3e1ec0e0838f85"></a> **`::thrfrg_SFA`**。

<a id="type-3e1ec0e0838f85-3ce396"></a> 坐标到存储偏移的映射 `AtomLayoutSFA_TV` 随 `Atom::Traits` 的关联类型 `SFALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L506)

<a id="type-546d216d0ae7f1"></a> **`::thrfrg_SFA`**。

<a id="type-546d216d0ae7f1-3ce396"></a> 坐标到存储偏移的映射 `AtomLayoutSFA_TV` 随 `Atom::Traits` 的关联类型 `SFALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L555)

<a id="type-3b22382f7a3f18"></a> **`::thrfrg_SFA`**。

<a id="type-3b22382f7a3f18-3ce396"></a> 坐标到存储偏移的映射 `AtomLayoutSFA_TV` 随 `Atom::Traits` 的关联类型 `SFALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L427)

<a id="type-bf7bdb0ae92071"></a> **`::thrfrg_SFA`**。

<a id="type-bf7bdb0ae92071-3ce396"></a> 坐标到存储偏移的映射 `AtomLayoutSFA_TV` 随 `Atom::Traits` 的关联类型 `SFALayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L555)

<a id="type-e820e9ff9803a5"></a> **`::thrfrg_SFB`**。

<a id="type-e820e9ff9803a5-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L589)

<a id="type-4f3359371b4dc8"></a> **`::thrfrg_SFB`**。

<a id="type-4f3359371b4dc8-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L530)

<a id="type-4b5cacefdb5391"></a> **`::thrfrg_SFB`**。

<a id="type-4b5cacefdb5391-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L530)

<a id="type-d28a4d2bbb865a"></a> **`::thrfrg_SFB`**。

<a id="type-d28a4d2bbb865a-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L590)

<a id="type-745d7fad25b189"></a> **`::thrfrg_SFB`**。

<a id="type-745d7fad25b189-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L473)

<a id="type-f19b5aaca08dda"></a> **`::thrfrg_SFB`**。

<a id="type-f19b5aaca08dda-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L530)

<a id="type-40e50172173964"></a> **`::thrfrg_SFB`**。

<a id="type-40e50172173964-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L462)

<a id="type-d5ac1bf302a72b"></a> **`::thrfrg_SFB`**。

<a id="type-d5ac1bf302a72b-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L462)

<a id="type-98200dcea61bb1"></a> **`::thrfrg_SFB`**。

<a id="type-98200dcea61bb1-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L541)

<a id="type-e442b3ef4391cf"></a> **`::thrfrg_SFB`**。

<a id="type-e442b3ef4391cf-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L590)

<a id="type-85be0d1ae9b5a6"></a> **`::thrfrg_SFB`**。

<a id="type-85be0d1ae9b5a6-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L462)

<a id="type-c65d228bab7c7d"></a> **`::thrfrg_SFB`**。

<a id="type-c65d228bab7c7d-dca824"></a> 坐标到存储偏移的映射 `AtomLayoutSFB_TV` 随 `Atom::Traits` 的关联类型 `SFBLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L590)

<a id="type-4bdbfe65302f60"></a> **`CollectiveBuilder`**。

<a id="type-4bdbfe65302f60-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L90)

<a id="type-4bdbfe65302f60-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L91)

<a id="type-4bdbfe65302f60-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L94)

<a id="type-4bdbfe65302f60-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L98)

<a id="type-4bdbfe65302f60-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L99)

<a id="type-4bdbfe65302f60-5ed25f"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( rr_op_selector_sm120<ElementA, ElementB, ElementAccumulator>(), AtomLayoutMNK{}, Tile<PermTileM, PermTileN, _32>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L107)

<a id="type-4bdbfe65302f60-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L121)

<a id="type-4bdbfe65302f60-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L122)

<a id="type-4bdbfe65302f60-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L124)

<a id="type-4bdbfe65302f60-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L125)

<a id="type-4bdbfe65302f60-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L128)

<a id="type-05ff145be65464"></a> **`CollectiveBuilder`**。

<a id="type-05ff145be65464-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L87)

<a id="type-05ff145be65464-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L88)

<a id="type-05ff145be65464-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L114)

<a id="type-05ff145be65464-395d64"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(detail::sm120_tile_n_permute_selector<SFVectorSize, size<1>(TileShape_MNK{})>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L115)

<a id="type-05ff145be65464-2d361a"></a> tile 的表示 `PermTileK` 在此特化采用 `conditional_t<(UseMxf8f6f4 ), _32, _64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L116)

<a id="type-05ff145be65464-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L122)

<a id="type-05ff145be65464-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L123)

<a id="type-05ff145be65464-2b8fe9"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, conditional_t<(size<1>(TileShape_MNK{}) >= 16), Layout<Shape<_4,_2,_1>>, Layout<Shape<_8,_1,_1>>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L131)

<a id="type-05ff145be65464-f0ed06"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L154)

<a id="type-05ff145be65464-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L155)

<a id="type-05ff145be65464-e9b0e2"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L157)

<a id="type-05ff145be65464-226d71"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L158)

<a id="type-05ff145be65464-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L160)

<a id="type-05ff145be65464-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L161)

<a id="type-05ff145be65464-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L164)

<a id="type-05ff145be65464-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L166)

<a id="type-05ff145be65464-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L167)

<a id="type-05ff145be65464-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L194)

<a id="type-05ff145be65464-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L195)

<a id="type-05ff145be65464-eba98c"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<(int)SFVectorSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L196)

<a id="type-05ff145be65464-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L197)

<a id="type-05ff145be65464-902d5a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout( sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L207)

<a id="type-05ff145be65464-58afb4"></a> `sSFBTileShape_N` 的编译期表示在该实例绑定为 `Int<max(size<1>(TileShape_MNK{}), 128)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L209)

<a id="type-05ff145be65464-f4d314"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout( sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L216)

<a id="type-05ff145be65464-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L218)

<a id="type-05ff145be65464-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L219)

<a id="type-05ff145be65464-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L223)

<a id="type-05ff145be65464-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L224)

<a id="type-05ff145be65464-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L225)

<a id="type-05ff145be65464-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L226)

<a id="type-05ff145be65464-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L227)

<a id="type-05ff145be65464-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L228)

<a id="type-05ff145be65464-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L229)

<a id="type-05ff145be65464-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L230)

<a id="type-45652bde05b744"></a> **`CollectiveBuilder`**。

<a id="type-45652bde05b744-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L166)

<a id="type-45652bde05b744-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L167)

<a id="type-45652bde05b744-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L189)

<a id="type-45652bde05b744-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L190)

<a id="type-45652bde05b744-a7c0bb"></a> tile 的表示 `PermTileK` 在此特化采用 `decltype(_512{} / SizeOfBits_InRegs{})`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L196)

<a id="type-45652bde05b744-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L199)

<a id="type-45652bde05b744-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L200)

<a id="type-45652bde05b744-fb9eca"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<Use2x4AtomLayout, Layout<Shape<_2,_4,_1>>, Layout<Shape<_4,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L209)

<a id="type-45652bde05b744-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L223)

<a id="type-45652bde05b744-76fe10"></a> `ElementASparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L224)

<a id="type-45652bde05b744-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L226)

<a id="type-45652bde05b744-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L227)

<a id="type-45652bde05b744-51c74e"></a> `ElementESparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L228)

<a id="type-45652bde05b744-f0ed06"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L231)

<a id="type-45652bde05b744-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L232)

<a id="type-45652bde05b744-e9b0e2"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L234)

<a id="type-45652bde05b744-226d71"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L235)

<a id="type-45652bde05b744-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L237)

<a id="type-45652bde05b744-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L238)

<a id="type-45652bde05b744-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L242)

<a id="type-45652bde05b744-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L246)

<a id="type-45652bde05b744-dab5fa"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L247)

<a id="type-45652bde05b744-6e2257"></a> 坐标到存储偏移的映射 `LayoutTupleA` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, LayoutSFA{}, StrideA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L248)

<a id="type-45652bde05b744-ea4123"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector_sparse<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{})), ElementASparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L250)

<a id="type-45652bde05b744-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L251)

<a id="type-45652bde05b744-5bc61b"></a> tile 几何 `TileShapeSf_MNK` 在此特化采用 `decltype(make_shape(ceil_div(size<0>(TileShape_MNK{}), Blk_MN{}) * Blk_MN{}, ceil_div(size<1>(TileShape_MNK{}), Blk_MN{}) * Blk_MN{}, shape<2>(TileShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L275)

<a id="type-45652bde05b744-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L280)

<a id="type-45652bde05b744-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L281)

<a id="type-45652bde05b744-7d3683"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVectorSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L282)

<a id="type-45652bde05b744-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L283)

<a id="type-45652bde05b744-902d5a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout( sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L293)

<a id="type-45652bde05b744-f4d314"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout( sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L300)

<a id="type-45652bde05b744-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L302)

<a id="type-45652bde05b744-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L303)

<a id="type-45652bde05b744-fc2b3d"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(gemm::TagToStrideB_t<GmemLayoutBTag>{}, Sm1xxBlkScaledConfig::deduce_layoutSFB()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L325)

<a id="type-165bfc3c1e3b1e"></a> **`CollectiveBuilder`**。

<a id="type-165bfc3c1e3b1e-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L171)

<a id="type-165bfc3c1e3b1e-ffc4dc"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_4,_2,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L172)

<a id="type-165bfc3c1e3b1e-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L173)

<a id="type-165bfc3c1e3b1e-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L176)

<a id="type-165bfc3c1e3b1e-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L177)

<a id="type-165bfc3c1e3b1e-c2bbad"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( rr_sparse_op_selector_sm120<ElementA, ElementB, ElementAccumulator>(), AtomLayoutMNK{}, Tile<PermTileM, PermTileN, _64>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L185)

<a id="type-165bfc3c1e3b1e-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L200)

<a id="type-165bfc3c1e3b1e-76fe10"></a> `ElementASparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L201)

<a id="type-165bfc3c1e3b1e-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L202)

<a id="type-165bfc3c1e3b1e-51c74e"></a> `ElementESparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L203)

<a id="type-165bfc3c1e3b1e-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L204)

<a id="type-165bfc3c1e3b1e-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L206)

<a id="type-165bfc3c1e3b1e-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L207)

<a id="type-165bfc3c1e3b1e-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L212)

<a id="type-165bfc3c1e3b1e-fd79c4"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, TagToStrideA_t<GmemLayoutATag>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L213)

<a id="type-165bfc3c1e3b1e-ea4123"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector_sparse<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{})), ElementASparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L216)

<a id="type-165bfc3c1e3b1e-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L217)

<a id="type-64cdb6cdaaacbc"></a> **`CollectiveBuilder`**。

<a id="type-64cdb6cdaaacbc-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L92)

<a id="type-64cdb6cdaaacbc-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L93)

<a id="type-64cdb6cdaaacbc-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L96)

<a id="type-64cdb6cdaaacbc-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L100)

<a id="type-64cdb6cdaaacbc-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L101)

<a id="type-64cdb6cdaaacbc-5ed25f"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( rr_op_selector_sm120<ElementA, ElementB, ElementAccumulator>(), AtomLayoutMNK{}, Tile<PermTileM, PermTileN, _32>{} ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L109)

<a id="type-64cdb6cdaaacbc-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L123)

<a id="type-64cdb6cdaaacbc-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L124)

<a id="type-64cdb6cdaaacbc-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L126)

<a id="type-64cdb6cdaaacbc-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L127)

<a id="type-64cdb6cdaaacbc-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L130)

<a id="type-375606376e21df"></a> **`CollectiveBuilder`**。

<a id="type-375606376e21df-6950df"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L137)

<a id="type-375606376e21df-fdc8fb"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L138)

<a id="type-375606376e21df-0207dd"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L139)

<a id="type-375606376e21df-1be023"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L140)

<a id="type-375606376e21df-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L153)

<a id="type-375606376e21df-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L154)

<a id="type-375606376e21df-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L157)

<a id="type-375606376e21df-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L161)

<a id="type-375606376e21df-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L162)

<a id="type-375606376e21df-5ed25f"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( rr_op_selector_sm120<ElementA, ElementB, ElementAccumulator>(), AtomLayoutMNK{}, Tile<PermTileM, PermTileN, _32>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L170)

<a id="type-375606376e21df-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L184)

<a id="type-375606376e21df-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L185)

<a id="type-375606376e21df-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L187)

<a id="type-375606376e21df-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L188)

<a id="type-375606376e21df-4246b1"></a> 坐标步长 `StrideSFA` 在此特化采用 `gemm::TagToStrideA_t<GmemLayoutSFATag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L192)

<a id="type-375606376e21df-bf9e04"></a> 坐标步长 `StrideSFB` 在此特化采用 `gemm::TagToStrideB_t<GmemLayoutSFBTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L193)

<a id="type-375606376e21df-2010af"></a> `BlockTileScale_M` 的编译期表示在该实例绑定为 `Int<size<0>(TileShape_MNK{}) / ScaleGranularityM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L203)

<a id="type-375606376e21df-ae1e2d"></a> `BlockTileScale_N` 的编译期表示在该实例绑定为 `Int<size<1>(TileShape_MNK{}) / ScaleGranularityN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L204)

<a id="type-375606376e21df-813f03"></a> `BlockTileScale_K` 的编译期表示在该实例绑定为 `Int<size<2>(TileShape_MNK{}) / ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L205)

<a id="type-375606376e21df-8620e0"></a> `ScaleTileShape` 的形状在该实例绑定为 `Shape<BlockTileScale_M, BlockTileScale_N, BlockTileScale_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L207)

<a id="type-375606376e21df-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L211)

<a id="type-1ea6009b51f96a"></a> **`CollectiveBuilder`**。

<a id="type-1ea6009b51f96a-6950df"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L137)

<a id="type-1ea6009b51f96a-fdc8fb"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutATagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L138)

<a id="type-1ea6009b51f96a-0207dd"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L139)

<a id="type-1ea6009b51f96a-1be023"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutBTagPair{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L140)

<a id="type-1ea6009b51f96a-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L153)

<a id="type-1ea6009b51f96a-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L154)

<a id="type-1ea6009b51f96a-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L157)

<a id="type-1ea6009b51f96a-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L161)

<a id="type-1ea6009b51f96a-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L162)

<a id="type-1ea6009b51f96a-5ed25f"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( rr_op_selector_sm120<ElementA, ElementB, ElementAccumulator>(), AtomLayoutMNK{}, Tile<PermTileM, PermTileN, _32>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L170)

<a id="type-1ea6009b51f96a-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L184)

<a id="type-1ea6009b51f96a-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L185)

<a id="type-1ea6009b51f96a-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L187)

<a id="type-1ea6009b51f96a-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L188)

<a id="type-1ea6009b51f96a-4246b1"></a> 坐标步长 `StrideSFA` 在此特化采用 `gemm::TagToStrideA_t<GmemLayoutSFATag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L192)

<a id="type-1ea6009b51f96a-bf9e04"></a> 坐标步长 `StrideSFB` 在此特化采用 `gemm::TagToStrideB_t<GmemLayoutSFBTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L193)

<a id="type-1ea6009b51f96a-2010af"></a> `BlockTileScale_M` 的编译期表示在该实例绑定为 `Int<size<0>(TileShape_MNK{}) / ScaleGranularityM>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L203)

<a id="type-1ea6009b51f96a-ae1e2d"></a> `BlockTileScale_N` 的编译期表示在该实例绑定为 `Int<size<1>(TileShape_MNK{}) / ScaleGranularityN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L204)

<a id="type-1ea6009b51f96a-813f03"></a> `BlockTileScale_K` 的编译期表示在该实例绑定为 `Int<size<2>(TileShape_MNK{}) / ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L205)

<a id="type-1ea6009b51f96a-8620e0"></a> `ScaleTileShape` 的形状在该实例绑定为 `Shape<BlockTileScale_M, BlockTileScale_N, BlockTileScale_K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L207)

<a id="type-1ea6009b51f96a-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockwise_mma_builder.inl#L211)

<a id="type-1b0e6f872d07e6"></a> **`CollectiveBuilder`**。

<a id="type-1b0e6f872d07e6-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L83)

<a id="type-1b0e6f872d07e6-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L84)

<a id="type-1b0e6f872d07e6-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L110)

<a id="type-1b0e6f872d07e6-097654"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(detail::sm120_tile_n_permute_selector<SFVectorSize>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L111)

<a id="type-1b0e6f872d07e6-2d361a"></a> tile 的表示 `PermTileK` 在此特化采用 `conditional_t<(UseMxf8f6f4 ), _32, _64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L112)

<a id="type-1b0e6f872d07e6-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L118)

<a id="type-1b0e6f872d07e6-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L119)

<a id="type-1b0e6f872d07e6-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L127)

<a id="type-1b0e6f872d07e6-f0ed06"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L148)

<a id="type-1b0e6f872d07e6-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L149)

<a id="type-1b0e6f872d07e6-e9b0e2"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L151)

<a id="type-1b0e6f872d07e6-226d71"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L152)

<a id="type-1b0e6f872d07e6-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L154)

<a id="type-1b0e6f872d07e6-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L155)

<a id="type-1b0e6f872d07e6-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L158)

<a id="type-1b0e6f872d07e6-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L160)

<a id="type-1b0e6f872d07e6-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L161)

<a id="type-1b0e6f872d07e6-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L187)

<a id="type-1b0e6f872d07e6-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L188)

<a id="type-1b0e6f872d07e6-7d3683"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVectorSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L189)

<a id="type-1b0e6f872d07e6-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L190)

<a id="type-1b0e6f872d07e6-902d5a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout( sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L200)

<a id="type-1b0e6f872d07e6-f4d314"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout( sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L207)

<a id="type-1b0e6f872d07e6-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L209)

<a id="type-1b0e6f872d07e6-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L210)

<a id="type-1b0e6f872d07e6-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L219)

<a id="type-1b0e6f872d07e6-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L220)

<a id="type-1b0e6f872d07e6-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L221)

<a id="type-1b0e6f872d07e6-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L222)

<a id="type-1b0e6f872d07e6-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L223)

<a id="type-1b0e6f872d07e6-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L224)

<a id="type-1b0e6f872d07e6-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L225)

<a id="type-1b0e6f872d07e6-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L226)

<a id="type-ccff59e5e70a8c"></a> **`CollectiveBuilder`**。

<a id="type-ccff59e5e70a8c-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L83)

<a id="type-ccff59e5e70a8c-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L84)

<a id="type-ccff59e5e70a8c-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L110)

<a id="type-ccff59e5e70a8c-097654"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(detail::sm120_tile_n_permute_selector<SFVectorSize>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L111)

<a id="type-ccff59e5e70a8c-2d361a"></a> tile 的表示 `PermTileK` 在此特化采用 `conditional_t<(UseMxf8f6f4 ), _32, _64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L112)

<a id="type-ccff59e5e70a8c-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L118)

<a id="type-ccff59e5e70a8c-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L119)

<a id="type-ccff59e5e70a8c-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L127)

<a id="type-ccff59e5e70a8c-f0ed06"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L148)

<a id="type-ccff59e5e70a8c-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L149)

<a id="type-ccff59e5e70a8c-e9b0e2"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L151)

<a id="type-ccff59e5e70a8c-226d71"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L152)

<a id="type-ccff59e5e70a8c-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L154)

<a id="type-ccff59e5e70a8c-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L155)

<a id="type-ccff59e5e70a8c-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L158)

<a id="type-ccff59e5e70a8c-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L160)

<a id="type-ccff59e5e70a8c-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L161)

<a id="type-ccff59e5e70a8c-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L187)

<a id="type-ccff59e5e70a8c-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L188)

<a id="type-ccff59e5e70a8c-eba98c"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<(int)SFVectorSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L189)

<a id="type-ccff59e5e70a8c-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L190)

<a id="type-ccff59e5e70a8c-902d5a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout( sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L200)

<a id="type-ccff59e5e70a8c-58afb4"></a> `sSFBTileShape_N` 的编译期表示在该实例绑定为 `Int<max(size<1>(TileShape_MNK{}), 128)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L202)

<a id="type-ccff59e5e70a8c-f4d314"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout( sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L209)

<a id="type-ccff59e5e70a8c-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L211)

<a id="type-ccff59e5e70a8c-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L212)

<a id="type-ccff59e5e70a8c-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L216)

<a id="type-ccff59e5e70a8c-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L217)

<a id="type-ccff59e5e70a8c-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L218)

<a id="type-ccff59e5e70a8c-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L219)

<a id="type-ccff59e5e70a8c-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L220)

<a id="type-ccff59e5e70a8c-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L221)

<a id="type-ccff59e5e70a8c-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L222)

<a id="type-ccff59e5e70a8c-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L223)

<a id="type-6941abbc9fcefc"></a> **`CollectiveBuilder`**。

<a id="type-6941abbc9fcefc-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L93)

<a id="type-6941abbc9fcefc-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L94)

<a id="type-6941abbc9fcefc-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L99)

<a id="type-6941abbc9fcefc-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L102)

<a id="type-6941abbc9fcefc-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L103)

<a id="type-6941abbc9fcefc-5ed25f"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( rr_op_selector_sm120<ElementA, ElementB, ElementAccumulator>(), AtomLayoutMNK{}, Tile<PermTileM, PermTileN, _32>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L110)

<a id="type-6941abbc9fcefc-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L122)

<a id="type-6941abbc9fcefc-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L123)

<a id="type-6941abbc9fcefc-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L125)

<a id="type-6941abbc9fcefc-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L126)

<a id="type-6941abbc9fcefc-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L129)

<a id="type-6941abbc9fcefc-bd950e"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `BuilderScheduleTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_array_mma_builder.inl#L139)

<a id="type-a17ca1ca953998"></a> **`CollectiveBuilder`**。

<a id="type-a17ca1ca953998-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L83)

<a id="type-a17ca1ca953998-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L84)

<a id="type-a17ca1ca953998-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L110)

<a id="type-a17ca1ca953998-097654"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(detail::sm120_tile_n_permute_selector<SFVectorSize>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L111)

<a id="type-a17ca1ca953998-2d361a"></a> tile 的表示 `PermTileK` 在此特化采用 `conditional_t<(UseMxf8f6f4 ), _32, _64>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L112)

<a id="type-a17ca1ca953998-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L118)

<a id="type-a17ca1ca953998-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L119)

<a id="type-a17ca1ca953998-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L127)

<a id="type-a17ca1ca953998-f0ed06"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L148)

<a id="type-a17ca1ca953998-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L149)

<a id="type-a17ca1ca953998-e9b0e2"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L151)

<a id="type-a17ca1ca953998-226d71"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L152)

<a id="type-a17ca1ca953998-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L154)

<a id="type-a17ca1ca953998-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L155)

<a id="type-a17ca1ca953998-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L158)

<a id="type-a17ca1ca953998-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L160)

<a id="type-a17ca1ca953998-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L161)

<a id="type-a17ca1ca953998-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L187)

<a id="type-a17ca1ca953998-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L188)

<a id="type-a17ca1ca953998-eba98c"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<(int)SFVectorSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L189)

<a id="type-a17ca1ca953998-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L190)

<a id="type-a17ca1ca953998-902d5a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout( sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L200)

<a id="type-a17ca1ca953998-f4d314"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout( sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L207)

<a id="type-a17ca1ca953998-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L209)

<a id="type-a17ca1ca953998-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L210)

<a id="type-a17ca1ca953998-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L214)

<a id="type-a17ca1ca953998-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L215)

<a id="type-a17ca1ca953998-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L216)

<a id="type-a17ca1ca953998-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L217)

<a id="type-a17ca1ca953998-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L218)

<a id="type-a17ca1ca953998-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L219)

<a id="type-a17ca1ca953998-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L220)

<a id="type-a17ca1ca953998-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L221)

<a id="type-5b2ca93f54ba6c"></a> **`CollectiveBuilder`**。

<a id="type-5b2ca93f54ba6c-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L171)

<a id="type-5b2ca93f54ba6c-ffc4dc"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_4,_2,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L172)

<a id="type-5b2ca93f54ba6c-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L173)

<a id="type-5b2ca93f54ba6c-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L176)

<a id="type-5b2ca93f54ba6c-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L177)

<a id="type-5b2ca93f54ba6c-c2bbad"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( rr_sparse_op_selector_sm120<ElementA, ElementB, ElementAccumulator>(), AtomLayoutMNK{}, Tile<PermTileM, PermTileN, _64>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L185)

<a id="type-5b2ca93f54ba6c-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L200)

<a id="type-5b2ca93f54ba6c-76fe10"></a> `ElementASparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L201)

<a id="type-5b2ca93f54ba6c-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L202)

<a id="type-5b2ca93f54ba6c-51c74e"></a> `ElementESparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L203)

<a id="type-5b2ca93f54ba6c-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L204)

<a id="type-5b2ca93f54ba6c-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L206)

<a id="type-5b2ca93f54ba6c-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L207)

<a id="type-5b2ca93f54ba6c-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L212)

<a id="type-5b2ca93f54ba6c-fd79c4"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, TagToStrideA_t<GmemLayoutATag>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L213)

<a id="type-5b2ca93f54ba6c-ea4123"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector_sparse<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{})), ElementASparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L216)

<a id="type-5b2ca93f54ba6c-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_sparse_mma_builder.inl#L217)

<a id="type-2fc1ce3c659ac9"></a> **`CollectiveBuilder`**。

<a id="type-2fc1ce3c659ac9-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L83)

<a id="type-2fc1ce3c659ac9-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L84)

<a id="type-2fc1ce3c659ac9-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L110)

<a id="type-2fc1ce3c659ac9-097654"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(detail::sm120_tile_n_permute_selector<SFVectorSize>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L111)

<a id="type-2fc1ce3c659ac9-2d361a"></a> tile 的表示 `PermTileK` 在此特化采用 `conditional_t<(UseMxf8f6f4 ), _32, _64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L112)

<a id="type-2fc1ce3c659ac9-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L118)

<a id="type-2fc1ce3c659ac9-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L119)

<a id="type-2fc1ce3c659ac9-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L127)

<a id="type-2fc1ce3c659ac9-f0ed06"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L148)

<a id="type-2fc1ce3c659ac9-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L149)

<a id="type-2fc1ce3c659ac9-e9b0e2"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L151)

<a id="type-2fc1ce3c659ac9-226d71"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L152)

<a id="type-2fc1ce3c659ac9-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L154)

<a id="type-2fc1ce3c659ac9-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L155)

<a id="type-2fc1ce3c659ac9-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L158)

<a id="type-2fc1ce3c659ac9-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L160)

<a id="type-2fc1ce3c659ac9-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L161)

<a id="type-2fc1ce3c659ac9-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L187)

<a id="type-2fc1ce3c659ac9-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L188)

<a id="type-2fc1ce3c659ac9-7d3683"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVectorSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L189)

<a id="type-2fc1ce3c659ac9-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L190)

<a id="type-2fc1ce3c659ac9-902d5a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout( sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L200)

<a id="type-2fc1ce3c659ac9-f4d314"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout( sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L207)

<a id="type-2fc1ce3c659ac9-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L209)

<a id="type-2fc1ce3c659ac9-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L210)

<a id="type-2fc1ce3c659ac9-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L219)

<a id="type-2fc1ce3c659ac9-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L220)

<a id="type-2fc1ce3c659ac9-52ceee"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L221)

<a id="type-2fc1ce3c659ac9-c93001"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L222)

<a id="type-2fc1ce3c659ac9-e233c0"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `conditional_t<is_same_v<InternalStrideA, StrideA>, InternalLayoutSFA, InternalLayoutSFA *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L223)

<a id="type-2fc1ce3c659ac9-f6a74c"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `conditional_t<is_same_v<InternalStrideB, StrideB>, InternalLayoutSFB, InternalLayoutSFB *>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L224)

<a id="type-2fc1ce3c659ac9-7a4f40"></a> 坐标步长 `StridePairA` 在此特化采用 `decltype(make_tuple(StrideA{}, LayoutSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L225)

<a id="type-2fc1ce3c659ac9-7c47a3"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(StrideB{}, LayoutSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm120_blockscaled_mma_builder.inl#L226)

<a id="type-8b5f0af3a68633"></a> **`CollectiveBuilder`**。

<a id="type-8b5f0af3a68633-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L92)

<a id="type-8b5f0af3a68633-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L93)

<a id="type-8b5f0af3a68633-a950ac"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_4,_2,_1>>, Layout<Shape<_2,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L96)

<a id="type-8b5f0af3a68633-a85bbc"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L100)

<a id="type-8b5f0af3a68633-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L101)

<a id="type-8b5f0af3a68633-5ed25f"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( rr_op_selector_sm120<ElementA, ElementB, ElementAccumulator>(), AtomLayoutMNK{}, Tile<PermTileM, PermTileN, _32>{} ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L109)

<a id="type-8b5f0af3a68633-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L123)

<a id="type-8b5f0af3a68633-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L124)

<a id="type-8b5f0af3a68633-72cb78"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L126)

<a id="type-8b5f0af3a68633-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L127)

<a id="type-8b5f0af3a68633-832c4d"></a> 主循环路径 `MainloopPipelineStorage` 在此特化采用 `typename PipelineTmaUmmaAsync<1>::SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_mma_builder.inl#L130)

<a id="type-b96926575e8644"></a> **`CollectiveBuilder`**。

<a id="type-b96926575e8644-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L166)

<a id="type-b96926575e8644-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L167)

<a id="type-b96926575e8644-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L189)

<a id="type-b96926575e8644-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L190)

<a id="type-b96926575e8644-a7c0bb"></a> tile 的表示 `PermTileK` 在此特化采用 `decltype(_512{} / SizeOfBits_InRegs{})`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L196)

<a id="type-b96926575e8644-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L199)

<a id="type-b96926575e8644-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L200)

<a id="type-b96926575e8644-fb9eca"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<Use2x4AtomLayout, Layout<Shape<_2,_4,_1>>, Layout<Shape<_4,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L209)

<a id="type-b96926575e8644-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L223)

<a id="type-b96926575e8644-76fe10"></a> `ElementASparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L224)

<a id="type-b96926575e8644-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L226)

<a id="type-b96926575e8644-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L227)

<a id="type-b96926575e8644-51c74e"></a> `ElementESparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L228)

<a id="type-b96926575e8644-f0ed06"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L231)

<a id="type-b96926575e8644-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L232)

<a id="type-b96926575e8644-e9b0e2"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L234)

<a id="type-b96926575e8644-226d71"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L235)

<a id="type-b96926575e8644-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L237)

<a id="type-b96926575e8644-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L238)

<a id="type-b96926575e8644-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L242)

<a id="type-b96926575e8644-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L246)

<a id="type-b96926575e8644-dab5fa"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L247)

<a id="type-b96926575e8644-6e2257"></a> 坐标到存储偏移的映射 `LayoutTupleA` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, LayoutSFA{}, StrideA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L248)

<a id="type-b96926575e8644-ea4123"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector_sparse<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{})), ElementASparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L250)

<a id="type-b96926575e8644-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L251)

<a id="type-b96926575e8644-5bc61b"></a> tile 几何 `TileShapeSf_MNK` 在此特化采用 `decltype(make_shape(ceil_div(size<0>(TileShape_MNK{}), Blk_MN{}) * Blk_MN{}, ceil_div(size<1>(TileShape_MNK{}), Blk_MN{}) * Blk_MN{}, shape<2>(TileShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L275)

<a id="type-b96926575e8644-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L280)

<a id="type-b96926575e8644-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L281)

<a id="type-b96926575e8644-eba98c"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<(int)SFVectorSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L282)

<a id="type-b96926575e8644-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L283)

<a id="type-b96926575e8644-902d5a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout( sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L293)

<a id="type-b96926575e8644-f4d314"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout( sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L300)

<a id="type-b96926575e8644-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L302)

<a id="type-b96926575e8644-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L303)

<a id="type-b96926575e8644-fc2b3d"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(gemm::TagToStrideB_t<GmemLayoutBTag>{}, Sm1xxBlkScaledConfig::deduce_layoutSFB()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L325)

<a id="type-ad46a38c5866b5"></a> **`CollectiveBuilder`**。

<a id="type-ad46a38c5866b5-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L166)

<a id="type-ad46a38c5866b5-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L167)

<a id="type-ad46a38c5866b5-e0d0c3"></a> tile 的表示 `PermTileM` 在此特化采用 `decltype(min(size<0>(TileShape_MNK{}), _128{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L189)

<a id="type-ad46a38c5866b5-597f8f"></a> tile 的表示 `PermTileN` 在此特化采用 `decltype(min(size<1>(TileShape_MNK{}), _32{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L190)

<a id="type-ad46a38c5866b5-a7c0bb"></a> tile 的表示 `PermTileK` 在此特化采用 `decltype(_512{} / SizeOfBits_InRegs{})`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L196)

<a id="type-ad46a38c5866b5-22cd39"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementA>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L199)

<a id="type-ad46a38c5866b5-96642c"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `decltype(gemm::collective::detail::sm1xx_kernel_input_element_to_mma_input_element<ElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L200)

<a id="type-ad46a38c5866b5-fb9eca"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<Use2x4AtomLayout, Layout<Shape<_2,_4,_1>>, Layout<Shape<_4,_2,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L209)

<a id="type-ad46a38c5866b5-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L223)

<a id="type-ad46a38c5866b5-76fe10"></a> `ElementASparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L224)

<a id="type-ad46a38c5866b5-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L226)

<a id="type-ad46a38c5866b5-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L227)

<a id="type-ad46a38c5866b5-51c74e"></a> `ElementESparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L228)

<a id="type-ad46a38c5866b5-f0ed06"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L231)

<a id="type-ad46a38c5866b5-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L232)

<a id="type-ad46a38c5866b5-e9b0e2"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L234)

<a id="type-ad46a38c5866b5-226d71"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L235)

<a id="type-ad46a38c5866b5-8b7eb1"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairA` 在此特化采用 `decltype(make_tuple(GmemTiledCopyA{}, GmemTiledCopySFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L237)

<a id="type-ad46a38c5866b5-e3af47"></a> 全局搬运的 tile 映射 `GmemTiledCopyPairB` 在此特化采用 `decltype(make_tuple(GmemTiledCopyB{}, GmemTiledCopySFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L238)

<a id="type-ad46a38c5866b5-919fd1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVectorSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L242)

<a id="type-ad46a38c5866b5-77fb91"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(Sm1xxSparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L246)

<a id="type-ad46a38c5866b5-dab5fa"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(Sm1xxBlkScaledConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L247)

<a id="type-ad46a38c5866b5-6e2257"></a> 坐标到存储偏移的映射 `LayoutTupleA` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}, LayoutSFA{}, StrideA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L248)

<a id="type-ad46a38c5866b5-ea4123"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::sm120_rr_smem_selector_sparse<SmemAllocTypeA, decltype(size<2>(TileShape_MNK{})), ElementASparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L250)

<a id="type-ad46a38c5866b5-61729d"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::sm120_rr_smem_selector<SmemAllocTypeB, decltype(size<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L251)

<a id="type-ad46a38c5866b5-5bc61b"></a> tile 几何 `TileShapeSf_MNK` 在此特化采用 `decltype(make_shape(ceil_div(size<0>(TileShape_MNK{}), Blk_MN{}) * Blk_MN{}, ceil_div(size<1>(TileShape_MNK{}), Blk_MN{}) * Blk_MN{}, shape<2>(TileShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L275)

<a id="type-ad46a38c5866b5-3a93d2"></a> `mnBasicBlockShape` 的形状在该实例绑定为 32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L280)

<a id="type-ad46a38c5866b5-f40a83"></a> `mnBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_16,_4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L281)

<a id="type-ad46a38c5866b5-7d3683"></a> `kBasicBlockShape` 的形状在该实例绑定为 `Shape<Int<SFVectorSize>, Int<MMA_NSF>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L282)

<a id="type-ad46a38c5866b5-294be1"></a> `kBasicBlockStride` 的步幅描述在该实例绑定为 `Stride<_0, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L283)

<a id="type-ad46a38c5866b5-902d5a"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(make_layout( sSFA_shape{}, sSFA_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L293)

<a id="type-ad46a38c5866b5-f4d314"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(make_layout( sSFB_shape{}, sSFB_stride{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L300)

<a id="type-ad46a38c5866b5-c922d1"></a> 共享内存映射 `SmemLayoutAtomsA` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomA{}, SmemLayoutAtomSFA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L302)

<a id="type-ad46a38c5866b5-e9b82b"></a> 共享内存映射 `SmemLayoutAtomsB` 在此特化采用 `decltype(make_tuple(SmemLayoutAtomB{}, SmemLayoutAtomSFB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L303)

<a id="type-ad46a38c5866b5-fc2b3d"></a> 坐标步长 `StridePairB` 在此特化采用 `decltype(make_tuple(gemm::TagToStrideB_t<GmemLayoutBTag>{}, Sm1xxBlkScaledConfig::deduce_layoutSFB()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm120_blockscaled_sparse_mma_builder.inl#L325)

<a id="type-03ed68911683a6"></a> **`CollectiveMma`**。

<a id="type-03ed68911683a6-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L106)

<a id="type-03ed68911683a6-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L110)

<a id="type-03ed68911683a6-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L111)

<a id="type-03ed68911683a6-d12b78"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L113)

<a id="type-03ed68911683a6-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L117)

<a id="type-03ed68911683a6-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L118)

<a id="type-03ed68911683a6-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L119)

<a id="type-03ed68911683a6-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L121)

<a id="type-03ed68911683a6-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L122)

<a id="type-03ed68911683a6-f1c647"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<2>(LayoutPairsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L129)

<a id="type-03ed68911683a6-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L130)

<a id="type-03ed68911683a6-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L132)

<a id="type-03ed68911683a6-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L133)

<a id="type-03ed68911683a6-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L135)

<a id="type-03ed68911683a6-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L136)

<a id="type-03ed68911683a6-0e0c8b"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L140)

<a id="type-03ed68911683a6-d0e678"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L141)

<a id="type-03ed68911683a6-3a2d14"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L142)

<a id="type-03ed68911683a6-ad019a"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L143)

<a id="type-03ed68911683a6-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L146)

<a id="type-03ed68911683a6-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L147)

<a id="type-03ed68911683a6-51cc61"></a> 全局搬运的 tile 映射 `GmemTiledCopyE` 在此特化采用 `GmemTiledCopyA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L151)

<a id="type-03ed68911683a6-6e61f4"></a> tile 几何 `TileShapeSF` 在此特化采用 `decltype(make_shape(ceil_div(size<0>(CtaShape_MNK{}), Blk_MN{}) * Blk_MN{}, ceil_div(size<1>(CtaShape_MNK{}), Blk_MN{}) * Blk_MN{}, shape<2>(CtaShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L164)

<a id="type-03ed68911683a6-0462ec"></a> tile 几何 `TileShapeB` 在此特化采用 `decltype(make_shape(size<0>(TileShape{}), size<1>(TileShape{}), ceil_div(size<2>(TileShape{}), Int<AsymmetricKRatio>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L167)

<a id="type-03ed68911683a6-995bae"></a> 主循环路径 `MainloopPipelineMK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L177)

<a id="type-03ed68911683a6-545ee4"></a> 主循环路径 `MainloopPipelineNK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L178)

<a id="type-03ed68911683a6-baa364"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::StagesA>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L209)

<a id="type-03ed68911683a6-98042a"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::StagesA>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L213)

<a id="type-03ed68911683a6-2e1560"></a> 元素或操作数表示 `TmaSourceElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementA, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L246)

<a id="type-03ed68911683a6-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L266)

<a id="type-03ed68911683a6-e0de31"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<TensorEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L267)

<a id="type-f2d108522310ef"></a> **`CollectiveMma`**。

<a id="type-f2d108522310ef-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L101)

<a id="type-f2d108522310ef-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L118)

<a id="type-281527a869d0f8"></a> **`CollectiveMma`**。

<a id="type-281527a869d0f8-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L98)

<a id="type-281527a869d0f8-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L99)

<a id="type-281527a869d0f8-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L100)

<a id="type-281527a869d0f8-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L104)

<a id="type-281527a869d0f8-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L105)

<a id="type-281527a869d0f8-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L106)

<a id="type-281527a869d0f8-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L109)

<a id="type-281527a869d0f8-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L127)

<a id="type-281527a869d0f8-d52b9a"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L180)

<a id="type-281527a869d0f8-775ef1"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L181)

<a id="type-281527a869d0f8-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L184)

<a id="type-281527a869d0f8-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L185)

<a id="type-a7967024754e90"></a> **`CollectiveMma`**。

<a id="type-a7967024754e90-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L98)

<a id="type-a7967024754e90-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L101)

<a id="type-a7967024754e90-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L103)

<a id="type-a7967024754e90-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L121)

<a id="type-a7967024754e90-d52b9a"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L174)

<a id="type-a7967024754e90-775ef1"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L175)

<a id="type-a7967024754e90-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L178)

<a id="type-a7967024754e90-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L179)

<a id="type-00bb9216d1dac1"></a> **`CollectiveMma`**。

<a id="type-00bb9216d1dac1-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L97)

<a id="type-00bb9216d1dac1-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L101)

<a id="type-00bb9216d1dac1-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L102)

<a id="type-00bb9216d1dac1-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L105)

<a id="type-00bb9216d1dac1-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L109)

<a id="type-00bb9216d1dac1-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L110)

<a id="type-00bb9216d1dac1-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L111)

<a id="type-00bb9216d1dac1-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L112)

<a id="type-00bb9216d1dac1-5c6bfb"></a> 全局搬运的 tile 映射 `GmemTiledCopyE` 在此特化采用 `GmemTiledCopyA_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L124)

<a id="type-00bb9216d1dac1-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L125)

<a id="type-00bb9216d1dac1-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L126)

<a id="type-00bb9216d1dac1-0462ec"></a> tile 几何 `TileShapeB` 在此特化采用 `decltype(make_shape(size<0>(TileShape{}), size<1>(TileShape{}), ceil_div(size<2>(TileShape{}), Int<AsymmetricKRatio>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L142)

<a id="type-00bb9216d1dac1-995bae"></a> 主循环路径 `MainloopPipelineMK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L147)

<a id="type-00bb9216d1dac1-545ee4"></a> 主循环路径 `MainloopPipelineNK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L148)

<a id="type-00bb9216d1dac1-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L226)

<a id="type-00bb9216d1dac1-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L227)

<a id="type-e2920d0ed3d99e"></a> **`CollectiveMma`**。

<a id="type-e2920d0ed3d99e-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L111)

<a id="type-e2920d0ed3d99e-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L115)

<a id="type-e2920d0ed3d99e-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L119)

<a id="type-e2920d0ed3d99e-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L120)

<a id="type-e2920d0ed3d99e-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L121)

<a id="type-e2920d0ed3d99e-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L122)

<a id="type-e2920d0ed3d99e-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L125)

<a id="type-e2920d0ed3d99e-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L126)

<a id="type-e2920d0ed3d99e-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L129)

<a id="type-e2920d0ed3d99e-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L133)

<a id="type-e2920d0ed3d99e-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L138)

<a id="type-e2920d0ed3d99e-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L139)

<a id="type-e2920d0ed3d99e-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L140)

<a id="type-e2920d0ed3d99e-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L141)

<a id="type-e2920d0ed3d99e-ce392e"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L147)

<a id="type-e2920d0ed3d99e-242eda"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L148)

<a id="type-e2920d0ed3d99e-cf2921"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L149)

<a id="type-e2920d0ed3d99e-60a344"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L150)

<a id="type-e2920d0ed3d99e-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L168)

<a id="type-e2920d0ed3d99e-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L201)

<a id="type-e2920d0ed3d99e-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L206)

<a id="type-9f432c05571fe5"></a> **`CollectiveMma`**。

<a id="type-9f432c05571fe5-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L103)

<a id="type-9f432c05571fe5-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L106)

<a id="type-9f432c05571fe5-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L108)

<a id="type-9f432c05571fe5-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma.hpp#L125)

<a id="type-d8dcb4a8c6b127"></a> **`CollectiveMma`**。

<a id="type-d8dcb4a8c6b127-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L98)

<a id="type-d8dcb4a8c6b127-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L99)

<a id="type-d8dcb4a8c6b127-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L100)

<a id="type-d8dcb4a8c6b127-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L104)

<a id="type-d8dcb4a8c6b127-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L105)

<a id="type-d8dcb4a8c6b127-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L106)

<a id="type-d8dcb4a8c6b127-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L109)

<a id="type-d8dcb4a8c6b127-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L127)

<a id="type-d8dcb4a8c6b127-d52b9a"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L180)

<a id="type-d8dcb4a8c6b127-775ef1"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L181)

<a id="type-d8dcb4a8c6b127-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L184)

<a id="type-d8dcb4a8c6b127-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L185)

<a id="type-da0f3ac5ac5d6f"></a> **`CollectiveMma`**。

<a id="type-da0f3ac5ac5d6f-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L111)

<a id="type-da0f3ac5ac5d6f-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L115)

<a id="type-da0f3ac5ac5d6f-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L119)

<a id="type-da0f3ac5ac5d6f-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L120)

<a id="type-da0f3ac5ac5d6f-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L121)

<a id="type-da0f3ac5ac5d6f-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L122)

<a id="type-da0f3ac5ac5d6f-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L125)

<a id="type-da0f3ac5ac5d6f-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L126)

<a id="type-da0f3ac5ac5d6f-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L129)

<a id="type-da0f3ac5ac5d6f-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L133)

<a id="type-da0f3ac5ac5d6f-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L138)

<a id="type-da0f3ac5ac5d6f-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L139)

<a id="type-da0f3ac5ac5d6f-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L140)

<a id="type-da0f3ac5ac5d6f-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L141)

<a id="type-da0f3ac5ac5d6f-ce392e"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L147)

<a id="type-da0f3ac5ac5d6f-242eda"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L148)

<a id="type-da0f3ac5ac5d6f-cf2921"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L149)

<a id="type-da0f3ac5ac5d6f-60a344"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L150)

<a id="type-da0f3ac5ac5d6f-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L168)

<a id="type-da0f3ac5ac5d6f-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L201)

<a id="type-da0f3ac5ac5d6f-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L206)

<a id="type-c99314ace611c9"></a> **`CollectiveMma`**。

<a id="type-c99314ace611c9-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L107)

<a id="type-c99314ace611c9-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L111)

<a id="type-c99314ace611c9-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L112)

<a id="type-c99314ace611c9-d12b78"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L114)

<a id="type-c99314ace611c9-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L118)

<a id="type-c99314ace611c9-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L119)

<a id="type-c99314ace611c9-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L120)

<a id="type-c99314ace611c9-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L122)

<a id="type-c99314ace611c9-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L123)

<a id="type-c99314ace611c9-f1c647"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<2>(LayoutPairsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L130)

<a id="type-c99314ace611c9-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L131)

<a id="type-c99314ace611c9-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L133)

<a id="type-c99314ace611c9-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L134)

<a id="type-c99314ace611c9-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L136)

<a id="type-c99314ace611c9-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L137)

<a id="type-c99314ace611c9-0e0c8b"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L141)

<a id="type-c99314ace611c9-d0e678"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L142)

<a id="type-c99314ace611c9-3a2d14"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L143)

<a id="type-c99314ace611c9-ad019a"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L144)

<a id="type-c99314ace611c9-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L147)

<a id="type-c99314ace611c9-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L148)

<a id="type-c99314ace611c9-51cc61"></a> 全局搬运的 tile 映射 `GmemTiledCopyE` 在此特化采用 `GmemTiledCopyA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L152)

<a id="type-c99314ace611c9-6e61f4"></a> tile 几何 `TileShapeSF` 在此特化采用 `decltype(make_shape(ceil_div(size<0>(CtaShape_MNK{}), Blk_MN{}) * Blk_MN{}, ceil_div(size<1>(CtaShape_MNK{}), Blk_MN{}) * Blk_MN{}, shape<2>(CtaShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L165)

<a id="type-c99314ace611c9-0462ec"></a> tile 几何 `TileShapeB` 在此特化采用 `decltype(make_shape(size<0>(TileShape{}), size<1>(TileShape{}), ceil_div(size<2>(TileShape{}), Int<AsymmetricKRatio>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L168)

<a id="type-c99314ace611c9-995bae"></a> 主循环路径 `MainloopPipelineMK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L178)

<a id="type-c99314ace611c9-545ee4"></a> 主循环路径 `MainloopPipelineNK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L179)

<a id="type-c99314ace611c9-baa364"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::StagesA>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L210)

<a id="type-c99314ace611c9-98042a"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::StagesA>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L214)

<a id="type-c99314ace611c9-2e1560"></a> 元素或操作数表示 `TmaSourceElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementA, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L247)

<a id="type-c99314ace611c9-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L267)

<a id="type-c99314ace611c9-e0de31"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<TensorEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L268)

<a id="type-1bc1e8c4806a6f"></a> **`CollectiveMma`**。

<a id="type-1bc1e8c4806a6f-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L97)

<a id="type-1bc1e8c4806a6f-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L101)

<a id="type-1bc1e8c4806a6f-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L102)

<a id="type-1bc1e8c4806a6f-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L105)

<a id="type-1bc1e8c4806a6f-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L109)

<a id="type-1bc1e8c4806a6f-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L110)

<a id="type-1bc1e8c4806a6f-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L111)

<a id="type-1bc1e8c4806a6f-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L112)

<a id="type-1bc1e8c4806a6f-5c6bfb"></a> 全局搬运的 tile 映射 `GmemTiledCopyE` 在此特化采用 `GmemTiledCopyA_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L124)

<a id="type-1bc1e8c4806a6f-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L125)

<a id="type-1bc1e8c4806a6f-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L126)

<a id="type-1bc1e8c4806a6f-0462ec"></a> tile 几何 `TileShapeB` 在此特化采用 `decltype(make_shape(size<0>(TileShape{}), size<1>(TileShape{}), ceil_div(size<2>(TileShape{}), Int<AsymmetricKRatio>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L142)

<a id="type-1bc1e8c4806a6f-995bae"></a> 主循环路径 `MainloopPipelineMK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L147)

<a id="type-1bc1e8c4806a6f-545ee4"></a> 主循环路径 `MainloopPipelineNK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L148)

<a id="type-1bc1e8c4806a6f-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L226)

<a id="type-1bc1e8c4806a6f-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L227)

<a id="type-917e04d9d65578"></a> **`CollectiveMma`**。

<a id="type-917e04d9d65578-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L101)

<a id="type-917e04d9d65578-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L118)

<a id="type-a6efd3a487bb45"></a> **`CollectiveMma`**。

<a id="type-a6efd3a487bb45-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L117)

<a id="type-a6efd3a487bb45-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L118)

<a id="type-a6efd3a487bb45-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L120)

<a id="type-a6efd3a487bb45-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L121)

<a id="type-a6efd3a487bb45-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L124)

<a id="type-a6efd3a487bb45-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L128)

<a id="type-a6efd3a487bb45-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L133)

<a id="type-a6efd3a487bb45-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L134)

<a id="type-a6efd3a487bb45-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L135)

<a id="type-a6efd3a487bb45-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L136)

<a id="type-a6efd3a487bb45-ce392e"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L142)

<a id="type-a6efd3a487bb45-242eda"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L143)

<a id="type-a6efd3a487bb45-cf2921"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L144)

<a id="type-a6efd3a487bb45-60a344"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L145)

<a id="type-a6efd3a487bb45-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L163)

<a id="type-a6efd3a487bb45-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L196)

<a id="type-a6efd3a487bb45-4e3ed8"></a> 共享内存映射 `SmemLayoutSFB_` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L201)

<a id="type-a6efd3a487bb45-9045ac"></a> tile 几何 `TileShapeSFB` 在此特化采用 `conditional_t<size<1>(TileShape{}) < 128, decltype(make_shape( shape<0>(TileShape{}), Int<128>{}, shape<2>(TileShape{}))), TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L206)

<a id="type-a6efd3a487bb45-247902"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `conditional_t<size<1>(TileShape{}) < 128, decltype(logical_divide(SmemLayoutSFB_{}, select<1,2>(TileShape{}))), SmemLayoutSFB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L213)

<a id="type-a6efd3a487bb45-7d437b"></a> 元素或操作数表示 `TmaInternalElementSF` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L250)

<a id="type-3bed5e6b65cdae"></a> **`CollectiveMma`**。

<a id="type-3bed5e6b65cdae-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L111)

<a id="type-3bed5e6b65cdae-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L115)

<a id="type-3bed5e6b65cdae-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L119)

<a id="type-3bed5e6b65cdae-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L120)

<a id="type-3bed5e6b65cdae-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L121)

<a id="type-3bed5e6b65cdae-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L122)

<a id="type-3bed5e6b65cdae-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L125)

<a id="type-3bed5e6b65cdae-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L126)

<a id="type-3bed5e6b65cdae-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L129)

<a id="type-3bed5e6b65cdae-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L133)

<a id="type-3bed5e6b65cdae-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L138)

<a id="type-3bed5e6b65cdae-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L139)

<a id="type-3bed5e6b65cdae-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L140)

<a id="type-3bed5e6b65cdae-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L141)

<a id="type-3bed5e6b65cdae-ce392e"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L147)

<a id="type-3bed5e6b65cdae-242eda"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L148)

<a id="type-3bed5e6b65cdae-cf2921"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L149)

<a id="type-3bed5e6b65cdae-60a344"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L150)

<a id="type-3bed5e6b65cdae-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L168)

<a id="type-3bed5e6b65cdae-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L201)

<a id="type-3bed5e6b65cdae-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L206)

<a id="type-cc28f8669709bb"></a> **`CollectiveMma`**。

<a id="type-cc28f8669709bb-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L97)

<a id="type-cc28f8669709bb-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L101)

<a id="type-cc28f8669709bb-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L102)

<a id="type-cc28f8669709bb-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L105)

<a id="type-cc28f8669709bb-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L109)

<a id="type-cc28f8669709bb-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L110)

<a id="type-cc28f8669709bb-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L111)

<a id="type-cc28f8669709bb-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L112)

<a id="type-cc28f8669709bb-5c6bfb"></a> 全局搬运的 tile 映射 `GmemTiledCopyE` 在此特化采用 `GmemTiledCopyA_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L124)

<a id="type-cc28f8669709bb-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L125)

<a id="type-cc28f8669709bb-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L126)

<a id="type-cc28f8669709bb-0462ec"></a> tile 几何 `TileShapeB` 在此特化采用 `decltype(make_shape(size<0>(TileShape{}), size<1>(TileShape{}), ceil_div(size<2>(TileShape{}), Int<AsymmetricKRatio>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L142)

<a id="type-cc28f8669709bb-995bae"></a> 主循环路径 `MainloopPipelineMK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L147)

<a id="type-cc28f8669709bb-545ee4"></a> 主循环路径 `MainloopPipelineNK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L148)

<a id="type-cc28f8669709bb-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L226)

<a id="type-cc28f8669709bb-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_sparse_mma_tma.hpp#L227)

<a id="type-3b8ccffa2a1d32"></a> **`CollectiveMma`**。

<a id="type-3b8ccffa2a1d32-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L98)

<a id="type-3b8ccffa2a1d32-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L101)

<a id="type-3b8ccffa2a1d32-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L103)

<a id="type-3b8ccffa2a1d32-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L121)

<a id="type-3b8ccffa2a1d32-d52b9a"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L174)

<a id="type-3b8ccffa2a1d32-775ef1"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L175)

<a id="type-3b8ccffa2a1d32-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L178)

<a id="type-3b8ccffa2a1d32-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L179)

<a id="type-e9f2d398298efa"></a> **`CollectiveMma`**。

<a id="type-e9f2d398298efa-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L117)

<a id="type-e9f2d398298efa-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L118)

<a id="type-e9f2d398298efa-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L120)

<a id="type-e9f2d398298efa-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L121)

<a id="type-e9f2d398298efa-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L124)

<a id="type-e9f2d398298efa-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L128)

<a id="type-e9f2d398298efa-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L133)

<a id="type-e9f2d398298efa-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L134)

<a id="type-e9f2d398298efa-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L135)

<a id="type-e9f2d398298efa-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L136)

<a id="type-e9f2d398298efa-ce392e"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L142)

<a id="type-e9f2d398298efa-242eda"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L143)

<a id="type-e9f2d398298efa-cf2921"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L144)

<a id="type-e9f2d398298efa-60a344"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L145)

<a id="type-e9f2d398298efa-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L163)

<a id="type-e9f2d398298efa-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L196)

<a id="type-e9f2d398298efa-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L201)

<a id="type-e9f2d398298efa-7d437b"></a> 元素或操作数表示 `TmaInternalElementSF` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L239)

<a id="type-e7b84f530e4508"></a> **`CollectiveMma`**。

<a id="type-e7b84f530e4508-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L101)

<a id="type-e7b84f530e4508-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma.hpp#L118)

<a id="type-e5780081f957c9"></a> **`CollectiveMma`**。

<a id="type-e5780081f957c9-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L117)

<a id="type-e5780081f957c9-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L118)

<a id="type-e5780081f957c9-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L120)

<a id="type-e5780081f957c9-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L121)

<a id="type-e5780081f957c9-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L124)

<a id="type-e5780081f957c9-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L128)

<a id="type-e5780081f957c9-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L133)

<a id="type-e5780081f957c9-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L134)

<a id="type-e5780081f957c9-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L135)

<a id="type-e5780081f957c9-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L136)

<a id="type-e5780081f957c9-ce392e"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L142)

<a id="type-e5780081f957c9-242eda"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L143)

<a id="type-e5780081f957c9-cf2921"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L144)

<a id="type-e5780081f957c9-60a344"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L145)

<a id="type-e5780081f957c9-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L163)

<a id="type-e5780081f957c9-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L196)

<a id="type-e5780081f957c9-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L201)

<a id="type-e5780081f957c9-7d437b"></a> 元素或操作数表示 `TmaInternalElementSF` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L239)

<a id="type-50f8911b1dd82e"></a> **`CollectiveMma`**。

<a id="type-50f8911b1dd82e-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L98)

<a id="type-50f8911b1dd82e-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L99)

<a id="type-50f8911b1dd82e-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L100)

<a id="type-50f8911b1dd82e-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L104)

<a id="type-50f8911b1dd82e-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L105)

<a id="type-50f8911b1dd82e-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L106)

<a id="type-50f8911b1dd82e-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L109)

<a id="type-50f8911b1dd82e-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L127)

<a id="type-50f8911b1dd82e-d52b9a"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L180)

<a id="type-50f8911b1dd82e-775ef1"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L181)

<a id="type-50f8911b1dd82e-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L184)

<a id="type-50f8911b1dd82e-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L185)

<a id="type-a5cfaf5f7f4bb0"></a> **`CollectiveMma`**。

<a id="type-a5cfaf5f7f4bb0-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L98)

<a id="type-a5cfaf5f7f4bb0-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L99)

<a id="type-a5cfaf5f7f4bb0-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L100)

<a id="type-a5cfaf5f7f4bb0-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L104)

<a id="type-a5cfaf5f7f4bb0-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L105)

<a id="type-a5cfaf5f7f4bb0-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L106)

<a id="type-a5cfaf5f7f4bb0-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L109)

<a id="type-a5cfaf5f7f4bb0-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L127)

<a id="type-a5cfaf5f7f4bb0-d52b9a"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L180)

<a id="type-a5cfaf5f7f4bb0-775ef1"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L181)

<a id="type-a5cfaf5f7f4bb0-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L184)

<a id="type-a5cfaf5f7f4bb0-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_mma_array_tma_blockwise_scaling.hpp#L185)

<a id="type-4e07b571ddbba6"></a> **`CollectiveMma`**。

<a id="type-4e07b571ddbba6-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L98)

<a id="type-4e07b571ddbba6-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L101)

<a id="type-4e07b571ddbba6-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L103)

<a id="type-4e07b571ddbba6-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L121)

<a id="type-4e07b571ddbba6-d52b9a"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L174)

<a id="type-4e07b571ddbba6-775ef1"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L175)

<a id="type-4e07b571ddbba6-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L178)

<a id="type-4e07b571ddbba6-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L179)

<a id="type-ed6f0eb189d5ad"></a> **`CollectiveMma`**。

<a id="type-ed6f0eb189d5ad-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L111)

<a id="type-ed6f0eb189d5ad-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L115)

<a id="type-ed6f0eb189d5ad-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L119)

<a id="type-ed6f0eb189d5ad-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L120)

<a id="type-ed6f0eb189d5ad-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L121)

<a id="type-ed6f0eb189d5ad-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L122)

<a id="type-ed6f0eb189d5ad-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L125)

<a id="type-ed6f0eb189d5ad-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L126)

<a id="type-ed6f0eb189d5ad-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L129)

<a id="type-ed6f0eb189d5ad-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L133)

<a id="type-ed6f0eb189d5ad-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L138)

<a id="type-ed6f0eb189d5ad-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L139)

<a id="type-ed6f0eb189d5ad-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L140)

<a id="type-ed6f0eb189d5ad-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L141)

<a id="type-ed6f0eb189d5ad-ce392e"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L147)

<a id="type-ed6f0eb189d5ad-242eda"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L148)

<a id="type-ed6f0eb189d5ad-cf2921"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L149)

<a id="type-ed6f0eb189d5ad-60a344"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L150)

<a id="type-ed6f0eb189d5ad-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L168)

<a id="type-ed6f0eb189d5ad-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L201)

<a id="type-ed6f0eb189d5ad-4e3ed8"></a> 共享内存映射 `SmemLayoutSFB_` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L206)

<a id="type-ed6f0eb189d5ad-9045ac"></a> tile 几何 `TileShapeSFB` 在此特化采用 `conditional_t<size<1>(TileShape{}) < 128, decltype(make_shape( shape<0>(TileShape{}), Int<128>{}, shape<2>(TileShape{}))), TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L211)

<a id="type-ed6f0eb189d5ad-247902"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `conditional_t<size<1>(TileShape{}) < 128, decltype(logical_divide(SmemLayoutSFB_{}, select<1,2>(TileShape{}))), SmemLayoutSFB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_mma_array_tma.hpp#L218)

<a id="type-91b791b6868c7d"></a> **`CollectiveMma`**。

<a id="type-91b791b6868c7d-5eaf6d"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L98)

<a id="type-91b791b6868c7d-3ab104"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB_{}))>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L101)

<a id="type-91b791b6868c7d-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L103)

<a id="type-91b791b6868c7d-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L121)

<a id="type-91b791b6868c7d-d52b9a"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomA` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L174)

<a id="type-91b791b6868c7d-775ef1"></a> 拷贝操作或分片 `SmemBlockScalingCopyAtomB` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<ElementSF>, ElementSF>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L175)

<a id="type-91b791b6868c7d-36ebce"></a> `SmemLayoutScaleA` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleMsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L178)

<a id="type-91b791b6868c7d-c97e0f"></a> `SmemLayoutScaleB` 的坐标映射在该实例绑定为 `Layout<Shape<Int<ScaleNsPerTile>, Int<DispatchPolicy::Stages>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm120_mma_tma_blockwise_scaling.hpp#L179)

<a id="type-50b5a85cd2a536"></a> **`CollectiveMma`**。

<a id="type-50b5a85cd2a536-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L107)

<a id="type-50b5a85cd2a536-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L111)

<a id="type-50b5a85cd2a536-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L112)

<a id="type-50b5a85cd2a536-d12b78"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L114)

<a id="type-50b5a85cd2a536-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L118)

<a id="type-50b5a85cd2a536-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L119)

<a id="type-50b5a85cd2a536-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L120)

<a id="type-50b5a85cd2a536-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L122)

<a id="type-50b5a85cd2a536-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L123)

<a id="type-50b5a85cd2a536-f1c647"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<2>(LayoutPairsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L130)

<a id="type-50b5a85cd2a536-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L131)

<a id="type-50b5a85cd2a536-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L133)

<a id="type-50b5a85cd2a536-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L134)

<a id="type-50b5a85cd2a536-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L136)

<a id="type-50b5a85cd2a536-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L137)

<a id="type-50b5a85cd2a536-0e0c8b"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L141)

<a id="type-50b5a85cd2a536-d0e678"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L142)

<a id="type-50b5a85cd2a536-3a2d14"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L143)

<a id="type-50b5a85cd2a536-ad019a"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L144)

<a id="type-50b5a85cd2a536-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L147)

<a id="type-50b5a85cd2a536-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L148)

<a id="type-50b5a85cd2a536-51cc61"></a> 全局搬运的 tile 映射 `GmemTiledCopyE` 在此特化采用 `GmemTiledCopyA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L152)

<a id="type-50b5a85cd2a536-6e61f4"></a> tile 几何 `TileShapeSF` 在此特化采用 `decltype(make_shape(ceil_div(size<0>(CtaShape_MNK{}), Blk_MN{}) * Blk_MN{}, ceil_div(size<1>(CtaShape_MNK{}), Blk_MN{}) * Blk_MN{}, shape<2>(CtaShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L165)

<a id="type-50b5a85cd2a536-0462ec"></a> tile 几何 `TileShapeB` 在此特化采用 `decltype(make_shape(size<0>(TileShape{}), size<1>(TileShape{}), ceil_div(size<2>(TileShape{}), Int<AsymmetricKRatio>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L168)

<a id="type-50b5a85cd2a536-995bae"></a> 主循环路径 `MainloopPipelineMK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L178)

<a id="type-50b5a85cd2a536-545ee4"></a> 主循环路径 `MainloopPipelineNK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L179)

<a id="type-50b5a85cd2a536-baa364"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::StagesA>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L210)

<a id="type-50b5a85cd2a536-98042a"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::StagesA>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L214)

<a id="type-50b5a85cd2a536-2e1560"></a> 元素或操作数表示 `TmaSourceElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementA, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L247)

<a id="type-50b5a85cd2a536-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L267)

<a id="type-50b5a85cd2a536-e0de31"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<TensorEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L268)

<a id="type-1d46f95490374c"></a> **`CollectiveMma`**。

<a id="type-1d46f95490374c-4ee212"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L117)

<a id="type-1d46f95490374c-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L118)

<a id="type-1d46f95490374c-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L120)

<a id="type-1d46f95490374c-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L121)

<a id="type-1d46f95490374c-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L124)

<a id="type-1d46f95490374c-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L128)

<a id="type-1d46f95490374c-782df1"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L133)

<a id="type-1d46f95490374c-71c8ae"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L134)

<a id="type-1d46f95490374c-46e975"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L135)

<a id="type-1d46f95490374c-458b05"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L136)

<a id="type-1d46f95490374c-ce392e"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L142)

<a id="type-1d46f95490374c-242eda"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L143)

<a id="type-1d46f95490374c-cf2921"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L144)

<a id="type-1d46f95490374c-60a344"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L145)

<a id="type-1d46f95490374c-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L163)

<a id="type-1d46f95490374c-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L196)

<a id="type-1d46f95490374c-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L201)

<a id="type-1d46f95490374c-7d437b"></a> 元素或操作数表示 `TmaInternalElementSF` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm120_blockscaled_mma_tma.hpp#L239)

<a id="type-5fdac8a6edd8f7"></a> **`CollectiveMma`**。

<a id="type-5fdac8a6edd8f7-8d2de3"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMma::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L107)

<a id="type-5fdac8a6edd8f7-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L111)

<a id="type-5fdac8a6edd8f7-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L112)

<a id="type-5fdac8a6edd8f7-d12b78"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L114)

<a id="type-5fdac8a6edd8f7-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L118)

<a id="type-5fdac8a6edd8f7-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L119)

<a id="type-5fdac8a6edd8f7-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L120)

<a id="type-5fdac8a6edd8f7-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L122)

<a id="type-5fdac8a6edd8f7-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L123)

<a id="type-5fdac8a6edd8f7-f1c647"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `remove_cvref_t<decltype(get<2>(LayoutPairsA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L130)

<a id="type-5fdac8a6edd8f7-42980e"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(StridePairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L131)

<a id="type-5fdac8a6edd8f7-653ab1"></a> 缩放表示 `Sm1xxBlkScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<SFVecSize>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L133)

<a id="type-5fdac8a6edd8f7-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L134)

<a id="type-5fdac8a6edd8f7-9fde80"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L136)

<a id="type-5fdac8a6edd8f7-cfd1cc"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L137)

<a id="type-5fdac8a6edd8f7-0e0c8b"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L141)

<a id="type-5fdac8a6edd8f7-d0e678"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `remove_cvref_t<decltype(get<0>(SmemLayoutAtomsB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L142)

<a id="type-5fdac8a6edd8f7-3a2d14"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L143)

<a id="type-5fdac8a6edd8f7-ad019a"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(SmemLayoutAtomsB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L144)

<a id="type-5fdac8a6edd8f7-2be18d"></a> 全局搬运的 tile 映射 `GmemTiledCopySFA` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairA_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L147)

<a id="type-5fdac8a6edd8f7-a4637a"></a> 全局搬运的 tile 映射 `GmemTiledCopySFB` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemTiledCopyPairB_{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L148)

<a id="type-5fdac8a6edd8f7-51cc61"></a> 全局搬运的 tile 映射 `GmemTiledCopyE` 在此特化采用 `GmemTiledCopyA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L152)

<a id="type-5fdac8a6edd8f7-6e61f4"></a> tile 几何 `TileShapeSF` 在此特化采用 `decltype(make_shape(ceil_div(size<0>(CtaShape_MNK{}), Blk_MN{}) * Blk_MN{}, ceil_div(size<1>(CtaShape_MNK{}), Blk_MN{}) * Blk_MN{}, shape<2>(CtaShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L165)

<a id="type-5fdac8a6edd8f7-0462ec"></a> tile 几何 `TileShapeB` 在此特化采用 `decltype(make_shape(size<0>(TileShape{}), size<1>(TileShape{}), ceil_div(size<2>(TileShape{}), Int<AsymmetricKRatio>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L168)

<a id="type-5fdac8a6edd8f7-995bae"></a> 主循环路径 `MainloopPipelineMK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L178)

<a id="type-5fdac8a6edd8f7-545ee4"></a> 主循环路径 `MainloopPipelineNK` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::StagesB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L179)

<a id="type-5fdac8a6edd8f7-baa364"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::StagesA>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L210)

<a id="type-5fdac8a6edd8f7-98042a"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::StagesA>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L214)

<a id="type-5fdac8a6edd8f7-2e1560"></a> 元素或操作数表示 `TmaSourceElementA` 在此特化采用 `conditional_t<IsF8F6F4, ElementA, uint8_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L247)

<a id="type-5fdac8a6edd8f7-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L267)

<a id="type-5fdac8a6edd8f7-e0de31"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<TensorEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm120_blockscaled_sparse_mma_tma.hpp#L268)

[返回SM120 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-cbf3e554d)
