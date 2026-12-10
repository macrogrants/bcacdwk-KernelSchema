# HOPPER · 内核配置如何取值（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0db9eacf33cff"></a> `FmhaKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `(NumMmaWarpGroups + NumLoadWarpGroups) * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/kernel/fmha_kernel_tma_warpspecialized.hpp#L128)

<a id="rule-b1086c62ace20"></a> `FmhaMainloopTma`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L71)

<a id="rule-e7bfbf6fa8a6f"></a> `FmhaMainloopTma`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L71)

<a id="rule-ffab304d0fa76"></a> `FmhaMainloopTma`。线程数 `MaxThreadsPerBlock` 取 `size(typename CollectiveMmaQK::TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L172)

<a id="rule-357ccfee9a70d"></a> `FmhaMainloopTma`。线程数 `MaxThreadsPerBlock` 取 `size(typename CollectiveMmaQK::TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma.hpp#L172)

<a id="rule-16b93e54836db"></a> `FmhaMainloopTmaWarpSpecialized`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L72)

<a id="rule-07a9de2516e2d"></a> `FmhaMainloopTmaWarpSpecialized`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L72)

<a id="rule-a5bc5603d97b3"></a> `FmhaMainloopTmaWarpSpecialized`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L85)

<a id="rule-91fe9793d022c"></a> `FmhaMainloopTmaWarpSpecialized`。对齐要求 `Alignment` 取 `16 / sizeof(Element)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/88_hopper_fmha/collective/fmha_collective_tma_warpspecialized.hpp#L85)

<a id="rule-b1fbe5b14e45d"></a> `GemmGather`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L129)

<a id="rule-8f40f244ee78b"></a> `GemmGather`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L129)

<a id="rule-fb6170ea15e42"></a> `GemmGather`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L129)

<a id="rule-47396b037b638"></a> `GemmGather`。参与组或分组 `NumMmaWarpGroups` 取 `CUTE_STATIC_V(cute::size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L130)

<a id="rule-27cca44bd6f9e"></a> `GemmGather`。参与组或分组 `NumMmaWarpGroups` 取 `CUTE_STATIC_V(cute::size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L130)

<a id="rule-fedf22601a4c1"></a> `GemmGather`。参与组或分组 `NumMmaWarpGroups` 取 `CUTE_STATIC_V(cute::size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L130)

<a id="rule-46b876463cf48"></a> `GemmGather`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L131)

<a id="rule-a58cc3ffddae7"></a> `GemmGather`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L131)

<a id="rule-a96d541c5c09d"></a> `GemmGather`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L131)

<a id="rule-20b5f0a2f4a2b"></a> `GemmGather`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L135)

<a id="rule-5306d1f572009"></a> `GemmGather`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L135)

<a id="rule-692796fc1a4b2"></a> `GemmGather`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L135)

<a id="rule-1739d774cf833"></a> `GemmGather`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L134)

<a id="rule-c543f6de7b18c"></a> `GemmGather`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L134)

<a id="rule-94100b8f8be6a"></a> `GemmGather`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/gather_gemm.hpp#L134)

<a id="rule-a0a8ba3e3e29a"></a> `GroupScaleConfig`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleGranularityM` 取 `ScaleGranularityM_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L138)

<a id="rule-0ef8aef3e1226"></a> `GroupScaleConfig`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleGranularityN` 取 `ScaleGranularityN_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L139)

<a id="rule-c481473313244"></a> `GroupScaleConfig`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L140)

<a id="rule-9fb397830504d"></a> `GroupScaleConfig`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L141)

<a id="rule-b7873eddd9a85"></a> `GroupedMixedDtypeOptions`。对齐要求 `alignment` 取 `tma_alignment_bits / cutlass::sizeof_bits<QuantType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L98)

<a id="rule-0ea20eb6fdd03"></a> `GroupedMixedDtypeOptions`。对齐要求 `alignment` 取 `tma_alignment_bits / cutlass::sizeof_bits<QuantType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L98)

