# HOPPER collective · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-35a8ba9df28899"></a> **`CollectiveBuilder`**。

<a id="type-35a8ba9df28899-f61db2"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_1,_1,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L115)

<a id="type-35a8ba9df28899-403219"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L117)

<a id="type-35a8ba9df28899-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L120)

<a id="type-35a8ba9df28899-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L121)

<a id="type-35a8ba9df28899-18eba0"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L123)

<a id="type-35a8ba9df28899-ddc13a"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L125)

<a id="type-b6bace718e9421"></a> **`CollectiveBuilder`**。

<a id="type-b6bace718e9421-f61db2"></a> `AtomLayoutMNK` 的坐标映射在该实例绑定为 `Layout<Shape<_1,_1,_1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L115)

<a id="type-b6bace718e9421-403219"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAccumulator, TileShape_MNK, GmmaMajorA, GmmaMajorB>(), AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L117)

<a id="type-b6bace718e9421-ebbf82"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L120)

<a id="type-b6bace718e9421-94af36"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `decltype(detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape_MNK{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L121)

<a id="type-b6bace718e9421-18eba0"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L123)

<a id="type-b6bace718e9421-ddc13a"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape_MNK{})), decltype(get<2>(TileShape_MNK{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/builder.hpp#L125)

<a id="type-73e947bde3d48d"></a> **`CollectiveLoadTma::step`**。条件 `条件分支 ((lane_predicate == 1) && (tile_count > 0))`。

<a id="type-73e947bde3d48d-e9cd72"></a> 同步对象 `BarrierType` 随 `Pipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L125)

<a id="type-ad92d7e971c05b"></a> **`CollectiveLoadTma::step`**。条件 `条件分支 ((lane_predicate == 1) && (tile_count > 0))`。

<a id="type-ad92d7e971c05b-e9cd72"></a> 同步对象 `BarrierType` 随 `Pipeline` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_load.hpp#L125)

<a id="type-c6f18c822f7867"></a> **`CollectiveSoftmax::step`**。

<a id="type-c6f18c822f7867-b949a1"></a> 元素或操作数表示 `ElementPV` 随 `AccPV` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L256)

<a id="type-bb5dbfdb10835f"></a> **`CollectiveSoftmax::step`**。

<a id="type-bb5dbfdb10835f-b949a1"></a> 元素或操作数表示 `ElementPV` 随 `AccPV` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_softmax.hpp#L256)

<a id="type-71dbe54aa2fa9a"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-71dbe54aa2fa9a-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L275)

<a id="type-71dbe54aa2fa9a-cbefb1"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileSchedulerType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L330)

<a id="type-71dbe54aa2fa9a-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L339)

<a id="type-71dbe54aa2fa9a-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L346)

<a id="type-71dbe54aa2fa9a-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L347)

<a id="type-71dbe54aa2fa9a-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L348)

<a id="type-71dbe54aa2fa9a-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L349)

<a id="type-2ced0c93a7c722"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-2ced0c93a7c722-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L275)

<a id="type-2ced0c93a7c722-cbefb1"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileSchedulerType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L330)

<a id="type-2ced0c93a7c722-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L339)

<a id="type-2ced0c93a7c722-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L346)

<a id="type-2ced0c93a7c722-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L347)

<a id="type-2ced0c93a7c722-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L348)

<a id="type-2ced0c93a7c722-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L349)

<a id="type-7072138687c3c1"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-7072138687c3c1-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L275)

<a id="type-7072138687c3c1-cbefb1"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `TileSchedulerType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L330)

<a id="type-7072138687c3c1-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L339)

<a id="type-7072138687c3c1-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L346)

<a id="type-7072138687c3c1-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L347)

<a id="type-7072138687c3c1-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L348)

<a id="type-7072138687c3c1-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/49_hopper_gemm_with_collective_builder/49_collective_builder.cu#L349)

<a id="type-a589cb05a2e00a"></a> **`FmhaBwdMainloopTmaWarpSpecialized`**。

<a id="type-a589cb05a2e00a-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L65)

<a id="type-a589cb05a2e00a-72875d"></a> 流水级 `Stages` 在此特化采用 `gemm::collective::StageCount<StageCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L66)

<a id="type-a589cb05a2e00a-9fa571"></a> tile 几何 `TileShapeNM` 在此特化采用 `Shape<`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L74)

<a id="type-a589cb05a2e00a-b9435a"></a> tile 几何 `TileShapeND` 在此特化采用 `decltype(select<0,2,1>(TileShapeNM{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L79)

<a id="type-a589cb05a2e00a-9f4e6c"></a> tile 几何 `TileShapeMD` 在此特化采用 `decltype(select<2,1,0>(TileShapeND{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L81)

<a id="type-a589cb05a2e00a-6a850b"></a> 矩阵乘加路径 `TiledMmaNM` 随 `CollectiveMmaNM` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L116)

<a id="type-a589cb05a2e00a-538952"></a> 矩阵乘加路径 `TiledMmaND_SS` 随 `CollectiveMmaND_SS` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L117)

<a id="type-a589cb05a2e00a-e5eace"></a> 矩阵乘加路径 `TiledMmaND_RS` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaND::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L118)

<a id="type-a589cb05a2e00a-7cb217"></a> 矩阵乘加路径 `TiledMmaND` 在此特化采用 `TiledMmaND_RS`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L119)

<a id="type-a589cb05a2e00a-8d1dc6"></a> 矩阵乘加路径 `TiledMmaMD` 随 `CollectiveMmaMD` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L120)

<a id="type-a589cb05a2e00a-3ed11f"></a> 共享内存映射 `SmemLayoutQ` 随 `CollectiveMmaNM` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L122)

<a id="type-a589cb05a2e00a-573e59"></a> 共享内存映射 `SmemLayoutK` 随 `CollectiveMmaNM` 的关联类型 `SmemLayoutA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L123)

<a id="type-a589cb05a2e00a-6c047e"></a> 共享内存映射 `SmemLayoutV` 随 `CollectiveMmaNM` 的关联类型 `SmemLayoutA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L124)

<a id="type-a589cb05a2e00a-dcec5c"></a> 共享内存映射 `SmemLayoutDO` 随 `CollectiveMmaNM` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L125)

<a id="type-a589cb05a2e00a-6bcd0e"></a> `SmemLayoutDQ_0` 的坐标映射在该实例绑定为 `Layout< Shape< tuple_element_t<0, TileShapeMD>, tuple_element_t<1, TileShapeMD>, _2 >, Stride< tuple_element_t<1, TileShapeMD>, _1, decltype(tuple_element_t<0, TileShapeMD>{} * tuple_element_t<1, TileShapeMD>{}) >>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L139)

<a id="type-a589cb05a2e00a-f66e40"></a> 共享内存映射 `SmemLayoutDQ_1` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, make_shape(get<0>(TileShapeMD{}), get<1>(TileShapeMD{}), _2{}), Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L153)

<a id="type-a589cb05a2e00a-7a3435"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `SmemLayoutDQ_1`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L154)

