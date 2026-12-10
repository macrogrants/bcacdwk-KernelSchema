# PORTABLE gemm · 构建器与关联类型（26）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-13f3245c934d82"></a> **`TiledCopy`**。

<a id="type-13f3245c934d82-b9d090"></a> 坐标到存储偏移的映射 `AtomLayoutSrc` 随 `Copy_Atom` 的关联类型 `ValLayoutSrc` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L142)

<a id="type-13f3245c934d82-7ca025"></a> 坐标到存储偏移的映射 `AtomLayoutDst` 随 `Copy_Atom` 的关联类型 `ValLayoutDst` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L143)

<a id="type-13f3245c934d82-110466"></a> 坐标到存储偏移的映射 `AtomLayoutRef` 随 `Copy_Atom` 的关联类型 `ValLayoutRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L144)

<a id="type-13f3245c934d82-5479f3"></a> tile 的表示 `Tiler_MN` 在此特化采用 `ShapeTiler_MN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L150)

<a id="type-13f3245c934d82-f4fba6"></a> 坐标到存储偏移的映射 `TiledLayout_TV` 在此特化采用 `LayoutCopy_TV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L151)

<a id="type-13f3245c934d82-6c938e"></a> tile 的表示 `TiledNumThr` 在此特化采用 `decltype(size<0>(TiledLayout_TV{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L152)

<a id="type-13f3245c934d82-000213"></a> tile 的表示 `TiledNumVal` 在此特化采用 `decltype(size<1>(TiledLayout_TV{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/copy_atom.hpp#L153)

<a id="type-c13992b2930483"></a> **`TiledCopy`**。

<a id="type-c13992b2930483-b9d090"></a> 坐标到存储偏移的映射 `AtomLayoutSrc` 随 `Copy_Atom` 的关联类型 `ValLayoutSrc` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L192)

<a id="type-c13992b2930483-7ca025"></a> 坐标到存储偏移的映射 `AtomLayoutDst` 随 `Copy_Atom` 的关联类型 `ValLayoutDst` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L193)

<a id="type-c13992b2930483-110466"></a> 坐标到存储偏移的映射 `AtomLayoutRef` 随 `Copy_Atom` 的关联类型 `ValLayoutRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L194)

<a id="type-c13992b2930483-5479f3"></a> tile 的表示 `Tiler_MN` 在此特化采用 `ShapeTiler_MN`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L200)

<a id="type-c13992b2930483-f4fba6"></a> 坐标到存储偏移的映射 `TiledLayout_TV` 在此特化采用 `LayoutCopy_TV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L201)

<a id="type-c13992b2930483-6c938e"></a> tile 的表示 `TiledNumThr` 在此特化采用 `decltype(size<0>(TiledLayout_TV{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L202)

<a id="type-c13992b2930483-000213"></a> tile 的表示 `TiledNumVal` 在此特化采用 `decltype(size<1>(TiledLayout_TV{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/copy_atom.hpp#L203)

<a id="type-42267c89127f44"></a> **`TiledCopy`**。

<a id="type-42267c89127f44-b9d090"></a> 坐标到存储偏移的映射 `AtomLayoutSrc` 随 `Copy_Atom` 的关联类型 `ValLayoutSrc` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L145)

<a id="type-42267c89127f44-7ca025"></a> 坐标到存储偏移的映射 `AtomLayoutDst` 随 `Copy_Atom` 的关联类型 `ValLayoutDst` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L146)

<a id="type-42267c89127f44-110466"></a> 坐标到存储偏移的映射 `AtomLayoutRef` 随 `Copy_Atom` 的关联类型 `ValLayoutRef` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L147)

<a id="type-42267c89127f44-5479f3"></a> tile 的表示 `Tiler_MN` 在此特化采用 `ShapeTiler_MN`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L153)

<a id="type-42267c89127f44-f4fba6"></a> 坐标到存储偏移的映射 `TiledLayout_TV` 在此特化采用 `LayoutCopy_TV`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L154)

<a id="type-42267c89127f44-6c938e"></a> tile 的表示 `TiledNumThr` 在此特化采用 `decltype(size<0>(TiledLayout_TV{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L155)

<a id="type-42267c89127f44-000213"></a> tile 的表示 `TiledNumVal` 在此特化采用 `decltype(size<1>(TiledLayout_TV{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/copy_atom.hpp#L156)

<a id="type-010ba9182f1de3"></a> **`TiledMMA`**。

<a id="type-010ba9182f1de3-01621f"></a> 坐标到存储偏移的映射 `AtomLayoutC_TV` 随 `MMA_Atom` 的关联类型 `LayoutC_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L210)

<a id="type-010ba9182f1de3-965c17"></a> 坐标到存储偏移的映射 `AtomLayoutA_TV` 随 `MMA_Atom` 的关联类型 `LayoutA_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L211)

<a id="type-010ba9182f1de3-678a93"></a> 坐标到存储偏移的映射 `AtomLayoutB_TV` 随 `MMA_Atom` 的关联类型 `LayoutB_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L212)

<a id="type-010ba9182f1de3-226ee3"></a> 坐标到存储偏移的映射 `ThrLayoutVMNK` 在此特化采用 `decltype(tiled_product(AtomThrID{}, AtomLayoutMNK{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/atom/mma_atom.hpp#L219)

<a id="type-2a9efe766115be"></a> **`TiledMMA`**。

<a id="type-2a9efe766115be-01621f"></a> 坐标到存储偏移的映射 `AtomLayoutC_TV` 随 `MMA_Atom` 的关联类型 `LayoutC_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L216)

<a id="type-2a9efe766115be-965c17"></a> 坐标到存储偏移的映射 `AtomLayoutA_TV` 随 `MMA_Atom` 的关联类型 `LayoutA_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L217)

<a id="type-2a9efe766115be-678a93"></a> 坐标到存储偏移的映射 `AtomLayoutB_TV` 随 `MMA_Atom` 的关联类型 `LayoutB_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L218)

