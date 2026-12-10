# SM100 gemm · 构建器与关联类型（5）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-3c3653b21659d2"></a> **`::genericFp8GemmKernelLauncherSm100`**。条件 `编译分支 ENABLE_BF16`。

<a id="type-3c3653b21659d2-c85516"></a> 元素或操作数表示 `ElementOutput` 在此特化采用 `typename platform::conditional< platform::is_same<ElementOutput_, __nv_bfloat16>::value, bfloat16_t, ElementOutput_>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/fp8_gemm_template_sm100.h#L98)

<a id="type-b783635e374a62"></a> **`::get_utccp_smem_desc_tensor`**。

<a id="type-b783635e374a62-0c5aa8"></a> 坐标到存储偏移的映射 `VecLayout` 在此特化采用 `decltype(layout<0>(TLayout{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L401)

<a id="type-a0f7ff4feff8a9"></a> **`::get_utccp_smem_desc_tensor`**。

<a id="type-a0f7ff4feff8a9-0c5aa8"></a> 坐标到存储偏移的映射 `VecLayout` 在此特化采用 `decltype(layout<0>(TLayout{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L371)

<a id="type-f1a453f1f1c64b"></a> **`::groupwise_test`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f1a453f1f1c64b-ac3003"></a> 回写路径 `Epilogue1SM` 在此特化采用 `conditional_t<NoSmemEpilogue, epilogue::BlockwiseNoSmemWarpSpecialized1Sm, epilogue::TmaWarpSpecialized1Sm>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L83)

<a id="type-f1a453f1f1c64b-ea9fcf"></a> 回写路径 `Epilogue2SM` 在此特化采用 `conditional_t<NoSmemEpilogue, epilogue::BlockwiseNoSmemWarpSpecialized2Sm, epilogue::TmaWarpSpecialized2Sm>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L84)

<a id="type-f1a453f1f1c64b-ca52d9"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, SFAMajor, SFBMajor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L85)

<a id="type-f1a453f1f1c64b-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L86)

<a id="type-f1a453f1f1c64b-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L87)

<a id="type-f1a453f1f1c64b-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L110)

<a id="type-50aec84728b7d8"></a> **`::groupwise_test`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-50aec84728b7d8-ac3003"></a> 回写路径 `Epilogue1SM` 在此特化采用 `conditional_t<NoSmemEpilogue, epilogue::BlockwiseNoSmemWarpSpecialized1Sm, epilogue::TmaWarpSpecialized1Sm>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L83)

<a id="type-50aec84728b7d8-ea9fcf"></a> 回写路径 `Epilogue2SM` 在此特化采用 `conditional_t<NoSmemEpilogue, epilogue::BlockwiseNoSmemWarpSpecialized2Sm, epilogue::TmaWarpSpecialized2Sm>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L84)

<a id="type-50aec84728b7d8-ca52d9"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, SFAMajor, SFBMajor>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L85)

<a id="type-50aec84728b7d8-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L86)

<a id="type-50aec84728b7d8-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L87)

<a id="type-50aec84728b7d8-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm100_gemm_f8_f8_f8_tensor_op_f32_blockwise.cu#L110)

<a id="type-fd1cf2e2955846"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fd1cf2e2955846-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/blackwell/02_mma_tma_sm100.cu#L610)

<a id="type-bbb40901b25433"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bbb40901b25433-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/blackwell/01_mma_sm100.cu#L532)

<a id="type-77b077452e3de3"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-77b077452e3de3-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/blackwell/03_mma_tma_multicast_sm100.cu#L649)

<a id="type-9415f3312a61a5"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9415f3312a61a5-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/blackwell/04_mma_tma_2sm_sm100.cu#L656)

<a id="type-3190716bdf39a5"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3190716bdf39a5-421fe6"></a> 累加器表示 `TypeAccumulator` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/cute/tutorial/blackwell/05_mma_tma_epi_sm100.cu#L763)

<a id="type-b6b4144807fffe"></a> **`::sm100_bf16_gemm_impl`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-b6b4144807fffe-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L52)

<a id="type-96f66db744cb56"></a> **`::sm100_bf16_mega_moe_impl`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-96f66db744cb56-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_mega_moe.cuh#L60)

<a id="type-5ca6a22b8bb9b3"></a> **`::sm100_bmn_bnk_mn_gemm_impl`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-5ca6a22b8bb9b3-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bmk_bnk_mn.cuh#L26)

<a id="type-f082355b987fa6"></a> **`::sm100_fp8_fp4_gemm_1d1d_impl`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-f082355b987fa6-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L42)

<a id="type-ad9925ec4f00a9"></a> **`::sm100_fp8_fp4_mega_moe_impl`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-ad9925ec4f00a9-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_mega_moe.cuh#L66)

<a id="type-ab7d0fb776f071"></a> **`::sm100_tf32_hc_prenorm_gemm_impl`**。条件 `编译分支 defined(__CLION_IDE__)`。

<a id="type-ab7d0fb776f071-03b036"></a> 同步对象 `Barrier` 在此特化采用 `arch::ClusterTransactionBarrier`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L49)

<a id="type-966e1d9c8b5826"></a> **`ConvUniversal`**。

<a id="type-966e1d9c8b5826-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L90)

<a id="type-966e1d9c8b5826-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L91)

<a id="type-966e1d9c8b5826-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L105)

<a id="type-966e1d9c8b5826-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L106)

<a id="type-966e1d9c8b5826-8da288"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename gemm::kernel::detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L115)

<a id="type-966e1d9c8b5826-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L117)

<a id="type-966e1d9c8b5826-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L118)

<a id="type-966e1d9c8b5826-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L149)

<a id="type-966e1d9c8b5826-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L151)

<a id="type-966e1d9c8b5826-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L152)

<a id="type-ed0ba0bdf216bf"></a> **`ConvUniversal`**。

<a id="type-ed0ba0bdf216bf-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L90)

<a id="type-ed0ba0bdf216bf-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L91)

<a id="type-ed0ba0bdf216bf-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L105)

<a id="type-ed0ba0bdf216bf-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L106)

<a id="type-ed0ba0bdf216bf-8da288"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename gemm::kernel::detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount>::Scheduler`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L115)

