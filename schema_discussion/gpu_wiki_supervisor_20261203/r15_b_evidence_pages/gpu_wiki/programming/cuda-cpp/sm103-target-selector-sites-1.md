# 架构 sm103 · 编译与分发条件（1）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-7e1f93dcb29b0"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L57)

<a id="target-ce79dbe77a9c2"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L65)

<a id="target-c1e790df4ce47"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103A_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L73)

<a id="target-8ba6fe31f3c6e"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM90_ENABLED, CUTE_ARCH_DEVICE_MODIFIABLE_TMA_SM90_ENABLED, CUTE_ARCH_STSM_SM90_ENABLED, CUTE_ARCH_TCGEN05_TF32_MMA_ENABLED, CUTE_ARCH_TCGEN05_F16F32_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF8F6F4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4_MMA_ENABLED, CUTE_ARCH_TCGEN05_MXF4NVF4_MMA_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L78)

<a id="target-9eabcdace3714"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L89)

<a id="target-532d06d318803"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM120A_ENABLED) &#124;&#124;` 的编译分支启用 CUTE_ARCH_LDSM_SM100A_ENABLED, CUTE_ARCH_STSM_SM100A_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L129)

<a id="target-5711bb4a3f725"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TCGEN05_TMEM_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L136)

<a id="target-37839f91599e9"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED))` 的编译分支启用 CUTE_ARCH_TMA_SM100_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L141)

<a id="target-a9b3396daeab9"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM100F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L172)

<a id="target-87ce45ea53ca9"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM100F_ENABLED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/arch/config.hpp#L208)

<a id="target-ef0e5836c0501"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/arch/barrier.h#L51)

<a id="target-30f107eb580e7"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED))` 的编译分支启用 CUTLASS_ARCH_TCGEN_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/arch/barrier.h#L56)

<a id="target-a356862867717"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103_ENABLED) && defined(__CUDA_ARCH__) && __CUDA_ARCH__ == 1030)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/arch/config.h#L178)

<a id="target-5a1282a228ef3"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) && defined(__CUDA_ARCH_FEAT_SM103_ALL))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/arch/config.h#L181)

<a id="target-3ceb6fb2af490"></a> 预处理判断 `#if (!defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) && CUDA_ARCH_FAMILY(1030))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/arch/config.h#L190)

<a id="target-0ad7246f64cfe"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124;` 的编译分支启用 CUTLASS_ARCH_CLC_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/arch/config.h#L221)

<a id="target-3de866e198662"></a> 条件 `(defined(__CUDA_ARCH_FEAT_SM103_ALL) &#124;&#124; CUDA_ARCH_FAMILY(1030))) &#124;&#124;` 的编译分支启用 CUTLASS_GDC_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/arch/grid_dependency_control.h#L68)

<a id="target-5fc4243b8752c"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/float8.h#L62)

<a id="target-9f749f3797f3e"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/float8.h#L68)

<a id="target-538bf0693c8b2"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_FP4FP6_CVT_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/float_subbyte.h#L48)

<a id="target-2e511e4912e0c"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_FP4FP6_CVT_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/float_subbyte.h#L54)

<a id="target-f057be4197cd1"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 的编译分支启用 CUTLASS_ARCH_CREDUX_ENABLED。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/functional.h#L60)

<a id="target-aca9981ca6527"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L113)

<a id="target-8b6ca0ac84f9c"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L145)

<a id="target-df1c13d027628"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L172)

<a id="target-d88dfd4f05323"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L177)

<a id="target-d1c41b850a4f3"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L183)

<a id="target-68c22491e4924"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L187)

<a id="target-ed74a26b5c204"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L465)

<a id="target-3adb1ca6226ef"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L466)

<a id="target-c4861ebf8f4d5"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L70)

<a id="target-0c2527a25e27c"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType == cutlass::sm103::detail::KernelPrefetchType::TmaPrefetch)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L969)

<a id="target-8b886e71b86bd"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1028)

<a id="target-97217a219ff77"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1058)

<a id="target-1308caa580946"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1127)

<a id="target-f3f9713deec8a"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1161)

<a id="target-020a307f1b767"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L70)

<a id="target-2aeaaa5a6b2bb"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType == cutlass::sm103::detail::KernelPrefetchType::TmaPrefetch)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L843)

<a id="target-d94ef45743e32"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L894)

<a id="target-4a2b924f5d718"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L921)

<a id="target-c3096bd1b5569"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L981)

<a id="target-3d509917a599c"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1019)

<a id="target-ad455b4228b08"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1388)

<a id="target-f2977da634c05"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1399)

<a id="target-d6d33e842f288"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1410)

<a id="target-84c5b77895934"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/dispatch_policy.hpp#L1421)

<a id="target-67816b35ca706"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_array_tma_warpspecialized.hpp#L73)

<a id="target-6680139799035"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelTmaWarpSpecializedBlockScaledSm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm103_blockscaled_gemm_tma_warpspecialized.hpp#L73)

<a id="target-8182a87e8e97c"></a> 构建把 `-gencode`, `compute_103a`, `sm_103a` 纳入 `compute_103a,sm_103a` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L170)