<a id="type-2a9efe766115be-226ee3"></a> 坐标到存储偏移的映射 `ThrLayoutVMNK` 在此特化采用 `decltype(tiled_product(AtomThrID{}, AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/atom/mma_atom.hpp#L225)

<a id="type-5be0de58584338"></a> **`TiledMMA`**。

<a id="type-5be0de58584338-01621f"></a> 坐标到存储偏移的映射 `AtomLayoutC_TV` 随 `MMA_Atom` 的关联类型 `LayoutC_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L215)

<a id="type-5be0de58584338-965c17"></a> 坐标到存储偏移的映射 `AtomLayoutA_TV` 随 `MMA_Atom` 的关联类型 `LayoutA_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L216)

<a id="type-5be0de58584338-678a93"></a> 坐标到存储偏移的映射 `AtomLayoutB_TV` 随 `MMA_Atom` 的关联类型 `LayoutB_TV` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L217)

<a id="type-5be0de58584338-226ee3"></a> 坐标到存储偏移的映射 `ThrLayoutVMNK` 在此特化采用 `decltype(tiled_product(AtomThrID{}, AtomLayoutMNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/atom/mma_atom.hpp#L224)

<a id="type-7b34d319ac68c4"></a> **`TmaWarpSpecializedGroupedGemmInput`**。

<a id="type-7b34d319ac68c4-06be65"></a> 坐标到存储偏移的映射 `TransposeLayoutTag` 在此特化采用 `std::conditional_t<std::is_same_v<Tag, layout::RowMajor>, layout::ColumnMajor, layout::RowMajor>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L68)

<a id="type-7b34d319ac68c4-80016d"></a> 坐标到存储偏移的映射 `LayoutC_T` 在此特化采用 `TransposeLayoutTag<LayoutC>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L85)

<a id="type-7b34d319ac68c4-1be992"></a> 坐标到存储偏移的映射 `LayoutD_T` 在此特化采用 `TransposeLayoutTag<LayoutD>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L86)

<a id="type-7b34d319ac68c4-ce7a2f"></a> 坐标步长 `StrideC_T` 在此特化采用 `std::remove_pointer_t<detail::TagToStrideC_t<LayoutC_T*>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L93)

<a id="type-7b34d319ac68c4-79e0fb"></a> 坐标步长 `StrideD_T` 在此特化采用 `std::remove_pointer_t<detail::TagToStrideC_t<LayoutD_T*>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L94)

<a id="type-7b34d319ac68c4-b0a44f"></a> 缩放表示 `NVFP4BlockScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<NVFP4BlockScaleVectorSize>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L99)

