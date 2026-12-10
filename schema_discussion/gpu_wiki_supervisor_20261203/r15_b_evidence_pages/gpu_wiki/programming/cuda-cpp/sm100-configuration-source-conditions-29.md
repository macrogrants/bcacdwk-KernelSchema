# SM100 · 内核配置如何取值（29）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7676385d19a48"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L184)

<a id="rule-ca356ec7aba56"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L185)

<a id="rule-530eceb74e3fd"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L197)

<a id="rule-884bdc241cad7"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L154)

<a id="rule-a332cd04bcc38"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L155)

<a id="rule-9040ae6dea4f3"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L154)

<a id="rule-86758f22c7ae1"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L154)

<a id="rule-fe91f9605eaa3"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L141)

<a id="rule-f127b7c2b6095"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L141)

<a id="rule-a58519876cc7c"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L141)

<a id="rule-26d71bd4dc8f9"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L141)

<a id="rule-886449d05b59e"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L141)

<a id="rule-54bcd66594d67"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L139)

<a id="rule-0966cd40fddeb"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L139)

<a id="rule-5e673e9f191c6"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L139)

<a id="rule-1f75edd4d4c9d"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L154)

<a id="rule-fe3815257f423"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L154)

<a id="rule-4713c37495b59"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L154)

<a id="rule-bbfebcab39de5"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L160)

<a id="rule-755f71db76e45"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L160)

<a id="rule-56d4ec0b09ad3"></a> `GemmUniversal`。屏障 `NumFixupBarriers` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L160)

<a id="rule-580786952c437"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-7e76a7441e815"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L146)

<a id="rule-4491901b740fe"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L124)

<a id="rule-75de11ed87f3e"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L139)

<a id="rule-d1fcccd8285c7"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L190)

<a id="rule-0a9a24c746740"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L119)

<a id="rule-6717ab384dcc3"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L139)

<a id="rule-8efdd97a972dc"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L137)

<a id="rule-49c88ee81e555"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L113)

<a id="rule-3bea295082bcf"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L125)

<a id="rule-f9b182720a172"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L128)

<a id="rule-9d75452dcc163"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-0e43d576ec966"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-57739a8390ce8"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-b57d0ea2e0ea7"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-688b8186b763b"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-2b906fe72e8c6"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L146)

<a id="rule-fb1f062401979"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L146)

<a id="rule-23332fb40655d"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L145)

<a id="rule-843548819da03"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L146)

<a id="rule-f7175b86a1133"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L146)

<a id="rule-bb9e09d6d0558"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L124)

<a id="rule-c430131121a14"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L124)

<a id="rule-e3005c1cc713a"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L124)

<a id="rule-fb308df1d0c46"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L124)

<a id="rule-1451357d98d4d"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L139)

<a id="rule-7a6a4d1371d04"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L139)

<a id="rule-deb8e30c790ac"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L139)

<a id="rule-78571eb686ddf"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L190)

<a id="rule-09001a88cbe57"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L191)

<a id="rule-ae5c0b543f4f9"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L203)

<a id="rule-090e8ea2da86c"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L119)

<a id="rule-182157bf1803d"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L119)

<a id="rule-f4f149f1451c7"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L119)

<a id="rule-7bcb237ba77bf"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L119)

<a id="rule-5d9be592c9f96"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L139)

<a id="rule-9b9d2f87b72f5"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L139)

<a id="rule-ddf7bf7b05c54"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L139)

<a id="rule-240dad30103a9"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L139)

<a id="rule-46ad04ca9c726"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L139)

<a id="rule-197b181dc9a9c"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L137)

<a id="rule-a9c93f9cbc2fc"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L137)

<a id="rule-aba50e07cd21d"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L137)

<a id="rule-b9f8c4778ffa1"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L113)

<a id="rule-e700419c4af6f"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L113)

<a id="rule-6cdb0ffa6940b"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L113)

<a id="rule-ff95b191d170f"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L125)

<a id="rule-0376f5cf60a8f"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L125)

<a id="rule-345bf3b6089f1"></a> `GemmUniversal`。流水级数 `AccumulatorPipelineStageCount` 取 `DispatchPolicy::Schedule::AccumulatorPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L125)

<a id="rule-a149a6de67f74"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L126)

<a id="rule-aa28e4ac8c1be"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L118)

<a id="rule-502166bb291f5"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L123)

<a id="rule-4e38810c84f45"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L106)

<a id="rule-4d9ba683ee477"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L150)

<a id="rule-aa7b170d31594"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L118)

<a id="rule-fe95c6161ca71"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L114)

<a id="rule-27aae36f2e1e1"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L111)

<a id="rule-5b567e147951e"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L112)

<a id="rule-16e28ab7fd694"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L124)

<a id="rule-f7fddf14bbb79"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L127)

<a id="rule-c72f912957e9e"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L126)

<a id="rule-739fa5a0c6e38"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L126)

<a id="rule-92782d286b62f"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L126)

<a id="rule-182740a5a0dc0"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L126)

<a id="rule-4a1dd31b9d93b"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L126)

<a id="rule-32824972f8b4a"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L118)

<a id="rule-8ff2f46f0a1ce"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L118)

<a id="rule-c8839c7529350"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L118)

<a id="rule-070dc7efc3fb2"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L118)

<a id="rule-a3ad7e8e5c22c"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L118)

<a id="rule-32baaf37d9031"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L123)

<a id="rule-d23e8e27ce23d"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L123)

<a id="rule-ac78bf533e348"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L123)

<a id="rule-24d51cc4a663f"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L123)

<a id="rule-81b726e42df8d"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L106)

<a id="rule-a2b98471c6d7e"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L106)

<a id="rule-748206b30dbaf"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L106)

<a id="rule-6c2aeb68591ed"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L150)

<a id="rule-9c487cd47fe82"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L151)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
