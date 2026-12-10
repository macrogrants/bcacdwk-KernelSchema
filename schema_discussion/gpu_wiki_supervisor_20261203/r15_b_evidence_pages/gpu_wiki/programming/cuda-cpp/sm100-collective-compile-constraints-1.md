# SM100 collective · 编译时的形状与类型条件（1）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## fmha_common · `::gemm_reset_zero_acc`

<a id="gate-868043fcbad77986"></a> 同时满足：（`rA` 必须等于 `3`）；（`rB` 必须等于 `3`）；（`rC` 必须等于 `3`）。 [FlashMLA@9241ae3e 第 46 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/collective/fmha_common.hpp#L46)

## sm100_9xBF16_interleaved_complex_umma_builder · `CollectiveBuilder`

<a id="gate-648f9e8358756f3c"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 80 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L80)

<a id="gate-2acaca8378e61fad"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 80 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_interleaved_complex_umma_builder.inl#L80)

## sm100_9xBF16_umma_builder · `::sm100_compute_stage_count_or_override_fast_fp32`

<a id="gate-95cb008d24005fe3"></a> `CtaN` 最大为 `128`。 [cutlass@e8ecfad7 第 60 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L60)

<a id="gate-140b3f8db53e207e"></a> `CtaN` 最大为 `128`。 [hpc-ops@383b07ad 第 60 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L60)

<a id="gate-c5da30b0e91ae326"></a> `CtaN` 最大为 `128`。 [cutlass@f3fde583 第 60 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L60)

<a id="gate-cf9e0d98657c02b8"></a> `CtaN` 最大为 `128`。 [cutlass@147f5673 第 60 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L60)

<a id="gate-9748c8a3560e47e5"></a> `CtaN` 最大为 `128`。 [cutlass@71275920 第 60 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L60)

<a id="gate-e3a6877bdb8e0881"></a> `CtaN` 最大为 `128`。 [cutlass@df18f5e4 第 60 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L60)

<a id="gate-893fc093ea29cb67"></a> 同时满足：（`Load2TransformStageCount` 最小为 `2`）；（`Transform2MmaStageCount` 最小为 `2`）；（`AccumulatorStageCount` 最小为 `2`）。 [cutlass@e8ecfad7 第 105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L105)

<a id="gate-d0859405409dee28"></a> 同时满足：（`Load2TransformStageCount` 最小为 `2`）；（`Transform2MmaStageCount` 最小为 `2`）；（`AccumulatorStageCount` 最小为 `2`）。 [hpc-ops@383b07ad 第 105 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L105)

<a id="gate-4613195198611711"></a> 同时满足：（`Load2TransformStageCount` 最小为 `2`）；（`Transform2MmaStageCount` 最小为 `2`）；（`AccumulatorStageCount` 最小为 `2`）。 [cutlass@f3fde583 第 100 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L100)

<a id="gate-c161208d19e6d72f"></a> 同时满足：（`Load2TransformStageCount` 最小为 `2`）；（`Transform2MmaStageCount` 最小为 `2`）；（`AccumulatorStageCount` 最小为 `2`）。 [cutlass@147f5673 第 100 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L100)

<a id="gate-ae35609c61dbc79d"></a> 同时满足：（`Load2TransformStageCount` 最小为 `2`）；（`Transform2MmaStageCount` 最小为 `2`）；（`AccumulatorStageCount` 最小为 `2`）。 [cutlass@71275920 第 100 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L100)

<a id="gate-1d69dbae689af518"></a> 同时满足：（`Load2TransformStageCount` 最小为 `2`）；（`Transform2MmaStageCount` 最小为 `2`）；（`AccumulatorStageCount` 最小为 `2`）。 [cutlass@df18f5e4 第 98 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_9xBF16_umma_builder.inl#L98)

## sm100_blockscaled_mixed_tma_cpasync_umma_builder · `CollectiveBuilder`

<a id="gate-727e07b860057ba5"></a> `PipelineStages` 必须大于 `0`。 [cutlass@e8ecfad7 第 262 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L262)

<a id="gate-b1f9b57b952318c7"></a> `PipelineStages` 必须大于 `0`。 [hpc-ops@383b07ad 第 247 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L247)

<a id="gate-ea88998f7cf71466"></a> `PipelineStages` 必须大于 `0`。 [cutlass@f3fde583 第 247 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L247)

<a id="gate-bf4892fdb36e4100"></a> `PipelineStages` 必须大于 `0`。 [cutlass@b46b16d0 第 252 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L252)

<a id="gate-2a89885598b13826"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@e8ecfad7 第 140 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L140)

