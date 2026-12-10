# SM120 · 内核配置如何取值（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f6f24c0bbbe49"></a> `Flash_fwd_kernel_traits`。MMA 组织 `MMA_NSF` 取 `size<2>(typename TiledMmaQK::AtomShape_MNK{}) / SFVectorSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L137)

<a id="rule-c1d9cb03cae0c"></a> `Flash_fwd_kernel_traits`。cluster 配置 `kClusterM` 取 `kClusterM_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L86)

<a id="rule-9bd082e39d1c8"></a> `Flash_fwd_kernel_traits`。warp 数 `kNWarps` 取 `kBlockM == 128 ? 12 : 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L81)

<a id="rule-e4e739b6927e6"></a> `Flash_fwd_kernel_traits`。块配置 `BlockMean` 取 `BlockMean_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L74)

<a id="rule-32534feef5474"></a> `Flash_fwd_kernel_traits`。块配置 `kBlockMPerWG` 取 `kBlockM / 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L84)

<a id="rule-0b511b4990d19"></a> `Flash_fwd_kernel_traits`。块配置 `kBlockM` 取 `kBlockM_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L71)

<a id="rule-3931928fb6521"></a> `Flash_fwd_kernel_traits`。块配置 `kBlockN` 取 `kBlockN_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L72)

<a id="rule-8f2cfe45d4ac3"></a> `Flash_fwd_kernel_traits`。块配置 `kStoreBlockM` 取 `kBlockM`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L75)

<a id="rule-407ff0ec89314"></a> `Flash_fwd_kernel_traits`。流水级数 `EpiStages` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L88)

<a id="rule-19b34547fb0bc"></a> `Flash_fwd_kernel_traits`。流水级数 `kStages` 取 `kStages_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L87)

<a id="rule-e32dde9abfede"></a> `Flash_fwd_kernel_traits`。线程数 `kNThreads` 取 `kNWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/kernel/traits.h#L82)

<a id="rule-6b4e9c9059cc9"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L107)

<a id="rule-87385d91ab66d"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L107)

<a id="rule-003259b18adba"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L107)

<a id="rule-5bfd60a0c9f97"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L137)

<a id="rule-3649fdb965f9b"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L137)

<a id="rule-ba862584d3ed4"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L137)

<a id="rule-7bb70a0bf28cd"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L138)

<a id="rule-33b87e329021a"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L138)

<a id="rule-95e0ea05a62fb"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L138)

<a id="rule-abdf7efb14a18"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L140)

<a id="rule-e85c691cc5271"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L140)

<a id="rule-53902513e8b3a"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L140)

<a id="rule-00d1121dc14bc"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L144)

<a id="rule-1d197f56345cf"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L144)

<a id="rule-8320c4c7fca60"></a> `GemmUniversal`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L144)

<a id="rule-eb19e1c7f1c32"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L145)

<a id="rule-d7d680204ca86"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L145)

<a id="rule-eba9d878ffbee"></a> `GemmUniversal`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L145)

<a id="rule-cec4e8121d8a7"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L141)

<a id="rule-c72f760305b05"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L141)

<a id="rule-997953ac67758"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L141)

<a id="rule-6363936924eb6"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L139)

<a id="rule-18d9d8aa8227b"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L139)

<a id="rule-e0c34b95915c2"></a> `GemmUniversal`。线程数 `MaxThreadsPerBlock` 取 `NumMMAThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L139)

<a id="rule-b5df19307fb96"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L132)

<a id="rule-1abcde6bb009d"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L132)

<a id="rule-9704d33b037f4"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L132)

<a id="rule-f4b079da6b7e9"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L130)

<a id="rule-d6584bdfc3f8f"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L130)

<a id="rule-a48da6a23b391"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L130)

<a id="rule-b2c6d2a117e13"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp * 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L131)

<a id="rule-94433a407fcb5"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L131)

<a id="rule-4e2e2eade4322"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp * 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L131)

<a id="rule-cc7554d276823"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L129)

<a id="rule-6d070c0e87022"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L129)

<a id="rule-b7dfcad4ab656"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm120_gemm_tma_warpspecialized_cooperative_asymmetric_dma.hpp#L129)

<a id="rule-1ff9fb82691ff"></a> `KLoader`。块配置 `BlockMean` 取 `Traits::BlockMean`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L47)

<a id="rule-a49328ff489b0"></a> `KLoader`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_k.cuh#L45)

<a id="rule-658bef3505238"></a> `KVCacheTraits`。tile 配置 `OUT_TILES_PER_HEAD` 取 `D_V / OUT_VEC`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L176)

<a id="rule-0314d8e6d2446"></a> `KVCacheTraits`。warp 数 `N_IO_WARPS` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L164)

<a id="rule-ccac99cf77d1f"></a> `KVCacheTraits`。warp 数 `N_MATH_WARPS` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L163)

<a id="rule-cbfc3efaf5d0b"></a> `KVCacheTraits`。warp 数 `N_TOTAL_WARPS` 取 `N_MATH_WARPS + N_IO_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L165)

