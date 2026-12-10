# PORTABLE epilogue · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e28ae29a2876b4"></a> **`::TEST`**。

<a id="type-e28ae29a2876b4-8e07e1"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< WarpShape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementAccumulator, layout::RowMajor >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L88)

<a id="type-e28ae29a2876b4-f66b85"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< WarpShape, Element, LayoutA, Element, LayoutB, ElementAccumulator, layout::RowMajor, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L307)

<a id="type-dde714cdbf4283"></a> **`::TEST`**。

<a id="type-dde714cdbf4283-b155c0"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< WarpShape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L85)

<a id="type-dde714cdbf4283-83adff"></a> 运算类型 `ReductionOp` 在此特化采用 `plus<ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L101)

<a id="type-bebacc78eb94eb"></a> **`::TEST`**。

<a id="type-bebacc78eb94eb-995b8c"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< WarpShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, layout::RowMajor, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L89)

<a id="type-bebacc78eb94eb-9a5634"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapVoltaTensorOp< Shape, WarpShape, kPartitionsK, ElementC, kElementsPerAccess, ElementAccumulator>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L103)

<a id="type-bebacc78eb94eb-338cfd"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueVoltaTensorOp< Shape, WarpMmaTensorOp, kPartitionsK, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L127)

<a id="type-2a6b971f73c60a"></a> **`::TEST`**。

<a id="type-2a6b971f73c60a-b155c0"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< WarpShape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L85)

<a id="type-2a6b971f73c60a-83adff"></a> 运算类型 `ReductionOp` 在此特化采用 `plus<ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L101)

<a id="type-87d3fbf259687a"></a> **`::TEST`**。

<a id="type-87d3fbf259687a-f8d084"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< Shape, WarpMmaSimt, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt.cu#L112)

<a id="type-14ec8b420f318e"></a> **`::TEST`**。

<a id="type-14ec8b420f318e-af9001"></a> 回写路径 `Epilogue` 在此特化采用 `gemm::threadblock::EpilogueWorkspace< Shape, kWarpCount, FragmentC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/epilogue_workspace.cu#L104)

<a id="type-eb216460db4d1c"></a> **`::TEST`**。

<a id="type-eb216460db4d1c-4b6647"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, layout::RowMajor, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/warp/fragment_iterator_volta_tensor_op.cu#L77)

<a id="type-5c93adffad3a11"></a> **`::TEST`**。

<a id="type-5c93adffad3a11-4b6647"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, layout::RowMajor, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/warp/fragment_iterator_volta_tensor_op.cu#L77)

<a id="type-e5827a875ae553"></a> **`::TEST`**。

<a id="type-e5827a875ae553-423c36"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/warp/fragment_iterator_tensor_op.cu#L56)

<a id="type-08693361ef623b"></a> **`::TEST`**。

<a id="type-08693361ef623b-6174fa"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< Shape, WarpMmaTensorOp, kPartitionsK, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L93)

<a id="type-08693361ef623b-b155c0"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< WarpShape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1085)

<a id="type-eef49976eedbba"></a> **`::TEST`**。

<a id="type-eef49976eedbba-6174fa"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueTensorOp< Shape, WarpMmaTensorOp, kPartitionsK, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L93)

<a id="type-eef49976eedbba-b155c0"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< WarpShape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1085)

<a id="type-977577da1abee6"></a> **`::TEST`**。

<a id="type-977577da1abee6-423c36"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< Shape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, layout::RowMajor >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/warp/fragment_iterator_tensor_op.cu#L56)

<a id="type-cd546d97c8e684"></a> **`::TEST`**。

<a id="type-cd546d97c8e684-af9001"></a> 回写路径 `Epilogue` 在此特化采用 `gemm::threadblock::EpilogueWorkspace< Shape, kWarpCount, FragmentC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/epilogue_workspace.cu#L104)

<a id="type-dfc5a8e121de97"></a> **`::TEST`**。

<a id="type-dfc5a8e121de97-8e07e1"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< WarpShape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementAccumulator, layout::RowMajor >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L88)

<a id="type-dfc5a8e121de97-f66b85"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< WarpShape, Element, LayoutA, Element, LayoutB, ElementAccumulator, layout::RowMajor, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_planar_complex.cu#L307)

<a id="type-3c3668913fd824"></a> **`::TEST`**。

