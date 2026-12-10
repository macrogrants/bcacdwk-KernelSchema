# SM90 mma · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-d72cdadc922ce7"></a> **`CollectiveMainloopBwdSm90`**。

<a id="type-d72cdadc922ce7-3b79e5"></a> 矩阵乘加路径 `TiledMmaSdP` 在此特化采用 `decltype(make_tiled_mma( GMMA::ss_op_selector<Element, Element, ElementAccum, TileShapeAtomSdP>(), AtomLayoutSdP{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L92)

<a id="type-d72cdadc922ce7-e29de6"></a> 矩阵乘加路径 `TiledMmadPRS` 在此特化采用 `decltype(make_tiled_mma( GMMA::rs_op_selector<Element, Element, ElementAccum, TileShapeAtomSdP>(), AtomLayoutSdP{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L96)

<a id="type-d72cdadc922ce7-34b629"></a> 共享内存映射 `SmemLayoutAtomQdO` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector<GMMA::Major::K, Element, Int<kBlockM>, Int<kHeadDim / (NumMmaWarpGroups / AtomLayoutNdKV)>>())`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L140)

<a id="type-d72cdadc922ce7-5d0f78"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQdO{}, make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L142)

<a id="type-d72cdadc922ce7-e65ef2"></a> 共享内存映射 `SmemLayoutdO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQdO{}, make_shape(shape<0>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages_dO>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L145)

<a id="type-d72cdadc922ce7-94577b"></a> 共享内存映射 `SmemLayoutAtomK` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector<GMMA::Major::K, Element, Int<kBlockN>, Int<kHeadDim / (NumMmaWarpGroups / AtomLayoutMdQ)>>())`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L149)

<a id="type-d72cdadc922ce7-3289fe"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomK{}, select<1, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L151)

<a id="type-d72cdadc922ce7-1c15e6"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomV{}, select<1, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L155)

<a id="type-d72cdadc922ce7-d4c775"></a> 共享内存映射 `SmemLayoutAtomPdS` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector<PdS_Major, Element, Int<kBlockM / AtomLayoutMSdP>, Int<kBlockN / (NumMmaWarpGroups / AtomLayoutMSdP)>>())`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L157)

<a id="type-d72cdadc922ce7-36c714"></a> `SmemLayoutLSE` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockM>, Int<kStages>>, Stride<_1, Int<round_up(kBlockM, 64)>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L168)

<a id="type-d72cdadc922ce7-1237ea"></a> 共享内存映射 `SmemLayoutKt` 在此特化采用 `decltype(composition(SmemLayoutK{}, make_layout(make_shape(get<2>(TileShape_MNK{}), get<1>(TileShape_MNK{})), make_stride(Int<kBlockN>{}, _1{}))))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L184)

<a id="type-d72cdadc922ce7-ecbd53"></a> `R2SLayoutAtomdQaccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<NumThreadsPerWarpGroup>, Int<NumMmaWarpGroups>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L195)

<a id="type-d72cdadc922ce7-b56cd1"></a> 拷贝操作或分片 `R2STiledCopydQaccum` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, R2SLayoutAtomdQaccum{}, Layout<Shape < _4>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L196)

<a id="type-d72cdadc922ce7-74ed32"></a> `SmemLayoutdQaccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockM * kHeadDim / NumMmaWarpGroups>, Int<NumMmaWarpGroups>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L198)

<a id="type-d72cdadc922ce7-4578ff"></a> 全局搬运的 tile 映射 `GmemTiledCopyQdO` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<1>(ClusterShape{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L211)

<a id="type-d72cdadc922ce7-fdc4f6"></a> 全局搬运的 tile 映射 `GmemTiledCopyKV` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L212)

<a id="type-d72cdadc922ce7-9838c6"></a> `ShapeQKV` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L214)

<a id="type-d72cdadc922ce7-310f09"></a> `StrideQKV` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L215)

<a id="type-d72cdadc922ce7-db24b1"></a> `ShapeLSE` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L216)

<a id="type-d72cdadc922ce7-2fc37d"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L217)

<a id="type-d72cdadc922ce7-5f6580"></a> `ShapedQaccum` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L218)

<a id="type-d72cdadc922ce7-6979a5"></a> `StridedQaccum` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L219)

<a id="type-d72cdadc922ce7-37d8ed"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `typename PipelineTmaAsync<kStages>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L242)

