# SM90 · 内核配置如何取值（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-00df63da0fe14"></a> `GemmARUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L95)

<a id="rule-6bb8765cdbcee"></a> `GemmARUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L98)

<a id="rule-24d2889bd3234"></a> `GemmARUniversal`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L101)

<a id="rule-fec4a732fd7f2"></a> `GemmARUniversal`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L102)

<a id="rule-d14bb61b51b82"></a> `GemmARUniversal`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L111)

<a id="rule-8dd22a3eecf70"></a> `GemmARUniversal`。线程数 `NumAllReduceThreads` 取 `2 * NumThreadsPerWarp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized_pingpong.hpp#L93)

<a id="rule-64c0ca4098b3e"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L100)

<a id="rule-21aa4be84a326"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L106)

<a id="rule-c709195ff897e"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L100)

<a id="rule-3b440e3992ee1"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L100)

<a id="rule-219306770408e"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L100)

<a id="rule-4ce9ef6a2b09c"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L100)

<a id="rule-f526697f6086b"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L106)

<a id="rule-73842793cd817"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L106)

<a id="rule-d7791b1d5b2a7"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L106)

<a id="rule-2ea0e0b3baa30"></a> `GemmUniversal`。tile 调度方式 `TileSchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L106)

<a id="rule-1c1412c2234e7"></a> `GemmUniversal`。warp 数 `SplitWarps` 取 `cute::is_same_v<typename CollectiveMainloop_::DispatchPolicy::Schedule, KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L84)

<a id="rule-25b5c89ef7a97"></a> `GemmUniversal`。warp 数 `SplitWarps` 取 `cute::is_same_v<typename CollectiveMainloop_::DispatchPolicy::Schedule, KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L84)

<a id="rule-2ea6c06f03d08"></a> `GemmUniversal`。warp 数 `SplitWarps` 取 `cute::is_same_v<typename CollectiveMainloop_::DispatchPolicy::Schedule, KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L84)

<a id="rule-36d0f6fc4865f"></a> `GemmUniversal`。warp 数 `SplitWarps` 取 `cute::is_same_v<typename CollectiveMainloop_::DispatchPolicy::Schedule, KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L84)

<a id="rule-2d5a21d12b1ff"></a> `GemmUniversal`。warp 数 `SplitWarps` 取 `cute::is_same_v<typename CollectiveMainloop_::DispatchPolicy::Schedule, KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L84)

<a id="rule-f28616f96c605"></a> `GemmUniversal`。几何形状 `IsConvProblemShape` 取 `not (cute::is_tuple_v<ProblemShape>&#124;&#124; IsCutlass3ArrayKernel<ProblemShape>::value)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L81)

<a id="rule-84daffdc89811"></a> `GemmUniversal`。几何形状 `IsConvProblemShape` 取 `not (cute::is_tuple_v<ProblemShape>&#124;&#124; IsCutlass3ArrayKernel<ProblemShape>::value)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L81)

<a id="rule-e0ad0c4c71f68"></a> `GemmUniversal`。几何形状 `IsConvProblemShape` 取 `not (cute::is_tuple_v<ProblemShape>&#124;&#124; IsCutlass3ArrayKernel<ProblemShape>::value)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L81)

<a id="rule-9872f7154c5f5"></a> `GemmUniversal`。几何形状 `IsConvProblemShape` 取 `not (cute::is_tuple_v<ProblemShape>&#124;&#124; IsCutlass3ArrayKernel<ProblemShape>::value)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L81)

<a id="rule-41f7f41570484"></a> `GemmUniversal`。几何形状 `IsConvProblemShape` 取 `not (cute::is_tuple_v<ProblemShape>&#124;&#124; IsCutlass3ArrayKernel<ProblemShape>::value)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L81)

<a id="rule-a7437dd041f0f"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L123)

<a id="rule-2c47b0159dd41"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L105)

<a id="rule-a0dd1f02830b8"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L131)

<a id="rule-66c2646a5e6e8"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L106)

<a id="rule-c88855165d3dd"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L123)

<a id="rule-108fda86730e8"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L123)

<a id="rule-15059c0c110c3"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L123)

<a id="rule-1e4b7a2f44f77"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L118)

<a id="rule-f9b7e5875801a"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L123)

<a id="rule-80032cd1f9692"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L131)

<a id="rule-30257f7783bce"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L131)

<a id="rule-c85f02b0262fd"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L131)

<a id="rule-a50d668cf100f"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L118)

<a id="rule-b7c1d506f0d2e"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L131)

<a id="rule-89cb3492c2f7f"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L109)

<a id="rule-e2e10b72a2ac9"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L108)

<a id="rule-8dc005f594798"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L110)

<a id="rule-d126f536c0063"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L113)

<a id="rule-3b666f8460412"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L109)

<a id="rule-97b31e984caf5"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L108)

<a id="rule-0ca3722c860e5"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L109)

<a id="rule-0e53c5b8fc8c8"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L109)

<a id="rule-61f703b06f381"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L113)

<a id="rule-e7dbd22e773e3"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L113)

<a id="rule-21c2ecba50b4c"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L111)

<a id="rule-6ce9334193dfa"></a> `GemmUniversal`。参与组或分组 `NumLoadWarpGroups` 取 `cute::size(GmemTiledCopyA{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L113)

<a id="rule-3b2939767f750"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2 * cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L111)

<a id="rule-05da10e6191f1"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2 * cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L114)

<a id="rule-f64e484bc7863"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2 * cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L114)