<a id="gate-3e6e7bf2094be1a6"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [hpc-ops@383b07ad 第 134 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L134)

<a id="gate-a5aef93676f8c2c7"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@f3fde583 第 134 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L134)

<a id="gate-d534880dbe2ee8d5"></a> `TileShape_MNK` 必须满足编译期静态形状或布局条件。 [cutlass@b46b16d0 第 139 行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_blockscaled_mixed_tma_cpasync_umma_builder.inl#L139)

## sm100_blockscaled_mma_array_warpspecialized · `::mma`

<a id="gate-f774e3b1cc01f9ac"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 1004 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L1004)

<a id="gate-d51dfcd74b7cc227"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 1001 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L1001)

<a id="gate-9ef2c83a61a9ac64"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@f3fde583 第 985 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L985)

<a id="gate-54e87abaa4d80b51"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@71275920 第 1001 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L1001)

<a id="gate-f58a102bf8259f4b"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@df18f5e4 第 951 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L951)

<a id="gate-92789e24bd56500d"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@e8ecfad7 第 1005 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L1005)

<a id="gate-e0e80ce73df8ee9f"></a> `rank(FrgLayout{})` 必须等于 `3`。 [hpc-ops@383b07ad 第 1002 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L1002)

<a id="gate-fe7c111bdc0bcef7"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@f3fde583 第 986 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L986)

<a id="gate-139bc6a2126586e7"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@71275920 第 1002 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L1002)

<a id="gate-d5a653867a208c13"></a> `rank(FrgLayout{})` 必须等于 `3`。 [cutlass@df18f5e4 第 952 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L952)

## sm100_blockscaled_mma_array_warpspecialized · `::mma_init`

<a id="gate-b5c173caaadf0688"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 835 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L835)

<a id="gate-9f0b52082bbc8214"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 832 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L832)

<a id="gate-7c79878ccdaab9ea"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 817 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L817)

<a id="gate-ece41276fb7d00ad"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@71275920 第 832 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L832)

<a id="gate-1b870c00775ea624"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `A 的共享视图的 mode 3 长度`。 [cutlass@df18f5e4 第 780 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L780)

<a id="gate-25100899b5738259"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@e8ecfad7 第 836 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L836)

<a id="gate-46ef70987cdb41bb"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [hpc-ops@383b07ad 第 833 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L833)

<a id="gate-f29d9a5a0d9677e7"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@f3fde583 第 818 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L818)

<a id="gate-63f48afd007d01e0"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@71275920 第 833 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L833)

<a id="gate-1ad7fa827f6275b8"></a> `Int<DispatchPolicy::Stages>{}` 必须等于 `B 的共享视图的 mode 3 长度`。 [cutlass@df18f5e4 第 781 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L781)

## sm100_blockscaled_mma_array_warpspecialized · `CollectiveMma`

<a id="gate-96ca5bbc50b418e0"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 212 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L212)

<a id="gate-413bc1563146f62e"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 220 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L220)

<a id="gate-3d41313a76a8a1c9"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 214 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L214)

<a id="gate-0c8c0b832e4899c0"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 222 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L222)

<a id="gate-c00fd89d88970ff9"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L172)

<a id="gate-bb2d41e43955ab28"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [hpc-ops@383b07ad 第 174 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L174)

<a id="gate-9a22c3964196dcf1"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@f3fde583 第 169 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L169)

<a id="gate-aeef8691fb6992d4"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@71275920 第 174 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L174)

<a id="gate-62b778b917afaf77"></a> A、B 必须同时由运行时选择数据类型，或同时由静态元素类型决定；只动态指定一侧会触发这条断言。 [cutlass@df18f5e4 第 173 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L173)

<a id="gate-2c7ef2a3060e5e9c"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 211 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L211)

<a id="gate-e7bbf69c6996f429"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 213 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L213)

<a id="gate-cadd0fa5042927fe"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 208 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L208)

<a id="gate-7dd0af34f47d43ee"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@71275920 第 213 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L213)

<a id="gate-c074d40d131e1f88"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 217 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L217)

<a id="gate-4819f94d5feb2e99"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 219 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L219)

<a id="gate-0e515c9b857c7b9f"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L214)

