# SM90 · 内核配置如何取值（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6ea237047320e"></a> `CollectiveBuilder`。参与组或分组 `NumLoadWarpGroups` 取 `cute::is_same_v<KernelScheduleType, KernelCpAsyncWarpSpecialized> ? 2 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L815)

<a id="rule-e1c86930a4b26"></a> `CollectiveBuilder`。对齐要求 `SmemAlignment` 取 `static_cast<int>(cute::max(SmemAlignmentA, SmemAlignmentB))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L454)

<a id="rule-f21c3df2b7685"></a> `CollectiveBuilder`。对齐要求 `SmemAlignment` 取 `static_cast<int>(cute::max(SmemAlignmentA, SmemAlignmentB))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L447)

<a id="rule-98aaf0f4001af"></a> `CollectiveBuilder`。对齐要求 `SmemAlignment` 取 `static_cast<int>(cute::max(SmemAlignmentA, SmemAlignmentB))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L454)

<a id="rule-21de24485a6b9"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1100)

<a id="rule-883f06e890296"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1093)

<a id="rule-83d92121692c4"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1100)

<a id="rule-44058f2d88d43"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1098)

<a id="rule-855945972be05"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1091)

<a id="rule-4ff0941d4265d"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1098)

<a id="rule-82f3b0183364c"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1099)

<a id="rule-358347f2a543c"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1092)

<a id="rule-88d4735c9f5e8"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1099)

<a id="rule-20568c4726524"></a> `CollectiveBuilder`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape_MNK{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1149)

<a id="rule-2987a3c418f6a"></a> `CollectiveBuilder`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape_MNK{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1141)

<a id="rule-1437abd3a4749"></a> `CollectiveBuilder`。缩放项 `ScaleMsPerTile` 取 `size<0>(TileShape_MNK{}) / ScaleGranularityM`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1149)

<a id="rule-bade2712c8b1c"></a> `CollectiveBuilder`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape_MNK{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1150)

<a id="rule-0f48d1e84a083"></a> `CollectiveBuilder`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape_MNK{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1142)

<a id="rule-37ae9d31d5af1"></a> `CollectiveBuilder`。缩放项 `ScaleNsPerTile` 取 `size<1>(TileShape_MNK{}) / ScaleGranularityN`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1150)

<a id="rule-0b7ec54b27c41"></a> `CollectiveBuilderMixedInput`。共享内存配置 `KernelSmemCarveout` 取 `static_cast<int>(TensorMapStorage)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L182)

<a id="rule-e9bfbf1949683"></a> `CollectiveBuilderMixedInput`。对齐要求 `SmemAlignment` 取 `static_cast<int>(cute::max(SmemAlignmentA, SmemAlignmentB))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L178)

<a id="rule-c130ab89b4c2f"></a> `CollectiveConv`。数量 `NumTensorDimensions` 取 `NumSpatialDimensions + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L95)

<a id="rule-e722cc8ffd02d"></a> `CollectiveConv`。数量 `NumTensorDimensions` 取 `NumSpatialDimensions + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L96)

<a id="rule-8d0f1eb4da571"></a> `CollectiveConv`。数量 `NumTensorDimensions` 取 `NumSpatialDimensions + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm90_implicit_gemm_gmma_ss_warpspecialized.hpp#L95)

<a id="rule-b4b0ec05c2e15"></a> `CollectiveMainloopBwdSm90`。D 的元素对齐 `SmemAlignmentdS` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutPdS{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L271)

<a id="rule-09b2e1149dd8c"></a> `CollectiveMainloopBwdSm90`。MMA 组织 `Mma_dKV_is_RS` 取 `AtomLayoutMSdP == 1 && AtomLayoutNdKV == NumMmaWarpGroups && SdP_swapAB && !dKV_swapAB`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L75)

<a id="rule-ca917a1e0d971"></a> `CollectiveMainloopBwdSm90`。MMA 组织 `Mma_dQ_is_RS` 取 `AtomLayoutMSdP == NumMmaWarpGroups && AtomLayoutMdQ == NumMmaWarpGroups && !SdP_swapAB && !dQ_swapAB`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L76)

<a id="rule-5727eacca4fc5"></a> `CollectiveMainloopBwdSm90`。MMA 组织 `Slice_dQKV_Mma` 取 `kHeadDim == 256 && !dQacc_use_TMA && dQ_swapAB && AtomLayoutMdQ == 1 && NumMmaWarpGroups == 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L267)

<a id="rule-d75d15c2d8f43"></a> `CollectiveMainloopBwdSm90`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L59)

<a id="rule-2d6a010f09828"></a> `CollectiveMainloopBwdSm90`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L60)

<a id="rule-d22d0dab509b6"></a> `CollectiveMainloopBwdSm90`。对齐要求 `SmemAlignmentP` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutPdS{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L270)

<a id="rule-353f794faa8e1"></a> `CollectiveMainloopBwdSm90`。对齐要求 `SmemAlignmentQKVdO` 取 `kHeadDim % 256 == 0 ? 256 : 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L273)