<a id="type-7b34d319ac68c4-f8be65"></a> 缩放表示 `MXFPXBlockScaledConfig` 在此特化采用 `detail::Sm1xxBlockScaledConfig<MXFPXBlockScaleVectorSize>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L100)

<a id="type-7b34d319ac68c4-3e9781"></a> 元素或操作数表示 `MXFPXElementSF` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L182)

<a id="type-7b34d319ac68c4-9abd78"></a> 元素或操作数表示 `NVFP4ElementSF` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L183)

<a id="type-f3cc7534560655"></a> **`TmaWarpSpecializedGroupedGemmInput::FusedFinalizeEpilogue`**。

<a id="type-f3cc7534560655-71a954"></a> 坐标步长 `StrideFinalOutput_T` 在此特化采用 `detail::TagToStrideC_t<LayoutD_T>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L157)

<a id="type-f3cc7534560655-9dc088"></a> 坐标步长 `StrideFinalOutput` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L158)

<a id="type-872fabd12a4224"></a> **`TmaWarpSpecializedGroupedGemmInput::INT4GroupwiseParams`**。

<a id="type-872fabd12a4224-d7df58"></a> 问题形状类型 `ProblemShapeInt` 在此特化采用 `gemm::GroupProblemShape<Shape<int, int, int>>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L200)

<a id="type-872fabd12a4224-3e362a"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `cutlass::layout` 的关联类型 `ColumnMajor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L201)

<a id="type-872fabd12a4224-dcb2ff"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `cutlass::layout` 的关联类型 `ColumnMajor` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L202)

<a id="type-872fabd12a4224-5d556c"></a> `StrideSFA` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L203)

<a id="type-872fabd12a4224-ee3f7a"></a> `StrideSFB` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/include/moe_gemm_kernels.h#L204)

<a id="type-7c2ebb3a8e11fd"></a> **`TransformUniversalAdapter`**。

<a id="type-7c2ebb3a8e11fd-209cd0"></a> 最终 kernel 类型 `TransformKernel` 在此特化采用 `GetUnderlyingKernel_t<TransformKernel_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/device/transform_universal_adapter.hpp#L62)

<a id="type-90ce54113ad8d7"></a> **`TransposePitchLinearThreadMap`**。

<a id="type-90ce54113ad8d7-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L502)

<a id="type-90ce54113ad8d7-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L525)

<a id="type-510d716205c0ee"></a> **`TransposePitchLinearThreadMap`**。

<a id="type-510d716205c0ee-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L502)

<a id="type-510d716205c0ee-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L525)

<a id="type-1678126f153ffa"></a> **`TransposePitchLinearThreadMap`**。

<a id="type-1678126f153ffa-62264f"></a> 单次访问类型 `ThreadAccessShape` 在此特化采用 `layout::PitchLinearShape<kElementsPerAccess, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L502)

<a id="type-1678126f153ffa-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L525)

<a id="type-e90ec3351ee951"></a> **`TransposePitchLinearThreadMap2DThreadTile`**。

<a id="type-e90ec3351ee951-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L891)

<a id="type-1d3f8fc7f399d1"></a> **`TransposePitchLinearThreadMap2DThreadTile`**。

<a id="type-1d3f8fc7f399d1-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L891)

<a id="type-853d914418142d"></a> **`TransposePitchLinearThreadMap2DThreadTile`**。

<a id="type-853d914418142d-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L891)

<a id="type-490aaf0bfec029"></a> **`TransposePitchLinearThreadMapSimt`**。

<a id="type-490aaf0bfec029-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/pitch_linear_thread_map.h#L604)

<a id="type-0e80927a44d91c"></a> **`TransposePitchLinearThreadMapSimt`**。

<a id="type-0e80927a44d91c-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/pitch_linear_thread_map.h#L604)

<a id="type-75b0b5b451f78a"></a> **`TransposePitchLinearThreadMapSimt`**。

<a id="type-75b0b5b451f78a-f01c67"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape<ThreadMap::Iterations::kStrided, ThreadMap::Iterations::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/pitch_linear_thread_map.h#L604)

<a id="type-bdfce33b97574f"></a> **`Trmm`**。

<a id="type-bdfce33b97574f-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L272)

<a id="type-bdfce33b97574f-fc9b56"></a> 元素或操作数表示 `ElementAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementB_, ElementA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L273)

<a id="type-bdfce33b97574f-0e2de2"></a> 坐标到存储偏移的映射 `LayoutAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutB_, LayoutA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L274)

