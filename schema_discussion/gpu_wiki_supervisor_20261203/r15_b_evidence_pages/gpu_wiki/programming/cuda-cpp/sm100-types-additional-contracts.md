# SM100 · 被选中的实际类型

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-f5a1c98cf9d52a2"></a> `CollectiveBuilder`。类型 `ThreadOp` 由 `IsDefaultFusionOp<FusionOp>::value` 选择。条件为真用 `thread::LinearCombination< ElementD, AlignmentD, ElementAccumulator, ElementCompute, ScaleType, FloatRoundStyle::round_to_nearest, ElementC>`，为假用 `thread::LinearCombinationBiasElementwise< ElementC, ElementAccumulator, ElementCompute, ElementD, ElementD, AlignmentD, FusionOp::ActivationFn, cutlass::plus<ElementCompute>, false, FusionOp::ElementBias>`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1731)

<a id="contract-a9fdf858e09e467"></a> `CollectiveBuilder`。类型 `ThreadOp` 由 `IsDefaultFusionOp<FusionOp>::value` 选择。条件为真用 `thread::LinearCombination< ElementD, AlignmentD, ElementAccumulator, ElementCompute, ScaleType, FloatRoundStyle::round_to_nearest, ElementC>`，为假用 `thread::LinearCombinationBiasElementwise< ElementC, ElementAccumulator, ElementCompute, ElementD, ElementD, AlignmentD, FusionOp::ActivationFn, cutlass::plus<ElementCompute>, false, FusionOp::ElementBias>`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1730)

<a id="contract-7f434a34d5c06b3"></a> `CollectiveBuilder`。类型 `ThreadOp` 由 `IsDefaultFusionOp<FusionOp>::value` 选择。条件为真用 `thread::LinearCombination< ElementD, AlignmentD, ElementAccumulator, ElementCompute, ScaleType, FloatRoundStyle::round_to_nearest, ElementC>`，为假用 `thread::LinearCombinationBiasElementwise< ElementC, ElementAccumulator, ElementCompute, ElementD, ElementD, AlignmentD, FusionOp::ActivationFn, cutlass::plus<ElementCompute>, false, FusionOp::ElementBias>`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1731)

<a id="contract-24a4da216143099"></a> `CollectiveBuilder`。类型 `ThreadOp` 由 `IsDefaultFusionOp<FusionOp>::value` 选择。条件为真用 `thread::LinearCombination< ElementD, AlignmentD, ElementAccumulator, ElementCompute, ScaleType, FloatRoundStyle::round_to_nearest, ElementC>`，为假用 `thread::LinearCombinationBiasElementwise< ElementC, ElementAccumulator, ElementCompute, ElementD, ElementD, AlignmentD, FusionOp::ActivationFn, cutlass::plus<ElementCompute>, false, FusionOp::ElementBias>`。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1785)

<a id="contract-12c9af14b67229c"></a> `CollectiveBuilder`。类型 `ThreadOp` 由 `IsDefaultFusionOp<FusionOp>::value` 选择。条件为真用 `thread::LinearCombination< ElementD, AlignmentD, ElementAccumulator, ElementCompute, ScaleType, FloatRoundStyle::round_to_nearest, ElementC>`，为假用 `thread::LinearCombinationBiasElementwise< ElementC, ElementAccumulator, ElementCompute, ElementD, ElementD, AlignmentD, FusionOp::ActivationFn, cutlass::plus<ElementCompute>, false, FusionOp::ElementBias>`。 [源中定义](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1764)

<a id="contract-9c32c5bf98d1055"></a> `FwdRunner`。类型 `ProblemShapeVarlen` 由 `kIsMla` 选择。条件为真用 `cute::tuple<VariableLength, VariableLength, cute::tuple<int, int>, cute::tuple<cute::tuple<int, int>, int>>`，为假用 `cute::tuple<VariableLength, VariableLength, int, cute::tuple<cute::tuple<int, int>, int>>`。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L63)

