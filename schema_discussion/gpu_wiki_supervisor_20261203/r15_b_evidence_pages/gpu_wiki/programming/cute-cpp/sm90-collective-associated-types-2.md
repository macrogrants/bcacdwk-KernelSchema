# SM90 collective · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e70f31ae6758b7"></a> **`::thrfrg_E`**。

<a id="type-e70f31ae6758b7-1bde4c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `TiledMMA<MMA_Atom, AtomLayoutMNK, PermutationMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L698)

<a id="type-e70f31ae6758b7-35e7ec"></a> 坐标到存储偏移的映射 `AtomLayoutE_TV` 随 `TiledMma::Atom::Traits` 的关联类型 `ELayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L713)

<a id="type-3cf8c249906268"></a> **`::transform_A_kblock`**。条件 `条件分支 (kNumKIterationsPerWarpBLoad != 1)，条件分支 (k_block % kNumKIterationsPerWarpBLoad == 0)`。

<a id="type-3cf8c249906268-a6a4f9"></a> `reshape_layout` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_2, _2, _2, _2>, _1, _2>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1350)

<a id="type-3cf8c249906268-47241e"></a> `scale_reshape` 的坐标映射在该实例绑定为 `Layout<Shape<Shape<_2, _2, _2, _2>, _1, _1>, Stride<Stride<_0, _0, _0, _4>, _0, _0>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/sm90_mma_interleaved_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1354)

<a id="type-013a2db741172b"></a> **`CollectiveAllReduceMulticastWarpSpecialized`**。

<a id="type-013a2db741172b-ec66f5"></a> tile 的表示 `ReduceTile` 在此特化采用 `decltype(get_reduce_tile())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L64)

<a id="type-2e548dc5acab3b"></a> **`CollectiveAllReduceMulticastWarpSpecialized::make_AR_tiled_copy`**。条件 `条件分支 (is_m_major)`。

<a id="type-2e548dc5acab3b-e40dcd"></a> `ThreadLayout` 的坐标映射在该实例绑定为 `Layout<Shape<Int<DimM>, Int<DimN>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L138)

<a id="type-2e548dc5acab3b-7cc02a"></a> `ValueLayout` 的坐标映射在该实例绑定为 `Layout<Shape<Int<VecWidth>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L140)

<a id="type-5af49ea30a5fc8"></a> **`CollectiveAllReduceMulticastWarpSpecialized::make_AR_tiled_copy`**。条件 `条件分支 (is_m_major)，前项的 else 分支`。

<a id="type-5af49ea30a5fc8-75877f"></a> `ThreadLayout` 的坐标映射在该实例绑定为 `Layout<Shape<Int<DimM>, Int<DimN>>, Stride<Int<DimN>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L150)

<a id="type-5af49ea30a5fc8-7c98fb"></a> `ValueLayout` 的坐标映射在该实例绑定为 `Layout<Shape<_1, Int<VecWidth>>, Stride<Int<VecWidth>, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/communication/collective/sm90_allreduce_nvls_warpspecialized.hpp#L151)

<a id="type-b1b6307bb18458"></a> **`CollectiveBuilder`**。

<a id="type-b1b6307bb18458-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L246)

<a id="type-b1b6307bb18458-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L247)

<a id="type-b1b6307bb18458-484f38"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L255)

<a id="type-b1b6307bb18458-367863"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L258)

<a id="type-b1b6307bb18458-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L261)

<a id="type-b1b6307bb18458-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L262)

<a id="type-b1b6307bb18458-7b2e8c"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementAMma, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L264)

<a id="type-b1b6307bb18458-815035"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementBMma, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L266)

<a id="type-b1b6307bb18458-1777f1"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L355)

<a id="type-b1b6307bb18458-df1b29"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L356)

<a id="type-b1b6307bb18458-c5c5a1"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `decltype(get_stride(GmemLayoutATag_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L393)

<a id="type-b1b6307bb18458-f4c381"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `decltype(get_stride(GmemLayoutBTag_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L394)

<a id="type-b1b6307bb18458-b5664f"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsMixedInput && IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L396)

<a id="type-b1b6307bb18458-001d6f"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<IsMixedInput && !IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L397)

<a id="type-b1b6307bb18458-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L400)

<a id="type-b1b6307bb18458-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L401)

<a id="type-b1b6307bb18458-56cce4"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `conditional_t<SwapAB, ElementBMma, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L426)

<a id="type-b1b6307bb18458-4777d2"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `conditional_t<SwapAB, ElementAMma, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L427)

<a id="type-b1b6307bb18458-a788cf"></a> 元素或操作数表示 `RealElementAMma` 在此特化采用 `conditional_t<IsMixedInput, RealElementB, RealElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L428)

<a id="type-b1b6307bb18458-9dc524"></a> 元素或操作数表示 `RealElementBMma` 在此特化采用 `RealElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L430)

<a id="type-b1b6307bb18458-403219"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L572)

<a id="type-b1b6307bb18458-18eba0"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L578)

<a id="type-b1b6307bb18458-ddc13a"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L580)

<a id="type-b1b6307bb18458-4fbc81"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L665)

<a id="type-b1b6307bb18458-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L817)

<a id="type-b1b6307bb18458-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L823)

<a id="type-b1b6307bb18458-f7f60b"></a> 元素或操作数表示 `ExtractedElementA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1006)

<a id="type-b1b6307bb18458-2172fc"></a> 元素或操作数表示 `ExtractedElementB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1007)

<a id="type-b1b6307bb18458-988f32"></a> 任务分发或静态调度 `KernelCpAsyncWarpSpecializedSchedule` 在此特化采用 `KernelCpAsyncWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1028)

<a id="type-b1b6307bb18458-241757"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<IsTmaCompatible, KernelTmaWarpSpecializedSchedule, KernelCpAsyncWarpSpecializedSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1029)

<a id="type-b1b6307bb18458-6db65b"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1086)

<a id="type-b1b6307bb18458-fb9442"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1087)

<a id="type-b1b6307bb18458-36ed29"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1088)

<a id="type-b1b6307bb18458-692bf3"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1089)

<a id="type-b1b6307bb18458-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1120)

<a id="type-15d958ca924208"></a> **`CollectiveBuilder`**。

<a id="type-15d958ca924208-0644c9"></a> 元素或操作数表示 `MmaElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L205)

<a id="type-15d958ca924208-1a385e"></a> 元素或操作数表示 `MmaElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L206)

<a id="type-15d958ca924208-f2c4e6"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t< is_same_v<KernelScheduleType, KernelTmaWarpSpecializedCooperative> &#124;&#124; IsArrayOfPointersGemm, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L211)

<a id="type-15d958ca924208-daef8e"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< MmaElementA, MmaElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L215)

<a id="type-15d958ca924208-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L218)

<a id="type-15d958ca924208-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L219)

<a id="type-15d958ca924208-62d111"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, MmaElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L221)

<a id="type-15d958ca924208-7024fc"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, MmaElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L223)

<a id="type-15d958ca924208-b9fafc"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<is_same_v<KernelScheduleType, KernelTmaWarpSpecializedCooperative>, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L310)

<a id="type-15d958ca924208-d22a19"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementPairA_>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L389)

<a id="type-15d958ca924208-768a0a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementPairB_>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L390)

<a id="type-15d958ca924208-5f7158"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementPairA_>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L407)

<a id="type-15d958ca924208-f22aa4"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<!IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementPairB_>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L408)

<a id="type-15d958ca924208-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L411)

<a id="type-15d958ca924208-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L412)

<a id="type-15d958ca924208-f8764b"></a> 元素或操作数表示 `ElementMma` 在此特化采用 `conditional_t<IsATransformed, ElementB, ElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L433)

<a id="type-15d958ca924208-2a1dd3"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<is_same_v<KernelScheduleType, KernelTmaWarpSpecializedCooperativeMixedInput>, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L434)

<a id="type-15d958ca924208-c5fbc9"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::rs_smem_selector<GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{})), IsWarpSpecializedTransposeB>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L443)

<a id="type-15d958ca924208-6ce528"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::rs_smem_selector<GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{})), IsWarpSpecializedTransposeB>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L445)

<a id="type-15d958ca924208-8cb146"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `conditional_t<SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L448)

<a id="type-15d958ca924208-ed59cd"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `conditional_t<SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L449)

<a id="type-15d958ca924208-403219"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L539)

<a id="type-15d958ca924208-18eba0"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L545)

<a id="type-15d958ca924208-ddc13a"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L547)

<a id="type-15d958ca924208-9c1633"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< MmaElementA, MmaElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>()))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L626)

<a id="type-15d958ca924208-f7f60b"></a> 元素或操作数表示 `ExtractedElementA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, ElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L957)

