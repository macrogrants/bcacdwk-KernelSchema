# SM103 · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1145f6da0fb0a"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `IsNoSmemEpilogue ? 0 : 3 * NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-8e4dd2cf65388"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `IsNoSmemEpilogue ? 0 : 3 * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-63e769d2baed1"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `IsNoSmemEpilogue ? 0 : 3 * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-c4b739c5a1035"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `IsNoSmemEpilogue ? 0 : 3 * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-5ce5a04ee3332"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `IsNoSmemEpilogue ? 0 : 3 * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-b69c61f9989f5"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `IsNoSmemEpilogue ? 0 : NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-eff607f9d2422"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `IsNoSmemEpilogue ? 0 : NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-c06ebc64c77e9"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `IsNoSmemEpilogue ? 0 : NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-34b2a55aae519"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `IsNoSmemEpilogue ? 0 : NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-d1da88c76fd85"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `IsNoSmemEpilogue ? 0 : NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-accc9f3ff679a"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L151)

<a id="rule-e745c6832c378"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L151)

<a id="rule-4ac673e81d288"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L151)

<a id="rule-453db21097bd3"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L151)

<a id="rule-23ace9e6feeda"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L151)

<a id="rule-d2d70147e8459"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-4c6c31164e398"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L139)

<a id="rule-0f4d256d0dd29"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-20ecd45d5689c"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-9f8401af3c70e"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-8fe7226d7664b"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L149)

<a id="rule-b8c4dda360407"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L139)

<a id="rule-7c27989b5d1e4"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L139)

<a id="rule-83b84e53fd3ca"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L139)

<a id="rule-f5c9fcda69dea"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L139)

<a id="rule-14d945a4b9dc5"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L146)

<a id="rule-b6127c0172bc5"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L136)

<a id="rule-c285ffdfbf170"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L146)

<a id="rule-eb77f584650aa"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L146)

<a id="rule-3a5c2f20cb384"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L146)

<a id="rule-a47d80f31d0bf"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L146)

<a id="rule-14d3bdb00d5cd"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L136)

<a id="rule-399cd050a00d3"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L136)

<a id="rule-c8247fa74abe9"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L136)

<a id="rule-4c5689ead4e68"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L136)

<a id="rule-b016f9dd5633d"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L147)

<a id="rule-2cffd219ef8d3"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L137)

<a id="rule-5e26eead2f6be"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L147)

<a id="rule-8346269a9b91d"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L147)

<a id="rule-f7754b0a7bbd7"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L147)

<a id="rule-5aa4dbcc95ed6"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L147)

<a id="rule-229065701dfca"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L137)

<a id="rule-5a63fc64ef811"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L137)

<a id="rule-77752ed15e439"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L137)

<a id="rule-db8b9ddb62308"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L137)

<a id="rule-488355c7df558"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L148)

<a id="rule-9108716c21b23"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-f31cef2517aea"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L148)

<a id="rule-c86bfaf3f1ca9"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L148)

<a id="rule-bb29774762fb8"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L148)

<a id="rule-07d9407305acc"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L148)

<a id="rule-3581f336dcef4"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-b12123d523fd4"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-fb0e410bab141"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-2b909125e5cf0"></a> `GemmUniversal`。线程数 `NumMainloopSFLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-80f0dc9eb86e2"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L145)

<a id="rule-d877c97bbd59d"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L135)

<a id="rule-959cccdf54037"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L145)

<a id="rule-492a7592388c9"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L145)

<a id="rule-45359bc95e5ee"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L145)

<a id="rule-f9ede6965ecff"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L145)

<a id="rule-196c93f850e2f"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L135)

<a id="rule-18ef7aa60072f"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L135)

<a id="rule-a3769353556f4"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L135)

<a id="rule-3aad0df41dfe5"></a> `GemmUniversal`。线程数 `NumSchedThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L135)

<a id="rule-ad82822f04e71"></a> `SMTypeAdapter_sm103`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。A 以元素计的对齐数等于 128 除以 `ElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L115)

<a id="rule-9479f1d8ff16a"></a> `SMTypeAdapter_sm103`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。B 以元素计的对齐数等于 128 除以 `ElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L119)

<a id="rule-c58bcbb7bebc2"></a> `SMTypeAdapter_sm103`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。C 以元素计的对齐数等于 128 除以 `OutElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm103.h#L123)

<a id="rule-b01827fbff00a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.Sm103BlockScaledBasicChunk.__post_init__`。分支 `self.major_mode == cute.nvgpu.OperandMajorMode.K`。几何形状 `atom_shape` 取 `((8, 4, 4), (self.sf_vec_size, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1840)