<a id="type-3c3668913fd824-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L118)

<a id="type-3c3668913fd824-22261d"></a> 访问器类型与遍历方向 `PredicatedTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< ThreadMap, Element >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L188)

<a id="type-facc7df60b9e3d"></a> **`::TEST`**。

<a id="type-facc7df60b9e3d-f8d084"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueSimt< Shape, WarpMmaSimt, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt.cu#L112)

<a id="type-1badc48ae429c0"></a> **`::TEST`**。

<a id="type-1badc48ae429c0-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L118)

<a id="type-1badc48ae429c0-22261d"></a> 访问器类型与遍历方向 `PredicatedTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< ThreadMap, Element >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L188)

<a id="type-18ec67c63016d3"></a> **`::TEST`**。

<a id="type-18ec67c63016d3-995b8c"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< WarpShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, layout::RowMajor, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L89)

<a id="type-18ec67c63016d3-9a5634"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapVoltaTensorOp< Shape, WarpShape, kPartitionsK, ElementC, kElementsPerAccess, ElementAccumulator>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L103)

<a id="type-18ec67c63016d3-338cfd"></a> 回写路径 `Epilogue` 在此特化采用 `typename epilogue::threadblock::DefaultEpilogueVoltaTensorOp< Shape, WarpMmaTensorOp, kPartitionsK, OutputOp, kElementsPerAccess >::Epilogue`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_volta_tensor_op.cu#L127)

<a id="type-28826b6cbb787e"></a> **`::TEST`**。条件 `编译分支 1，前项的 else 分支`。

<a id="type-28826b6cbb787e-2e112a"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<64, 64>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L141)

<a id="type-28826b6cbb787e-6715d8"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 4, 1, 1, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L155)

<a id="type-28826b6cbb787e-766a07"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileThreadMap< InternalThreadMap, Shape, Iterations, Delta, Count >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L179)

<a id="type-28826b6cbb787e-32a16e"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<64, 128>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L258)

<a id="type-28826b6cbb787e-28b6b1"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 2, 2, 1, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L272)

<a id="type-28826b6cbb787e-f8d536"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<256, 128>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L378)

<a id="type-28826b6cbb787e-7f96ac"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<64, 8>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L495)

<a id="type-28826b6cbb787e-3c5f1f"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 1, 4, 1, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L509)

<a id="type-28826b6cbb787e-e556d4"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<128, 8>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L611)

<a id="type-28826b6cbb787e-c8371c"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 1, 1, 2, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L625)

<a id="type-28826b6cbb787e-2ab696"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<256, 16>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L728)

<a id="type-28826b6cbb787e-f86717"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 1, 2, 2, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L742)

<a id="type-28826b6cbb787e-7b7ed1"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<64, 4>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L912)

<a id="type-28826b6cbb787e-3c5ef4"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 2, 1, 4, 1, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L926)

<a id="type-28826b6cbb787e-1f0039"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<128, 16>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1029)

<a id="type-28826b6cbb787e-c3bab0"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 2, 1, 2, 4, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1043)

<a id="type-8ad02c156cedb9"></a> **`::TEST`**。条件 `编译分支 1，前项的 else 分支`。

<a id="type-8ad02c156cedb9-2e112a"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<64, 64>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L141)

<a id="type-8ad02c156cedb9-6715d8"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 4, 1, 1, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L155)

<a id="type-8ad02c156cedb9-766a07"></a> 线程到元素的映射 `ThreadMap` 在此特化采用 `epilogue::threadblock::OutputTileThreadMap< InternalThreadMap, Shape, Iterations, Delta, Count >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L179)

<a id="type-8ad02c156cedb9-32a16e"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<64, 128>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L258)

<a id="type-8ad02c156cedb9-28b6b1"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 2, 2, 1, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L272)

<a id="type-8ad02c156cedb9-f8d536"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<256, 128>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L378)

<a id="type-8ad02c156cedb9-7f96ac"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<64, 8>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L495)

<a id="type-8ad02c156cedb9-3c5f1f"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 1, 4, 1, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L509)

<a id="type-8ad02c156cedb9-e556d4"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<128, 8>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L611)

<a id="type-8ad02c156cedb9-c8371c"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 1, 1, 2, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L625)

<a id="type-8ad02c156cedb9-2ab696"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<256, 16>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L728)

<a id="type-8ad02c156cedb9-f86717"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 1, 1, 2, 2, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L742)

<a id="type-8ad02c156cedb9-7b7ed1"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<64, 4>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L912)

<a id="type-8ad02c156cedb9-3c5ef4"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 2, 1, 4, 1, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L926)

<a id="type-8ad02c156cedb9-1f0039"></a> 线程到元素的映射 `InternalThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<128, 16>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1029)

