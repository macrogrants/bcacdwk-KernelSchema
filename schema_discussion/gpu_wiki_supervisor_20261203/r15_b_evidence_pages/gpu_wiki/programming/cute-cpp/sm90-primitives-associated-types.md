# SM90 primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-81fac4248a7267"></a> **`traits`**。

<a id="type-81fac4248a7267-5eb313"></a> 同步对象 `TMABarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L10)

<a id="type-a63721ff5fdc70"></a> **`kda_sm90`**。

<a id="type-a63721ff5fdc70-6b7f81"></a> 运算类型 `OptionalTensor` 在此特化采用 `std::optional<torch::Tensor>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/api/kda_sm90.cu#L22)

<a id="type-2e29f7b73e241e"></a> **`::launch_kda_fwd_prefill_kernel_gbai`**。条件 `条件分支 (HopperSupported)`。

<a id="type-2e29f7b73e241e-fe38e5"></a> `TileShape` 的形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/prefill_kernel_kda_fwd_sm90.cuh#L93)

<a id="type-97d467c2339db0"></a> **`FlatBuilderKdaFwd`**。

<a id="type-97d467c2339db0-7188a8"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `kda::sm90::collective::FlatMainloopTmaWarpSpecializedKdaFwd< Element, ElementAccumulatorQK, ElementAccumulatorPV, TileShape, LayoutQ, LayoutK, LayoutV, LayoutO, Options>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/builder_kda_fwd.hpp#L59)

<a id="type-97d467c2339db0-101412"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `kda::sm90::kernel::FlatKernelTmaWarpSpecializedKdaFwd<CollectiveMainloop, TileScheduler, Options>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/builder_kda_fwd.hpp#L77)

<a id="type-7a60109f1c8f39"></a> **`FlatKernelTmaWarpSpecializedKdaFwd`**。

<a id="type-7a60109f1c8f39-907ab4"></a> 同步对象 `MathWarpGroupOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<StagesPerMathWarpGroup, NumStateMmaWarpGroups>`。 [具体特化](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/kernel_kda_fwd.hpp#L95)

<a id="type-19322a2ca3869b"></a> **`KernelTemplate`**。

<a id="type-19322a2ca3869b-f9b6fc"></a> 共享内存映射 `SmemLayoutQTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( GMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L32)

<a id="type-19322a2ca3869b-8210bc"></a> 共享内存映射 `SmemLayoutOTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( GMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L39)

<a id="type-19322a2ca3869b-dbef3e"></a> 共享内存映射 `SmemLayoutKTiles` 在此特化采用 `decltype(coalesce(tile_to_shape( GMMA::Layout_SW128_Atom<bf16, GMMA::Major::K>{}, Shape<Int<B_TOPK>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L46)

<a id="type-19322a2ca3869b-189b66"></a> 共享内存映射 `SmemLayoutKTilesTransposed` 在此特化采用 `decltype(composition( SmemLayoutKTiles<NUM_TILES>{}, Layout<Shape<Int<64*NUM_TILES>, Int<B_TOPK>>, Stride<Int<B_TOPK>, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L53)

<a id="type-19322a2ca3869b-0433f4"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `SmemLayoutQTiles<D_Q/64>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L58)

<a id="type-19322a2ca3869b-98ca2d"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `SmemLayoutOTiles<D_V/64>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L59)

<a id="type-19322a2ca3869b-b6c007"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `SmemLayoutKTiles<D_Q/64>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L60)

<a id="type-19322a2ca3869b-4340ff"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `SmemLayoutKTilesTransposed<D_V/64>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L61)

