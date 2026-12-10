# SM80 gemm · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-d1957829a26543"></a> **`DefaultMmaCore`**。

<a id="type-d1957829a26543-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L120)

<a id="type-d1957829a26543-81c1bd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L148)

<a id="type-d1957829a26543-9b7958"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L150)

<a id="type-d1957829a26543-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L192)

<a id="type-d1957829a26543-827ce8"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L270)

<a id="type-d1957829a26543-26093a"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L382)

<a id="type-d1957829a26543-65a968"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, Crosswise_A>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1306)

<a id="type-d1957829a26543-b15896"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, Crosswise_B>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1312)

<a id="type-d1957829a26543-8b603e"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1446)

<a id="type-d1957829a26543-d6c565"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1450)

<a id="type-d1957829a26543-4f2791"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1876)

<a id="type-d1957829a26543-d2cb61"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kInterleavedK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1880)

<a id="type-d1957829a26543-75af2d"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapA, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1894)

<a id="type-d1957829a26543-e38cdc"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMap< IteratorThreadMapB, layout::PitchLinearShape<kWarpThreadArrangementContiguous, kWarpThreadArrangementStrided>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L1911)

<a id="type-d1957829a26543-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2009)

<a id="type-d1957829a26543-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2012)

<a id="type-d1957829a26543-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2020)

<a id="type-d1957829a26543-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2032)

<a id="type-d1957829a26543-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2039)

<a id="type-d1957829a26543-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2067)

<a id="type-d1957829a26543-e065c2"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2077)

<a id="type-d1957829a26543-abaefd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2089)

<a id="type-d1957829a26543-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2190)

<a id="type-d1957829a26543-f1bfbf"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2240)

<a id="type-d1957829a26543-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2329)

<a id="type-d1957829a26543-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2336)

<a id="type-d1957829a26543-92b694"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2401)

<a id="type-d1957829a26543-913b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/threadblock/default_mma_core_sm80.h#L2558)

<a id="type-2ab39b91ca77b9"></a> **`DefaultMmaTensorOp`**。

<a id="type-2ab39b91ca77b9-e33f1a"></a> 元素或操作数表示 `ElementOperand` 在此特化采用 `typename platform::conditional<(sizeof(ElementA) > sizeof(ElementB)), ElementA, ElementB>::type`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L271)

<a id="type-2ab39b91ca77b9-bd2c8b"></a> 元素或操作数表示 `MmaElementA` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L275)

<a id="type-2ab39b91ca77b9-8a6cec"></a> 元素或操作数表示 `MmaElementB` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L276)

<a id="type-2ab39b91ca77b9-9b1d9e"></a> 元素或操作数表示 `MmaElementC` 在此特化采用 `ElementC`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L277)

<a id="type-a4aedaf84ecd95"></a> **`DefaultMmaTensorOp`**。

<a id="type-a4aedaf84ecd95-c7508b"></a> 元素或操作数表示 `ElementOperand` 在此特化采用 `typename platform::conditional<(sizeof_bits<ElementA>::value > sizeof_bits<ElementB>::value), ElementA, ElementB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L271)

<a id="type-a4aedaf84ecd95-469273"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L275)

<a id="type-a4aedaf84ecd95-bf8259"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L276)

<a id="type-a4aedaf84ecd95-9b1d9e"></a> 元素或操作数表示 `MmaElementC` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L277)

<a id="type-a4aedaf84ecd95-bd2c8b"></a> 元素或操作数表示 `MmaElementA` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L343)

<a id="type-a4aedaf84ecd95-8a6cec"></a> 元素或操作数表示 `MmaElementB` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L344)

<a id="type-56e1131b9c8e09"></a> **`DefaultMmaTensorOp`**。

<a id="type-56e1131b9c8e09-c7508b"></a> 元素或操作数表示 `ElementOperand` 在此特化采用 `typename platform::conditional<(sizeof_bits<ElementA>::value > sizeof_bits<ElementB>::value), ElementA, ElementB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L271)