<a id="type-d72cdadc922ce7-934fc2"></a> 主循环路径 `MainloopPipeline_dO` 在此特化采用 `typename PipelineTmaAsync<kStages_dO>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L244)

<a id="type-d7263de04e6fcd"></a> **`CollectiveMainloopBwdSm90::mma`**。

<a id="type-d7263de04e6fcd-564523"></a> 矩阵乘加路径 `TiledMmadP` 在此特化采用 `std::conditional_t<!Mma_dP_is_RS, TiledMmaSdP, TiledMmadPRS>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L744)

<a id="type-c5c834f39dbec6"></a> **`CollectiveMainloopBwdSm90::store_dq`**。

<a id="type-c5c834f39dbec6-a52f76"></a> 同步对象 `Barrier` 在此特化采用 `GenericBarrier<detail::SyncwarpSync>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L627)

<a id="type-ae70db312060d3"></a> **`CollectiveMainloopFwdSm90`**。

<a id="type-ae70db312060d3-89bfcc"></a> `TileShape_MNK_PV` 的形状在该实例绑定为 `Shape<decltype(get<0>(TileShape_MNK{})), Int<kHeadDimV>, decltype(get<1>(TileShape_MNK{}))>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L39)

<a id="type-ae70db312060d3-b170a6"></a> `TileShape_MNK_QV` 的形状在该实例绑定为 `Shape<decltype(get<0>(TileShape_MNK{})), decltype(get<1>(TileShape_MNK{})), Int<kHeadDimV>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L40)

<a id="type-ae70db312060d3-06e262"></a> `AtomLayoutQK` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockM / 64>, _1, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L89)

<a id="type-ae70db312060d3-047a9c"></a> 坐标到存储偏移的映射 `AtomLayoutPV` 在此特化采用 `std::conditional_t< !LargeHeadDimV, AtomLayoutQK, Layout<Shape<_1, Int<kHeadDimV / 256>, _1>> >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L97)

<a id="type-ae70db312060d3-71372a"></a> 矩阵乘加路径 `TiledMmaQV` 在此特化采用 `decltype(make_tiled_mma( GMMA::ss_op_selector<Element, Element, ElementAccum, TileShape_MNK_QV>(), AtomLayoutQK{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L111)

<a id="type-ae70db312060d3-ee1d5f"></a> 矩阵乘加路径 `TiledMmaPV_RS` 在此特化采用 `decltype(make_tiled_mma( GMMA::rs_op_selector<Element, Element, ElementAccum, TileShape_MNK_PV, GMMA::Major::K, MmaMajorV>(), AtomLayoutPV{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L115)

<a id="type-ae70db312060d3-949bae"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQ{}, select<0, 2>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L129)

<a id="type-ae70db312060d3-fa498f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomK{}, make_shape(shape<1>(TileShape_MNK{}), shape<2>(TileShape_MNK{}), Int<kStages>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L133)

<a id="type-ae70db312060d3-f2b301"></a> 共享内存映射 `SmemLayoutAtomVt` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector<TmaMajorV, Element, Int<kHeadDimV>, decltype(get<2>(TileShape_MNK_PV{}))>())`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L137)

<a id="type-ae70db312060d3-f09db2"></a> 共享内存映射 `SmemLayoutAtomVtMma` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector<MmaMajorV, Element, Int<kHeadDimV>, decltype(get<2>(TileShape_MNK_PV{}))>())`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L144)

