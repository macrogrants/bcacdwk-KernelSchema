# SM90 · 内核配置如何取值（22）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8dc2f01b2d5b9"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L166)

<a id="rule-98c1d2c800e1a"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L166)

<a id="rule-901ec796a1c23"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L166)

<a id="rule-2c37873037abf"></a> `TileSchedulerResponseGetter`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L165)

<a id="rule-0d68a917db447"></a> `TileSchedulerResponseGetter`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L172)

<a id="rule-9e81479899bed"></a> `TileSchedulerResponseGetter`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L171)

<a id="rule-88bba36b3d2f8"></a> `TileSchedulerResponseGetter`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L172)

<a id="rule-4dcf8130c3064"></a> `TileSchedulerResponseGetter`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L172)

<a id="rule-6504cbf4069cb"></a> `TileSchedulerResponseGetter`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L171)

<a id="rule-0ffe4cd691683"></a> `TileSchedulerResponseGetter`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L171)

<a id="rule-b676543696d1c"></a> `TileSchedulerResponseGetter`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L171)

<a id="rule-b16835d87ebe2"></a> `TileSchedulerResponseGetter`。寄存器项 `LoadRegisterRequirement` 取 `40`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L170)

<a id="rule-74f9f6124bb6c"></a> `TileSchedulerResponseGetter`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L173)

<a id="rule-a91866be6bb91"></a> `TileSchedulerResponseGetter`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L172)

<a id="rule-024ed48c72c7b"></a> `TileSchedulerResponseGetter`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L173)

<a id="rule-5b48ea0374542"></a> `TileSchedulerResponseGetter`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L173)

<a id="rule-ca7e0f595c91b"></a> `TileSchedulerResponseGetter`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L172)

<a id="rule-227c6d69df407"></a> `TileSchedulerResponseGetter`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L172)

<a id="rule-1da1c019e30e3"></a> `TileSchedulerResponseGetter`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L172)

<a id="rule-0a02c286c1910"></a> `TileSchedulerResponseGetter`。寄存器项 `MmaRegisterRequirement` 取 `232`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L171)

<a id="rule-9f32e95bf1e91"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-919e910bfc24e"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-52ff53e4a6945"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-ab98e269ed846"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-c66994b3216a1"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-7251150abf597"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L128)

<a id="rule-dfb108459eff6"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L127)

<a id="rule-b288c4daeadce"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-bfeecd03e8eec"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-7933b03d32b2a"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-bfb151eb4f220"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L128)

<a id="rule-4bd0e21463773"></a> `TileSchedulerResponseGetter`。对齐要求 `MinTensorMapWorkspaceAlignment` 取 `64`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L127)

<a id="rule-0a83e1e435a27"></a> `TileSchedulerResponseGetter`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L178)

<a id="rule-1e17c5f0ca00c"></a> `TileSchedulerResponseGetter`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L178)

<a id="rule-fa36a0f6d4ab0"></a> `TileSchedulerResponseGetter`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L178)

<a id="rule-43409ab19aaf7"></a> `TileSchedulerResponseGetter`。流水级数 `StagesPerMathWarpGroup` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L177)

<a id="rule-2ddaeb49ecb1d"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumMmaWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L165)

<a id="rule-c945f5d53a404"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumMmaWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L165)

<a id="rule-d25b2d931d3fa"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumMmaWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L165)

<a id="rule-1d0d364f101a1"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumMmaWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L165)

<a id="rule-eeab05dbf8093"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumMmaWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L165)

<a id="rule-e144c1a73a76c"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumMmaWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L164)

<a id="rule-ad84e91996c88"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `NumMmaThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L166)

<a id="rule-4e1c398141f43"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `NumMmaThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L166)

<a id="rule-8715bd08dd95b"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `NumMmaThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L166)

<a id="rule-0cc43fb4567e7"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `NumMmaThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L166)

<a id="rule-422eea7a4b92d"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `NumMmaThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L166)

<a id="rule-fce20fec6f7ce"></a> `TileSchedulerResponseGetter`。线程数 `MaxThreadsPerBlock` 取 `NumMmaThreads + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L165)

