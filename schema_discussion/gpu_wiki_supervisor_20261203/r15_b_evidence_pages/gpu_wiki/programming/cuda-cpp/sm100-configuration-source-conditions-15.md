# SM100 · 内核配置如何取值（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-87f7e7e981413"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L98)

<a id="rule-5439f6affb13a"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (512 - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L72)

<a id="rule-a5cecb649aec5"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L78)

<a id="rule-eef3685d3b0dc"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L78)

<a id="rule-4c7ec92180b59"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L74)

<a id="rule-9717654b15374"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L74)

<a id="rule-08746961f275c"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L74)

<a id="rule-ced85e90ff36b"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L99)

<a id="rule-22f2da4abd87c"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L92)

<a id="rule-573a699adb84a"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L99)

<a id="rule-d04415f14da0c"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L94)

<a id="rule-e1cdfb1b234d2"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L94)

<a id="rule-0488c7a5a6a00"></a> `::sm100_compute_stage_count_or_override_fast_fp32`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L94)

<a id="rule-6d408ce460660"></a> `::sm100_compute_stage_count_or_override_mixed_input`。共享内存配置 `SmemCapacityAfterMma2AccumCarveout` 取 `CapacityBytes - (carveout_bytes + AccumulatorStageCount * 32)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L100)

<a id="rule-e98cf9e6e4f39"></a> `::sm100_compute_stage_count_or_override_mixed_input`。共享内存配置 `SmemCapacityAfterMma2AccumCarveout` 取 `CapacityBytes - (carveout_bytes + AccumulatorStageCount * 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L100)

<a id="rule-547374493c1b9"></a> `::sm100_compute_stage_count_or_override_mixed_input`。共享内存配置 `SmemCapacityAfterMma2AccumCarveout` 取 `CapacityBytes - (carveout_bytes + AccumulatorStageCount * 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L100)

<a id="rule-3eff9b6c3bd68"></a> `::sm100_compute_stage_count_or_override_mixed_input`。共享内存配置 `SmemCapacityAfterMma2AccumCarveout` 取 `CapacityBytes - (carveout_bytes + AccumulatorStageCount * 32)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L100)

<a id="rule-1f65dd7bfc577"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水模式 `load2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L110)

<a id="rule-1a725131ce6e6"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水模式 `load2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L110)

<a id="rule-a4760b805e907"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水模式 `load2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L110)

<a id="rule-e2e8ccb0c5140"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水模式 `load2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineTmaUmmaAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L110)

<a id="rule-48af6e15452da"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L121)

<a id="rule-2e8de15a6cef7"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L121)

<a id="rule-0e414494ba59e"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L121)

<a id="rule-0ffe43d7b7bc7"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水模式 `transform2mma_pipeline_bytes` 取 `sizeof(typename cutlass::PipelineUmmaConsumerAsync<1>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L121)

<a id="rule-53f11625c9e79"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L127)

<a id="rule-1720655c423e8"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L127)

<a id="rule-e0838f637a1d2"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L127)

<a id="rule-fcc0cb4e96b57"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `ABComputeStageCount_Potential` 取 `SmemCapacityAfterMma2AccumCarveout / (ab_stage_bytes + ab_compute_stage_bytes)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L127)

<a id="rule-9867afcbc9477"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? ((TmemAccWordsPerDP == 128) ? 2 : 3) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L98)

<a id="rule-b7ad9fa815243"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? ((TmemAccWordsPerDP == 128) ? 2 : 3) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L98)

<a id="rule-c223b354d7352"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? ((TmemAccWordsPerDP == 128) ? 2 : 3) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L98)

<a id="rule-587e1e33e242a"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `AccumulatorStageCount` 取 `(IsAComputeinTmem) ? ((TmemAccWordsPerDP == 128) ? 2 : 3) : (TmemColumns / TmemAccWordsPerDP)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L98)

<a id="rule-45beecf63e84d"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `AccumulatorStageCount` 取 `stages`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L62)

<a id="rule-2a6c393a5470a"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `AccumulatorStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L62)

<a id="rule-cfe3bdd55503e"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `AccumulatorStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L62)

<a id="rule-aaa895f7873a5"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `AccumulatorStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L62)

<a id="rule-e211a04fb6cd6"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L135)

<a id="rule-9fa30c3a417b2"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L135)

<a id="rule-da61838f20fc7"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L135)

<a id="rule-85e8a7bd5d0f4"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Load2TransformStageCount` 取 `SmemCapacityAfterABComputeCarveout / ab_stage_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L135)