<a id="type-bdfce33b97574f-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L277)

<a id="type-bdfce33b97574f-942c35"></a> 元素或操作数表示 `ElementBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementA_, ElementB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L278)

<a id="type-bdfce33b97574f-2d7ebc"></a> 坐标到存储偏移的映射 `LayoutBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutA_, LayoutB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L279)

<a id="type-bdfce33b97574f-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L282)

<a id="type-bdfce33b97574f-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L283)

<a id="type-350adfcf4c249a"></a> **`Trmm`**。

<a id="type-350adfcf4c249a-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L272)

<a id="type-350adfcf4c249a-fc9b56"></a> 元素或操作数表示 `ElementAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementB_, ElementA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L273)

<a id="type-350adfcf4c249a-0e2de2"></a> 坐标到存储偏移的映射 `LayoutAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutB_, LayoutA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L274)

<a id="type-350adfcf4c249a-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L277)

<a id="type-350adfcf4c249a-942c35"></a> 元素或操作数表示 `ElementBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementA_, ElementB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L278)

<a id="type-350adfcf4c249a-2d7ebc"></a> 坐标到存储偏移的映射 `LayoutBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutA_, LayoutB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L279)

<a id="type-350adfcf4c249a-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L282)

<a id="type-350adfcf4c249a-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/trmm.h#L283)

<a id="type-032a3fe8d28968"></a> **`Trmm`**。

<a id="type-032a3fe8d28968-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L272)

<a id="type-032a3fe8d28968-fc9b56"></a> 元素或操作数表示 `ElementAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementB_, ElementA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L273)

<a id="type-032a3fe8d28968-0e2de2"></a> 坐标到存储偏移的映射 `LayoutAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutB_, LayoutA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L274)

<a id="type-032a3fe8d28968-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L277)

<a id="type-032a3fe8d28968-942c35"></a> 元素或操作数表示 `ElementBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementA_, ElementB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L278)

<a id="type-032a3fe8d28968-2d7ebc"></a> 坐标到存储偏移的映射 `LayoutBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutA_, LayoutB_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L279)

<a id="type-032a3fe8d28968-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L282)

<a id="type-032a3fe8d28968-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/trmm.h#L283)

<a id="type-9ed5ebf2da4938"></a> **`Trmm`**。

<a id="type-9ed5ebf2da4938-cd0a77"></a> 张量引用将元素 `ElementA const` 与实际布局 `LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L272)

<a id="type-9ed5ebf2da4938-fc9b56"></a> 元素或操作数表示 `ElementAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementB_, ElementA_>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L273)

<a id="type-9ed5ebf2da4938-0e2de2"></a> 坐标到存储偏移的映射 `LayoutAKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutB_, LayoutA_>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L274)

<a id="type-9ed5ebf2da4938-a7384d"></a> 张量引用将元素 `ElementB const` 与实际布局 `LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L277)

<a id="type-9ed5ebf2da4938-942c35"></a> 元素或操作数表示 `ElementBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), ElementA_, ElementB_>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L278)

<a id="type-9ed5ebf2da4938-2d7ebc"></a> 坐标到存储偏移的映射 `LayoutBKernel` 在此特化采用 `typename platform::conditional<(SideModeA == SideMode::kRight), LayoutA_, LayoutB_>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L279)

<a id="type-9ed5ebf2da4938-872bf8"></a> 张量引用将元素 `ElementC const` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L282)

<a id="type-9ed5ebf2da4938-e0684a"></a> 张量引用将元素 `ElementC` 与实际布局 `LayoutC` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/trmm.h#L283)

<a id="type-eb36bc20c59836"></a> **`UnpackComplexConvertAndPackForMma`**。

<a id="type-eb36bc20c59836-cd7e98"></a> 元素或操作数表示 `MmaElement` 随 `DestinationFragment` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L117)

<a id="type-eb36bc20c59836-c47496"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L123)

<a id="type-eb36bc20c59836-24c456"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L194)

<a id="type-d0f4c60d528a99"></a> **`UnpackComplexConvertAndPackForMma`**。

<a id="type-d0f4c60d528a99-cd7e98"></a> 元素或操作数表示 `MmaElement` 随 `DestinationFragment` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L117)

<a id="type-d0f4c60d528a99-c47496"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L123)

