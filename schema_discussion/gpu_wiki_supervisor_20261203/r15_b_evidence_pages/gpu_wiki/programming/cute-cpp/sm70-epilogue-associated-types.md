# SM70 epilogue · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-965db142b39b6f"></a> **`::TEST`**。条件 `编译分支 CUTLASS_ARCH_WMMA_SM70_ENABLED`。

<a id="type-965db142b39b6f-dee586"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOpWmma< WarpShape, InstructionShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L80)

<a id="type-965db142b39b6f-c9ee7e"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueWmmaTensorOp< Shape, WarpMmaTensorOp, kPartitionsK, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L105)

<a id="type-451652776e9db6"></a> **`::TEST`**。条件 `编译分支 CUTLASS_ARCH_WMMA_SM70_ENABLED`。

<a id="type-451652776e9db6-dee586"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOpWmma< WarpShape, InstructionShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L80)

<a id="type-451652776e9db6-c9ee7e"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueWmmaTensorOp< Shape, WarpMmaTensorOp, kPartitionsK, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L105)

<a id="type-03e68cba37d499"></a> **`Arguments`**。

<a id="type-03e68cba37d499-995c1a"></a> 坐标步长 `StrideBias` 在此特化采用 `decltype(thread.dBias)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L161)

<a id="type-4fd9ef58196ff7"></a> **`Arguments`**。

<a id="type-4fd9ef58196ff7-995c1a"></a> 坐标步长 `StrideBias` 在此特化采用 `decltype(thread.dBias)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L161)

<a id="type-c3b591df88a192"></a> **`Arguments`**。

<a id="type-c3b591df88a192-995c1a"></a> 坐标步长 `StrideBias` 在此特化采用 `decltype(thread.dBias)`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L161)

<a id="type-45ec695789d867"></a> **`Epilogue`**。

<a id="type-45ec695789d867-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L107)

<a id="type-45ec695789d867-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L119)

<a id="type-45ec695789d867-d72656"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyAtomR2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L120)

<a id="type-45ec695789d867-9356e1"></a> 坐标步长 `StrideBias` 在此特化采用 `conditional_t<detail::is_m_major<StrideD>(), Stride<_1,_0,int64_t>, Stride<_0,_1,int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L123)

<a id="type-a4388a7356f307"></a> **`Epilogue`**。

<a id="type-a4388a7356f307-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L86)

<a id="type-a4388a7356f307-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L90)

<a id="type-a4388a7356f307-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L93)

<a id="type-a4388a7356f307-385252"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `TiledCopyS2R`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L100)

<a id="type-a4388a7356f307-285f3b"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `TiledCopyS2R`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L101)

<a id="type-a4388a7356f307-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L105)

<a id="type-9e0f8068315db2"></a> **`Epilogue`**。

<a id="type-9e0f8068315db2-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L107)

<a id="type-9e0f8068315db2-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L119)

<a id="type-9e0f8068315db2-d72656"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyAtomR2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L120)

<a id="type-9e0f8068315db2-9356e1"></a> 坐标步长 `StrideBias` 在此特化采用 `conditional_t<detail::is_m_major<StrideD>(), Stride<_1,_0,int64_t>, Stride<_0,_1,int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L123)

<a id="type-4314c60f63f0af"></a> **`Epilogue`**。

<a id="type-4314c60f63f0af-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L75)

<a id="type-4314c60f63f0af-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L89)

<a id="type-a7900aad344b4f"></a> **`Epilogue`**。

<a id="type-a7900aad344b4f-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L107)

<a id="type-a7900aad344b4f-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L119)

<a id="type-a7900aad344b4f-d72656"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `CopyAtomR2G`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L120)

<a id="type-a7900aad344b4f-9356e1"></a> 坐标步长 `StrideBias` 在此特化采用 `conditional_t<detail::is_m_major<StrideD>(), Stride<_1,_0,int64_t>, Stride<_0,_1,int64_t>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L123)

<a id="type-ea08c3cfbcd0de"></a> **`Epilogue`**。

<a id="type-ea08c3cfbcd0de-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L86)

<a id="type-ea08c3cfbcd0de-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L90)

<a id="type-ea08c3cfbcd0de-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L93)

<a id="type-ea08c3cfbcd0de-385252"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 `TiledCopyS2R`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L100)

<a id="type-ea08c3cfbcd0de-285f3b"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 `TiledCopyS2R`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L101)

<a id="type-ea08c3cfbcd0de-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L105)

[返回SM70 epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-0c2d3ff60)
