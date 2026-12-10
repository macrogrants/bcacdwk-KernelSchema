# PORTABLE gemm · 构建器与关联类型（8）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-530de157fe40b8"></a> **`DefaultGemmWithAbsMax`**。

<a id="type-530de157fe40b8-5a18fc"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmWithAbsMax< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_with_absmax.h#L129)

<a id="type-8d37cf0fa15624"></a> **`DefaultGemmWithBroadcast`**。

<a id="type-8d37cf0fa15624-fcbe5d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_with_broadcast.h#L130)

<a id="type-e59102124fa40f"></a> **`DefaultGemmWithBroadcast`**。

<a id="type-e59102124fa40f-fcbe5d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_with_broadcast.h#L130)

<a id="type-1a862c2df3438d"></a> **`DefaultGemmWithBroadcast`**。

<a id="type-1a862c2df3438d-fcbe5d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_with_broadcast.h#L130)

<a id="type-dc7de192b68628"></a> **`DefaultGemmWithKReduction`**。

<a id="type-dc7de192b68628-210d3e"></a> 回写路径 `EpilogueGemmKReduction` 在此特化采用 `typename epilogue::threadblock::EpilogueGemmKReduction< ElementAccumulator, ElementC, ThreadblockShape, typename Mma::Operator, kReduceKForA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_with_k_reduction.h#L136)

<a id="type-dc7de192b68628-ffb3bd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmWithKReduction<Mma, Epilogue, EpilogueGemmKReduction, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_with_k_reduction.h#L141)

<a id="type-c5385b9de1ab35"></a> **`DefaultGemmWithKReduction`**。

<a id="type-c5385b9de1ab35-210d3e"></a> 回写路径 `EpilogueGemmKReduction` 在此特化采用 `typename epilogue::threadblock::EpilogueGemmKReduction< ElementAccumulator, ElementC, ThreadblockShape, typename Mma::Operator, kReduceKForA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_with_k_reduction.h#L136)

<a id="type-c5385b9de1ab35-ffb3bd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmWithKReduction<Mma, Epilogue, EpilogueGemmKReduction, ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_with_k_reduction.h#L141)

<a id="type-4aeae5ae7a31a4"></a> **`DefaultGemmWithKReduction`**。

<a id="type-4aeae5ae7a31a4-210d3e"></a> 回写路径 `EpilogueGemmKReduction` 在此特化采用 `typename epilogue::threadblock::EpilogueGemmKReduction< ElementAccumulator, ElementC, ThreadblockShape, typename Mma::Operator, kReduceKForA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_with_k_reduction.h#L136)

<a id="type-4aeae5ae7a31a4-ffb3bd"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `kernel::GemmWithKReduction<Mma, Epilogue, EpilogueGemmKReduction, ThreadblockSwizzle>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_with_k_reduction.h#L141)

<a id="type-4a0ca76b114ce8"></a> **`DefaultGemmWithReduction`**。

<a id="type-4a0ca76b114ce8-fcbe5d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_with_reduction.h#L132)

<a id="type-cbb5b83c1bf24b"></a> **`DefaultGemmWithReduction`**。

<a id="type-cbb5b83c1bf24b-fcbe5d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_with_reduction.h#L132)

<a id="type-254b23c7c1813c"></a> **`DefaultGemmWithReduction`**。

<a id="type-254b23c7c1813c-fcbe5d"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `GemmWithFusedEpilogue< typename GemmBase::Mma, Epilogue, ThreadblockSwizzle >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_with_reduction.h#L132)

<a id="type-38674537249056"></a> **`DefaultGemmWithVisitor`**。

<a id="type-38674537249056-531188"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::EpilogueWithVisitorCallbacks< typename GemmBase::Epilogue, FusionCallbacks, EpilogueStages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_universal_with_visitor.h#L123)

<a id="type-38674537249056-80dfde"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `SelectBase<ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemm_universal_with_visitor.h#L148)

<a id="type-19dd53701866ff"></a> **`DefaultGemmWithVisitor`**。

<a id="type-19dd53701866ff-531188"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::EpilogueWithVisitorCallbacks< typename GemmBase::Epilogue, FusionCallbacks, EpilogueStages >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_universal_with_visitor.h#L123)

<a id="type-19dd53701866ff-80dfde"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `SelectBase<ThreadblockSwizzle>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemm_universal_with_visitor.h#L148)

<a id="type-0b86443eaa5357"></a> **`DefaultGemmWithVisitor`**。

<a id="type-0b86443eaa5357-531188"></a> 回写路径 `Epilogue` 在此特化采用 `epilogue::threadblock::EpilogueWithVisitorCallbacks< typename GemmBase::Epilogue, FusionCallbacks, EpilogueStages >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_universal_with_visitor.h#L123)

<a id="type-0b86443eaa5357-80dfde"></a> 最终 kernel 类型 `GemmKernel` 在此特化采用 `SelectBase<ThreadblockSwizzle>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemm_universal_with_visitor.h#L148)

<a id="type-b19fa459389e80"></a> **`DefaultGemm_Simt_OperandA<Element, layout::ColumnMajor, 256, 128, 8>`**。

<a id="type-b19fa459389e80-c838c5"></a> `SmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <_128, _8>, Stride< _1,_128>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L424)

<a id="type-b19fa459389e80-2ecf5f"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<Element>, Element>{}, Layout<Shape <_32, _8>, Stride< _1,_32>>{}, Layout<Shape<_1,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L429)