<a id="type-8ad02c156cedb9-c3bab0"></a> 迭代计数配置 `Iterations` 在此特化采用 `epilogue::threadblock::OutputTileShape< 2, 1, 2, 4, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/predicated_tile_iterator.cu#L1043)

<a id="type-3fa73e214c93ee"></a> **`::TEST`**。条件 `编译分支 CUTLASS_ARCH_WMMA_SM70_ENABLED`。

<a id="type-3fa73e214c93ee-721927"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaTensorOpWmma< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/warp/fragment_iterator_wmma_tensor_op.cu#L86)

<a id="type-b16005dc1ee88a"></a> **`::TEST`**。条件 `编译分支 CUTLASS_ARCH_WMMA_SM70_ENABLED`。

<a id="type-b16005dc1ee88a-721927"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaTensorOpWmma< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/warp/fragment_iterator_wmma_tensor_op.cu#L86)

<a id="type-18ea01f76f520e"></a> **`::TEST`**。条件 `编译分支 ENABLE_BLOCKED_TESTS`。

<a id="type-18ea01f76f520e-b155c0"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< WarpShape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L427)

<a id="type-18ea01f76f520e-83adff"></a> 运算类型 `ReductionOp` 在此特化采用 `plus<ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L443)

<a id="type-b0b11f2ae5f062"></a> **`::TEST`**。条件 `编译分支 ENABLE_BLOCKED_TESTS`。

<a id="type-b0b11f2ae5f062-b155c0"></a> MMA warp 级运算 `WarpMmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOp< WarpShape, InstructionShape, Element, LayoutA, Element, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L427)

<a id="type-b0b11f2ae5f062-83adff"></a> 运算类型 `ReductionOp` 在此特化采用 `plus<ElementAccumulator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_with_reduction_tensor_op.cu#L443)

<a id="type-aed9002e54ac2c"></a> **`::apply_output_operator_`**。

<a id="type-aed9002e54ac2c-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L799)

<a id="type-36d0ab02f9ba79"></a> **`::apply_output_operator_`**。

<a id="type-36d0ab02f9ba79-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L799)

<a id="type-60a8c41ceadf89"></a> **`::apply_output_operator_`**。

<a id="type-60a8c41ceadf89-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L798)

<a id="type-b6ca5029293424"></a> **`::apply_output_operator_`**。

<a id="type-b6ca5029293424-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L798)

<a id="type-8d629839a89bbd"></a> **`::apply_output_operator_source_not_needed_`**。

<a id="type-8d629839a89bbd-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L842)

<a id="type-97055584f99b70"></a> **`::apply_output_operator_source_not_needed_`**。

<a id="type-97055584f99b70-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L842)

<a id="type-6b062c49b20d15"></a> **`::apply_output_operator_source_not_needed_`**。

<a id="type-6b062c49b20d15-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L841)

<a id="type-0a36d11fd95ff1"></a> **`::apply_output_operator_source_not_needed_`**。

<a id="type-0a36d11fd95ff1-910a02"></a> 单次访问类型 `AccessTypeBroadcast` 在此特化采用 `Array<ElementCompute, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_with_broadcast.h#L841)

<a id="type-3faf307a7fecfe"></a> **`::args_from_options`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3faf307a7fecfe-8a6439"></a> 元素或操作数表示 `ElementSFA` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L129)

<a id="type-3faf307a7fecfe-1173ef"></a> 元素或操作数表示 `ElementSFB` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L130)

<a id="type-3faf307a7fecfe-b1f81b"></a> 缩放表示 `Sm100BlkScaledConfig` 随 `T::Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/epilogue-fusion/full/nvfp4_scaled_mm_kernels.cu#L136)

<a id="type-081fee57ac8d21"></a> **`::compute_source_not_needed_`**。

<a id="type-081fee57ac8d21-748b2c"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, kAccumBlockN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L293)