<a id="rule-a7cfe14133581"></a> `CollectiveMainloopBwdSm90`。对齐要求 `SmemAlignmentV` 取 `!Mma_dP_is_RS ? SmemAlignmentQKVdO : cutlass::detail::alignment_for_swizzle(SmemLayoutV{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L274)

<a id="rule-d4080b7ad7209"></a> `CollectiveMainloopBwdSm90`。掩码或有效范围 `SeparateMaskingIterations` 取 `kHeadDim <= 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L257)

<a id="rule-10301de75cab2"></a> `CollectiveMainloopBwdSm90`。流水级数 `Q_dO_same_stages` 取 `kStages == kStages_dO`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L57)

<a id="rule-9374a018b17a5"></a> `CollectiveMainloopBwdSm90`。流水级数 `kStages_dO` 取 `Stages_dO`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L38)

<a id="rule-0a67ac08bca1b"></a> `CollectiveMainloopBwdSm90`。流水级数 `kStages_dS` 取 `Stages_dS`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L39)

<a id="rule-7e9a6cb192b34"></a> `CollectiveMainloopBwdSm90`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L37)

<a id="rule-fe099a95d53dc"></a> `CollectiveMainloopBwdSm90`。线程数 `NumMmaThreads` 取 `NumMmaWarpGroups * cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L69)

<a id="rule-a10c4f344a346"></a> `CollectiveMainloopBwdSm90`。线程数 `NumProducerThreads` 取 `cutlass::NumThreadsPerWarp * 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L70)

<a id="rule-28b5e18a225a0"></a> `CollectiveMainloopBwdSm90::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L460)

<a id="rule-c4ebb366abe55"></a> `CollectiveMainloopBwdSm90::mma`。参与组或分组 `MmaWarpGroups` 取 `NumMmaThreads / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L736)

<a id="rule-01f74b3605e7e"></a> `CollectiveMainloopBwdSm90::mma`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L1015)

<a id="rule-c4c90d0d7a73c"></a> `CollectiveMainloopBwdSm90::mma`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L1016)

<a id="rule-7657e7ac2d871"></a> `CollectiveMainloopBwdSm90::mma`。线程布局 `kStatsPerThread` 取 `cute::ceil_div(decltype(size(tLSEsLSE))::value, 8)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L790)

<a id="rule-442a347e0e453"></a> `CollectiveMainloopBwdSm90::mma`。分支 `条件分支 ((Is_causal &#124;&#124; Is_local) && SeparateMaskingIterations)`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L1007)

<a id="rule-29e45397a8e82"></a> `CollectiveMainloopBwdSm90::store_dq`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L630)

<a id="rule-ef8e9ac29e3a9"></a> `CollectiveMainloopBwdSm90::store_dq`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_bwd_sm90_tma_gmma_ws.hpp#L631)

<a id="rule-11007c00601bf"></a> `CollectiveMainloopFwdSm90`。MMA 组织 `MmaPV_use_RS_WG1` 取 `!MmaPV_is_RS && kHeadDim == 64 && kHeadDimV == 512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L87)

<a id="rule-1ea2cb0f308f9"></a> `CollectiveMainloopFwdSm90`。MMA 组织 `MmaQK_is_RS` 取 `false`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L81)

<a id="rule-236b8ffeed5b8"></a> `CollectiveMainloopFwdSm90`。参与组或分组 `NumMmaWarpGroups` 取 `NumMmaThreads / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L124)

<a id="rule-1c4f80b77ab2f"></a> `CollectiveMainloopFwdSm90`。块配置 `kBlockKGmem` 取 `(kBytePerHalfRow % 128 == 0 ? 128 : (kBytePerHalfRow % 64 == 0 ? 64 : 32)) / sizeof(Element)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L221)

<a id="rule-894b459e7e1da"></a> `CollectiveMainloopFwdSm90`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L68)

<a id="rule-7a53eaec39be2"></a> `CollectiveMainloopFwdSm90`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L69)

<a id="rule-c73b4bf9e13b3"></a> `CollectiveMainloopFwdSm90`。对齐要求 `SmemAlignmentK` 取 `Use_TMA_KV && !AppendKV ? 128 : cutlass::detail::alignment_for_swizzle(SmemLayoutK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L295)

<a id="rule-22714b15e4409"></a> `CollectiveMainloopFwdSm90`。对齐要求 `SmemAlignmentP` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutP{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L299)