<a id="type-5caaf49f11bdd2"></a> **`DefaultGemm_Simt_OperandA<Element, layout::ColumnMajor, 256, 128, 8>`**。

<a id="type-5caaf49f11bdd2-c838c5"></a> `SmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <_128, _8>, Stride< _1,_128>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L424)

<a id="type-5caaf49f11bdd2-2ecf5f"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<Element>, Element>{}, Layout<Shape <_32, _8>, Stride< _1,_32>>{}, Layout<Shape<_1,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L429)

<a id="type-4f6344c68774e1"></a> **`DefaultGemm_Simt_OperandA<Element, layout::RowMajor, 256, 128, 8>`**。

<a id="type-4f6344c68774e1-54c26d"></a> `SmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <_128, _8>, Stride< _1,Int<128 + 4>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L439)

<a id="type-4f6344c68774e1-032a85"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<Element>, Element>{}, Layout<Shape <_32, _8>, Stride< _8, _1>>{}, Layout<Shape<_1,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L444)

<a id="type-46ba2976f66e1f"></a> **`DefaultGemm_Simt_OperandA<Element, layout::RowMajor, 256, 128, 8>`**。

<a id="type-46ba2976f66e1f-54c26d"></a> `SmemLayoutAtom` 的坐标映射在该实例绑定为 `Layout<Shape <_128, _8>, Stride< _1,Int<128 + 4>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L439)

<a id="type-46ba2976f66e1f-032a85"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<UniversalCopy<Element>, Element>{}, Layout<Shape <_32, _8>, Stride< _8, _1>>{}, Layout<Shape<_1,_1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L444)

<a id="type-05b19fff833a0c"></a> **`DefaultGemm_TensorOpSm80_OperandA<cute::bfloat16_t, cutlass::layout::ColumnMajor, 8, SizeK>`**。

<a id="type-05b19fff833a0c-9b09f4"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, Layout<Shape<_64, _8>, Stride<_1, _64>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L76)

<a id="type-b807aed2826ba4"></a> **`DefaultGemm_TensorOpSm80_OperandA<cute::bfloat16_t, cutlass::layout::RowMajor, 8, 32>`**。

<a id="type-b807aed2826ba4-92caa9"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(composition( Swizzle<2, 3, 3>{}, Layout<Shape<_8, _32>, Stride<_32, _1>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L138)

<a id="type-6568eda945b261"></a> **`DefaultGemm_TensorOpSm80_OperandA<cute::bfloat16_t, cutlass::layout::RowMajor, 8, 64>`**。

<a id="type-6568eda945b261-7d11a3"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, Layout<Shape<_8, _64>, Stride<_64, _1>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L45)

<a id="type-2217d077a3fb64"></a> **`DefaultGemm_TensorOpSm80_OperandA<cute::half_t, cutlass::layout::ColumnMajor, 8, SizeK>`**。

<a id="type-2217d077a3fb64-9b09f4"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, Layout<Shape<_64, _8>, Stride<_1, _64>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L61)

<a id="type-3959c5a7b915ec"></a> **`DefaultGemm_TensorOpSm80_OperandA<cute::half_t, cutlass::layout::RowMajor, 8, 32>`**。

<a id="type-3959c5a7b915ec-92caa9"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(composition( Swizzle<2, 3, 3>{}, Layout<Shape<_8, _32>, Stride<_32, _1>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L123)

<a id="type-79cd2410f397f9"></a> **`DefaultGemm_TensorOpSm80_OperandA<cute::half_t, cutlass::layout::RowMajor, 8, 64>`**。

<a id="type-79cd2410f397f9-7d11a3"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype(composition( Swizzle<3, 3, 3>{}, Layout<Shape<_8, _64>, Stride<_64, _1>>{}))`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/kernel/moe_cute_util.cuh#L30)

<a id="type-dab726d8acd25d"></a> **`DefaultGemm_TensorOpSm80_OperandA<half_t, layout::ColumnMajor, 8, SizeK>`**。

<a id="type-dab726d8acd25d-b43f20"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<3,3,3>{}, Layout<Shape <_64, _8>, Stride< _1,_64>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L102)

<a id="type-dab726d8acd25d-56bde1"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, half_t>{}, Layout<Shape <_16, _8>, Stride< _1,_16>>{}, Layout<Shape < _8, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L109)

<a id="type-b4f26d69f3d62a"></a> **`DefaultGemm_TensorOpSm80_OperandA<half_t, layout::ColumnMajor, 8, SizeK>`**。

<a id="type-b4f26d69f3d62a-b43f20"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<3,3,3>{}, Layout<Shape <_64, _8>, Stride< _1,_64>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L102)

<a id="type-b4f26d69f3d62a-56bde1"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, half_t>{}, Layout<Shape <_16, _8>, Stride< _1,_16>>{}, Layout<Shape < _8, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L109)

<a id="type-d2eeb6f425013e"></a> **`DefaultGemm_TensorOpSm80_OperandA<half_t, layout::RowMajor, 8, 32>`**。

<a id="type-d2eeb6f425013e-58dfca"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<2,3,3>{}, Layout<Shape < _8,_32>, Stride<_32, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L139)

<a id="type-d2eeb6f425013e-3b82ff"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, half_t>{}, Layout<Shape <_32,_4>, Stride< _4,_1>>{}, Layout<Shape < _1,_8>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L146)

