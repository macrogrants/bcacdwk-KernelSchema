# SM100 · 内核配置如何取值（27）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e767577825e47"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-f1f67fa566301"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L136)

<a id="rule-1d192152abe94"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-00ce101ad876c"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-2d07886722339"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L151)

<a id="rule-318b909327f65"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L151)

<a id="rule-7562511031c1b"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L151)

<a id="rule-dc833516adf6d"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L151)

<a id="rule-90af9081c200e"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L127)

<a id="rule-f6c2dd43386a1"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L127)

<a id="rule-66a76632286bc"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L127)

<a id="rule-eed921d56cbae"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L174)

<a id="rule-49927c57244ea"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L175)

<a id="rule-54ecd01ada4b8"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L187)

<a id="rule-7fea140317f17"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-665574698fb14"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L143)

<a id="rule-a675155a1c17b"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-23ab500dee8c2"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-25c11c5d5d965"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L130)

<a id="rule-8bbb9fa61d68e"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L130)

<a id="rule-44ce4845299a3"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L130)

<a id="rule-652648c3e67b4"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L130)

<a id="rule-75ba83ff6d29e"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L130)

<a id="rule-f9a8f27a00aa2"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L127)

<a id="rule-c73abed725dea"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L127)

<a id="rule-c22d1fcca3c6e"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L127)

<a id="rule-01562f21cc712"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L139)

<a id="rule-3ed88d88fa9bd"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L139)

<a id="rule-f0ddd1a9c9984"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L139)

<a id="rule-755d9010d3e1c"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-a52c1903b4393"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-57a42bd885067"></a> `GemmUniversal`。warp 数 `NumEpilogueWarps` 取 `NumEpilogueThreads / NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-fd6dc1f5b17e2"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L159)

<a id="rule-38c499c3b99ce"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L159)

<a id="rule-49171370d48ab"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L159)

<a id="rule-20c066b272e90"></a> `GemmUniversal`。warp 配置 `EpilogueWarpRegs` 取 `248`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L159)

<a id="rule-2c5f9762f60e5"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L160)

<a id="rule-5345ccd1ba713"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L160)

<a id="rule-6cae59b558701"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L160)

<a id="rule-c07d53fc7eecb"></a> `GemmUniversal`。warp 配置 `NonEpilogueWarpRegs` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L160)

<a id="rule-0c679ebbd35cb"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!(cute::is_same_v<StrideB, InternalStrideB>)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-91b8b38706318"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!(cute::is_same_v<StrideB, InternalStrideB>)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-40fa23576b363"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!(cute::is_same_v<StrideB, InternalStrideB>)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-6671adc033ccf"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!(cute::is_same_v<StrideB, InternalStrideB>)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-2fffe76bf6f2b"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!(cute::is_same_v<StrideB, InternalStrideB>)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L138)

<a id="rule-41d5ddcc0db53"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L134)

<a id="rule-6463050f85831"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L136)

<a id="rule-f347e933fa668"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L135)

<a id="rule-dde3ff45c01f3"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L134)

<a id="rule-05636d50ba421"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L134)

<a id="rule-708159804a8c8"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L134)

<a id="rule-0dcaae38a49a1"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L134)

<a id="rule-05c398c7504ff"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `cutlass::gemm::detail::is_moe_problem_shape<ProblemShape>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L80)

<a id="rule-25a424babdfdf"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `cutlass::gemm::detail::is_moe_problem_shape<ProblemShape>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L80)

<a id="rule-43d4152363515"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `cutlass::gemm::detail::is_moe_problem_shape<ProblemShape>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L80)

<a id="rule-9c28222c0ed09"></a> `GemmUniversal`。参与组或分组 `IsGroupedGemmKernel` 取 `cutlass::gemm::detail::is_moe_problem_shape<ProblemShape>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L91)

<a id="rule-ee8eaf75361ef"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L174)

<a id="rule-7b695c2970e32"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L144)

<a id="rule-efb6ae6d7f0f8"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L158)

<a id="rule-2a2dbaede7f0b"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L132)

<a id="rule-429f2623d874d"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L180)

<a id="rule-6d84ac13df669"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L147)

<a id="rule-4046f9d97d549"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-e1a074e8270af"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L135)

<a id="rule-9e3e1af6d09e6"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L147)

<a id="rule-4a6ee30900dba"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L153)

<a id="rule-d0393b86b9a44"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L157)

<a id="rule-6580ad8b1eacc"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L174)

<a id="rule-b6eb191e53fa3"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L174)

<a id="rule-0ba7e38c85b46"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L174)

<a id="rule-01376dae21ccc"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L157)

<a id="rule-991f1b5c4ff04"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L174)

<a id="rule-343ad807d1dca"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L144)

<a id="rule-4f119e28334ab"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L144)

<a id="rule-b0ae9ef904e0f"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L143)

<a id="rule-bfd09430bcd69"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L144)

<a id="rule-9ab1d8282dc8e"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L144)

<a id="rule-880887495ec73"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L158)

<a id="rule-029356643ba3b"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L158)

<a id="rule-72be83f879212"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L158)

<a id="rule-08d8abc40a392"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L158)

<a id="rule-b380554422f41"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L132)

<a id="rule-f11a7f42679b4"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L132)

<a id="rule-7ca8324a7852b"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L132)

<a id="rule-e9a00e00d3824"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L180)

<a id="rule-af9ffa5cbef84"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L181)

<a id="rule-846c41aec4785"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L193)

<a id="rule-4a13ef2919ed3"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L147)

<a id="rule-48bb5ceae7ac7"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L148)

<a id="rule-296e7f47befac"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L147)

<a id="rule-d8cc910e13704"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L147)

<a id="rule-3e27d3ab75aae"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-574fe2e14f0a2"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-d2a680abf7802"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-404999cf0764d"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-0ae2edd4cb328"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L137)

<a id="rule-c9d63b4d60025"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L135)

<a id="rule-e7576b6ffb02a"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L135)

<a id="rule-eae466732908e"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L135)

<a id="rule-821ea84377a30"></a> `GemmUniversal`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L147)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
