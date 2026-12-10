# HOPPER attention · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-d401b763c4dc9d"></a> **`::load_cos_sin`**。

<a id="type-d401b763c4dc9d-dfcc2e"></a> 全局搬运的 tile 映射 `GmemTiledCopyRo` 在此特化采用 `std::conditional_t<kInterleaved, GmemTiledCopyRotary, GmemTiledCopyRotaryCont>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L187)

<a id="type-cbb25a311bed55"></a> **`::load_cos_sin_packgqa`**。

<a id="type-cbb25a311bed55-dfcc2e"></a> 全局搬运的 tile 映射 `GmemTiledCopyRo` 在此特化采用 `std::conditional_t<kInterleaved, GmemTiledCopyRotary, GmemTiledCopyRotaryCont>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L217)

<a id="type-002ecc164ffddd"></a> **`::run_flash_bwd`**。

<a id="type-002ecc164ffddd-c114b8"></a> 元素或操作数表示 `ElementAccum` 在此特化采用 `float`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L35)

<a id="type-002ecc164ffddd-620f10"></a> `TileShape_MK` 的形状在该实例绑定为 `Shape<Int<kBlockM>, Int<kHeadDim>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L49)

<a id="type-002ecc164ffddd-b8fcc9"></a> 最终 kernel 类型 `PreprocessKernel` 在此特化采用 `flash::FlashAttnBwdPreprocess<TileShape_MK, Element, ElementAccum, ArchTag, /*Clear_dQaccum=*/true, Varlen>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L50)

<a id="type-002ecc164ffddd-db5924"></a> `TileShape_MNK` 的形状在该实例绑定为 `Shape<Int<kBlockM>, Int<kBlockN>, Int<kHeadDim>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L77)

<a id="type-8db6587f30ff62"></a> **`::run_flash_bwd`**。条件 `条件分支 (GQA)`。

<a id="type-8db6587f30ff62-68b82f"></a> `TileShape_NK` 的形状在该实例绑定为 `Shape<Int<kBlockN>, Int<kHeadDim>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_launch_template.h#L251)

<a id="type-ebdf0bc545390e"></a> **`::run_flash_fwd`**。

<a id="type-ebdf0bc545390e-db5924"></a> `TileShape_MNK` 的形状在该实例绑定为 `Shape<Int<kBlockM>, Int<kBlockN>, Int<kHeadDim>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L50)

<a id="type-ebdf0bc545390e-ae8d8a"></a> `TileShape_MNK_PV` 的形状在该实例绑定为 `Shape<Int<kBlockM>, Int<kHeadDimV>, Int<kBlockN>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L51)

<a id="type-ebdf0bc545390e-25803e"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `flash::CollectiveEpilogueFwd<TileShape_MNK_PV, ClusterShape, ElementOut, ArchTag, CollectiveMainloop::NumMmaThreads, Varlen, PackGQA, Split, FP8_TransposeV>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L58)

<a id="type-ebdf0bc545390e-fc5f1a"></a> 任务分发或静态调度 `SchedulerSingleTile` 在此特化采用 `flash::SingleTileScheduler<Varlen, Split, PackGQA, kBlockM>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_launch_template.h#L70)

<a id="type-97729bf1c1a632"></a> **`::run_flash_fwd_combine`**。

<a id="type-97729bf1c1a632-f78693"></a> `TileShape_MK` 的形状在该实例绑定为 `Shape<Int<kBlockM>, Int<kBlockK>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L24)

<a id="type-97729bf1c1a632-f853b5"></a> 最终 kernel 类型 `CombineKernel` 在此特化采用 `flash::FlashAttnFwdCombine<TileShape_MK, kLogMaxSplits, 256 /*kNThreads*/, 1 /*AlignmentLSE*/, IsEvenK, Varlen, Element, ElementPartial, ArchTag>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_launch_template.h#L25)

<a id="type-f1343d3df3aa40"></a> **`AttentionKernelTraits`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_KERNEL_TRAITS_CUH_`。

<a id="type-f1343d3df3aa40-5a135c"></a> `TileShape_QKD` 的形状在该实例绑定为 `Shape<Int<CTA_Q>, Int<CTA_KV>, Int<HEAD_DIM_QK>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L69)

<a id="type-f1343d3df3aa40-04d0f3"></a> `TileShape_PDV` 的形状在该实例绑定为 `Shape<Int<CTA_Q>, Int<HEAD_DIM_VO>, Int<CTA_KV>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L70)

<a id="type-f1343d3df3aa40-f2e95f"></a> `AtomLayoutQKD` 的坐标映射在该实例绑定为 `Layout<Shape<Int<CTA_Q / 64>, _1, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L74)