<a id="type-ed0ba0bdf216bf-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L117)

<a id="type-ed0ba0bdf216bf-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L118)

<a id="type-ed0ba0bdf216bf-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L149)

<a id="type-ed0ba0bdf216bf-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L151)

<a id="type-ed0ba0bdf216bf-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L152)

<a id="type-0ccf4d33744f6f"></a> **`ConvUniversal`**。

<a id="type-0ccf4d33744f6f-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L90)

<a id="type-0ccf4d33744f6f-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L91)

<a id="type-0ccf4d33744f6f-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L105)

<a id="type-0ccf4d33744f6f-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L106)

<a id="type-0ccf4d33744f6f-8da288"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename gemm::kernel::detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L115)

<a id="type-0ccf4d33744f6f-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L117)

<a id="type-0ccf4d33744f6f-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L118)

<a id="type-0ccf4d33744f6f-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L149)

<a id="type-0ccf4d33744f6f-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L151)

<a id="type-0ccf4d33744f6f-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L152)

<a id="type-e6c46363ab65fa"></a> **`ConvUniversal`**。

<a id="type-e6c46363ab65fa-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L92)

<a id="type-e6c46363ab65fa-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L93)

<a id="type-e6c46363ab65fa-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L107)

<a id="type-e6c46363ab65fa-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L108)

<a id="type-e6c46363ab65fa-8da288"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename gemm::kernel::detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L116)

<a id="type-e6c46363ab65fa-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L118)

<a id="type-e6c46363ab65fa-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L119)

<a id="type-e6c46363ab65fa-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L151)

<a id="type-e6c46363ab65fa-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L153)

<a id="type-e6c46363ab65fa-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L154)

<a id="type-3fda42976fcf2e"></a> **`ConvUniversal`**。

<a id="type-3fda42976fcf2e-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L90)

<a id="type-3fda42976fcf2e-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L91)

<a id="type-3fda42976fcf2e-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L105)

<a id="type-3fda42976fcf2e-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L106)

<a id="type-3fda42976fcf2e-8da288"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename gemm::kernel::detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L115)

<a id="type-3fda42976fcf2e-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L117)

<a id="type-3fda42976fcf2e-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L118)

<a id="type-3fda42976fcf2e-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L149)

<a id="type-3fda42976fcf2e-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L151)

<a id="type-3fda42976fcf2e-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L152)

<a id="type-d9f5ad502fbfb5"></a> **`ConvUniversal`**。

<a id="type-d9f5ad502fbfb5-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L90)

<a id="type-d9f5ad502fbfb5-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L91)

<a id="type-d9f5ad502fbfb5-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L105)

<a id="type-d9f5ad502fbfb5-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L106)

<a id="type-d9f5ad502fbfb5-8da288"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename gemm::kernel::detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L115)

<a id="type-d9f5ad502fbfb5-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L117)

<a id="type-d9f5ad502fbfb5-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L118)

<a id="type-d9f5ad502fbfb5-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L149)

<a id="type-d9f5ad502fbfb5-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L151)

<a id="type-d9f5ad502fbfb5-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/kernel/sm100_implicit_gemm_tma_warpspecialized.hpp#L152)

<a id="type-d31c4d059b1d06"></a> **`DescriptorIterator`**。