<a id="rule-6dea50465765a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.Sm103BlockScaledBasicChunk.__post_init__`。分支 `self.major_mode == cute.nvgpu.OperandMajorMode.K`。步幅 `atom_stride` 取 `((16, 128, 4), (0, 1))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1841)

<a id="rule-c98d6a3210ca2"></a> `Sm103BlockScaledPersistentDenseGemmKernel.Sm103BlockScaledBasicChunk.__post_init__`。分支 `非（self.major_mode == cute.nvgpu.OperandMajorMode.K）`。几何形状 `atom_shape` 取 `((self.sf_vec_size, 4), (8, 4, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1843)

<a id="rule-9ad791eac3e1f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.Sm103BlockScaledBasicChunk.__post_init__`。分支 `非（self.major_mode == cute.nvgpu.OperandMajorMode.K）`。步幅 `atom_stride` 取 `((0, 1), (16, 128, 4))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1844)

<a id="rule-9d4eb150f813e"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L127)

<a id="rule-86dbfd844e322"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.epilogue_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L136)

<a id="rule-4bebbd3c4cea9"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L142)

<a id="rule-1ad85181e13d3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_ab_warp_id` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L143)

<a id="rule-fb1782c612532"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_sf_warp_id` 取 `6`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L144)

<a id="rule-b40c8e0b6caac"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len((self.mma_warp_id, self.tma_ab_warp_id, self.tma_sf_warp_id, *self.epilogue_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L145)

<a id="rule-8ad6c2005b410"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__init__`。缓冲区 `self.sf_buffers_per_tile_k` 取 `4 if self.sf_vec_size == 16 else 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L163)

<a id="rule-0e606ad4930d2"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2162)

<a id="rule-ab5caebbc8e6b"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`。scale factor 配置 `sf_bytes_per_stage` 取 `cute.size_in_bytes(sf_dtype, sfa_smem_layout_staged_one) + cute.size_in_bytes(sf_dtype, sfb_smem_layout_staged_one)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2103)

<a id="rule-4a8ddf9831c83"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity // occupancy - (mbar_helpers_bytes + sf_bytes_per_stage + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2109)

<a id="rule-bc01769e1ddf8"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_acc_stage` 取 `1 if mma_tiler[1] == 256 else 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2053)

<a id="rule-82e4715bbe422"></a> `Sm103BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_c_stage` 取 `2 if use_tma_store else 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2056)

<a id="rule-1acce24679475"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.epi_tile` 取 `(self.cta_tile_shape_mnk[0], 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L244)

<a id="rule-93f5f5e821b46"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_sf_tiler` 取 `(self.cta_tile_shape_mnk[0], self.cta_n_sf, self.cta_tile_shape_mnk[2] // self.sf_buffers_per_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L215)

<a id="rule-6f40622e4a134"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_inst_shape_mn[0], self.mma_inst_shape_mn[1], 768)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L203)

<a id="rule-ef0ba72edb19a"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_layout_vmnk.shape[0]), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L208)

<a id="rule-f2d06feffae8c"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mn_sfb` 取 `(self.mma_inst_shape_mn[0] // (2 if self.use_2cta_instrs else 1), cute.round_up(self.mma_inst_shape_mn[1], 128))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L183)

<a id="rule-85bd000fbcca1"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mn` 取 `(self.mma_tiler[0], self.mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L180)

<a id="rule-7f28a7d71e58f"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`。坐标布局 `self.c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L305)

<a id="rule-f2610c381c1f0"></a> `Sm103BlockScaledPersistentDenseGemmKernel.is_valid_tensor_alignment.check_contigous_alignment`。数量 `num_contiguous_elements` 取 `alignment_bytes * 8 // dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2351)

<a id="rule-81f26b913e17b"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L633)

<a id="rule-3f76264fb421a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。屏障 `tmem_dealloc_barrier` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L706)

<a id="rule-8e7f450745c8a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilogue_warp_id) * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L687)

<a id="rule-5914e48ca877f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1580)

<a id="rule-1e13ff0382971"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。MMA 组织 `MMA_K_SF` 取 `self.cta_tile_shape_mnk[2] // 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1124)

<a id="rule-33aca261e4d75"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1192)

<a id="rule-321f2e4506d2a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。几何形状 `kBasicBlockShape_single` 取 `(self.sf_vec_size, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1126)

<a id="rule-9e322dc2e0934"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。几何形状 `mma_iter_SFA_shape` 取 `((mnBasicBlockShape, MMA_M // 128), kBasicBlockShape_single)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1127)

[返回SM103 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-7a94cf2df)