<a id="type-f1343d3df3aa40-3cfd00"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma( GMMA::ss_op_selector<DTypeQ, DTypeKV, DTypeQKAccum, TileShape_QKD>(), AtomLayoutQKD{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L75)

<a id="type-f1343d3df3aa40-c31ea1"></a> 矩阵乘加路径 `TiledMmaPV` 在此特化采用 `decltype(make_tiled_mma( GMMA::rs_op_selector<DTypeKV, DTypeKV, /*ElementAccum=*/float, TileShape_PDV, GMMA::Major::K, GMMA::Major::MN>(), AtomLayoutQKD{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L77)

<a id="type-f1343d3df3aa40-640e90"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQ{}, select<0, 2>(TileShape_QKD{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L87)

<a id="type-f1343d3df3aa40-a10cbc"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomK{}, make_shape(shape<1>(TileShape_QKD{}), shape<2>(TileShape_QKD{}), Int<NUM_STAGES>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L92)

<a id="type-f1343d3df3aa40-d15d06"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomV{}, make_shape(get<2>(TileShape_PDV{}), get<1>(TileShape_PDV{}), Int<NUM_STAGES>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L99)

<a id="type-f1343d3df3aa40-d5406e"></a> 共享内存映射 `SmemLayoutVt` 在此特化采用 `decltype(composition( SmemLayoutV{}, make_ordered_layout(make_shape(get<1>(TileShape_PDV{}), get<2>(TileShape_PDV{}), Int<NUM_STAGES>{}), Step<_2, _1, _3>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L104)

<a id="type-f1343d3df3aa40-4b5ce7"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, select<0, 1>(TileShape_PDV{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L112)

<a id="type-f1343d3df3aa40-261e09"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `std::conditional_t<USE_TMA_LOAD_KV, typename PipelineTmaAsync<NUM_STAGES>, typename PipelineAsync<NUM_STAGES>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/kernel_traits.cuh#L113)

<a id="type-c2b2b92712051e"></a> **`BwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c2b2b92712051e-47aeb7"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `tuple<int, int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L547)

<a id="type-c2b2b92712051e-88a893"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L552)

<a id="type-c2b2b92712051e-df12a7"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L553)

<a id="type-c2b2b92712051e-f9b130"></a> 坐标步长 `StrideV` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L554)

<a id="type-c2b2b92712051e-8006f4"></a> 坐标步长 `StrideO` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L555)

<a id="type-c2b2b92712051e-4c52b5"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L556)

<a id="type-c2b2b92712051e-ba933f"></a> 坐标步长 `StrideDQ` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L559)

<a id="type-c2b2b92712051e-30d9fc"></a> 坐标步长 `StrideDK` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L560)

<a id="type-c2b2b92712051e-b58b98"></a> 坐标步长 `StrideDV` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L561)

<a id="type-c2b2b92712051e-5f73f7"></a> 坐标步长 `StrideDO` 在此特化采用 `tuple<int, int, int, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L562)

<a id="type-c2b2b92712051e-48bf82"></a> 最终 kernel 类型 `KernelCooperative` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L912)

<a id="type-c2b2b92712051e-cf45fa"></a> 最终 kernel 类型 `KernelPingpong` 在此特化采用 `gemm::KernelTmaWarpSpecializedPingpong`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L913)

<a id="type-369fd7fb8c7e82"></a> **`CollectiveMainloop`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_MAINLOOP_CUH_`。

<a id="type-369fd7fb8c7e82-9e6379"></a> 全局搬运的 tile 映射 `GmemTiledCopyQ` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L41)

<a id="type-369fd7fb8c7e82-fdc4f6"></a> 全局搬运的 tile 映射 `GmemTiledCopyKV` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L42)

<a id="type-369fd7fb8c7e82-8fc5c3"></a> `ShapeT` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L49)

<a id="type-369fd7fb8c7e82-ddccc4"></a> `StrideT` 的形状在该实例绑定为 `Shape<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L50)

<a id="type-369fd7fb8c7e82-d9f5b9"></a> `LayoutT` 的坐标映射在该实例绑定为 `Layout<ShapeT, StrideT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L51)

<a id="type-369fd7fb8c7e82-61c451"></a> `ShapeLseT` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L53)

<a id="type-369fd7fb8c7e82-123523"></a> `StrideLseT` 的形状在该实例绑定为 `Shape<_1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L54)

<a id="type-369fd7fb8c7e82-43e61c"></a> `LayoutLseT` 的坐标映射在该实例绑定为 `Layout<ShapeLseT, StrideLseT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L55)

<a id="type-369fd7fb8c7e82-92a34e"></a> 任务分发或静态调度 `WarpScheduler` 在此特化采用 `WarpScheduler<Ktraits, UseSchedulerBarrier>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/mainloop.cuh#L92)

<a id="type-c77d6add5a537f"></a> **`FP8AttentionKernelTraits`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_`。

<a id="type-c77d6add5a537f-402fe0"></a> `TileShape_QKD` 的形状在该实例绑定为 `Shape<Int<CTA_Q>, Int<CTA_KV>, Int<HEAD_DIM>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L193)

<a id="type-c77d6add5a537f-f2e95f"></a> `AtomLayoutQKD` 的坐标映射在该实例绑定为 `Layout<Shape<Int<CTA_Q / 64>, _1, _1>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L197)

