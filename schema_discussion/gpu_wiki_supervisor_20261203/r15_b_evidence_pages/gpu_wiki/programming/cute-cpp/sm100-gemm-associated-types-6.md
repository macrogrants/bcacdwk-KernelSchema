# SM100 gemm · 构建器与关联类型（6）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-84b576a15e899c"></a> **`MMA_Traits<SM100_MMA_MXF4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-84b576a15e899c-87241a"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (N == 192 ? 256 : N), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2653)

<a id="type-94f08d044139d1"></a> **`MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-94f08d044139d1-97f7a0"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3500)

<a id="type-a68baac31c474c"></a> **`MMA_Traits<SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-a68baac31c474c-9ad701"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (N == 192 ? 256 : N), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2563)

<a id="type-3644f648f904fb"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-3644f648f904fb-68534c"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3308)

<a id="type-d6e6864e6c90c7"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-d6e6864e6c90c7-18ba7c"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (N == 192 ? 256 : N), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2470)

<a id="type-8d146344f2d25f"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-8d146344f2d25f-468298"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2734)

<a id="type-aa2026cbfd4285"></a> **`MMA_Traits<SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, N, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-aa2026cbfd4285-f25274"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS<a_type, b_type, c_type, sf_type, M, (N == 192 ? 256 : N), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L2173)

<a id="type-30aedaacadba47"></a> **`MMA_Traits<SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-30aedaacadba47-c6ced5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L4020)

<a id="type-0c9b3c4986befd"></a> **`MMA_Traits<SM103::SM103_MXF4_ULTRA_SS_VS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-0c9b3c4986befd-97f7a0"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3972)

<a id="type-f6b58754f8e29f"></a> **`Params`**。

<a id="type-f6b58754f8e29f-d48ecd"></a> 问题形状类型 `ProblemShapeMNKL` 在此特化采用 `decltype(CollectiveMainloop::get_problem_shape_MNKL(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L204)

<a id="type-f66bb3856084e6"></a> **`Params`**。

<a id="type-f66bb3856084e6-d48ecd"></a> 问题形状类型 `ProblemShapeMNKL` 在此特化采用 `decltype(CollectiveMainloop::get_problem_shape_MNKL(ProblemShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L204)

<a id="type-75d19a0327cdbd"></a> **`Params`**。

<a id="type-75d19a0327cdbd-d48ecd"></a> 问题形状类型 `ProblemShapeMNKL` 在此特化采用 `decltype(CollectiveMainloop::get_problem_shape_MNKL(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L203)

<a id="type-6105dd33bd80b4"></a> **`Params`**。

<a id="type-6105dd33bd80b4-d48ecd"></a> 问题形状类型 `ProblemShapeMNKL` 在此特化采用 `decltype(CollectiveMainloop::get_problem_shape_MNKL(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L213)

<a id="type-2b4259747c87fe"></a> **`Params`**。

<a id="type-2b4259747c87fe-d48ecd"></a> 问题形状类型 `ProblemShapeMNKL` 在此特化采用 `decltype(CollectiveMainloop::get_problem_shape_MNKL(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L203)

<a id="type-888f8c783d4f82"></a> **`Params`**。

<a id="type-888f8c783d4f82-d48ecd"></a> 问题形状类型 `ProblemShapeMNKL` 在此特化采用 `decltype(CollectiveMainloop::get_problem_shape_MNKL(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L204)

<a id="type-2136a52c34c160"></a> **`PersistentTileSchedulerSm100`**。

<a id="type-2136a52c34c160-82caab"></a> 任务分发或静态调度 `UnderlyingTileScheduler` 在此特化采用 `PersistentTileSchedulerSm90`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L63)

<a id="type-c7eb099b66611d"></a> **`PersistentTileSchedulerSm100`**。

<a id="type-c7eb099b66611d-82caab"></a> 任务分发或静态调度 `UnderlyingTileScheduler` 在此特化采用 `PersistentTileSchedulerSm90`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L62)

<a id="type-8179d5ac2d10aa"></a> **`PersistentTileSchedulerSm100`**。

<a id="type-8179d5ac2d10aa-82caab"></a> 任务分发或静态调度 `UnderlyingTileScheduler` 在此特化采用 `PersistentTileSchedulerSm90`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L62)

<a id="type-b3d31de141b2fa"></a> **`PersistentTileSchedulerSm100`**。

<a id="type-b3d31de141b2fa-82caab"></a> 任务分发或静态调度 `UnderlyingTileScheduler` 在此特化采用 `PersistentTileSchedulerSm90`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L61)

<a id="type-78babdc3492688"></a> **`PersistentTileSchedulerSm100`**。

<a id="type-78babdc3492688-82caab"></a> 任务分发或静态调度 `UnderlyingTileScheduler` 在此特化采用 `PersistentTileSchedulerSm90`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L62)

<a id="type-f8f4b3f8513866"></a> **`PersistentTileSchedulerSm100StreamK`**。

<a id="type-f8f4b3f8513866-32766d"></a> 任务分发或静态调度 `UnderlyingStreamKScheduler` 在此特化采用 `PersistentTileSchedulerSm90StreamK<TileShape, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L54)

<a id="type-f8f4b3f8513866-6f9d03"></a> tile 的表示 `InternalWorkTileInfo` 随 `UnderlyingScheduler` 的关联类型 `WorkTileInfo` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L55)

<a id="type-1f841aeaeaeca8"></a> **`PersistentTileSchedulerSm100StreamK`**。

<a id="type-1f841aeaeaeca8-32766d"></a> 任务分发或静态调度 `UnderlyingStreamKScheduler` 在此特化采用 `PersistentTileSchedulerSm90StreamK<TileShape, ClusterShape>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L54)

<a id="type-1f841aeaeaeca8-6f9d03"></a> tile 的表示 `InternalWorkTileInfo` 随 `UnderlyingScheduler` 的关联类型 `WorkTileInfo` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L55)

<a id="type-d8352f89f7a1e8"></a> **`PersistentTileSchedulerSm100StreamK`**。

<a id="type-d8352f89f7a1e8-32766d"></a> 任务分发或静态调度 `UnderlyingStreamKScheduler` 在此特化采用 `PersistentTileSchedulerSm90StreamK<TileShape, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L52)