<a id="type-a589cb05a2e00a-a255d6"></a> 共享内存映射 `SmemLayoutDS_0` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaMD::SmemLayoutA{}, Int<NumMmaWarpGroups>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L160)

<a id="type-a589cb05a2e00a-0b9963"></a> 共享内存映射 `SmemLayoutKp` 随 `CollectiveMmaMD` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L163)

<a id="type-a589cb05a2e00a-513fe5"></a> 共享内存映射 `SmemLayoutQp` 随 `CollectiveMmaND` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L165)

<a id="type-a589cb05a2e00a-adf2e8"></a> 共享内存映射 `SmemLayoutDOp` 随 `CollectiveMmaND` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L166)

<a id="type-a589cb05a2e00a-a1fcaf"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<tuple_element_t<1, TileShapeNM>, Int<StageCount>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L168)

<a id="type-a589cb05a2e00a-26b0c5"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L170)

<a id="type-a589cb05a2e00a-5e6898"></a> 主循环路径 `MainloopPipelineQ` 在此特化采用 `PipelineTmaAsync<StagesQ::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L171)

<a id="type-a589cb05a2e00a-1dfe8c"></a> tile 几何 `TileShapePV` 在此特化采用 `TileShapeND`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L176)

<a id="type-a589cb05a2e00a-1f36ea"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `TiledMmaND`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L177)

<a id="type-73de8604cdc4d7"></a> **`FmhaBwdMainloopTmaWarpSpecialized`**。

<a id="type-73de8604cdc4d7-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L65)

<a id="type-73de8604cdc4d7-72875d"></a> 流水级 `Stages` 在此特化采用 `gemm::collective::StageCount<StageCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L66)