<a id="type-15d958ca924208-2172fc"></a> 元素或操作数表示 `ExtractedElementB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, ElementB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L958)

<a id="type-15d958ca924208-988f32"></a> 任务分发或静态调度 `KernelCpAsyncWarpSpecializedSchedule` 在此特化采用 `KernelCpAsyncWarpSpecialized`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L984)

<a id="type-15d958ca924208-241757"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<IsTmaCompatible, KernelTmaWarpSpecializedSchedule, KernelCpAsyncWarpSpecializedSchedule>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L985)

<a id="type-8316c3b7e223f7"></a> **`CollectiveBuilder`**。

<a id="type-8316c3b7e223f7-6ec0e1"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L129)

<a id="type-8316c3b7e223f7-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L130)

<a id="type-8316c3b7e223f7-70f155"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t< is_same_v<KernelScheduleType, KernelTmaWarpSpecializedCooperative>, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L135)

<a id="type-8316c3b7e223f7-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L142)

<a id="type-8316c3b7e223f7-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L143)

<a id="type-8316c3b7e223f7-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L144)

<a id="type-8316c3b7e223f7-ec6792"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(SparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L149)

<a id="type-8316c3b7e223f7-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L150)

<a id="type-8316c3b7e223f7-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L152)

<a id="type-8316c3b7e223f7-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L153)

<a id="type-8316c3b7e223f7-815035"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementBMma, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L157)

<a id="type-8316c3b7e223f7-8294c2"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t< is_same_v<KernelScheduleType, KernelTmaWarpSpecializedCooperativeFP8FastAccum>, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L235)

<a id="type-8316c3b7e223f7-d4940e"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector_sparse< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L239)

<a id="type-8316c3b7e223f7-498302"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector_sparse< GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{})), ElementAMmaSparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L255)

<a id="type-8316c3b7e223f7-ddc13a"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L257)

<a id="type-1daceeb23772ea"></a> **`CollectiveBuilder`**。

<a id="type-1daceeb23772ea-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L239)

<a id="type-1daceeb23772ea-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L240)

<a id="type-1daceeb23772ea-484f38"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L248)

<a id="type-1daceeb23772ea-367863"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L251)

<a id="type-1daceeb23772ea-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L254)

<a id="type-1daceeb23772ea-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L255)

<a id="type-1daceeb23772ea-7b2e8c"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementAMma, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L257)

<a id="type-1daceeb23772ea-815035"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementBMma, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L259)

<a id="type-1daceeb23772ea-1777f1"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L348)

<a id="type-1daceeb23772ea-df1b29"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L349)

<a id="type-1daceeb23772ea-c5c5a1"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `decltype(get_stride(GmemLayoutATag_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L386)

<a id="type-1daceeb23772ea-f4c381"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `decltype(get_stride(GmemLayoutBTag_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L387)

<a id="type-1daceeb23772ea-b5664f"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsMixedInput && IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L389)

<a id="type-1daceeb23772ea-001d6f"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<IsMixedInput && !IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L390)

<a id="type-1daceeb23772ea-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L393)

<a id="type-1daceeb23772ea-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L394)

<a id="type-1daceeb23772ea-56cce4"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `conditional_t<SwapAB, ElementBMma, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L419)

<a id="type-1daceeb23772ea-4777d2"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `conditional_t<SwapAB, ElementAMma, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L420)

<a id="type-1daceeb23772ea-a788cf"></a> 元素或操作数表示 `RealElementAMma` 在此特化采用 `conditional_t<IsMixedInput, RealElementB, RealElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L421)

<a id="type-1daceeb23772ea-9dc524"></a> 元素或操作数表示 `RealElementBMma` 在此特化采用 `RealElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L423)

<a id="type-1daceeb23772ea-403219"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L565)

<a id="type-1daceeb23772ea-18eba0"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L571)

<a id="type-1daceeb23772ea-ddc13a"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L573)

<a id="type-1daceeb23772ea-4fbc81"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L658)

<a id="type-1daceeb23772ea-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L810)

<a id="type-1daceeb23772ea-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L816)

<a id="type-1daceeb23772ea-f7f60b"></a> 元素或操作数表示 `ExtractedElementA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L999)

<a id="type-1daceeb23772ea-2172fc"></a> 元素或操作数表示 `ExtractedElementB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1000)

<a id="type-1daceeb23772ea-988f32"></a> 任务分发或静态调度 `KernelCpAsyncWarpSpecializedSchedule` 在此特化采用 `KernelCpAsyncWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1021)

<a id="type-1daceeb23772ea-241757"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<IsTmaCompatible, KernelTmaWarpSpecializedSchedule, KernelCpAsyncWarpSpecializedSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1022)

<a id="type-1daceeb23772ea-6db65b"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1079)

<a id="type-1daceeb23772ea-fb9442"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1080)

<a id="type-1daceeb23772ea-36ed29"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1081)

<a id="type-1daceeb23772ea-692bf3"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1082)

<a id="type-1daceeb23772ea-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1113)

<a id="type-d9d1373b77211d"></a> **`CollectiveBuilder`**。

<a id="type-d9d1373b77211d-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L123)

<a id="type-d9d1373b77211d-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L124)

<a id="type-d9d1373b77211d-7f9085"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<is_same_v<KernelScheduleType, KernelImplicitTmaWarpSpecializedSm90Cooperative>, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L134)

<a id="type-d9d1373b77211d-367863"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L137)

<a id="type-d9d1373b77211d-4c8779"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<PipelineStages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L156)

<a id="type-d9d1373b77211d-9501d0"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<PipelineStages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L160)

<a id="type-d9d1373b77211d-9a5e29"></a> 任务分发或静态调度 `KernelWarpSpecializedSchedule` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelImplicitTmaWarpSpecializedSm90PingPong, KernelImplicitTmaWarpSpecializedSm90Cooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L227)

<a id="type-d9d1373b77211d-33a1a3"></a> 任务分发或静态调度 `KernelWarpSpecializedSchedule` 在此特化采用 `KernelImplicitTmaWarpSpecializedSm90`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L230)

<a id="type-fbcfb1f4c0b390"></a> **`CollectiveBuilder`**。

<a id="type-fbcfb1f4c0b390-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L123)

<a id="type-fbcfb1f4c0b390-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L124)

<a id="type-fbcfb1f4c0b390-7f9085"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<is_same_v<KernelScheduleType, KernelImplicitTmaWarpSpecializedSm90Cooperative>, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L134)

<a id="type-fbcfb1f4c0b390-367863"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L137)

<a id="type-fbcfb1f4c0b390-4c8779"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<PipelineStages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L156)

<a id="type-fbcfb1f4c0b390-9501d0"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<PipelineStages>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L160)

<a id="type-fbcfb1f4c0b390-9a5e29"></a> 任务分发或静态调度 `KernelWarpSpecializedSchedule` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelImplicitTmaWarpSpecializedSm90PingPong, KernelImplicitTmaWarpSpecializedSm90Cooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L227)

<a id="type-fbcfb1f4c0b390-33a1a3"></a> 任务分发或静态调度 `KernelWarpSpecializedSchedule` 在此特化采用 `KernelImplicitTmaWarpSpecializedSm90`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm90_gmma_builder.inl#L230)

<a id="type-950fea3fc57dac"></a> **`CollectiveBuilder`**。

<a id="type-950fea3fc57dac-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L246)

<a id="type-950fea3fc57dac-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L247)

<a id="type-950fea3fc57dac-484f38"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<IsCooperative, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L255)

<a id="type-950fea3fc57dac-367863"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L258)

<a id="type-950fea3fc57dac-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L261)

<a id="type-950fea3fc57dac-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L262)

<a id="type-950fea3fc57dac-7b2e8c"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementAMma, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L264)

<a id="type-950fea3fc57dac-815035"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementBMma, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L266)

<a id="type-950fea3fc57dac-1777f1"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L355)

<a id="type-950fea3fc57dac-df1b29"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L356)

<a id="type-950fea3fc57dac-c5c5a1"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `decltype(get_stride(GmemLayoutATag_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L393)

<a id="type-950fea3fc57dac-f4c381"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `decltype(get_stride(GmemLayoutBTag_{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L394)

<a id="type-950fea3fc57dac-b5664f"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsMixedInput && IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L396)

<a id="type-950fea3fc57dac-001d6f"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<IsMixedInput && !IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L397)

<a id="type-950fea3fc57dac-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L400)

<a id="type-950fea3fc57dac-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L401)

<a id="type-950fea3fc57dac-56cce4"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `conditional_t<SwapAB, ElementBMma, ElementAMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L426)

<a id="type-950fea3fc57dac-4777d2"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `conditional_t<SwapAB, ElementAMma, ElementBMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L427)

<a id="type-950fea3fc57dac-a788cf"></a> 元素或操作数表示 `RealElementAMma` 在此特化采用 `conditional_t<IsMixedInput, RealElementB, RealElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L428)

<a id="type-950fea3fc57dac-9dc524"></a> 元素或操作数表示 `RealElementBMma` 在此特化采用 `RealElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L430)

<a id="type-950fea3fc57dac-403219"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L572)

<a id="type-950fea3fc57dac-18eba0"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L578)

<a id="type-950fea3fc57dac-ddc13a"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L580)

<a id="type-950fea3fc57dac-4fbc81"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementAMma, ElementBMma, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L665)

<a id="type-950fea3fc57dac-e4644d"></a> 对齐要求 `AlignmentTypeA` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementA)) * AlignmentA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L817)

<a id="type-950fea3fc57dac-ff9081"></a> 对齐要求 `AlignmentTypeB` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(ElementB)) * AlignmentB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L823)

