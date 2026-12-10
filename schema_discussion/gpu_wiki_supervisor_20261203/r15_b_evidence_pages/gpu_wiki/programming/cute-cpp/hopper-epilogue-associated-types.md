# HOPPER epilogue · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-bc28edff44997b"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-bc28edff44997b-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L416)

<a id="type-bc28edff44997b-b2b63c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAcc, TileShape, GmmaMajorA, GmmaMajorB>()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L438)

<a id="type-bc28edff44997b-445b7e"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `std::conditional< size(shape<1>(ClusterShape{})) == 1, SM90_TMA_LOAD, SM90_TMA_LOAD_MULTICAST>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L442)

<a id="type-bc28edff44997b-aec52f"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `std::conditional< size(shape<0>(ClusterShape{})) == 1, SM90_TMA_LOAD, SM90_TMA_LOAD_MULTICAST>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L447)

<a id="type-bc28edff44997b-6e2d7c"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape{})), decltype(get<2>(TileShape{})) >())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L451)

<a id="type-bc28edff44997b-a3425f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape{})), decltype(get<2>(TileShape{})) >())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L455)

<a id="type-bc28edff44997b-ed1c19"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout< Shape< Shape <_32,_4 >,_64>, Stride<Stride< _1,_2048>,_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L482)

<a id="type-bc28edff44997b-ab049f"></a> `TileShapeS2R` 的形状在该实例绑定为 128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L486)

<a id="type-bc28edff44997b-d1a656"></a> 共享内存映射 `SmemLayout` 在此特化采用 `ComposedLayout< Swizzle<3,4,3>, smem_ptr_flag_bits<sizeof_bits<ElementAcc>::value>, PreSwizzleLayout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L489)

<a id="type-bc28edff44997b-d2f7e1"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `TiledCopy< Copy_Atom<DefaultCopy, ElementAcc>, Layout< Shape<_128,_16>, Stride<_16,_1>>, TileShapeS2R>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L496)

<a id="type-bc28edff44997b-24bb40"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `Epilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L516)

<a id="type-1f7990430eb247"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-1f7990430eb247-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L416)

<a id="type-1f7990430eb247-b2b63c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAcc, TileShape, GmmaMajorA, GmmaMajorB>()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L438)

<a id="type-1f7990430eb247-445b7e"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `std::conditional< size(shape<1>(ClusterShape{})) == 1, SM90_TMA_LOAD, SM90_TMA_LOAD_MULTICAST>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L442)

<a id="type-1f7990430eb247-aec52f"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `std::conditional< size(shape<0>(ClusterShape{})) == 1, SM90_TMA_LOAD, SM90_TMA_LOAD_MULTICAST>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L447)

<a id="type-1f7990430eb247-6e2d7c"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape{})), decltype(get<2>(TileShape{})) >())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L451)

<a id="type-1f7990430eb247-a3425f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape{})), decltype(get<2>(TileShape{})) >())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L455)

<a id="type-1f7990430eb247-ed1c19"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout< Shape< Shape <_32,_4 >,_64>, Stride<Stride< _1,_2048>,_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L482)

<a id="type-1f7990430eb247-ab049f"></a> `TileShapeS2R` 的形状在该实例绑定为 128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L486)

<a id="type-1f7990430eb247-d1a656"></a> 共享内存映射 `SmemLayout` 在此特化采用 `ComposedLayout< Swizzle<3,4,3>, smem_ptr_flag_bits<sizeof_bits<ElementAcc>::value>, PreSwizzleLayout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L489)

<a id="type-1f7990430eb247-d2f7e1"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `TiledCopy< Copy_Atom<DefaultCopy, ElementAcc>, Layout< Shape<_128,_16>, Stride<_16,_1>>, TileShapeS2R>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L496)

<a id="type-1f7990430eb247-24bb40"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `Epilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L516)

<a id="type-315c8b0e5189c0"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-315c8b0e5189c0-9bd70f"></a> `TileShape` 的形状在该实例绑定为 128×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L416)

<a id="type-315c8b0e5189c0-b2b63c"></a> 矩阵乘加路径 `TiledMma` 在此特化采用 `decltype(make_tiled_mma(GMMA::ss_op_selector< ElementA, ElementB, ElementAcc, TileShape, GmmaMajorA, GmmaMajorB>()))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L438)

<a id="type-315c8b0e5189c0-445b7e"></a> 全局搬运的 tile 映射 `GmemTiledCopyA` 在此特化采用 `std::conditional< size(shape<1>(ClusterShape{})) == 1, SM90_TMA_LOAD, SM90_TMA_LOAD_MULTICAST>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L442)