<a id="type-d8352f89f7a1e8-6f9d03"></a> tile 的表示 `InternalWorkTileInfo` 随 `UnderlyingScheduler` 的关联类型 `WorkTileInfo` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L53)

<a id="type-d1d755e5500ae7"></a> **`PersistentTileSchedulerSm100StreamK`**。

<a id="type-d1d755e5500ae7-32766d"></a> 任务分发或静态调度 `UnderlyingStreamKScheduler` 在此特化采用 `PersistentTileSchedulerSm90StreamK<TileShape, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L52)

<a id="type-d1d755e5500ae7-6f9d03"></a> tile 的表示 `InternalWorkTileInfo` 随 `UnderlyingScheduler` 的关联类型 `WorkTileInfo` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L53)

<a id="type-72fad08732cc16"></a> **`PersistentTileSchedulerSm100StreamK`**。

<a id="type-72fad08732cc16-32766d"></a> 任务分发或静态调度 `UnderlyingStreamKScheduler` 在此特化采用 `PersistentTileSchedulerSm90StreamK<TileShape, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L54)

<a id="type-72fad08732cc16-6f9d03"></a> tile 的表示 `InternalWorkTileInfo` 随 `UnderlyingScheduler` 的关联类型 `WorkTileInfo` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L55)

<a id="type-6477471b12dbde"></a> **`PersistentTileSchedulerSm100StreamK`**。

<a id="type-6477471b12dbde-32766d"></a> 任务分发或静态调度 `UnderlyingStreamKScheduler` 在此特化采用 `PersistentTileSchedulerSm90StreamK<TileShape, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L54)

<a id="type-6477471b12dbde-6f9d03"></a> tile 的表示 `InternalWorkTileInfo` 随 `UnderlyingScheduler` 的关联类型 `WorkTileInfo` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L55)

<a id="type-adf39da9631a78"></a> **`PipelineCLCFetchAsyncSharedStorage`**。

<a id="type-adf39da9631a78-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L913)

<a id="type-adf39da9631a78-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L914)

<a id="type-25d8232f5e00b9"></a> **`PipelineCLCFetchAsyncSharedStorage`**。

<a id="type-25d8232f5e00b9-3d2e2a"></a> 同步对象 `FullBarrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L850)