<a id="type-950fea3fc57dac-f7f60b"></a> 元素或操作数表示 `ExtractedElementA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1006)

<a id="type-950fea3fc57dac-2172fc"></a> 元素或操作数表示 `ExtractedElementB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<0, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1007)

<a id="type-950fea3fc57dac-988f32"></a> 任务分发或静态调度 `KernelCpAsyncWarpSpecializedSchedule` 在此特化采用 `KernelCpAsyncWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1028)

<a id="type-950fea3fc57dac-241757"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<IsTmaCompatible, KernelTmaWarpSpecializedSchedule, KernelCpAsyncWarpSpecializedSchedule>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1029)

<a id="type-950fea3fc57dac-6db65b"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1086)

<a id="type-950fea3fc57dac-fb9442"></a> 全局内存映射 `GmemLayoutSFATag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutPairA{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1087)

<a id="type-950fea3fc57dac-36ed29"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `remove_cvref_t<decltype(get<0>(GmemLayoutPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1088)

<a id="type-950fea3fc57dac-692bf3"></a> 全局内存映射 `GmemLayoutSFBTag` 在此特化采用 `remove_cvref_t<decltype(get<1>(GmemLayoutPairB{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1089)

<a id="type-950fea3fc57dac-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1120)

<a id="type-afcf3b88728eb1"></a> **`CollectiveBuilder`**。

<a id="type-afcf3b88728eb1-6ec0e1"></a> 元素或操作数表示 `ElementAMmaRaw` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L129)

<a id="type-afcf3b88728eb1-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L130)

<a id="type-afcf3b88728eb1-70f155"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t< is_same_v<KernelScheduleType, KernelTmaWarpSpecializedCooperative>, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L135)

<a id="type-afcf3b88728eb1-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L142)

<a id="type-afcf3b88728eb1-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L143)

<a id="type-afcf3b88728eb1-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L144)

<a id="type-afcf3b88728eb1-ec6792"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `decltype(SparseConfig::deduce_layoutE())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L149)

<a id="type-afcf3b88728eb1-5ac4f9"></a> 坐标到存储偏移的映射 `LayoutPairAE` 在此特化采用 `decltype(make_tuple(LayoutA{}, LayoutE{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L150)

<a id="type-afcf3b88728eb1-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L152)

<a id="type-afcf3b88728eb1-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L153)

<a id="type-afcf3b88728eb1-815035"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementBMma, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L157)

<a id="type-afcf3b88728eb1-8294c2"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t< is_same_v<KernelScheduleType, KernelTmaWarpSpecializedCooperativeFP8FastAccum>, Layout<Shape<_2,_1,_1>>, Layout<Shape<_1,_1,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L235)

<a id="type-afcf3b88728eb1-d4940e"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector_sparse< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L239)

<a id="type-afcf3b88728eb1-498302"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector_sparse< GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{})), ElementAMmaSparsity>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L255)

<a id="type-afcf3b88728eb1-ddc13a"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L257)

<a id="type-42d3711f99d044"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))`。

<a id="type-42d3711f99d044-1984de"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedSchedule` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelTmaWarpSpecializedPingpong, KernelTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1021)

<a id="type-1b0480bfb0ed1b"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))`。

<a id="type-1b0480bfb0ed1b-cfee1b"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedScheduleSameInput` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelTmaWarpSpecializedPingpong, KernelTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L972)

<a id="type-1b0480bfb0ed1b-067573"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedScheduleMixedInput` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelTmaWarpSpecializedPingpongMixedInput, KernelTmaWarpSpecializedCooperativeMixedInput>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L975)

<a id="type-1b0480bfb0ed1b-bd01d4"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedSchedule` 在此特化采用 `conditional_t<IsMixedWidthInput, KernelTmaWarpSpecializedScheduleMixedInput, KernelTmaWarpSpecializedScheduleSameInput>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L978)

<a id="type-71272879e85b76"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))`。

<a id="type-71272879e85b76-01cf60"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelTmaWarpSpecializedPingpong, KernelTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L362)

<a id="type-f1cba1067257e0"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))`。

<a id="type-f1cba1067257e0-1984de"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedSchedule` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelTmaWarpSpecializedPingpong, KernelTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1014)

<a id="type-febda0978879e9"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))`。

<a id="type-febda0978879e9-1984de"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedSchedule` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelTmaWarpSpecializedPingpong, KernelTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1021)

<a id="type-88a870c5e401cb"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))`。

<a id="type-88a870c5e401cb-01cf60"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<size<0>(TileShape_MNK{}) == Int<64>{}, KernelTmaWarpSpecializedPingpong, KernelTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L362)

<a id="type-f4bb7ccab7c18a"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))，前项的 else 分支`。

<a id="type-f4bb7ccab7c18a-630da4"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedSchedule` 在此特化采用 `KernelTmaWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1024)

<a id="type-9bb3ffe8a4a8f3"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))，前项的 else 分支`。

<a id="type-9bb3ffe8a4a8f3-371836"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedSchedule` 在此特化采用 `conditional_t<IsMixedWidthInput, KernelTmaWarpSpecializedMixedInput, KernelTmaWarpSpecialized>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L980)

<a id="type-b78e2338ffffe8"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))，前项的 else 分支`。

<a id="type-b78e2338ffffe8-50f858"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `KernelTmaWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L365)

<a id="type-9fa7ba2773e880"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))，前项的 else 分支`。

<a id="type-9fa7ba2773e880-630da4"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedSchedule` 在此特化采用 `KernelTmaWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1017)

<a id="type-3a5952d39f24a2"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))，前项的 else 分支`。

<a id="type-3a5952d39f24a2-630da4"></a> 任务分发或静态调度 `KernelTmaWarpSpecializedSchedule` 在此特化采用 `KernelTmaWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1024)

<a id="type-adabb230f82934"></a> **`CollectiveBuilder`**。条件 `编译分支 ((__CUDACC_VER_MAJOR__ > 12) &#124;&#124; ((__CUDACC_VER_MAJOR__ == 12) && (__CUDACC_VER_MINOR__ >= 1)))，前项的 else 分支`。

<a id="type-adabb230f82934-50f858"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `KernelTmaWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_sparse_gmma_builder.inl#L365)

<a id="type-bcb05a3121d7c4"></a> **`CollectiveBuilderGated`**。

<a id="type-bcb05a3121d7c4-0644c9"></a> 元素或操作数表示 `MmaElementA` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L99)

<a id="type-bcb05a3121d7c4-1a385e"></a> 元素或操作数表示 `MmaElementB` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L100)

<a id="type-bcb05a3121d7c4-371578"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( GMMA::ss_op_selector<MmaElementA, MmaElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L112)

<a id="type-bcb05a3121d7c4-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L117)

<a id="type-bcb05a3121d7c4-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L119)

<a id="type-bcb05a3121d7c4-32ace5"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector<GmmaMajorA, MmaElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L122)

<a id="type-bcb05a3121d7c4-4493b6"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector<GmmaMajorB, MmaElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L126)

<a id="type-bcb05a3121d7c4-4de3e0"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma( GMMA::ss_op_selector<ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L200)

<a id="type-bcb05a3121d7c4-6f2a52"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector<GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L210)

<a id="type-bcb05a3121d7c4-081de0"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector<GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_gated.inl#L214)

<a id="type-f899463e45e031"></a> **`CollectiveBuilderInterleaved`**。

<a id="type-f899463e45e031-d22a19"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementPairA_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L48)

<a id="type-f899463e45e031-768a0a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementPairB_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L49)

<a id="type-f899463e45e031-5f7158"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementPairA_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L68)

<a id="type-f899463e45e031-f22aa4"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<!IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementPairB_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L70)

<a id="type-f899463e45e031-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L74)

<a id="type-f899463e45e031-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L75)

<a id="type-f899463e45e031-f8764b"></a> 元素或操作数表示 `ElementMma` 在此特化采用 `conditional_t<IsATransformed, ElementB, ElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L100)

<a id="type-f899463e45e031-3c2227"></a> 坐标到存储偏移的映射 `AtomLayoutMNK` 在此特化采用 `conditional_t<is_same_v<KernelScheduleType, KernelTmaWarpSpecializedCooperative>, Layout<Shape<_2, _1, _1>>, Layout<Shape<_1, _1, _1>>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L101)

<a id="type-f899463e45e031-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L110)

<a id="type-f899463e45e031-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L112)

<a id="type-f899463e45e031-8cb146"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `conditional_t<SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L124)

