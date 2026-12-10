# SM100 collective · 构建器与关联类型（5）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-f83026d4bb8b21"></a> **`SharedStorage`**。

<a id="type-f83026d4bb8b21-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L295)

<a id="type-4413de128cfc27"></a> **`SharedStorage`**。

<a id="type-4413de128cfc27-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L282)

<a id="type-9148d8a416f915"></a> **`SharedStorage`**。

<a id="type-9148d8a416f915-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L303)

<a id="type-bd64c9b18087b6"></a> **`SharedStorage`**。

<a id="type-bd64c9b18087b6-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L227)

<a id="type-c2c3a5e61cde03"></a> **`SharedStorage`**。

<a id="type-c2c3a5e61cde03-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L306)

<a id="type-abe93acf682fcc"></a> **`SharedStorage`**。

<a id="type-abe93acf682fcc-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L282)

<a id="type-97684eba1ed791"></a> **`SharedStorage`**。

<a id="type-97684eba1ed791-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L295)

<a id="type-95d3b16868d321"></a> **`SharedStorage`**。

<a id="type-95d3b16868d321-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_blockwise_scaling.hpp#L298)

<a id="type-05402b1d57a3a4"></a> **`SharedStorage`**。

<a id="type-05402b1d57a3a4-a09a94"></a> 生产消费流水结构 `AccumulatorPipelineStorage` 随 `AccumulatorPipeline` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L303)

<a id="type-f9fedb168a17d8"></a> **`SharedStorage`**。

<a id="type-f9fedb168a17d8-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L282)

<a id="type-76f424df7f99eb"></a> **`SharedStorage`**。

<a id="type-76f424df7f99eb-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L230)

<a id="type-7a1a4e44793658"></a> **`SharedStorage`**。

<a id="type-7a1a4e44793658-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L227)

<a id="type-6a4c0e400aadf7"></a> **`SharedStorage`**。

<a id="type-6a4c0e400aadf7-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L285)

<a id="type-3ab1881446b493"></a> **`SharedStorage`**。

<a id="type-3ab1881446b493-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L227)

<a id="type-87b5a6cf8bac09"></a> **`SharedStorage`**。

<a id="type-87b5a6cf8bac09-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_mixed_tma_cpasync_warpspecialized.hpp#L227)

<a id="type-3951bca7ccff1f"></a> **`SharedStorage`**。

<a id="type-3951bca7ccff1f-1626e3"></a> 生产消费流水结构 `PipelineStorageCpAsync` 随 `MainloopPipelineCpAsync` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_mixed_tma_cpasync_warpspecialized.hpp#L283)

<a id="type-b9dbbaeb6e2ff8"></a> **`Sm100CollectiveMmaPlanarComplexTiledMmaType`**。

<a id="type-b9dbbaeb6e2ff8-24d9df"></a> 矩阵乘加路径 `TiledMmaAPosAtom` 在此特化采用 `TiledMmaAPos_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L59)

<a id="type-b9dbbaeb6e2ff8-c067e8"></a> 矩阵乘加路径 `TiledMmaANegAtom` 在此特化采用 `TiledMmaANeg_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L60)

<a id="type-bdb9538b36230b"></a> **`Sm100CollectiveMmaPlanarComplexTiledMmaType`**。

<a id="type-bdb9538b36230b-24d9df"></a> 矩阵乘加路径 `TiledMmaAPosAtom` 在此特化采用 `TiledMmaAPos_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L59)

<a id="type-bdb9538b36230b-c067e8"></a> 矩阵乘加路径 `TiledMmaANegAtom` 在此特化采用 `TiledMmaANeg_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L60)

<a id="type-c4a17ab0f81880"></a> **`Sm100FmhaFwdMainloopTmaWarpspecialized`**。

<a id="type-c4a17ab0f81880-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L79)

<a id="type-c4a17ab0f81880-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L80)

<a id="type-c4a17ab0f81880-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L86)

<a id="type-c4a17ab0f81880-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L88)

<a id="type-c4a17ab0f81880-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L107)

<a id="type-c4a17ab0f81880-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L108)

<a id="type-c4a17ab0f81880-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L109)

