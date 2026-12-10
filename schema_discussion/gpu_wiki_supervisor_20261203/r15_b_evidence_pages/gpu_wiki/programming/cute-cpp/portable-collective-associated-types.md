# PORTABLE collective · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-95595113cba07b"></a> **`::check_input_datatypes`**。

<a id="type-95595113cba07b-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L492)

<a id="type-95595113cba07b-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L493)

<a id="type-a1d9d663c0a661"></a> **`::check_input_datatypes`**。

<a id="type-a1d9d663c0a661-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L492)

<a id="type-a1d9d663c0a661-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L493)

<a id="type-b173ca992d9a93"></a> **`::check_input_datatypes`**。

<a id="type-b173ca992d9a93-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L492)

<a id="type-b173ca992d9a93-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L493)

<a id="type-53d35bc5e262e4"></a> **`::check_input_datatypes`**。

<a id="type-53d35bc5e262e4-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L492)

<a id="type-53d35bc5e262e4-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L493)

<a id="type-f46f1f3136d3a2"></a> **`::select_instr`**。

<a id="type-f46f1f3136d3a2-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L731)

<a id="type-f46f1f3136d3a2-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L732)

<a id="type-649add6c267aeb"></a> **`::select_instr`**。

<a id="type-649add6c267aeb-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L731)

<a id="type-649add6c267aeb-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L732)

<a id="type-ef263b44cd9780"></a> **`::select_instr`**。

<a id="type-ef263b44cd9780-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L731)

<a id="type-ef263b44cd9780-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L732)

<a id="type-2f98d1e10997fa"></a> **`::select_instr`**。

<a id="type-2f98d1e10997fa-6c0cbd"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairA>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L732)

<a id="type-2f98d1e10997fa-4293e5"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `typename detail::blockscaled::blockscaled_type<BuilderScheduleTag, ElementPairB>::sf_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L733)

<a id="type-ef6622f25c869c"></a> **`GmmaFP8Accumulation::scale_core`**。

<a id="type-ef6622f25c869c-04e2fa"></a> 缩放表示 `TensorScale` 在此特化采用 `Tensor<EngineScale, LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L91)

<a id="type-ef6622f25c869c-51e67a"></a> 缩放表示 `TensorScaleA` 在此特化采用 `Tensor<EngineScaleA, LayoutScaleA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L111)

<a id="type-ef6622f25c869c-7afac0"></a> 缩放表示 `TensorScaleB` 在此特化采用 `Tensor<EngineScaleB, LayoutScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/fp8_accumulation.hpp#L112)

<a id="type-7e4cc92589b28e"></a> **`GmmaFP8Accumulation::scale_core`**。

<a id="type-7e4cc92589b28e-04e2fa"></a> 缩放表示 `TensorScale` 在此特化采用 `Tensor<EngineScale, LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L95)

<a id="type-7e4cc92589b28e-51e67a"></a> 缩放表示 `TensorScaleA` 在此特化采用 `Tensor<EngineScaleA, LayoutScaleA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L116)

<a id="type-7e4cc92589b28e-7afac0"></a> 缩放表示 `TensorScaleB` 在此特化采用 `Tensor<EngineScaleB, LayoutScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/fp8_accumulation.hpp#L117)

<a id="type-8ff2a88f487204"></a> **`GmmaFP8Accumulation::scale_core`**。

<a id="type-8ff2a88f487204-04e2fa"></a> 缩放表示 `TensorScale` 在此特化采用 `Tensor<EngineScale, LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L95)

<a id="type-8ff2a88f487204-51e67a"></a> 缩放表示 `TensorScaleA` 在此特化采用 `Tensor<EngineScaleA, LayoutScaleA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L116)

<a id="type-8ff2a88f487204-7afac0"></a> 缩放表示 `TensorScaleB` 在此特化采用 `Tensor<EngineScaleB, LayoutScaleB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/fp8_accumulation.hpp#L117)

<a id="type-5c9e94ff479eb3"></a> **`MixedInputUtils::copy_scale_zeros_for_transform`**。条件 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。

<a id="type-5c9e94ff479eb3-61224a"></a> 缩放表示 `ScaleType` 在此特化采用 `decltype(scales)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L707)

<a id="type-0fcf4d57b6680b"></a> **`MixedInputUtils::copy_scale_zeros_for_transform`**。条件 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。

<a id="type-0fcf4d57b6680b-61224a"></a> 缩放表示 `ScaleType` 在此特化采用 `decltype(scales)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L707)