<a id="type-5ff0af7511934d"></a> **`DefaultGemm_TensorOpSm80_OperandA<half_t, layout::RowMajor, 8, 32>`**。

<a id="type-5ff0af7511934d-58dfca"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<2,3,3>{}, Layout<Shape < _8,_32>, Stride<_32, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L139)

<a id="type-5ff0af7511934d-3b82ff"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, half_t>{}, Layout<Shape <_32,_4>, Stride< _4,_1>>{}, Layout<Shape < _1,_8>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L146)

<a id="type-00f341e07109c3"></a> **`DefaultGemm_TensorOpSm80_OperandA<half_t, layout::RowMajor, 8, 64>`**。

<a id="type-00f341e07109c3-b55cc9"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<3,3,3>{}, Layout<Shape < _8,_64>, Stride<_64, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L83)

<a id="type-00f341e07109c3-545e09"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, half_t>{}, Layout<Shape <_16,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_8>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L90)

<a id="type-bbfea866457f58"></a> **`DefaultGemm_TensorOpSm80_OperandA<half_t, layout::RowMajor, 8, 64>`**。

<a id="type-bbfea866457f58-b55cc9"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<3,3,3>{}, Layout<Shape < _8,_64>, Stride<_64, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L83)

<a id="type-bbfea866457f58-545e09"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, half_t>{}, Layout<Shape <_16,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_8>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L90)

<a id="type-4167b32a5b51c6"></a> **`DefaultGemm_TensorOpSm80_OperandA<tfloat32_t, layout::ColumnMajor, 4, SizeK>`**。

<a id="type-4167b32a5b51c6-ac6f27"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<3,2,3>{}, Layout<Shape <_32, _8>, Stride< _1,_32>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L259)

<a id="type-4167b32a5b51c6-6d6f22"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, tfloat32_t>{}, Layout<Shape <_16, _8>, Stride< _1,_16>>{}, Layout<Shape < _4, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L265)

<a id="type-7061eec4c9ebb7"></a> **`DefaultGemm_TensorOpSm80_OperandA<tfloat32_t, layout::ColumnMajor, 4, SizeK>`**。

<a id="type-7061eec4c9ebb7-ac6f27"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<3,2,3>{}, Layout<Shape <_32, _8>, Stride< _1,_32>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L259)

<a id="type-7061eec4c9ebb7-6d6f22"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, tfloat32_t>{}, Layout<Shape <_16, _8>, Stride< _1,_16>>{}, Layout<Shape < _4, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L265)

<a id="type-db4e35cf44694b"></a> **`DefaultGemm_TensorOpSm80_OperandA<tfloat32_t, layout::RowMajor, 4, 16>`**。

<a id="type-db4e35cf44694b-726793"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<2,2,3>{}, Layout<Shape < _8,_16>, Stride<_16, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L241)

<a id="type-db4e35cf44694b-f93e61"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, tfloat32_t>{}, Layout<Shape <_32,_4>, Stride< _4,_1>>{}, Layout<Shape < _1,_4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L247)

<a id="type-128c5f4e60a0ce"></a> **`DefaultGemm_TensorOpSm80_OperandA<tfloat32_t, layout::RowMajor, 4, 16>`**。

<a id="type-128c5f4e60a0ce-726793"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<2,2,3>{}, Layout<Shape < _8,_16>, Stride<_16, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L241)

<a id="type-128c5f4e60a0ce-f93e61"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, tfloat32_t>{}, Layout<Shape <_32,_4>, Stride< _4,_1>>{}, Layout<Shape < _1,_4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L247)

<a id="type-a4bb2a0105dc65"></a> **`DefaultGemm_TensorOpSm80_OperandA<tfloat32_t, layout::RowMajor, 4, 32>`**。

<a id="type-a4bb2a0105dc65-e3bed7"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<3,2,3>{}, Layout<Shape < _8,_32>, Stride<_32, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L222)

<a id="type-a4bb2a0105dc65-82911e"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, tfloat32_t>{}, Layout<Shape <_16,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/default_gemm_configuration.hpp#L229)

<a id="type-e6c8729033d80a"></a> **`DefaultGemm_TensorOpSm80_OperandA<tfloat32_t, layout::RowMajor, 4, 32>`**。

