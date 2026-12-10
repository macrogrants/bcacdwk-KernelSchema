# SM100 · 内核配置如何取值（35）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9efc17f8621c9"></a> `PersistentTileSchedulerSm100`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler.hpp#L70)

<a id="rule-4556900afa848"></a> `PersistentTileSchedulerSm100StreamK`。tile 配置 `EpilogueSubtiles` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L78)

<a id="rule-d912d41b80cac"></a> `PersistentTileSchedulerSm100StreamK`。tile 配置 `EpilogueSubtiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L78)

<a id="rule-044e0c2075586"></a> `PersistentTileSchedulerSm100StreamK`。tile 配置 `EpilogueSubtiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L76)

<a id="rule-1fc7ba396ef60"></a> `PersistentTileSchedulerSm100StreamK`。tile 配置 `EpilogueSubtiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L76)

<a id="rule-7fd5bee361fef"></a> `PersistentTileSchedulerSm100StreamK`。tile 配置 `EpilogueSubtiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L78)

<a id="rule-906fca6f7291a"></a> `PersistentTileSchedulerSm100StreamK`。tile 配置 `EpilogueSubtiles` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L78)

<a id="rule-848e5fa7a61b5"></a> `PersistentTileSchedulerSm100StreamK`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L61)

<a id="rule-be686a7746381"></a> `PersistentTileSchedulerSm100StreamK`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L61)

<a id="rule-17b3904c3747e"></a> `PersistentTileSchedulerSm100StreamK`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L59)

<a id="rule-1c981c7f13ba0"></a> `PersistentTileSchedulerSm100StreamK`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L59)

<a id="rule-d972017b76cc2"></a> `PersistentTileSchedulerSm100StreamK`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L61)

<a id="rule-f34dd991caa7f"></a> `PersistentTileSchedulerSm100StreamK`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_tile_scheduler_stream_k.hpp#L61)

<a id="rule-cad753f92744d"></a> `PipelineCLCFetchAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L926)

<a id="rule-74e2cf1600d5b"></a> `PipelineCLCFetchAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L938)

<a id="rule-76da5add9ecbc"></a> `PipelineCLCFetchAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L926)

<a id="rule-7775fdeff36ee"></a> `PipelineCLCFetchAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L863)

<a id="rule-28a6603a3141c"></a> `PipelineEmpty`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L1134)

<a id="rule-487c15af37d8a"></a> `PipelineEmpty`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L1146)

<a id="rule-4afff5b2eea20"></a> `PipelineEmpty`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L1134)

<a id="rule-5d05e5c35d1f5"></a> `PipelineEmpty`。流水级数 `Stages` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L1067)

<a id="rule-6edb4c927a038"></a> `PipelineStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L322)

<a id="rule-9ea1d1ab297fd"></a> `PipelineStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L325)

<a id="rule-728cb95bbbc14"></a> `PipelineStorage`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideA, StrideA>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L322)

<a id="rule-1c073611114db"></a> `PipelineTmaSparseUmmaAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L1187)

<a id="rule-a27ccb8e0187d"></a> `PipelineTmaSparseUmmaAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L1199)

<a id="rule-5238eb8d43a94"></a> `PipelineTmaSparseUmmaAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L1187)

<a id="rule-fd46a30ca166b"></a> `PipelineTmaTransformAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L291)

<a id="rule-4dc0703089db4"></a> `PipelineTmaTransformAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L291)

<a id="rule-0e6ce80ffb25a"></a> `PipelineTmaTransformAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L291)

<a id="rule-826ba028cdadb"></a> `PipelineTmaTransformAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L289)

<a id="rule-507bb0f82b548"></a> `PipelineTmaTransformAsync`。分支 `条件分支 (warp_idx == params.initializing_warp)`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L334)

<a id="rule-9aa2ed985e74d"></a> `PipelineTmaUmmaAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L735)

<a id="rule-6e8f8fa39be58"></a> `PipelineTmaUmmaAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L735)

<a id="rule-be65b96c7642c"></a> `PipelineTmaUmmaAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L735)

<a id="rule-9b6d819b85e59"></a> `PipelineTmaUmmaAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L672)

<a id="rule-94341b54276e4"></a> `PipelineTmaUmmaAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L539)

<a id="rule-e847f0f5b99d8"></a> `PipelineTmaUmmaAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L539)

<a id="rule-4bdb7e588370f"></a> `PipelineTmaUmmaAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L539)

<a id="rule-85b38179dc212"></a> `PipelineTmaUmmaAsync`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L479)

<a id="rule-81818e73ae4d7"></a> `PipelineUmmaAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L257)

<a id="rule-39f4276149af7"></a> `PipelineUmmaAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L257)

<a id="rule-696f3484553c3"></a> `PipelineUmmaAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L257)

<a id="rule-86080aa1c13f3"></a> `PipelineUmmaAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L255)

<a id="rule-8d26f1b9a344a"></a> `PipelineUmmaAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L121)

<a id="rule-858dbaa82b250"></a> `PipelineUmmaAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L121)