<a id="type-d31c4d059b1d06-5af23d"></a> 元素表示 `element_type` 在此特化采用 `SmemDescriptor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L317)

<a id="type-5e89ecf535820c"></a> **`DescriptorIterator`**。

<a id="type-5e89ecf535820c-5af23d"></a> 元素表示 `element_type` 在此特化采用 `SmemDescriptor`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_traits_sm100.hpp#L287)

<a id="type-e0f7618b57ea0e"></a> **`GemmUniversal`**。

<a id="type-e0f7618b57ea0e-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L97)

<a id="type-e0f7618b57ea0e-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L98)

<a id="type-e0f7618b57ea0e-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L104)

<a id="type-e0f7618b57ea0e-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L105)

<a id="type-e0f7618b57ea0e-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L118)

<a id="type-e0f7618b57ea0e-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L119)

<a id="type-e0f7618b57ea0e-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L135)

<a id="type-e0f7618b57ea0e-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L137)

<a id="type-e0f7618b57ea0e-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L139)

<a id="type-e0f7618b57ea0e-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L140)

<a id="type-e0f7618b57ea0e-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L177)

<a id="type-e0f7618b57ea0e-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L180)

<a id="type-77f01810825e69"></a> **`GemmUniversal`**。

<a id="type-77f01810825e69-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-77f01810825e69-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L102)

<a id="type-77f01810825e69-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L108)

<a id="type-77f01810825e69-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L109)

<a id="type-77f01810825e69-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L122)

<a id="type-77f01810825e69-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L123)

<a id="type-77f01810825e69-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L137)

<a id="type-77f01810825e69-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L139)

<a id="type-77f01810825e69-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L141)

<a id="type-77f01810825e69-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L142)

<a id="type-77f01810825e69-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L173)

<a id="type-77f01810825e69-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L175)

<a id="type-77f01810825e69-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L176)

<a id="type-ba45b257337746"></a> **`GemmUniversal`**。

<a id="type-ba45b257337746-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L101)

<a id="type-ba45b257337746-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L102)

<a id="type-ba45b257337746-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L113)

<a id="type-ba45b257337746-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L114)

<a id="type-ba45b257337746-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-ba45b257337746-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L123)

<a id="type-ba45b257337746-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L124)

<a id="type-ba45b257337746-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L172)

<a id="type-d81f150687fcc2"></a> **`GemmUniversal`**。

<a id="type-d81f150687fcc2-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L95)

<a id="type-d81f150687fcc2-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L96)

<a id="type-d81f150687fcc2-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L106)

<a id="type-d81f150687fcc2-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L107)

<a id="type-d81f150687fcc2-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L125)

<a id="type-d81f150687fcc2-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L126)

<a id="type-d81f150687fcc2-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L167)

<a id="type-d81f150687fcc2-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L170)

<a id="type-d81f150687fcc2-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L173)

<a id="type-0646aa53ba4e94"></a> **`GemmUniversal`**。

<a id="type-0646aa53ba4e94-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L95)

<a id="type-0646aa53ba4e94-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L96)

<a id="type-0646aa53ba4e94-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L106)

<a id="type-0646aa53ba4e94-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L107)

<a id="type-0646aa53ba4e94-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L113)

<a id="type-0646aa53ba4e94-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L116)

<a id="type-0646aa53ba4e94-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L117)

<a id="type-0646aa53ba4e94-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L163)

<a id="type-9eed56c71a8225"></a> **`GemmUniversal`**。

<a id="type-9eed56c71a8225-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-9eed56c71a8225-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-9eed56c71a8225-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L107)

<a id="type-9eed56c71a8225-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L108)

<a id="type-9eed56c71a8225-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L121)

<a id="type-9eed56c71a8225-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L122)

<a id="type-9eed56c71a8225-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L139)

<a id="type-9eed56c71a8225-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L141)

<a id="type-9eed56c71a8225-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L143)

<a id="type-9eed56c71a8225-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L144)

<a id="type-9eed56c71a8225-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L191)

<a id="type-9eed56c71a8225-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L193)

<a id="type-9eed56c71a8225-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L194)

<a id="type-9eed56c71a8225-4331fe"></a> 生产消费流水结构 `TensorMapReadyPipeline` 在此特化采用 `conditional_t<IsTensorMapUpdateAsync, PipelineAsync<SchedulerPipelineStageCount>, CLCPipeline >`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-9eed56c71a8225-c0348d"></a> 生产消费流水结构 `TensorMapReadyPipelineState` 随 `TensorMapReadyPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-50faee7c26445b"></a> **`GemmUniversal`**。

<a id="type-50faee7c26445b-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L90)

<a id="type-50faee7c26445b-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L91)

<a id="type-50faee7c26445b-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L100)

<a id="type-50faee7c26445b-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L101)

<a id="type-50faee7c26445b-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L117)

<a id="type-50faee7c26445b-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L118)

<a id="type-50faee7c26445b-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L151)

<a id="type-50faee7c26445b-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L152)

<a id="type-1e315f84b7b4df"></a> **`GemmUniversal`**。

<a id="type-1e315f84b7b4df-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L98)

<a id="type-1e315f84b7b4df-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L99)

<a id="type-1e315f84b7b4df-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L109)

<a id="type-1e315f84b7b4df-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L110)

<a id="type-1e315f84b7b4df-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L116)

<a id="type-1e315f84b7b4df-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L119)

<a id="type-1e315f84b7b4df-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-1e315f84b7b4df-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L166)

<a id="type-9fe1faf46b54b4"></a> **`GemmUniversal`**。

<a id="type-9fe1faf46b54b4-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L101)

<a id="type-9fe1faf46b54b4-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L102)

<a id="type-9fe1faf46b54b4-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L113)

<a id="type-9fe1faf46b54b4-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L114)

<a id="type-9fe1faf46b54b4-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-9fe1faf46b54b4-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L123)

<a id="type-9fe1faf46b54b4-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L124)

<a id="type-9fe1faf46b54b4-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L172)

<a id="type-88eb2e3a59fc70"></a> **`GemmUniversal`**。

<a id="type-88eb2e3a59fc70-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L97)

<a id="type-88eb2e3a59fc70-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L98)

<a id="type-88eb2e3a59fc70-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L104)

<a id="type-88eb2e3a59fc70-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L105)

<a id="type-88eb2e3a59fc70-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L118)

<a id="type-88eb2e3a59fc70-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L119)

<a id="type-88eb2e3a59fc70-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L135)

<a id="type-88eb2e3a59fc70-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L137)

<a id="type-88eb2e3a59fc70-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L139)

<a id="type-88eb2e3a59fc70-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L140)

<a id="type-88eb2e3a59fc70-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L177)

<a id="type-88eb2e3a59fc70-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L180)

<a id="type-d998ee8184a608"></a> **`GemmUniversal`**。

<a id="type-d998ee8184a608-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L95)

<a id="type-d998ee8184a608-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L96)

<a id="type-d998ee8184a608-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L101)

<a id="type-d998ee8184a608-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L102)

<a id="type-d998ee8184a608-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L112)

<a id="type-d998ee8184a608-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L113)

<a id="type-d998ee8184a608-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L129)

<a id="type-d998ee8184a608-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L130)

<a id="type-d998ee8184a608-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L167)

<a id="type-d998ee8184a608-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L169)

<a id="type-d998ee8184a608-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L170)

<a id="type-8cba8045e2414d"></a> **`GemmUniversal`**。

<a id="type-8cba8045e2414d-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L101)