<a id="type-ae70db312060d3-5f8fe4"></a> 共享内存映射 `SmemLayoutQv` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQv{}, select<0, 2>(TileShape_MNK_QV{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L153)

<a id="type-ae70db312060d3-31716b"></a> 共享内存映射 `SmemLayoutVMmaQV` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomVMmaQV{}, make_shape(shape<1>(TileShape_MNK_QV{}), Int<kHeadDimV>{}, Int<kStages>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L156)

<a id="type-ae70db312060d3-e68c69"></a> 共享内存映射 `SmemLayoutAtomVCpAsync` 在此特化采用 `decltype(gemm::collective::detail::ss_smem_selector<GMMA::Major::K, Element, decltype(get<1>(TileShape_MNK{})), Int<kHeadDimV>>())`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L162)

<a id="type-ae70db312060d3-d57896"></a> 共享内存映射 `SmemLayoutVCpAsync` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomVCpAsync{}, make_shape(shape<1>(TileShape_MNK{}), Int<kHeadDimV>{}, Int<kStages>{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L164)

<a id="type-ae70db312060d3-5d3e51"></a> 共享内存映射 `SmemLayoutP` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomP{}, select<0, 1>(TileShape_MNK{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L170)

<a id="type-ae70db312060d3-a232c0"></a> `SmemLayoutScale` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockM>, Int<kStages>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L173)

<a id="type-ae70db312060d3-41d544"></a> `LDSM_value_shape` 的形状在该实例绑定为 2×2×1×4。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L186)

<a id="type-ae70db312060d3-28eaa6"></a> `LDSM_value_stride` 的步幅描述在该实例绑定为 `Stride<_1, _2, _16, _4>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L187)

<a id="type-ae70db312060d3-9c33da"></a> 拷贝操作或分片 `S2RTiledCopyVt` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<SM75_U16x8_LDSM_T, Element>{}, Layout<LDSM_thread_shape, LDSM_thread_stride>{}, Layout<LDSM_value_shape, LDSM_value_stride>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L189)

<a id="type-ae70db312060d3-4f910a"></a> `STSM_value_shape` 的形状在该实例绑定为 1×4×2×2。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L195)

<a id="type-ae70db312060d3-596f64"></a> `STSM_value_stride` 的步幅描述在该实例绑定为 `Stride<_0, _1, _4, _8>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L196)

<a id="type-ae70db312060d3-f0572b"></a> `STSM_divide_shape` 的形状在该实例绑定为 8×16。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L197)

<a id="type-ae70db312060d3-42b429"></a> 拷贝操作或分片 `R2STiledCopyV` 在此特化采用 `decltype(make_tiled_copy( Copy_Atom<SM90_U32x4_STSM_N, Element>{}, Layout<STSM_thread_shape, STSM_thread_stride>{}, Layout<STSM_value_shape, STSM_value_stride>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L204)

<a id="type-ae70db312060d3-9e6379"></a> 全局搬运的 tile 映射 `GmemTiledCopyQ` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L208)

<a id="type-ae70db312060d3-930794"></a> 全局搬运的 tile 映射 `GmemTiledCopyKV` 在此特化采用 `decltype(gemm::collective::detail::sm90_cluster_shape_to_tma_atom(shape<0>(ClusterShape{})))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L209)

<a id="type-ae70db312060d3-6f8b7d"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumMmaThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L227)

<a id="type-ae70db312060d3-047d2e"></a> 全局搬运的 tile 映射 `GmemTiledCopyAppendKV` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L231)

<a id="type-ae70db312060d3-9838c6"></a> `ShapeQKV` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L236)

<a id="type-ae70db312060d3-ac0aaf"></a> `StrideQK` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L237)

<a id="type-ae70db312060d3-262f15"></a> 坐标步长 `StrideV` 在此特化采用 `std::conditional_t<!V_colmajor, StrideQK, Stride<_1, int64_t, int64_t, int64_t>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L238)

<a id="type-ae70db312060d3-df0a01"></a> 坐标步长 `StrideQPacked` 在此特化采用 `std::conditional_t<!PackGQA, StrideQK, Stride<Stride<int64_t, int64_t>, _1, int64_t, int64_t>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L241)

<a id="type-ae70db312060d3-010a80"></a> `ShapePageTable` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L242)