<a id="type-56e1131b9c8e09-469273"></a> 元素或操作数表示 `ElementAMma` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L275)

<a id="type-56e1131b9c8e09-bf8259"></a> 元素或操作数表示 `ElementBMma` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L276)

<a id="type-56e1131b9c8e09-9b1d9e"></a> 元素或操作数表示 `MmaElementC` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L277)

<a id="type-56e1131b9c8e09-bd2c8b"></a> 元素或操作数表示 `MmaElementA` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L343)

<a id="type-56e1131b9c8e09-8a6cec"></a> 元素或操作数表示 `MmaElementB` 在此特化采用 `ElementOperand`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_tensor_op_sm80.h#L344)

<a id="type-c91b9ad2a814df"></a> **`DefaultMultistageMmaComplexCore`**。

<a id="type-c91b9ad2a814df-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L128)

<a id="type-c91b9ad2a814df-b1a5a5"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L153)

<a id="type-c91b9ad2a814df-f7efd3"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L155)

<a id="type-c91b9ad2a814df-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L197)

<a id="type-c91b9ad2a814df-a96b88"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L285)

<a id="type-c91b9ad2a814df-ba1fcd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L417)

<a id="type-c91b9ad2a814df-81c1bd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L679)

<a id="type-c91b9ad2a814df-9b7958"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L681)

<a id="type-c91b9ad2a814df-827ce8"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L811)

<a id="type-c91b9ad2a814df-26093a"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L940)

<a id="type-c91b9ad2a814df-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1207)

<a id="type-c91b9ad2a814df-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1209)

<a id="type-c91b9ad2a814df-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1216)

<a id="type-c91b9ad2a814df-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1228)

<a id="type-c91b9ad2a814df-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1235)

<a id="type-c91b9ad2a814df-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1259)

<a id="type-c91b9ad2a814df-5f978b"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy, 1, kTransformA, kTransformB >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1269)

<a id="type-c91b9ad2a814df-abaefd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1284)

<a id="type-c91b9ad2a814df-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1398)

<a id="type-c91b9ad2a814df-f1bfbf"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1451)

<a id="type-c91b9ad2a814df-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1553)

<a id="type-c91b9ad2a814df-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1560)

<a id="type-c91b9ad2a814df-92b694"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1624)

<a id="type-c91b9ad2a814df-913b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1794)

<a id="type-211c77d7f4378c"></a> **`DefaultMultistageMmaComplexCore`**。

<a id="type-211c77d7f4378c-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L128)

<a id="type-211c77d7f4378c-b1a5a5"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L153)

<a id="type-211c77d7f4378c-f7efd3"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L155)

<a id="type-211c77d7f4378c-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L197)

<a id="type-211c77d7f4378c-a96b88"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L285)

<a id="type-211c77d7f4378c-ba1fcd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L417)

<a id="type-211c77d7f4378c-81c1bd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L679)

<a id="type-211c77d7f4378c-9b7958"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L681)

<a id="type-211c77d7f4378c-827ce8"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L811)

<a id="type-211c77d7f4378c-26093a"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L940)

<a id="type-211c77d7f4378c-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1207)

<a id="type-211c77d7f4378c-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1209)

<a id="type-211c77d7f4378c-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1216)

<a id="type-211c77d7f4378c-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1228)

<a id="type-211c77d7f4378c-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1235)

<a id="type-211c77d7f4378c-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1259)

<a id="type-211c77d7f4378c-5f978b"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy, 1, kTransformA, kTransformB >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1269)

<a id="type-211c77d7f4378c-abaefd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1284)

<a id="type-211c77d7f4378c-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1398)

<a id="type-211c77d7f4378c-f1bfbf"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1451)

<a id="type-211c77d7f4378c-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1553)

<a id="type-211c77d7f4378c-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1560)

<a id="type-211c77d7f4378c-92b694"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1624)