<a id="type-d0f4c60d528a99-24c456"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L194)

<a id="type-4e6c2346070594"></a> **`UnpackComplexConvertAndPackForMma`**。

<a id="type-4e6c2346070594-cd7e98"></a> 元素或操作数表示 `MmaElement` 随 `DestinationFragment` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L117)

<a id="type-4e6c2346070594-c47496"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L123)

<a id="type-4e6c2346070594-24c456"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L194)

<a id="type-b2b8681f72a6c5"></a> **`UnpackComplexConvertAndPackForMma`**。

<a id="type-b2b8681f72a6c5-cd7e98"></a> 元素或操作数表示 `MmaElement` 随 `DestinationFragment` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L117)

<a id="type-b2b8681f72a6c5-c47496"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L123)

<a id="type-b2b8681f72a6c5-24c456"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op.h#L194)

<a id="type-716d4d85f7bb6a"></a> **`UnpackComplexConvertAndPackForMmaFastF32`**。

<a id="type-716d4d85f7bb6a-cd7e98"></a> 元素或操作数表示 `MmaElement` 随 `DestinationFragment` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L120)

<a id="type-716d4d85f7bb6a-c47496"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L126)

<a id="type-716d4d85f7bb6a-24c456"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L216)

<a id="type-65204c07c0146f"></a> **`UnpackComplexConvertAndPackForMmaFastF32`**。

<a id="type-65204c07c0146f-cd7e98"></a> 元素或操作数表示 `MmaElement` 随 `DestinationFragment` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L120)

<a id="type-65204c07c0146f-c47496"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L126)

<a id="type-65204c07c0146f-24c456"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L216)

<a id="type-19fc8d5af0a41b"></a> **`UnpackComplexConvertAndPackForMmaFastF32`**。

<a id="type-19fc8d5af0a41b-cd7e98"></a> 元素或操作数表示 `MmaElement` 随 `DestinationFragment` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L120)

<a id="type-19fc8d5af0a41b-c47496"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L126)

<a id="type-19fc8d5af0a41b-24c456"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L216)

<a id="type-333a3bbd71b05e"></a> **`UnpackComplexConvertAndPackForMmaFastF32`**。

<a id="type-333a3bbd71b05e-cd7e98"></a> 元素或操作数表示 `MmaElement` 随 `DestinationFragment` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L120)

<a id="type-333a3bbd71b05e-c47496"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L126)

<a id="type-333a3bbd71b05e-24c456"></a> 坐标到存储偏移的映射 `SourceFragmentLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_fast_f32.h#L216)

<a id="type-b831f28c37a897"></a> **`ValueIterator`**。

<a id="type-b831f28c37a897-26711d"></a> 最终 kernel 类型 `KernelArgumentVector` 在此特化采用 `std::vector<std::unique_ptr<KernelArgument>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/include/cutlass/profiler/problem_space.h#L229)

<a id="type-0d18cd0bad763b"></a> **`VectorFragmentIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, ElementsPerAccess>`**。

<a id="type-0d18cd0bad763b-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/warp/vector_fragment_iterator.h#L100)

<a id="type-0d18cd0bad763b-65ca7d"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<InstructionShape::kM / kRowsPerIteration, Shape::kContiguous / kElementsPerIteration>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/warp/vector_fragment_iterator.h#L115)

<a id="type-0d18cd0bad763b-92dfe0"></a> 每线程片段类型 `ThreadblockFragment` 在此特化采用 `Array<Element, Shape::kContiguous >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/warp/vector_fragment_iterator.h#L129)

<a id="type-17612903dc9282"></a> **`VectorFragmentIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, ElementsPerAccess>`**。

<a id="type-17612903dc9282-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/warp/vector_fragment_iterator.h#L100)

<a id="type-17612903dc9282-65ca7d"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<InstructionShape::kM / kRowsPerIteration, Shape::kContiguous / kElementsPerIteration>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/warp/vector_fragment_iterator.h#L115)

<a id="type-17612903dc9282-92dfe0"></a> 每线程片段类型 `ThreadblockFragment` 在此特化采用 `Array<Element, Shape::kContiguous >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/warp/vector_fragment_iterator.h#L129)

<a id="type-c701c47930c147"></a> **`VectorFragmentIterator<Shape_, Element_, cutlass::layout::PitchLinear, InstructionShape_, ElementsPerAccess>`**。