<a id="type-73de8604cdc4d7-9fa571"></a> tile 几何 `TileShapeNM` 在此特化采用 `Shape<`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L74)

<a id="type-73de8604cdc4d7-b9435a"></a> tile 几何 `TileShapeND` 在此特化采用 `decltype(select<0,2,1>(TileShapeNM{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L79)

<a id="type-73de8604cdc4d7-9f4e6c"></a> tile 几何 `TileShapeMD` 在此特化采用 `decltype(select<2,1,0>(TileShapeND{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L81)

<a id="type-73de8604cdc4d7-6a850b"></a> 矩阵乘加路径 `TiledMmaNM` 随 `CollectiveMmaNM` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L116)

<a id="type-73de8604cdc4d7-538952"></a> 矩阵乘加路径 `TiledMmaND_SS` 随 `CollectiveMmaND_SS` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L117)

<a id="type-73de8604cdc4d7-e5eace"></a> 矩阵乘加路径 `TiledMmaND_RS` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaND::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L118)

<a id="type-73de8604cdc4d7-7cb217"></a> 矩阵乘加路径 `TiledMmaND` 在此特化采用 `TiledMmaND_RS`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L119)

<a id="type-73de8604cdc4d7-8d1dc6"></a> 矩阵乘加路径 `TiledMmaMD` 随 `CollectiveMmaMD` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L120)

<a id="type-73de8604cdc4d7-3ed11f"></a> 共享内存映射 `SmemLayoutQ` 随 `CollectiveMmaNM` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L122)

<a id="type-73de8604cdc4d7-573e59"></a> 共享内存映射 `SmemLayoutK` 随 `CollectiveMmaNM` 的关联类型 `SmemLayoutA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L123)

<a id="type-73de8604cdc4d7-6c047e"></a> 共享内存映射 `SmemLayoutV` 随 `CollectiveMmaNM` 的关联类型 `SmemLayoutA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L124)

<a id="type-73de8604cdc4d7-dcec5c"></a> 共享内存映射 `SmemLayoutDO` 随 `CollectiveMmaNM` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L125)

<a id="type-73de8604cdc4d7-6bcd0e"></a> `SmemLayoutDQ_0` 的坐标映射在该实例绑定为 `Layout< Shape< tuple_element_t<0, TileShapeMD>, tuple_element_t<1, TileShapeMD>, _2 >, Stride< tuple_element_t<1, TileShapeMD>, _1, decltype(tuple_element_t<0, TileShapeMD>{} * tuple_element_t<1, TileShapeMD>{}) >>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L139)

<a id="type-73de8604cdc4d7-f66e40"></a> 共享内存映射 `SmemLayoutDQ_1` 在此特化采用 `decltype(tile_to_shape(SmemAtomDQ{}, make_shape(get<0>(TileShapeMD{}), get<1>(TileShapeMD{}), _2{}), Step<_2, _1, _3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L153)

<a id="type-73de8604cdc4d7-7a3435"></a> 共享内存映射 `SmemLayoutDQ` 在此特化采用 `SmemLayoutDQ_1`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L154)

<a id="type-73de8604cdc4d7-a255d6"></a> 共享内存映射 `SmemLayoutDS_0` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaMD::SmemLayoutA{}, Int<NumMmaWarpGroups>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L160)

<a id="type-73de8604cdc4d7-0b9963"></a> 共享内存映射 `SmemLayoutKp` 随 `CollectiveMmaMD` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L163)

<a id="type-73de8604cdc4d7-513fe5"></a> 共享内存映射 `SmemLayoutQp` 随 `CollectiveMmaND` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L165)

<a id="type-73de8604cdc4d7-adf2e8"></a> 共享内存映射 `SmemLayoutDOp` 随 `CollectiveMmaND` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L166)

<a id="type-73de8604cdc4d7-a1fcaf"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<tuple_element_t<1, TileShapeNM>, Int<StageCount>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L168)