<a id="type-25d8232f5e00b9-f51d66"></a> 同步对象 `EmptyBarrier` 在此特化采用 `arch::ClusterBarrier`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L851)

<a id="type-52817ebc141f35"></a> **`PipelineDetail`**。

<a id="type-52817ebc141f35-aa07f6"></a> 生产消费流水结构 `PipelineCLCFetchAsyncPipelineState` 在此特化采用 `PipelineState<Stages_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L909)

<a id="type-48cffa46362e3e"></a> **`PipelineDetail`**。

<a id="type-48cffa46362e3e-aa07f6"></a> 生产消费流水结构 `PipelineCLCFetchAsyncPipelineState` 在此特化采用 `PipelineState<Stages_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L846)

<a id="type-d4e5458521d214"></a> **`RuntimeMixedInputBlockwiseScaleConfig`**。

<a id="type-d4e5458521d214-807f09"></a> `ShapeScale` 的形状在该实例绑定为 `Shape<Shape<int32_t, int32_t>, Shape<int32_t, int32_t>, int32_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L135)

<a id="type-d4e5458521d214-c04397"></a> 坐标步长 `StrideScale` 在此特化采用 `conditional_t<majorScale == UMMA::Major::MN, Stride<Stride<_0,_1>,Stride<_0,int32_t>, int32_t>, Stride<Stride<_0,int32_t>,Stride<_0,_1>, int32_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L137)

<a id="type-d4e5458521d214-07938b"></a> `LayoutScale` 的坐标映射在该实例绑定为 `Layout<ShapeScale, StrideScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_mixed_dtype_blockwise_layout.hpp#L141)

<a id="type-bb5224efd16d22"></a> **`SM100_MMA_MXF4NVF4_2x1SM_SS_SPARSE`**。

<a id="type-bb5224efd16d22-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1579)

<a id="type-bb5224efd16d22-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1580)

<a id="type-2fb8887a6253ed"></a> **`SM100_MMA_MXF4NVF4_SS_SPARSE`**。

<a id="type-2fb8887a6253ed-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1438)

<a id="type-2fb8887a6253ed-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1439)

<a id="type-fc4264cadd3dc7"></a> **`SM100_MMA_MXF4_2x1SM_SS`**。

<a id="type-fc4264cadd3dc7-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L1032)

<a id="type-fc4264cadd3dc7-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L1033)

<a id="type-aaa8c0f904bd7f"></a> **`SM100_MMA_MXF4_2x1SM_SS`**。

<a id="type-aaa8c0f904bd7f-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1510)

<a id="type-aaa8c0f904bd7f-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1511)

<a id="type-10950a9f1bd848"></a> **`SM100_MMA_MXF4_SS`**。

<a id="type-10950a9f1bd848-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L967)

<a id="type-10950a9f1bd848-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L968)

<a id="type-e9893b17ee0b7e"></a> **`SM100_MMA_MXF4_SS`**。

<a id="type-e9893b17ee0b7e-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1368)

<a id="type-e9893b17ee0b7e-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1369)

<a id="type-0fa71ea739cef7"></a> **`SM100_MMA_MXF8F6F4_SS`**。

<a id="type-0fa71ea739cef7-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L764)

<a id="type-0fa71ea739cef7-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/arch/mma_sm100_umma.hpp#L765)

<a id="type-921337d3bd3cf8"></a> **`SM100_MMA_MXF8F6F4_SS`**。

<a id="type-921337d3bd3cf8-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L999)

<a id="type-921337d3bd3cf8-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1000)

<a id="type-e6efadcc628a6d"></a> **`SM100_MMA_MXF8F6F4_SS_SPARSE`**。

<a id="type-e6efadcc628a6d-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1169)

<a id="type-e6efadcc628a6d-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1170)

<a id="type-f5efb30aa7be04"></a> **`SM103_MXF4_ULTRA_2x1SM_SS_VS`**。

<a id="type-f5efb30aa7be04-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1722)

<a id="type-f5efb30aa7be04-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1723)

<a id="type-45f147c480d36f"></a> **`SM103_MXF4_ULTRA_SS_VS`**。

<a id="type-45f147c480d36f-3ee25d"></a> `SFARegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1653)