<a id="type-c701c47930c147-c3b616"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::PitchLinear`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/warp/vector_fragment_iterator.h#L100)

<a id="type-c701c47930c147-65ca7d"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape<InstructionShape::kM / kRowsPerIteration, Shape::kContiguous / kElementsPerIteration>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/warp/vector_fragment_iterator.h#L115)

<a id="type-c701c47930c147-92dfe0"></a> 每线程片段类型 `ThreadblockFragment` 在此特化采用 `Array<Element, Shape::kContiguous >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/warp/vector_fragment_iterator.h#L129)

<a id="type-3b2a5687816771"></a> **`VectorFragmentIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, ElementsPerAccess>`**。

<a id="type-3b2a5687816771-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/transform/warp/vector_fragment_iterator.h#L217)

<a id="type-b164b2b1645c62"></a> **`VectorFragmentIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, ElementsPerAccess>`**。

<a id="type-b164b2b1645c62-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/warp/vector_fragment_iterator.h#L217)

<a id="type-43fb011b92fd8e"></a> **`VectorFragmentIterator<Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, ElementsPerAccess>`**。

<a id="type-43fb011b92fd8e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/warp/vector_fragment_iterator.h#L217)

<a id="type-e050650d7804e8"></a> **`VectorizedConverter::convert_helper`**。

<a id="type-e050650d7804e8-de7758"></a> 元素或操作数表示 `ElementRes` 随 `ArrayConverter::result_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2514)

<a id="type-e050650d7804e8-5b8158"></a> 元素或操作数表示 `ElementSrc` 随 `ArrayConverter::source_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/numeric_conversion.h#L2515)

<a id="type-e756b5555d088c"></a> **`VectorizedConverter::convert_helper`**。

<a id="type-e756b5555d088c-de7758"></a> 元素或操作数表示 `ElementRes` 随 `ArrayConverter::result_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4309)

<a id="type-e756b5555d088c-5b8158"></a> 元素或操作数表示 `ElementSrc` 随 `ArrayConverter::source_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/numeric_conversion.h#L4310)

<a id="type-6730d7feb97af6"></a> **`VectorizedConverter::convert_helper`**。

