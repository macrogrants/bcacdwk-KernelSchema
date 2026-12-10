# SM100 · 内核配置如何取值（31）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-eef45304b28f6"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-75a058a2c403d"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-497bb8f8b4f8d"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-4e0052903df64"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L138)

<a id="rule-f87ecf351e145"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L138)

<a id="rule-c7d634e66f9d1"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L138)

<a id="rule-05be1de685c70"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L147)

<a id="rule-b8c89f121fa53"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L147)

<a id="rule-c11c745660ec0"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L147)

<a id="rule-28cafccb8f6cd"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L136)

<a id="rule-164adac6bcee9"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-93f90924282e5"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L126)

<a id="rule-98045cc6c14a7"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L136)

<a id="rule-1f6ca61bb468f"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L136)

<a id="rule-73bcbfb3ac9c2"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L135)

<a id="rule-e6189db827a62"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L136)

<a id="rule-65bb4410e98f3"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L136)

<a id="rule-db5eec7fe393d"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-9bbbd41c9c01f"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-5ee08c6888253"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-e5136c26500ff"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-5216c809c91ee"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L129)

<a id="rule-2a7aa934c55bc"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L126)

<a id="rule-35512823a38ec"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L126)

<a id="rule-f54d2e149e1ea"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveMainloop::NumAccumThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L126)

<a id="rule-ee12c11657b6f"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L154)

<a id="rule-579fe80e3b17c"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L133)

<a id="rule-13fa99a987216"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L146)

<a id="rule-56ddd8e9f9c67"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L122)

<a id="rule-2c99edbf848ed"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L168)

<a id="rule-672c49947bd8c"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-a8499ad8a4c53"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L126)

<a id="rule-9fcba3f3cd07f"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L123)

<a id="rule-8c57be60dea68"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L135)

<a id="rule-c37dcedfe8e9c"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L144)

<a id="rule-021388bbbaffb"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L148)

<a id="rule-4e088946b377a"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L154)

<a id="rule-f29af36219fed"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L154)

<a id="rule-dd4ef1a427523"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L154)

<a id="rule-7eec5855a396c"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L148)

<a id="rule-93c4ea2c10adf"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L154)

<a id="rule-fd23f9c5acfa7"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L133)

<a id="rule-9ff1cc3b9f084"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L133)

<a id="rule-9ce849de1ce87"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L132)

<a id="rule-8a90117b63f50"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L133)

<a id="rule-59be5647c4386"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L133)

<a id="rule-37a0da6c1e102"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L146)

<a id="rule-1d8942da3bdaa"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L146)

<a id="rule-47f06cbae3359"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L146)

<a id="rule-2b867bc322bb3"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L146)

<a id="rule-ad5770d2aa3fe"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L122)

<a id="rule-8f6e81a2c9238"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L122)

<a id="rule-8be1aeac0ee99"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L122)

<a id="rule-b5e18dcd8af90"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L168)

<a id="rule-27fbcef63b2e6"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L169)

<a id="rule-872a57e30275a"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L181)

<a id="rule-1f0bd5f9c7201"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-746ac560fdc65"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L139)

<a id="rule-f705e6d08e348"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-19b3b8e05f5c3"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L138)

<a id="rule-31996312c04c2"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L126)

<a id="rule-894985243ff83"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L126)

<a id="rule-e035759d8bee5"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L126)

<a id="rule-2ba324d807b27"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L126)

<a id="rule-b3ee70d27a23d"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L126)

<a id="rule-2ede8bb89b006"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L123)

<a id="rule-2881d11df93fd"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L123)

<a id="rule-386b4b917ac6e"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L123)

<a id="rule-9ad62f911c7c7"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L135)

<a id="rule-587538290424c"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L135)

<a id="rule-05f1e09476a60"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L135)

<a id="rule-e155e6249fc7a"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L144)

<a id="rule-0d0b1bdf26b61"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L144)

<a id="rule-c40e661a868a8"></a> `GemmUniversal`。线程数 `NumMMAThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L144)

<a id="rule-49e0103ea6d30"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L147)

<a id="rule-a4d4982845bc1"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L136)

<a id="rule-cf134d682f1b6"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L147)

<a id="rule-af3cbdaa7fd9c"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L147)

<a id="rule-7a86d6798a8f1"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L147)

<a id="rule-c28fea2836195"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L147)

<a id="rule-be1f796a565b1"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L136)

<a id="rule-cab6eac7cd5e8"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L136)

<a id="rule-2dea79346a3e3"></a> `GemmUniversal`。线程数 `NumMainloopABLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L136)

<a id="rule-13a03786b14a4"></a> `GemmUniversal`。线程数 `NumMainloopCpAsyncLoadThreads` 取 `CollectiveMainloop::NumLoadThreadsCpAsync`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L171)

<a id="rule-a20fcef7728b5"></a> `GemmUniversal`。线程数 `NumMainloopCpAsyncLoadThreads` 取 `CollectiveMainloop::NumLoadThreadsCpAsync`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L171)

<a id="rule-a7caea6df36f0"></a> `GemmUniversal`。线程数 `NumMainloopCpAsyncLoadThreads` 取 `CollectiveMainloop::NumLoadThreadsCpAsync`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L172)

<a id="rule-4b0f94fb588c2"></a> `GemmUniversal`。线程数 `NumMainloopCpAsyncLoadThreads` 取 `CollectiveMainloop::NumLoadThreadsCpAsync`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L184)

<a id="rule-d942b9d3492c0"></a> `GemmUniversal`。线程数 `NumMainloopLoadBThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L129)

<a id="rule-f1ee1ada1503f"></a> `GemmUniversal`。线程数 `NumMainloopLoadBThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L129)

<a id="rule-4210212c36b98"></a> `GemmUniversal`。线程数 `NumMainloopLoadBThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L129)

<a id="rule-1ec63e161eef4"></a> `GemmUniversal`。线程数 `NumMainloopLoadBThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L129)

<a id="rule-c043bb5827585"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `CollectiveMainloop::NumLoadThreads`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L124)

<a id="rule-59397e624bb0b"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `CollectiveMainloop::NumLoadThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L124)

<a id="rule-6d6cb3bd488f0"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `CollectiveMainloop::NumLoadThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L124)

<a id="rule-15f13daf98e8a"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `CollectiveMainloop::NumLoadThreads`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L124)

<a id="rule-9601cb8bc9652"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L155)

<a id="rule-79bc19cf76f2a"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L134)

<a id="rule-df9aa65c4c989"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L139)

<a id="rule-20b9499a8348e"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L127)

<a id="rule-0323cfdae824f"></a> `GemmUniversal`。线程数 `NumMainloopLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L124)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
