# SM103 · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-24bed2ecc6c54"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-38cac73bd37dd"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L130)

<a id="rule-b18fe6f694aee"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-8960c47503804"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-6174766419b01"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-1aedb89412da9"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-26257e8cf660c"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L130)

<a id="rule-4baca0149263f"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L130)

<a id="rule-97e692ce3e431"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L130)

<a id="rule-d63c0eda1d3d3"></a> `GemmUniversal`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L130)

<a id="rule-5aef939c9ba2d"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L150)

<a id="rule-e443dc2dd0a25"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-fc99983b06cf8"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L150)

<a id="rule-3875411dce25f"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L150)

<a id="rule-3d4595b4e6b40"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L150)

<a id="rule-949e419454868"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L150)

<a id="rule-9e15cea7f03f7"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-8e5737b75d381"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-cece88506a550"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-4be612158328e"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-ba0194752b4a6"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L193)

<a id="rule-4fb1c135a3e64"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L179)

<a id="rule-d8aa42d15cf6a"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L193)

<a id="rule-f3e33e6ec1da5"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L193)

<a id="rule-3bb6e957f09aa"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L193)

<a id="rule-d37df8495a41b"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L193)

<a id="rule-cf6e7f929977a"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L179)

<a id="rule-9113073f18ccc"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L179)

<a id="rule-bb436ba3a6258"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L179)

<a id="rule-1b88894fb2753"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L179)

<a id="rule-ca1854c2ce700"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L194)

<a id="rule-c6665c1aeeaaf"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L180)

<a id="rule-5f6bf9c8b8403"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L194)

<a id="rule-61bad120a4c14"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L194)

<a id="rule-f54f7ae7f1266"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L194)

<a id="rule-f8f022426cc31"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L194)

<a id="rule-a39da6bdb5aa3"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L180)

<a id="rule-4042f7adbd30b"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L180)

<a id="rule-1c7c1e8e76b4c"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L180)

<a id="rule-f46bd16cbba25"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L180)

<a id="rule-480ce8980ef89"></a> `GemmUniversal`。共享内存配置 `IsNoSmemEpilogue` 取 `is_same_v<cutlass::epilogue::Sm100NoSmem, typename CollectiveEpilogue::DispatchPolicy>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-d7715734e3f98"></a> `GemmUniversal`。共享内存配置 `IsNoSmemEpilogue` 取 `is_same_v<cutlass::epilogue::Sm100NoSmem, typename CollectiveEpilogue::DispatchPolicy>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-fa14918f32c27"></a> `GemmUniversal`。共享内存配置 `IsNoSmemEpilogue` 取 `is_same_v<cutlass::epilogue::Sm100NoSmem, typename CollectiveEpilogue::DispatchPolicy>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-1b618978dd309"></a> `GemmUniversal`。共享内存配置 `IsNoSmemEpilogue` 取 `is_same_v<cutlass::epilogue::Sm100NoSmem, typename CollectiveEpilogue::DispatchPolicy>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-4d2042f186696"></a> `GemmUniversal`。共享内存配置 `IsNoSmemEpilogue` 取 `is_same_v<cutlass::epilogue::Sm100NoSmem, typename CollectiveEpilogue::DispatchPolicy>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L111)

<a id="rule-c8436aa367467"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-974883e5e03c1"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-15a5028371971"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-1e87147048ee4"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-393b81b2a0e35"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-ecfa80b624900"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L158)

<a id="rule-b162cb0e5dc98"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-c04dc9eadc925"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L158)

<a id="rule-4a76cc9b324ca"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L158)

<a id="rule-821c54867db15"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L158)

<a id="rule-a87f0a86670b4"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L158)

<a id="rule-c8cf907037ea9"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-5de91e02dc81c"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-2b9da7ba1fe0c"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-d8a76816e57c6"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-290aec6c09e77"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L142)

<a id="rule-6c1e99a75d87f"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L142)

<a id="rule-d87c9128ff04d"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L142)

<a id="rule-630736588349a"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L142)

<a id="rule-27a44b751a543"></a> `GemmUniversal`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L142)

<a id="rule-0d987c8702ff5"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L159)

<a id="rule-a394eb42bab52"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L149)

<a id="rule-f435ec43626ab"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L159)

<a id="rule-fd50b794e0d1a"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L159)

<a id="rule-9d5bb8becbe2a"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L159)

<a id="rule-2cac1c219e01f"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L159)

<a id="rule-93988038869d3"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L149)

<a id="rule-f2b23173fa200"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L149)

<a id="rule-53b423efd6fc5"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L149)

<a id="rule-1e29a4c6232bc"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L149)

<a id="rule-483353a191406"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L119)

<a id="rule-9a9cf25bd4edd"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L117)

<a id="rule-5e64089c475f4"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L119)

<a id="rule-6e38b672d9906"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L119)

<a id="rule-c05d231666207"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L119)

<a id="rule-3f2f551dcdd74"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L119)

<a id="rule-015da672fd903"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L117)

<a id="rule-850c8dbb99c88"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L117)

<a id="rule-30ad689ecf78a"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L117)

<a id="rule-a6b7155303277"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L117)

<a id="rule-e56698702f5e1"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L118)

<a id="rule-ee571f10434b9"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L116)

<a id="rule-9eb5de8e8afa0"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L118)

<a id="rule-189ca63924c51"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L118)

<a id="rule-a7a20b3a7b002"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L118)

<a id="rule-c9f3c175e0cb7"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L118)

<a id="rule-9a21b242f70f6"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L116)

<a id="rule-76cea3086a30c"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L116)

<a id="rule-efd4c0ec2f7df"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L116)

<a id="rule-83c528a4feb9f"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L116)

<a id="rule-9b77a448067b7"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `3 * NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L152)

<a id="rule-8842000ece0ba"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `3 * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L152)

<a id="rule-0ab8ffe365a53"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `3 * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L152)

<a id="rule-c5288f00d4c44"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `3 * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L152)

<a id="rule-e1f4fd365e9a9"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `3 * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L152)

[返回SM103 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-7a94cf2df)