<a id="type-e6c8729033d80a-e3bed7"></a> 共享内存映射 `SmemLayoutAtom` 在此特化采用 `decltype( composition(Swizzle<3,2,3>{}, Layout<Shape < _8,_32>, Stride<_32, _1>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L222)

<a id="type-e6c8729033d80a-82911e"></a> 全局搬运的 tile 映射 `GmemTiledCopy` 在此特化采用 `decltype( make_tiled_copy(Copy_Atom<SM80_CP_ASYNC_CACHEALWAYS<uint128_t>, tfloat32_t>{}, Layout<Shape <_16,_8>, Stride< _8,_1>>{}, Layout<Shape < _1,_4>>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/default_gemm_configuration.hpp#L229)

<a id="type-98292999e6d5b1"></a> **`DefaultGemv`**。

<a id="type-98292999e6d5b1-1a8f2a"></a> 坐标到存储偏移的映射 `LayoutAccumulator` 在此特化采用 `LayoutCD_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/default_gemv.h#L87)

<a id="type-a9ced6b8b974dc"></a> **`DefaultGemv`**。

<a id="type-a9ced6b8b974dc-1a8f2a"></a> 坐标到存储偏移的映射 `LayoutAccumulator` 在此特化采用 `LayoutCD_`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/default_gemv.h#L87)

<a id="type-2b83bb7d259154"></a> **`DefaultGemv`**。

<a id="type-2b83bb7d259154-1a8f2a"></a> 坐标到存储偏移的映射 `LayoutAccumulator` 在此特化采用 `LayoutCD_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/default_gemv.h#L87)

<a id="type-d3127dd9db3c54"></a> **`DefaultGemvCore`**。

<a id="type-d3127dd9db3c54-e7037e"></a> 矩阵乘加路径 `MmaSimtOp` 在此特化采用 `typename gemm::thread::Mma< gemm::GemmShape<ThreadShape::kM, ThreadShape::kN, Shape::kK>, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_gemv_core.h#L119)

<a id="type-3a83e3579836d5"></a> **`DefaultGemvCore`**。

<a id="type-3a83e3579836d5-e7037e"></a> 矩阵乘加路径 `MmaSimtOp` 在此特化采用 `typename gemm::thread::Mma< gemm::GemmShape<ThreadShape::kM, ThreadShape::kN, Shape::kK>, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_gemv_core.h#L119)

<a id="type-f408df98eeff48"></a> **`DefaultGemvCore`**。

<a id="type-f408df98eeff48-e7037e"></a> 矩阵乘加路径 `MmaSimtOp` 在此特化采用 `typename gemm::thread::Mma< gemm::GemmShape<ThreadShape::kM, ThreadShape::kN, Shape::kK>, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_gemv_core.h#L119)

<a id="type-155f93a17d5438"></a> **`DefaultKernel`**。

<a id="type-155f93a17d5438-3533d4"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `AttentionBackwardKernel< Arch, Element, true, false, kPreload, kBlockSizeI, kBlockSizeJ, kMaxK, false, true >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fused_multi_head_attention_backward.cu#L63)

<a id="type-fe2967a67ef1bf"></a> **`DefaultMma`**。

<a id="type-fe2967a67ef1bf-7f04a4"></a> 主循环 MMA core `MmaCore_` 随 `DefaultMma_` 的关联类型 `MmaCore` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L172)

<a id="type-4f1b8aed1bc423"></a> **`DefaultMma`**。

<a id="type-4f1b8aed1bc423-3b899f"></a> 元素或操作数表示 `MmaElementA` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma_bf16.h#L62)

<a id="type-4f1b8aed1bc423-4aede3"></a> 元素或操作数表示 `MmaElementB` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma_bf16.h#L63)

<a id="type-4f1b8aed1bc423-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma_bf16.h#L126)

<a id="type-4f1b8aed1bc423-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma_bf16.h#L133)

<a id="type-45e625e25aa9af"></a> **`DefaultMma`**。

<a id="type-45e625e25aa9af-7f04a4"></a> 主循环 MMA core `MmaCore_` 随 `DefaultMma_` 的关联类型 `MmaCore` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L172)

<a id="type-79886cdefc51e6"></a> **`DefaultMma`**。

<a id="type-79886cdefc51e6-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma.h#L448)

<a id="type-79886cdefc51e6-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma.h#L456)

<a id="type-cb1a2e2a2ec578"></a> **`DefaultMma`**。

<a id="type-cb1a2e2a2ec578-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma.h#L448)

<a id="type-cb1a2e2a2ec578-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma.h#L456)

<a id="type-b200d963ca8e50"></a> **`DefaultMma`**。

<a id="type-b200d963ca8e50-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma.h#L448)

<a id="type-b200d963ca8e50-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma.h#L456)

<a id="type-12c16384bf20c8"></a> **`DefaultMma`**。

<a id="type-12c16384bf20c8-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma.h#L328)

<a id="type-12c16384bf20c8-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/threadblock/default_mma.h#L335)

<a id="type-a402fd0f2d4e25"></a> **`DefaultMma`**。

<a id="type-a402fd0f2d4e25-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma.h#L448)

<a id="type-a402fd0f2d4e25-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma.h#L456)

<a id="type-175d344e385b7b"></a> **`DefaultMma`**。

<a id="type-175d344e385b7b-7f04a4"></a> 主循环 MMA core `MmaCore_` 随 `DefaultMma_` 的关联类型 `MmaCore` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/find_default_mma.h#L172)

<a id="type-30ca7982a9372c"></a> **`DefaultMmaAccumLambdaIterator`**。

<a id="type-30ca7982a9372c-104b9c"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `typename gemm::warp::MmaSimtTileIterator< S, gemm::Operand::kC, accum_t, layout::RowMajor, P, 1, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L322)

<a id="type-30ca7982a9372c-5c7364"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `typename gemm::warp::MmaVoltaTensorOpAccumulatorTileIterator< S1, accum_t, layout::RowMajor, S2, MatrixShape<1, 1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L344)

<a id="type-30ca7982a9372c-4b31a5"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `typename gemm::warp::MmaTensorOpAccumulatorTileIterator< S1, accum_t, layout::RowMajor, S2, S3>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L370)

<a id="type-3c3e713f699696"></a> **`DefaultMmaAccumLambdaIterator`**。

<a id="type-3c3e713f699696-104b9c"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `typename gemm::warp::MmaSimtTileIterator< S, gemm::Operand::kC, accum_t, layout::RowMajor, P, 1, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L322)