<a id="type-081fee57ac8d21-f352ae"></a> 每线程片段类型 `AccumulatorFragmentType` 在此特化采用 `Array<ElementAccumulator, OutputOp::kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L296)

<a id="type-18d8e52ede00d9"></a> **`::compute_source_not_needed_`**。

<a id="type-18d8e52ede00d9-748b2c"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, kAccumBlockN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L293)

<a id="type-18d8e52ede00d9-f352ae"></a> 每线程片段类型 `AccumulatorFragmentType` 在此特化采用 `Array<ElementAccumulator, OutputOp::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L296)

<a id="type-a303e79615a030"></a> **`::compute_source_not_needed_`**。

<a id="type-a303e79615a030-748b2c"></a> 单次访问类型 `AccumulatorAccessType` 在此特化采用 `Array<ElementAccumulator, kAccumBlockN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L293)

<a id="type-a303e79615a030-f352ae"></a> 每线程片段类型 `AccumulatorFragmentType` 在此特化采用 `Array<ElementAccumulator, OutputOp::kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/epilogue_direct_store.h#L296)

<a id="type-5a6d6fa8850158"></a> **`::load_with_pointer_offset`**。

<a id="type-5a6d6fa8850158-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L742)

<a id="type-448948064694d1"></a> **`::load_with_pointer_offset`**。

<a id="type-448948064694d1-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L742)

<a id="type-8a8b5d44670ae8"></a> **`::load_with_pointer_offset`**。

<a id="type-8a8b5d44670ae8-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L742)

<a id="type-d4a774dcbe265c"></a> **`::store_with_pointer_offset`**。

<a id="type-d4a774dcbe265c-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L710)

<a id="type-dc3659078bd2da"></a> **`::store_with_pointer_offset`**。

<a id="type-dc3659078bd2da-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L710)

<a id="type-a37f45e7ec004d"></a> **`::store_with_pointer_offset`**。

<a id="type-a37f45e7ec004d-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L710)

<a id="type-87600e088bb7e4"></a> **`::store_with_pointer_offset`**。条件 `编译分支 CUTLASS_SIMT_EPILOGUE_USE_SCALAR_STORES`。

<a id="type-87600e088bb7e4-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_simt.h#L199)

<a id="type-d86edb2b517532"></a> **`::store_with_pointer_offset`**。条件 `编译分支 CUTLASS_SIMT_EPILOGUE_USE_SCALAR_STORES`。

<a id="type-d86edb2b517532-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_simt.h#L199)

<a id="type-01fcb8472e1905"></a> **`::store_with_pointer_offset`**。条件 `编译分支 CUTLASS_SIMT_EPILOGUE_USE_SCALAR_STORES`。

<a id="type-01fcb8472e1905-ca691a"></a> 标量转换 `ScalarAccessType` 在此特化采用 `AlignedArray<Element, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_simt.h#L199)

<a id="type-f0c89663b7aad5"></a> **`ApplyLogSumExp`**。

<a id="type-f0c89663b7aad5-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_thread_apply_logsumexp.h#L118)

<a id="type-f0c89663b7aad5-55dc4b"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `FragmentLSE`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/epilogue/epilogue_thread_apply_logsumexp.h#L121)

<a id="type-364fe6e71852a9"></a> **`ApplyLogSumExp`**。

<a id="type-364fe6e71852a9-374873"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kElementsPerAccess>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_thread_apply_logsumexp.h#L118)

<a id="type-364fe6e71852a9-55dc4b"></a> 每线程片段类型 `FragmentScaleBias` 在此特化采用 `FragmentLSE`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/epilogue/epilogue_thread_apply_logsumexp.h#L121)

<a id="type-323a85742924e6"></a> **`ConvOutputIteratorParameter`**。

<a id="type-323a85742924e6-1228d0"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `typename layout::TensorNCxHWx<InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L202)

<a id="type-323a85742924e6-a3dcfc"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `typename layout::TensorNCxHWx<InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L203)

<a id="type-dc6ae99b2e5b3b"></a> **`ConvOutputIteratorParameter`**。

<a id="type-dc6ae99b2e5b3b-1228d0"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `typename layout::TensorNCxHWx<InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L102)

<a id="type-dc6ae99b2e5b3b-a3dcfc"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `typename layout::TensorNCxHWx<InterleavedK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L103)

<a id="type-9b1186a9d94980"></a> **`ConvOutputIteratorParameter`**。

<a id="type-9b1186a9d94980-1228d0"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `typename layout::TensorNCxHWx<InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L202)