<a id="type-211c77d7f4378c-913b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1794)

<a id="type-fd17f4c7dbafb5"></a> **`DefaultMultistageMmaComplexCore`**。

<a id="type-fd17f4c7dbafb5-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L128)

<a id="type-fd17f4c7dbafb5-b1a5a5"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L153)

<a id="type-fd17f4c7dbafb5-f7efd3"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L155)

<a id="type-fd17f4c7dbafb5-995b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L197)

<a id="type-fd17f4c7dbafb5-a96b88"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L285)

<a id="type-fd17f4c7dbafb5-ba1fcd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L417)

<a id="type-fd17f4c7dbafb5-81c1bd"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L679)

<a id="type-fd17f4c7dbafb5-9b7958"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L681)

<a id="type-fd17f4c7dbafb5-827ce8"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L811)

<a id="type-fd17f4c7dbafb5-26093a"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L940)

<a id="type-fd17f4c7dbafb5-389294"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1207)

<a id="type-fd17f4c7dbafb5-11166a"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1209)

<a id="type-fd17f4c7dbafb5-54b3e9"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kM, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1216)

<a id="type-fd17f4c7dbafb5-27bf24"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kN>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1228)

<a id="type-fd17f4c7dbafb5-ba7baa"></a> 线程到元素的映射 `SmemThreadMapB` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1235)

<a id="type-fd17f4c7dbafb5-e554db"></a> `LaneMmaShape` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape< LaneM, LaneN, 1>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1259)

<a id="type-fd17f4c7dbafb5-5f978b"></a> 矩阵乘加路径 `MmaWarpSimt` 在此特化采用 `gemm::warp::MmaSimt< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy, 1, kTransformA, kTransformB >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1269)

<a id="type-fd17f4c7dbafb5-abaefd"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1284)

<a id="type-fd17f4c7dbafb5-f97adc"></a> 线程到元素的映射 `IteratorThreadMapB` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kN, Shape::kK>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1398)

<a id="type-fd17f4c7dbafb5-f1bfbf"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1451)

<a id="type-fd17f4c7dbafb5-12b5e2"></a> 线程到元素的映射 `IteratorThreadMapA` 在此特化采用 `transform::PitchLinearStripminedThreadMap< layout::PitchLinearShape<Shape::kK, Shape::kM>, kThreads, kElementsPerAccess >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1553)

<a id="type-fd17f4c7dbafb5-e7c222"></a> 线程到元素的映射 `SmemThreadMapA` 在此特化采用 `transform::TransposePitchLinearThreadMapSimt<IteratorThreadMapA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1560)

<a id="type-fd17f4c7dbafb5-92b694"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, Shape::kK / 32>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1624)

<a id="type-fd17f4c7dbafb5-913b91"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaWarpSimt, MatrixShape<Shape::kK / 32, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_multistage_mma_complex_core_sm80.h#L1794)

<a id="type-ebe4f8a28ea6e6"></a> **`DefaultSparseMmaCore`**。

<a id="type-ebe4f8a28ea6e6-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L173)

<a id="type-ebe4f8a28ea6e6-9976db"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, int(128 / sizeof(ElementA))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L198)

<a id="type-ebe4f8a28ea6e6-dee020"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, int(128 / sizeof(ElementB))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L202)

<a id="type-ebe4f8a28ea6e6-da30e2"></a> 全局内存映射 `GmemLayoutE` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedE>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L250)

<a id="type-ebe4f8a28ea6e6-34ceaa"></a> 共享内存映射 `SmemLayoutE` 随 `MmaTensorOp` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L253)

<a id="type-ebe4f8a28ea6e6-44e181"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `SparseMmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L281)

<a id="type-ebe4f8a28ea6e6-9ff503"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK / kSparse>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L383)

<a id="type-ebe4f8a28ea6e6-ebcc7f"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kCrosswiseB>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L387)