<a id="type-f899463e45e031-ed59cd"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `conditional_t<SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_interleaved.inl#L125)

<a id="type-e4a8417e65b526"></a> **`CollectiveBuilderMixedInput`**。

<a id="type-e4a8417e65b526-1777f1"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementA_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L57)

<a id="type-e4a8417e65b526-df1b29"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementB_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L58)

<a id="type-e4a8417e65b526-c5c5a1"></a> 全局内存映射 `GmemLayoutATag` 在此特化采用 `decltype(get_stride(GmemLayoutATag_{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L98)

<a id="type-e4a8417e65b526-f4c381"></a> 全局内存映射 `GmemLayoutBTag` 在此特化采用 `decltype(get_stride(GmemLayoutBTag_{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L99)

<a id="type-e4a8417e65b526-b5664f"></a> 元素或操作数表示 `ElementPairA` 在此特化采用 `conditional_t<IsMixedInput && IsANarrow && NeitherIsTuple, tuple<ElementA>, ElementA_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L101)

<a id="type-e4a8417e65b526-001d6f"></a> 元素或操作数表示 `ElementPairB` 在此特化采用 `conditional_t<IsMixedInput && !IsANarrow && NeitherIsTuple, tuple<ElementB>, ElementB_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L103)

<a id="type-e4a8417e65b526-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L107)

<a id="type-e4a8417e65b526-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L108)

<a id="type-e4a8417e65b526-fe11a2"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `conditional_t<is_same_v<ElementA, float>, tfloat32_t, ElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L136)

<a id="type-e4a8417e65b526-df3ff2"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `conditional_t<is_same_v<ElementB, float>, tfloat32_t, ElementB>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L137)

<a id="type-e4a8417e65b526-56cce4"></a> 元素或操作数表示 `RealElementA` 在此特化采用 `conditional_t<SwapAB, ElementBMma, ElementAMma>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L140)

<a id="type-e4a8417e65b526-4777d2"></a> 元素或操作数表示 `RealElementB` 在此特化采用 `conditional_t<SwapAB, ElementAMma, ElementBMma>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L141)

<a id="type-e4a8417e65b526-a788cf"></a> 元素或操作数表示 `RealElementAMma` 在此特化采用 `conditional_t<IsMixedInput, RealElementB, RealElementA>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L142)

<a id="type-e4a8417e65b526-9dc524"></a> 元素或操作数表示 `RealElementBMma` 在此特化采用 `RealElementB`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L144)

<a id="type-e4a8417e65b526-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L160)

<a id="type-e4a8417e65b526-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L162)

<a id="type-bcceea2ca11058"></a> **`CollectiveConv`**。

<a id="type-bcceea2ca11058-09a15d"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `TileTraitsA_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L89)

<a id="type-bcceea2ca11058-d5616c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `TileTraitsB_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L90)

<a id="type-bcceea2ca11058-c9fb9a"></a> 共享内存映射 `SmemLayoutA` 随 `TileTraitsA_` 的关联类型 `SmemLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L91)

<a id="type-bcceea2ca11058-21c595"></a> 共享内存映射 `SmemLayoutB` 随 `TileTraitsB_` 的关联类型 `SmemLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L92)

<a id="type-bcceea2ca11058-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L101)

<a id="type-bcceea2ca11058-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L141)

<a id="type-bcceea2ca11058-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L142)

<a id="type-4f7132ab3b6d17"></a> **`CollectiveConv`**。

<a id="type-4f7132ab3b6d17-09a15d"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `TileTraitsA_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L90)

<a id="type-4f7132ab3b6d17-d5616c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `TileTraitsB_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L91)

<a id="type-4f7132ab3b6d17-c9fb9a"></a> 共享内存映射 `SmemLayoutA` 随 `TileTraitsA_` 的关联类型 `SmemLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L92)

<a id="type-4f7132ab3b6d17-21c595"></a> 共享内存映射 `SmemLayoutB` 随 `TileTraitsB_` 的关联类型 `SmemLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L93)

<a id="type-4f7132ab3b6d17-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L102)

<a id="type-4f7132ab3b6d17-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L142)

<a id="type-4f7132ab3b6d17-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L143)

<a id="type-9ce9fee66c2143"></a> **`CollectiveConv`**。

<a id="type-9ce9fee66c2143-09a15d"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 随 `TileTraitsA_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L89)

<a id="type-9ce9fee66c2143-d5616c"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 随 `TileTraitsB_` 的关联类型 `GmemTiledCopy` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L90)

<a id="type-9ce9fee66c2143-c9fb9a"></a> 共享内存映射 `SmemLayoutA` 随 `TileTraitsA_` 的关联类型 `SmemLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L91)

<a id="type-9ce9fee66c2143-21c595"></a> 共享内存映射 `SmemLayoutB` 随 `TileTraitsB_` 的关联类型 `SmemLayout` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L92)

<a id="type-9ce9fee66c2143-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L101)

<a id="type-9ce9fee66c2143-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L141)

<a id="type-9ce9fee66c2143-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L142)

<a id="type-195fd10b426423"></a> **`CollectiveLoadTma::step`**。条件 `条件分支 (lane_predicate == 1)`。

<a id="type-195fd10b426423-e9cd72"></a> 同步对象 `BarrierType` 随 `Pipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/collective/load_tma.hpp#L165)

<a id="type-9d00964c4b6398"></a> **`CollectiveMma`**。

<a id="type-9d00964c4b6398-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L99)

<a id="type-9d00964c4b6398-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L100)

<a id="type-9d00964c4b6398-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L103)

<a id="type-9d00964c4b6398-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L106)

<a id="type-9d00964c4b6398-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L108)

<a id="type-9d00964c4b6398-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L109)

<a id="type-9d00964c4b6398-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L120)

<a id="type-9d00964c4b6398-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L121)

<a id="type-9d00964c4b6398-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L139)

<a id="type-9d00964c4b6398-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L140)

<a id="type-9d00964c4b6398-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L148)

<a id="type-9d00964c4b6398-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L149)

<a id="type-9d00964c4b6398-649b27"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomE{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L170)

<a id="type-9d00964c4b6398-c8cf59"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L194)

<a id="type-9d00964c4b6398-df63f8"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<float, ElementB>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementBMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L198)

<a id="type-d4e82164916c0a"></a> **`CollectiveMma`**。

<a id="type-d4e82164916c0a-938173"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `tuple_element_t<1,StridePairA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L100)

<a id="type-d4e82164916c0a-6ee97d"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `tuple_element_t<1,StridePairB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L103)

<a id="type-d4e82164916c0a-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L106)

<a id="type-d4e82164916c0a-848231"></a> 全局搬运的 tile 映射 `GmemTiledCopyScaleTMA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L109)

<a id="type-d4e82164916c0a-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L118)

<a id="type-d4e82164916c0a-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L119)

<a id="type-d4e82164916c0a-9a7af3"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L165)

<a id="type-d4e82164916c0a-26b500"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L166)

<a id="type-d4e82164916c0a-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L187)

<a id="type-d4e82164916c0a-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L191)

<a id="type-110968cd7ccbde"></a> **`CollectiveMma`**。

<a id="type-110968cd7ccbde-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L110)

<a id="type-110968cd7ccbde-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L111)

<a id="type-110968cd7ccbde-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L150)

<a id="type-110968cd7ccbde-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L151)

<a id="type-e3111a06229103"></a> **`CollectiveMma`**。

<a id="type-e3111a06229103-874652"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L115)

<a id="type-e3111a06229103-32dc8a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L116)

<a id="type-e3111a06229103-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L127)

<a id="type-e3111a06229103-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L128)

<a id="type-e3111a06229103-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L130)

<a id="type-e3111a06229103-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L131)

<a id="type-e3111a06229103-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L134)

<a id="type-e3111a06229103-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L136)

<a id="type-e3111a06229103-4bfaaa"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L138)

<a id="type-e3111a06229103-b77a8a"></a> 坐标步长 `NonVoidStrideScale` 在此特化采用 `conditional_t<is_void_v<StrideScale>, Stride<_1, int64_t, int64_t>, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L139)

<a id="type-e3111a06229103-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L154)

<a id="type-e3111a06229103-4f4edc"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L159)

<a id="type-e3111a06229103-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L164)

<a id="type-e3111a06229103-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L168)

<a id="type-e3111a06229103-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L169)

<a id="type-e3111a06229103-6b0759"></a> 坐标步长 `InternalSwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, InternalStrideA, InternalStrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L170)

<a id="type-e3111a06229103-65dd51"></a> 坐标步长 `InternalSwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, InternalStrideB, InternalStrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L171)

<a id="type-e3111a06229103-ba56b0"></a> 共享内存映射 `SwappedSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L172)

<a id="type-e3111a06229103-77556a"></a> 共享内存映射 `SwappedSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L173)

<a id="type-e3111a06229103-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L180)

<a id="type-e3111a06229103-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L181)

<a id="type-e3111a06229103-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L182)

<a id="type-e3111a06229103-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L183)

<a id="type-e3111a06229103-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L184)

<a id="type-e3111a06229103-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L185)

<a id="type-e3111a06229103-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L194)

<a id="type-e3111a06229103-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L195)

<a id="type-e3111a06229103-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L197)

<a id="type-e3111a06229103-3da8d9"></a> `SmemLayoutAtomScale` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(SwappedSmemLayoutAtomA{})), Int<1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L203)

<a id="type-e3111a06229103-f09a0e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `decltype(make_shape(shape<0>(TileShape{}), shape<1>(SmemLayoutAtomScale{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L204)

<a id="type-e3111a06229103-d75e8c"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomA{}, select<0,2>(TileShape{}), InternalSwappedStrideA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L219)

<a id="type-e3111a06229103-f17953"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomB{}, select<1,2>(TileShape{}), InternalSwappedStrideB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L220)

<a id="type-2d6cc28e59ca49"></a> **`CollectiveMma`**。

<a id="type-2d6cc28e59ca49-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L112)

<a id="type-2d6cc28e59ca49-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L113)

<a id="type-85315e4dd8b9b7"></a> **`CollectiveMma`**。

<a id="type-85315e4dd8b9b7-938173"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `tuple_element_t<1,StridePairA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L99)

<a id="type-85315e4dd8b9b7-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L100)

<a id="type-85315e4dd8b9b7-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L101)

<a id="type-85315e4dd8b9b7-6ee97d"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `tuple_element_t<1,StridePairB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L104)