<a id="type-9b1186a9d94980-a3dcfc"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `typename layout::TensorNCxHWx<InterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L203)

<a id="type-34c5acece72db6"></a> **`ConvOutputIteratorParameter<layout::TensorNDHWC, layout::TensorNDHWC, TensorRef_, conv::Operator::kDeconv, ConvProblemSize_>`**。

<a id="type-34c5acece72db6-a33bc2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L168)

<a id="type-34c5acece72db6-c4e9f1"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L169)

<a id="type-34c5acece72db6-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L170)

<a id="type-c92fc5fffe8797"></a> **`ConvOutputIteratorParameter<layout::TensorNDHWC, layout::TensorNDHWC, TensorRef_, conv::Operator::kDeconv, ConvProblemSize_>`**。

<a id="type-c92fc5fffe8797-a33bc2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L168)

<a id="type-c92fc5fffe8797-c4e9f1"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L169)

<a id="type-c92fc5fffe8797-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L170)

<a id="type-270fe5923f3f8b"></a> **`ConvOutputIteratorParameter<layout::TensorNDHWC, layout::TensorNDHWC, TensorRef_, conv::Operator::kFprop, ConvProblemSize_>`**。

<a id="type-270fe5923f3f8b-a33bc2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L142)

<a id="type-270fe5923f3f8b-c4e9f1"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L143)

<a id="type-270fe5923f3f8b-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L144)

<a id="type-ee24cabeac7b2f"></a> **`ConvOutputIteratorParameter<layout::TensorNDHWC, layout::TensorNDHWC, TensorRef_, conv::Operator::kFprop, ConvProblemSize_>`**。

<a id="type-ee24cabeac7b2f-a33bc2"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L142)

<a id="type-ee24cabeac7b2f-c4e9f1"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `layout::TensorNDHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L143)

<a id="type-ee24cabeac7b2f-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L144)

<a id="type-a3391b12fef5d0"></a> **`ConvOutputIteratorParameter<layout::TensorNHWC, layout::TensorNHWC, TensorRef_, conv::Operator::kDeconv, ConvProblemSize_>`**。

<a id="type-a3391b12fef5d0-39691c"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L116)

<a id="type-a3391b12fef5d0-9d1c0d"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L117)

<a id="type-a3391b12fef5d0-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L118)

<a id="type-8013824acbd8e9"></a> **`ConvOutputIteratorParameter<layout::TensorNHWC, layout::TensorNHWC, TensorRef_, conv::Operator::kDeconv, ConvProblemSize_>`**。

<a id="type-8013824acbd8e9-39691c"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L116)

<a id="type-8013824acbd8e9-9d1c0d"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L117)

<a id="type-8013824acbd8e9-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L118)

<a id="type-4ad912fb4ff150"></a> **`ConvOutputIteratorParameter<layout::TensorNHWC, layout::TensorNHWC, TensorRef_, conv::Operator::kFprop, ConvProblemSize_>`**。

<a id="type-4ad912fb4ff150-39691c"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L90)

<a id="type-4ad912fb4ff150-9d1c0d"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L91)

<a id="type-4ad912fb4ff150-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L92)

<a id="type-1aa3cf9ed72fdb"></a> **`ConvOutputIteratorParameter<layout::TensorNHWC, layout::TensorNHWC, TensorRef_, conv::Operator::kFprop, ConvProblemSize_>`**。

<a id="type-1aa3cf9ed72fdb-39691c"></a> 坐标到存储偏移的映射 `TensorLayout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L90)

<a id="type-1aa3cf9ed72fdb-9d1c0d"></a> 坐标到存储偏移的映射 `OutputIteratorLayout` 在此特化采用 `layout::TensorNHWC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L91)

<a id="type-1aa3cf9ed72fdb-24c74c"></a> 坐标到存储偏移的映射 `MappedLayout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/output_iterator_parameter.h#L92)

<a id="type-1fb53a390d59aa"></a> **`Convert`**。

<a id="type-1fb53a390d59aa-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/thread/conversion_op.h#L70)

<a id="type-0d9094cc14cde4"></a> **`Convert`**。

<a id="type-0d9094cc14cde4-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/thread/conversion_op.h#L69)

<a id="type-61b5f756ad779d"></a> **`Convert`**。

<a id="type-61b5f756ad779d-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/thread/conversion_op.h#L70)

<a id="type-1708dbf2293d32"></a> **`Convert`**。

<a id="type-1708dbf2293d32-c936a2"></a> 每线程片段类型 `FragmentAccumulator` 在此特化采用 `Array<ElementAccumulator, kCount>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/thread/conversion_op.h#L69)