<a id="contract-8aacdce9a4a6a83"></a> `FwdRunner`。类型 `TileScheduler` 由 `kIsPersistent` 选择。条件为真用 `std::conditional_t<std::is_same_v<ActiveMask, CausalMask<false>> &#124;&#124; std::is_same_v<ActiveMask, CausalMask<true>>, cutlass::fmha::kernel::CausalPersistentTileScheduler, cutlass::fmha::kernel::PersistentTileScheduler>`，为假用 `std::conditional_t<kIsMaskTileSchedulerValid, cutlass::fmha::kernel::CausalIndividualTileScheduler, cutlass::fmha::kernel::IndividualTileScheduler>`。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/fmha_cutlass_fwd_sm100.cuh#L82)

<a id="contract-56e750e981843b4"></a> `Gather`。模板 `Sync` 选择 `NamedBarrierSync`；实例参数依此版声明顺序为 `kNumThreads`, `kNamedBarrierExchange`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1950)

<a id="contract-47145b941222a94"></a> `Gather`。模板 `Sync` 选择 `NamedBarrierSync`；实例参数依此版声明顺序为 `kNumThreads`, `kNamedBarrierExchange`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2014)

<a id="contract-12f5533b200bea0"></a> `Gather`。模板 `Sync` 选择 `NamedBarrierSync`；实例参数依此版声明顺序为 `kNumThreads`, `kNamedBarrierExchange`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1949)

<a id="contract-77172899c3bbd2e"></a> `Gather`。模板 `Sync` 选择 `NamedBarrierSync`；实例参数依此版声明顺序为 `kNumThreads`, `kNamedBarrierExchange`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2013)

<a id="contract-059e58f24b64934"></a> `Gather`。模板 `Sync` 选择 `NamedBarrierSync`；实例参数依此版声明顺序为 `kNumThreads`, `kNamedBarrierExchange`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1949)

<a id="contract-33fa382ed284da3"></a> `Gather`。模板 `Sync` 选择 `NamedBarrierSync`；实例参数依此版声明顺序为 `kNumThreads`, `kNamedBarrierExchange`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2013)

<a id="contract-e7741235589c343"></a> `Gather`。模板 `Sync` 选择 `NamedBarrierSync`；实例参数依此版声明顺序为 `kNumThreads`, `kNamedBarrierExchange`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L1946)

<a id="contract-0986b6bbce6eb12"></a> `Gather`。模板 `Sync` 选择 `NamedBarrierSync`；实例参数依此版声明顺序为 `kNumThreads`, `kNamedBarrierExchange`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L2010)

<a id="contract-acb2db062313287"></a> `RingPipeline`。类型 `weights_reg_dtype_t` 由 `kIsReduceBF16` 选择。条件为真用 `nv_bfloat162`，为假用 `float`。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_mqa_logits.cuh#L361)

<a id="contract-0e49cafa2e94ca7"></a> `SharedMemoryPlan`。关联类型 `TiledMMA_O` 取 `make_tiled_mma` 构成的结果。此特化绑定 `SM100_MMA_F16BF16_2x1SM_SS_NOELECT`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd/head128/config.h#L128)

<a id="contract-904691080de1fdd"></a> `SharedMemoryPlan`。关联类型 `TiledMMA_O` 取 `make_tiled_mma` 构成的结果。此特化绑定 `SM100_MMA_F16BF16_2x1SM_SS_NOELECT`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/sparse/fwd_for_small_topk/head128/config.h#L120)

<a id="contract-bff08868b1142d2"></a> `Sm100BlockScaledConfig`。关联类型 `sSFA_stride` 取 `make_stride` 构成的结果。此特化绑定 `MMA_NSF`, `MMA_M`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L138)

<a id="contract-afc61c5be63fa6b"></a> `Sm100BlockScaledConfig`。关联类型 `sSFB_stride` 取 `make_stride` 构成的结果。此特化绑定 `MMA_NSF`, `MMA_N_SFB`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/sm100_blockscaled_layout.hpp#L176)

<a id="contract-6860967eedb4c7c"></a> `Sm1xxBlockScaledConfig`。关联类型 `sSFA_stride` 取 `make_stride` 构成的结果。此特化绑定 `MMA_NSF`, `MMA_M`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L136)

<a id="contract-99f11e9db4b964b"></a> `Sm1xxBlockScaledConfig`。关联类型 `sSFA_stride` 取 `make_stride` 构成的结果。此特化绑定 `MMA_NSF`, `MMA_M`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L146)