<a id="type-c4a17ab0f81880-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L170)

<a id="type-c88b9f5eddb7bf"></a> **`Sm100FmhaFwdMainloopTmaWarpspecialized`**。

<a id="type-c88b9f5eddb7bf-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L79)

<a id="type-c88b9f5eddb7bf-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L80)

<a id="type-c88b9f5eddb7bf-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L86)

<a id="type-c88b9f5eddb7bf-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L88)

<a id="type-c88b9f5eddb7bf-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L107)

<a id="type-c88b9f5eddb7bf-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L108)

<a id="type-c88b9f5eddb7bf-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L109)

<a id="type-c88b9f5eddb7bf-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L170)

<a id="type-2728bc1f5794d6"></a> **`Sm100FmhaFwdMainloopTmaWarpspecialized`**。

<a id="type-2728bc1f5794d6-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L79)

<a id="type-2728bc1f5794d6-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L80)

<a id="type-2728bc1f5794d6-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L86)

<a id="type-2728bc1f5794d6-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L88)

<a id="type-2728bc1f5794d6-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L107)

<a id="type-2728bc1f5794d6-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L108)

<a id="type-2728bc1f5794d6-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L109)

<a id="type-2728bc1f5794d6-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L170)

<a id="type-d9eca84c519b70"></a> **`Sm100FmhaFwdMainloopTmaWarpspecialized`**。

<a id="type-d9eca84c519b70-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L77)

<a id="type-d9eca84c519b70-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L78)

<a id="type-d9eca84c519b70-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L84)

<a id="type-d9eca84c519b70-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L86)

<a id="type-d9eca84c519b70-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L105)

<a id="type-d9eca84c519b70-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L106)

<a id="type-d9eca84c519b70-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L107)

<a id="type-d9eca84c519b70-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L166)

<a id="type-0a5ab99dadbc1f"></a> **`Sm100FmhaFwdMainloopTmaWarpspecialized`**。

<a id="type-0a5ab99dadbc1f-f2ef33"></a> tile 几何 `TileShape` 在此特化采用 `decltype(select<0, 1>(TileShapeQK_{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L58)

<a id="type-0a5ab99dadbc1f-697a12"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShapeQK_{}, ThreadShape{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L59)

<a id="type-0a5ab99dadbc1f-bb2468"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(shape_div(TileShapePV_{}, ThreadShape{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L60)

<a id="type-0a5ab99dadbc1f-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L72)

<a id="type-0a5ab99dadbc1f-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L73)

<a id="type-0a5ab99dadbc1f-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L92)

<a id="type-0a5ab99dadbc1f-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L94)

<a id="type-0a5ab99dadbc1f-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L96)

<a id="type-0a5ab99dadbc1f-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/blackwell/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L148)

<a id="type-ae5aaedc17147b"></a> **`Sm100FmhaFwdMainloopTmaWarpspecialized`**。

<a id="type-ae5aaedc17147b-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L79)

<a id="type-ae5aaedc17147b-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L80)

<a id="type-ae5aaedc17147b-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L86)

<a id="type-ae5aaedc17147b-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L88)

<a id="type-ae5aaedc17147b-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L107)

<a id="type-ae5aaedc17147b-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L108)

<a id="type-ae5aaedc17147b-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L109)

<a id="type-ae5aaedc17147b-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_fwd_mainloop_tma_warpspecialized.hpp#L170)

<a id="type-5331bfcad81d92"></a> **`Sm100FmhaGenMainloopWarpspecialized`**。

<a id="type-5331bfcad81d92-36564e"></a> 坐标步长 `StrideQOrig` 在此特化采用 `StrideQ_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L75)

<a id="type-5331bfcad81d92-b55907"></a> 坐标步长 `StrideQ` 在此特化采用 `decltype(replace<0>(StrideQ_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L76)

<a id="type-5331bfcad81d92-0c4bbc"></a> 坐标步长 `StrideCacheK` 在此特化采用 `StrideK_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L79)

<a id="type-5331bfcad81d92-51f960"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideV_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L80)