<a id="type-b04b501c083a02"></a> **`DefaultSparseMmaCore`**。

<a id="type-b04b501c083a02-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L173)

<a id="type-b04b501c083a02-65a968"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, Crosswise_A>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L213)

<a id="type-b04b501c083a02-b15896"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, Crosswise_B>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L220)

<a id="type-b04b501c083a02-da30e2"></a> 全局内存映射 `GmemLayoutE` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L270)

<a id="type-b04b501c083a02-34ceaa"></a> 共享内存映射 `SmemLayoutE` 随 `MmaTensorOp` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L273)

<a id="type-b04b501c083a02-44e181"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `SparseMmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L301)

<a id="type-b04b501c083a02-9ff503"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK / kSparse>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L403)

<a id="type-b04b501c083a02-ebcc7f"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kCrosswiseB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L407)

<a id="type-9fb616684cef6b"></a> **`DefaultSparseMmaCore`**。

<a id="type-9fb616684cef6b-345954"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape<Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L173)

<a id="type-9fb616684cef6b-65a968"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value, Crosswise_A>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L213)

<a id="type-9fb616684cef6b-b15896"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<ElementB>::value, Crosswise_B>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L220)

<a id="type-9fb616684cef6b-da30e2"></a> 全局内存映射 `GmemLayoutE` 在此特化采用 `layout::ColumnMajorInterleaved<kInterleavedE>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L270)

<a id="type-9fb616684cef6b-34ceaa"></a> 共享内存映射 `SmemLayoutE` 随 `MmaTensorOp` 的关联类型 `LayoutE` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L273)

<a id="type-9fb616684cef6b-44e181"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `SparseMmaPolicy<MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L301)

<a id="type-9fb616684cef6b-9ff503"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK / kSparse>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L403)

<a id="type-9fb616684cef6b-ebcc7f"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, kCrosswiseB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sparse_sm80.h#L407)

<a id="type-9ae51f3762ef32"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, complex<RealElement>, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`**。

<a id="type-9ae51f3762ef32-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L829)

<a id="type-9ae51f3762ef32-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L841)

<a id="type-9ae51f3762ef32-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L850)

<a id="type-5ff3f30a1bcdae"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, complex<RealElement>, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`**。

<a id="type-5ff3f30a1bcdae-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L829)

<a id="type-5ff3f30a1bcdae-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L841)

<a id="type-5ff3f30a1bcdae-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L850)

<a id="type-e8df146b5cd8b1"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, complex<RealElement>, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`**。

<a id="type-e8df146b5cd8b1-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L829)

<a id="type-e8df146b5cd8b1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L841)

<a id="type-e8df146b5cd8b1-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L850)

<a id="type-decdd02ab47d1f"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, complex<RealElement>, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-decdd02ab47d1f-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L866)

<a id="type-e8b510e21cdcad"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, complex<RealElement>, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-e8b510e21cdcad-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L866)

<a id="type-62e6ff40760802"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, complex<RealElement>, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-62e6ff40760802-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L866)

<a id="type-7a5c5db33a0718"></a> **`MmaTensorOpGaussianComplexAccumulatorTileIterator`**。

<a id="type-7a5c5db33a0718-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-7a5c5db33a0718-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L119)

<a id="type-330202361c734e"></a> **`MmaTensorOpGaussianComplexAccumulatorTileIterator`**。

<a id="type-330202361c734e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-330202361c734e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L119)

<a id="type-ec43266b26a251"></a> **`MmaTensorOpGaussianComplexAccumulatorTileIterator`**。

<a id="type-ec43266b26a251-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L107)

<a id="type-ec43266b26a251-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L119)

<a id="type-b383e247932856"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-b383e247932856-f292fb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L406)

<a id="type-b383e247932856-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L418)

<a id="type-b383e247932856-656dd4"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L632)

<a id="type-b383e247932856-eff779"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1182)

<a id="type-b383e247932856-8241d2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1413)