<a id="rule-4c6318cbfbf0b"></a> `GroupedMixedDtypeOptions`。对齐要求 `alignment` 取 `tma_alignment_bits / cutlass::sizeof_bits<QuantType>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L96)

<a id="rule-48c129a48b4d0"></a> `GroupedMixedDtypeOptions`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L97)

<a id="rule-93b585be99af8"></a> `GroupedMixedDtypeOptions`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L97)

<a id="rule-f693d040843ba"></a> `GroupedMixedDtypeOptions`。对齐要求 `tma_alignment_bits` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/grouped_mixed_dtype_utils.hpp#L95)

<a id="rule-256eb4a7fcb76"></a> `HopperKernelTraits`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。步幅 `UPCAST_STRIDE_CKV_BF16` 取 `HEAD_DIM_CKV_ / upcast_size<DTypeQ_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L146)

<a id="rule-09accb4de17f3"></a> `HopperKernelTraits`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。步幅 `UPCAST_STRIDE_KPE_BF16` 取 `HEAD_DIM_KPE_ / upcast_size<DTypeQ_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L147)

<a id="rule-6b2ddc86ef98a"></a> `HopperKernelTraits`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。步幅 `UPCAST_STRIDE_P_BF16` 取 `CTA_TILE_KV_ / upcast_size<DTypeQ_>()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L148)

<a id="rule-99104a3d814d8"></a> `HopperKernelTraits`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。线程数 `NUM_COPY_THREADS` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L129)

<a id="rule-4cfbb621d42cf"></a> `HopperKernelTraits`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。线程数 `NUM_QK_THREADS` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L130)

<a id="rule-73e68d285ee47"></a> `HopperKernelTraits`。分支 `编译分支 FLASHINFER_MLA_HOPPER_CUH_`。线程数 `NUM_THREADS` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla_hopper.cuh#L128)

<a id="rule-17f6e1113322a"></a> `Mask::apply`。分支 `条件分支 (!Causal_mask && !Local_mask)，前项的 else 分支，条件分支 (!SwapAB)`。线程数 `kMmaThreadsPerRow` 取 `size<0, 0>(typename TiledMma::AtomLayoutC_TV{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mask.h#L80)

<a id="rule-5ebfde50fcd06"></a> `PackGQAManager`。块配置 `kBlockKGmem` 取 `(kBytePerRow % 128 == 0 ? 128 : (kBytePerRow % 64 == 0 ? 64 : 32)) / sizeof(Element)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L27)

<a id="rule-63fe46648243e"></a> `PackGQAManager`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L28)

<a id="rule-3239527760d1d"></a> `PackGQAManager::compute_ptr`。线程布局 `NumPtrPerThread` 取 `cute::ceil_div(CUTE_STATIC_V(cute::size(tRows)), NumThreadsPerRow)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L61)

<a id="rule-ed203ad9be1b5"></a> `PackGQAManager::store_LSE`。线程数 `kMmaThreadsPerRow` 取 `size<0, 0>(typename TiledMma::AtomLayoutC_TV{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L141)

<a id="rule-9d232e26f1848"></a> `PackGQAManager::store_O_direct`。线程数 `kMmaThreadsPerRow` 取 `size<0, 0>(typename TiledMma::AtomLayoutC_TV{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/pack_gqa.h#L224)

<a id="rule-8981559885b71"></a> `PagedKVManager`。块配置 `kBlockKGmem` 取 `(kBytePerRow % 128 == 0 ? 128 : (kBytePerRow % 64 == 0 ? 64 : 32)) / sizeof(Element)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L37)

<a id="rule-6e3ee69d53a46"></a> `PagedKVManager`。线程布局 `kPageEntryPerThread` 取 `cute::ceil_div(size<1>(TensortKcK{}), kGmemThreadsPerRow)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L75)

<a id="rule-d84c04d369cc9"></a> `PagedKVManager`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/paged_kv.h#L38)

<a id="rule-efcdb9194160a"></a> `Rotary`。块配置 `kBlockKGmem` 取 `(kBytePerHalfRow % 128 == 0 ? 128 : (kBytePerHalfRow % 64 == 0 ? 64 : 32)) / sizeof(Element)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L92)