<a id="type-38ba53252edacc"></a> **`MixedInputUtils::copy_scale_zeros_for_transform`**。条件 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。

<a id="type-38ba53252edacc-61224a"></a> 缩放表示 `ScaleType` 在此特化采用 `decltype(scales)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L707)

<a id="type-36ae138fd6d729"></a> **`MixedInputUtils::copy_scale_zeros_for_transform`**。条件 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)`。

<a id="type-36ae138fd6d729-61224a"></a> 缩放表示 `ScaleType` 在此特化采用 `decltype(scales)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L707)

<a id="type-80182d93b86e32"></a> **`MixedInputUtils::dequantize_A_kblock_for_transform`**。条件 `条件分支 (ModeHasScales)，条件分支 (is_same_v<DstType, ElementScale>)`。

<a id="type-80182d93b86e32-122524"></a> 缩放表示 `ScaleArray` 在此特化采用 `Array<ElementScale, pack>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1017)

<a id="type-a99439ec5da834"></a> **`MixedInputUtils::dequantize_A_kblock_for_transform`**。条件 `条件分支 (ModeHasScales)，条件分支 (is_same_v<DstType, ElementScale>)`。

<a id="type-a99439ec5da834-122524"></a> 缩放表示 `ScaleArray` 在此特化采用 `Array<ElementScale, pack>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1017)

<a id="type-36d18c5c1d4152"></a> **`MixedInputUtils::dequantize_A_kblock_for_transform`**。条件 `条件分支 (ModeHasScales)，条件分支 (is_same_v<DstType, ElementScale>)`。

<a id="type-36d18c5c1d4152-122524"></a> 缩放表示 `ScaleArray` 在此特化采用 `Array<ElementScale, pack>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1034)

<a id="type-3fd9e452bbe825"></a> **`MixedInputUtils::dequantize_A_kblock_for_transform`**。条件 `条件分支 (ModeHasScales)，条件分支 (is_same_v<DstType, ElementScale>)`。

<a id="type-3fd9e452bbe825-122524"></a> 缩放表示 `ScaleArray` 在此特化采用 `Array<ElementScale, pack>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1017)

<a id="type-b5dd6894a7dc51"></a> **`MixedInputUtilsSM100::dequantize_A_kblock_for_transform`**。条件 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，条件分支 (is_same_v<DstType, ElementZero>)`。

<a id="type-b5dd6894a7dc51-122524"></a> 缩放表示 `ScaleArray` 在此特化采用 `Array<ElementScale, pack>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L833)

<a id="type-fe2f5e942a6f6d"></a> **`MixedInputUtilsSM100::dequantize_A_kblock_for_transform`**。条件 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，条件分支 (is_same_v<DstType, ElementZero>)，前项的 else 分支`。

<a id="type-fe2f5e942a6f6d-705ebd"></a> 流水级 `StageArray` 在此特化采用 `Array<ElementScale, pack>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L874)

<a id="type-129bdb2ab8c492"></a> **`MixedInputUtilsSM100::dequantize_A_kblock_for_transform`**。条件 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，条件分支 (is_same_v<DstType, ElementScale>)`。

<a id="type-129bdb2ab8c492-122524"></a> 缩放表示 `ScaleArray` 在此特化采用 `Array<ElementScale, pack>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L772)

<a id="type-e9b305e59aa788"></a> **`MixedInputUtilsSM100::dequantize_A_kblock_for_transform`**。条件 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，条件分支 (is_same_v<DstType, ElementScale>)，前项的 else 分支`。

<a id="type-e9b305e59aa788-705ebd"></a> 流水级 `StageArray` 在此特化采用 `Array<ElementScale, pack>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L805)

<a id="type-80aa73156f19a4"></a> **`Sm1xxGemmSparseConfig`**。

<a id="type-80aa73156f19a4-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L59)

<a id="type-80aa73156f19a4-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L60)

<a id="type-80aa73156f19a4-dd376a"></a> 元素或操作数表示 `ElementEMmaRaw` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L64)

<a id="type-80aa73156f19a4-62ad98"></a> `ElementEMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L65)

<a id="type-80aa73156f19a4-d938fd"></a> 元素或操作数表示 `ElemsARawPerElementAMmaRaw` 在此特化采用 `conditional_t<IsF4, _2, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L99)

<a id="type-80aa73156f19a4-08395b"></a> 元素或操作数表示 `ElementASparsity` 在此特化采用 `_2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L102)