<a id="type-c77d6add5a537f-3cfd00"></a> 矩阵乘加路径 `TiledMmaQK` 在此特化采用 `decltype(make_tiled_mma( GMMA::ss_op_selector<DTypeQ, DTypeKV, DTypeQKAccum, TileShape_QKD>(), AtomLayoutQKD{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L198)

<a id="type-c77d6add5a537f-640e90"></a> 共享内存映射 `SmemLayoutQ` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomQ{}, select<0, 2>(TileShape_QKD{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L213)

<a id="type-c77d6add5a537f-a10cbc"></a> 共享内存映射 `SmemLayoutK` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomK{}, make_shape(shape<1>(TileShape_QKD{}), shape<2>(TileShape_QKD{}), Int<NUM_STAGES>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L218)

<a id="type-c77d6add5a537f-fddf47"></a> 共享内存映射 `SmemLayoutO` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomO{}, select<0, 2>(TileShape_QKD{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L231)

<a id="type-c77d6add5a537f-261e09"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `std::conditional_t<USE_TMA_LOAD_KV, typename PipelineTmaAsync<NUM_STAGES>, typename PipelineAsync<NUM_STAGES>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L232)

<a id="type-c77d6add5a537f-d2bbcb"></a> 主循环路径 `MainloopPipelineNoTMA` 在此特化采用 `typename PipelineAsync<NUM_STAGES>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L235)

<a id="type-ea14df7c811002"></a> **`FP8CollectiveMainloop`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_MAINLOOP_CUH_`。

<a id="type-ea14df7c811002-9e6379"></a> 全局搬运的 tile 映射 `GmemTiledCopyQ` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L39)

<a id="type-ea14df7c811002-fdc4f6"></a> 全局搬运的 tile 映射 `GmemTiledCopyKV` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L40)

<a id="type-ea14df7c811002-8fc5c3"></a> `ShapeT` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L47)

<a id="type-ea14df7c811002-ddccc4"></a> `StrideT` 的形状在该实例绑定为 `Shape<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L48)

<a id="type-ea14df7c811002-d9f5b9"></a> `LayoutT` 的坐标映射在该实例绑定为 `Layout<ShapeT, StrideT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L49)

<a id="type-ea14df7c811002-61c451"></a> `ShapeLseT` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L51)

<a id="type-ea14df7c811002-123523"></a> `StrideLseT` 的形状在该实例绑定为 `Shape<_1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L52)

<a id="type-ea14df7c811002-43e61c"></a> `LayoutLseT` 的坐标映射在该实例绑定为 `Layout<ShapeLseT, StrideLseT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L53)

<a id="type-ea14df7c811002-490b4e"></a> 主循环路径 `MainloopPipelineVt` 随 `Ktraits` 的关联类型 `MainloopPipelineNoTMA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L77)

<a id="type-ea14df7c811002-92a34e"></a> 任务分发或静态调度 `WarpScheduler` 在此特化采用 `WarpScheduler<Ktraits, UseSchedulerBarrier>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_load.cuh#L90)

<a id="type-437a8c7396cdb9"></a> **`FP8SparseCollectiveMainloop`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_SPARSE_MAINLOOP_CUH_`。

<a id="type-437a8c7396cdb9-9e6379"></a> 全局搬运的 tile 映射 `GmemTiledCopyQ` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L50)

<a id="type-437a8c7396cdb9-a49bf9"></a> 对齐要求 `AlignmentTypeKV` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(DTypeKV)) * AlignmentKV>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L52)

<a id="type-437a8c7396cdb9-8fc5c3"></a> `ShapeT` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L67)

<a id="type-437a8c7396cdb9-ddccc4"></a> `StrideT` 的形状在该实例绑定为 `Shape<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L68)

<a id="type-437a8c7396cdb9-d9f5b9"></a> `LayoutT` 的坐标映射在该实例绑定为 `Layout<ShapeT, StrideT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L69)

<a id="type-437a8c7396cdb9-61c451"></a> `ShapeLseT` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L71)

<a id="type-437a8c7396cdb9-123523"></a> `StrideLseT` 的形状在该实例绑定为 `Shape<_1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L72)

<a id="type-437a8c7396cdb9-43e61c"></a> `LayoutLseT` 的坐标映射在该实例绑定为 `Layout<ShapeLseT, StrideLseT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L73)

<a id="type-437a8c7396cdb9-490b4e"></a> 主循环路径 `MainloopPipelineVt` 随 `Ktraits` 的关联类型 `MainloopPipelineNoTMA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L86)

<a id="type-437a8c7396cdb9-92a34e"></a> 任务分发或静态调度 `WarpScheduler` 在此特化采用 `WarpScheduler<Ktraits, UseSchedulerBarrier>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/mainloop_sparse_load.cuh#L94)

<a id="type-a4676837a8a47c"></a> **`FlashAttnBwdPostprocessConvertdQ`**。

<a id="type-a4676837a8a47c-015767"></a> 坐标到存储偏移的映射 `R2SLayoutAtomdQaccum` 在此特化采用 `std::conditional_t< IsSm90, Layout<Shape<Int<NumThreadsPerWarpGroup>, Int<NumdQWarpGgroups>>>, Layout<Shape<Int<kNThreads>>> >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L41)