<a id="type-b383e247932856-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2015)

<a id="type-b383e247932856-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2242)

<a id="type-aed65efcfcc238"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-aed65efcfcc238-f292fb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L406)

<a id="type-aed65efcfcc238-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L418)

<a id="type-aed65efcfcc238-656dd4"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L632)

<a id="type-aed65efcfcc238-eff779"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1181)

<a id="type-aed65efcfcc238-8241d2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1412)

<a id="type-aed65efcfcc238-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2014)

<a id="type-aed65efcfcc238-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2241)

<a id="type-4334a77385e3f8"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-4334a77385e3f8-f292fb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L406)

<a id="type-4334a77385e3f8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L418)

<a id="type-4334a77385e3f8-656dd4"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L632)

<a id="type-4334a77385e3f8-eff779"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1181)

<a id="type-4334a77385e3f8-8241d2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1412)

<a id="type-4334a77385e3f8-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2014)

<a id="type-4334a77385e3f8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L2241)

<a id="type-22b138b8195501"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-22b138b8195501-b2775b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L387)

<a id="type-22b138b8195501-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L399)

<a id="type-22b138b8195501-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L408)

<a id="type-22b138b8195501-f834eb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L612)

<a id="type-22b138b8195501-f1c9c3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1441)

<a id="type-22b138b8195501-5f8c79"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1667)

<a id="type-a80a6c3ab04fec"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-a80a6c3ab04fec-b2775b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L387)

<a id="type-a80a6c3ab04fec-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L399)

<a id="type-a80a6c3ab04fec-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L408)

<a id="type-a80a6c3ab04fec-f834eb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L612)

<a id="type-a80a6c3ab04fec-f1c9c3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1441)

<a id="type-a80a6c3ab04fec-5f8c79"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1667)

<a id="type-90ec4f1e1617b2"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-90ec4f1e1617b2-b2775b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L387)

<a id="type-90ec4f1e1617b2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L399)

<a id="type-90ec4f1e1617b2-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L408)

<a id="type-90ec4f1e1617b2-f834eb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L612)

<a id="type-90ec4f1e1617b2-f1c9c3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1441)

<a id="type-90ec4f1e1617b2-5f8c79"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1667)

<a id="type-1e49e39dd0620a"></a> **`MmaTensorOpMultiplicandTileIteratorCanonical::else`**。

<a id="type-1e49e39dd0620a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1657)

<a id="type-c6558502bc08e7"></a> **`MmaTensorOpMultiplicandTileIteratorCanonical::else`**。

<a id="type-c6558502bc08e7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1656)

<a id="type-685e3ebd2121b2"></a> **`MmaTensorOpMultiplicandTileIteratorCanonical::else`**。

<a id="type-685e3ebd2121b2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L1656)

<a id="type-a2c92ed281f23d"></a> **`Policy`**。

<a id="type-a2c92ed281f23d-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L141)

<a id="type-691d40a47b2453"></a> **`Policy`**。

<a id="type-691d40a47b2453-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L141)

<a id="type-ea9878ef8d8ab2"></a> **`Policy`**。

<a id="type-ea9878ef8d8ab2-ffe5e0"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<Shape::kRow / InstructionShape::kM, Shape::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_gaussian_complex_tensor_op_tile_iterator_sm80.h#L141)

<a id="type-fc609cd8130a45"></a> **`Policy::add_pointer_offset`**。

<a id="type-fc609cd8130a45-995839"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L146)

<a id="type-fc609cd8130a45-ff482d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kContiguous / Delta::kContiguous, Shape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L901)

<a id="type-bb065605612a60"></a> **`Policy::add_pointer_offset`**。

<a id="type-bb065605612a60-995839"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L146)

<a id="type-bb065605612a60-ff482d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kContiguous / Delta::kContiguous, Shape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L901)

<a id="type-92835568747889"></a> **`Policy::add_pointer_offset`**。

<a id="type-92835568747889-995839"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L146)