<a id="type-19322a2ca3869b-ea87b4"></a> 共享内存映射 `SmemLayoutHalfV` 在此特化采用 `SmemLayoutKTilesTransposed<D_V/64/2>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L62)

<a id="type-19322a2ca3869b-fd7e5c"></a> 共享内存映射 `SmemLayoutS` 在此特化采用 `decltype(coalesce(tile_to_shape( GMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<B_H>, Int<B_TOPK>>{} ), Shape<_1, _1>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L64)

<a id="type-19322a2ca3869b-cd67a5"></a> 矩阵原子类型 `TiledMMA_QK` 在此特化采用 `decltype(make_tiled_mma( GMMA::MMA_64x64x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::K>{}, Layout<Shape<_1, _1, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L84)

<a id="type-19322a2ca3869b-852c7e"></a> 矩阵原子类型 `TiledMMA_PV_LocalP` 在此特化采用 `decltype(make_tiled_mma( GMMA::MMA_64x256x16_F32BF16BF16_RS<GMMA::Major::K, GMMA::Major::MN>{}, Layout<Shape<_1, _1, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L89)

<a id="type-19322a2ca3869b-f3705b"></a> 矩阵原子类型 `TiledMMA_PV_RemoteP` 在此特化采用 `decltype(make_tiled_mma( GMMA::MMA_64x256x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::MN>{}, Layout<Shape<_1, _1, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/prefill/sparse/config.h#L94)

<a id="type-71ad8f798cfdb2"></a> **`KernelTemplate`**。

<a id="type-71ad8f798cfdb2-f74a7d"></a> 共享内存映射 `SmemLayoutQTile` 在此特化采用 `decltype(tile_to_shape( GMMA::Layout_SW128_Atom<bf16, GMMA::Major::K>{}, Shape<Int<BLOCK_M>, Int<64>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L36)

<a id="type-71ad8f798cfdb2-15d3d2"></a> 共享内存映射 `SmemLayoutQTiles` 在此特化采用 `decltype(tile_to_shape( SmemLayoutQTile{}, Shape<Int<BLOCK_M>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L42)

<a id="type-71ad8f798cfdb2-136d55"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `SmemLayoutQTiles<HEAD_DIM_K/64>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L48)

<a id="type-71ad8f798cfdb2-9958e5"></a> 共享内存映射 `SmemLayoutKTile` 在此特化采用 `decltype(tile_to_shape( GMMA::Layout_INTER_Atom<bf16, GMMA::Major::K>{}, Shape<Int<TOPK_BLOCK_SIZE>, _64>{}, Step<_1, _2>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L50)

<a id="type-71ad8f798cfdb2-4a9649"></a> 共享内存映射 `SmemLayoutKTiles` 在此特化采用 `decltype(tile_to_shape( SmemLayoutKTile{}, Shape<Int<TOPK_BLOCK_SIZE>, Int<64*NUM_TILES>>{}, Step<_1, _2>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L57)

<a id="type-71ad8f798cfdb2-aa9b87"></a> 共享内存映射 `SmemLayoutKTilesTransposed` 在此特化采用 `decltype(composition( SmemLayoutKTiles<NUM_TILES>{}, Layout<Shape<Int<64*NUM_TILES>, Int<TOPK_BLOCK_SIZE>>, Stride<Int<TOPK_BLOCK_SIZE>, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L64)

<a id="type-71ad8f798cfdb2-15df90"></a> 共享内存映射 `SmemLayoutOBufAtom` 在此特化采用 `GMMA::Layout_K_SW128_Atom<bf16>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L70)

<a id="type-71ad8f798cfdb2-250507"></a> 共享内存映射 `SmemLayoutOBuf` 在此特化采用 `decltype(tile_to_shape( SmemLayoutOBufAtom{}, Shape<Int<BLOCK_M>, Int<HEAD_DIM_V>>{}, Step<_1, _2>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L71)

<a id="type-71ad8f798cfdb2-d473d6"></a> `SmemLayoutOAccumBuf` 的坐标映射在该实例绑定为 `Layout< Shape<Int<BLOCK_M>, Int<HEAD_DIM_V>>, Stride<Int<520>, _1> >`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L77)

<a id="type-71ad8f798cfdb2-8fde83"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `SmemLayoutKTiles<HEAD_DIM_K/64>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L82)

<a id="type-71ad8f798cfdb2-662e9e"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `SmemLayoutKTilesTransposed<HEAD_DIM_V/64>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L83)

<a id="type-71ad8f798cfdb2-6ff655"></a> 共享内存映射 `SmemLayoutHalfV` 在此特化采用 `SmemLayoutKTilesTransposed<HEAD_DIM_V/64/2>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L84)