<a id="type-a4676837a8a47c-318735"></a> 拷贝操作或分片 `R2STiledCopydQaccum` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, R2SLayoutAtomdQaccum{}, Layout<Shape<Int<IsSm90 ? 4 : 1>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L46)

<a id="type-a4676837a8a47c-7ea28e"></a> `G2SLayoutAtomdQaccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kNThreads>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L48)

<a id="type-a4676837a8a47c-85f40a"></a> 拷贝操作或分片 `G2STiledCopydQaccum` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<UniversalCopy<uint128_t>, ElementAccum>{}, G2SLayoutAtomdQaccum{}, Layout<Shape<_4>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L50)

<a id="type-a4676837a8a47c-5cb719"></a> `SmemLayoutdQaccumFlat` 的坐标映射在该实例绑定为 `Layout<Shape<Int<SmemdQaccumSize>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L55)

<a id="type-a4676837a8a47c-5f00bd"></a> 共享内存映射 `SmemLayoutdQaccum` 在此特化采用 `std::conditional_t< IsSm90, Layout<Shape<Int<kBlockM * kHeadDim / NumdQWarpGgroups>, Int<NumdQWarpGgroups>>>, Layout<Shape<Int<kBlockM * kHeadDim>>> >`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L56)

<a id="type-a4676837a8a47c-1a0c94"></a> 共享内存映射 `SmemLayoutAtomdQ` 在此特化采用 `decltype(composition(Swizzle<kSwizzle, 3, 3>{}, Layout<Shape<Int<8>, Int<kBlockKSmem>>, Stride<Int<kBlockKSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L68)

<a id="type-a4676837a8a47c-df4733"></a> 共享内存映射 `SmemLayoutdQ` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomdQ{}, TileShape_MK{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L72)

<a id="type-a4676837a8a47c-7fdcfb"></a> 共享内存映射 `SmemLayoutdQt` 在此特化采用 `decltype(composition(SmemLayoutdQ{}, make_layout(make_shape(get<1>(TileShape_MK{}), get<0>(TileShape_MK{})), make_stride(Int<get<0>(TileShape_MK{})>{}, _1{}))))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L73)

<a id="type-a4676837a8a47c-9a4c7c"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<MaxThreadsPerBlock / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L90)

<a id="type-a4676837a8a47c-e6595e"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L92)

<a id="type-a4676837a8a47c-92bb4e"></a> `ShapedQ` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L105)

<a id="type-a4676837a8a47c-d0d61a"></a> `StridedQ` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L106)

<a id="type-a4676837a8a47c-5f6580"></a> `ShapedQaccum` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L107)

<a id="type-a4676837a8a47c-6979a5"></a> `StridedQaccum` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_postprocess_kernel.h#L108)

<a id="type-6b71f787dd9ed6"></a> **`FlashAttnBwdPreprocess`**。

<a id="type-6b71f787dd9ed6-9a4c7c"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<MaxThreadsPerBlock / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L47)

<a id="type-6b71f787dd9ed6-e6595e"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L49)

<a id="type-6b71f787dd9ed6-8f5c67"></a> `GmemLayoutAtomAccum` 的坐标映射在该实例绑定为 `Layout<Shape<Int<MaxThreadsPerBlock>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L56)

<a id="type-6b71f787dd9ed6-343025"></a> 全局搬运的 tile 映射 `GmemTiledCopyAccum` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, ElementAccum>{}, GmemLayoutAtomAccum{}, Layout<Shape<Int<kGmemElemsPerLoadAccum>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L57)

<a id="type-6b71f787dd9ed6-c1aee5"></a> `ShapeO` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L62)

<a id="type-6b71f787dd9ed6-cc0562"></a> `StrideO` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L63)

<a id="type-6b71f787dd9ed6-9575d5"></a> `ShapedPsum` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L64)

<a id="type-6b71f787dd9ed6-b9a9f3"></a> `StridedPsum` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L65)

<a id="type-6b71f787dd9ed6-5f6580"></a> `ShapedQaccum` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L66)

<a id="type-6b71f787dd9ed6-6979a5"></a> `StridedQaccum` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_bwd_preprocess_kernel.h#L67)

<a id="type-959dd693d53631"></a> **`FlashAttnFwdCombine`**。

<a id="type-959dd693d53631-9a4c7c"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<MaxThreadsPerBlock / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L57)

<a id="type-959dd693d53631-2075ca"></a> 全局搬运的 tile 映射 `GmemTiledCopyAccum` 在此特化采用 `decltype( make_tiled_copy(GmemCopyAtom{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L60)

<a id="type-959dd693d53631-e6595e"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L64)

<a id="type-959dd693d53631-511896"></a> 对齐要求 `AlignmentTypeLSE` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(float)) * AlignmentLSE>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L69)