<a id="rule-d511a4a5cc5b2"></a> `PipelineUmmaAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L121)

<a id="rule-4d04bdc29521b"></a> `PipelineUmmaAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L121)

<a id="rule-122068c56fa14"></a> `PipelineUmmaConsumerAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L877)

<a id="rule-d0db724a7846f"></a> `PipelineUmmaConsumerAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L889)

<a id="rule-44620126e2046"></a> `PipelineUmmaConsumerAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L877)

<a id="rule-cf29231cdb44b"></a> `PipelineUmmaConsumerAsync`。MMA 组织 `is_2sm_mma` 取 `size(AtomThrShape_MNK{}) > 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L814)

<a id="rule-f9a5bebc8a341"></a> `PipelineUmmaConsumerAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/pipeline/sm100_pipeline.hpp#L767)

<a id="rule-181b47ae48c4c"></a> `PipelineUmmaConsumerAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/pipeline/sm100_pipeline.hpp#L767)

<a id="rule-b4004e5fb00f7"></a> `PipelineUmmaConsumerAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/pipeline/sm100_pipeline.hpp#L767)

<a id="rule-bdbf91dbcb533"></a> `PipelineUmmaConsumerAsync::producer_try_acquire`。流水级数 `Stages` 取 `Stages_`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/pipeline/sm100_pipeline.hpp#L704)

<a id="rule-7348d284c498e"></a> `SM100ArchSpec::get_layout_candidates`。坐标布局 `layout_ad_m` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm100.hpp#L119)

<a id="rule-413e6153e8bd0"></a> `SM100ArchSpec::get_layout_candidates`。块配置 `block_k` 取 `128 / get_element_size(desc.get_mma_kind())`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm100.hpp#L29)

<a id="rule-cdb6a0f3b63bf"></a> `SM100ArchSpec::get_pipeline_config`。共享内存配置 `smem_a_per_stage` 取 `storage_config.load_block_m * layout.block_k * c10::elementSize(desc.a_dtype)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm100.hpp#L194)

<a id="rule-94c2d58e3d838"></a> `SM100ArchSpec::get_pipeline_config`。共享内存配置 `smem_b_per_stage` 取 `storage_config.load_block_n * layout.block_k * c10::elementSize(desc.b_dtype)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm100.hpp#L195)

<a id="rule-28848560b689a"></a> `SM100ArchSpec::get_pipeline_config`。屏障 `smem_barriers` 取 `kNumMaxStages * 8 * 3 + 2 * 8 * 2 + 8`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm100.hpp#L187)

<a id="rule-d73c9519b5ef2"></a> `SM100ArchSpec::get_pipeline_config`。流水级数 `kNumMaxStages` 取 `32`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm100.hpp#L177)

<a id="rule-8cb0b6afcf952"></a> `SM100ArchSpec::get_storage_config`。MMA 组织 `umma_step_n` 取 `16`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm100.hpp#L152)

<a id="rule-3bf428ed9f877"></a> `SM100ArchSpec::get_storage_config`。坐标布局 `layout_ad_m` 取 `128`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/heuristics/sm100.hpp#L151)

<a id="rule-b46c500261b97"></a> `SM100MQALogitsScheduler`。块配置 `kHasPartialBlock` 取 `false`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/scheduler/sm100_mqa_logits.cuh#L13)

<a id="rule-4e7a09bcf5679"></a> `SM100PagedMQALogitsScheduler`。块配置 `BLOCK_Q` 取 `128 / kNumHeads`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/scheduler/sm100_paged_mqa_logits.cuh#L183)

<a id="rule-140c4d984769d"></a> `SM100PagedMQALogitsScheduler`。块配置 `kHasPartialBlock` 取 `true`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/scheduler/sm100_paged_mqa_logits.cuh#L180)

<a id="rule-fe763d8d5aacf"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。A 以元素计的对齐数等于 128 除以 `ElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L112)

<a id="rule-bf68c8fbaeece"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。A 以元素计的对齐数等于 128 除以 `ElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L112)

<a id="rule-e5a7ef94ed6d3"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。B 以元素计的对齐数等于 128 除以 `ElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L116)

<a id="rule-b19a6a3034854"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。B 以元素计的对齐数等于 128 除以 `ElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L116)

<a id="rule-c913241c28cc7"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。C 以元素计的对齐数等于 128 除以 `OutElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp4_gemm_template_sm100.h#L120)

<a id="rule-773f59d0ccd7d"></a> `SMTypeAdapter`。分支 `编译分支 PLACEHOLDER_KERNELS，前项的 else 分支`。C 以元素计的对齐数等于 128 除以 `OutElementType` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/mxfp8_gemm_template_sm100.h#L120)

<a id="rule-98960a813df17"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L380)

<a id="rule-c93bd7ef1b4ba"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L382)

<a id="rule-184ced4b1f00c"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L383)