<a id="type-3c3e713f699696-5c7364"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `typename gemm::warp::MmaVoltaTensorOpAccumulatorTileIterator< S1, accum_t, layout::RowMajor, S2, MatrixShape<1, 1>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L344)

<a id="type-3c3e713f699696-4b31a5"></a> 访问器类型与遍历方向 `WarpIterator` 在此特化采用 `typename gemm::warp::MmaTensorOpAccumulatorTileIterator< S1, accum_t, layout::RowMajor, S2, S3>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L370)

<a id="type-fc0d53c9c34c44"></a> **`DefaultMmaBlockwise`**。

<a id="type-fc0d53c9c34c44-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_multistage_blockwise.h#L182)

<a id="type-fc0d53c9c34c44-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_multistage_blockwise.h#L191)

<a id="type-bab6f3711dd2dc"></a> **`DefaultMmaCore`**。

<a id="type-bab6f3711dd2dc-d27c5d"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, PartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L127)

<a id="type-bab6f3711dd2dc-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L152)

<a id="type-bab6f3711dd2dc-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L153)

<a id="type-bab6f3711dd2dc-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L160)

<a id="type-bab6f3711dd2dc-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L176)

<a id="type-bab6f3711dd2dc-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L208)

<a id="type-bab6f3711dd2dc-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L218)

<a id="type-bab6f3711dd2dc-15f7a5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L230)

<a id="type-bab6f3711dd2dc-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L316)

<a id="type-bab6f3711dd2dc-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L323)

<a id="type-bab6f3711dd2dc-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L335)

<a id="type-bab6f3711dd2dc-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L342)

<a id="type-bab6f3711dd2dc-90a5e8"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L399)

<a id="type-bab6f3711dd2dc-89f691"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L564)

<a id="type-bab6f3711dd2dc-8d221a"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L729)

<a id="type-bab6f3711dd2dc-023c2d"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1150)

<a id="type-bab6f3711dd2dc-3fca30"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1151)

<a id="type-bab6f3711dd2dc-c123d3"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1158)

<a id="type-bab6f3711dd2dc-48c14f"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1175)

<a id="type-bab6f3711dd2dc-f00f0f"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1207)

<a id="type-bab6f3711dd2dc-d4264c"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy, PartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1218)

<a id="type-bab6f3711dd2dc-55a4c9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1312)

<a id="type-bab6f3711dd2dc-280833"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap2DThreadTile<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1319)

<a id="type-bab6f3711dd2dc-cbb726"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1332)

<a id="type-bab6f3711dd2dc-b9251f"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap2DThreadTile<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1339)

<a id="type-129f5fedde0681"></a> **`DefaultMmaCore`**。

<a id="type-129f5fedde0681-d27c5d"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, PartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L127)

<a id="type-129f5fedde0681-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L152)

<a id="type-129f5fedde0681-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L153)

<a id="type-129f5fedde0681-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L160)

<a id="type-129f5fedde0681-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L176)

<a id="type-129f5fedde0681-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L208)

<a id="type-129f5fedde0681-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L218)

<a id="type-129f5fedde0681-15f7a5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L230)

<a id="type-129f5fedde0681-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L316)

<a id="type-129f5fedde0681-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L323)

<a id="type-129f5fedde0681-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L335)

<a id="type-129f5fedde0681-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L342)

<a id="type-129f5fedde0681-90a5e8"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L399)

<a id="type-129f5fedde0681-89f691"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L564)

<a id="type-129f5fedde0681-8d221a"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L729)

<a id="type-129f5fedde0681-023c2d"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1150)

<a id="type-129f5fedde0681-3fca30"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1151)

<a id="type-129f5fedde0681-c123d3"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1158)

<a id="type-129f5fedde0681-48c14f"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1175)

<a id="type-129f5fedde0681-f00f0f"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1207)

<a id="type-129f5fedde0681-d4264c"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy, PartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1218)

<a id="type-129f5fedde0681-55a4c9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1312)

<a id="type-129f5fedde0681-280833"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap2DThreadTile<IteratorThreadMapA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1319)

<a id="type-129f5fedde0681-cbb726"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1332)

<a id="type-129f5fedde0681-b9251f"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap2DThreadTile<IteratorThreadMapB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1339)

<a id="type-da30f07bb4a319"></a> **`DefaultMmaCore`**。

<a id="type-da30f07bb4a319-d27c5d"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, PartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L127)

<a id="type-da30f07bb4a319-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L152)

<a id="type-da30f07bb4a319-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L153)

<a id="type-da30f07bb4a319-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L160)

<a id="type-da30f07bb4a319-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L176)

<a id="type-da30f07bb4a319-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L208)

<a id="type-da30f07bb4a319-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L218)

<a id="type-da30f07bb4a319-15f7a5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L230)

<a id="type-da30f07bb4a319-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L316)

<a id="type-da30f07bb4a319-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L323)

<a id="type-da30f07bb4a319-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L335)

<a id="type-da30f07bb4a319-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L342)

<a id="type-da30f07bb4a319-90a5e8"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L399)

<a id="type-da30f07bb4a319-89f691"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<kPaddingM, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L564)

<a id="type-da30f07bb4a319-8d221a"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, kPaddingN>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L729)

<a id="type-da30f07bb4a319-023c2d"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1150)

<a id="type-da30f07bb4a319-3fca30"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorInterleaved<4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1151)

