# SM100 · 内核配置如何取值（30）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-62c0c734cce9d"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="rule-55f4220f96dd2"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L118)

<a id="rule-fdeb4db95a3c5"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L118)

<a id="rule-48e0aae139e51"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L118)

<a id="rule-a74fea561f435"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L118)

<a id="rule-8390f4274a7e6"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L114)

<a id="rule-376b4c8275e0a"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L114)

<a id="rule-bf03a3dc7d7eb"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L114)

<a id="rule-5e63a6881392f"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L114)

<a id="rule-6a0925a94aa95"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L114)

<a id="rule-a3f4377798baf"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L111)

<a id="rule-ac00628659af9"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L111)

<a id="rule-ef6434a27f7c0"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L111)

<a id="rule-cbc26494813db"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L112)

<a id="rule-a8eb952d90a2d"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L112)

<a id="rule-45805eb3fdfd8"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L112)

<a id="rule-e1f0e4b5eece7"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L124)

<a id="rule-8a421a3ac1882"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L124)

<a id="rule-41cca4062b3f2"></a> `GemmUniversal`。流水级数 `SchedulerPipelineStageCount` 取 `DispatchPolicy::Schedule::SchedulerPipelineStageCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L124)

<a id="rule-46f4bb7ca4e47"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L169)

<a id="rule-bbc14452a6315"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L169)

<a id="rule-9bd966f1d45c3"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L170)

<a id="rule-b4d9ad7afb7d5"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L182)

<a id="rule-3c7f6d7293ccd"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L123)

<a id="rule-fb724b04c501e"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L123)

<a id="rule-30eee0cab495f"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L123)

<a id="rule-ea5b4af603e68"></a> `GemmUniversal`。线程数 `NumEmptyThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L123)

<a id="rule-705e17cd9cb84"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L156)

<a id="rule-ba52135ab35a8"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L135)

<a id="rule-96cda16e326c8"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L148)

<a id="rule-30cbb8e60f052"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L125)

<a id="rule-1f6740fa99d93"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L172)

<a id="rule-f735518eaa474"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-05f388c99bac3"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L128)

<a id="rule-5bb078c6559b2"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L125)

<a id="rule-11c87cfe2c94d"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L137)

<a id="rule-f0455e4189126"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L146)

<a id="rule-b238cd24c2378"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L150)

<a id="rule-846c18e2fbee9"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L156)

<a id="rule-67b9fcad27b12"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L156)

<a id="rule-11f1689614784"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L156)

<a id="rule-4b3bf77eff0e5"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L150)

<a id="rule-cac4d2afe1b5b"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L156)

<a id="rule-36578ebd5ba15"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L135)

<a id="rule-dec77a84db0b2"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L135)

<a id="rule-56ef812e9c258"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L134)

<a id="rule-61af69ea49a24"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L135)

<a id="rule-8691acf9a9628"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L135)

<a id="rule-f2b8717aeb80b"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L148)

<a id="rule-8f0787e48dc73"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L148)

<a id="rule-e50ad00e61843"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L148)

<a id="rule-49c4406c79d35"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L148)

<a id="rule-31cd6c8de328c"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L125)

<a id="rule-de49e6fc3d0ae"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L125)

<a id="rule-5212cec66117d"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L125)

<a id="rule-c215d02deebde"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L172)

<a id="rule-9ea46e045f496"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L173)

<a id="rule-2477756b8daf3"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L185)

<a id="rule-4eae02a007270"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-2c1d4a86a2c31"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-66dd74646acfa"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-a0ec57eac75a1"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L140)

<a id="rule-c70da1beba316"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L128)

<a id="rule-1f162121fa063"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L128)

<a id="rule-e10fafad5358f"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L128)

<a id="rule-2a540289cd4b6"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L128)

<a id="rule-19c54f7a1f6d6"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L128)

<a id="rule-a6700cf3ecc2c"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L125)

<a id="rule-67f9ff46761c4"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L125)

<a id="rule-4676653dd5899"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L125)

<a id="rule-edd7a35babf17"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L137)

<a id="rule-3d5a0c656e246"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L137)

<a id="rule-110e290bb2ca4"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L137)

<a id="rule-34943c1224bdc"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L146)

<a id="rule-c8bf0e34fc009"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L146)

<a id="rule-e58f1451de064"></a> `GemmUniversal`。线程数 `NumEpilogueLoadThreads` 取 `NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L146)

<a id="rule-38caa2054e4ed"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L157)

<a id="rule-2fd96ba4ca563"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L150)

<a id="rule-1c5eb61117292"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L126)

<a id="rule-8df934311166a"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L173)

<a id="rule-617ca793986c0"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L141)

<a id="rule-7dfa99fb6c551"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L138)

<a id="rule-a57393381ade0"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L147)

<a id="rule-b9c2c4c9511e0"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L151)

<a id="rule-65d9dca034b36"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L157)

<a id="rule-b8e6e5541bb16"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L157)

<a id="rule-0ca05b6a25cd7"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L157)

<a id="rule-9974387ee1a79"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L151)

<a id="rule-a5748a3150f74"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L157)

<a id="rule-42c51f2c969b2"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L150)

<a id="rule-09451b721f186"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L150)

<a id="rule-eaa87757559df"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L150)

<a id="rule-4b7e5f5dc8977"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L150)

<a id="rule-600ae010b0ff1"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L126)

<a id="rule-f30fa8840449b"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L126)

<a id="rule-6e0e03077f98d"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L126)

<a id="rule-e15fbaf776628"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L173)

<a id="rule-7db5e0d06df83"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L174)

<a id="rule-8c2dad8165b8c"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L186)

<a id="rule-c4d08e6fd8fa4"></a> `GemmUniversal`。线程数 `NumEpilogueThreads` 取 `CollectiveEpilogue::ThreadCount`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L141)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