<a id="type-92835568747889-ff482d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kContiguous / Delta::kContiguous, Shape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm80.h#L901)

<a id="type-fc13aefa6af89f"></a> **`Policy::add_pointer_offset`**。

<a id="type-fc13aefa6af89f-b7f5bd"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L146)

<a id="type-fc13aefa6af89f-ff482d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kContiguous / Delta::kContiguous, Shape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1192)

<a id="type-fc13aefa6af89f-995839"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1939)

<a id="type-86e77670992723"></a> **`Policy::add_pointer_offset`**。

<a id="type-86e77670992723-b7f5bd"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L146)

<a id="type-86e77670992723-ff482d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kContiguous / Delta::kContiguous, Shape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1192)

<a id="type-86e77670992723-995839"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1939)

<a id="type-ecc212594e9ebc"></a> **`Policy::add_pointer_offset`**。

<a id="type-ecc212594e9ebc-b7f5bd"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L146)

<a id="type-ecc212594e9ebc-ff482d"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kContiguous / Delta::kContiguous, Shape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1192)

<a id="type-ecc212594e9ebc-995839"></a> 迭代计数配置 `Iterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / kElementsPerAccess / Delta::kContiguous, InstructionShape::kStrided / Delta::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_complex_tensor_op_tile_iterator_sm80.h#L1939)

<a id="type-37809b5ab77509"></a> **`RegularTileAccessIterator`**。

<a id="type-37809b5ab77509-656dd4"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L253)

<a id="type-37809b5ab77509-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L260)

<a id="type-37809b5ab77509-f292fb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L346)

<a id="type-37809b5ab77509-8241d2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L628)

<a id="type-37809b5ab77509-eff779"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L721)

<a id="type-37809b5ab77509-f834eb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L992)

<a id="type-37809b5ab77509-b2775b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1085)

<a id="type-37809b5ab77509-5f8c79"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1361)

<a id="type-37809b5ab77509-f1c9c3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1454)

<a id="type-8eb97de697285f"></a> **`RegularTileAccessIterator`**。

<a id="type-8eb97de697285f-656dd4"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L253)

<a id="type-8eb97de697285f-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L260)

<a id="type-8eb97de697285f-f292fb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L346)

<a id="type-8eb97de697285f-8241d2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L628)

<a id="type-8eb97de697285f-eff779"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L721)

<a id="type-8eb97de697285f-f834eb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L992)

<a id="type-8eb97de697285f-b2775b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1085)

<a id="type-8eb97de697285f-5f8c79"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1361)

<a id="type-8eb97de697285f-f1c9c3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1454)

<a id="type-294ea1c168d94d"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicand64bCrosswise, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-294ea1c168d94d-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L441)

<a id="type-294ea1c168d94d-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L447)

<a id="type-294ea1c168d94d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L449)

<a id="type-1cff2c55a7b7a0"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicand64bCrosswise, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-1cff2c55a7b7a0-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L441)

<a id="type-1cff2c55a7b7a0-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L447)

<a id="type-1cff2c55a7b7a0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L449)

<a id="type-0fe7f00aaf7768"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous128b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-0fe7f00aaf7768-8929f9"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L816)

<a id="type-0fe7f00aaf7768-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L822)

<a id="type-0fe7f00aaf7768-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L824)

<a id="type-398a09ccc966a0"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous128b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-398a09ccc966a0-8929f9"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L816)

<a id="type-398a09ccc966a0-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L822)

<a id="type-398a09ccc966a0-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L824)

<a id="type-cb2b014e778be2"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous64b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-cb2b014e778be2-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L77)

<a id="type-cb2b014e778be2-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L83)

<a id="type-cb2b014e778be2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L85)

<a id="type-e7acfcdc98a191"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous64b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-e7acfcdc98a191-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L77)

<a id="type-e7acfcdc98a191-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L83)

<a id="type-e7acfcdc98a191-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L85)

<a id="type-83b2e99e756403"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCrosswise128x4, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-83b2e99e756403-10572c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1181)

<a id="type-83b2e99e756403-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1187)

<a id="type-83b2e99e756403-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1189)

<a id="type-e909ad839c0d9c"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCrosswise128x4, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-e909ad839c0d9c-10572c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1181)

<a id="type-e909ad839c0d9c-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1187)

<a id="type-e909ad839c0d9c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1189)

<a id="type-eb50b84ab39d49"></a> **`RowMajorTensorOpMultiplicand64bCrosswise`**。

<a id="type-eb50b84ab39d49-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L530)

<a id="type-8ef177cfc60c90"></a> **`RowMajorTensorOpMultiplicand64bCrosswise`**。

<a id="type-8ef177cfc60c90-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L530)

<a id="type-5120f94b24c091"></a> **`RowMajorTensorOpMultiplicandCongruous128b`**。

<a id="type-5120f94b24c091-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L804)

<a id="type-af85fccbd112c5"></a> **`RowMajorTensorOpMultiplicandCongruous128b`**。

<a id="type-af85fccbd112c5-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L804)

<a id="type-44679824503726"></a> **`RowMajorTensorOpMultiplicandCongruous64b`**。

<a id="type-44679824503726-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L259)

<a id="type-868f303c9371f4"></a> **`RowMajorTensorOpMultiplicandCongruous64b`**。

<a id="type-868f303c9371f4-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L259)

<a id="type-b1f49ee9be1f08"></a> **`RowMajorTensorOpMultiplicandCrosswise128x4`**。

<a id="type-b1f49ee9be1f08-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L1073)

<a id="type-16bc8706da0217"></a> **`RowMajorTensorOpMultiplicandCrosswise128x4`**。

<a id="type-16bc8706da0217-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L1073)

<a id="type-b4e610cec0a298"></a> **`SharedStorage`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-b4e610cec0a298-76b111"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L473)

<a id="type-b4e610cec0a298-a4f816"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L515)

<a id="type-b4e610cec0a298-ca0d68"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `complex<float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L683)