<a id="type-71ad8f798cfdb2-4a0a63"></a> 共享内存映射 `SmemLayoutS` 在此特化采用 `decltype(tile_to_shape( GMMA::Layout_K_SW128_Atom<bf16>{}, Shape<Int<BLOCK_M>, Int<TOPK_BLOCK_SIZE>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L86)

<a id="type-71ad8f798cfdb2-cd67a5"></a> 矩阵原子类型 `TiledMMA_QK` 在此特化采用 `decltype(make_tiled_mma( GMMA::MMA_64x64x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::K>{}, Layout<Shape<_1, _1, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L113)

<a id="type-71ad8f798cfdb2-1fa77f"></a> 矩阵原子类型 `TiledMMA_QK_rQ` 在此特化采用 `decltype(make_tiled_mma( GMMA::MMA_64x64x16_F32BF16BF16_RS<GMMA::Major::K, GMMA::Major::K>{}, Layout<Shape<_1, _1, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L118)

<a id="type-71ad8f798cfdb2-852c7e"></a> 矩阵原子类型 `TiledMMA_PV_LocalP` 在此特化采用 `decltype(make_tiled_mma( GMMA::MMA_64x256x16_F32BF16BF16_RS<GMMA::Major::K, GMMA::Major::MN>{}, Layout<Shape<_1, _1, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L123)

<a id="type-71ad8f798cfdb2-f3705b"></a> 矩阵原子类型 `TiledMMA_PV_RemoteP` 在此特化采用 `decltype(make_tiled_mma( GMMA::MMA_64x256x16_F32BF16BF16_SS<GMMA::Major::K, GMMA::Major::MN>{}, Layout<Shape<_1, _1, _1>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/config.h#L128)

<a id="type-18854822907324"></a> **`Sm90SsdBuilder`**。

<a id="type-18854822907324-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L69)

<a id="type-18854822907324-ea88e4"></a> 回写路径 `EpilogueTile` 在此特化采用 `decltype(epilogue::collective::detail::sm90_compute_tile_shape_or_override< ElementY, EpilogueTileType, Schedule, TileShape>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L71)

<a id="type-18854822907324-bba409"></a> 共享内存映射 `SmemLayoutAtomY` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GMMA::Major::MN, ElementY, decltype(get<0>(EpilogueTile{})), decltype(get<1>(EpilogueTile{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L74)

<a id="type-18854822907324-f05ba6"></a> 共享内存映射 `SmemLayoutY` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomY{}, make_shape(size<0>(EpilogueTile{}), size<1>(EpilogueTile{}), Int<StagesY>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L76)

<a id="type-18854822907324-36d4b7"></a> 共享内存映射 `SmemLayoutAtomX` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GMMA::Major::MN, Element, decltype(get<0>(TileShape{})), decltype(get<1>(TileShape{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L81)

<a id="type-18854822907324-135049"></a> 共享内存映射 `SmemLayoutX` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomY{}, make_shape(size<0>(TileShape{}), size<1>(TileShape{}), Int<StagesX>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L83)

<a id="type-18854822907324-24e0e4"></a> 共享内存映射 `SmemLayoutAtomZ` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector< GMMA::Major::MN, Element, decltype(get<0>(TileShape{})), decltype(get<1>(TileShape{}))>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L88)

<a id="type-18854822907324-ab47cb"></a> 共享内存映射 `SmemLayoutZ` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomZ{}, make_shape(size<0>(TileShape{}), size<1>(TileShape{}), Int<StagesZ>{}), Step<_2,_1,_3>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L90)

<a id="type-18854822907324-b5d174"></a> 共享内存映射 `SmemLayoutAtomPartialY` 在此特化采用 `typename GMMA::Layout_K_SW64_Atom<ElementAcc>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L100)

<a id="type-18854822907324-252710"></a> 共享内存映射 `SmemLayoutPartialY` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomPartialY{}, make_shape(partial_m, partial_n, Int<StagesY>{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L101)

<a id="type-18854822907324-23b19b"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `ssd::collective::SsdMainloopTmaWarpSpecialized<Element, ElementDA, ElementAcc, ElementY, TileShape, StagesX>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L105)

<a id="type-18854822907324-325345"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `ssd::kernel::SsdKernelTmaWarpSpecialized<CollectiveMainloop, CollectiveEpilogue, TileScheduler>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/kernel/sm90_ssd_kernel_builder.hpp#L112)

<a id="type-997db786cea3f5"></a> **`SpecDec::unmaskedSeqLen`**。条件 `编译分支 !(IS_MLA)，编译分支 SPEC_DEC`。

<a id="type-997db786cea3f5-0f4997"></a> tile 的表示 `TileMaskRow` 在此特化采用 `Vec<uint32_t, exactDiv(tileSize, 32)>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L341)

<a id="type-abee2e239d4c14"></a> **`Traits`**。

<a id="type-abee2e239d4c14-e72a18"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape( GMMA::Layout_K_SW128_Atom<InputT>{}, Shape<Int<BLOCK_SIZE_M>, Int<HEAD_DIM_K>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L46)

<a id="type-abee2e239d4c14-2a76d9"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(tile_to_shape( GMMA::Layout_K_SW128_Atom<InputT>{}, Shape<Int<PAGE_BLOCK_SIZE>, Int<HEAD_DIM_K>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L51)

<a id="type-abee2e239d4c14-b4fc7f"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(composition( SmemLayoutK{}, make_layout(Shape<Int<HEAD_DIM_V>, Int<PAGE_BLOCK_SIZE>>{}, GenRowMajor{}) ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L56)

<a id="type-abee2e239d4c14-f60741"></a> 共享内存映射 `SmemLayoutP0` 在此特化采用 `decltype(tile_to_shape( GMMA::Layout_K_SW128_Atom<InputT>{}, Shape<Int<BLOCK_SIZE_M>, Int<PAGE_BLOCK_SIZE>>{} ))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L61)

<a id="type-abee2e239d4c14-1096cc"></a> 坐标到存储偏移的映射 `rP0Layout` 在此特化采用 `decltype(layout(partition_fragment_C( TiledMMA_QK_sQ{}, Shape<Int<BLOCK_SIZE_M>, Int<PAGE_BLOCK_SIZE>>{} )))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L66)

[返回SM90 primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