<a id="rule-c821faa524fa2"></a> `Rotary`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/rotary.h#L93)

<a id="rule-2f6c2b5b58d5a"></a> `SingleTileBwdLPTScheduler::VarlenDynamicPersistentTileScheduler`。线程数 `NumThreads` 取 `WarpSpecialized ? NumMmaThreads + NumProducerThreads : NumMmaThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_scheduler.hpp#L496)

<a id="rule-ea207aca77573"></a> `SingleTileScheduler::DynamicPersistentTileScheduler`。线程数 `NumThreads` 取 `WarpSpecialized ? NumMmaThreads + NumProducerThreads : NumMmaThreads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/tile_scheduler.hpp#L232)

<a id="rule-ea35bd78ba55c"></a> `SparseCollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_`。对齐要求 `AlignmentKV` 取 `128 / cutlass::sizeof_bits<DTypeKV>::value`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L53)

<a id="rule-35c41d90a4c0b"></a> `SparseCollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_`。流水级数 `NUM_STAGES` 取 `Ktraits::NUM_STAGES`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L46)

<a id="rule-d5bdf649eb0dd"></a> `SparseCollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_`。线程数 `NUM_COPY_THREADS` 取 `cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L50)

<a id="rule-5c4fe64a99253"></a> `SparseCollectiveMainloop`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_`。线程数 `NUM_MMA_THREADS` 取 `size(typename Ktraits::TiledMmaQK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L88)

<a id="rule-c1bcbe50d2bf4"></a> `SparseCollectiveMainloop::load`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_`。步幅 `KV_STRIDE` 取 `CTA_KV / NUM_KV_PER_ITER`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L276)

<a id="rule-e433df4eb9e08"></a> `SparseCollectiveMainloop::load`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_SPARSE_MAINLOOP_CUH_`。线程数 `THREADS_PER_GROUP` 取 `NUM_COPY_THREADS / NUM_GROUPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper/sparse_mainloop.cuh#L278)

<a id="rule-e0708344f72ce"></a> `WGMMA_ASYNC_RS<__half, float, 64, 128, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L136)

<a id="rule-7595bb0fe655a"></a> `WGMMA_ASYNC_RS<__half, float, 64, 16, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L76)

<a id="rule-84659cf986bc0"></a> `WGMMA_ASYNC_RS<__half, float, 64, 256, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L156)

<a id="rule-20de2261b589c"></a> `WGMMA_ASYNC_RS<__half, float, 64, 32, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L96)

<a id="rule-399b4c00ca817"></a> `WGMMA_ASYNC_RS<__half, float, 64, 64, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L116)

<a id="rule-759f256dfef2a"></a> `WGMMA_ASYNC_SS<__half, float, 64, 128, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L146)

<a id="rule-0e299aa000a33"></a> `WGMMA_ASYNC_SS<__half, float, 64, 16, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L86)

<a id="rule-48a4343f29deb"></a> `WGMMA_ASYNC_SS<__half, float, 64, 256, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L166)

<a id="rule-3157e7dc13710"></a> `WGMMA_ASYNC_SS<__half, float, 64, 32, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L106)

<a id="rule-354fee9fd70ff"></a> `WGMMA_ASYNC_SS<__half, float, 64, 64, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L126)

<a id="rule-790fbba63d854"></a> `WGMMA_ASYNC_SS<__nv_bfloat16, float, 64, 128, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L206)

<a id="rule-656db9eeb9d89"></a> `WGMMA_ASYNC_SS<__nv_bfloat16, float, 64, 16, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L176)

<a id="rule-e4eb3affc3da9"></a> `WGMMA_ASYNC_SS<__nv_bfloat16, float, 64, 256, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L216)

<a id="rule-8de15df0f7262"></a> `WGMMA_ASYNC_SS<__nv_bfloat16, float, 64, 32, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L186)

<a id="rule-a7108efcb8f7f"></a> `WGMMA_ASYNC_SS<__nv_bfloat16, float, 64, 64, 16, TransposeA, TransposeB, scaleA, scaleB>::op`。分支 `编译分支 FLASHINFER_ATTENTION_HOPPER_HEADER_CUH_`。缩放项 `scale_d` 取 `init ? ScaleOut::Zero : ScaleOut::One`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/hopper.cuh#L196)

