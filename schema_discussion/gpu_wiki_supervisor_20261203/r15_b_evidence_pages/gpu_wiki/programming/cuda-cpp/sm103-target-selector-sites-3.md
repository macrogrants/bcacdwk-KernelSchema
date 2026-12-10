# 架构 sm103 · 编译与分发条件（3）

对照同一修订的条件宏、实例或构建项判断候选能否进入编译，这些证据不替代独立目标卡运行。

<a id="target-9552625f5f4e0"></a> 条件 `(defined(__CUDA_ARCH_FEAT_SM103_ALL) &#124;&#124; CUDA_ARCH_FAMILY(1030))) &#124;&#124;` 的编译分支启用 CUTLASS_GDC_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/arch/grid_dependency_control.h#L68)

<a id="target-0f2cc1907ed38"></a> 条件 `(defined(__CUDA_ARCH_FEAT_SM103_ALL) &#124;&#124; CUDA_ARCH_FAMILY(1030))) &#124;&#124;` 的编译分支启用 CUTLASS_GDC_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/arch/grid_dependency_control.h#L66)

<a id="target-700783980179f"></a> 条件 `(defined(__CUDA_ARCH_FEAT_SM103_ALL) &#124;&#124; CUDA_ARCH_FAMILY(1030))) &#124;&#124;` 的编译分支启用 CUTLASS_GDC_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/arch/grid_dependency_control.h#L66)

<a id="target-e8ddaf7c96f61"></a> 此处分支对 `Sm103` 使用 `else if constexpr (cute::is_same_v<ArchTag, arch::Sm103>)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/collective/builders/sm100_common.inl#L194)

<a id="target-9feb88dfdbf65"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float8.h#L62)

<a id="target-cca323c8e502f"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float8.h#L68)

<a id="target-6c45368583399"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L70)

<a id="target-4c0d8626818b1"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L79)

<a id="target-938d748b671a9"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/float8.h#L62)

<a id="target-69bfec51339fa"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/float8.h#L68)

<a id="target-c7934ef3878a8"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float8.h#L62)

<a id="target-abd824fe16047"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_UE8M0_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float8.h#L68)

<a id="target-592026a44b147"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_FP4FP6_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float_subbyte.h#L48)

<a id="target-71d5064d6dfa7"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_FP4FP6_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float_subbyte.h#L54)

<a id="target-807beb8f83b59"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_FP4FP6_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float_subbyte.h#L48)

<a id="target-d8544e4c4b935"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_FP4FP6_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/float_subbyte.h#L54)

<a id="target-2ac94ba6ac9fd"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110A_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_FP4FP6_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float_subbyte.h#L48)

<a id="target-d137a3ff3f1a8"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103F_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM110F_ENABLED) &#124;&#124;` 的编译分支启用 CUDA_PTX_FP4FP6_CVT_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/float_subbyte.h#L54)

<a id="target-ee8d0e0456bdb"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 的编译分支启用 CUTLASS_ARCH_CREDUX_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L60)

<a id="target-759f9aef0f464"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 的编译分支启用 CUTLASS_ARCH_CREDUX_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/functional.h#L58)

<a id="target-9a1aff0e21322"></a> 条件 `defined(CUTLASS_ARCH_MMA_SM103A_ENABLED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103F_ENABLED)` 的编译分支启用 CUTLASS_ARCH_CREDUX_ENABLED。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/functional.h#L58)

<a id="target-18edbb3781a14"></a> 此处分支对 `Sm103` 使用 `else if constexpr (cute::is_same_v<ArchTag, arch::Sm103>)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/include/cutlass/gemm/collective/builders/sm100_common.inl#L1008)

<a id="target-4d589357124c4"></a> 此处分支对 `Sm103` 使用 `else if constexpr (cute::is_same_v<ArchTag, arch::Sm103>)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_common.inl#L1003)

<a id="target-cca20b73b8d1c"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L113)

<a id="target-eb89ff7f042d6"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L145)

<a id="target-013d66c9a48df"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L172)

<a id="target-69282a18d615d"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L177)

<a id="target-ae92a228eccf4"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L183)

<a id="target-b355dc6c3b5e2"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L187)

<a id="target-9f7ef54d51f0c"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L465)

<a id="target-e95972cdbeb2d"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L466)

<a id="target-d57ab25aac9f7"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L113)

<a id="target-9bd3c49754cbe"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L145)

<a id="target-da7f4d137afad"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L172)

