# SM100 · 内核配置如何取值（21）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-97ef6c7c4ad4f"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N >= 128) ? 1 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L175)

<a id="rule-b68619c4604b8"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `(MMA_N >= 128) ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L175)

<a id="rule-0c9f51718a698"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L170)

<a id="rule-fe1d6e53c4275"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L226)

<a id="rule-8f17cd04d2e3b"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L129)

<a id="rule-5c1f8320a4437"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L123)

<a id="rule-739d210ef1e1a"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L118)

<a id="rule-ca37fc5316acb"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L174)

<a id="rule-70526df70adee"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L170)

<a id="rule-0cb467d2a71ae"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L170)

<a id="rule-1d1423bb23ece"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L232)

<a id="rule-763b6e74fb56d"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L226)

<a id="rule-c115fb7775fce"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L231)

<a id="rule-08494a5d0dfb8"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L129)

<a id="rule-be877dfd85223"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L129)

<a id="rule-8f3b185bb3cdc"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L125)

<a id="rule-549dac699e629"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L123)

<a id="rule-2c8299faa7fc7"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L127)

<a id="rule-78fdaba674e50"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L126)

<a id="rule-89479014ada49"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L118)

<a id="rule-0da06b993248f"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorNPerCta > 224 ? 1 : 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L378)

<a id="rule-aae527b6f722c"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorNPerCta > 224 ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L378)

<a id="rule-5a5e1565bbcac"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorNPerCta > 224 ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L378)

<a id="rule-bd115667347ae"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `AccumulatorNPerCta > 224 ? 1 : 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L373)

<a id="rule-0e77e068bc51b"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `cute::min(4u, AccumulatorPipelineStageCount_)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L266)

<a id="rule-7293ac6e55174"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `cute::min(4u, AccumulatorPipelineStageCount_)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L266)

<a id="rule-1c31a7db2b710"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `cute::min(4u, AccumulatorPipelineStageCount_)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L267)

<a id="rule-9ae1c4582001b"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `cute::min(4u, AccumulatorPipelineStageCount_)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L266)

<a id="rule-34afe83eb1e73"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `cute::min(4u, AccumulatorPipelineStageCount_)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L263)

<a id="rule-f8dae0ea4c476"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L198)

<a id="rule-b87188295c511"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L265)

<a id="rule-ed573a14eda05"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L319)

<a id="rule-29e244f2915e1"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L197)

<a id="rule-7503925907e08"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L233)

<a id="rule-b50256053a40b"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L264)

<a id="rule-b858961e3fe18"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L235)

<a id="rule-a43a10100387b"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L240)

<a id="rule-f67fff3ccf0f1"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L240)

<a id="rule-8d2a627711218"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L319)

<a id="rule-9bb2b88531565"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L318)

<a id="rule-3d709fe934a09"></a> `CollectiveBuilder`。流水级数 `AccumulatorPipelineStageCount` 取 `get<2>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L316)

<a id="rule-5252c9c711273"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L263)

<a id="rule-af9d0ac4ed9cb"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L317)

<a id="rule-16193df9de32d"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L231)

<a id="rule-275a1ce49418f"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L262)

<a id="rule-0d1e4610367cd"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L233)

<a id="rule-95cbc19994383"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L238)

<a id="rule-27790e6e3ea57"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L238)

<a id="rule-4eb903c97eeb8"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L317)

<a id="rule-70a4080fcee5a"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L316)

<a id="rule-18186ac9be8eb"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L314)

<a id="rule-a7d11fb79f273"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `size<1>(TileShape_MNK{}) == 64 ? get<0>(stage_info) / 2 * 2 : get<0>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L196)

<a id="rule-afb1ae96662bc"></a> `CollectiveBuilder`。流水级数 `Load2TransformPipelineStageCount` 取 `size<1>(TileShape_MNK{}) == 64 ? get<0>(stage_info) / 2 * 2 : get<0>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L195)

<a id="rule-e05bfdca57920"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L171)

<a id="rule-cdf3d936e72f9"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L175)

<a id="rule-e115d92025e16"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L171)

<a id="rule-f7a11d0b80956"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L276)

<a id="rule-f9c3b9e37e923"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L379)

<a id="rule-7b5b645607904"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/builders/sm100_umma_builder.inl#L171)

<a id="rule-f4cb6a3c41da6"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L276)

<a id="rule-b6ed69c634a3a"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L276)

<a id="rule-264726a1f98ff"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_sparse_umma_builder.inl#L271)

<a id="rule-e7b42a25f103a"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L379)

<a id="rule-daa1d2bb7d593"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L379)

<a id="rule-ea3bfb87ee14d"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_sparse_umma_builder.inl#L374)

<a id="rule-49ee19b4f5622"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L161)

<a id="rule-c8373bd86a15f"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L229)

<a id="rule-35ad45d675450"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L176)

<a id="rule-27d8ad8c3a641"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L285)

<a id="rule-6d43f875aeb38"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L161)

<a id="rule-292f7fdbddec0"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L202)

<a id="rule-1884820e483e0"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L229)

<a id="rule-94d46392d10b8"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L204)

<a id="rule-772e862aaf276"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L207)

<a id="rule-4584c7e7a70a3"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L207)

<a id="rule-2a49d80c31818"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L176)

<a id="rule-a4ddda5d025fa"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L285)

<a id="rule-f73026729603e"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L285)

<a id="rule-a1892efa83a5b"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `3`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L282)

<a id="rule-d230cf41beb21"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L228)

<a id="rule-1c469b70bb567"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L131)

<a id="rule-6fb5abee0fc54"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L125)

<a id="rule-5f4add8c33a4e"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L234)

<a id="rule-8690fbecf24ad"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L228)

<a id="rule-6a7fd8fa93c3d"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L233)

<a id="rule-cab25e4d9eec8"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L131)

<a id="rule-67c43268891cb"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L131)

<a id="rule-0ca352837980e"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L127)

<a id="rule-3972c88e42cad"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L125)

<a id="rule-cb251f9866807"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L129)

<a id="rule-b6a64b73d7ffb"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `AccumulatorPipelineStageCount + 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L128)

<a id="rule-f0b4df1b1e509"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `IsArrayOfPointersGemm ? AccumulatorPipelineStageCount + 1: 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L122)

<a id="rule-42d05fe24bf31"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `IsArrayOfPointersGemm ? AccumulatorPipelineStageCount + 1: 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_planar_complex_umma_builder.inl#L122)

<a id="rule-0c97908160e2a"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L246)

<a id="rule-69e3b7a7cd738"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L281)

<a id="rule-0cc62d3c3aa7e"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L246)

<a id="rule-7a41e083505ba"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L247)

<a id="rule-6c6df3aeadc01"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L246)

<a id="rule-b472b59c33d6f"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L246)

<a id="rule-b7b260cbc961a"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L281)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