<a id="type-959dd693d53631-9b9c2c"></a> `GmemLayoutAtomLSE` 的坐标映射在该实例绑定为 `Layout<Shape <Int<MaxThreadsPerBlock / kGmemThreadsPerRowLSE>, Int<kGmemThreadsPerRowLSE>>, Stride<Int<kGmemThreadsPerRowLSE>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L76)

<a id="type-959dd693d53631-1fa785"></a> 全局搬运的 tile 映射 `GmemTiledCopyLSE` 在此特化采用 `decltype( make_tiled_copy(GmemCopyAtomLSE{}, GmemLayoutAtomLSE{}, Layout<Shape<_1, Int<kGmemElemsPerLoadLSE>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L84)

<a id="type-959dd693d53631-7faaee"></a> 共享内存映射 `SmemLayoutAtomLSE` 在此特化采用 `decltype(composition(SmemLSESwizzle{}, Layout<Shape<Int<8>, Int<kBlockMSmem>>, Stride<Int<kBlockMSmem>, _1>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L97)

<a id="type-959dd693d53631-3c212a"></a> 共享内存映射 `SmemLayoutLSE` 在此特化采用 `decltype(tile_to_shape(SmemLayoutAtomLSE{}, Shape<Int<kMaxSplits>, Int<kBlockM>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L101)

<a id="type-959dd693d53631-8a76fb"></a> `SmemLayoutO` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kBlockM>, Int<kBlockK>, Int<kStages>>, Stride<Int<kBlockK>, _1, Int<kBlockM * kBlockK>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L103)

<a id="type-959dd693d53631-3d926b"></a> `S2RLayoutAtomLSE` 的坐标映射在该实例绑定为 `Layout<Shape<Int<kSmemThreadsPerColLSEt>, Int<MaxThreadsPerBlock / kSmemThreadsPerColLSEt>>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L113)

<a id="type-959dd693d53631-feb522"></a> 拷贝操作或分片 `S2RTiledCopyLSE` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<DefaultCopy, float>{}, S2RLayoutAtomLSE{}, Layout<_1>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L114)

<a id="type-959dd693d53631-6de154"></a> `ShapeOPartial` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L116)

<a id="type-959dd693d53631-cfee7b"></a> `StrideOPartial` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L117)

<a id="type-959dd693d53631-710662"></a> `ShapeLSEPartial` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L118)

<a id="type-959dd693d53631-3b0255"></a> `StrideLSEPartial` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L119)

<a id="type-959dd693d53631-c1aee5"></a> `ShapeO` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L120)

<a id="type-959dd693d53631-cc0562"></a> `StrideO` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L121)

<a id="type-959dd693d53631-db24b1"></a> `ShapeLSE` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L122)

<a id="type-959dd693d53631-2fc37d"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_fwd_combine_kernel.h#L123)

<a id="type-7e29eec7a770da"></a> **`FmhaBuilder`**。

<a id="type-7e29eec7a770da-7e1e9f"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `fmha::collective::FmhaMainloopTma<Element, ElementAccumulator, TileShape, Fusion, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L77)

<a id="type-7e29eec7a770da-1000c1"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `fmha::collective::FmhaFwdEpilogue< Element, ElementAccumulator, typename CollectiveMainloop::TileShapePV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L79)

<a id="type-7e29eec7a770da-d3a5b7"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `fmha::kernel::FmhaKernelTma<CollectiveMainloop, CollectiveEpilogue, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L82)

<a id="type-7e29eec7a770da-feda57"></a> 主循环路径 `CollectiveMainloop` 在此特化采用 `fmha::collective::FmhaMainloopTmaWarpSpecialized< Element, ElementAccumulatorQK, ElementAccumulatorPV, TileShape, LayoutQ, LayoutK, LayoutV, Fusion, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L109)

<a id="type-7e29eec7a770da-c98929"></a> 回写路径 `CollectiveEpilogue` 在此特化采用 `fmha::collective::FmhaFwdEpilogue< Element, ElementAccumulatorPV, typename CollectiveMainloop::TileShapePV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L114)

<a id="type-7e29eec7a770da-d194a0"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `fmha::kernel::FmhaKernelTmaWarpSpecialized<CollectiveMainloop, CollectiveEpilogue, TileScheduler, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_builder.hpp#L120)

<a id="type-06ffd041f07768"></a> **`FmhaBwd`**。

<a id="type-06ffd041f07768-cffc37"></a> 主循环路径 `Mainloop` 在此特化采用 `fmha::collective::FmhaBwdMainloopTmaWarpSpecialized< Element, ElementAccumulator, TileShape, fmha::collective::FusionBwdAdapter<Fusion>, Options...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/device/fmha_device_bwd.hpp#L94)