<a id="type-8cba8045e2414d-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L102)

<a id="type-8cba8045e2414d-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L113)

<a id="type-8cba8045e2414d-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L114)

<a id="type-8cba8045e2414d-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-8cba8045e2414d-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L123)

<a id="type-8cba8045e2414d-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L124)

<a id="type-8cba8045e2414d-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L171)

<a id="type-e3cfc96efdc016"></a> **`GemmUniversal`**。

<a id="type-e3cfc96efdc016-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-e3cfc96efdc016-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-e3cfc96efdc016-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L107)

<a id="type-e3cfc96efdc016-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L108)

<a id="type-e3cfc96efdc016-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L121)

<a id="type-e3cfc96efdc016-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L122)

<a id="type-e3cfc96efdc016-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L139)

<a id="type-e3cfc96efdc016-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L141)

<a id="type-e3cfc96efdc016-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L143)

<a id="type-e3cfc96efdc016-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L144)

<a id="type-e3cfc96efdc016-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L191)

<a id="type-e3cfc96efdc016-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L193)

<a id="type-e3cfc96efdc016-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L194)

<a id="type-e3cfc96efdc016-4331fe"></a> 生产消费流水结构 `TensorMapReadyPipeline` 在此特化采用 `conditional_t<IsTensorMapUpdateAsync, PipelineAsync<SchedulerPipelineStageCount>, CLCPipeline >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-e3cfc96efdc016-c0348d"></a> 生产消费流水结构 `TensorMapReadyPipelineState` 随 `TensorMapReadyPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-0973f377a6cb53"></a> **`GemmUniversal`**。

<a id="type-0973f377a6cb53-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-0973f377a6cb53-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-0973f377a6cb53-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L107)

<a id="type-0973f377a6cb53-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L108)

<a id="type-0973f377a6cb53-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L121)

<a id="type-0973f377a6cb53-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L122)

<a id="type-0973f377a6cb53-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L139)

<a id="type-0973f377a6cb53-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L141)

<a id="type-0973f377a6cb53-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L143)

<a id="type-0973f377a6cb53-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L144)

<a id="type-0973f377a6cb53-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L191)

<a id="type-0973f377a6cb53-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L193)

<a id="type-0973f377a6cb53-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L194)

<a id="type-0973f377a6cb53-4331fe"></a> 生产消费流水结构 `TensorMapReadyPipeline` 在此特化采用 `conditional_t<IsTensorMapUpdateAsync, PipelineAsync<SchedulerPipelineStageCount>, CLCPipeline >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-0973f377a6cb53-c0348d"></a> 生产消费流水结构 `TensorMapReadyPipelineState` 随 `TensorMapReadyPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-bba176fa7a996d"></a> **`GemmUniversal`**。

<a id="type-bba176fa7a996d-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L95)

<a id="type-bba176fa7a996d-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L96)

<a id="type-bba176fa7a996d-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L101)

<a id="type-bba176fa7a996d-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L102)

<a id="type-bba176fa7a996d-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L112)

<a id="type-bba176fa7a996d-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L113)

<a id="type-bba176fa7a996d-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L129)

<a id="type-bba176fa7a996d-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L130)

<a id="type-bba176fa7a996d-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L167)

<a id="type-bba176fa7a996d-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L169)

<a id="type-bba176fa7a996d-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L170)

<a id="type-f4a7d0b811f919"></a> **`GemmUniversal`**。

<a id="type-f4a7d0b811f919-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L95)

<a id="type-f4a7d0b811f919-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L96)

<a id="type-f4a7d0b811f919-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L106)

<a id="type-f4a7d0b811f919-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L107)

<a id="type-f4a7d0b811f919-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L113)

<a id="type-f4a7d0b811f919-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L116)

<a id="type-f4a7d0b811f919-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L117)

<a id="type-f4a7d0b811f919-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L163)

<a id="type-11883acc065a14"></a> **`GemmUniversal`**。

<a id="type-11883acc065a14-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L95)

<a id="type-11883acc065a14-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L96)

<a id="type-11883acc065a14-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L106)

<a id="type-11883acc065a14-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L107)

<a id="type-11883acc065a14-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L113)

<a id="type-11883acc065a14-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L116)

<a id="type-11883acc065a14-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L117)

<a id="type-11883acc065a14-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L163)

<a id="type-99aae81d55187c"></a> **`GemmUniversal`**。

<a id="type-99aae81d55187c-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L97)

<a id="type-99aae81d55187c-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L98)

<a id="type-99aae81d55187c-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L104)

<a id="type-99aae81d55187c-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L105)

<a id="type-99aae81d55187c-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L118)

<a id="type-99aae81d55187c-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L119)

<a id="type-99aae81d55187c-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L135)

<a id="type-99aae81d55187c-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L137)

<a id="type-99aae81d55187c-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L139)

<a id="type-99aae81d55187c-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L140)

<a id="type-99aae81d55187c-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L177)

<a id="type-99aae81d55187c-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L180)

<a id="type-844d8f41307eff"></a> **`GemmUniversal`**。

<a id="type-844d8f41307eff-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L98)

<a id="type-844d8f41307eff-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L99)

<a id="type-844d8f41307eff-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L104)

<a id="type-844d8f41307eff-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L105)

<a id="type-844d8f41307eff-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L118)

<a id="type-844d8f41307eff-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L119)

<a id="type-844d8f41307eff-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L135)

<a id="type-844d8f41307eff-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L136)

<a id="type-844d8f41307eff-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L173)

<a id="type-844d8f41307eff-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L175)

<a id="type-844d8f41307eff-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L176)

<a id="type-8a6692da413ed6"></a> **`GemmUniversal`**。