<a id="type-6730d7feb97af6-de7758"></a> 元素或操作数表示 `ElementRes` 随 `ArrayConverter::result_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4308)

<a id="type-6730d7feb97af6-5b8158"></a> 元素或操作数表示 `ElementSrc` 随 `ArrayConverter::source_type` 的关联类型 `Element` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/numeric_conversion.h#L4309)

<a id="type-fc26ff7a48540f"></a> **`ViewEngine`**。

<a id="type-fc26ff7a48540f-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_impl.hpp#L111)

<a id="type-a82e0de3ab4321"></a> **`ViewEngine`**。

<a id="type-a82e0de3ab4321-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/tensor_impl.hpp#L111)

<a id="type-fee148bc7611b1"></a> **`ViewEngine`**。

<a id="type-fee148bc7611b1-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tensor.hpp#L83)

<a id="type-3df0405ba4e3b6"></a> **`WSHGEMMTraits`**。

<a id="type-3df0405ba4e3b6-2967fb"></a> 坐标到存储偏移的映射 `MmaThrLayout` 在此特化采用 `decltype(make_layout(make_shape( Int<kMmaThrLayoutM>{}, Int<kMmaThrLayoutN>{}, Int<kMmaThrLayoutK>{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L37)

<a id="type-3df0405ba4e3b6-4b76a2"></a> 矩阵乘加路径 `MmaPermutation` 在此特化采用 `decltype(make_tile( Int<kMmaPermuteM>{}, Int<kMmaPermuteN>{}, Int<kMmaPermuteK>{}))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L40)

<a id="type-3df0405ba4e3b6-b227ff"></a> 矩阵原子类型 `TiledMMA` 在此特化采用 `decltype(make_tiled_mma(mma_atom{}, MmaThrLayout{}, MmaPermutation{}))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L45)

<a id="type-3df0405ba4e3b6-da5823"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(composition(Swizzle<kSwizzleB, kSwizzleM, kSwizzleS>{}, make_layout(make_shape(Int<8>{}, Int<kCTAK>{}), make_stride(Int<kCTAK>{}, Int<1>{}))))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L60)

<a id="type-3df0405ba4e3b6-927421"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, make_shape(Int<kCTAM>{}, Int<kCTAK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L65)

<a id="type-3df0405ba4e3b6-dbaafb"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, make_shape(Int<kCTAN>{}, Int<kCTAK>{}, Int<kStage>{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L68)

<a id="type-3df0405ba4e3b6-c254a2"></a> 共享内存映射 `SmemLayoutAcc` 在此特化采用 `decltype(tile_to_shape( SmemLayoutAtom{}, make_shape(Int<kMmaPermuteM>{}, Int<kMmaPermuteN>{}, Int<kSmemStageAcc>{})))`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L77)

<a id="type-8273aa8dc0b484"></a> **`WSHGEMMTraits::Arguments`**。

<a id="type-8273aa8dc0b484-e51759"></a> `Gemm_Shape` 的形状在该实例绑定为 `Shape<int, int, int>`。 [具体特化](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L133)

<a id="type-33007f4b92eb69"></a> **`WarpIteratorFromSmem`**。

<a id="type-33007f4b92eb69-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L81)

<a id="type-33007f4b92eb69-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/iterators/warp_iterator_from_smem.h#L98)

<a id="type-4dfc9250635fab"></a> **`WgradScaleBiasReluTransform`**。

<a id="type-4dfc9250635fab-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/scale_bias_relu_transform.h#L139)

<a id="type-4dfc9250635fab-9f7b0d"></a> 缩放表示 `ScaleBiasOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/warp/scale_bias_relu_transform.h#L140)

<a id="type-17e847bf3b6957"></a> **`WgradScaleBiasReluTransform`**。

<a id="type-17e847bf3b6957-3f7949"></a> 矩阵乘加路径 `MmaOperand` 在此特化采用 `Array<T, MmaElements>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/scale_bias_relu_transform.h#L139)

<a id="type-17e847bf3b6957-9f7b0d"></a> 缩放表示 `ScaleBiasOperand` 在此特化采用 `Array<__half2, MmaScaleBiasPair>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/warp/scale_bias_relu_transform.h#L140)

<a id="type-642186739d7e51"></a> **`ZipIterator`**。

<a id="type-642186739d7e51-1d6cd4"></a> 元素表示 `element_type` 在此特化采用 `tuple<iter_element_t<Iters>...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/tensor_zip.hpp#L49)

<a id="type-e97fe228075752"></a> **`array`**。

<a id="type-e97fe228075752-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array.hpp#L44)

<a id="type-88d3ae3838e65e"></a> **`array`**。

<a id="type-88d3ae3838e65e-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array.hpp#L44)

<a id="type-8cc552502dda99"></a> **`array`**。

<a id="type-8cc552502dda99-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array.hpp#L44)

<a id="type-40edf592e0f864"></a> **`array<T, 0>`**。

<a id="type-40edf592e0f864-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array.hpp#L201)

<a id="type-86884e163c8c8d"></a> **`array<T, 0>`**。

<a id="type-86884e163c8c8d-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array.hpp#L201)

<a id="type-f470ba6febbcb2"></a> **`array<T, 0>`**。

<a id="type-f470ba6febbcb2-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array.hpp#L201)

<a id="type-62f3f495c7587a"></a> **`array_subbyte`**。

<a id="type-62f3f495c7587a-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/container/array_subbyte.hpp#L337)

<a id="type-853212549413a7"></a> **`array_subbyte`**。

<a id="type-853212549413a7-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/container/array_subbyte.hpp#L381)

<a id="type-18f87d397e20bc"></a> **`array_subbyte`**。

<a id="type-18f87d397e20bc-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/container/array_subbyte.hpp#L381)

<a id="type-949bd56ed26739"></a> **`cute`**。

<a id="type-949bd56ed26739-afda80"></a> 坐标步长 `Stride` 在此特化采用 `tuple<Strides...>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/layout.hpp#L51)

<a id="type-03ada517f00599"></a> **`cute`**。

<a id="type-03ada517f00599-bffe55"></a> tile 的表示 `Tile` 在此特化采用 `tuple<Layouts...>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/tile.hpp#L45)

<a id="type-86bed52d0ea6cf"></a> **`cute`**。

<a id="type-86bed52d0ea6cf-afda80"></a> 坐标步长 `Stride` 在此特化采用 `tuple<Strides...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L51)

<a id="type-86bed52d0ea6cf-bffe55"></a> tile 的表示 `Tile` 在此特化采用 `tuple<Layouts...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/layout.hpp#L60)

<a id="type-c962653ac34d18"></a> **`cute`**。

<a id="type-c962653ac34d18-afda80"></a> 坐标步长 `Stride` 在此特化采用 `tuple<Strides...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L51)

<a id="type-c962653ac34d18-bffe55"></a> tile 的表示 `Tile` 在此特化采用 `tuple<Layouts...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/layout.hpp#L60)

<a id="type-5f36edd507b814"></a> **`cutlass`**。

<a id="type-5f36edd507b814-341ba7"></a> 最终 kernel 类型 `GetUnderlyingKernel_t` 在此特化采用 `typename GetUnderlyingKernel<T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/device_kernel.h#L66)

<a id="type-95bc09cf47ead1"></a> **`cutlass`**。

<a id="type-95bc09cf47ead1-341ba7"></a> 最终 kernel 类型 `GetUnderlyingKernel_t` 在此特化采用 `typename GetUnderlyingKernel<T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/device_kernel.h#L67)

<a id="type-ef6ec1486adbdb"></a> **`cutlass_extensions`**。

<a id="type-ef6ec1486adbdb-dc6508"></a> tile 的表示 `CutlassTileConfigSM103` 在此特化采用 `CutlassTileConfigSM100`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm_configs.h#L159)

<a id="type-47715fbb6741b1"></a> **`deep_gemm`**。条件 `编译分支 CUDART_VERSION >= 12080 and defined(DG_JIT_USE_RUNTIME_API)`。

<a id="type-47715fbb6741b1-3b71dd"></a> 最终 kernel 类型 `KernelHandle` 在此特化采用 `cudaKernel_t`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/handle.hpp#L52)

<a id="type-32cec32eb66c94"></a> **`deep_gemm`**。条件 `编译分支 CUDART_VERSION >= 12080 and defined(DG_JIT_USE_RUNTIME_API)，前项的 else 分支`。

<a id="type-32cec32eb66c94-c2001d"></a> 最终 kernel 类型 `KernelHandle` 在此特化采用 `CUfunction`。 [具体特化](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit/handle.hpp#L119)

<a id="type-2855ee1e1a1d30"></a> **`genericMoeGemmKernelLauncher::call`**。

<a id="type-2855ee1e1a1d30-dfeb1a"></a> 元素或操作数表示 `ElementType` 在此特化采用 `typename cutlass_kernels::TllmToCutlassTypeAdapter<T>::type`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L109)

<a id="type-0d395feb66f2a4"></a> **`genericMoeGemmKernelLauncher::call`**。条件 `条件分支 (!inputs.use_fused_moe)`。

<a id="type-0d395feb66f2a4-8948ee"></a> 回写路径 `EpilogueOp` 在此特化采用 `typename tensorrt_llm::cutlass_extensions::Epilogue< CutlassGemmOutputType, MixedGemmArchTraits::ElementsPerAccessC, ElementAccumulator, EpilogueTag>::Op`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L120)