<a id="rule-a1d55e9f31f1c"></a> `TileSchedulerResponseGetter`。线程数 `NumMmaThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L164)

<a id="rule-ca0c6ec7145dc"></a> `TileSchedulerResponseGetter`。线程数 `NumMmaThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L164)

<a id="rule-5436ebc65d913"></a> `TileSchedulerResponseGetter`。线程数 `NumMmaThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L164)

<a id="rule-c91e08b12765d"></a> `TileSchedulerResponseGetter`。线程数 `NumMmaThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L164)

<a id="rule-bb46f45142b3b"></a> `TileSchedulerResponseGetter`。线程数 `NumMmaThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L164)

<a id="rule-7de2a8f8ea4f2"></a> `TileSchedulerResponseGetter`。线程数 `NumMmaThreads` 取 `size(TiledMma{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L163)

<a id="rule-8415da27aaadc"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L168)

<a id="rule-e1ffccca022d2"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L167)

<a id="rule-47fd66878a142"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L168)

<a id="rule-1e91d642b588c"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L168)

<a id="rule-ab113212ba792"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L168)

<a id="rule-1661cfa0fe259"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L168)

<a id="rule-b2423b389d41f"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_cooperative.hpp#L167)

<a id="rule-99ec9e98672c9"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L167)

<a id="rule-4bb27b5e761eb"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L167)

<a id="rule-64f33adefcebf"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L167)

<a id="rule-0536e4f32599a"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L167)

<a id="rule-93bf7a53164f6"></a> `TileSchedulerResponseGetter`。线程数 `NumProducerThreads` 取 `CollectiveMainloop::NumProducerThreadEvents`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_array_tma_warpspecialized_pingpong.hpp#L166)

<a id="rule-57528435d3ea0"></a> `Traits`。块配置 `BLOCK_SIZE_M` 取 `Config::BLOCK_SIZE_M`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L17)

<a id="rule-888c1e0bef495"></a> `Traits`。块配置 `PAGE_BLOCK_SIZE` 取 `Config::PAGE_BLOCK_SIZE`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L18)

<a id="rule-660b01cbc5a5f"></a> `Traits`。线程数 `NUM_THREADS` 取 `256`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/dense/traits.h#L22)

<a id="rule-67149fca8b14d"></a> `UniversalTranspositionOperandB::operator()`。几何形状 `CopyTileShape` 取 `make_shape(size<0>(tCsB), Int< size<1>(tCsB) / CopySteps >{}, size<2>(tCsB))`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L215)

<a id="rule-509240c8efcdb"></a> `UniversalTranspositionOperandB::operator()`。几何形状 `CopyTileShape` 取 `make_shape(size<0>(tCsB), Int< size<1>(tCsB) / CopySteps >{}, size<2>(tCsB))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L215)

<a id="rule-4fce8fdc03116"></a> `UniversalTranspositionOperandB::operator()`。几何形状 `CopyTileShape` 取 `make_shape(size<0>(tCsB), Int< size<1>(tCsB) / CopySteps >{}, size<2>(tCsB))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L215)

<a id="rule-9e688f614e059"></a> `UniversalTranspositionOperandB::operator()`。几何形状 `CopyTileShape` 取 `make_shape(size<0>(tCsB), Int< size<1>(tCsB) / CopySteps >{}, size<2>(tCsB))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L215)

<a id="rule-837a2aabdeb1f"></a> `UniversalTranspositionOperandB::operator()`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L171)

<a id="rule-5ef6b9cddd703"></a> `UniversalTranspositionOperandB::operator()`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L171)

<a id="rule-7d388b170f702"></a> `UniversalTranspositionOperandB::operator()`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L171)

<a id="rule-d005df1ddb734"></a> `UniversalTranspositionOperandB::operator()`。参与组或分组 `NumMathWarpGroup` 取 `CUTE_STATIC_V(size(TiledMma{})) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L171)

<a id="rule-03d166826fd0f"></a> `UniversalTranspositionOperandB::operator()`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L175)

<a id="rule-abdebb2173684"></a> `UniversalTranspositionOperandB::operator()`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L175)