<a id="type-85315e4dd8b9b7-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L105)

<a id="type-85315e4dd8b9b7-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L106)

<a id="type-85315e4dd8b9b7-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L109)

<a id="type-85315e4dd8b9b7-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L120)

<a id="type-85315e4dd8b9b7-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L124)

<a id="type-85315e4dd8b9b7-9a7af3"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L165)

<a id="type-85315e4dd8b9b7-26b500"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L166)

<a id="type-85315e4dd8b9b7-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L187)

<a id="type-85315e4dd8b9b7-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L191)

<a id="type-85315e4dd8b9b7-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L210)

<a id="type-85315e4dd8b9b7-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L211)

<a id="type-0835eca77f3926"></a> **`CollectiveMma`**。

<a id="type-0835eca77f3926-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L97)

<a id="type-0835eca77f3926-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L98)

<a id="type-0835eca77f3926-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L101)

<a id="type-0835eca77f3926-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L104)

<a id="type-0835eca77f3926-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L106)

<a id="type-0835eca77f3926-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L107)

<a id="type-0835eca77f3926-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L118)

<a id="type-0835eca77f3926-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L119)

<a id="type-0835eca77f3926-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L137)

<a id="type-0835eca77f3926-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L138)

<a id="type-0835eca77f3926-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L146)

<a id="type-0835eca77f3926-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L147)

<a id="type-0835eca77f3926-649b27"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomE{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L168)

<a id="type-0835eca77f3926-c8cf59"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L192)

<a id="type-0835eca77f3926-df63f8"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<float, ElementB>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementBMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L196)

<a id="type-7ab39acd1c8a62"></a> **`CollectiveMma`**。

<a id="type-7ab39acd1c8a62-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L109)

<a id="type-7ab39acd1c8a62-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L110)

<a id="type-7ab39acd1c8a62-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L148)

<a id="type-7ab39acd1c8a62-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L149)

<a id="type-6ed37cd41eafdf"></a> **`CollectiveMma`**。

<a id="type-6ed37cd41eafdf-874652"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L120)

<a id="type-6ed37cd41eafdf-32dc8a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L121)

<a id="type-6ed37cd41eafdf-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L133)

<a id="type-6ed37cd41eafdf-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L134)

<a id="type-6ed37cd41eafdf-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L136)

<a id="type-6ed37cd41eafdf-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L137)

<a id="type-6ed37cd41eafdf-4bfaaa"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L142)

<a id="type-6ed37cd41eafdf-36be34"></a> 坐标步长 `NonVoidStrideScale` 在此特化采用 `conditional_t< is_void_v<StrideScale>, Stride<_1, int64_t, int64_t>, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L144)

<a id="type-6ed37cd41eafdf-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L160)

<a id="type-6ed37cd41eafdf-4f4edc"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L167)

<a id="type-6ed37cd41eafdf-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L175)

<a id="type-6ed37cd41eafdf-ba56b0"></a> 共享内存映射 `SwappedSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L179)

<a id="type-6ed37cd41eafdf-77556a"></a> 共享内存映射 `SwappedSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L180)

<a id="type-6ed37cd41eafdf-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L188)

<a id="type-6ed37cd41eafdf-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L189)

<a id="type-6ed37cd41eafdf-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L190)

<a id="type-6ed37cd41eafdf-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L191)

<a id="type-6ed37cd41eafdf-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L192)

<a id="type-6ed37cd41eafdf-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L193)

<a id="type-6ed37cd41eafdf-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L194)

<a id="type-6ed37cd41eafdf-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L195)

<a id="type-6ed37cd41eafdf-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L203)

<a id="type-6ed37cd41eafdf-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L204)

<a id="type-6ed37cd41eafdf-a7d76f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync< DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L208)

<a id="type-6ed37cd41eafdf-3da8d9"></a> `SmemLayoutAtomScale` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(SwappedSmemLayoutAtomA{})), Int<1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L217)

<a id="type-6ed37cd41eafdf-f09a0e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `decltype(make_shape(shape<0>(TileShape{}), shape<1>(SmemLayoutAtomScale{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L218)

<a id="type-6ed37cd41eafdf-f90a8b"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomA{}, select<0,2>(TileShape{}), SwappedStrideA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L234)

<a id="type-6ed37cd41eafdf-cfb120"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomB{}, select<1,2>(TileShape{}), SwappedStrideB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L235)

<a id="type-48bbc4d2ad6303"></a> **`CollectiveMma`**。

<a id="type-48bbc4d2ad6303-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L110)

<a id="type-48bbc4d2ad6303-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L111)

<a id="type-48bbc4d2ad6303-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L149)

<a id="type-48bbc4d2ad6303-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L150)

<a id="type-180691cf2fb9a0"></a> **`CollectiveMma`**。

<a id="type-180691cf2fb9a0-938173"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `tuple_element_t<1,StridePairA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L99)

<a id="type-180691cf2fb9a0-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L100)

<a id="type-180691cf2fb9a0-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L101)

<a id="type-180691cf2fb9a0-6ee97d"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `tuple_element_t<1,StridePairB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L104)

<a id="type-180691cf2fb9a0-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L105)

<a id="type-180691cf2fb9a0-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L106)

<a id="type-180691cf2fb9a0-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L109)

<a id="type-180691cf2fb9a0-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L120)

<a id="type-180691cf2fb9a0-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L124)

<a id="type-180691cf2fb9a0-9a7af3"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L165)

<a id="type-180691cf2fb9a0-26b500"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L166)

<a id="type-180691cf2fb9a0-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L187)

<a id="type-180691cf2fb9a0-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L191)

<a id="type-180691cf2fb9a0-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L210)

<a id="type-180691cf2fb9a0-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L211)

<a id="type-49001d0de76354"></a> **`CollectiveMma`**。

<a id="type-49001d0de76354-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L109)

<a id="type-49001d0de76354-8461de"></a> 全局搬运的 tile 映射 `InternalGmemTiledCopyA` 在此特化采用 `conditional_t<!SwapAB, GmemTiledCopyA, GmemTiledCopyB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L117)

<a id="type-49001d0de76354-206ca7"></a> 全局搬运的 tile 映射 `InternalGmemTiledCopyB` 在此特化采用 `conditional_t<!SwapAB, GmemTiledCopyB, GmemTiledCopyA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L118)

<a id="type-49001d0de76354-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L119)

<a id="type-49001d0de76354-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L120)

<a id="type-49001d0de76354-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L127)

<a id="type-49001d0de76354-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L128)

<a id="type-49001d0de76354-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L129)

<a id="type-49001d0de76354-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L130)

<a id="type-49001d0de76354-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L131)

<a id="type-49001d0de76354-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L132)

<a id="type-49001d0de76354-cf7430"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L138)

<a id="type-49001d0de76354-dc6720"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( InternalSmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L150)

<a id="type-49001d0de76354-629c96"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( InternalSmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L153)

<a id="type-49001d0de76354-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L171)

<a id="type-49001d0de76354-12d082"></a> 共享内存映射 `GmmaSmemLayoutB` 在此特化采用 `decltype(tile_to_shape( GmmaSmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L175)

<a id="type-4386618c97cd2c"></a> **`CollectiveMma`**。

<a id="type-4386618c97cd2c-938173"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `tuple_element_t<1,StridePairA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L98)

<a id="type-4386618c97cd2c-6ee97d"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `tuple_element_t<1,StridePairB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L101)

<a id="type-4386618c97cd2c-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L104)

<a id="type-4386618c97cd2c-848231"></a> 全局搬运的 tile 映射 `GmemTiledCopyScaleTMA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L107)

<a id="type-4386618c97cd2c-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L116)

<a id="type-4386618c97cd2c-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L117)

<a id="type-4386618c97cd2c-9a7af3"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L163)

<a id="type-4386618c97cd2c-26b500"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L164)

<a id="type-4386618c97cd2c-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L185)

<a id="type-4386618c97cd2c-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L189)

<a id="type-09b7245eca06c9"></a> **`CollectiveMma`**。

<a id="type-09b7245eca06c9-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L130)

<a id="type-09b7245eca06c9-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L134)

<a id="type-09b7245eca06c9-668344"></a> 共享内存映射 `PrefetchSmemLayoutA` 在此特化采用 `decltype(make_layout(make_shape( Int<size<0>(SmemLayoutA{})>{}, Int<size<1>(SmemLayoutA{})>{}, Int<detail::PrefetchStagesActual>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L159)

<a id="type-09b7245eca06c9-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L179)

<a id="type-09b7245eca06c9-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L180)

<a id="type-7e2e603d609ac7"></a> **`CollectiveMma`**。

<a id="type-7e2e603d609ac7-8461de"></a> 全局搬运的 tile 映射 `InternalGmemTiledCopyA` 在此特化采用 `conditional_t<!SwapAB, GmemTiledCopyA, GmemTiledCopyB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L116)