<a id="type-df847a821d0ff0"></a> **`DefaultDirectConvEpilogueSimt`**。

<a id="type-df847a821d0ff0-40f220"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L369)

<a id="type-df847a821d0ff0-df9e76"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<ThreadBlockOutputShape::kC, ThreadBlockOutputShape::kNHW>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L382)

<a id="type-df847a821d0ff0-96d830"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorDirectConv< OutputTileThreadMap, ElementOutput, ThreadOutputShape, ThreadBlockOutputShape >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L389)

<a id="type-df847a821d0ff0-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L396)

<a id="type-2ce9219a25cb03"></a> **`DefaultDirectConvEpilogueSimt`**。

<a id="type-2ce9219a25cb03-40f220"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L348)

<a id="type-2ce9219a25cb03-df9e76"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<ThreadBlockOutputShape::kC, ThreadBlockOutputShape::kNHW>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L361)

<a id="type-2ce9219a25cb03-96d830"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorDirectConv< OutputTileThreadMap, ElementOutput, ThreadOutputShape, ThreadBlockOutputShape >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L368)

<a id="type-2ce9219a25cb03-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L375)

<a id="type-db88c8769fbd7d"></a> **`DefaultDirectConvEpilogueSimt`**。

<a id="type-db88c8769fbd7d-40f220"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L369)

<a id="type-db88c8769fbd7d-df9e76"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<ThreadBlockOutputShape::kC, ThreadBlockOutputShape::kNHW>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L382)

<a id="type-db88c8769fbd7d-96d830"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorDirectConv< OutputTileThreadMap, ElementOutput, ThreadOutputShape, ThreadBlockOutputShape >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L389)

<a id="type-db88c8769fbd7d-1ddab6"></a> 每线程片段类型 `AccumulatorFragmentIterator` 在此特化采用 `epilogue::warp::FragmentIteratorSimt< typename WarpMmaSimt::Shape, typename WarpMmaSimt::ThreadMma, layout::RowMajor, typename WarpMmaSimt::Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_simt.h#L396)

<a id="type-e110dcfa4015c4"></a> **`DefaultEpilogue`**。

<a id="type-e110dcfa4015c4-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L75)

<a id="type-e110dcfa4015c4-995bcd"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>, ElementD, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L81)

<a id="type-e110dcfa4015c4-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L83)

<a id="type-e110dcfa4015c4-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L84)

<a id="type-e110dcfa4015c4-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L87)

<a id="type-e110dcfa4015c4-9e5b4a"></a> 张量存储类型 `TensorStorage` 在此特化采用 `SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/default_epilogue.hpp#L94)

<a id="type-8e91e5c64b9855"></a> **`DefaultEpilogue`**。

<a id="type-8e91e5c64b9855-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L76)

<a id="type-8e91e5c64b9855-995bcd"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>, ElementD, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L82)

<a id="type-8e91e5c64b9855-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L84)

<a id="type-8e91e5c64b9855-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L85)

<a id="type-8e91e5c64b9855-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L88)

<a id="type-8e91e5c64b9855-9e5b4a"></a> 张量存储类型 `TensorStorage` 在此特化采用 `SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue.hpp#L95)

<a id="type-9656c7c11c3fb9"></a> **`DefaultEpilogue`**。

<a id="type-9656c7c11c3fb9-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L73)

<a id="type-9656c7c11c3fb9-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L79)

<a id="type-9656c7c11c3fb9-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L80)

<a id="type-9656c7c11c3fb9-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/default_epilogue.hpp#L83)

<a id="type-f780d012255281"></a> **`DefaultEpilogue`**。

<a id="type-f780d012255281-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L76)

<a id="type-f780d012255281-995bcd"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>, ElementD, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L82)

<a id="type-f780d012255281-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L84)

<a id="type-f780d012255281-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L85)

<a id="type-f780d012255281-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L88)

<a id="type-f780d012255281-9e5b4a"></a> 张量存储类型 `TensorStorage` 在此特化采用 `SharedStorage`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue.hpp#L95)

<a id="type-4320ac5492a667"></a> **`DefaultEpilogueArray`**。

<a id="type-4320ac5492a667-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L76)

<a id="type-4320ac5492a667-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L79)

<a id="type-4320ac5492a667-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L82)

<a id="type-4320ac5492a667-995bcd"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>, ElementD, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L84)

<a id="type-4320ac5492a667-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L86)

<a id="type-4320ac5492a667-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L87)

<a id="type-4320ac5492a667-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L90)

<a id="type-6073134f1c60cb"></a> **`DefaultEpilogueArray`**。

<a id="type-6073134f1c60cb-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L76)

<a id="type-6073134f1c60cb-cdafa5"></a> 坐标步长 `InternalStrideC` 在此特化采用 `remove_pointer_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L79)

