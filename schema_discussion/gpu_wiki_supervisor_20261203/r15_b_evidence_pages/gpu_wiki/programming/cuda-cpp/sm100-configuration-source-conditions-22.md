# SM100 · 内核配置如何取值（22）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e534a34df8f80"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L282)

<a id="rule-86de27407341f"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm &#124;&#124; IsRCGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L281)

<a id="rule-6937af72b4b98"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L242)

<a id="rule-7289949701ac7"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::conditional_return<IsGroupGemm>(8, 2)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L272)

<a id="rule-5499760a7e23e"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::is_same_v<InternalStrideA, StrideA> ? (AccumulatorPipelineStageCount + 1) : 1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L365)

<a id="rule-58f74e02a1405"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::is_same_v<InternalStrideA, StrideA> ? (AccumulatorPipelineStageCount + 1) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L360)

<a id="rule-2d253e4c11121"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::is_same_v<InternalStrideA, StrideA> ? (AccumulatorPipelineStageCount + 1) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L365)

<a id="rule-7ea4599383585"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::is_same_v<InternalStrideA, StrideA> ? (AccumulatorPipelineStageCount + 1) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L363)

<a id="rule-c6643cb6409cb"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::is_same_v<InternalStrideA, StrideA> ? (AccumulatorPipelineStageCount + 1) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L363)

<a id="rule-4c883b5d58098"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::is_same_v<InternalStrideA, StrideA> ? (AccumulatorPipelineStageCount + 1) : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_umma_builder.inl#L266)

<a id="rule-21374f259f2dc"></a> `CollectiveBuilder`。流水级数 `SchedulerPipelineStageCount` 取 `cute::is_same_v<InternalStrideA, StrideA> ? 3 : 1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_blockscaled_umma_builder.inl#L724)

<a id="rule-e900cc0e9ee80"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L197)

<a id="rule-ece89205b42ed"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L264)

<a id="rule-479099d797d34"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L318)

<a id="rule-93e572c93d292"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L196)

<a id="rule-b876896aa07ed"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L232)

<a id="rule-40db790192686"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L263)

<a id="rule-eed2d2b96d30e"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L234)

<a id="rule-6a5b40bb728c9"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L239)

<a id="rule-3708330786090"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L239)

<a id="rule-16f27962cc524"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L318)

<a id="rule-2b9c04357d547"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L317)

<a id="rule-47c7dfa060ab0"></a> `CollectiveBuilder`。流水级数 `Transform2MmaPipelineStageCount` 取 `get<1>(stage_info)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L315)

<a id="rule-88a940cb28865"></a> `CollectiveBuilder`。流水级数 `TransformationStageCount` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L174)

<a id="rule-9d6716e27a770"></a> `CollectiveBuilder`。流水级数 `TransformationStageCount` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_interleaved_complex_umma_builder.inl#L174)

<a id="rule-3e9a7e00e26b1"></a> `CollectiveBuilder`。线程布局 `ThreadCount` 取 `cute::size(WarpShape_MNK{}) * NumThreadsPerWarp`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1778)

<a id="rule-93d418e4036d3"></a> `CollectiveBuilder`。线程布局 `ThreadCount` 取 `cute::size(WarpShape_MNK{}) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1745)

<a id="rule-e936b50c36dac"></a> `CollectiveBuilder`。线程布局 `ThreadCount` 取 `cute::size(WarpShape_MNK{}) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1744)

<a id="rule-c37938659409f"></a> `CollectiveBuilder`。线程布局 `ThreadCount` 取 `cute::size(WarpShape_MNK{}) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1745)

<a id="rule-ef29f4a2d2706"></a> `CollectiveBuilder`。线程布局 `ThreadCount` 取 `cute::size(WarpShape_MNK{}) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1799)

<a id="rule-82da458dd9e22"></a> `CollectiveBuilder`。线程布局 `ThreadCount` 取 `cute::size(WarpShape_MNK{}) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L139)

<a id="rule-d8a6171e2875a"></a> `CollectiveBuilder`。线程布局 `ThreadCount` 取 `cute::size(WarpShape_MNK{}) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L142)