<a id="gate-70235894667dcd9f"></a> `(size<1>(TileShape{}) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@71275920 第 219 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L219)

<a id="gate-a0acf16102a22e0d"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 212 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L212)

<a id="gate-2bcd8517ad632331"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 214 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L214)

<a id="gate-555a6d43421f1f61"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 209 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L209)

<a id="gate-41027f4913f26c7f"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@71275920 第 214 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L214)

<a id="gate-01da751cca211c38"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L218)

<a id="gate-75333311f6cee727"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 220 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L220)

<a id="gate-eac881ba667376d4"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L215)

<a id="gate-cab244b666d21e92"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@71275920 第 220 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L220)

<a id="gate-581c4a0a5a077b93"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L246)

<a id="gate-bff800d69b9b1e23"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 248 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L248)

<a id="gate-aca66a9faa799fd9"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 243 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L243)

<a id="gate-f86134ac74d20878"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@71275920 第 248 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L248)

<a id="gate-30db98b70b4baede"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 251 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L251)

<a id="gate-aceadbdd5fcd2604"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 157 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L157)

<a id="gate-45f27f934aea4bf9"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L159)

<a id="gate-b57ae4a9b888480d"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@f3fde583 第 154 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L154)

<a id="gate-cf7541776a55e892"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@71275920 第 159 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L159)

<a id="gate-27fb8026f9f2cf9a"></a> `remove_cvref_t<decltype(get<1>(ElementPairA{}))>`、`remove_cvref_t<decltype(get<1>(ElementPairB{}))>` 必须满足“类型相同”。 [cutlass@df18f5e4 第 157 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L157)

<a id="gate-649a2e9db751076d"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L213)

<a id="gate-27ad360186a3c2e2"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 215 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L215)

<a id="gate-e72b4c315008eaa0"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L210)

<a id="gate-d5caa055ebcbc421"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@71275920 第 215 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L215)

<a id="gate-c7709c1f0f6bbaae"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@df18f5e4 第 216 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L216)

<a id="gate-dfc8c0e58d7663e1"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L219)

<a id="gate-e47b0ba7b4ad90cf"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 221 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L221)

<a id="gate-2a8e1f2e80f9ea0a"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L216)

<a id="gate-1ffabc7cc457cc02"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@71275920 第 221 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L221)

<a id="gate-4352c11bd578f751"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@df18f5e4 第 224 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L224)

<a id="gate-30e241c7aa712770"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L125)

<a id="gate-56d29dcede052ee1"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 122 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L122)

<a id="gate-0e9723afd8caa901"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@f3fde583 第 122 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L122)

<a id="gate-9623a5fe16f9d380"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@71275920 第 122 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L122)

<a id="gate-c2f9f3f674442253"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@df18f5e4 第 127 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L127)

<a id="gate-103b3404d1b017c9"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 210 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L210)

<a id="gate-aa8ba3e387f0c742"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 212 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L212)

<a id="gate-6d8ac86c2e9b903b"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L207)

<a id="gate-e558fadde9f9bf54"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@71275920 第 212 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L212)

<a id="gate-d5dbbc7391c6f0c7"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L211)

<a id="gate-6460e58285af77e1"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 216 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L216)

<a id="gate-41467b2a13c1b06d"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 218 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L218)

<a id="gate-9dc109f6a8aeb247"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 213 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L213)

<a id="gate-dcb6d6e95f0c042f"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@71275920 第 218 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L218)

<a id="gate-87f9ca2af354cc4a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 219 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L219)

<a id="gate-2a37cbc71d121052"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@df18f5e4 第 131 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L131)

<a id="gate-8d57625c9daa329b"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@e8ecfad7 第 129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L129)

<a id="gate-5750ffb51bfb720b"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [hpc-ops@383b07ad 第 126 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L126)

<a id="gate-fe725110f8bb5bae"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L126)

<a id="gate-3ba350e8d328021d"></a> 以下任选一项：（`shape<1>(CtaShape_MNK{})` 必须等于 `192`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `64`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `128`）；（`shape<1>(CtaShape_MNK{})` 必须等于 `256`）。 [cutlass@71275920 第 126 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized.hpp#L126)

## sm100_blockscaled_mma_array_warpspecialized_rcggemm · `::mma`

<a id="gate-dcff0c3abe81019a"></a> `FrgEngine` 必须满足Tensor Memory条件。 [cutlass@e8ecfad7 第 971 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L971)

<a id="gate-3f58775f14156f06"></a> `FrgEngine` 必须满足Tensor Memory条件。 [hpc-ops@383b07ad 第 968 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_blockscaled_mma_array_warpspecialized_rcggemm.hpp#L968)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