<a id="rule-ff96ae35f16ab"></a> `UniversalTranspositionOperandB::operator()`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L175)

<a id="rule-6c6d98f9fc2e1"></a> `UniversalTranspositionOperandB::operator()`。参与组或分组 `WarpgroupTileSize` 取 `size<1>(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L175)

<a id="rule-a8e9c6b1b3744"></a> `UniversalTranspositionOperandB::operator()`。线程布局 `WarpgroupThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<NumThreadsPerWarpGroup / WarpThreadShapeN>{}))`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L199)

<a id="rule-31513a2339a85"></a> `UniversalTranspositionOperandB::operator()`。线程布局 `WarpgroupThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<NumThreadsPerWarpGroup / WarpThreadShapeN>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L199)

<a id="rule-cdacfc28361e5"></a> `UniversalTranspositionOperandB::operator()`。线程布局 `WarpgroupThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<NumThreadsPerWarpGroup / WarpThreadShapeN>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L199)

<a id="rule-5de00fe900f2a"></a> `UniversalTranspositionOperandB::operator()`。线程布局 `WarpgroupThreadLayout` 取 `make_layout(make_shape(Int<WarpThreadShapeN>{}, Int<NumThreadsPerWarpGroup / WarpThreadShapeN>{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L199)

<a id="rule-212c3dcf51732"></a> `UniversalTranspositionOperandB::operator()`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L178)

<a id="rule-4c311174c7cc6"></a> `UniversalTranspositionOperandB::operator()`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L178)

<a id="rule-dd784528d8846"></a> `UniversalTranspositionOperandB::operator()`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L178)

<a id="rule-bbc59cbe71136"></a> `UniversalTranspositionOperandB::operator()`。线程数 `WarpThreadShapeN` 取 `BytesPerSmemSwizzleUnit / sizeof(ElementB)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/collective/sm90_wgmma_transpose.hpp#L178)

<a id="rule-3aab0e35234d9"></a> `Unused`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/utils/unused.hpp#L40)

<a id="rule-4587ff9eabdd4"></a> `XV`。分支 `编译分支 !(IS_MLA)`。warp 数 `nbQLdWarps` 取 `needInputCvt ? nbIOWarps - 2 : 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha_sm90.cu#L239)

<a id="rule-541cd9f9b7b67"></a> `_FullyFusedDeltaRuleSm90.__call__`。数据类型 `dtype_bytes` 取 `self.dtype.width // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1818)

<a id="rule-b6653f91ce6be"></a> `_FullyFusedDeltaRuleSm90.can_implement`。对齐要求 `alignment` 取 `16 // element_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L113)

<a id="rule-65504fadb0e9c"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`。线程布局 `thread_idx` 取 `tidx - cutlass.Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L724)

<a id="rule-34d1ed7487e27"></a> `_FullyFusedDeltaRuleSm90.get_register_requirements`。寄存器项 `aux_registers` 取 `128 - load_registers`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L68)

<a id="rule-20b6a693690b2"></a> `_FullyFusedDeltaRuleSm90.get_register_requirements`。寄存器项 `load_registers` 取 `40 - 2 * reg_alloc_granularity`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L67)

<a id="rule-9665134fd4f23"></a> `_FullyFusedDeltaRuleSm90.get_register_requirements`。寄存器项 `total_registers` 取 `round_down(64 * 1024 // min_blocks_per_multiprocessor, max_threads_per_block * reg_alloc_granularity) // threads_per_warp_group`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L69)

<a id="rule-c2f7daa11ca68"></a> `_FullyFusedDeltaRuleSm90.kernel`。参与组或分组 `NUM_AUX_MMA_WARP_GROUPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1952)

<a id="rule-28a4a1129e2b9"></a> `_FullyFusedDeltaRuleSm90.kernel`。参与组或分组 `NUM_LOAD_WARP_GROUPS` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1950)

<a id="rule-34e4837a71b31"></a> `_FullyFusedDeltaRuleSm90.kernel`。参与组或分组 `NUM_STATE_MMA_WARP_GROUPS` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1951)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