<a id="rule-1a68d31494186"></a> `CollectiveBuilder`。线程布局 `ThreadCount` 取 `cute::size(WarpShape_MNK{}) * NumThreadsPerWarp`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_simt_builder.inl#L142)

<a id="rule-d4cd1311d6dd8"></a> `CollectiveBuilder`。线程数 `NumLoadThreadsCpAsync` 取 `128 / size(AtomThrID{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L184)

<a id="rule-72b01277e7d70"></a> `CollectiveBuilder`。线程数 `NumLoadThreadsCpAsync` 取 `128 / size(AtomThrID{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L104)

<a id="rule-626c31560934e"></a> `CollectiveBuilder`。线程数 `NumLoadThreadsCpAsync` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L178)

<a id="rule-4161bf18732e8"></a> `CollectiveBuilder`。线程数 `NumLoadThreadsCpAsync` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L100)

<a id="rule-a78485530dcaa"></a> `CollectiveBuilder`。线程数 `NumLoadThreadsCpAsync` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L178)

<a id="rule-aa67305f420ed"></a> `CollectiveBuilder`。线程数 `NumLoadThreadsCpAsync` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L183)

<a id="rule-e654b21a6ffef"></a> `CollectiveBuilder`。线程数 `NumLoadThreadsCpAsync` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L100)

<a id="rule-1c45a74366dfe"></a> `CollectiveBuilder`。线程数 `NumLoadThreadsCpAsync` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_mixed_tma_cpasync_umma_builder.inl#L103)

<a id="rule-a470580bb13b6"></a> `CollectiveBuilder`。线程数 `NumLoadThreads` 取 `128`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L105)

<a id="rule-3a2dc162a8b79"></a> `CollectiveBuilder`。线程数 `NumLoadThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L105)

<a id="rule-07377f9b1070e"></a> `CollectiveBuilder`。线程数 `NumLoadThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L105)

<a id="rule-cfefc8bedc1cb"></a> `CollectiveBuilder`。线程数 `NumLoadThreads` 取 `128`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_cpasync_umma_builder.inl#L101)

<a id="rule-baeee2194da57"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `get_ScaleGranularityK<LayoutScale>()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L313)

<a id="rule-23b9585bdfcdb"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `get_ScaleGranularityK<LayoutScale>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L313)

<a id="rule-d19ebe60894b5"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `get_ScaleGranularityK<LayoutScale>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L312)

<a id="rule-62ea12613953f"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `get_ScaleGranularityK<LayoutScale>()`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_mixed_input_umma_builder.inl#L309)

<a id="rule-ca138579a2d27"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L387)

<a id="rule-02bddb78c1d49"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L380)

<a id="rule-8d0e940aafcef"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L386)

<a id="rule-f1656dc7cab98"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L385)

<a id="rule-47baa8173b19c"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityK` 取 `size<1,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L385)

<a id="rule-001c14fa8e4cb"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L385)

<a id="rule-d8bb7f53ede25"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L378)

<a id="rule-5ac7e7883144f"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L384)

<a id="rule-b6642eec73632"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L383)

<a id="rule-c6abcac1e95c2"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityM` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFATag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L383)

<a id="rule-857274326df85"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L386)

<a id="rule-c41b484e0be2b"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L379)

<a id="rule-12f081d8600a3"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L385)

<a id="rule-d2474f0f88972"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L384)

<a id="rule-bf31928bdbab9"></a> `CollectiveBuilder`。缩放项 `ScaleGranularityN` 取 `size<0,0>(cute::remove_pointer_t<GmemLayoutSFBTag>{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_blockwise_umma_builder.inl#L384)

<a id="rule-f65da8df18469"></a> `CollectiveConv`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L116)

<a id="rule-fcab716856a92"></a> `CollectiveConv`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L107)

<a id="rule-23a57f829c993"></a> `CollectiveConv`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L119)

<a id="rule-ae34d7677c017"></a> `CollectiveConv`。cluster 配置 `IsDynamicCluster` 取 `not cute::is_static_v<ClusterShape>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L116)