<a id="rule-de2fdf05f261e"></a> `_flash_attn_backward_fake`。块配置 `kBlockM_sm80` 取 `128 if head_size_rounded <= 64 else 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L383)

<a id="rule-90ce1355b12c7"></a> `_flash_attn_backward_fake`。块配置 `kBlockM_sm86` 取 `64 if head_size_rounded <= 192 else 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L384)

<a id="rule-fd5ad85e7b114"></a> `_flash_attn_backward_fake`。分支 `head_size_rounded <= 64`。块配置 `kBlockM_sm90` 取 `96 if is_causal and softcap > 0.0 else 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L375)

<a id="rule-4222d66678d98"></a> `_flash_attn_backward_fake`。分支 `非（head_size_rounded <= 64）；head_size_rounded <= 96`。块配置 `kBlockM_sm90` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L377)

<a id="rule-967f4aed33c53"></a> `_flash_attn_backward_fake`。分支 `非（head_size_rounded <= 64）；非（head_size_rounded <= 96）；head_size_rounded <= 128`。块配置 `kBlockM_sm90` 取 `64 if is_causal or is_local or softcap > 0.0 else 80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L379)

<a id="rule-8b262fc6b2a0a"></a> `_flash_attn_backward_fake`。分支 `非（head_size_rounded <= 64）；非（head_size_rounded <= 96）；非（head_size_rounded <= 128）`。块配置 `kBlockM_sm90` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L381)

<a id="rule-301af6f78a281"></a> `_generate_block_kvcache`。块配置 `num_blocks` 取 `math.ceil(seqlen_k / page_size) * batch_size * 3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L1055)

<a id="rule-76716705df8c6"></a> `_write_ninja_file`。块配置 `blocks` 取 `[config, flags, compile_rule]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/setup.py#L306)

<a id="rule-f960bca46b08a"></a> `_write_ninja_file`。块配置 `blocks` 取 `[config, flags, compile_rule]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/hopper/setup.py#L293)

<a id="rule-740f686292cb3"></a> `attention_pytorch`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_flash_attention_fp8.py#L185)

<a id="rule-475d6e5c9c5f1"></a> `cula_kda_prefill`。分支 `scale is None`。缩放项 `scale` 取 `k.shape[-1] ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/hopper_fused_fwd.py#L261)

<a id="rule-8b23e08b08d13"></a> `flash_attn_with_kvcache`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `(q.shape[-1] + (qv.shape[-1] if qv is not None else 0)) ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/flash_attn_interface.py#L1062)

<a id="rule-da5abcb5d876a"></a> `main`。tile 配置 `num_work_tiles` 取 `nheads_kv * num_requests * math.ceil(query_seqlen / blockM_div_H)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_split_kv.py#L106)

<a id="rule-ac965d3aeaa60"></a> `main`。块配置 `blockM_div_H` 取 `blockM // blockH`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_split_kv.py#L105)

<a id="rule-cba52c090bc38"></a> `main`。块配置 `blockM` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/benchmark_split_kv.py#L104)

<a id="rule-4c382adbfe236"></a> `test_flash_attn_kvcache`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L753)

<a id="rule-e5fe9f1c2216f"></a> `test_flash_attn_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L184)

<a id="rule-42fd0157618a3"></a> `test_flash_attn_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L129)

<a id="rule-8033f8bba9863"></a> `test_flash_attn_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L210)

<a id="rule-28b0f6919352e"></a> `test_flash_attn_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L157)

<a id="rule-d2a4320d2a135"></a> `test_flash_attn_varlen_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L422)

<a id="rule-5e1ce3f2049ef"></a> `test_flash_attn_varlen_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L411)

<a id="rule-149cc09899e69"></a> `test_flash_attn_varlen_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn.py#L447)

<a id="rule-6006412a7004e"></a> `test_flash_attn_varlen_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/test_flash_attn_bwd_determinism.py#L438)

[返回HOPPER 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-c81fd6164)