<a id="rule-dd78d2d3056e3"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Load2TransformStageCount` 取 `stages`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L60)

<a id="rule-02670bba11c89"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Load2TransformStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L60)

<a id="rule-3ea5a01457a58"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Load2TransformStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L60)

<a id="rule-3e1b13f4f3c85"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Load2TransformStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L60)

<a id="rule-bd072127217b6"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L102)

<a id="rule-0592470efb5c9"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L102)

<a id="rule-5eb33f4ed3278"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L102)

<a id="rule-6e6e8d15df19c"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `TmemInAStageCount_Potential` 取 `(IsAComputeinTmem) ? (TmemColumns - AccumulatorStageCount * TmemAccWordsPerDP) / TmemAWordsPerDP : 10000`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L102)

<a id="rule-4bdc82e05b5c4"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Transform2MmaStageCount` 取 `stages`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L61)

<a id="rule-03b55e5bfd381"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Transform2MmaStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L61)

<a id="rule-3301c7fc69c7d"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Transform2MmaStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L61)

<a id="rule-d7a756623f87f"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Transform2MmaStageCount` 取 `stages`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L61)

<a id="rule-218d9a73205f4"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L130)

<a id="rule-1b514f3c4b2ad"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L130)

<a id="rule-90bf718e2ebbd"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L130)

<a id="rule-061c05cb65f85"></a> `::sm100_compute_stage_count_or_override_mixed_input`。流水级数 `Transform2MmaStageCount` 取 `std::min(TmemInAStageCount_Potential, ABComputeStageCount_Potential)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L130)

<a id="rule-916b120fa3951"></a> `::sm100_compute_stage_count_or_override_sparse`。共享内存配置 `EpilogueSharedStorage` 取 `carveout_bytes`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L107)

<a id="rule-f8d7951203027"></a> `::sm100_compute_stage_count_or_override_sparse`。共享内存配置 `EpilogueSharedStorage` 取 `carveout_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L107)

<a id="rule-34484738aaf98"></a> `::sm100_compute_stage_count_or_override_sparse`。共享内存配置 `EpilogueSharedStorage` 取 `carveout_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L107)

<a id="rule-256a38f01841d"></a> `::sm100_compute_stage_count_or_override_sparse`。共享内存配置 `EpilogueSharedStorage` 取 `carveout_bytes`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L105)

<a id="rule-df0ed9b9b773c"></a> `::sm100_compute_stage_count_or_override_sparse`。流水模式 `MainloopPipelineStorage_per_Stage_aligned` 取 `static_cast<int>(cutlass::round_up(sizeof(cutlass::arch::ClusterBarrier) * 2, 16))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L93)

<a id="rule-bb0e798e5187d"></a> `::sm100_compute_stage_count_or_override_sparse`。流水模式 `MainloopPipelineStorage_per_Stage_aligned` 取 `static_cast<int>(cutlass::round_up(sizeof(cutlass::arch::ClusterBarrier) * 2, 16))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L93)

<a id="rule-2047d90ca0974"></a> `::sm100_compute_stage_count_or_override_sparse`。流水模式 `MainloopPipelineStorage_per_Stage_aligned` 取 `static_cast<int>(cutlass::round_up(sizeof(cutlass::arch::ClusterBarrier) * 2, 16))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L93)

<a id="rule-4c91cfad9fbf3"></a> `::sm100_compute_stage_count_or_override_sparse`。流水模式 `MainloopPipelineStorage_per_Stage_aligned` 取 `static_cast<int>(cutlass::round_up(sizeof(cutlass::arch::ClusterBarrier) * 2, 16))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L91)

<a id="rule-00d61d2fe85c5"></a> `::sm100_dense_compute_tile_shape_or_override`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L991)

<a id="rule-2890473b49b13"></a> `::sm100_dense_compute_tile_shape_or_override`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L991)

<a id="rule-c937b24722375"></a> `::sm100_dense_compute_tile_shape_or_override`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L991)

<a id="rule-5dcb1451b4254"></a> `::sm100_dense_compute_tile_shape_or_override`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L991)

<a id="rule-dc3e130c7fc78"></a> `::sm100_dense_compute_tile_shape_or_override`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L991)

<a id="rule-430d6ce94f5be"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1002)

<a id="rule-2632cc18b9c73"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1002)

<a id="rule-3da38fb4a4253"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1002)

<a id="rule-67799e00573d9"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1002)

<a id="rule-a04ddb7a6e445"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpM` 取 `size<0>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1002)

<a id="rule-d0b1fc6788d1f"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1003)

<a id="rule-4322f1f763ff7"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1003)

<a id="rule-46c90c122fc87"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1003)

<a id="rule-5322cc2deb66e"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1003)