<a id="type-45f147c480d36f-584c13"></a> `SFBRegisters` 需要 1 份 `uint32_t`，即该操作数接口的数组长度。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/arch/mma_sm100_umma.hpp#L1654)

<a id="type-4fbc1036ac26d9"></a> **`SMTypeAdapter`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-4fbc1036ac26d9-ed9aed"></a> 元素或操作数表示 `OutElementType` 在此特化采用 `flashinfer::cutlass_dtype<T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L103)

<a id="type-4fbc1036ac26d9-f742b7"></a> `CTAShape` 的形状在该实例绑定为 `Shape<Int<CTA_M_>, Int<CTA_N_>, Int<CTA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L104)

<a id="type-4fbc1036ac26d9-59eaf4"></a> 元素或操作数表示 `ElementType` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L107)

<a id="type-4fbc1036ac26d9-35140b"></a> 回写路径 `EpilogueTileType` 在此特化采用 `std::conditional_t<CTA_M_ == 128 && CTA_N_ == 256 && CTA_K_ == 256, \ Shape<_128, _64>, \ epilogue::collective::EpilogueTileAuto>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L126)

<a id="type-4fbc1036ac26d9-68e71d"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `SMTypeAdapter<XSM_>::MainloopSchedule`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L130)

<a id="type-91f80a2956cc79"></a> **`SMTypeAdapter`**。条件 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。

<a id="type-91f80a2956cc79-ed9aed"></a> 元素或操作数表示 `OutElementType` 在此特化采用 `flashinfer::cutlass_dtype<T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L103)

<a id="type-91f80a2956cc79-f742b7"></a> `CTAShape` 的形状在该实例绑定为 `Shape<Int<CTA_M_>, Int<CTA_N_>, Int<CTA_K_>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L104)

<a id="type-91f80a2956cc79-1e26d5"></a> 元素或操作数表示 `ElementType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L107)

<a id="type-91f80a2956cc79-35140b"></a> 回写路径 `EpilogueTileType` 在此特化采用 `std::conditional_t<CTA_M_ == 128 && CTA_N_ == 256 && CTA_K_ == 256, \ Shape<_128, _64>, \ epilogue::collective::EpilogueTileAuto>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L126)

<a id="type-91f80a2956cc79-68e71d"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `SMTypeAdapter<XSM_>::MainloopSchedule`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L130)

<a id="type-0f72b77ca42a4f"></a> **`SMTypeAdapter<_1SM>`**。

<a id="type-0f72b77ca42a4f-bdd0c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L56)

<a id="type-b557804e018de0"></a> **`SMTypeAdapter<_1SM>`**。

<a id="type-b557804e018de0-8d3de4"></a> `AtomThrShape` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L57)

<a id="type-b557804e018de0-6ff65b"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmNvf4Sm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L59)

<a id="type-03b8fa76a84145"></a> **`SMTypeAdapter<_1SM>`**。

<a id="type-03b8fa76a84145-bdd0c7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L58)

<a id="type-8f9fda6f57d189"></a> **`SMTypeAdapter<_1SM>`**。

<a id="type-8f9fda6f57d189-8d3de4"></a> `AtomThrShape` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L57)

<a id="type-8f9fda6f57d189-6f6992"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L59)

<a id="type-27a5bb7e826b54"></a> **`SMTypeAdapter<_2SM>`**。

<a id="type-27a5bb7e826b54-823ea7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/bf16_gemm_template_sm100.h#L63)

<a id="type-3411cbcd18d80b"></a> **`SMTypeAdapter<_2SM>`**。

<a id="type-3411cbcd18d80b-2a3505"></a> `AtomThrShape` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L65)

<a id="type-3411cbcd18d80b-db616e"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmNvf4Sm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L67)

<a id="type-bbee212b2ce35b"></a> **`SMTypeAdapter<_2SM>`**。

<a id="type-bbee212b2ce35b-823ea7"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L65)