<a id="type-315c8b0e5189c0-aec52f"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `std::conditional< size(shape<0>(ClusterShape{})) == 1, SM90_TMA_LOAD, SM90_TMA_LOAD_MULTICAST>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L447)

<a id="type-315c8b0e5189c0-6e2d7c"></a> 共享内存映射 `SmemLayoutAtomA` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GmmaMajorA, ElementA, decltype(get<0>(TileShape{})), decltype(get<2>(TileShape{})) >())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L451)

<a id="type-315c8b0e5189c0-a3425f"></a> 共享内存映射 `SmemLayoutAtomB` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GmmaMajorB, ElementB, decltype(get<1>(TileShape{})), decltype(get<2>(TileShape{})) >())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L455)

<a id="type-315c8b0e5189c0-ed1c19"></a> `PreSwizzleLayout` 的坐标映射在该实例绑定为 `Layout< Shape< Shape <_32,_4 >,_64>, Stride<Stride< _1,_2048>,_32>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L482)

<a id="type-315c8b0e5189c0-ab049f"></a> `TileShapeS2R` 的形状在该实例绑定为 128×16。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L486)

<a id="type-315c8b0e5189c0-d1a656"></a> 共享内存映射 `SmemLayout` 在此特化采用 `ComposedLayout< Swizzle<3,4,3>, smem_ptr_flag_bits<sizeof_bits<ElementAcc>::value>, PreSwizzleLayout>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L489)

<a id="type-315c8b0e5189c0-d2f7e1"></a> 拷贝操作或分片 `TiledCopyS2R` 在此特化采用 `TiledCopy< Copy_Atom<DefaultCopy, ElementAcc>, Layout< Shape<_128,_16>, Stride<_16,_1>>, TileShapeS2R>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L496)

<a id="type-315c8b0e5189c0-24bb40"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `Epilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L516)

<a id="type-f904fa1deb4e68"></a> **`CollectiveEpilogue`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_EPILOGUE_CUH_`。

<a id="type-f904fa1deb4e68-04d0f3"></a> `TileShape_PDV` 的形状在该实例绑定为 `Shape<Int<CTA_Q>, Int<HEAD_DIM_VO>, Int<CTA_KV>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L72)

<a id="type-f904fa1deb4e68-4b5ce7"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, select<0, 1>(TileShape_PDV{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L83)

<a id="type-f904fa1deb4e68-8fc5c3"></a> `ShapeT` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L88)

<a id="type-f904fa1deb4e68-ddccc4"></a> `StrideT` 的形状在该实例绑定为 `Shape<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L89)

<a id="type-f904fa1deb4e68-d9f5b9"></a> `LayoutT` 的坐标映射在该实例绑定为 `Layout<ShapeT, StrideT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L90)

<a id="type-f904fa1deb4e68-61c451"></a> `ShapeLseT` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L92)

<a id="type-f904fa1deb4e68-123523"></a> `StrideLseT` 的形状在该实例绑定为 `Shape<_1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L93)

<a id="type-f904fa1deb4e68-43e61c"></a> `LayoutLseT` 的坐标映射在该实例绑定为 `Layout<ShapeLseT, StrideLseT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L94)

<a id="type-f904fa1deb4e68-20102d"></a> 全局搬运的 tile 映射 `GmemTiledCopyOTMA` 在此特化采用 `SM90_TMA_STORE`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L96)

<a id="type-f904fa1deb4e68-f80a81"></a> 拷贝操作或分片 `TiledCopyOAtom` 在此特化采用 `Copy_Atom<UniversalCopy<uint128_t>, DTypeO>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L107)