<a id="rule-0a381abe6a943"></a> `KVCacheTraits`。warp 配置 `ENTRIES_PER_WARP` 取 `BI / N_MATH_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L170)

<a id="rule-e49b3e9ecf9fb"></a> `KVCacheTraits`。步幅 `OUT_STAGING_STRIDE` 取 `D_V + 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L174)

<a id="rule-8f272398f0d77"></a> `KVCacheTraits`。线程数 `BLOCK_THREADS` 取 `N_TOTAL_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L166)

<a id="rule-3031b8e2d65fc"></a> `KVCacheTraits`。线程数 `IO_THREADS` 取 `N_IO_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L168)

<a id="rule-5b8ba4cdd6005"></a> `KVCacheTraits`。线程数 `MATH_THREADS` 取 `N_MATH_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L167)

<a id="rule-6933b4436883c"></a> `KVCacheTraits<ModelType::DSV3_2>`。tile 配置 `QUANT_TILE` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L53)

<a id="rule-94e65a6feb5ff"></a> `KVCacheTraits<ModelType::DSV3_2>`。步幅 `KV_SMEM_STRIDE` 取 `D_NOPE + SCALE_BYTES_PER_TOKEN`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L70)

<a id="rule-bd65ba47cd51b"></a> `KVCacheTraits<ModelType::DSV3_2>`。步幅 `Q_NOPE_BF16_STRIDE` 取 `D_NOPE + 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L78)

<a id="rule-675f25daf7301"></a> `KVCacheTraits<ModelType::DSV3_2>`。步幅 `Q_NOPE_STRIDE` 取 `D_NOPE + 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L76)

<a id="rule-9c677a0e39084"></a> `KVCacheTraits<ModelType::DSV3_2>`。缩放项 `KV_SCALE_GMEM_OFFSET` 取 `D_NOPE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L65)

<a id="rule-6e2d7d8c39caa"></a> `KVCacheTraits<ModelType::DSV3_2>`。缩放项 `NUM_SCALES` 取 `D_NOPE / QUANT_TILE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L54)

<a id="rule-8adec66d1f16a"></a> `KVCacheTraits<ModelType::DSV3_2>`。缩放项 `SCALE_BYTES_PER_TOKEN` 取 `NUM_SCALES * sizeof(float)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L62)

<a id="rule-69e2734cacc22"></a> `KVCacheTraits<ModelType::DSV3_2>`。缩放项 `SCALE_INLINE` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L61)

<a id="rule-c4dda7042fc03"></a> `KVCacheTraits<ModelType::DSV3_2>`。缩放项 `SCALE_IN_KV_SMEM` 取 `true`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L73)

<a id="rule-d4f8211bc779f"></a> `KVCacheTraits<ModelType::DSV4>`。tile 配置 `QUANT_TILE` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L104)

<a id="rule-36bd204bb50c0"></a> `KVCacheTraits<ModelType::DSV4>`。步幅 `KV_SMEM_STRIDE` 取 `D_NOPE + 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L126)

<a id="rule-032eedf469408"></a> `KVCacheTraits<ModelType::DSV4>`。步幅 `Q_NOPE_BF16_STRIDE` 取 `D_NOPE + 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L133)

<a id="rule-90ff25a1b9387"></a> `KVCacheTraits<ModelType::DSV4>`。步幅 `Q_NOPE_STRIDE` 取 `D_NOPE + 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L132)

<a id="rule-7bf8cb4b0170d"></a> `KVCacheTraits<ModelType::DSV4>`。缩放项 `KV_SCALE_GMEM_OFFSET` 取 `D_NOPE + D_ROPE * sizeof(bf16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L121)

<a id="rule-f230dbf109c59"></a> `KVCacheTraits<ModelType::DSV4>`。缩放项 `NUM_SCALES` 取 `7`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L105)