<a id="type-5331bfcad81d92-ae7a11"></a> 坐标步长 `StrideOOrig` 在此特化采用 `StrideO_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L83)

<a id="type-5331bfcad81d92-ecf4b6"></a> 坐标步长 `StrideO` 在此特化采用 `decltype(replace<0>(StrideO_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L84)

<a id="type-5331bfcad81d92-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L90)

<a id="type-5331bfcad81d92-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L91)

<a id="type-5331bfcad81d92-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L97)

<a id="type-5331bfcad81d92-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L99)

<a id="type-5331bfcad81d92-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L118)

<a id="type-5331bfcad81d92-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L119)

<a id="type-5331bfcad81d92-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L120)

<a id="type-5331bfcad81d92-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L179)

<a id="type-dcab88e8e9e102"></a> **`Sm100FmhaGenMainloopWarpspecialized`**。

<a id="type-dcab88e8e9e102-36564e"></a> 坐标步长 `StrideQOrig` 在此特化采用 `StrideQ_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L75)

<a id="type-dcab88e8e9e102-b55907"></a> 坐标步长 `StrideQ` 在此特化采用 `decltype(replace<0>(StrideQ_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L76)

<a id="type-dcab88e8e9e102-0c4bbc"></a> 坐标步长 `StrideCacheK` 在此特化采用 `StrideK_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L79)

<a id="type-dcab88e8e9e102-51f960"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideV_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L80)

<a id="type-dcab88e8e9e102-ae7a11"></a> 坐标步长 `StrideOOrig` 在此特化采用 `StrideO_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L83)

<a id="type-dcab88e8e9e102-ecf4b6"></a> 坐标步长 `StrideO` 在此特化采用 `decltype(replace<0>(StrideO_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L84)

<a id="type-dcab88e8e9e102-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L90)

<a id="type-dcab88e8e9e102-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L91)

<a id="type-dcab88e8e9e102-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L97)

<a id="type-dcab88e8e9e102-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L99)

<a id="type-dcab88e8e9e102-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L118)

<a id="type-dcab88e8e9e102-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L119)

<a id="type-dcab88e8e9e102-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L120)

<a id="type-dcab88e8e9e102-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L179)

<a id="type-27dd044c8381b6"></a> **`Sm100FmhaGenMainloopWarpspecialized`**。

<a id="type-27dd044c8381b6-36564e"></a> 坐标步长 `StrideQOrig` 在此特化采用 `StrideQ_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L75)

<a id="type-27dd044c8381b6-b55907"></a> 坐标步长 `StrideQ` 在此特化采用 `decltype(replace<0>(StrideQ_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L76)

<a id="type-27dd044c8381b6-0c4bbc"></a> 坐标步长 `StrideCacheK` 在此特化采用 `StrideK_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L79)

<a id="type-27dd044c8381b6-51f960"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideV_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L80)

<a id="type-27dd044c8381b6-ae7a11"></a> 坐标步长 `StrideOOrig` 在此特化采用 `StrideO_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L83)

<a id="type-27dd044c8381b6-ecf4b6"></a> 坐标步长 `StrideO` 在此特化采用 `decltype(replace<0>(StrideO_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L84)

<a id="type-27dd044c8381b6-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L90)

<a id="type-27dd044c8381b6-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L91)

<a id="type-27dd044c8381b6-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L97)

<a id="type-27dd044c8381b6-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L99)

<a id="type-27dd044c8381b6-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L118)

<a id="type-27dd044c8381b6-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L119)

<a id="type-27dd044c8381b6-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L120)

<a id="type-27dd044c8381b6-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L179)

<a id="type-52e574ac472a54"></a> **`Sm100FmhaGenMainloopWarpspecialized`**。

<a id="type-52e574ac472a54-36564e"></a> 坐标步长 `StrideQOrig` 在此特化采用 `StrideQ_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L75)

<a id="type-52e574ac472a54-b55907"></a> 坐标步长 `StrideQ` 在此特化采用 `decltype(replace<0>(StrideQ_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L76)

<a id="type-52e574ac472a54-0c4bbc"></a> 坐标步长 `StrideCacheK` 在此特化采用 `StrideK_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L79)

<a id="type-52e574ac472a54-51f960"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideV_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L80)

<a id="type-52e574ac472a54-ae7a11"></a> 坐标步长 `StrideOOrig` 在此特化采用 `StrideO_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L83)

<a id="type-52e574ac472a54-ecf4b6"></a> 坐标步长 `StrideO` 在此特化采用 `decltype(replace<0>(StrideO_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L84)

<a id="type-52e574ac472a54-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L90)

<a id="type-52e574ac472a54-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L91)

<a id="type-52e574ac472a54-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L97)

<a id="type-52e574ac472a54-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L99)

<a id="type-52e574ac472a54-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L118)

<a id="type-52e574ac472a54-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L119)

<a id="type-52e574ac472a54-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L120)

<a id="type-52e574ac472a54-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L179)

<a id="type-6d90968a50247f"></a> **`Sm100FmhaGenMainloopWarpspecialized`**。

<a id="type-6d90968a50247f-36564e"></a> 坐标步长 `StrideQOrig` 在此特化采用 `StrideQ_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L75)