<a id="type-f904fa1deb4e68-cd46ab"></a> 坐标到存储偏移的映射 `TiledCopyOThrLayout` 在此特化采用 `decltype(make_layout( make_shape(Int<NUM_ROWS>{}, Int<NUM_THREADS_PER_ROW>{}), LayoutRight{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L108)

<a id="type-f904fa1deb4e68-ce95dd"></a> 坐标到存储偏移的映射 `TiledCopyOValLayout` 在此特化采用 `decltype(make_layout(make_shape(_1{}, Int<VEC_SIZE>{}), LayoutRight{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L110)

<a id="type-f904fa1deb4e68-f97f77"></a> 拷贝操作或分片 `TiledCopyO` 在此特化采用 `decltype(make_tiled_copy(TiledCopyOAtom{}, TiledCopyOThrLayout{}, TiledCopyOValLayout{} ))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L112)

<a id="type-f904fa1deb4e68-ee2f4f"></a> `ThreadLayoutrO` 的坐标映射在该实例绑定为 `Layout<Shape<_8, Int<CTA_Q / 16>, _4, _1>, Stride<_4, _32, _1, _0>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L118)

<a id="type-f904fa1deb4e68-f28bde"></a> `ValueLayoutrO` 的坐标映射在该实例绑定为 `Layout<Shape<_1, _2, Shape<_2, _2>, Int<HEAD_DIM_VO / 16>>, Stride<_0, _2, Stride<_4, _1>, _8>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L119)

<a id="type-f904fa1deb4e68-ab6d0e"></a> 拷贝操作或分片 `TiledCopyrO` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<UniversalCopy<uint16_t>, DTypeO>{}, ThreadLayoutrO{}, ValueLayoutrO{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L121)

<a id="type-f904fa1deb4e68-29d47e"></a> `TiledCopyShaperO` 的形状在该实例绑定为 `Shape<_8, Int<CTA_Q / 8>, _16, Int<HEAD_DIM_VO / 16>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L123)

<a id="type-f904fa1deb4e68-52eddd"></a> 共享内存映射 `SmemLayoutrO` 在此特化采用 `decltype(composition(SmemLayoutO{}, Layout<TiledCopyShaperO>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/epilogue.cuh#L124)

<a id="type-035af3e717250b"></a> **`CollectiveEpilogueBwd`**。

<a id="type-035af3e717250b-985d1b"></a> 全局搬运的 tile 映射 `GmemTiledCopydKVTMA` 在此特化采用 `SM90_TMA_STORE`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L35)

<a id="type-035af3e717250b-e11ab8"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumEpilogueThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L43)

<a id="type-035af3e717250b-f4adc2"></a> 全局搬运的 tile 映射 `GmemTiledCopydKV` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L45)

<a id="type-035af3e717250b-65158f"></a> 共享内存映射 `SmemLayoutdKVTMA` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomdKVTMA{}, select<1, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L53)

<a id="type-035af3e717250b-eb297a"></a> 共享内存映射 `SmemLayoutAtomdKVSTG` 在此特化采用 `decltype(composition(Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<Int<8>, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L62)

<a id="type-035af3e717250b-df1d3a"></a> 共享内存映射 `SmemLayoutAtomdKV` 在此特化采用 `std::conditional_t<Use_TMA, SmemLayoutAtomdKVTMA, SmemLayoutAtomdKVSTG>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L67)

<a id="type-035af3e717250b-f32365"></a> 共享内存映射 `SmemLayoutdKV` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomdKV{}, select<1, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L68)

<a id="type-035af3e717250b-b0c8c5"></a> `ShapedKV` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L90)

<a id="type-035af3e717250b-edf661"></a> `StridedKV` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L91)

<a id="type-67b15309bf28f3"></a> **`CollectiveEpilogueBwdGQA`**。

<a id="type-67b15309bf28f3-323171"></a> `R2SLayoutAtomdKVaccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<NumThreadsPerWarpGroup>, Int<NumWarpGroups>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L340)

<a id="type-67b15309bf28f3-9d7ea9"></a> 拷贝操作或分片 `R2STiledCopydKVaccum` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, R2SLayoutAtomdKVaccum{}, Layout<Shape < _4>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L341)

<a id="type-67b15309bf28f3-9f75c5"></a> `R2GLayoutAtomdKVaccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<NumEpilogueThreads>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L344)

<a id="type-67b15309bf28f3-dacab5"></a> 拷贝操作或分片 `R2GTiledCopydKVaccum` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, R2GLayoutAtomdKVaccum{}, Layout<Shape < _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L345)

<a id="type-67b15309bf28f3-513553"></a> `SmemLayoutdKVaccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockN * kHeadDim / NumWarpGroups>, Int<NumWarpGroups>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L348)

<a id="type-67b15309bf28f3-0d9205"></a> `SmemLayoutdKVaccumFlat` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockN * kHeadDim>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L349)

<a id="type-67b15309bf28f3-d31dd7"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<Use_TMA, TensorStorageTMA, TensorStorageSTG>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L360)