<a id="type-8a6692da413ed6-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L90)

<a id="type-8a6692da413ed6-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L91)

<a id="type-8a6692da413ed6-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L100)

<a id="type-8a6692da413ed6-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L101)

<a id="type-8a6692da413ed6-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L117)

<a id="type-8a6692da413ed6-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L118)

<a id="type-8a6692da413ed6-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L151)

<a id="type-8a6692da413ed6-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L152)

<a id="type-946c0b62c7e0f4"></a> **`GemmUniversal`**。

<a id="type-946c0b62c7e0f4-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L101)

<a id="type-946c0b62c7e0f4-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L102)

<a id="type-946c0b62c7e0f4-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L113)

<a id="type-946c0b62c7e0f4-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L114)

<a id="type-946c0b62c7e0f4-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-946c0b62c7e0f4-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L123)

<a id="type-946c0b62c7e0f4-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L124)

<a id="type-946c0b62c7e0f4-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L170)

<a id="type-34c2a74851964a"></a> **`GemmUniversal`**。

<a id="type-34c2a74851964a-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L95)

<a id="type-34c2a74851964a-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L96)

<a id="type-34c2a74851964a-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L106)

<a id="type-34c2a74851964a-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L107)

<a id="type-34c2a74851964a-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L125)

<a id="type-34c2a74851964a-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L126)

<a id="type-34c2a74851964a-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L167)

<a id="type-34c2a74851964a-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L170)

<a id="type-34c2a74851964a-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L173)

<a id="type-fd868589e0dfe1"></a> **`GemmUniversal`**。

<a id="type-fd868589e0dfe1-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L101)

<a id="type-fd868589e0dfe1-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L102)

<a id="type-fd868589e0dfe1-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L113)

<a id="type-fd868589e0dfe1-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L114)

<a id="type-fd868589e0dfe1-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-fd868589e0dfe1-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L123)

<a id="type-fd868589e0dfe1-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L124)

<a id="type-fd868589e0dfe1-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L171)

<a id="type-d59d63b1d82191"></a> **`GemmUniversal`**。