<a id="type-06ffd041f07768-7950c1"></a> 回写路径 `Epilogue` 在此特化采用 `fmha::collective::FmhaBwdEpilogueKV<Element, ElementAccumulator, typename Mainloop::TileShapePV>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/device/fmha_device_bwd.hpp#L98)

<a id="type-b27a5add97b673"></a> **`FmhaKernelTmaWarpSpecialized`**。

<a id="type-b27a5add97b673-22f3c6"></a> 主循环路径 `MainloopPipelineOuter` 随 `CollectiveMainloop` 的关联类型 `MainloopPipelineQ` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L64)

<a id="type-b27a5add97b673-401eb3"></a> 主循环路径 `MainloopPipelineInner` 随 `CollectiveMainloop` 的关联类型 `MainloopPipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L65)

<a id="type-b27a5add97b673-8c5952"></a> 主循环路径 `MainloopPipelineReducer` 在此特化采用 `PipelineAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L66)

<a id="type-b27a5add97b673-b1d005"></a> 同步对象 `MathWarpGroupOrderBarrier` 在此特化采用 `OrderedSequenceBarrier< StagesPerMathWarpGroup, NumMmaWarpGroups>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L69)

<a id="type-b27a5add97b673-551c24"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<CollectiveMainloop::kIsPersistent, TensorStorageStruct, TensorStorageUnion>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L80)

<a id="type-b17e554d596359"></a> **`FmhaKernelTmaWarpSpecialized`**。

<a id="type-b17e554d596359-22f3c6"></a> 主循环路径 `MainloopPipelineOuter` 随 `CollectiveMainloop` 的关联类型 `MainloopPipelineQ` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L64)

<a id="type-b17e554d596359-401eb3"></a> 主循环路径 `MainloopPipelineInner` 随 `CollectiveMainloop` 的关联类型 `MainloopPipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L65)

<a id="type-b17e554d596359-8c5952"></a> 主循环路径 `MainloopPipelineReducer` 在此特化采用 `PipelineAsync<2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L66)

<a id="type-b17e554d596359-b1d005"></a> 同步对象 `MathWarpGroupOrderBarrier` 在此特化采用 `OrderedSequenceBarrier< StagesPerMathWarpGroup, NumMmaWarpGroups>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L69)

<a id="type-b17e554d596359-551c24"></a> 张量存储类型 `TensorStorage` 在此特化采用 `std::conditional_t<CollectiveMainloop::kIsPersistent, TensorStorageStruct, TensorStorageUnion>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L80)

<a id="type-e7002bf077e324"></a> **`FmhaKernelTmaWarpSpecialized::SharedStorage`**。

<a id="type-e7002bf077e324-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L93)

<a id="type-253ce889ddd256"></a> **`FmhaKernelTmaWarpSpecialized::SharedStorage`**。

<a id="type-253ce889ddd256-385da1"></a> 同步对象 `MathWarpGroupOrderBarrierStorage` 随 `MathWarpGroupOrderBarrier` 的关联类型 `SharedStorage` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L93)

<a id="type-d618b06fde2d02"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-d618b06fde2d02-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L245)

<a id="type-d618b06fde2d02-47aeb7"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `tuple<int, int, int, int, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L248)

<a id="type-d618b06fde2d02-7746f2"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L251)

<a id="type-d618b06fde2d02-c675ff"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L252)

<a id="type-d618b06fde2d02-5170f6"></a> 坐标步长 `StrideV` 在此特化采用 `std::conditional_t<sizeof(Element) == 1, tuple<_1, int, tuple<int, int>>, tuple<int, _1, tuple<int, int>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L253)

<a id="type-d618b06fde2d02-06299d"></a> 坐标步长 `StrideO` 在此特化采用 `tuple<int, _1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L256)

<a id="type-d618b06fde2d02-0c77da"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<int, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L257)

<a id="type-5ffe10a08cf582"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 FP8`。

<a id="type-5ffe10a08cf582-c4f475"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `find_option_t<Tag::kAccQK, float, KernelOptions...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L239)

<a id="type-1541b745d1d5bf"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 FP8，前项的 else 分支`。

<a id="type-1541b745d1d5bf-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/88_hopper_fmha.cu#L242)

<a id="type-ffa00cbc3349be"></a> **`HopperKernelTraits`**。条件 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。

<a id="type-ffa00cbc3349be-4c79d0"></a> 主循环路径 `MainloopPipeline` 在此特化采用 `PipelineAsync<NUM_STAGES_>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L167)

<a id="type-f482540d797b98"></a> **`PackGQAManager`**。

<a id="type-f482540d797b98-3d7397"></a> 拷贝操作或分片 `GmemCopyAtomCpAsync` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEGLOBAL_ZFILL<uint128_t>, Element>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L33)

<a id="type-f482540d797b98-26d81c"></a> `GmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L34)