<a id="type-ae70db312060d3-bab2e7"></a> `StridePageTable` 的步幅描述在该实例绑定为 `Stride<int64_t, _1>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L243)

<a id="type-ae70db312060d3-016e8e"></a> `ShapeRotary` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L244)

<a id="type-ae70db312060d3-851a33"></a> `StrideRotary` 的步幅描述在该实例绑定为 `Stride<int64_t, _1>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L245)

<a id="type-ae70db312060d3-03f2e3"></a> `StrideDescale` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L246)

<a id="type-ae70db312060d3-07a26e"></a> 生产消费流水结构 `PipelineTmaAsync` 在此特化采用 `std::conditional_t<CUTE_STATIC_V(size(ClusterShape{})) == 1, typename PipelineTmaAsyncNoCluster<kStages>, typename PipelineTmaAsync<kStages>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L283)

<a id="type-ae70db312060d3-80fcf8"></a> 主循环路径 `MainloopPipelineK` 在此特化采用 `std::conditional_t<Use_TMA_KV, PipelineTmaAsync, typename PipelineAsync<kStages>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L284)

<a id="type-ae70db312060d3-ae53b0"></a> 主循环路径 `MainloopPipelineV` 在此特化采用 `std::conditional_t<!Transpose_V && Use_TMA_KV, PipelineTmaAsync, typename PipelineAsync<kStages>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L285)

<a id="type-ae70db312060d3-175e4a"></a> 主循环路径 `MainloopPipelineVt` 在此特化采用 `std::conditional_t<Use_TMA_KV, PipelineTmaAsync, typename PipelineAsync<kStages>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L286)

<a id="type-ae70db312060d3-26870f"></a> 主循环路径 `MainloopPipelineKVNew` 在此特化采用 `PipelineTmaAsync`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L288)

<a id="type-ae70db312060d3-942e02"></a> 共享内存侧类型 `SmemScale_t` 在此特化采用 `std::conditional_t<!LargeHeadDimV, array<float, 0>, array_aligned<float, cosize_v<SmemLayoutScale>, 128>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L303)

<a id="type-ae70db312060d3-2640d9"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<!Transpose_V, TensorStorageNoTranspose, TensorStorageTransposeV>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L349)

<a id="type-3639c98737d420"></a> **`DescriptorIterator`**。

<a id="type-3639c98737d420-0dcfb1"></a> 元素表示 `element_type` 在此特化采用 `GmmaDescriptor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L306)

<a id="type-75c7accb6ebc6f"></a> **`SM90`**。

<a id="type-75c7accb6ebc6f-c4dfb4"></a> 坐标到存储偏移的映射 `Layout_MN_INTER_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_ptr_flag, Layout<Shape< _128,_8>,Stride<_1, _128>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L75)

<a id="type-75c7accb6ebc6f-5ab1cb"></a> 坐标到存储偏移的映射 `Layout_MN_SW32_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<1,4,3>, smem_ptr_flag, Layout<Shape< _256,_8>,Stride<_1, _256>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L76)

<a id="type-75c7accb6ebc6f-e9b7e3"></a> 坐标到存储偏移的映射 `Layout_MN_SW64_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,4,3>, smem_ptr_flag, Layout<Shape< _512,_8>,Stride<_1, _512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L77)

<a id="type-75c7accb6ebc6f-184445"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<3,4,3>, smem_ptr_flag, Layout<Shape<_1024,_8>,Stride<_1,_1024>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L78)

<a id="type-75c7accb6ebc6f-341c94"></a> 坐标到存储偏移的映射 `Layout_K_INTER_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<0,4,3>, smem_ptr_flag, Layout<Shape<_8, _128>,Stride< _128,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L81)

<a id="type-75c7accb6ebc6f-bcd23c"></a> 坐标到存储偏移的映射 `Layout_K_SW32_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<1,4,3>, smem_ptr_flag, Layout<Shape<_8, _256>,Stride< _256,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L82)

<a id="type-75c7accb6ebc6f-2092b7"></a> 坐标到存储偏移的映射 `Layout_K_SW64_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<2,4,3>, smem_ptr_flag, Layout<Shape<_8, _512>,Stride< _512,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L83)