<a id="contract-7a15bde3332c2ba"></a> `Sm1xxBlockScaledConfig`。关联类型 `sSFA_stride` 取 `make_stride` 构成的结果。此特化绑定 `MMA_NSF`, `MMA_M`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L136)

<a id="contract-d03c8302f395432"></a> `Sm1xxBlockScaledConfig`。关联类型 `sSFB_stride` 取 `make_stride` 构成的结果。此特化绑定 `MMA_NSF`, `MMA_N_SFB`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/sm100_blockscaled_layout.hpp#L174)

<a id="contract-eaf416123a85286"></a> `Sm1xxBlockScaledConfig`。关联类型 `sSFB_stride` 取 `make_stride` 构成的结果。此特化绑定 `MMA_NSF`, `MMA_N_SFB`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/sm100_blockscaled_layout.hpp#L184)

<a id="contract-717027e4e67ee58"></a> `Sm1xxBlockScaledConfig`。关联类型 `sSFB_stride` 取 `make_stride` 构成的结果。此特化绑定 `MMA_NSF`, `MMA_N_SFB`，由 atom 和 tiler 共同决定线程的矩阵/复制分片。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/sm100_blockscaled_layout.hpp#L174)

<a id="contract-eb9adec9d782946"></a> `cutlass_dtype`。模板 `cutlass_dtype_t` 选择 `cutlass_dtype`；实例参数依此版声明顺序为 `T`。这些类型或几何只限于本具名实例。 [源中定义](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/common/utils.hpp#L33)

<a id="contract-fca6f4b3bd8c794"></a> `deep_gemm`。矩阵/存储 atom 选 `SM100_MMA_TF32_TS`，其参与范围、元素、几何或主序的参数依此版顺序绑定 `cutlass::tfloat32_t`, `cutlass::tfloat32_t`, `float`, `BLOCK_M`, `BLOCK_N`, `kMajorA`, `kMajorB`。其是否执行仍取决于上层 dispatch。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_tf32_hc_prenorm_gemm.cuh#L169)

<a id="contract-9e05cdbe4480d2a"></a> `deep_gemm`。类型 `mma_t` 由 `kNumMulticast == 1` 选择。条件为真用 `ptx::SM100_MMA_F16BF16_SS`，为假用 `ptx::SM100_MMA_F16BF16_2x1SM_SS`。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_bf16_gemm.cuh#L320)

<a id="contract-30b5341bcd26c4a"></a> `deep_gemm`。类型 `mma_t` 由 `kNumMulticast == 1` 选择。条件为真用 `ptx::SM100_MMA_MXF8F6F4_SS`，为假用 `ptx::SM100_MMA_MXF8F6F4_2x1SM_SS`。 [源中定义](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/deep_gemm/include/deep_gemm/impls/sm100_fp8_fp4_gemm_1d1d.cuh#L372)

<a id="contract-433840fca251d72"></a> `gemm`。类型 `ScaleConfig` 由 `ScaleMajorK` 选择。条件为真用 `cutlass::detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, UMMA::Major::K, UMMA::Major::K>`，为假用 `cutlass::detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, UMMA::Major::MN, UMMA::Major::MN>`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm100.cuh#L71)

<a id="contract-2635e683fd9cbfc"></a> `gemm`。类型 `ScaleConfig` 由 `ScaleMajorK` 选择。条件为真用 `cutlass::detail::Sm100BlockwiseScaleConfig<ScaleGranularityN, ScaleGranularityM, ScaleGranularityK, UMMA::Major::K, UMMA::Major::K>`，为假用 `cutlass::detail::Sm100BlockwiseScaleConfig<ScaleGranularityN, ScaleGranularityM, ScaleGranularityK, UMMA::Major::MN, UMMA::Major::MN>`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/gemm_groupwise_sm100.cuh#L180)

<a id="contract-3838eb9d527c3a2"></a> `group_gemm`。类型 `ScaleConfig` 由 `ScaleMajorK` 选择。条件为真用 `cutlass::detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, UMMA::Major::K, UMMA::Major::K>`，为假用 `cutlass::detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, UMMA::Major::MN, UMMA::Major::MN>`。 [源中定义](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L110)

[返回SM100 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