<a id="type-6d90968a50247f-b55907"></a> 坐标步长 `StrideQ` 在此特化采用 `decltype(replace<0>(StrideQ_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L76)

<a id="type-6d90968a50247f-0c4bbc"></a> 坐标步长 `StrideCacheK` 在此特化采用 `StrideK_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L79)

<a id="type-6d90968a50247f-51f960"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideV_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L80)

<a id="type-6d90968a50247f-ae7a11"></a> 坐标步长 `StrideOOrig` 在此特化采用 `StrideO_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L83)

<a id="type-6d90968a50247f-ecf4b6"></a> 坐标步长 `StrideO` 在此特化采用 `decltype(replace<0>(StrideO_{}, 0))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L84)

<a id="type-6d90968a50247f-f35cbd"></a> 流水级 `StagesQ` 在此特化采用 `gemm::collective::StageCount<StageCountQ>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L90)

<a id="type-6d90968a50247f-de5e3d"></a> 流水级 `StagesKV` 在此特化采用 `gemm::collective::StageCount<StageCountKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L91)

<a id="type-6d90968a50247f-fd5fe6"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(TileShape{}, ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L97)

<a id="type-6d90968a50247f-5db64f"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(TileShapeQK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L99)

<a id="type-6d90968a50247f-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L118)

<a id="type-6d90968a50247f-30282f"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L119)

<a id="type-6d90968a50247f-44c4c1"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountKV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L120)

<a id="type-6d90968a50247f-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/collective/sm100_fmha_gen_mainloop_warpspecialized.hpp#L179)

<a id="type-95744885acae24"></a> **`Sm100FmhaLoadCpAsyncWarpspecialized`**。

<a id="type-95744885acae24-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L66)

<a id="type-95744885acae24-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L67)

<a id="type-a01bd293ad70af"></a> **`Sm100FmhaLoadCpAsyncWarpspecialized`**。

<a id="type-a01bd293ad70af-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L66)

<a id="type-a01bd293ad70af-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L67)

<a id="type-f7f1e51cbe120b"></a> **`Sm100FmhaLoadCpAsyncWarpspecialized`**。

<a id="type-f7f1e51cbe120b-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L66)

<a id="type-f7f1e51cbe120b-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/collective/sm100_fmha_load_cpasync_warpspecialized.hpp#L67)

<a id="type-f5b5bcb20aed51"></a> **`Sm100FmhaLoadTmaWarpspecialized`**。

<a id="type-f5b5bcb20aed51-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_load_tma_warpspecialized.hpp#L64)

<a id="type-f5b5bcb20aed51-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_load_tma_warpspecialized.hpp#L65)

<a id="type-87e760854ef087"></a> **`Sm100FmhaLoadTmaWarpspecialized`**。

<a id="type-87e760854ef087-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L64)

<a id="type-87e760854ef087-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L65)

<a id="type-9df09ba01934b9"></a> **`Sm100FmhaLoadTmaWarpspecialized`**。

<a id="type-9df09ba01934b9-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L64)

<a id="type-9df09ba01934b9-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L65)