<a id="type-6073134f1c60cb-68517f"></a> 坐标步长 `InternalStrideD` 在此特化采用 `remove_pointer_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L82)

<a id="type-6073134f1c60cb-995bcd"></a> 元素或操作数表示 `GmemElementC` 在此特化采用 `conditional_t<is_void_v<ElementC>, ElementD, ElementC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L84)

<a id="type-6073134f1c60cb-7fc331"></a> 全局搬运的 tile 映射 `GmemTiledCopyC` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L86)

<a id="type-6073134f1c60cb-5ea813"></a> 全局搬运的 tile 映射 `GmemTiledCopyD` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L87)

<a id="type-6073134f1c60cb-355cc2"></a> 对齐要求 `AlignmentType` 在此特化采用 `typename uint_bit<sizeof_bits<ElementOutput>::value * kOutputAlignment>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/default_epilogue_array.hpp#L90)

<a id="type-5c35c099e3741f"></a> **`DefaultEpilogueComplexTensorOp`**。

<a id="type-5c35c099e3741f-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L111)

<a id="type-5c35c099e3741f-78f4b1"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L119)

<a id="type-5c35c099e3741f-ff030a"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< typename WarpMmaTensorOp::Shape, typename WarpMmaTensorOp::Policy::Operator::Shape, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L132)

<a id="type-cddc19e088fa1a"></a> **`DefaultEpilogueComplexTensorOp`**。

<a id="type-cddc19e088fa1a-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L111)

<a id="type-cddc19e088fa1a-78f4b1"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L119)

<a id="type-cddc19e088fa1a-ff030a"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< typename WarpMmaTensorOp::Shape, typename WarpMmaTensorOp::Policy::Operator::Shape, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L132)

<a id="type-adcfc3bc26472f"></a> **`DefaultEpilogueComplexTensorOp`**。

<a id="type-adcfc3bc26472f-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L111)

<a id="type-adcfc3bc26472f-78f4b1"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIterator< OutputTileThreadMap, ElementOutput >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L119)

<a id="type-adcfc3bc26472f-ff030a"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< typename WarpMmaTensorOp::Shape, typename WarpMmaTensorOp::Policy::Operator::Shape, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op.h#L132)

<a id="type-f42dbe62200507"></a> **`DefaultEpilogueComplexTensorOpBlas3`**。

<a id="type-f42dbe62200507-db99b3"></a> 线程到元素的映射 `OutputTileThreadMap` 在此特化采用 `typename epilogue::threadblock::DefaultThreadMapTensorOp< Shape, typename WarpMmaTensorOp::Shape, kPartitionsK, ElementOutput, kElementsPerAccess >::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L115)

<a id="type-f42dbe62200507-879b27"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput , kBlasMode >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L123)

<a id="type-f42dbe62200507-ff030a"></a> 访问器类型与遍历方向 `WarpTileIterator` 在此特化采用 `epilogue::warp::TileIteratorTensorOp< typename WarpMmaTensorOp::Shape, typename WarpMmaTensorOp::Policy::Operator::Shape, ElementAccumulator, LayoutC >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L137)

<a id="type-f42dbe62200507-5ba697"></a> 访问器类型与遍历方向 `OutputTileIterator` 在此特化采用 `epilogue::threadblock::PredicatedTileIteratorBlas3< OutputTileThreadMap, ElementOutput, kBlasMode >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/default_epilogue_complex_tensor_op_blas3.h#L213)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