<a id="type-1d2e0255a6e132"></a> **`SMTypeAdapter<_2SM>`**。

<a id="type-1d2e0255a6e132-2a3505"></a> `AtomThrShape` 的形状在该实例绑定为 2×1×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L65)

<a id="type-1d2e0255a6e132-44c83f"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmMxf8f6f4Sm100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L67)

<a id="type-70e784484b7f23"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-70e784484b7f23-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L202)

<a id="type-70e784484b7f23-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L204)

<a id="type-c1c2977a166e02"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-c1c2977a166e02-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L191)

<a id="type-c1c2977a166e02-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L193)

<a id="type-c1c2977a166e02-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L195)

<a id="type-0e597d3d35ea82"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-0e597d3d35ea82-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L191)

<a id="type-0e597d3d35ea82-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L193)

<a id="type-6657ba725344ca"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-6657ba725344ca-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L191)

<a id="type-6657ba725344ca-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L193)

<a id="type-0e9cc877efc685"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-0e9cc877efc685-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L177)

<a id="type-0e9cc877efc685-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L179)

<a id="type-42efbe8afe80ad"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-42efbe8afe80ad-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L165)

<a id="type-42efbe8afe80ad-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L168)

<a id="type-e39635b17f1277"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-e39635b17f1277-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L180)

<a id="type-e39635b17f1277-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L182)

<a id="type-bc938f88b98316"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-bc938f88b98316-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L191)

<a id="type-bc938f88b98316-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L193)

<a id="type-2775172cf7176e"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-2775172cf7176e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L202)

<a id="type-2775172cf7176e-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L204)

<a id="type-5f0b3094234856"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-5f0b3094234856-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L164)

<a id="type-5f0b3094234856-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L166)

<a id="type-5f0b3094234856-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L168)

<a id="type-8b8c62c653c64d"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-8b8c62c653c64d-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L184)

<a id="type-8b8c62c653c64d-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L186)

<a id="type-8b8c62c653c64d-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L188)

<a id="type-b80f2573b196b3"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-b80f2573b196b3-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L190)

<a id="type-b80f2573b196b3-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L192)

<a id="type-8c763b18e74e82"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-8c763b18e74e82-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L164)

<a id="type-8c763b18e74e82-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L166)

<a id="type-8c763b18e74e82-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L168)

<a id="type-6ea9192900bd8c"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-6ea9192900bd8c-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L184)

<a id="type-6ea9192900bd8c-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L186)

<a id="type-6ea9192900bd8c-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L188)

<a id="type-ff36dfcb2c980e"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-ff36dfcb2c980e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L177)

<a id="type-ff36dfcb2c980e-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L179)

<a id="type-b21e2d32d48c08"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-b21e2d32d48c08-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L177)

<a id="type-b21e2d32d48c08-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L179)

<a id="type-582099f4372b13"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-582099f4372b13-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L164)

<a id="type-582099f4372b13-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L166)

<a id="type-582099f4372b13-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L168)

<a id="type-2d6c70228d342e"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-2d6c70228d342e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L202)

<a id="type-2d6c70228d342e-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L204)

<a id="type-09465b99b6596e"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-09465b99b6596e-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L191)

<a id="type-09465b99b6596e-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L193)

<a id="type-09465b99b6596e-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L195)

<a id="type-e0aae6c57f8d0a"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-e0aae6c57f8d0a-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L165)

<a id="type-e0aae6c57f8d0a-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L168)

<a id="type-b09f20f967bf79"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-b09f20f967bf79-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L184)

<a id="type-b09f20f967bf79-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L186)

<a id="type-127d2e24328e49"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-127d2e24328e49-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L191)

<a id="type-127d2e24328e49-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L193)

<a id="type-faa77bf2d01609"></a> **`SharedStorage::PipelineStorage`**。

<a id="type-faa77bf2d01609-9cf963"></a> 主循环路径 `MainloopPipelineStorage` 随 `CollectiveMainloop` 的关联类型 `PipelineStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L190)

<a id="type-faa77bf2d01609-2f57da"></a> 同步对象 `LoadOrderBarrierStorage` 随 `LoadOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L192)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