<a id="rule-27bce1cdc642d"></a> `::sm100_dense_compute_tile_shape_or_override`。分支 `前项的 else 分支，条件分支 (is_same_v<EpilogueTileType, EpilogueTileAuto>)`。warp 配置 `WarpN` 取 `size<1>(TmemWarpShape_MN{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1003)

<a id="rule-ea4fbd7266dfb"></a> `::sm100_dense_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1113)

<a id="rule-cffbf7a598421"></a> `::sm100_dense_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1113)

<a id="rule-4f96c4f5aa8bc"></a> `::sm100_dense_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1112)

<a id="rule-15f886c64719c"></a> `::sm100_dense_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1113)

<a id="rule-b5af67cdcb289"></a> `::sm100_dense_dispatch_policy`。流水级数 `StagesD` 取 `cute::min(EpiTiles, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1113)

<a id="rule-02336ca2a96bf"></a> `::sm100_dense_dispatch_policy`。分支 `前项的 else 分支，条件分支 (is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>)，前项的 else 分支，前项的 else 分支`。流水级数 `StagesC_` 取 `ReuseSmem_ ? cute::max(cute::min(EpiTiles, 4), StagesD+1) : cute::min(EpiTiles, 4)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1131)

<a id="rule-bd985bf236e00"></a> `::sm100_dense_dispatch_policy`。分支 `前项的 else 分支，条件分支 (is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>)，前项的 else 分支，前项的 else 分支`。流水级数 `StagesC_` 取 `ReuseSmem_ ? cute::max(cute::min(EpiTiles, 4), StagesD+1) : cute::min(EpiTiles, 4)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1131)

<a id="rule-52dda96643b43"></a> `::sm100_dense_dispatch_policy`。分支 `前项的 else 分支，条件分支 (is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>)，前项的 else 分支，前项的 else 分支，前项的 else 分支`。流水级数 `StagesC_` 取 `ReuseSmem_ ? cute::max(cute::min(EpiTiles, 4), StagesD+1) : cute::min(EpiTiles, 4)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1138)

<a id="rule-97f474d6d128c"></a> `::sm100_dense_dispatch_policy`。分支 `前项的 else 分支，条件分支 (is_base_of_v<NoSmemWarpSpecialized1Sm, EpilogueScheduleType> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, EpilogueScheduleType>)，前项的 else 分支，前项的 else 分支，前项的 else 分支`。流水级数 `StagesC_` 取 `ReuseSmem_ ? cute::max(cute::min(EpiTiles, 4), StagesD+1) : cute::min(EpiTiles, 4)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1138)

<a id="rule-99a0b15887938"></a> `::sm100_fp8_bmm`。块配置 `load_block_m` 取 `config.storage_config.load_block_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_gemm_1d1d.hpp#L415)

<a id="rule-67633b062d859"></a> `::sm100_fp8_bmm`。块配置 `load_block_n` 取 `config.storage_config.load_block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_gemm_1d1d.hpp#L424)

<a id="rule-237bf546a9ff6"></a> `::sm100_fp8_bmm`。块配置 `store_block_m` 取 `config.storage_config.store_block_m`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_gemm_1d1d.hpp#L433)

<a id="rule-5a486345d49a7"></a> `::sm100_fp8_bmm`。块配置 `store_block_n` 取 `config.storage_config.store_block_n`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/sm100_fp8_fp4_gemm_1d1d.hpp#L434)

<a id="rule-e8299f6b8c3bf"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_K` 取 `32`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L52)

<a id="rule-55ecbf83e02fc"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_M` 取 `LAYOUT_AD_M * kNumMulticast`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L50)

<a id="rule-b6363ed56015b"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。MMA 组织 `UMMA_N` 取 `kSwapAB ? BLOCK_M : BLOCK_N`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L51)

<a id="rule-683b1cf103148"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_A_SIZE_PER_STAGE` 取 `LOAD_BLOCK_M * BLOCK_K * sizeof(a_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L86)

<a id="rule-97c6c6f4054b1"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_B_SIZE_PER_STAGE` 取 `LOAD_BLOCK_N * BLOCK_K * sizeof(b_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L87)

<a id="rule-09b8e7bbeae1a"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_CD_SIZE_PER_STAGE` 取 `STORE_BLOCK_M * STORE_BLOCK_N * sizeof(cd_dtype_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L84)

<a id="rule-8951fcb279442"></a> `::sm100_fp8_fp4_gemm_1d1d_impl`。分支 `编译分支 defined(__CLION_IDE__)`。共享内存配置 `SMEM_SFA_SIZE_PER_STAGE` 取 `SF_BLOCK_M * sizeof(uint32_t)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L88)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