<a id="type-67b15309bf28f3-b69db5"></a> `ShapedKV` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L362)

<a id="type-67b15309bf28f3-6635c6"></a> `StridedKV` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L363)

<a id="type-94ff4d30e324f1"></a> **`CollectiveEpilogueBwdGQA::store`**。

<a id="type-94ff4d30e324f1-a52f76"></a> 同步对象 `Barrier` 在此特化采用 `GenericBarrier<detail::SyncwarpSync>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_bwd.hpp#L459)

<a id="type-a89c5b8b85af3a"></a> **`CollectiveEpilogueFwd`**。

<a id="type-a89c5b8b85af3a-13aa9d"></a> 元素或操作数表示 `ElementPartial` 在此特化采用 `float`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L30)

<a id="type-a89c5b8b85af3a-20102d"></a> 全局搬运的 tile 映射 `GmemTiledCopyOTMA` 在此特化采用 `SM90_TMA_STORE`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L48)

<a id="type-a89c5b8b85af3a-e11ab8"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumEpilogueThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L62)

<a id="type-a89c5b8b85af3a-d18869"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerStore>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L65)

<a id="type-a89c5b8b85af3a-ba3b8e"></a> 共享内存映射 `SmemLayoutOTMA` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomOTMA{}, select<0, 1>(TileShape_MNK_PV{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L72)

<a id="type-a89c5b8b85af3a-d6f4d4"></a> 共享内存映射 `SmemLayoutAtomO` 在此特化采用 `decltype( composition(Swizzle<kSwizzle, kSwizzleBase, kSwizzleBase>{}, Layout<Shape<_8, Int<kBlockKGmem>>, Stride<Int<kBlockKGmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L75)

<a id="type-a89c5b8b85af3a-dd3f32"></a> 共享内存映射 `SmemLayoutOSTS` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, select<0, 1>(TileShape_MNK_PV{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L79)

<a id="type-a89c5b8b85af3a-b29628"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `std::conditional_t<ArchTag::kMinComputeCapability >= 90, SmemLayoutOTMA, SmemLayoutOSTS>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L80)

<a id="type-a89c5b8b85af3a-5893d9"></a> `ShapeO` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L82)

<a id="type-a89c5b8b85af3a-564f46"></a> `StrideO` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L83)

<a id="type-a89c5b8b85af3a-78fe66"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L84)

<a id="type-a89c5b8b85af3a-389e27"></a> 坐标步长 `StrideOPacked` 在此特化采用 `std::conditional_t<!PackGQA, StrideO, Stride<Stride<int64_t, int64_t>, _1, int64_t, int64_t, int64_t>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L87)

<a id="type-a89c5b8b85af3a-591760"></a> 坐标步长 `StrideLSEPacked` 在此特化采用 `std::conditional_t<!PackGQA, StrideLSE, Stride<Stride<int64_t, _1>, int64_t, int64_t, int64_t>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L90)

<a id="type-a89c5b8b85af3a-3198f5"></a> 回写路径 `EpilogueTile_MN` 在此特化采用 `decltype(select<0, 1>(TileShape_MNK_PV{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/epilogue_fwd.hpp#L92)

<a id="type-a9d7ddc346d70b"></a> **`EpilogueGatherScatter`**。

<a id="type-a9d7ddc346d70b-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L72)

<a id="type-a9d7ddc346d70b-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L80)

<a id="type-a9d7ddc346d70b-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L81)

<a id="type-a9d7ddc346d70b-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L87)

<a id="type-c8a4c7885bc75b"></a> **`EpilogueGatherScatter`**。

<a id="type-c8a4c7885bc75b-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L72)

<a id="type-c8a4c7885bc75b-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L80)

<a id="type-c8a4c7885bc75b-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L81)

<a id="type-c8a4c7885bc75b-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/scatter_epilogue.hpp#L87)

<a id="type-a6cf5d9ef53b3e"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a6cf5d9ef53b3e-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L198)

<a id="type-00dfad7b006110"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-00dfad7b006110-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L198)

<a id="type-5e2c764a61c32b"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-5e2c764a61c32b-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/50_hopper_gemm_with_epilogue_swizzle/50_hopper_gemm_with_epilogue_swizzle.cu#L198)

<a id="type-7aa42d08201b02"></a> **`FP8CollectiveEpilogue`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_EPILOGUE_CUH_`。

<a id="type-7aa42d08201b02-402fe0"></a> `TileShape_QKD` 的形状在该实例绑定为 `Shape<Int<CTA_Q>, Int<CTA_KV>, Int<HEAD_DIM>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L29)

<a id="type-7aa42d08201b02-fddf47"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, select<0, 2>(TileShape_QKD{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L40)

<a id="type-7aa42d08201b02-8fc5c3"></a> `ShapeT` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L45)

<a id="type-7aa42d08201b02-ddccc4"></a> `StrideT` 的形状在该实例绑定为 `Shape<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L46)

<a id="type-7aa42d08201b02-d9f5b9"></a> `LayoutT` 的坐标映射在该实例绑定为 `Layout<ShapeT, StrideT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L47)