<a id="type-7e2e603d609ac7-206ca7"></a> 全局搬运的 tile 映射 `InternalGmemTiledCopyB` 在此特化采用 `conditional_t<!SwapAB, GmemTiledCopyB, GmemTiledCopyA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L117)

<a id="type-7e2e603d609ac7-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L118)

<a id="type-7e2e603d609ac7-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L119)

<a id="type-7e2e603d609ac7-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L126)

<a id="type-7e2e603d609ac7-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L127)

<a id="type-7e2e603d609ac7-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L128)

<a id="type-7e2e603d609ac7-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L129)

<a id="type-7e2e603d609ac7-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L130)

<a id="type-7e2e603d609ac7-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L131)

<a id="type-7e2e603d609ac7-cf7430"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L137)

<a id="type-7e2e603d609ac7-dc6720"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( InternalSmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L149)

<a id="type-7e2e603d609ac7-629c96"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( InternalSmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L152)

<a id="type-7e2e603d609ac7-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L170)

<a id="type-7e2e603d609ac7-12d082"></a> 共享内存映射 `GmmaSmemLayoutB` 在此特化采用 `decltype(tile_to_shape( GmmaSmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L174)

<a id="type-1b1b007834fa3f"></a> **`CollectiveMma`**。

<a id="type-1b1b007834fa3f-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L98)

<a id="type-1b1b007834fa3f-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L101)

<a id="type-1b1b007834fa3f-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L114)

<a id="type-1b1b007834fa3f-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L115)

<a id="type-dfeb207c2679c3"></a> **`CollectiveMma`**。

<a id="type-dfeb207c2679c3-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L98)

<a id="type-dfeb207c2679c3-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L101)

<a id="type-dfeb207c2679c3-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L114)

<a id="type-dfeb207c2679c3-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L115)

<a id="type-9f0350622cea1c"></a> **`CollectiveMma`**。

<a id="type-9f0350622cea1c-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L110)

<a id="type-9f0350622cea1c-cf7430"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L111)

<a id="type-9f0350622cea1c-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L123)

<a id="type-9f0350622cea1c-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L126)

<a id="type-aa5a515bc47d53"></a> **`CollectiveMma`**。

<a id="type-aa5a515bc47d53-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L97)

<a id="type-aa5a515bc47d53-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L100)

<a id="type-aa5a515bc47d53-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L113)

<a id="type-aa5a515bc47d53-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L117)

<a id="type-aa5a515bc47d53-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L152)

<a id="type-aa5a515bc47d53-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L153)

<a id="type-e0f626781fb5c3"></a> **`CollectiveMma`**。

<a id="type-e0f626781fb5c3-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L97)

<a id="type-e0f626781fb5c3-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L100)

<a id="type-e0f626781fb5c3-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L113)

<a id="type-e0f626781fb5c3-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L117)

<a id="type-e0f626781fb5c3-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L152)

<a id="type-e0f626781fb5c3-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L153)

<a id="type-a9352271a3c923"></a> **`CollectiveMma`**。

<a id="type-a9352271a3c923-cf7430"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L111)

<a id="type-a9352271a3c923-b3b1f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L123)

<a id="type-a9352271a3c923-44ef33"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_ss_warpspecialized.hpp#L126)

<a id="type-6e6558f20f7c17"></a> **`CollectiveMma`**。

<a id="type-6e6558f20f7c17-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L98)

<a id="type-6e6558f20f7c17-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L99)

<a id="type-6e6558f20f7c17-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L102)

<a id="type-6e6558f20f7c17-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L105)

<a id="type-6e6558f20f7c17-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L107)

<a id="type-6e6558f20f7c17-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L108)

<a id="type-6e6558f20f7c17-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L119)

<a id="type-6e6558f20f7c17-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L120)

<a id="type-6e6558f20f7c17-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L138)

<a id="type-6e6558f20f7c17-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L139)

<a id="type-6e6558f20f7c17-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L147)

<a id="type-6e6558f20f7c17-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L148)

<a id="type-6e6558f20f7c17-649b27"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomE{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L169)

<a id="type-6e6558f20f7c17-c8cf59"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L193)

<a id="type-6e6558f20f7c17-df63f8"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<float, ElementB>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementBMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L197)

<a id="type-401d7195d79549"></a> **`CollectiveMma`**。

<a id="type-401d7195d79549-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L112)

<a id="type-401d7195d79549-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L113)

<a id="type-cd2f66fdbc0c30"></a> **`CollectiveMma`**。

<a id="type-cd2f66fdbc0c30-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L118)

<a id="type-cd2f66fdbc0c30-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L119)

<a id="type-cd2f66fdbc0c30-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L126)

<a id="type-cd2f66fdbc0c30-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L127)

<a id="type-cd2f66fdbc0c30-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L128)

<a id="type-cd2f66fdbc0c30-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L129)

<a id="type-cd2f66fdbc0c30-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L130)

<a id="type-cd2f66fdbc0c30-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L131)

<a id="type-cd2f66fdbc0c30-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L137)

<a id="type-cd2f66fdbc0c30-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L178)

<a id="type-53aeda788e94ff"></a> **`CollectiveMma`**。

<a id="type-53aeda788e94ff-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L97)

<a id="type-53aeda788e94ff-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L100)

<a id="type-53aeda788e94ff-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L113)

<a id="type-53aeda788e94ff-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L117)

<a id="type-53aeda788e94ff-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L152)

<a id="type-53aeda788e94ff-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized.hpp#L153)

<a id="type-0ce9b48c70c00b"></a> **`CollectiveMma`**。

<a id="type-0ce9b48c70c00b-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L112)

<a id="type-0ce9b48c70c00b-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L121)

<a id="type-0ce9b48c70c00b-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L122)

<a id="type-0ce9b48c70c00b-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L129)

<a id="type-0ce9b48c70c00b-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L130)

<a id="type-0ce9b48c70c00b-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L131)

<a id="type-0ce9b48c70c00b-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L132)

<a id="type-0ce9b48c70c00b-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L133)

<a id="type-0ce9b48c70c00b-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L134)

<a id="type-0ce9b48c70c00b-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L140)

<a id="type-0ce9b48c70c00b-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L184)

<a id="type-56f01cde9c851e"></a> **`CollectiveMma`**。

<a id="type-56f01cde9c851e-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L111)

<a id="type-e86a3ccaef65bc"></a> **`CollectiveMma`**。

<a id="type-e86a3ccaef65bc-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L110)

<a id="type-e86a3ccaef65bc-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L146)

<a id="type-e86a3ccaef65bc-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized.hpp#L147)

<a id="type-7d8a00e7006295"></a> **`CollectiveMma`**。

<a id="type-7d8a00e7006295-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L98)

<a id="type-7d8a00e7006295-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L101)

<a id="type-7d8a00e7006295-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L114)

<a id="type-7d8a00e7006295-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8.hpp#L115)

<a id="type-85c9c62eabd561"></a> **`CollectiveMma`**。

<a id="type-85c9c62eabd561-874652"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L120)

<a id="type-85c9c62eabd561-32dc8a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L121)

<a id="type-85c9c62eabd561-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L133)

<a id="type-85c9c62eabd561-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L134)

<a id="type-85c9c62eabd561-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L136)

<a id="type-85c9c62eabd561-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L137)

<a id="type-85c9c62eabd561-4bfaaa"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L142)

<a id="type-85c9c62eabd561-36be34"></a> 坐标步长 `NonVoidStrideScale` 在此特化采用 `conditional_t< is_void_v<StrideScale>, Stride<_1, int64_t, int64_t>, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L144)

<a id="type-85c9c62eabd561-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L160)

<a id="type-85c9c62eabd561-4f4edc"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L167)

<a id="type-85c9c62eabd561-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L175)

<a id="type-85c9c62eabd561-ba56b0"></a> 共享内存映射 `SwappedSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L179)

<a id="type-85c9c62eabd561-77556a"></a> 共享内存映射 `SwappedSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L180)

<a id="type-85c9c62eabd561-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L188)

<a id="type-85c9c62eabd561-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L189)

<a id="type-85c9c62eabd561-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L190)

<a id="type-85c9c62eabd561-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L191)

<a id="type-85c9c62eabd561-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L192)

<a id="type-85c9c62eabd561-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L193)

<a id="type-85c9c62eabd561-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L194)

<a id="type-85c9c62eabd561-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L195)

<a id="type-85c9c62eabd561-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L203)

<a id="type-85c9c62eabd561-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L204)

<a id="type-85c9c62eabd561-a7d76f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync< DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L208)

<a id="type-85c9c62eabd561-3da8d9"></a> `SmemLayoutAtomScale` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(SwappedSmemLayoutAtomA{})), Int<1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L217)

<a id="type-85c9c62eabd561-f09a0e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `decltype(make_shape(shape<0>(TileShape{}), shape<1>(SmemLayoutAtomScale{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L218)

<a id="type-85c9c62eabd561-f90a8b"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomA{}, select<0,2>(TileShape{}), SwappedStrideA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L234)

<a id="type-85c9c62eabd561-cfb120"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomB{}, select<1,2>(TileShape{}), SwappedStrideB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L235)

<a id="type-8d6340d59b7967"></a> **`CollectiveMma`**。

<a id="type-8d6340d59b7967-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L109)

<a id="type-8d6340d59b7967-8461de"></a> 全局搬运的 tile 映射 `InternalGmemTiledCopyA` 在此特化采用 `conditional_t<!SwapAB, GmemTiledCopyA, GmemTiledCopyB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L117)

<a id="type-8d6340d59b7967-206ca7"></a> 全局搬运的 tile 映射 `InternalGmemTiledCopyB` 在此特化采用 `conditional_t<!SwapAB, GmemTiledCopyB, GmemTiledCopyA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L118)