<a id="rule-e5b55ca10b98e"></a> `SharedStorage`。缩放项 `scale_elements` 取 `Utils::elements_per_smem_scale()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L380)

<a id="rule-d20a59a006ef5"></a> `Sm100BatchNormApply::get_consumer_store_callbacks`。tile 配置 `EpiTiles` 取 `decltype(size<1>(zipped_divide(make_layout(take<0,2>(args.tile_shape_mnk)), args.epi_tile)))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L481)

<a id="rule-c34abd337478d"></a> `Sm100BatchNormApply::get_consumer_store_callbacks`。tile 配置 `EpiTiles` 取 `decltype(size<1>(zipped_divide(make_layout(take<0,2>(args.tile_shape_mnk)), args.epi_tile)))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L481)

<a id="rule-1c42a84b1c904"></a> `Sm100BatchNormApply::get_producer_load_callbacks`。tile 配置 `EpiTiles` 取 `decltype(size(ceil_div(shape(take<0,2>(args.tile_shape_mnk)), args.epi_tile)))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L271)

<a id="rule-8613f5f945837"></a> `Sm100BatchNormApply::get_producer_load_callbacks`。tile 配置 `EpiTiles` 取 `decltype(size(ceil_div(shape(take<0,2>(args.tile_shape_mnk)), args.epi_tile)))::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_compute_tma_warpspecialized.hpp#L271)

<a id="rule-4d0ee47b9868b"></a> `Sm100BlockScaleFactorColStore`。warp 数 `NumSyncWarps` 取 `SFVecSize == 64 ? 4 : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L356)

<a id="rule-85158754c2827"></a> `Sm100BlockScaleFactorColStore`。warp 数 `NumSyncWarps` 取 `SFVecSize == 64 ? 4 : 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L356)

<a id="rule-694c474336d04"></a> `Sm100BlockScaleFactorColStore`。线程数 `NumSyncThreads` 取 `NumSyncWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L357)

<a id="rule-de00da526b6b5"></a> `Sm100BlockScaleFactorColStore`。线程数 `NumSyncThreads` 取 `NumSyncWarps * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L357)

<a id="rule-29cc42e21b5e9"></a> `Sm100BlockScaleFactorColStore::ConsumerStoreCallbacks::find_amax`。分支 `条件分支 (SFVecSize == 32)，前项的 else 分支，条件分支 (SFVecSize == 16)，前项的 else 分支，条件分支 (SFVecSize == 64)`。warp 配置 `warp_idx` 取 `threadIdx.x / NumThreadsPerWarp % 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L498)

<a id="rule-345c86182ca45"></a> `Sm100BlockScaleFactorColStore::ConsumerStoreCallbacks::find_amax`。分支 `条件分支 (SFVecSize == 32)，前项的 else 分支，条件分支 (SFVecSize == 16)，前项的 else 分支，条件分支 (SFVecSize == 64)`。warp 配置 `warp_idx` 取 `threadIdx.x / NumThreadsPerWarp % 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/fusion/sm100_visitor_store_tma_warpspecialized.hpp#L498)

<a id="rule-ee2028a1cf963"></a> `Sm100BlockScaledConfig::deduce_smem_layoutSFA`。MMA 组织 `MMA_M` 取 `cute::size<0>(TileShape_MNK{}) / cute::size<0>(tl_vmnk)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L134)

<a id="rule-25846e49e2fcf"></a> `Sm100BlockScaledConfig::deduce_smem_layoutSFA`。MMA 组织 `MMA_NSF` 取 `TiledMma::K / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L113)

<a id="rule-a6775f4b737a1"></a> `Sm100BlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_NSF` 取 `TiledMma::K / SFVecSize`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L148)

<a id="rule-e9cc822ade1cd"></a> `Sm100BlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_N_SFB` 取 `cutlass::ceil_div(MMA_N, Blk_MN{}) * Blk_MN{}`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L172)

<a id="rule-925f39c700400"></a> `Sm100BlockScaledConfig::deduce_smem_layoutSFB`。MMA 组织 `MMA_N` 取 `cute::size<1>(TileShape_MNK{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L169)

<a id="rule-181fb64e452be"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。分支 `cutlass.const_expr(self.cta_tile_shape_mnk[1] == 192)`。几何形状 `new_shape` 取 `((tma_tensor_sfb.shape[0][0], ((2, 2), y)), tma_tensor_sfb.shape[1], tma_tensor_sfb.shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L464)

<a id="rule-fa955032dbfb2"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`。分支 `cutlass.const_expr(self.cta_tile_shape_mnk[1] == 192)`。步幅 `new_stride` 取 `((tma_tensor_sfb.stride[0][0], ((x, x), x_times_3)), tma_tensor_sfb.stride[1], tma_tensor_sfb.stride[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L471)

<a id="rule-cced38638518f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L112)

<a id="rule-04375b89011bf"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.epilog_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L121)

<a id="rule-a52da9d5976a7"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L127)

<a id="rule-f1f07a85dcd16"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L128)

<a id="rule-eb2ec27cdfc03"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len((self.mma_warp_id, self.tma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L129)

<a id="rule-cd4c8c4766534"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1856)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