<a id="type-da30f07bb4a319-c123d3"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1158)

<a id="type-da30f07bb4a319-48c14f"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1175)

<a id="type-da30f07bb4a319-f00f0f"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1207)

<a id="type-da30f07bb4a319-d4264c"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy, PartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1218)

<a id="type-da30f07bb4a319-55a4c9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1312)

<a id="type-da30f07bb4a319-280833"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap2DThreadTile<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1319)

<a id="type-da30f07bb4a319-cbb726"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinear2DThreadTileStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, layout::PitchLinearShape<4, 4> >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1332)

<a id="type-da30f07bb4a319-b9251f"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap2DThreadTile<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_simt.h#L1339)

<a id="type-18f034926530ef"></a> **`DefaultMmaCore`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-18f034926530ef-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L108)

<a id="type-18f034926530ef-9140d0"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `LayoutA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L137)

<a id="type-18f034926530ef-3dce15"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `LayoutB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L138)

<a id="type-18f034926530ef-d5fd21"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L149)

<a id="type-18f034926530ef-7637d1"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L165)

<a id="type-18f034926530ef-93c901"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaTensorOpWmma< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L199)

<a id="type-18f034926530ef-bdb9ae"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<kPaddingA, 0>, MatrixShape<0, kPaddingB>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L211)

<a id="type-18f034926530ef-4b0fc4"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kAccessSizeInBits / sizeof_bits<ElementA>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L319)

<a id="type-18f034926530ef-ce8eda"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L335)

<a id="type-18f034926530ef-d29b7b"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, kPaddingA>, MatrixShape<kPaddingB, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L381)

<a id="type-18f034926530ef-6253d5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, kPaddingA>, MatrixShape<0, kPaddingB>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L547)

<a id="type-18f034926530ef-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L600)

<a id="type-18f034926530ef-c8b9fd"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementA>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L645)

<a id="type-18f034926530ef-6abd03"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<kPaddingA, 0>, MatrixShape<kPaddingB, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L699)

<a id="type-8d85f3ac5f2915"></a> **`DefaultMmaCore`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-8d85f3ac5f2915-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L108)

<a id="type-8d85f3ac5f2915-9140d0"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `LayoutA`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L137)

<a id="type-8d85f3ac5f2915-3dce15"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `LayoutB`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L138)

<a id="type-8d85f3ac5f2915-d5fd21"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L149)

<a id="type-8d85f3ac5f2915-7637d1"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L165)

<a id="type-8d85f3ac5f2915-93c901"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaTensorOpWmma< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L199)

<a id="type-8d85f3ac5f2915-bdb9ae"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<kPaddingA, 0>, MatrixShape<0, kPaddingB>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L211)

<a id="type-8d85f3ac5f2915-4b0fc4"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kAccessSizeInBits / sizeof_bits<ElementA>::value >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L319)

<a id="type-8d85f3ac5f2915-ce8eda"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L335)

<a id="type-8d85f3ac5f2915-d29b7b"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, kPaddingA>, MatrixShape<kPaddingB, 0>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L381)

<a id="type-8d85f3ac5f2915-6253d5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, kPaddingA>, MatrixShape<0, kPaddingB>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L547)

<a id="type-8d85f3ac5f2915-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L600)

<a id="type-8d85f3ac5f2915-c8b9fd"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementA>::value >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L645)

<a id="type-8d85f3ac5f2915-6abd03"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<kPaddingA, 0>, MatrixShape<kPaddingB, 0>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L699)

<a id="type-1daf203ee9e6f3"></a> **`DefaultMmaCore`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-1daf203ee9e6f3-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L108)

<a id="type-1daf203ee9e6f3-9140d0"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `LayoutA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L137)

<a id="type-1daf203ee9e6f3-3dce15"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `LayoutB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L138)

<a id="type-1daf203ee9e6f3-d5fd21"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L149)

<a id="type-1daf203ee9e6f3-7637d1"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L165)

<a id="type-1daf203ee9e6f3-93c901"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaTensorOpWmma< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L199)

<a id="type-1daf203ee9e6f3-bdb9ae"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<kPaddingA, 0>, MatrixShape<0, kPaddingB>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L211)

<a id="type-1daf203ee9e6f3-4b0fc4"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kAccessSizeInBits / sizeof_bits<ElementA>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L319)

<a id="type-1daf203ee9e6f3-ce8eda"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kAccessSizeInBits / sizeof_bits<ElementB>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L335)

<a id="type-1daf203ee9e6f3-d29b7b"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, kPaddingA>, MatrixShape<kPaddingB, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L381)

<a id="type-1daf203ee9e6f3-6253d5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, kPaddingA>, MatrixShape<0, kPaddingB>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L547)

<a id="type-1daf203ee9e6f3-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L600)

<a id="type-1daf203ee9e6f3-c8b9fd"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kAccessSizeInBits / sizeof_bits<ElementA>::value >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L645)

<a id="type-1daf203ee9e6f3-6abd03"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<kPaddingA, 0>, MatrixShape<kPaddingB, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_wmma.h#L699)

<a id="type-e67182c30ad878"></a> **`DefaultMmaCoreWithAccessSize`**。

<a id="type-e67182c30ad878-d27c5d"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, PartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L209)

<a id="type-e67182c30ad878-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L239)

<a id="type-e67182c30ad878-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L240)

<a id="type-e67182c30ad878-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L247)