<a id="type-8d6340d59b7967-413d09"></a> 共享内存映射 `InternalSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L119)

<a id="type-8d6340d59b7967-d481bd"></a> 共享内存映射 `InternalSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L120)

<a id="type-8d6340d59b7967-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L127)

<a id="type-8d6340d59b7967-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L128)

<a id="type-8d6340d59b7967-d1b2a4"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L129)

<a id="type-8d6340d59b7967-3b2140"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L130)

<a id="type-8d6340d59b7967-b9321b"></a> 坐标步长 `InternalStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L131)

<a id="type-8d6340d59b7967-76f611"></a> 坐标步长 `InternalStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L132)

<a id="type-8d6340d59b7967-cf7430"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L138)

<a id="type-8d6340d59b7967-dc6720"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( InternalSmemLayoutAtomA{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L150)

<a id="type-8d6340d59b7967-629c96"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( InternalSmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L153)

<a id="type-8d6340d59b7967-e6ded4"></a> 共享内存映射 `GmmaSmemLayoutAtomB` 在此特化采用 `decltype(transform::collective::detail::gmma_smem_transpose_or_passthrough< TransposeB, InternalSmemLayoutAtomB, InternalElementB>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L171)

<a id="type-8d6340d59b7967-12d082"></a> 共享内存映射 `GmmaSmemLayoutB` 在此特化采用 `decltype(tile_to_shape( GmmaSmemLayoutAtomB{}, make_shape(shape<1>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_multistage_gmma_rs_warpspecialized.hpp#L175)

<a id="type-762500f5669eaf"></a> **`CollectiveMma`**。

<a id="type-762500f5669eaf-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L109)

<a id="type-762500f5669eaf-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L147)

<a id="type-762500f5669eaf-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L148)

<a id="type-c45628dbade575"></a> **`CollectiveMma`**。

<a id="type-c45628dbade575-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L130)

<a id="type-c45628dbade575-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L134)

<a id="type-c45628dbade575-668344"></a> 共享内存映射 `PrefetchSmemLayoutA` 在此特化采用 `decltype(make_layout(make_shape( Int<size<0>(SmemLayoutA{})>{}, Int<size<1>(SmemLayoutA{})>{}, Int<detail::PrefetchStagesActual>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L159)

<a id="type-c45628dbade575-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L179)

<a id="type-c45628dbade575-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L180)

<a id="type-b0765d404ea367"></a> **`CollectiveMma`**。

<a id="type-b0765d404ea367-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L131)

<a id="type-b0765d404ea367-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L135)

<a id="type-b0765d404ea367-668344"></a> 共享内存映射 `PrefetchSmemLayoutA` 在此特化采用 `decltype(make_layout(make_shape( Int<size<0>(SmemLayoutA{})>{}, Int<size<1>(SmemLayoutA{})>{}, Int<detail::PrefetchStagesActual>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L160)

<a id="type-b0765d404ea367-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L180)

<a id="type-b0765d404ea367-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L181)

<a id="type-675bd43e1232f2"></a> **`CollectiveMma`**。

<a id="type-675bd43e1232f2-874652"></a> 缩放表示 `ScaleA` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementAOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L125)

<a id="type-675bd43e1232f2-32dc8a"></a> 缩放表示 `ScaleB` 在此特化采用 `detail::deduce_mixed_width_dtype_t<1, ElementBOptionalTuple>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L126)

<a id="type-675bd43e1232f2-68dca6"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `conditional_t<IsATransformed, ScaleA, ScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L138)

<a id="type-675bd43e1232f2-191e5e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `conditional_t<IsATransformed, ZeroA, ZeroB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L139)

<a id="type-675bd43e1232f2-036ea3"></a> 元素或操作数表示 `NonVoidElementScale` 在此特化采用 `conditional_t<is_void_v<ElementScale>, float, ElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L141)

<a id="type-675bd43e1232f2-0971c6"></a> 元素或操作数表示 `NonVoidElementZero` 在此特化采用 `conditional_t<is_void_v<ElementZero>, float, ElementZero>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L142)

<a id="type-675bd43e1232f2-4bfaaa"></a> `StrideScale` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L147)

<a id="type-675bd43e1232f2-36be34"></a> 坐标步长 `NonVoidStrideScale` 在此特化采用 `conditional_t< is_void_v<StrideScale>, Stride<_1, int64_t, int64_t>, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L149)

<a id="type-675bd43e1232f2-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L165)

<a id="type-675bd43e1232f2-4f4edc"></a> 全局搬运的 tile 映射 `GmemTiledCopyScale` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L172)

<a id="type-675bd43e1232f2-fd2f32"></a> 共享内存拷贝 `SmemCopyAtomScale` 在此特化采用 `Copy_Atom<AutoVectorizingCopy, NonVoidElementScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L180)

<a id="type-675bd43e1232f2-ba56b0"></a> 共享内存映射 `SwappedSmemLayoutAtomA` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomA, SmemLayoutAtomB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L184)

<a id="type-675bd43e1232f2-77556a"></a> 共享内存映射 `SwappedSmemLayoutAtomB` 在此特化采用 `conditional_t<!SwapAB, SmemLayoutAtomB, SmemLayoutAtomA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L185)

<a id="type-675bd43e1232f2-83290e"></a> 元素或操作数表示 `ConvertedElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L193)

<a id="type-675bd43e1232f2-448024"></a> 元素或操作数表示 `ConvertedElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L194)

<a id="type-675bd43e1232f2-3d70b7"></a> 元素或操作数表示 `RealSwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ElementA, ElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L195)

<a id="type-675bd43e1232f2-36b16f"></a> 元素或操作数表示 `RealSwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ElementB, ElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L196)

<a id="type-675bd43e1232f2-25edbd"></a> 元素或操作数表示 `SwappedElementA` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementA, ConvertedElementB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L197)

<a id="type-675bd43e1232f2-00889e"></a> 元素或操作数表示 `SwappedElementB` 在此特化采用 `conditional_t<!SwapAB, ConvertedElementB, ConvertedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L198)

<a id="type-675bd43e1232f2-a40592"></a> 坐标步长 `SwappedStrideA` 在此特化采用 `conditional_t<!SwapAB, StrideA, StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L199)

<a id="type-675bd43e1232f2-2cf966"></a> 坐标步长 `SwappedStrideB` 在此特化采用 `conditional_t<!SwapAB, StrideB, StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L200)

<a id="type-675bd43e1232f2-5123cb"></a> 元素或操作数表示 `TmaElementA` 在此特化采用 `conditional_t<IsSubbyteA, uint8_t, SwappedElementA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L208)

<a id="type-675bd43e1232f2-ab1b09"></a> 元素或操作数表示 `TmaElementScale` 在此特化采用 `uint_bit_t<sizeof_bits_v<NonVoidElementScale> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L209)

<a id="type-675bd43e1232f2-a7d76f"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync< DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L213)

<a id="type-675bd43e1232f2-3da8d9"></a> `SmemLayoutAtomScale` 的坐标映射在该实例绑定为 `Layout<Shape<decltype(shape<0>(SwappedSmemLayoutAtomA{})), Int<1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L222)

<a id="type-675bd43e1232f2-f09a0e"></a> tile 几何 `ScaleTileShape` 在此特化采用 `decltype(make_shape(shape<0>(TileShape{}), shape<1>(SmemLayoutAtomScale{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L223)

<a id="type-675bd43e1232f2-f90a8b"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomA{}, select<0,2>(TileShape{}), SwappedStrideA{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L239)

<a id="type-675bd43e1232f2-cfb120"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(detail::get_smem_layout<DispatchPolicy::Stages>(SwappedSmemLayoutAtomB{}, select<1,2>(TileShape{}), SwappedStrideB{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L240)

<a id="type-37d8ea4dc2422b"></a> **`CollectiveMma`**。

<a id="type-37d8ea4dc2422b-938173"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `tuple_element_t<1,StridePairA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L99)

<a id="type-37d8ea4dc2422b-285660"></a> 坐标步长 `InternalStrideA` 在此特化采用 `remove_pointer_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L100)

<a id="type-37d8ea4dc2422b-169fdd"></a> 坐标到存储偏移的映射 `InternalLayoutSFA` 在此特化采用 `remove_pointer_t<LayoutSFA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L101)

<a id="type-37d8ea4dc2422b-6ee97d"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `tuple_element_t<1,StridePairB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L104)

<a id="type-37d8ea4dc2422b-a34b8e"></a> 坐标步长 `InternalStrideB` 在此特化采用 `remove_pointer_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L105)

<a id="type-37d8ea4dc2422b-90d818"></a> 坐标到存储偏移的映射 `InternalLayoutSFB` 在此特化采用 `remove_pointer_t<LayoutSFB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L106)

<a id="type-37d8ea4dc2422b-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L109)

<a id="type-37d8ea4dc2422b-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L120)

<a id="type-37d8ea4dc2422b-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L124)

<a id="type-37d8ea4dc2422b-9a7af3"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L165)

<a id="type-37d8ea4dc2422b-26b500"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L166)