<a id="target-345ea390e6785"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L177)

<a id="target-26a50c707f550"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L183)

<a id="target-0064fb7b431cb"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L187)

<a id="target-01725320ec6cc"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L465)

<a id="target-9b5604dbf26f8"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L466)

<a id="target-4be010da05995"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L113)

<a id="target-db56c92bdfad2"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L145)

<a id="target-08309c3861cf3"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L172)

<a id="target-560fabfcdc2f5"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L177)

<a id="target-02bc511437325"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L183)

<a id="target-c9063c4af11f1"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L187)

<a id="target-f7b4f8421ff73"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L462)

<a id="target-97c410022c5bf"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L463)

<a id="target-7647e95dc4078"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L113)

<a id="target-f05e3e02d4fa0"></a> 此处分支对 `SM103` 使用 `return make_tiled_mma(cute::SM103::SM103_MXF4_ULTRA_2x1SM_SS_VS<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L145)

<a id="target-2210a794727fc"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L172)

<a id="target-bd65455cf4c1a"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L177)

<a id="target-907d651702cec"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_2sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L183)

<a id="target-8503689f3a8d8"></a> 此处分支对 `sm103` 使用 `return sm103_make_blockscaled_1sm_tiled_mma<ElementAMma, ElementBMma, ElementAccumulator, ElementSF,` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L187)

<a id="target-91529f80f90f9"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L465)

<a id="target-67722efb15157"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm103_blockscaled_umma_builder.inl#L466)

<a id="target-0b58334c7a95a"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L70)

<a id="target-8040919c1edbc"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType == cutlass::sm103::detail::KernelPrefetchType::TmaPrefetch)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L969)

<a id="target-fd6e357eea299"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1028)

<a id="target-5df06061a674b"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1058)

<a id="target-7ee2b09177b72"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1127)

<a id="target-fdf3a06cfa9e0"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1161)

<a id="target-316dd2cfbfcd5"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L71)

<a id="target-393618e9ab1fe"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType == cutlass::sm103::detail::KernelPrefetchType::TmaPrefetch)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L972)

<a id="target-83c6113754395"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1031)

<a id="target-78a936d25002a"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1061)

<a id="target-084aea1ab617e"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1130)

<a id="target-3dab19e48b0fd"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1164)

<a id="target-881292bd1d19a"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L70)

<a id="target-2b7413fdda84f"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType == cutlass::sm103::detail::KernelPrefetchType::TmaPrefetch)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L969)

<a id="target-71574134cb413"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1028)

<a id="target-cbc6c650726e8"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1058)

<a id="target-8550926592cd8"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1127)

<a id="target-28d4dd04d72d6"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_array_warpspecialized.hpp#L1161)

<a id="target-e7b8227178b42"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L70)

<a id="target-e6373b37dfb03"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType == cutlass::sm103::detail::KernelPrefetchType::TmaPrefetch)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L843)

<a id="target-3dca29f257f34"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L894)

<a id="target-15a7fbde5daf8"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L921)

<a id="target-5773e7e2b484a"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L981)

<a id="target-2ace4f18a26c0"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1019)

<a id="target-9aacbbfc2c847"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L71)

<a id="target-4c8d92799890c"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType == cutlass::sm103::detail::KernelPrefetchType::TmaPrefetch)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L846)

<a id="target-b7bcdeee1d66c"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L897)

<a id="target-475ace2804d74"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L924)

<a id="target-edf9a12884ba3"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L984)

<a id="target-a6d6cbdaaa826"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L1022)

<a id="target-893b145bd990b"></a> 该版在 `sm103` 的选择器/实例表中出现 `KernelPrefetchType`。这给出可选模板或调度项，最终 tactic 要从调用者和当前 kernel 核实。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L70)

<a id="target-a04e44d42d066"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType == cutlass::sm103::detail::KernelPrefetchType::TmaPrefetch)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L843)

<a id="target-87642f7cf14e4"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L894)

<a id="target-522a2bb6fa696"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L921)

<a id="target-f72f85e7b0099"></a> 此处分支对 `sm103` 使用 `if constexpr (PrefetchType != cutlass::sm103::detail::KernelPrefetchType::Disable)` 的判断；它仅在调用到该函数或选中相应模板时起作用。 [具体源行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm103_blockscaled_mma_warpspecialized.hpp#L981)

[返回架构 sm103 专题](target-selection.md#target-evidence) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-target-evidence-guide.md#category-ea65f3a73)