<a id="type-61b5dc0c4c520f"></a> **`Sm100FmhaLoadTmaWarpspecialized::to_underlying_arguments`**。

<a id="type-61b5dc0c4c520f-e8688b"></a> 问题形状类型 `IntProblemShape` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_load_tma_warpspecialized.hpp#L99)

<a id="type-16ce5129008bea"></a> **`Sm100FmhaLoadTmaWarpspecialized::to_underlying_arguments`**。

<a id="type-16ce5129008bea-e8688b"></a> 问题形状类型 `IntProblemShape` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L99)

<a id="type-e2b873758bfa95"></a> **`Sm100FmhaLoadTmaWarpspecialized::to_underlying_arguments`**。

<a id="type-e2b873758bfa95-e8688b"></a> 问题形状类型 `IntProblemShape` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_load_tma_warpspecialized.hpp#L99)

<a id="type-cdfa68eef74673"></a> **`Sm100MlaFwdLoadTmaWarpspecialized`**。

<a id="type-cdfa68eef74673-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L65)

<a id="type-cdfa68eef74673-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L66)

<a id="type-a024658d3b1d19"></a> **`Sm100MlaFwdLoadTmaWarpspecialized`**。

<a id="type-a024658d3b1d19-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L65)

<a id="type-a024658d3b1d19-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L66)

<a id="type-ce304a8f55f3a1"></a> **`Sm100MlaFwdLoadTmaWarpspecialized`**。

<a id="type-ce304a8f55f3a1-7f67c4"></a> tile 几何 `TileShapeQK` 随 `CollectiveMmaQK` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L65)

<a id="type-ce304a8f55f3a1-441917"></a> tile 几何 `TileShapePV` 随 `CollectiveMmaPV` 的关联类型 `TileShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L66)

<a id="type-3d7976cbb6ee35"></a> **`Sm100MlaFwdLoadTmaWarpspecialized::to_underlying_arguments`**。

<a id="type-3d7976cbb6ee35-e8688b"></a> 问题形状类型 `IntProblemShape` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L106)

<a id="type-fd8bf76e1b7733"></a> **`Sm100MlaFwdLoadTmaWarpspecialized::to_underlying_arguments`**。

<a id="type-fd8bf76e1b7733-e8688b"></a> 问题形状类型 `IntProblemShape` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L106)

<a id="type-4ad776f39643b0"></a> **`Sm100MlaFwdLoadTmaWarpspecialized::to_underlying_arguments`**。

<a id="type-4ad776f39643b0-e8688b"></a> 问题形状类型 `IntProblemShape` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/collective/sm100_fmha_mla_load_tma_warpspecialized.hpp#L106)

<a id="type-bbf9db5ee9bfdf"></a> **`Sm100MlaFwdMainloopTmaWarpspecialized`**。

<a id="type-bbf9db5ee9bfdf-ad6a46"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(replace<2>(ComposedTileShape{}, HeadDimQK), ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L93)

<a id="type-bbf9db5ee9bfdf-7fe34c"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(shape_div(replace<2>(ComposedTileShape{}, HeadDimPV), ThreadShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L94)

<a id="type-bbf9db5ee9bfdf-1af372"></a> tile 几何 `TileShape` 在此特化采用 `decltype(replace<2>(ComposedTileShape{}, HeadDimLatent))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L95)

<a id="type-bbf9db5ee9bfdf-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L114)

<a id="type-bbf9db5ee9bfdf-f2f0ad"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountK>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L115)

<a id="type-bbf9db5ee9bfdf-de74b0"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L116)

