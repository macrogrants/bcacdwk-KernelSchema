# SM90 · 内核配置如何取值（19）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-706edfd37a1e5"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L133)

<a id="rule-ff5ca93f11a5f"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L131)

<a id="rule-e3a43597ac1e2"></a> `PipelineStorage`。参与组或分组 `NumMmaWarpGroups` 取 `cute::size(TiledMma{}) / NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L133)

<a id="rule-738562c7213cc"></a> `PipelineStorage`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L130)

<a id="rule-74238488d2f84"></a> `PipelineStorage`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L134)

<a id="rule-fc73c7ac3c177"></a> `PipelineStorage`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L134)

<a id="rule-2705a06a2b102"></a> `PipelineStorage`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L132)

<a id="rule-36e556dd38845"></a> `PipelineStorage`。参与组或分组 `NumWarpGroups` 取 `NumLoadWarpGroups + NumMmaWarpGroups`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L134)

<a id="rule-6509c36f7abf4"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L143)

<a id="rule-57da2f9618fe3"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L130)

<a id="rule-f55e82a4bd931"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L134)

<a id="rule-77bed78ca8553"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L138)

<a id="rule-2ce254f4fedee"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/sm90_gemm_allreduce_tma_warpspecialized.hpp#L121)

<a id="rule-8495fad401031"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L145)

<a id="rule-0bee46a571917"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L145)

<a id="rule-2de0236adf672"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L145)

<a id="rule-4bd30a416c412"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L145)

<a id="rule-85d553929da3b"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L145)

<a id="rule-f003fcd4839d4"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L143)

<a id="rule-fdf549be7fcd3"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L143)

<a id="rule-6a96c1b861d23"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L143)

<a id="rule-f2c307aaeedae"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L143)

<a id="rule-11ae5b61a23fb"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L138)

<a id="rule-4c1e930466857"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L136)

<a id="rule-729ba63f43a46"></a> `PipelineStorage`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L138)

<a id="rule-d3973fa22da2f"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-80077be29c826"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L129)

<a id="rule-6a57674260ca6"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L144)

<a id="rule-9e6db850876f4"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L144)

<a id="rule-1c435c38d7e58"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L144)

<a id="rule-2a4a882d40363"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L144)

<a id="rule-d0f22bf6b6564"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/63_hopper_gemm_with_weight_prefetch/kernel/sm90_gemm_tma_warpspecialized_with_prefetch.hpp#L144)

<a id="rule-7eba6985d79c4"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-4637ffdb7d6e5"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-177046094379c"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-4792a5eef138a"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `CUTE_STATIC_V(size(TiledMma{})) + (NumLoadWarpGroups * NumThreadsPerWarpGroup)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm90_gemm_tma_warpspecialized.hpp#L142)

<a id="rule-a41205a8e9cae"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L133)

<a id="rule-cac0a5ebd45a8"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L137)

<a id="rule-cadeed5039e9a"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L137)

<a id="rule-8a1d73dcda5fc"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L135)

<a id="rule-7bd2843510e99"></a> `PipelineStorage`。线程数 `MaxThreadsPerBlock` 取 `NumWarpGroups * NumThreadsPerWarpGroup`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm90_gemm_warpspecialized.hpp#L137)

<a id="rule-41e71b7404dad"></a> `PipelineTmaAsync`。cluster 配置 `MaxClusterSize` 取 `16`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L261)

<a id="rule-9d1b8267bef66"></a> `PipelineTmaAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L209)

<a id="rule-69d71b81d2fc0"></a> `PipelineTmaAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L277)

<a id="rule-f4e1d8bc57ec5"></a> `PipelineTmaAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L277)

<a id="rule-5498bfe18787b"></a> `PipelineTmaAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L277)

<a id="rule-608f7beee54b3"></a> `PipelineTmaAsyncNoCluster`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/hopper/sm90_pipeline_no_cluster.hpp#L26)

<a id="rule-30379e69bc605"></a> `PipelineTmaStore`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L569)

<a id="rule-c80c7bf905bcc"></a> `PipelineTmaStore`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L675)

<a id="rule-f01513099f291"></a> `PipelineTmaStore`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L713)

<a id="rule-1a7db775ff56d"></a> `PipelineTmaStore`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L713)

<a id="rule-6ef21d2f1bcd1"></a> `PipelineTmaStore`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L513)

<a id="rule-9a9ef6a7052d7"></a> `PipelineTmaStore`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L619)

<a id="rule-97c3d7b3740bd"></a> `PipelineTmaStore`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L657)

<a id="rule-03a1ecb50b3a6"></a> `PipelineTmaStore`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L657)

<a id="rule-e9e9c03f8094c"></a> `PipelineTmaStore`。流水级数 `UnacquiredStages` 取 `0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L570)

<a id="rule-cf213b9f20a98"></a> `PipelineTmaStore`。流水级数 `UnacquiredStages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L676)

<a id="rule-8076e23371426"></a> `PipelineTmaStore`。流水级数 `UnacquiredStages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L714)

<a id="rule-ef741a4f244e5"></a> `PipelineTmaStore`。流水级数 `UnacquiredStages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L714)

<a id="rule-a86def5c7e36a"></a> `PipelineTmaStore`。流水级数 `UnacquiredStages` 取 `static_cast<uint32_t>(UnacquiredStages_)`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L516)

<a id="rule-4f3f1b11acb19"></a> `PipelineTmaStore`。流水级数 `UnacquiredStages` 取 `static_cast<uint32_t>(UnacquiredStages_)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L622)

<a id="rule-a7f44b8fafbed"></a> `PipelineTmaStore`。流水级数 `UnacquiredStages` 取 `static_cast<uint32_t>(UnacquiredStages_)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L660)