<a id="type-75c7accb6ebc6f-9fa665"></a> 坐标到存储偏移的映射 `Layout_K_SW128_Atom_Bits` 在此特化采用 `ComposedLayout<Swizzle<3,4,3>, smem_ptr_flag, Layout<Shape<_8,_1024>,Stride<_1024,_1>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L84)

<a id="type-75c7accb6ebc6f-09453e"></a> 坐标到存储偏移的映射 `Layout_MN_INTER_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_INTER_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L88)

<a id="type-75c7accb6ebc6f-31896f"></a> 坐标到存储偏移的映射 `Layout_MN_SW32_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW32_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L90)

<a id="type-75c7accb6ebc6f-6abab2"></a> 坐标到存储偏移的映射 `Layout_MN_SW64_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW64_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L92)

<a id="type-75c7accb6ebc6f-9ca00a"></a> 坐标到存储偏移的映射 `Layout_MN_SW128_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_MN_SW128_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L94)

<a id="type-75c7accb6ebc6f-16d24a"></a> 坐标到存储偏移的映射 `Layout_K_INTER_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_INTER_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L98)

<a id="type-75c7accb6ebc6f-f1b404"></a> 坐标到存储偏移的映射 `Layout_K_SW32_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW32_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L100)

<a id="type-75c7accb6ebc6f-cfd1e3"></a> 坐标到存储偏移的映射 `Layout_K_SW64_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW64_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L102)

<a id="type-75c7accb6ebc6f-fa6055"></a> 坐标到存储偏移的映射 `Layout_K_SW128_Atom` 在此特化采用 `decltype(upcast<sizeof_bits<Type>::value>(Layout_K_SW128_Atom_Bits{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L104)

<a id="type-75c7accb6ebc6f-f0c89a"></a> 坐标到存储偏移的映射 `Layout_INTER_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_INTER_Atom<Type>, Layout_K_INTER_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L108)

<a id="type-75c7accb6ebc6f-177a32"></a> 坐标到存储偏移的映射 `Layout_SW32_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW32_Atom<Type>, Layout_K_SW32_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L112)

<a id="type-75c7accb6ebc6f-f503e2"></a> 坐标到存储偏移的映射 `Layout_SW64_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW64_Atom<Type>, Layout_K_SW64_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L116)

<a id="type-75c7accb6ebc6f-2913f0"></a> 坐标到存储偏移的映射 `Layout_SW128_Atom` 在此特化采用 `typename conditional<tnsp == Major::MN, Layout_MN_SW128_Atom<Type>, Layout_K_SW128_Atom<Type>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L120)

<a id="type-146f56e771f9a9"></a> **`SM90`**。

<a id="type-146f56e771f9a9-5f3a02"></a> 坐标到存储偏移的映射 `Layout_INTER_SpAtom` 在此特化采用 `typename conditional<tnsp == GMMA::Major::MN, Layout_MN_INTER_SpAtom<Type,S>, Layout_K_INTER_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L82)

<a id="type-146f56e771f9a9-4fd5bd"></a> 坐标到存储偏移的映射 `Layout_SW32_SpAtom` 在此特化采用 `typename conditional<tnsp == GMMA::Major::MN, Layout_MN_SW32_SpAtom<Type,S>, Layout_K_SW32_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L86)

<a id="type-146f56e771f9a9-86a3b3"></a> 坐标到存储偏移的映射 `Layout_SW64_SpAtom` 在此特化采用 `typename conditional<tnsp == GMMA::Major::MN, Layout_MN_SW64_SpAtom<Type,S>, Layout_K_SW64_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L90)

<a id="type-146f56e771f9a9-f24be4"></a> 坐标到存储偏移的映射 `Layout_SW128_SpAtom` 在此特化采用 `typename conditional<tnsp == GMMA::Major::MN, Layout_MN_SW128_SpAtom<Type,S>, Layout_K_SW128_SpAtom<Type,S>>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L94)

<a id="type-146f56e771f9a9-92bbca"></a> `ELayout_64x64` 的坐标映射在该实例绑定为 `Layout<Shape <Shape <_2, _2,_8, _4>, Shape <_32>>, Stride<Stride<_8,_2048,_1,_16>, Stride<_64>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L131)