<a id="type-80aa73156f19a4-89aa71"></a> 元素或操作数表示 `ElementEBitsPerChunk` 在此特化采用 `_4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L112)

<a id="type-80aa73156f19a4-81699b"></a> 元素或操作数表示 `ElementEBitsPerElementAMma` 在此特化采用 `conditional_t<IsTF32, _4, _2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L113)

<a id="type-80aa73156f19a4-65ec3b"></a> `TensorEAtom_MMA_F4` 的坐标映射在该实例绑定为 `Layout<Shape<_128, _256>, Stride<_256, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L116)

<a id="type-80aa73156f19a4-f2a8c5"></a> `TensorEAtom_MMA_S8orF8F6F4` 的坐标映射在该实例绑定为 `Layout<Shape<_128, _128>, Stride<_128, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L119)

<a id="type-80aa73156f19a4-2db940"></a> `TensorEAtom_MMA_F16` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _8, _2, _8>, Shape <_16, _2, _4>>, Stride<Stride<_128,_16,_2048>, Stride< _1,_1024,_32>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L122)

<a id="type-80aa73156f19a4-335e94"></a> `TensorEAtom_MMA_TF32` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _8,_2, _8>, Shape <_8, _2,_4>>, Stride<Stride<_64,_8,_1024>, Stride<_1,_512,_16>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L125)

<a id="type-80aa73156f19a4-108ef0"></a> `TensorEAtomK` 的编译期表示在该实例绑定为 `Int<size<1>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L134)

<a id="type-80aa73156f19a4-af7bad"></a> `TensorEAtomM` 的编译期表示在该实例绑定为 `Int<size<0>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L135)

<a id="type-80aa73156f19a4-9da9de"></a> 对齐要求 `TensorEAlignmentM` 在此特化采用 `TensorEAtomM`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L138)

<a id="type-80aa73156f19a4-826197"></a> 对齐要求 `TensorEAlignmentK` 在此特化采用 `TensorEAtomK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L139)

<a id="type-80aa73156f19a4-144617"></a> 对齐要求 `TensorAAlignmentK` 在此特化采用 `conditional_t<not IsKMajor, LogicalElemsAPerChunk, conditional_t<IsF4F6, Int<128 * ElementASparsity{}>, Int<128 / sizeof_bits_v<ElementAMma>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L148)

<a id="type-80aa73156f19a4-14d2b9"></a> 对齐要求 `TensorAAlignmentM` 在此特化采用 `conditional_t<not IsKMajor, conditional_t<IsF4F6, Int<128>, Int<128 / sizeof_bits_v<ElementAMmaRaw> * ElemsARawPerElementAMmaRaw{}>>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L156)

<a id="type-f347309fe08b17"></a> **`Sm1xxGemmSparseConfig`**。

<a id="type-f347309fe08b17-c458e2"></a> 元素或操作数表示 `ElementAMmaRaw` 随 `ElementAMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L59)

<a id="type-f347309fe08b17-4f3d1b"></a> `ElementAMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementAMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L60)

<a id="type-f347309fe08b17-dd376a"></a> 元素或操作数表示 `ElementEMmaRaw` 随 `ElementEMma` 的关联类型 `raw_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L64)

<a id="type-f347309fe08b17-62ad98"></a> `ElementEMmaSparsity` 的编译期表示在该实例绑定为 `Int<ElementEMma::sparsity>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L65)

<a id="type-f347309fe08b17-d938fd"></a> 元素或操作数表示 `ElemsARawPerElementAMmaRaw` 在此特化采用 `conditional_t<IsF4, _2, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L99)

<a id="type-f347309fe08b17-08395b"></a> 元素或操作数表示 `ElementASparsity` 在此特化采用 `_2`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L102)

<a id="type-f347309fe08b17-89aa71"></a> 元素或操作数表示 `ElementEBitsPerChunk` 在此特化采用 `_4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L112)

<a id="type-f347309fe08b17-81699b"></a> 元素或操作数表示 `ElementEBitsPerElementAMma` 在此特化采用 `conditional_t<IsTF32, _4, _2>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L113)