<a id="type-b4e610cec0a298-717d23"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `complex<double>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L815)

<a id="type-93c0e957f2a599"></a> **`SharedStorage`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM80_SUPPORTED)`。

<a id="type-93c0e957f2a599-76b111"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L473)

<a id="type-93c0e957f2a599-a4f816"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L515)

<a id="type-93c0e957f2a599-ca0d68"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `complex<float>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L683)

<a id="type-93c0e957f2a599-717d23"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `complex<double>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L815)

<a id="type-b9c32466dc161d"></a> **`TensorOpMultiplicand64bCrosswise`**。

<a id="type-b9c32466dc161d-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L348)

<a id="type-98cc98baa7a415"></a> **`TensorOpMultiplicand64bCrosswise`**。

<a id="type-98cc98baa7a415-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L348)

<a id="type-1a88759d644a05"></a> **`TensorOpMultiplicandCongruous128b`**。

<a id="type-1a88759d644a05-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L612)

<a id="type-c5d787b6de732e"></a> **`TensorOpMultiplicandCongruous128b`**。

<a id="type-c5d787b6de732e-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L612)

<a id="type-9f01f778cea145"></a> **`TensorOpMultiplicandCongruous64b`**。

<a id="type-9f01f778cea145-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L67)

<a id="type-6dcc273c5b713f"></a> **`TensorOpMultiplicandCongruous64b`**。

<a id="type-6dcc273c5b713f-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L67)

<a id="type-9a5a6ee9e76b86"></a> **`TensorOpMultiplicandCrosswise128x4`**。

<a id="type-9a5a6ee9e76b86-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L893)

<a id="type-4479fb4054067e"></a> **`TensorOpMultiplicandCrosswise128x4`**。

<a id="type-4479fb4054067e-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L893)

[返回SM80 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-84a9f99af)