<a id="type-d59d63b1d82191-a34d5e"></a> 问题形状类型 `ProblemShapeGemm` 在此特化采用 `decltype(get_problem_shape_gemm(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L116)

<a id="type-d59d63b1d82191-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L133)

<a id="type-d59d63b1d82191-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L134)

<a id="type-d59d63b1d82191-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L144)

<a id="type-d59d63b1d82191-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L145)

<a id="type-d59d63b1d82191-789135"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel && !IsMoEScheduler, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L160)

<a id="type-d59d63b1d82191-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="type-d59d63b1d82191-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L163)

<a id="type-d59d63b1d82191-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="type-d59d63b1d82191-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L204)

<a id="type-d59d63b1d82191-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L205)

<a id="type-a930dfc5472f8c"></a> **`GemmUniversal`**。

<a id="type-a930dfc5472f8c-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L101)

<a id="type-a930dfc5472f8c-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L102)

<a id="type-a930dfc5472f8c-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L113)

<a id="type-a930dfc5472f8c-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L114)

<a id="type-a930dfc5472f8c-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-a930dfc5472f8c-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L123)

<a id="type-a930dfc5472f8c-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L124)

<a id="type-a930dfc5472f8c-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_input_transform.hpp#L171)

<a id="type-736112697d3bc8"></a> **`GemmUniversal`**。

<a id="type-736112697d3bc8-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L98)

<a id="type-736112697d3bc8-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L99)

<a id="type-736112697d3bc8-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L109)

<a id="type-736112697d3bc8-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L110)

<a id="type-736112697d3bc8-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L116)

<a id="type-736112697d3bc8-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L119)

<a id="type-736112697d3bc8-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-736112697d3bc8-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L166)

<a id="type-7a6d51b342316a"></a> **`GemmUniversal`**。

<a id="type-7a6d51b342316a-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L98)

<a id="type-7a6d51b342316a-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L99)

<a id="type-7a6d51b342316a-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L109)

<a id="type-7a6d51b342316a-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L110)

<a id="type-7a6d51b342316a-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L116)

<a id="type-7a6d51b342316a-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L119)

<a id="type-7a6d51b342316a-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-7a6d51b342316a-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L167)

<a id="type-69b2ed796cef84"></a> **`GemmUniversal`**。

<a id="type-69b2ed796cef84-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L95)

<a id="type-69b2ed796cef84-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L96)

<a id="type-69b2ed796cef84-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L106)

<a id="type-69b2ed796cef84-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L107)

<a id="type-69b2ed796cef84-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L125)

<a id="type-69b2ed796cef84-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L126)

<a id="type-69b2ed796cef84-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L167)

<a id="type-69b2ed796cef84-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L170)

<a id="type-69b2ed796cef84-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L173)

<a id="type-a8b58f1a325dc6"></a> **`GemmUniversal`**。

<a id="type-a8b58f1a325dc6-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L97)

<a id="type-a8b58f1a325dc6-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L98)

<a id="type-a8b58f1a325dc6-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L104)

<a id="type-a8b58f1a325dc6-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L105)

<a id="type-a8b58f1a325dc6-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L118)

<a id="type-a8b58f1a325dc6-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L119)

<a id="type-a8b58f1a325dc6-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L135)

<a id="type-a8b58f1a325dc6-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L137)

<a id="type-a8b58f1a325dc6-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L139)

<a id="type-a8b58f1a325dc6-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L140)

<a id="type-a8b58f1a325dc6-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L177)

<a id="type-a8b58f1a325dc6-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L180)

<a id="type-c69b2824c92a13"></a> **`GemmUniversal`**。

<a id="type-c69b2824c92a13-a34d5e"></a> 问题形状类型 `ProblemShapeGemm` 在此特化采用 `decltype(get_problem_shape_gemm(ProblemShape{}))`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L116)

<a id="type-c69b2824c92a13-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L133)

<a id="type-c69b2824c92a13-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L134)

<a id="type-c69b2824c92a13-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L144)

<a id="type-c69b2824c92a13-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L145)

<a id="type-c69b2824c92a13-789135"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel && !IsMoEScheduler, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L160)

<a id="type-c69b2824c92a13-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="type-c69b2824c92a13-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L163)

<a id="type-c69b2824c92a13-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="type-c69b2824c92a13-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L204)

<a id="type-c69b2824c92a13-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L205)

<a id="type-4eb3674f1b5b12"></a> **`GemmUniversal`**。

<a id="type-4eb3674f1b5b12-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L95)

<a id="type-4eb3674f1b5b12-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L96)

<a id="type-4eb3674f1b5b12-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L101)

<a id="type-4eb3674f1b5b12-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L102)

<a id="type-4eb3674f1b5b12-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L112)

<a id="type-4eb3674f1b5b12-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L113)

<a id="type-4eb3674f1b5b12-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L129)

<a id="type-4eb3674f1b5b12-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L130)

<a id="type-4eb3674f1b5b12-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L168)

<a id="type-4eb3674f1b5b12-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L170)

<a id="type-4eb3674f1b5b12-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L171)

<a id="type-90c94deac80ccb"></a> **`GemmUniversal`**。

<a id="type-90c94deac80ccb-a34d5e"></a> 问题形状类型 `ProblemShapeGemm` 在此特化采用 `decltype(get_problem_shape_gemm(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L116)

<a id="type-90c94deac80ccb-23cde8"></a> 任务分发或静态调度 `ProblemShapeScheduler` 在此特化采用 `decltype(get_problem_shape_scheduler(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L117)

<a id="type-90c94deac80ccb-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L134)

<a id="type-90c94deac80ccb-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L135)

<a id="type-90c94deac80ccb-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L145)

<a id="type-90c94deac80ccb-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L146)

<a id="type-90c94deac80ccb-789135"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel && !IsMoEScheduler, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L161)

<a id="type-90c94deac80ccb-0d1067"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShapeScheduler>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L162)

<a id="type-90c94deac80ccb-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L164)

<a id="type-90c94deac80ccb-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L165)

<a id="type-90c94deac80ccb-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L205)

<a id="type-90c94deac80ccb-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L206)

<a id="type-cbe35a9ebbdbe2"></a> **`GemmUniversal`**。

<a id="type-cbe35a9ebbdbe2-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L95)

<a id="type-cbe35a9ebbdbe2-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L96)

<a id="type-cbe35a9ebbdbe2-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L106)

<a id="type-cbe35a9ebbdbe2-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L107)

<a id="type-cbe35a9ebbdbe2-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L125)

<a id="type-cbe35a9ebbdbe2-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L126)

<a id="type-cbe35a9ebbdbe2-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L167)

<a id="type-cbe35a9ebbdbe2-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L170)

<a id="type-cbe35a9ebbdbe2-99779a"></a> 主循环路径 `MainloopSFPipelineState` 随 `MainloopSFPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mma_transform.hpp#L173)

<a id="type-8d54770863f760"></a> **`GemmUniversal`**。

<a id="type-8d54770863f760-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L98)

<a id="type-8d54770863f760-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L99)

<a id="type-8d54770863f760-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L104)

<a id="type-8d54770863f760-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L105)

<a id="type-8d54770863f760-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L118)

<a id="type-8d54770863f760-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L119)

<a id="type-8d54770863f760-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L135)

<a id="type-8d54770863f760-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L136)

<a id="type-8d54770863f760-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L173)

<a id="type-8d54770863f760-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L175)

<a id="type-8d54770863f760-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L176)

<a id="type-08862cd7126bf9"></a> **`GemmUniversal`**。

<a id="type-08862cd7126bf9-a34d5e"></a> 问题形状类型 `ProblemShapeGemm` 在此特化采用 `decltype(get_problem_shape_gemm(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L130)

<a id="type-08862cd7126bf9-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L147)

<a id="type-08862cd7126bf9-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L148)

<a id="type-08862cd7126bf9-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L158)

<a id="type-08862cd7126bf9-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L159)

<a id="type-08862cd7126bf9-789135"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel && !IsMoEScheduler, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L173)

<a id="type-08862cd7126bf9-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L174)

<a id="type-08862cd7126bf9-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L176)

<a id="type-08862cd7126bf9-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L177)

<a id="type-08862cd7126bf9-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L217)

<a id="type-08862cd7126bf9-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_mixed_tma_cpasync_warpspecialized.hpp#L218)

<a id="type-cb0d952746bd3b"></a> **`GemmUniversal`**。

<a id="type-cb0d952746bd3b-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L98)

<a id="type-cb0d952746bd3b-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L99)

<a id="type-cb0d952746bd3b-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L104)

<a id="type-cb0d952746bd3b-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L105)

<a id="type-cb0d952746bd3b-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L118)

<a id="type-cb0d952746bd3b-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L119)

<a id="type-cb0d952746bd3b-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L135)

<a id="type-cb0d952746bd3b-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L136)

<a id="type-cb0d952746bd3b-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L173)

<a id="type-cb0d952746bd3b-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L175)

<a id="type-cb0d952746bd3b-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L176)

<a id="type-2d6dbcc5388e3d"></a> **`GemmUniversal`**。

<a id="type-2d6dbcc5388e3d-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L97)

<a id="type-2d6dbcc5388e3d-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L98)

<a id="type-2d6dbcc5388e3d-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L104)

<a id="type-2d6dbcc5388e3d-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L105)

<a id="type-2d6dbcc5388e3d-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L118)

<a id="type-2d6dbcc5388e3d-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L119)

<a id="type-2d6dbcc5388e3d-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L135)

<a id="type-2d6dbcc5388e3d-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L137)

<a id="type-2d6dbcc5388e3d-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L139)

<a id="type-2d6dbcc5388e3d-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L140)

<a id="type-2d6dbcc5388e3d-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L177)

<a id="type-2d6dbcc5388e3d-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized_mma_transform.hpp#L180)

<a id="type-91e7fad3e2d185"></a> **`GemmUniversal`**。

<a id="type-91e7fad3e2d185-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-91e7fad3e2d185-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-91e7fad3e2d185-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L107)

<a id="type-91e7fad3e2d185-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L108)

<a id="type-91e7fad3e2d185-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L121)

<a id="type-91e7fad3e2d185-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L122)

<a id="type-91e7fad3e2d185-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L139)

<a id="type-91e7fad3e2d185-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L141)

<a id="type-91e7fad3e2d185-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L143)

<a id="type-91e7fad3e2d185-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L144)

<a id="type-91e7fad3e2d185-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L191)

<a id="type-91e7fad3e2d185-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L193)

<a id="type-91e7fad3e2d185-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L194)

<a id="type-91e7fad3e2d185-4331fe"></a> 生产消费流水结构 `TensorMapReadyPipeline` 在此特化采用 `conditional_t<IsTensorMapUpdateAsync, PipelineAsync<SchedulerPipelineStageCount>, CLCPipeline >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-91e7fad3e2d185-c0348d"></a> 生产消费流水结构 `TensorMapReadyPipelineState` 随 `TensorMapReadyPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-b7b42c774ab542"></a> **`GemmUniversal`**。

<a id="type-b7b42c774ab542-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L98)

<a id="type-b7b42c774ab542-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L99)

<a id="type-b7b42c774ab542-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L109)

<a id="type-b7b42c774ab542-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L110)

<a id="type-b7b42c774ab542-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L116)

<a id="type-b7b42c774ab542-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L119)

<a id="type-b7b42c774ab542-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-b7b42c774ab542-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L166)

<a id="type-f756a81a8a504e"></a> **`GemmUniversal`**。

<a id="type-f756a81a8a504e-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-f756a81a8a504e-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-f756a81a8a504e-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L107)

<a id="type-f756a81a8a504e-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L108)

<a id="type-f756a81a8a504e-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L121)

<a id="type-f756a81a8a504e-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L122)

<a id="type-f756a81a8a504e-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L136)

<a id="type-f756a81a8a504e-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L138)

<a id="type-f756a81a8a504e-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L140)

<a id="type-f756a81a8a504e-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L141)

<a id="type-f756a81a8a504e-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L173)

<a id="type-f756a81a8a504e-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L175)

<a id="type-f756a81a8a504e-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L176)

<a id="type-854d5e1df0f9de"></a> **`GemmUniversal`**。

<a id="type-854d5e1df0f9de-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L95)

<a id="type-854d5e1df0f9de-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L96)

<a id="type-854d5e1df0f9de-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L101)

<a id="type-854d5e1df0f9de-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L102)

<a id="type-854d5e1df0f9de-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L112)

<a id="type-854d5e1df0f9de-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L113)

<a id="type-854d5e1df0f9de-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L129)

<a id="type-854d5e1df0f9de-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L130)

<a id="type-854d5e1df0f9de-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L167)

<a id="type-854d5e1df0f9de-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L169)

<a id="type-854d5e1df0f9de-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L170)

<a id="type-97842a2bef5ed4"></a> **`GemmUniversal`**。

<a id="type-97842a2bef5ed4-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L98)

<a id="type-97842a2bef5ed4-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L99)

<a id="type-97842a2bef5ed4-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L109)

<a id="type-97842a2bef5ed4-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L110)

<a id="type-97842a2bef5ed4-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L116)

<a id="type-97842a2bef5ed4-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L119)

<a id="type-97842a2bef5ed4-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-97842a2bef5ed4-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L167)

<a id="type-339d7bd65a79ff"></a> **`GemmUniversal`**。

<a id="type-339d7bd65a79ff-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L100)

<a id="type-339d7bd65a79ff-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L101)

<a id="type-339d7bd65a79ff-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L107)

<a id="type-339d7bd65a79ff-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L108)

<a id="type-339d7bd65a79ff-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L121)

<a id="type-339d7bd65a79ff-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L122)

<a id="type-339d7bd65a79ff-ba67da"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `conditional_t<IsGroupedGemmKernel, GroupScheduler, TileSchedulerTag_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L139)

<a id="type-339d7bd65a79ff-a1b9c4"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileSchedulerTag, ArchTag, CtaShape_MNK, ClusterShape, SchedulerPipelineStageCount, ProblemShape>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L141)

<a id="type-339d7bd65a79ff-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L143)

<a id="type-339d7bd65a79ff-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L144)

<a id="type-339d7bd65a79ff-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L191)

<a id="type-339d7bd65a79ff-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L193)

<a id="type-339d7bd65a79ff-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L194)

<a id="type-339d7bd65a79ff-4331fe"></a> 生产消费流水结构 `TensorMapReadyPipeline` 在此特化采用 `conditional_t<IsTensorMapUpdateAsync, PipelineAsync<SchedulerPipelineStageCount>, CLCPipeline >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L200)