<a id="type-f347309fe08b17-65ec3b"></a> `TensorEAtom_MMA_F4` 的坐标映射在该实例绑定为 `Layout<Shape<_128, _256>, Stride<_256, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L116)

<a id="type-f347309fe08b17-f2a8c5"></a> `TensorEAtom_MMA_S8orF8F6F4` 的坐标映射在该实例绑定为 `Layout<Shape<_128, _128>, Stride<_128, _1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L119)

<a id="type-f347309fe08b17-2db940"></a> `TensorEAtom_MMA_F16` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _8, _2, _8>, Shape <_16, _2, _4>>, Stride<Stride<_128,_16,_2048>, Stride< _1,_1024,_32>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L122)

<a id="type-f347309fe08b17-335e94"></a> `TensorEAtom_MMA_TF32` 的坐标映射在该实例绑定为 `Layout<Shape <Shape < _8,_2, _8>, Shape <_8, _2,_4>>, Stride<Stride<_64,_8,_1024>, Stride<_1,_512,_16>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L125)

<a id="type-f347309fe08b17-108ef0"></a> `TensorEAtomK` 的编译期表示在该实例绑定为 `Int<size<1>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L134)

<a id="type-f347309fe08b17-af7bad"></a> `TensorEAtomM` 的编译期表示在该实例绑定为 `Int<size<0>(TensorEAtom{})>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L135)

<a id="type-f347309fe08b17-9da9de"></a> 对齐要求 `TensorEAlignmentM` 在此特化采用 `TensorEAtomM`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L138)

<a id="type-f347309fe08b17-826197"></a> 对齐要求 `TensorEAlignmentK` 在此特化采用 `TensorEAtomK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L139)

<a id="type-f347309fe08b17-144617"></a> 对齐要求 `TensorAAlignmentK` 在此特化采用 `conditional_t<not IsKMajor, LogicalElemsAPerChunk, conditional_t<IsF4F6, Int<128 * ElementASparsity{}>, Int<128 / sizeof_bits_v<ElementAMma>>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L148)

<a id="type-f347309fe08b17-14d2b9"></a> 对齐要求 `TensorAAlignmentM` 在此特化采用 `conditional_t<not IsKMajor, conditional_t<IsF4F6, Int<128>, Int<128 / sizeof_bits_v<ElementAMmaRaw> * ElemsARawPerElementAMmaRaw{}>>, _1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L156)

<a id="type-0c8901963c9679"></a> **`Sm1xxGemmSparseConfig::deduce_layoutA`**。

<a id="type-0c8901963c9679-9815e6"></a> `LayoutMMajor` 的坐标映射在该实例绑定为 `Layout<Shape<int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<ElementASparsity, Stride<_1, int64_t>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L166)

<a id="type-0c8901963c9679-a7258b"></a> `LayoutKMajor` 的坐标映射在该实例绑定为 `Layout<Shape<int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<int64_t, Stride<_1, ElementASparsity>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L173)

<a id="type-67ce37174f9a3b"></a> **`Sm1xxGemmSparseConfig::deduce_layoutA`**。

<a id="type-67ce37174f9a3b-9815e6"></a> `LayoutMMajor` 的坐标映射在该实例绑定为 `Layout<Shape<int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<ElementASparsity, Stride<_1, int64_t>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L166)

<a id="type-67ce37174f9a3b-a7258b"></a> `LayoutKMajor` 的坐标映射在该实例绑定为 `Layout<Shape<int32_t, Shape<ElementASparsity, int32_t>, int32_t>, Stride<int64_t, Stride<_1, ElementASparsity>, int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_sparse_config.inl#L173)

<a id="type-d04655f5d09898"></a> **`StageCountAutoCarveout`**。

<a id="type-d04655f5d09898-25acaa"></a> 流水级 `StageCountAuto` 在此特化采用 `StageCountAutoCarveout<0>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/collective_builder.hpp#L47)

<a id="type-e454b1452f3039"></a> **`StageCountAutoCarveoutEpi`**。

<a id="type-e454b1452f3039-25acaa"></a> 流水级 `StageCountAuto` 在此特化采用 `StageCountAutoCarveout<0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/collective_builder_decl.hpp#L69)

<a id="type-4ffa61d51a09ac"></a> **`StageCountAutoCarveoutEpi`**。

<a id="type-4ffa61d51a09ac-25acaa"></a> 流水级 `StageCountAuto` 在此特化采用 `StageCountAutoCarveout<0>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/collective_builder_decl.hpp#L69)

[返回PORTABLE collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