<a id="type-37d8ea4dc2422b-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L187)

<a id="type-37d8ea4dc2422b-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L191)

<a id="type-37d8ea4dc2422b-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L210)

<a id="type-37d8ea4dc2422b-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L211)

<a id="type-0415bf4f139d6d"></a> **`CollectiveMma`**。

<a id="type-0415bf4f139d6d-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L109)

<a id="type-0415bf4f139d6d-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L110)

<a id="type-0415bf4f139d6d-4f9811"></a> 元素或操作数表示 `InternalElementA` 在此特化采用 `conditional_t<ConvertF32toTF32A, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementA>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L148)

<a id="type-0415bf4f139d6d-821e29"></a> 元素或操作数表示 `InternalElementB` 在此特化采用 `conditional_t<ConvertF32toTF32B, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementB>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L149)

<a id="type-d6ceb6e7153ebe"></a> **`CollectiveMma`**。

<a id="type-d6ceb6e7153ebe-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L97)

<a id="type-d6ceb6e7153ebe-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L98)

<a id="type-d6ceb6e7153ebe-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L101)

<a id="type-d6ceb6e7153ebe-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L104)

<a id="type-d6ceb6e7153ebe-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L106)

<a id="type-d6ceb6e7153ebe-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L107)

<a id="type-d6ceb6e7153ebe-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L118)

<a id="type-d6ceb6e7153ebe-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L119)

<a id="type-d6ceb6e7153ebe-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L137)

<a id="type-d6ceb6e7153ebe-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L138)

<a id="type-d6ceb6e7153ebe-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L146)

<a id="type-d6ceb6e7153ebe-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L147)

<a id="type-d6ceb6e7153ebe-649b27"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomE{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L168)

<a id="type-d6ceb6e7153ebe-c8cf59"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L192)

<a id="type-d6ceb6e7153ebe-df63f8"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<float, ElementB>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementBMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L196)

<a id="type-ade99b4d5e8203"></a> **`CollectiveMma`**。

<a id="type-ade99b4d5e8203-938173"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `tuple_element_t<1,StridePairA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L100)

<a id="type-ade99b4d5e8203-6ee97d"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `tuple_element_t<1,StridePairB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L103)

<a id="type-ade99b4d5e8203-99b4df"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `ElementAccumulator`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L106)

<a id="type-ade99b4d5e8203-848231"></a> 全局搬运的 tile 映射 `GmemTiledCopyScaleTMA` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L109)

<a id="type-ade99b4d5e8203-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L118)

<a id="type-ade99b4d5e8203-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L119)

<a id="type-ade99b4d5e8203-9a7af3"></a> 共享内存映射 `SmemLayoutAtomSFA` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFA(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L165)

<a id="type-ade99b4d5e8203-26b500"></a> 共享内存映射 `SmemLayoutAtomSFB` 在此特化采用 `decltype(ScaleConfig::smem_atom_layoutSFB(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L166)

<a id="type-ade99b4d5e8203-9007be"></a> 共享内存映射 `SmemLayoutSFA` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFA{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFA{}), size(filter_zeros(SmemLayoutAtomSFA{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L187)

<a id="type-ade99b4d5e8203-bf335d"></a> 共享内存映射 `SmemLayoutSFB` 在此特化采用 `decltype(make_layout( append(shape(SmemLayoutAtomSFB{}), Int<DispatchPolicy::Stages>{}), append(stride(SmemLayoutAtomSFB{}), size(filter_zeros(SmemLayoutAtomSFB{}))) ))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8_blockwise_scaling.hpp#L191)

<a id="type-12a5a2a211f0ec"></a> **`CollectiveMma`**。

<a id="type-12a5a2a211f0ec-07a074"></a> CTA tile `CtaShape_MNK` 在此特化采用 `decltype(shape_div(TileShape{}, ClusterShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L112)

<a id="type-12a5a2a211f0ec-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L113)

<a id="type-c28b7fc576d965"></a> **`CollectiveMma`**。

<a id="type-c28b7fc576d965-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L98)

<a id="type-c28b7fc576d965-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L99)

<a id="type-c28b7fc576d965-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L102)

<a id="type-c28b7fc576d965-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L105)

<a id="type-c28b7fc576d965-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L107)

<a id="type-c28b7fc576d965-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L108)

<a id="type-c28b7fc576d965-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L119)

<a id="type-c28b7fc576d965-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L120)

<a id="type-c28b7fc576d965-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L138)

<a id="type-c28b7fc576d965-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L139)

<a id="type-c28b7fc576d965-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L147)

<a id="type-c28b7fc576d965-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L148)

<a id="type-c28b7fc576d965-649b27"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomE{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L169)

<a id="type-c28b7fc576d965-c8cf59"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L193)

<a id="type-c28b7fc576d965-df63f8"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<float, ElementB>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementBMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L197)

<a id="type-e470b01cec5a0a"></a> **`CollectiveMma`**。

<a id="type-e470b01cec5a0a-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L98)

<a id="type-e470b01cec5a0a-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L99)

<a id="type-e470b01cec5a0a-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L102)

<a id="type-e470b01cec5a0a-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L105)

<a id="type-e470b01cec5a0a-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L107)

<a id="type-e470b01cec5a0a-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L108)

<a id="type-e470b01cec5a0a-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L119)

<a id="type-e470b01cec5a0a-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L120)

<a id="type-e470b01cec5a0a-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L138)

<a id="type-e470b01cec5a0a-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L139)

<a id="type-e470b01cec5a0a-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L147)

<a id="type-e470b01cec5a0a-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L148)

<a id="type-e470b01cec5a0a-649b27"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomE{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L169)

<a id="type-e470b01cec5a0a-c8cf59"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L193)

<a id="type-e470b01cec5a0a-df63f8"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<float, ElementB>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementBMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L197)

<a id="type-44f5767652c42c"></a> **`CollectiveMma`**。

<a id="type-44f5767652c42c-d36a86"></a> 元素或操作数表示 `ElementAMma` 随 `TiledMma` 的关联类型 `ValTypeA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L98)

<a id="type-44f5767652c42c-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L99)

<a id="type-44f5767652c42c-74877e"></a> 坐标到存储偏移的映射 `LayoutE` 在此特化采用 `remove_cvref_t<decltype(get<1>(LayoutPairAE{}))>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L102)

<a id="type-44f5767652c42c-3d5e4b"></a> 元素或操作数表示 `ElementBMma` 随 `TiledMma` 的关联类型 `ValTypeB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L105)

<a id="type-44f5767652c42c-25e83e"></a> 元素或操作数表示 `ElementEMma` 随 `TiledMma` 的关联类型 `ValTypeE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L107)

<a id="type-44f5767652c42c-bda727"></a> 元素或操作数表示 `ElementE` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L108)

<a id="type-44f5767652c42c-b3e60d"></a> 元素或操作数表示 `ArrayElementA` 在此特化采用 `ElementA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L119)

<a id="type-44f5767652c42c-626d20"></a> 元素或操作数表示 `ArrayElementB` 在此特化采用 `ElementB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L120)

<a id="type-44f5767652c42c-9e0879"></a> 共享内存映射 `SmemLayoutAtomE_` 随 `SparseConfig` 的关联类型 `TensorEAtom` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L138)

<a id="type-44f5767652c42c-870e54"></a> 共享内存映射 `SmemLayoutAtomE` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_sparse_ptr_flag_bits<ElementEMmaSparsity, sizeof_bits_v<ElementE>>, SmemLayoutAtomE_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L139)

<a id="type-44f5767652c42c-6d41e4"></a> CTA tile `CtaShape_MNK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L147)

<a id="type-44f5767652c42c-70fff1"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<DispatchPolicy::Stages>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L148)

<a id="type-44f5767652c42c-649b27"></a> 共享内存映射 `SmemLayoutE` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomE{}, make_shape(shape<0>(TileShape{}), shape<2>(TileShape{}), Int<DispatchPolicy::Stages>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L169)

<a id="type-44f5767652c42c-c8cf59"></a> 元素或操作数表示 `TmaInternalElementA` 在此特化采用 `sparse_elem<ElementAMmaSparsity, conditional_t<is_same_v<ElementA, float>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementAMmaRaw>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L193)

<a id="type-44f5767652c42c-df63f8"></a> 元素或操作数表示 `TmaInternalElementB` 在此特化采用 `conditional_t<is_same_v<float, ElementB>, tfloat32_t, uint_bit_t<sizeof_bits_v<ElementBMma>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L197)

[返回SM90 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