<a id="type-7aa42d08201b02-61c451"></a> `ShapeLseT` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L49)

<a id="type-7aa42d08201b02-123523"></a> `StrideLseT` 的形状在该实例绑定为 `Shape<_1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L50)

<a id="type-7aa42d08201b02-43e61c"></a> `LayoutLseT` 的坐标映射在该实例绑定为 `Layout<ShapeLseT, StrideLseT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L51)

<a id="type-7aa42d08201b02-20102d"></a> 全局搬运的 tile 映射 `GmemTiledCopyOTMA` 在此特化采用 `SM90_TMA_STORE`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L53)

<a id="type-7aa42d08201b02-f80a81"></a> 拷贝操作或分片 `TiledCopyOAtom` 在此特化采用 `Copy_Atom<UniversalCopy<uint128_t>, DTypeO>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L64)

<a id="type-7aa42d08201b02-cd46ab"></a> 坐标到存储偏移的映射 `TiledCopyOThrLayout` 在此特化采用 `decltype(make_layout( make_shape(Int<NUM_ROWS>{}, Int<NUM_THREADS_PER_ROW>{}), LayoutRight{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L65)

<a id="type-7aa42d08201b02-ce95dd"></a> 坐标到存储偏移的映射 `TiledCopyOValLayout` 在此特化采用 `decltype(make_layout(make_shape(_1{}, Int<VEC_SIZE>{}), LayoutRight{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L67)

<a id="type-7aa42d08201b02-f97f77"></a> 拷贝操作或分片 `TiledCopyO` 在此特化采用 `decltype(make_tiled_copy(TiledCopyOAtom{}, TiledCopyOThrLayout{}, TiledCopyOValLayout{} ))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L69)

<a id="type-7aa42d08201b02-ee2f4f"></a> `ThreadLayoutrO` 的坐标映射在该实例绑定为 `Layout<Shape<_8, Int<CTA_Q / 16>, _4, _1>, Stride<_4, _32, _1, _0>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L75)

<a id="type-7aa42d08201b02-992d6d"></a> `ValueLayoutrO` 的坐标映射在该实例绑定为 `Layout<Shape<_1, _2, Shape<_2, _2>, Int<HEAD_DIM / 16>>, Stride<_0, _2, Stride<_4, _1>, _8>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L76)

<a id="type-7aa42d08201b02-ab6d0e"></a> 拷贝操作或分片 `TiledCopyrO` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<UniversalCopy<uint16_t>, DTypeO>{}, ThreadLayoutrO{}, ValueLayoutrO{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L78)

<a id="type-7aa42d08201b02-94d0a8"></a> `TiledCopyShaperO` 的形状在该实例绑定为 `Shape<_8, Int<CTA_Q / 8>, _16, Int<HEAD_DIM / 16>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L80)

<a id="type-7aa42d08201b02-52eddd"></a> 共享内存映射 `SmemLayoutrO` 在此特化采用 `decltype(composition(SmemLayoutO{}, Layout<TiledCopyShaperO>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/epilogue.cuh#L81)

<a id="type-38357393499b81"></a> **`FmhaBwdEpilogueKV`**。

<a id="type-38357393499b81-fdf03b"></a> 张量存储类型 `TensorStorage` 在此特化采用 `typename CollectiveEpilogueTMA::TensorStorage[2]`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_epilogue_bwd.hpp#L76)

<a id="type-a3eb9afc403e1b"></a> **`FmhaBwdEpilogueKV`**。

<a id="type-a3eb9afc403e1b-fdf03b"></a> 张量存储类型 `TensorStorage` 在此特化采用 `typename CollectiveEpilogueTMA::TensorStorage[2]`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_epilogue_bwd.hpp#L76)

[返回HOPPER epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-9d7eab95e)