<a id="type-339d7bd65a79ff-c0348d"></a> 生产消费流水结构 `TensorMapReadyPipelineState` 随 `TensorMapReadyPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/kernel/sm100_gemm_array_tma_warpspecialized.hpp#L204)

<a id="type-be313f634163c6"></a> **`GemmUniversal`**。

<a id="type-be313f634163c6-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L90)

<a id="type-be313f634163c6-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L91)

<a id="type-be313f634163c6-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L100)

<a id="type-be313f634163c6-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L101)

<a id="type-be313f634163c6-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L117)

<a id="type-be313f634163c6-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L118)

<a id="type-be313f634163c6-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L151)

<a id="type-be313f634163c6-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L152)

<a id="type-56106e8f1e56b5"></a> **`GemmUniversal`**。

<a id="type-56106e8f1e56b5-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L98)

<a id="type-56106e8f1e56b5-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L99)

<a id="type-56106e8f1e56b5-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L104)

<a id="type-56106e8f1e56b5-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L105)

<a id="type-56106e8f1e56b5-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L118)

<a id="type-56106e8f1e56b5-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L119)

<a id="type-56106e8f1e56b5-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L135)

<a id="type-56106e8f1e56b5-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L136)

<a id="type-56106e8f1e56b5-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L173)

<a id="type-56106e8f1e56b5-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L175)

<a id="type-56106e8f1e56b5-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm100_sparse_gemm_tma_warpspecialized.hpp#L176)

<a id="type-2bcb627c6fea4f"></a> **`GemmUniversal`**。

<a id="type-2bcb627c6fea4f-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L95)

<a id="type-2bcb627c6fea4f-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L96)

<a id="type-2bcb627c6fea4f-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L106)

<a id="type-2bcb627c6fea4f-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L107)

<a id="type-2bcb627c6fea4f-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L113)

<a id="type-2bcb627c6fea4f-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L116)

<a id="type-2bcb627c6fea4f-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L117)

<a id="type-2bcb627c6fea4f-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_mixed_input_transform.hpp#L163)

<a id="type-a60484a830c828"></a> **`GemmUniversal`**。

<a id="type-a60484a830c828-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L98)

<a id="type-a60484a830c828-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L99)

<a id="type-a60484a830c828-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L109)

<a id="type-a60484a830c828-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L110)

<a id="type-a60484a830c828-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L116)

<a id="type-a60484a830c828-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L119)

<a id="type-a60484a830c828-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L120)

<a id="type-a60484a830c828-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized_input_transform.hpp#L166)

<a id="type-63f49b1426b5cf"></a> **`GemmUniversal`**。

<a id="type-63f49b1426b5cf-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L90)

<a id="type-63f49b1426b5cf-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L91)

<a id="type-63f49b1426b5cf-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L100)

<a id="type-63f49b1426b5cf-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L101)

<a id="type-63f49b1426b5cf-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L117)

<a id="type-63f49b1426b5cf-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L118)

<a id="type-63f49b1426b5cf-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L151)

<a id="type-63f49b1426b5cf-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm100_gemm_cpasync_warpspecialized.hpp#L152)

<a id="type-28935f75fdd460"></a> **`GemmUniversal`**。

<a id="type-28935f75fdd460-ae732b"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `typename detail::LayoutSFAType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L95)