<a id="type-f482540d797b98-db8a43"></a> 全局搬运的 tile 映射 `GmemTiledCopyQCpAsync` 在此特化采用 `decltype( make_tiled_copy(GmemCopyAtomCpAsync{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L36)

<a id="type-f482540d797b98-d18869"></a> 全局搬运的 tile 映射 `GmemTiledCopyO` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerStore>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L50)

<a id="type-d3566972c8caf5"></a> **`PagedKVManager`**。

<a id="type-d3566972c8caf5-3d7397"></a> 拷贝操作或分片 `GmemCopyAtomCpAsync` 在此特化采用 `Copy_Atom<SM80_CP_ASYNC_CACHEGLOBAL_ZFILL<uint128_t>, Element>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L43)

<a id="type-d3566972c8caf5-ca6c53"></a> `GmemLayoutAtomKVCpAsync` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L44)

<a id="type-d3566972c8caf5-caf9d1"></a> 全局搬运的 tile 映射 `GmemTiledCopyKVCpAsync` 在此特化采用 `decltype( make_tiled_copy(GmemCopyAtomCpAsync{}, GmemLayoutAtomKVCpAsync{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L46)

<a id="type-d3566972c8caf5-b08d3b"></a> 全局搬运的 tile 映射 `GmemTiledCopyKVStore` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, GmemLayoutAtomKVCpAsync{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L50)

<a id="type-d3566972c8caf5-1178d9"></a> `ShapeKV` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L55)

<a id="type-d3566972c8caf5-b60b0e"></a> `StrideKV` 的步幅描述在该实例绑定为 `Stride<int64_t, _1, int64_t, int64_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L56)

<a id="type-d3566972c8caf5-010a80"></a> `ShapePageTable` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L57)

<a id="type-d3566972c8caf5-bab2e7"></a> `StridePageTable` 的步幅描述在该实例绑定为 `Stride<int64_t, _1>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L58)

<a id="type-d3566972c8caf5-0832c3"></a> 拷贝操作或分片 `GmemThrCopyKVCpAsync` 在此特化采用 `decltype(GmemTiledCopyKVCpAsync{}.get_thread_slice(int(0)))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L62)

<a id="type-9331c3fb5b2df3"></a> **`Rotary`**。

<a id="type-9331c3fb5b2df3-6d3de4"></a> `LayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <Int<NumThreads / kGmemThreadsPerRow>, Int<kGmemThreadsPerRow>>, Stride<Int<kGmemThreadsPerRow>, _1>>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L98)

<a id="type-9331c3fb5b2df3-0faf50"></a> 拷贝操作或分片 `TiledCopyQK` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, LayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L100)

<a id="type-9331c3fb5b2df3-5d7576"></a> 全局搬运的 tile 映射 `GmemTiledCopyRotary` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<64>, Element>{}, LayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad / 2>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L104)

<a id="type-9331c3fb5b2df3-74b44d"></a> 全局搬运的 tile 映射 `GmemTiledCopyRotaryCont` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<AutoVectorizingCopyWithAssumedAlignment<128>, Element>{}, LayoutAtom{}, Layout<Shape<_1, Int<kGmemElemsPerLoad>>>{}))`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L108)

<a id="type-9331c3fb5b2df3-016e8e"></a> `ShapeRotary` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L113)

<a id="type-9331c3fb5b2df3-851a33"></a> `StrideRotary` 的步幅描述在该实例绑定为 `Stride<int64_t, _1>`。 [具体特化](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L114)

<a id="type-32d782f4a49574"></a> **`SmemTransposeFP8_64x64`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_`。

<a id="type-32d782f4a49574-832b72"></a> `ldsm_thread_shape` 的形状在该实例绑定为 4×1×8×4。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L104)

<a id="type-32d782f4a49574-462852"></a> `ldsm_value_shape` 的形状在该实例绑定为 2×8×2×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L105)

<a id="type-32d782f4a49574-92eead"></a> `ldsm_value_stride` 的步幅描述在该实例绑定为 `Stride<_2, _4, _1, _0>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L106)

<a id="type-32d782f4a49574-c44a65"></a> 拷贝操作或分片 `TiledCopyLDSM` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<SM75_U16x8_LDSM_T, Element>{}, Layout<ldsm_thread_shape>{}, Layout<ldsm_value_shape, ldsm_value_stride>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L109)

<a id="type-32d782f4a49574-4ba9be"></a> `stsm_thread_shape` 的形状在该实例绑定为 4×1×8×4。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L114)

<a id="type-32d782f4a49574-913a8b"></a> `stsm_value_shape` 的形状在该实例绑定为 4×4×2×1。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L115)

<a id="type-32d782f4a49574-9d0599"></a> `stsm_value_stride` 的步幅描述在该实例绑定为 `Stride<_1, _8, _4, _0>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L116)

<a id="type-32d782f4a49574-dc908a"></a> 拷贝操作或分片 `TiledCopySTSM` 在此特化采用 `decltype(make_tiled_copy(Copy_Atom<SM90_U32x4_STSM_N, Element>{}, Layout<stsm_thread_shape>{}, Layout<stsm_value_shape, stsm_value_stride>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L118)

<a id="type-cd01023bb4345d"></a> **`SparseCollectiveMainloop`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_`。

<a id="type-cd01023bb4345d-9e6379"></a> 全局搬运的 tile 映射 `GmemTiledCopyQ` 在此特化采用 `SM90_TMA_LOAD`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L52)

<a id="type-cd01023bb4345d-a49bf9"></a> 对齐要求 `AlignmentTypeKV` 在此特化采用 `uint_byte_t<static_cast<int>(sizeof(DTypeKV)) * AlignmentKV>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L54)