<a id="type-bbf9db5ee9bfdf-677fb4"></a> 流水级 `SmemStorageOneStageO` 在此特化采用 `decltype(make_layout(replace<2>(TileShapePV{}, _1{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L118)

<a id="type-bbf9db5ee9bfdf-8bb3e7"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<IsOrderLoadEpilogue, TensorStorageQKVO, TensorStorageQKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L140)

<a id="type-bbf9db5ee9bfdf-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L191)

<a id="type-dd895998df8dc0"></a> **`Sm100MlaFwdMainloopTmaWarpspecialized`**。

<a id="type-dd895998df8dc0-ad6a46"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(replace<2>(ComposedTileShape{}, HeadDimQK), ThreadShape{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L93)

<a id="type-dd895998df8dc0-7fe34c"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(shape_div(replace<2>(ComposedTileShape{}, HeadDimPV), ThreadShape{})))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L94)

<a id="type-dd895998df8dc0-1af372"></a> tile 几何 `TileShape` 在此特化采用 `decltype(replace<2>(ComposedTileShape{}, HeadDimLatent))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L95)

<a id="type-dd895998df8dc0-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L114)

<a id="type-dd895998df8dc0-f2f0ad"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountK>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L115)

<a id="type-dd895998df8dc0-de74b0"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountV>{}))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L116)

<a id="type-dd895998df8dc0-677fb4"></a> 流水级 `SmemStorageOneStageO` 在此特化采用 `decltype(make_layout(replace<2>(TileShapePV{}, _1{})))`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L118)

<a id="type-dd895998df8dc0-8bb3e7"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<IsOrderLoadEpilogue, TensorStorageQKVO, TensorStorageQKV>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L140)

<a id="type-dd895998df8dc0-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L191)

<a id="type-c7cbc8c49f965c"></a> **`Sm100MlaFwdMainloopTmaWarpspecialized`**。

<a id="type-c7cbc8c49f965c-ad6a46"></a> tile 几何 `TileShapeQK` 在此特化采用 `decltype(shape_div(replace<2>(ComposedTileShape{}, HeadDimQK), ThreadShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L93)

<a id="type-c7cbc8c49f965c-7fe34c"></a> tile 几何 `TileShapePV` 在此特化采用 `decltype(select<0,2,1>(shape_div(replace<2>(ComposedTileShape{}, HeadDimPV), ThreadShape{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L94)

<a id="type-c7cbc8c49f965c-1af372"></a> tile 几何 `TileShape` 在此特化采用 `decltype(replace<2>(ComposedTileShape{}, HeadDimLatent))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L95)

<a id="type-c7cbc8c49f965c-88053a"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutA{}, Int<StageCountQ>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L114)

<a id="type-c7cbc8c49f965c-f2f0ad"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaQK::SmemLayoutB{}, Int<StageCountK>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L115)

<a id="type-c7cbc8c49f965c-de74b0"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(unstageSmemLayout(typename CollectiveMmaPV::SmemLayoutB{}, Int<StageCountV>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L116)

<a id="type-c7cbc8c49f965c-677fb4"></a> 流水级 `SmemStorageOneStageO` 在此特化采用 `decltype(make_layout(replace<2>(TileShapePV{}, _1{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L118)

<a id="type-c7cbc8c49f965c-8bb3e7"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<IsOrderLoadEpilogue, TensorStorageQKVO, TensorStorageQKV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L140)

<a id="type-c7cbc8c49f965c-a69c13"></a> 同步对象 `OrderBarrierSoftmax` 在此特化采用 `OrderedSequenceBarrier< /*stages*/ 1, /*groups*/ 2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/collective/sm100_fmha_mla_fwd_mainloop_tma_warpspecialized.hpp#L191)

<a id="type-afbe5bd9332518"></a> **`SsdMainloopTmaWarpSpecialized`**。

<a id="type-afbe5bd9332518-05fb02"></a> tile 几何 `TileShapeIntraBMM1` 在此特化采用 `decltype(make_shape(L, L, N))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L86)

<a id="type-afbe5bd9332518-1a8777"></a> tile 几何 `TileShapeIntraBMM2` 在此特化采用 `decltype(make_shape(L, D, N))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L87)

<a id="type-afbe5bd9332518-a06adc"></a> tile 几何 `TileShapeInterBMM1` 在此特化采用 `decltype(make_shape(N, D, L))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L88)

<a id="type-afbe5bd9332518-53e681"></a> tile 几何 `TileShapeInterBMM2` 在此特化采用 `decltype(make_shape(L, D, N))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L89)

<a id="type-afbe5bd9332518-c7aa37"></a> 坐标到存储偏移的映射 `ClusterLayout_VMNK` 在此特化采用 `decltype(tiled_divide(make_layout( ClusterShape{}), make_tile(typename TiledMmaIntra1::AtomThrID{})))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L109)

<a id="type-afbe5bd9332518-428344"></a> `AtomThrShapeMNK` 的形状在该实例绑定为 `Shape<decltype(shape<0>(typename TiledMmaIntra1::ThrLayoutVMNK{})), _1, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L113)

<a id="type-afbe5bd9332518-02e082"></a> 主循环路径 `MainloopPipelineX` 在此特化采用 `PipelineTmaMultiConsumersAsync< StagesInput, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L115)

<a id="type-afbe5bd9332518-f01b73"></a> 主循环路径 `MainloopPipelineB` 在此特化采用 `PipelineTmaMultiConsumersAsync< StagesInput, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L119)

<a id="type-afbe5bd9332518-7e74d3"></a> 主循环路径 `MainloopPipelineC` 在此特化采用 `PipelineTmaMultiConsumersAsync< StagesInput, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L123)