<a id="type-e67182c30ad878-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L263)

<a id="type-e67182c30ad878-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L295)

<a id="type-e67182c30ad878-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L305)

<a id="type-e67182c30ad878-15f7a5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L317)

<a id="type-ddc13fbb752e5c"></a> **`DefaultMmaCoreWithAccessSize`**。

<a id="type-ddc13fbb752e5c-d27c5d"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, PartitionsK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L209)

<a id="type-ddc13fbb752e5c-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L239)

<a id="type-ddc13fbb752e5c-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L240)

<a id="type-ddc13fbb752e5c-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L247)

<a id="type-ddc13fbb752e5c-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L263)

<a id="type-ddc13fbb752e5c-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L295)

<a id="type-ddc13fbb752e5c-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L305)

<a id="type-ddc13fbb752e5c-15f7a5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L317)

<a id="type-48800153529145"></a> **`DefaultMmaCoreWithAccessSize`**。

<a id="type-48800153529145-d27c5d"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, PartitionsK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L209)

<a id="type-48800153529145-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L239)

<a id="type-48800153529145-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L240)

<a id="type-48800153529145-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L247)

<a id="type-48800153529145-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L263)

<a id="type-48800153529145-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L295)

<a id="type-48800153529145-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L305)

<a id="type-48800153529145-15f7a5"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_with_access_size.h#L317)

<a id="type-2e05a65e03d0fc"></a> **`DefaultMmaFromSharedMemory`**。

<a id="type-2e05a65e03d0fc-a7b629"></a> 矩阵乘加路径 `RegularMma` 在此特化采用 `MmaPipelined< Shape_, IteratorA_, SmemIteratorA_, IteratorB_, SmemIteratorB_, ElementC_, LayoutC_, Policy_, TransformA_, TransformB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1331)

<a id="type-2e05a65e03d0fc-c9d636"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy_` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1345)

<a id="type-2e05a65e03d0fc-e368af"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename gemm::threadblock::MmaPipelinedFromSharedMemory< Shape_, WarpIteratorA, kScaleOperandA, kMaxK, IteratorB, SmemIteratorB_, ElementC_, LayoutC_, Policy_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1353)

<a id="type-2e05a65e03d0fc-e2cce6"></a> 矩阵乘加路径 `RegularMma` 在此特化采用 `MmaMultistage< Shape_, IteratorA_, SmemIteratorA_, CacheOpA, IteratorB_, SmemIteratorB_, CacheOpB, ElementC_, LayoutC_, Policy_, Stages, SharedMemoryClear>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1420)

<a id="type-2e05a65e03d0fc-06136f"></a> 访问器类型与遍历方向 `WarpIteratorTranspose` 在此特化采用 `TransposeWarpIterator<WarpIteratorA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1436)

<a id="type-2e05a65e03d0fc-f1b0c8"></a> 访问器类型与遍历方向 `WarpIteratorA` 在此特化采用 `typename platform::conditional< kIsTransposedA, typename WarpIteratorTranspose::Iterator, WarpIteratorA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1439)

<a id="type-ec22650c0a06fa"></a> **`DefaultMmaFromSharedMemory`**。

<a id="type-ec22650c0a06fa-a7b629"></a> 矩阵乘加路径 `RegularMma` 在此特化采用 `MmaPipelined< Shape_, IteratorA_, SmemIteratorA_, IteratorB_, SmemIteratorB_, ElementC_, LayoutC_, Policy_, TransformA_, TransformB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1331)

<a id="type-ec22650c0a06fa-c9d636"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy_` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1345)

<a id="type-ec22650c0a06fa-e368af"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename gemm::threadblock::MmaPipelinedFromSharedMemory< Shape_, WarpIteratorA, kScaleOperandA, kMaxK, IteratorB, SmemIteratorB_, ElementC_, LayoutC_, Policy_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1353)

<a id="type-ec22650c0a06fa-e2cce6"></a> 矩阵乘加路径 `RegularMma` 在此特化采用 `MmaMultistage< Shape_, IteratorA_, SmemIteratorA_, CacheOpA, IteratorB_, SmemIteratorB_, CacheOpB, ElementC_, LayoutC_, Policy_, Stages, SharedMemoryClear>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1420)

<a id="type-ec22650c0a06fa-06136f"></a> 访问器类型与遍历方向 `WarpIteratorTranspose` 在此特化采用 `TransposeWarpIterator<WarpIteratorA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1436)

<a id="type-ec22650c0a06fa-f1b0c8"></a> 访问器类型与遍历方向 `WarpIteratorA` 在此特化采用 `typename platform::conditional< kIsTransposedA, typename WarpIteratorTranspose::Iterator, WarpIteratorA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1439)

<a id="type-e7c2f8e9d4cdbe"></a> **`DefaultMmaFromSharedMemory`**。

<a id="type-e7c2f8e9d4cdbe-a7b629"></a> 矩阵乘加路径 `RegularMma` 在此特化采用 `MmaPipelined< Shape_, IteratorA_, SmemIteratorA_, IteratorB_, SmemIteratorB_, ElementC_, LayoutC_, Policy_, TransformA_, TransformB_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1331)

<a id="type-e7c2f8e9d4cdbe-c9d636"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy_` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1345)