<a id="type-cd01023bb4345d-8fc5c3"></a> `ShapeT` 的形状在该实例绑定为 `Shape<int32_t, int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L73)

<a id="type-cd01023bb4345d-ddccc4"></a> `StrideT` 的形状在该实例绑定为 `Shape<int64_t, _1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L74)

<a id="type-cd01023bb4345d-d9f5b9"></a> `LayoutT` 的坐标映射在该实例绑定为 `Layout<ShapeT, StrideT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L75)

<a id="type-cd01023bb4345d-61c451"></a> `ShapeLseT` 的形状在该实例绑定为 `Shape<int32_t, int32_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L77)

<a id="type-cd01023bb4345d-123523"></a> `StrideLseT` 的形状在该实例绑定为 `Shape<_1, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L78)

<a id="type-cd01023bb4345d-43e61c"></a> `LayoutLseT` 的坐标映射在该实例绑定为 `Layout<ShapeLseT, StrideLseT>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L79)

<a id="type-cd01023bb4345d-92a34e"></a> 任务分发或静态调度 `WarpScheduler` 在此特化采用 `WarpScheduler<Ktraits, UseSchedulerBarrier>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L101)

<a id="type-61510429b99e00"></a> **`TranposeTraits_64x64`**。条件 `编译分支 FLASHINFER_ATTENTION_HOPPER_FP8_KERNEL_TRAITS_CUH_`。

<a id="type-61510429b99e00-00daf3"></a> `TransposeShapeAtom_` 的形状在该实例绑定为 64×64。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L55)

<a id="type-61510429b99e00-a9f747"></a> 元素或操作数表示 `TransElement` 在此特化采用 `Element`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L56)

<a id="type-61510429b99e00-13412d"></a> `SmemShapeLDSM` 的形状在该实例绑定为 `Shape<Shape<_8, _8>, Shape<_16, _4>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L59)

<a id="type-61510429b99e00-530fd1"></a> `SmemShapeSTSM` 的形状在该实例绑定为 `Shape<Shape<_16, _4>, Shape<_16, _4>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L60)

<a id="type-61510429b99e00-a3baf5"></a> 共享内存映射 `SmemLayoutAtomV` 在此特化采用 `decltype(tile_to_shape(GMMA::Layout_K_SW64_Atom<TransElement>{}, TransposeShapeAtom_{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L62)

<a id="type-61510429b99e00-27b127"></a> 共享内存映射 `SmemLayoutV` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomV{}, make_shape(get<1>(TileShape_QKD{}), get<2>(TileShape_QKD{}), Int<NUM_STAGES>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L64)

<a id="type-61510429b99e00-f9925b"></a> 共享内存映射 `SmemLayoutDivideV` 在此特化采用 `decltype(tiled_divide(SmemLayoutV{}, TransposeShapeAtom_{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L67)

<a id="type-61510429b99e00-0fa20b"></a> 共享内存映射 `SmemLayoutVTransposeSrc` 在此特化采用 `decltype(composition(SmemLayoutDivideV{}, make_layout(FactoringShapeV{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L71)

<a id="type-61510429b99e00-ab121f"></a> 共享内存映射 `SmemLayoutAtomVt` 在此特化采用 `decltype(tile_to_shape(GMMA::Layout_K_SW64_Atom<Element>{}, TransposeShapeAtom_{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L74)

<a id="type-61510429b99e00-4a5bf0"></a> 共享内存映射 `SmemLayoutVt` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtomVt{}, make_shape(get<2>(TileShape_QKD{}), get<1>(TileShape_QKD{}), Int<NUM_STAGES>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L77)

<a id="type-61510429b99e00-523c05"></a> 共享内存映射 `SmemLayoutVtTrans` 在此特化采用 `decltype(composition( SmemLayoutVt{}, make_ordered_layout(product_each(shape(SmemLayoutV{})), Step<_2, _1, _3>{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L80)

<a id="type-61510429b99e00-42c8db"></a> 共享内存映射 `SmemLayoutDivideVt` 在此特化采用 `decltype(tiled_divide(SmemLayoutVtTrans{}, TransposeShapeAtom_{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L82)

<a id="type-61510429b99e00-ffa76e"></a> 共享内存映射 `SmemLayoutVtTransposeTgt` 在此特化采用 `decltype(composition(SmemLayoutDivideVt{}, make_layout(FactoringShapeVt{})))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/quantization/kernel_traits.cuh#L86)

[返回HOPPER attention 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-9d7eab95e)