<a id="type-73de8604cdc4d7-26b0c5"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L170)

<a id="type-73de8604cdc4d7-5e6898"></a> 主循环路径 `MainloopPipelineQ` 在此特化采用 `PipelineTmaAsync<StagesQ::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L171)

<a id="type-73de8604cdc4d7-1dfe8c"></a> tile 几何 `TileShapePV` 在此特化采用 `TileShapeND`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L176)

<a id="type-73de8604cdc4d7-1f36ea"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `TiledMmaND`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_bwd_tma_warpspecialized.hpp#L177)

<a id="type-f78291d026bb12"></a> **`FmhaMainloopTma`**。

<a id="type-f78291d026bb12-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L66)

<a id="type-f78291d026bb12-72875d"></a> 流水级 `Stages` 在此特化采用 `gemm::collective::StageCount<StageCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L67)

<a id="type-f78291d026bb12-4c9508"></a> tile 几何 `TileShapeQK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L73)

<a id="type-f78291d026bb12-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L74)

<a id="type-f78291d026bb12-89493f"></a> 坐标到存储偏移的映射 `LayoutQKV` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L76)

<a id="type-f78291d026bb12-8c13ba"></a> 坐标到存储偏移的映射 `LayoutQ` 在此特化采用 `LayoutQKV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L77)

<a id="type-f78291d026bb12-41ae6f"></a> 坐标到存储偏移的映射 `LayoutK` 在此特化采用 `LayoutQKV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L78)

<a id="type-f78291d026bb12-5823ae"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 `LayoutQKV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L79)

<a id="type-f78291d026bb12-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L98)

<a id="type-f78291d026bb12-49031e"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaPV::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L99)

<a id="type-f78291d026bb12-a18993"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StagesQ::value>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L101)

<a id="type-f78291d026bb12-da4276"></a> 共享内存映射 `SmemLayoutK` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L102)

<a id="type-f78291d026bb12-9bee6b"></a> 共享内存映射 `SmemLayoutV` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L103)

<a id="type-f78291d026bb12-26b0c5"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L105)

<a id="type-f78291d026bb12-5e6898"></a> 主循环路径 `MainloopPipelineQ` 在此特化采用 `PipelineTmaAsync<StagesQ::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L106)

<a id="type-f78291d026bb12-cb77b6"></a> tile 几何 `TileShapeOut` 在此特化采用 `TileShapePV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L111)

<a id="type-f78291d026bb12-806930"></a> 矩阵乘加路径 `TiledMmaOut` 在此特化采用 `TiledMmaPV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L112)

<a id="type-c129711f9dc101"></a> **`FmhaMainloopTma`**。

<a id="type-c129711f9dc101-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L66)

<a id="type-c129711f9dc101-72875d"></a> 流水级 `Stages` 在此特化采用 `gemm::collective::StageCount<StageCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L67)

<a id="type-c129711f9dc101-4c9508"></a> tile 几何 `TileShapeQK` 在此特化采用 `TileShape`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L73)

<a id="type-c129711f9dc101-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L74)

<a id="type-c129711f9dc101-89493f"></a> 坐标到存储偏移的映射 `LayoutQKV` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L76)

<a id="type-c129711f9dc101-8c13ba"></a> 坐标到存储偏移的映射 `LayoutQ` 在此特化采用 `LayoutQKV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L77)

<a id="type-c129711f9dc101-41ae6f"></a> 坐标到存储偏移的映射 `LayoutK` 在此特化采用 `LayoutQKV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L78)

<a id="type-c129711f9dc101-5823ae"></a> 坐标到存储偏移的映射 `LayoutV` 在此特化采用 `LayoutQKV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L79)

<a id="type-c129711f9dc101-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L98)

<a id="type-c129711f9dc101-49031e"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaPV::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L99)

<a id="type-c129711f9dc101-a18993"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StagesQ::value>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L101)

<a id="type-c129711f9dc101-da4276"></a> 共享内存映射 `SmemLayoutK` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L102)

<a id="type-c129711f9dc101-9bee6b"></a> 共享内存映射 `SmemLayoutV` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L103)

<a id="type-c129711f9dc101-26b0c5"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L105)

<a id="type-c129711f9dc101-5e6898"></a> 主循环路径 `MainloopPipelineQ` 在此特化采用 `PipelineTmaAsync<StagesQ::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L106)