<a id="type-afbe5bd9332518-e8c6b9"></a> 主循环路径 `MainloopPipelineDelta` 在此特化采用 `PipelineTmaMultiConsumersAsync< StagesInput, ClusterShape, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L127)

<a id="type-afbe5bd9332518-a94a27"></a> 主循环路径 `MainloopPipelineIntra` 在此特化采用 `PipelineUmmaAsync<1, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L131)

<a id="type-afbe5bd9332518-c72743"></a> 主循环路径 `MainloopPipelineInter` 在此特化采用 `PipelineUmmaAsync<1, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L132)

<a id="type-afbe5bd9332518-a64ae5"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<1, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L133)

<a id="type-afbe5bd9332518-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L134)

<a id="type-afbe5bd9332518-a750cf"></a> 坐标步长 `StrideX` 在此特化采用 `tuple<int, _1, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L160)

<a id="type-afbe5bd9332518-512536"></a> 坐标步长 `StrideDelta` 在此特化采用 `tuple<_1, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L163)

<a id="type-afbe5bd9332518-70dc31"></a> 坐标到存储偏移的映射 `LayoutX` 在此特化采用 `decltype(make_layout(make_shape(D, L, int32_t(0), int32_t(0)), make_stride(int32_t(0), _1{}, L, int32_t(0))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L165)

<a id="type-afbe5bd9332518-64c15c"></a> 坐标到存储偏移的映射 `LayoutDelta` 在此特化采用 `decltype(make_layout(make_shape(L, int32_t(0), int32_t(0)), make_stride(_1{}, L, int32_t(0))))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L168)

<a id="type-afbe5bd9332518-ecee9d"></a> 全局搬运的 tile 映射 `GmemTiledCopyX` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L171)

<a id="type-afbe5bd9332518-623736"></a> 全局搬运的 tile 映射 `GmemTiledCopyB` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L172)

<a id="type-afbe5bd9332518-f085d1"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L173)

<a id="type-4b5f7d6343404b"></a> **`SsdMainloopTmaWarpSpecialized::load_b_c`**。条件 `条件分支 (lane_predicate)`。

<a id="type-4b5f7d6343404b-8ef4ed"></a> 同步对象 `BarrierTypeB` 随 `MainloopPipelineB` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L521)

<a id="type-4b5f7d6343404b-9994f9"></a> 同步对象 `BarrierTypeC` 随 `MainloopPipelineC` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L523)

<a id="type-a7025bff3dcf1e"></a> **`SsdMainloopTmaWarpSpecialized::load_x_delta`**。条件 `条件分支 (lane_predicate)`。

<a id="type-a7025bff3dcf1e-66f014"></a> 同步对象 `BarrierTypeX` 随 `MainloopPipelineX` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L388)

<a id="type-a7025bff3dcf1e-09f460"></a> 同步对象 `BarrierTypeDelta` 随 `MainloopPipelineDelta` 的关联类型 `ProducerBarrierType` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/collective/sm100_ssd_gemm_tma_warpspecialized.hpp#L390)

[返回SM100 collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