<a id="rule-1f8b30be6a0a4"></a> `PipelineTmaStore`。流水级数 `UnacquiredStages` 取 `static_cast<uint32_t>(UnacquiredStages_)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L660)

<a id="rule-a7edbf53b5851"></a> `PipelineTransactionAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm90_pipeline.hpp#L734)

<a id="rule-ce0a5a6dd5f97"></a> `PipelineTransactionAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm90_pipeline.hpp#L772)

<a id="rule-ced15d5505c74"></a> `PipelineTransactionAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm90_pipeline.hpp#L772)

<a id="rule-0ce5efdaef3c7"></a> `PipelineTransactionAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/pipeline/sm90_pipeline.hpp#L628)

<a id="rule-56ad7f25c0f40"></a> `PrefetchPipeline::producer_arrive`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/pipeline/prefetch_pipeline_sm90.hpp#L67)

<a id="rule-61d694be109e7"></a> `PrefetchPipeline::producer_arrive`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/pipeline/prefetch_pipeline_sm90.hpp#L67)

<a id="rule-254ea7fb3cdef"></a> `SM90ArchSpec::get_launch_config`。线程数 `num_math_threads` 取 `layout.block_m <= 64 ? 128 : 256`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L191)

<a id="rule-2ea79d64cb925"></a> `SM90ArchSpec::get_launch_config`。线程数 `num_tma_threads` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L190)

<a id="rule-0fe4fb6faa95d"></a> `SM90ArchSpec::get_layout_candidates`。块配置 `block_k` 取 `128 / get_element_size(desc.get_mma_kind())`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L60)

<a id="rule-19e5b60ff0def"></a> `SM90ArchSpec::get_layout_info`。MMA 组织 `wgmma_m` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L213)

<a id="rule-53edcc2469de6"></a> `SM90ArchSpec::get_pipeline_config`。共享内存配置 `smem_a_per_stage` 取 `storage_config.load_block_m * layout.block_k * c10::elementSize(desc.a_dtype)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L159)

<a id="rule-f978dff699d81"></a> `SM90ArchSpec::get_pipeline_config`。共享内存配置 `smem_b_per_stage` 取 `storage_config.load_block_n * layout.block_k * c10::elementSize(desc.b_dtype)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L160)

<a id="rule-7f84fd46f2837"></a> `SM90ArchSpec::get_pipeline_config`。共享内存配置 `smem_per_stage` 取 `smem_a_per_stage + smem_b_per_stage + smem_sfa_per_stage + smem_sfb_per_stage`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L179)

<a id="rule-f9448233ed305"></a> `SM90ArchSpec::get_pipeline_config`。屏障 `smem_barriers` 取 `kNumMaxStages * 8 * 2`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L156)

<a id="rule-82d2baa6387b6"></a> `SM90ArchSpec::get_pipeline_config`。流水级数 `kNumMaxStages` 取 `16`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L149)

<a id="rule-e2dc6c12f67bd"></a> `SM90ArchSpec::get_storage_config`。MMA 组织 `wgmma_m` 取 `64`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm90.hpp#L121)

<a id="rule-31ba6519641a6"></a> `SM90StructuredSparseCompressor`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L96)

<a id="rule-bcb4dc2c073a6"></a> `SM90StructuredSparseCompressor`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L96)

<a id="rule-817cb3e1dfb64"></a> `SM90StructuredSparseCompressor`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L95)

<a id="rule-5604f8a07fe87"></a> `SM90StructuredSparseCompressor`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L96)

<a id="rule-0abb37f17ab9b"></a> `SM90StructuredSparseCompressor`。MMA 组织 `ElemsARawPerElementAMmaRaw` 取 `typename SparseConfig::ElemsARawPerElementAMmaRaw{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L96)

<a id="rule-11102cb12471b"></a> `SM90StructuredSparseCompressor`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L99)

<a id="rule-9a6acec872206"></a> `SM90StructuredSparseCompressor`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L99)

<a id="rule-20372f151eddd"></a> `SM90StructuredSparseCompressor`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L98)

<a id="rule-3af166ccce726"></a> `SM90StructuredSparseCompressor`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L99)

<a id="rule-e0cc15bf94bb5"></a> `SM90StructuredSparseCompressor`。MMA 组织 `LogicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(LogicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L99)

<a id="rule-637a3e4b4556c"></a> `SM90StructuredSparseCompressor`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L100)

<a id="rule-1a624b55cb414"></a> `SM90StructuredSparseCompressor`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L100)

<a id="rule-3589abaf0391f"></a> `SM90StructuredSparseCompressor`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L99)

<a id="rule-9506bff297309"></a> `SM90StructuredSparseCompressor`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L100)

<a id="rule-0a9e6ee2c2c43"></a> `SM90StructuredSparseCompressor`。MMA 组织 `PhysicalElemsAMmaRawPerChunk` 取 `cutlass::ceil_div(PhysicalElemsAPerChunk, ElemsARawPerElementAMmaRaw)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L100)

<a id="rule-ec25d2c36e260"></a> `SM90StructuredSparseCompressor`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L110)

<a id="rule-54dccc9964be5"></a> `SM90StructuredSparseCompressor`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L110)

<a id="rule-28364511fbedd"></a> `SM90StructuredSparseCompressor`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L109)

<a id="rule-68a5c7a840a34"></a> `SM90StructuredSparseCompressor`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L110)

<a id="rule-7ab660fdd294f"></a> `SM90StructuredSparseCompressor`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L110)

<a id="rule-c13e511818805"></a> `SM90StructuredSparseCompressor`。对齐要求 `TensorAAlignmentK` 取 `typename SparseConfig::TensorAAlignmentK{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/transform/kernel/sm90_sparse_gemm_compressor.hpp#L105)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