<a id="rule-ca23ecc996954"></a> `CollectiveConv`。几何形状 `TileShapeMNKLRank` 取 `rank(TileShapeMNKL_{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L177)

<a id="rule-13e7925d44a26"></a> `CollectiveConv`。几何形状 `TileShapeMNKLRank` 取 `rank(TileShapeMNKL_{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L168)

<a id="rule-b0cbd01d8c724"></a> `CollectiveConv`。几何形状 `TileShapeMNKLRank` 取 `rank(TileShapeMNKL_{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L180)

<a id="rule-d4e3bea139061"></a> `CollectiveConv`。几何形状 `TileShapeMNKLRank` 取 `rank(TileShapeMNKL_{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L177)

<a id="rule-51274f9cd33af"></a> `CollectiveConv`。数量 `NumTensorDimensions` 取 `NumSpatialDimensions + 2`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L111)

<a id="rule-60685b6918d42"></a> `CollectiveConv`。数量 `NumTensorDimensions` 取 `NumSpatialDimensions + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L102)

<a id="rule-9b41c32a85588"></a> `CollectiveConv`。数量 `NumTensorDimensions` 取 `NumSpatialDimensions + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L114)

<a id="rule-73ec79c977b99"></a> `CollectiveConv`。数量 `NumTensorDimensions` 取 `NumSpatialDimensions + 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L111)

<a id="rule-5a939df21a7ec"></a> `CollectiveConv`。步幅 `is_strided_dgrad` 取 `ConvOp == conv::Operator::kDgrad && not is_im2col_A && not is_im2col_B`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L175)

<a id="rule-c149314d11e39"></a> `CollectiveConv`。步幅 `is_strided_dgrad` 取 `ConvOp == conv::Operator::kDgrad && not is_im2col_A && not is_im2col_B`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L166)

<a id="rule-7fa8a96d1a460"></a> `CollectiveConv`。步幅 `is_strided_dgrad` 取 `ConvOp == conv::Operator::kDgrad && not is_im2col_A && not is_im2col_B`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L178)

<a id="rule-b06f757f5e1ca"></a> `CollectiveConv`。步幅 `is_strided_dgrad` 取 `ConvOp == conv::Operator::kDgrad && not is_im2col_A && not is_im2col_B`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/collective/sm100_implicit_gemm_umma_warpspecialized.hpp#L175)

<a id="rule-eba66a676902c"></a> `CollectiveEpilogue`。参与组或分组 `IsGroupedGemmKernel` 取 `!cute::is_same_v<InternalStrideD, StrideD>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm100_epilogue_array_planar_complex_tma_warpspecialized.hpp#L141)

<a id="rule-fec38eaa62fc1"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L359)

<a id="rule-62a0747c2cf5d"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L361)

<a id="rule-c0e61c5530209"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L362)

<a id="rule-e6fddd1bf6f44"></a> `CollectiveMma`。A 的元素对齐 `SmemAlignmentA` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutA{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L359)

<a id="rule-7be749c7e1d4e"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L361)

<a id="rule-9599f6868c56a"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L363)

<a id="rule-c789e0dc3834a"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L364)

<a id="rule-ff6ebd0bdd359"></a> `CollectiveMma`。B 的元素对齐 `SmemAlignmentB` 取 `cutlass::detail::alignment_for_swizzle(SmemLayoutB{})`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L361)

<a id="rule-d603afef69f73"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L165)

<a id="rule-1922d2d411808"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L133)

<a id="rule-264d1a2f87222"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L165)

<a id="rule-98e62d20765aa"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L165)

<a id="rule-08e6b4974de3b"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L168)

<a id="rule-dc2a03ee5baad"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L136)

<a id="rule-ecf33d4df961e"></a> `CollectiveMma`。MMA 组织 `ElementAMmaSparsity` 取 `ElementAMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L133)

<a id="rule-97c7945ec6ede"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L171)

<a id="rule-940855a5c5d22"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_sparse_mma_warpspecialized.hpp#L146)

<a id="rule-6ae0dadb9f220"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L171)

<a id="rule-98e7a90f43b1c"></a> `CollectiveMma`。MMA 组织 `ElementEMmaSparsity` 取 `ElementEMma::sparsity`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_sparse_mma_warpspecialized.hpp#L171)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