<a id="type-60389cdf7ec5de"></a> **`iter_adaptor`**。

<a id="type-60389cdf7ec5de-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_base.hpp#L138)

<a id="type-d7a84b56a32886"></a> **`iter_adaptor`**。

<a id="type-d7a84b56a32886-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_base.hpp#L138)

<a id="type-bc5ea9821ac988"></a> **`iter_adaptor`**。

<a id="type-bc5ea9821ac988-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/pointer_base.hpp#L130)

<a id="type-56435b8c6c19f3"></a> **`iter_e`**。

<a id="type-56435b8c6c19f3-348f10"></a> 元素表示 `iter_element` 在此特化采用 `detail::iter_e<T>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_base.hpp#L69)

<a id="type-56435b8c6c19f3-4b6e05"></a> 元素表示 `iter_element_t` 在此特化采用 `typename iter_element<T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cute/pointer_base.hpp#L71)

<a id="type-b75a75c49c93a5"></a> **`iter_e`**。

<a id="type-b75a75c49c93a5-348f10"></a> 元素表示 `iter_element` 在此特化采用 `detail::iter_e<T>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_base.hpp#L69)

<a id="type-b75a75c49c93a5-4b6e05"></a> 元素表示 `iter_element_t` 在此特化采用 `typename iter_element<T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/pointer_base.hpp#L71)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