<a id="rule-6356efc5d8e60"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2 * cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L114)

<a id="rule-64fda3d8c97ae"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2 * cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L112)

<a id="rule-7729f1fbd2c2e"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2 * cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L114)

<a id="rule-b71847ad308c9"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L132)

<a id="rule-0d731bf6ae025"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L107)

<a id="rule-a5157242e2c72"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L132)

<a id="rule-18076c224f00c"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L132)

<a id="rule-31a81b87ed18e"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L132)

<a id="rule-a9b6376dac5c8"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L119)

<a id="rule-ce99394d53032"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L132)

<a id="rule-187607d1f093a"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L106)

<a id="rule-038413360248b"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L124)

<a id="rule-f575428a357be"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L124)

<a id="rule-c0b1c3d43071a"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L124)

<a id="rule-16d0395cb9419"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L124)

<a id="rule-c63b9d04460d4"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L119)

<a id="rule-ac9ca95c73e14"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `NumMMAThreads / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L124)

<a id="rule-1558152eb8336"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L110)

<a id="rule-966eaef47b4fc"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L109)

<a id="rule-832b840cb2d48"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L110)

<a id="rule-3f3e9acc346b2"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L109)

<a id="rule-8dbbc6e29acae"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L110)

<a id="rule-0fbbf5a9852d0"></a> `GemmUniversal`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L110)

<a id="rule-f4064c9fb2552"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L111)

<a id="rule-1b87bafc5c236"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L110)

<a id="rule-d8e493ccab282"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L112)

<a id="rule-31c8f5685df1e"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L115)

<a id="rule-8edc0269235b4"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L111)

<a id="rule-8f721cfcde9af"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L110)

<a id="rule-8706ae3032189"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L111)

<a id="rule-76dd8d82606e5"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L111)

<a id="rule-b41b03a6860c2"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L115)

<a id="rule-84e690b53a7a0"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L115)

<a id="rule-3f97e5074f38f"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L113)

<a id="rule-62ceaf8ac53bf"></a> `GemmUniversal`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L115)

<a id="rule-b3c3d8e4ee64f"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L117)

<a id="rule-1594cc95b4ade"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma.hpp#L124)

<a id="rule-d1799bf2f8752"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L126)

<a id="rule-cac94d7b5defb"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_cooperative.hpp#L108)

<a id="rule-effb92841260a"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L136)

<a id="rule-8c2ea964f7bff"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized_pingpong.hpp#L109)

<a id="rule-84018374af1f6"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L115)

<a id="rule-9aa3386685260"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_cooperative.hpp#L114)

<a id="rule-0f6e47710561e"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L117)

<a id="rule-77e7d80d2de4b"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized_pingpong.hpp#L120)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