<a id="type-e7c2f8e9d4cdbe-e368af"></a> 矩阵乘加路径 `Mma` 在此特化采用 `typename gemm::threadblock::MmaPipelinedFromSharedMemory< Shape_, WarpIteratorA, kScaleOperandA, kMaxK, IteratorB, SmemIteratorB_, ElementC_, LayoutC_, Policy_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1353)

<a id="type-e7c2f8e9d4cdbe-e2cce6"></a> 矩阵乘加路径 `RegularMma` 在此特化采用 `MmaMultistage< Shape_, IteratorA_, SmemIteratorA_, CacheOpA, IteratorB_, SmemIteratorB_, CacheOpB, ElementC_, LayoutC_, Policy_, Stages, SharedMemoryClear>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1420)

<a id="type-e7c2f8e9d4cdbe-06136f"></a> 访问器类型与遍历方向 `WarpIteratorTranspose` 在此特化采用 `TransposeWarpIterator<WarpIteratorA_>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1436)

<a id="type-e7c2f8e9d4cdbe-f1b0c8"></a> 访问器类型与遍历方向 `WarpIteratorA` 在此特化采用 `typename platform::conditional< kIsTransposedA, typename WarpIteratorTranspose::Iterator, WarpIteratorA_>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_from_smem.h#L1439)

<a id="type-5ba240727fe5d2"></a> **`DefaultMmaLayernormMainloopFusion`**。

<a id="type-5ba240727fe5d2-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L120)

<a id="type-5ba240727fe5d2-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L128)

<a id="type-5ba240727fe5d2-1e6902"></a> 访问器类型与遍历方向 `IteratorGammaBeta` 在此特化采用 `transform::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L143)

<a id="type-5ba240727fe5d2-056f16"></a> 访问器类型与遍历方向 `SmemIteratorGammaBeta` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L148)

<a id="type-e15d3e3f043e60"></a> **`DefaultMmaLayernormMainloopFusion`**。

<a id="type-e15d3e3f043e60-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L120)

<a id="type-e15d3e3f043e60-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L128)

<a id="type-e15d3e3f043e60-1e6902"></a> 访问器类型与遍历方向 `IteratorGammaBeta` 在此特化采用 `transform::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L143)

<a id="type-e15d3e3f043e60-056f16"></a> 访问器类型与遍历方向 `SmemIteratorGammaBeta` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L148)

<a id="type-13aef1efe207d3"></a> **`DefaultMmaLayernormMainloopFusion`**。

<a id="type-13aef1efe207d3-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L120)

<a id="type-13aef1efe207d3-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L128)

<a id="type-13aef1efe207d3-1e6902"></a> 访问器类型与遍历方向 `IteratorGammaBeta` 在此特化采用 `transform::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L143)

<a id="type-13aef1efe207d3-056f16"></a> 访问器类型与遍历方向 `SmemIteratorGammaBeta` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L148)

<a id="type-0349824fbae096"></a> **`DefaultMmaLayernormMainloopFusion`**。

<a id="type-0349824fbae096-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L120)

<a id="type-0349824fbae096-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L128)

<a id="type-0349824fbae096-1e6902"></a> 访问器类型与遍历方向 `IteratorGammaBeta` 在此特化采用 `transform::threadblock::PredicatedScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L143)

<a id="type-0349824fbae096-056f16"></a> 访问器类型与遍历方向 `SmemIteratorGammaBeta` 在此特化采用 `transform::threadblock::RegularScaleBiasVectorAccessIterator< MatrixShape<1, ThreadblockShape::kK>, ElementScaleBias, LayoutScaleBias>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_layernorm_mainloop_fusion.h#L148)

<a id="type-ec9fcd8c872310"></a> **`DefaultMmaSoftmaxMainloopFusion`**。

<a id="type-ec9fcd8c872310-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_softmax_mainloop_fusion.h#L123)

<a id="type-ec9fcd8c872310-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_softmax_mainloop_fusion.h#L131)

<a id="type-81c1b5a0ee110b"></a> **`DefaultMmaSoftmaxMainloopFusion`**。

<a id="type-81c1b5a0ee110b-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_softmax_mainloop_fusion.h#L123)

<a id="type-81c1b5a0ee110b-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_softmax_mainloop_fusion.h#L131)

<a id="type-77fe50f0b6a3ee"></a> **`DefaultMmaSoftmaxMainloopFusion`**。

<a id="type-77fe50f0b6a3ee-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_softmax_mainloop_fusion.h#L123)

<a id="type-77fe50f0b6a3ee-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/threadblock/default_mma_softmax_mainloop_fusion.h#L131)

<a id="type-761926434cc021"></a> **`DefaultMmaSoftmaxMainloopFusion`**。

<a id="type-761926434cc021-901e59"></a> 线程到元素的映射 `ThreadMapA` 随 `MmaCore` 的关联类型 `IteratorThreadMapA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_softmax_mainloop_fusion.h#L123)

<a id="type-761926434cc021-81db13"></a> 线程到元素的映射 `ThreadMapB` 随 `MmaCore` 的关联类型 `IteratorThreadMapB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_softmax_mainloop_fusion.h#L131)

<a id="type-71cc2bc3992ee9"></a> **`DefaultMmaTensorOp`**。

<a id="type-71cc2bc3992ee9-00fe05"></a> `LoadInstructionShape` 的M/N/K 形状在该实例绑定为 `GemmShape<InstructionShape_::kM, InstructionShape_::kN, LoadInstructionK>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/default_mma_tensor_op.h#L70)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