<a id="rule-456eb92a22579"></a> `CollectiveMainloopFwdSm90`。对齐要求 `SmemAlignmentQ` 取 `Use_TMA_Q && !MmaQK_is_RS ? 128 : cutlass::detail::alignment_for_swizzle(SmemLayoutQ{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L294)

<a id="rule-8b3eb796be257"></a> `CollectiveMainloopFwdSm90`。对齐要求 `SmemAlignmentQv` 取 `Use_TMA_Q ? 128 : cutlass::detail::alignment_for_swizzle(SmemLayoutQv{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L297)

<a id="rule-3ddb35ba6abe2"></a> `CollectiveMainloopFwdSm90`。对齐要求 `SmemAlignmentV` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutVtMma{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L338)

<a id="rule-d947d8de577a3"></a> `CollectiveMainloopFwdSm90`。对齐要求 `SmemAlignmentVtNoTranspose` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutVt{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L296)

<a id="rule-a141fc0f248fe"></a> `CollectiveMainloopFwdSm90`。对齐要求 `SmemAlignmentVt` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutVt{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L337)

<a id="rule-7a2965241e227"></a> `CollectiveMainloopFwdSm90`。流水级数 `kStages` 取 `Stages`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L36)

<a id="rule-a2fc66d2ba8f7"></a> `CollectiveMainloopFwdSm90`。线程数 `NumMmaThreadsQK` 取 `size(TiledMmaQK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L119)

<a id="rule-95ff08e87ee94"></a> `CollectiveMainloopFwdSm90`。线程数 `NumMmaThreads` 取 `size(TiledMmaPV{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L120)

<a id="rule-be20f12b28a90"></a> `CollectiveMainloopFwdSm90`。线程数 `NumProducerThreads` 取 `!Transpose_V && Use_TMA_KV && Use_TMA_Q ? cutlass::NumThreadsPerWarp : cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L121)

<a id="rule-1eae02b3c301a"></a> `CollectiveMainloopFwdSm90`。线程数 `kGmemThreadsPerRow` 取 `kBlockKGmem / kGmemElemsPerLoad`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L222)

<a id="rule-7ec852234e29f"></a> `CollectiveMainloopFwdSm90`。缩放项 `RescaleOBeforeGemm` 取 `kHeadDim > 128 && (!Is_FP8 &#124;&#124; V_colmajor) && IntraWGOverlap`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L356)

<a id="rule-fe681788fbf46"></a> `CollectiveMainloopFwdSm90::load`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L650)

<a id="rule-7d857bf5dc134"></a> `CollectiveMainloopFwdSm90::load`。warp 配置 `SingleProducerWarp` 取 `NumProducerThreads == cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L797)

<a id="rule-6f12a41047396"></a> `CollectiveMainloopFwdSm90::load_kv_new`。cluster 配置 `cluster_shape_x` 取 `get<0>(ClusterShape())`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1479)

<a id="rule-823b9d605745b"></a> `CollectiveMainloopFwdSm90::load_kv_new`。warp 配置 `SingleProducerWarp` 取 `NumProducerThreads == cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1519)

<a id="rule-bc4b58d61f836"></a> `CollectiveMainloopFwdSm90::mma`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMmaPV{}) / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1014)

<a id="rule-b53b6aa9aab13"></a> `CollectiveMainloopFwdSm90::mma`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L968)

<a id="rule-21e8afeaccfe5"></a> `CollectiveMainloopFwdSm90::mma`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L969)

<a id="rule-6173936114385"></a> `CollectiveMainloopFwdSm90::mma_pv`。参与组或分组 `MmaWarpGroups` 取 `size(TiledMmaPV{}) / cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1383)

<a id="rule-81892e8e493f9"></a> `CollectiveMainloopFwdSm90::store_kv_new`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/mainloop_fwd_sm90_tma_gmma_ws.hpp#L1590)

<a id="rule-6954a751ef53e"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L205)

<a id="rule-e09276141a85f"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L365)

<a id="rule-0cdd97bdd7a36"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L261)

<a id="rule-1851fb50d7f87"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L261)

<a id="rule-0a9006529481e"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L211)

<a id="rule-6f461b752646d"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L210)

<a id="rule-f841f6cab0851"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L210)

<a id="rule-2cab13c979025"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L277)

<a id="rule-ed3e5eae7e700"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L277)

<a id="rule-5a89b1e3efc84"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L282)

<a id="rule-5ff1c82ce4a80"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L207)

<a id="rule-4b1fe8fc01717"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L367)

<a id="rule-b6143aaa55eaf"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L262)

<a id="rule-f4c08e22171a3"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input.hpp#L262)

<a id="rule-2a5657294718c"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L213)

<a id="rule-7bed16b6eccaa"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L212)

<a id="rule-7f09bc3dc766b"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized.hpp#L212)

<a id="rule-2bddd7f5a684e"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L279)

<a id="rule-88253b077f913"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L279)

<a id="rule-83ee24fd810e2"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L284)

<a id="rule-a94f679833c46"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L124)

<a id="rule-de3c940708724"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L124)

<a id="rule-5a0a4e8e08801"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized.hpp#L125)

<a id="rule-aabd1ec586d90"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_sparse_mma_tma_gmma_ss_warpspecialized_fp8.hpp#L126)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