<a id="rule-55cfe1588696d"></a> `KVCacheTraits<ModelType::DSV4>`。缩放项 `SCALE_BYTES_PER_TOKEN` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L117)

<a id="rule-199b6b7935087"></a> `KVCacheTraits<ModelType::DSV4>`。缩放项 `SCALE_INLINE` 取 `false`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L116)

<a id="rule-5c9231e11fc0c"></a> `KVCacheTraits<ModelType::DSV4>`。缩放项 `SCALE_IN_KV_SMEM` 取 `false`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sparse_mla_sm120/model/kv_cache_traits.cuh#L129)

<a id="rule-a34c6c5d7c822"></a> `LSEWriter`。warp 数 `kNWarps` 取 `Traits::kNWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L33)

<a id="rule-fec866e29af31"></a> `LSEWriter`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L30)

<a id="rule-01fe8a198aa64"></a> `LSEWriter`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L31)

<a id="rule-d93bf1850baf6"></a> `LSEWriter`。线程数 `NumMmaThreads` 取 `kNThreads - cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L35)

<a id="rule-e2112e0a45e9e"></a> `LSEWriter`。线程数 `kNThreads` 取 `kNWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/lse_writer.cuh#L34)

<a id="rule-d5c1f9d8ff1b2"></a> `OutputWriter`。warp 数 `kNWarps` 取 `Traits::kNWarps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L39)

<a id="rule-0b9d78319e4e3"></a> `OutputWriter`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L36)

<a id="rule-58bae7e0d8183"></a> `OutputWriter`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L37)

<a id="rule-a1eee49044a84"></a> `OutputWriter`。线程数 `NumMmaThreads` 取 `kNThreads - cutlass::NumThreadsPerWarpGroup`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L41)

<a id="rule-592a7bdabfb87"></a> `OutputWriter`。线程数 `kNThreads` 取 `kNWarps * cutlass::NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L40)

<a id="rule-3091c780c4508"></a> `OutputWriter::store_zero`。线程数 `kGmemThreadsPerRow` 取 `kHeadDim / kGmemElemsPerLoad`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/epilogue/output_writer.cuh#L125)

<a id="rule-153bbe46337c5"></a> `PVGemmComputer`。块配置 `kBlockK` 取 `get<2>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/pv_gemm.cuh#L56)

<a id="rule-a189655e2c86b"></a> `PVGemmComputer`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/pv_gemm.cuh#L54)

<a id="rule-d5843a2dabacb"></a> `PVGemmComputer`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/pv_gemm.cuh#L55)

<a id="rule-675d2f32b4b95"></a> `Producer`。分支 `编译分支 IS_MLA`。warp 数 `nbMathWarps` 取 `nbMathWarpsA`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L420)

<a id="rule-17b806c8c492a"></a> `Producer`。分支 `编译分支 IS_MLA`。warp 数 `warpsPerGrp` 取 `exactDiv(nbMathWarps, nbMathGrps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mla_sm120.cu#L422)

<a id="rule-3a2fcdace0efe"></a> `QKGemmComputer`。块配置 `kBlockK` 取 `get<2>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/qk_gemm.cuh#L47)

<a id="rule-8895c7861c2ea"></a> `QKGemmComputer`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/qk_gemm.cuh#L45)

<a id="rule-aa1ded22ac6ef"></a> `QKGemmComputer`。块配置 `kBlockN` 取 `get<1>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/consumer/qk_gemm.cuh#L46)

<a id="rule-eb2d354488c4c"></a> `QLoader`。块配置 `kBlockM` 取 `get<0>(TileShape_MNK{})`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/sm120/nvfp4_attention_sm120/compute/producer/load_q.cuh#L44)

<a id="rule-927cd7087976a"></a> `SM120BlockScaledBuilder`。tile 配置 `kTileK` 取 `TileK_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L540)

<a id="rule-623e901baf5b4"></a> `SM120BlockScaledBuilder`。tile 配置 `kTileM` 取 `TileM_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L538)

<a id="rule-6a48cfe825902"></a> `SM120BlockScaledBuilder`。tile 配置 `kTileN` 取 `TileN_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L539)

<a id="rule-6a98b6a09a8c4"></a> `SM120BlockScaledBuilder`。流水级数 `AB_Stages` 取 `Stages_`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cute_sm120_mxfp8_groupwise/sm120_blockscaled/builder.cuh#L534)

[返回SM120 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-261ba1053)