<a id="type-28935f75fdd460-c288fc"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `typename detail::LayoutSFBType<CollectiveMainloop>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L96)

<a id="type-28935f75fdd460-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L101)

<a id="type-28935f75fdd460-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L102)

<a id="type-28935f75fdd460-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L112)

<a id="type-28935f75fdd460-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L113)

<a id="type-28935f75fdd460-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L129)

<a id="type-28935f75fdd460-be682f"></a> 任务分发或静态调度 `TileSchedulerParams` 随 `TileScheduler` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L130)

<a id="type-28935f75fdd460-8507dc"></a> 同步对象 `LoadOrderBarrier` 在此特化采用 `OrderedSequenceBarrier<1,2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L167)

<a id="type-28935f75fdd460-db9447"></a> 生产消费流水结构 `AccumulatorPipeline` 在此特化采用 `PipelineUmmaAsync<AccumulatorPipelineStageCount, AtomThrShapeMNK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L169)

<a id="type-28935f75fdd460-241b73"></a> 生产消费流水结构 `AccumulatorPipelineState` 随 `AccumulatorPipeline` 的关联类型 `PipelineState` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm100_gemm_tma_warpspecialized.hpp#L170)

<a id="type-719da0437cbb83"></a> **`MMA_Traits`**。

<a id="type-719da0437cbb83-1f34d5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS_SPARSE<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L2826)

<a id="type-719da0437cbb83-735903"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF8F6F4_SS_SPARSE<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3401)

<a id="type-719da0437cbb83-c3c8d5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4NVF4_SS_SPARSE<a_type, b_type, c_type, sf_type, M, (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3594)

<a id="type-719da0437cbb83-7ed902"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4NVF4_SS_SPARSE<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3788)

<a id="type-38ca51bbcbb957"></a> **`MMA_Traits<SM100_MMA_MXF4_2x1SM_SS<a_type, b_type, c_type, sf_type, M, N, VS, a_major, b_major, a_neg, b_neg>>`**。

<a id="type-38ca51bbcbb957-c6ced5"></a> 矩阵原子类型 `MMA_ScaleFactor` 在此特化采用 `SM100_MMA_MXF4_SS<a_type, b_type, c_type, sf_type, (M/2 > 64 ? M/2 : M), (round_up(N, 128)), VS, a_major, b_major, a_neg, b_neg>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_traits_sm100.hpp#L3690)

[返回SM100 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-edcf98a1e)