<a id="type-146f56e771f9a9-6952ab"></a> `ELayout_64x32` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _2,_2,_8, _4>, Shape <_16,_2>>, Stride<Stride<_1024,_0,_1,_16>, Stride<_64,_8>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L134)

<a id="type-146f56e771f9a9-306156"></a> `ELayout_64x16` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _2,_2,_8, _4>, Shape < _8,_2>>, Stride<Stride<_512,_0,_1,_16>, Stride<_64,_8>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_sparse.hpp#L137)

<a id="type-15d34504ee801a"></a> **`SM90`**。

<a id="type-15d34504ee801a-653cac"></a> 坐标到存储偏移的映射 `CLayout_64x24` 在此特化采用 `CLayout_64xN< 24>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L41)

<a id="type-15d34504ee801a-2739f0"></a> 坐标到存储偏移的映射 `CLayout_64x40` 在此特化采用 `CLayout_64xN< 40>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L42)

<a id="type-15d34504ee801a-1540fb"></a> 坐标到存储偏移的映射 `CLayout_64x48` 在此特化采用 `CLayout_64xN< 48>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L43)

<a id="type-15d34504ee801a-07a3b8"></a> 坐标到存储偏移的映射 `CLayout_64x56` 在此特化采用 `CLayout_64xN< 56>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L44)

<a id="type-15d34504ee801a-dad7c7"></a> 坐标到存储偏移的映射 `CLayout_64x72` 在此特化采用 `CLayout_64xN< 72>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L45)

<a id="type-15d34504ee801a-f0137a"></a> 坐标到存储偏移的映射 `CLayout_64x80` 在此特化采用 `CLayout_64xN< 80>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L46)

<a id="type-15d34504ee801a-5c8497"></a> 坐标到存储偏移的映射 `CLayout_64x88` 在此特化采用 `CLayout_64xN< 88>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L47)

<a id="type-15d34504ee801a-d36a87"></a> 坐标到存储偏移的映射 `CLayout_64x104` 在此特化采用 `CLayout_64xN<104>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L48)

<a id="type-15d34504ee801a-c745c4"></a> 坐标到存储偏移的映射 `CLayout_64x112` 在此特化采用 `CLayout_64xN<112>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L49)

<a id="type-15d34504ee801a-b213ca"></a> 坐标到存储偏移的映射 `CLayout_64x120` 在此特化采用 `CLayout_64xN<120>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L50)

<a id="type-15d34504ee801a-c43f71"></a> 坐标到存储偏移的映射 `CLayout_64x136` 在此特化采用 `CLayout_64xN<136>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L51)

<a id="type-15d34504ee801a-aac349"></a> 坐标到存储偏移的映射 `CLayout_64x144` 在此特化采用 `CLayout_64xN<144>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L52)

<a id="type-15d34504ee801a-6164a6"></a> 坐标到存储偏移的映射 `CLayout_64x152` 在此特化采用 `CLayout_64xN<152>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L53)

<a id="type-15d34504ee801a-3509f5"></a> 坐标到存储偏移的映射 `CLayout_64x160` 在此特化采用 `CLayout_64xN<160>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L54)

<a id="type-15d34504ee801a-25090a"></a> 坐标到存储偏移的映射 `CLayout_64x168` 在此特化采用 `CLayout_64xN<168>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L55)

<a id="type-15d34504ee801a-f685d1"></a> 坐标到存储偏移的映射 `CLayout_64x176` 在此特化采用 `CLayout_64xN<176>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L56)

<a id="type-15d34504ee801a-5a2aa1"></a> 坐标到存储偏移的映射 `CLayout_64x184` 在此特化采用 `CLayout_64xN<184>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L57)

<a id="type-15d34504ee801a-bc2496"></a> 坐标到存储偏移的映射 `CLayout_64x200` 在此特化采用 `CLayout_64xN<200>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L58)