<a id="type-c129711f9dc101-cb77b6"></a> tile 几何 `TileShapeOut` 在此特化采用 `TileShapePV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L111)

<a id="type-c129711f9dc101-806930"></a> 矩阵乘加路径 `TiledMmaOut` 在此特化采用 `TiledMmaPV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L112)

<a id="type-02f950b690b514"></a> **`FmhaMainloopTmaWarpSpecialized`**。

<a id="type-02f950b690b514-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L78)

<a id="type-02f950b690b514-72875d"></a> 流水级 `Stages` 在此特化采用 `gemm::collective::StageCount<StageCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L79)

<a id="type-02f950b690b514-febd17"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape< decltype(tuple_element_t<0, TileShape>{} / Int<NumMmaWarpGroups>{}), tuple_element_t<1, TileShape>, tuple_element_t<2, TileShape>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L87)

<a id="type-02f950b690b514-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L92)

<a id="type-02f950b690b514-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L111)

<a id="type-02f950b690b514-49031e"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaPV::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L112)

<a id="type-02f950b690b514-a18993"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StagesQ::value>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L114)

<a id="type-02f950b690b514-da4276"></a> 共享内存映射 `SmemLayoutK` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L115)

<a id="type-02f950b690b514-9bee6b"></a> 共享内存映射 `SmemLayoutV` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L116)

<a id="type-02f950b690b514-26b0c5"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L118)

<a id="type-02f950b690b514-5e6898"></a> 主循环路径 `MainloopPipelineQ` 在此特化采用 `PipelineTmaAsync<StagesQ::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L119)

<a id="type-02f950b690b514-cb77b6"></a> tile 几何 `TileShapeOut` 在此特化采用 `TileShapePV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L127)

<a id="type-02f950b690b514-806930"></a> 矩阵乘加路径 `TiledMmaOut` 在此特化采用 `TiledMmaPV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L128)

<a id="type-86b0c0edd05b92"></a> **`FmhaMainloopTmaWarpSpecialized`**。

<a id="type-86b0c0edd05b92-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L78)

<a id="type-86b0c0edd05b92-72875d"></a> 流水级 `Stages` 在此特化采用 `gemm::collective::StageCount<StageCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L79)

<a id="type-86b0c0edd05b92-febd17"></a> `TileShapeQK` 的形状在该实例绑定为 `Shape< decltype(tuple_element_t<0, TileShape>{} / Int<NumMmaWarpGroups>{}), tuple_element_t<1, TileShape>, tuple_element_t<2, TileShape>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L87)

<a id="type-86b0c0edd05b92-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L92)

<a id="type-86b0c0edd05b92-430d8d"></a> 矩阵乘加路径 `TiledMmaQK` 随 `CollectiveMmaQK` 的关联类型 `TiledMma` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L111)

<a id="type-86b0c0edd05b92-49031e"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(convert_to_gmma_rs(typename CollectiveMmaPV::TiledMma{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L112)

<a id="type-86b0c0edd05b92-a18993"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StagesQ::value>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L114)

<a id="type-86b0c0edd05b92-da4276"></a> 共享内存映射 `SmemLayoutK` 随 `CollectiveMmaQK` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L115)

<a id="type-86b0c0edd05b92-9bee6b"></a> 共享内存映射 `SmemLayoutV` 随 `CollectiveMmaPV` 的关联类型 `SmemLayoutB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L116)

<a id="type-86b0c0edd05b92-26b0c5"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineTmaAsync<Stages::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L118)

<a id="type-86b0c0edd05b92-5e6898"></a> 主循环路径 `MainloopPipelineQ` 在此特化采用 `PipelineTmaAsync<StagesQ::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L119)

<a id="type-86b0c0edd05b92-cb77b6"></a> tile 几何 `TileShapeOut` 在此特化采用 `TileShapePV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L127)

<a id="type-86b0c0edd05b92-806930"></a> 矩阵乘加路径 `TiledMmaOut` 在此特化采用 `TiledMmaPV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L128)

[返回HOPPER collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-9d7eab95e)