<a id="target-bc10154308a8c"></a> 构建把 `-gencode`, `compute_103a`, `sm_103a` 纳入 `compute_103a,sm_103a` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L198)

<a id="target-4c419e920b63b"></a> 此处分支对 `sm103` 使用 `if is_sm103` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/tune_ex2_emu.py#L65)

<a id="target-a4e98722d566a"></a> 此处分支对 `sm103` 使用 `return is_sm103` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/tune_ex2_emu.py#L87)

<a id="target-e2493f91e2432"></a> 此处分支对 `sm103` 使用 `keys_to_tune = [k for k in config if k[2] == hdim_padded and k[3] == is_sm103]` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/tune_ex2_emu.py#L142)

<a id="target-c9f88f5bad647"></a> 此处分支对 `sm103` 使用 `if is_sm103` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/tune_ex2_emu.py#L66)

<a id="target-c3189788a3e73"></a> 此处分支对 `sm103` 使用 `return is_sm103` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/tune_ex2_emu.py#L88)

<a id="target-7cea845cfa2b0"></a> 此处分支对 `sm103` 使用 `keys_to_tune = [k for k in config if k[2] == hdim_padded and k[3] == is_sm103]` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/tune_ex2_emu.py#L239)

<a id="target-6a2071f2fe361"></a> 构建把 `-gencode`, `compute_103`, `sm_103` 纳入 `compute_103,sm_103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/build_backend.py#L393)

<a id="target-ec0b5cb7d8451"></a> 条件 `(defined(__CUDA_ARCH_FEAT_SM103_ALL) &#124;&#124; CUDA_ARCH_FAMILY(1030))) &#124;&#124;` 的编译分支启用 CUTLASS_GDC_ENABLED。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/grid_dependency_control.h#L45)

<a id="target-a0e0755b29a71"></a> 预处理判断 `#ifndef COMPILE_BLACKWELL_SM103_TMA_GROUPED_GEMMS` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L126)

<a id="target-426dfe49ee1cb"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized2SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L462)

<a id="target-3d95031996543"></a> 该版在 `Sm103` 的选择器/实例表中出现 `KernelPtrArrayTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/launchers/moe_gemm_tma_ws_launcher.inl#L463)

<a id="target-b8fbf3e845d7d"></a> 预处理判断 `#ifndef COMPILE_BLACKWELL_SM103_TMA_GROUPED_GEMMS` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L141)

<a id="target-166a06b8e78ec"></a> 预处理判断 `#if defined(ENABLE_FP4) && defined(COMPILE_BLACKWELL_SM103_TMA_GROUPED_GEMMS)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch_tma_ws.h#L456)

<a id="target-407135d9bf502"></a> 此处分支对 `Sm103a` 使用 `if (config.mSm != tg::CudaArch::Sm103a) continue;` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L138)

<a id="target-4e9ebc1edc3a3"></a> 此处分支对 `SM103` 使用 `raise RuntimeError(f"Only Blackwell GPUs (SM100/SM103) are supported, got compute capability sm_{major}{minor}.")` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L69)

<a id="target-f0ea484cf46fc"></a> 预处理判断 `#if (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L267)

<a id="target-9b54f0ce357e5"></a> 预处理判断 `#if (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED))` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L803)

<a id="target-45cc7e4a7c13f"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L76)

<a id="target-8c1eafdcef834"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L327)

<a id="target-88ac22a23a827"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L589)

<a id="target-41305f6d3968c"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L76)

<a id="target-d7c22c050d052"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L327)

<a id="target-2ef92aa618e86"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L589)

<a id="target-bff83fa096924"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L76)

<a id="target-7912f839457d4"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L327)

<a id="target-29ef808421676"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L589)

<a id="target-55eece0a48b10"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L76)

<a id="target-e8b732147c70c"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L282)

<a id="target-24e6128c2fc81"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L538)

<a id="target-ea100693624a9"></a> 构建把 `89_sm103_fp4_ultra_gemm.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/89_sm103_fp4_ultra_gemm/CMakeLists.txt#L35)

<a id="target-6cab049d22533"></a> 构建把 `89_sm103_fp4_ultra_gemm.cu` 纳入 `sm103` 的候选。只有完成这一版编译/链接才取得可检验的模块。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/89_sm103_fp4_ultra_gemm/CMakeLists.txt#L35)

<a id="target-720565bf244ce"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L107)

<a id="target-200d70f0e018b"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L498)

<a id="target-9d769e6b7e6a5"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L998)

<a id="target-7e0d126b59dad"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L107)

<a id="target-fa6fc232b3c35"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L498)

<a id="target-e1fd626a490a0"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L998)

<a id="target-d0aa44e638b08"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L107)

<a id="target-f27338bde3ab3"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L498)

<a id="target-46e5f497cf853"></a> 预处理判断 `#if defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED)` 决定源码是否进入该目标路径，具体设备运行另证。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/90_sm103_fp4_ultra_grouped_gemm/90_sm103_fp4_ultra_grouped_gemm.cu#L998)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