<a id="type-15d34504ee801a-648bbc"></a> 坐标到存储偏移的映射 `CLayout_64x208` 在此特化采用 `CLayout_64xN<208>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L59)

<a id="type-15d34504ee801a-951930"></a> 坐标到存储偏移的映射 `CLayout_64x216` 在此特化采用 `CLayout_64xN<216>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L60)

<a id="type-15d34504ee801a-13f7ce"></a> 坐标到存储偏移的映射 `CLayout_64x224` 在此特化采用 `CLayout_64xN<224>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L61)

<a id="type-15d34504ee801a-e01999"></a> 坐标到存储偏移的映射 `CLayout_64x232` 在此特化采用 `CLayout_64xN<232>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L62)

<a id="type-15d34504ee801a-dfdd24"></a> 坐标到存储偏移的映射 `CLayout_64x240` 在此特化采用 `CLayout_64xN<240>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L63)

<a id="type-15d34504ee801a-c2900d"></a> 坐标到存储偏移的映射 `CLayout_64x248` 在此特化采用 `CLayout_64xN<248>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma_ext.hpp#L64)

<a id="type-493a49e3ea0481"></a> **`TC`**。

<a id="type-493a49e3ea0481-d660a2"></a> `CLayout_64xN` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _4,_8, _4>,Shape < _2,_2,Int<N/8>>>, Stride<Stride<_128,_1,_16>,Stride<_64,_8, _512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L434)

<a id="type-493a49e3ea0481-f4a787"></a> 坐标到存储偏移的映射 `CLayout_64x8` 在此特化采用 `CLayout_64xN< 8>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L437)

<a id="type-493a49e3ea0481-356eb0"></a> 坐标到存储偏移的映射 `CLayout_64x16` 在此特化采用 `CLayout_64xN< 16>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L438)

<a id="type-493a49e3ea0481-e3a662"></a> 坐标到存储偏移的映射 `CLayout_64x32` 在此特化采用 `CLayout_64xN< 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L439)

<a id="type-493a49e3ea0481-36201f"></a> 坐标到存储偏移的映射 `CLayout_64x64` 在此特化采用 `CLayout_64xN< 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L440)

<a id="type-493a49e3ea0481-603c40"></a> 坐标到存储偏移的映射 `CLayout_64x96` 在此特化采用 `CLayout_64xN< 96>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L441)

<a id="type-493a49e3ea0481-be4cc5"></a> 坐标到存储偏移的映射 `CLayout_64x128` 在此特化采用 `CLayout_64xN<128>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L442)

<a id="type-493a49e3ea0481-421180"></a> 坐标到存储偏移的映射 `CLayout_64x192` 在此特化采用 `CLayout_64xN<192>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L443)

<a id="type-493a49e3ea0481-c46041"></a> 坐标到存储偏移的映射 `CLayout_64x256` 在此特化采用 `CLayout_64xN<256>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L444)

<a id="type-493a49e3ea0481-0fcefd"></a> `ALayout_64x8` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _4,_8, _4>,Shape < _2, _2>>, Stride<Stride< _64,_1,_16>,Stride< _8,_256>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L447)

<a id="type-493a49e3ea0481-d08980"></a> `ALayout_64x16` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _4,_8, _4>,Shape < _2,_2, _2>>, Stride<Stride<_128,_1,_16>,Stride<_64,_8,_512>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L451)

<a id="type-493a49e3ea0481-d63ac2"></a> `ALayout_64x32` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _4,_8, _4>,Shape < _4,_2, _2>>, Stride<Stride<_256,_1,_16>,Stride<_64,_8,_1024>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L455)

<a id="type-493a49e3ea0481-fe2a8b"></a> `ALayout_64x64` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _4,_8, _4>,Shape < _8,_2, _2>>, Stride<Stride<_512,_1,_16>,Stride<_64,_8,_2048>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L459)

<a id="type-493a49e3ea0481-7adfec"></a> `ABLayout` 的坐标映射在该实例绑定为 `Layout<Shape <_128,Shape <Int<M>,Int<K>>>, Stride< _0,Stride< _1,Int<M>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/atom/mma_traits_sm90_gmma.hpp#L464)

[返回SM90 mma 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-2a596255a)
