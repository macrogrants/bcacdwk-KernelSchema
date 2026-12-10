# SM70 gemm · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-6fb930de4247ff"></a> **`gemm_sm70`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM70_SUPPORTED)`。

<a id="type-6fb930de4247ff-4b6647"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, layout::RowMajor, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm70.cu#L80)

<a id="type-d49a0f4b61d0f2"></a> **`gemm_sm70`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM70_SUPPORTED)`。

<a id="type-d49a0f4b61d0f2-4b6647"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, layout::RowMajor, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm70.cu#L80)

<a id="type-4f36d5668bdf14"></a> **`wmma_sm70`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)`。

<a id="type-4f36d5668bdf14-185b9e"></a> 运算类型 `WmmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOpWmma< WarpShape, InstructionShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm70.cu#L80)

<a id="type-1018e435082cf1"></a> **`wmma_sm70`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_SM70_ENABLED)`。

<a id="type-1018e435082cf1-185b9e"></a> 运算类型 `WmmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOpWmma< WarpShape, InstructionShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm70.cu#L80)

<a id="type-07b85bb13c42da"></a> **`::Conv2dFpropSM70TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM70_SUPPORTED)`。

<a id="type-07b85bb13c42da-15b985"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 8, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_with_broadcast_sm70.cu#L70)

<a id="type-2bd8ade38f067f"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM70_SUPPORTED)`。

<a id="type-2bd8ade38f067f-67bd2f"></a> `OperatorShape` 的M/N/K 形状在该实例绑定为 8×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L185)

<a id="type-9bd08ba5e9e8d4"></a> **`::TEST`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM70_SUPPORTED)`。

<a id="type-9bd08ba5e9e8d4-67bd2f"></a> `OperatorShape` 的M/N/K 形状在该实例绑定为 8×8×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_sm70.cu#L185)

<a id="type-dfb0edb861ed95"></a> **`::add_pointer_offset`**。

<a id="type-dfb0edb861ed95-f0543e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L427)

<a id="type-dfb0edb861ed95-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L439)

<a id="type-dfb0edb861ed95-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L448)

<a id="type-1f8e9767fddfde"></a> **`::add_pointer_offset`**。

<a id="type-1f8e9767fddfde-56bf41"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Shape::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1040)

<a id="type-1f8e9767fddfde-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1048)

<a id="type-13c9e0e06e0663"></a> **`::add_pointer_offset`**。

<a id="type-13c9e0e06e0663-56bf41"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Shape::kContiguous>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1040)

<a id="type-13c9e0e06e0663-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1048)

<a id="type-57c5a900dc2339"></a> **`::add_pointer_offset`**。

<a id="type-57c5a900dc2339-f0543e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L428)

<a id="type-57c5a900dc2339-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L440)

<a id="type-57c5a900dc2339-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L449)

<a id="type-5d2439f193f9d2"></a> **`::add_pointer_offset`**。

<a id="type-5d2439f193f9d2-f0543e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L427)

<a id="type-5d2439f193f9d2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L439)

<a id="type-5d2439f193f9d2-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L448)

<a id="type-b368ea5f079630"></a> **`ColumnMajorVoltaTensorOpMultiplicandBCongruous`**。

<a id="type-b368ea5f079630-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L552)

<a id="type-270b68b9813b83"></a> **`ColumnMajorVoltaTensorOpMultiplicandBCongruous`**。

<a id="type-270b68b9813b83-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L553)

<a id="type-640c1a50837c25"></a> **`ColumnMajorVoltaTensorOpMultiplicandCongruous`**。

<a id="type-640c1a50837c25-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L215)

<a id="type-25fc90290252c5"></a> **`ColumnMajorVoltaTensorOpMultiplicandCongruous`**。

<a id="type-25fc90290252c5-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L216)

<a id="type-7a3d99d859133c"></a> **`ColumnMajorVoltaTensorOpMultiplicandCrosswise`**。

<a id="type-7a3d99d859133c-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L871)

<a id="type-11d7e0e30165dc"></a> **`ColumnMajorVoltaTensorOpMultiplicandCrosswise`**。

<a id="type-11d7e0e30165dc-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L872)

<a id="type-bb05aef0153120"></a> **`DefaultMmaCore`**。

<a id="type-bb05aef0153120-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L104)

<a id="type-bb05aef0153120-5ef76d"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L130)

<a id="type-bb05aef0153120-b318b3"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous< sizeof_bits<ElementB>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L135)

<a id="type-bb05aef0153120-e7341d"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L197)

<a id="type-bb05aef0153120-a42132"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L209)

<a id="type-bb05aef0153120-e943f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L285)

<a id="type-bb05aef0153120-16d153"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L289)

<a id="type-5f96b7f1f0d6e5"></a> **`DefaultMmaCore`**。

<a id="type-5f96b7f1f0d6e5-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L104)

<a id="type-5f96b7f1f0d6e5-5ef76d"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L130)

<a id="type-5f96b7f1f0d6e5-b318b3"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous< sizeof_bits<ElementB>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L135)

<a id="type-5f96b7f1f0d6e5-e7341d"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L197)

<a id="type-5f96b7f1f0d6e5-a42132"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L209)

<a id="type-5f96b7f1f0d6e5-e943f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L285)

<a id="type-5f96b7f1f0d6e5-16d153"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L289)

<a id="type-04fd818a8839a2"></a> **`DefaultMmaCore`**。

<a id="type-04fd818a8839a2-f95670"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `GemmShape< Shape::kM / WarpShape::kM, Shape::kN / WarpShape::kN, Shape::kK / WarpShape::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L104)

<a id="type-04fd818a8839a2-5ef76d"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous< sizeof_bits<ElementA>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L130)

<a id="type-04fd818a8839a2-b318b3"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous< sizeof_bits<ElementB>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L135)

<a id="type-04fd818a8839a2-e7341d"></a> MMA warp 级运算 `MmaTensorOp` 在此特化采用 `gemm::warp::MmaVoltaTensorOp< WarpShape, ElementA, SmemLayoutA, ElementB, SmemLayoutB, ElementC, LayoutC, Policy >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L197)

<a id="type-04fd818a8839a2-a42132"></a> 矩阵乘加路径 `MmaPolicy` 在此特化采用 `MmaPolicy< MmaTensorOp, MatrixShape<0, 0>, MatrixShape<0, 0>, WarpCount::kK >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L209)

<a id="type-04fd818a8839a2-e943f7"></a> 共享内存映射 `SmemLayoutA` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementA>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L285)

<a id="type-04fd818a8839a2-16d153"></a> 共享内存映射 `SmemLayoutB` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<ElementB>::value, Shape::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/default_mma_core_sm70.h#L289)

<a id="type-a3cb6d41912830"></a> **`GemmUniversal`**。

<a id="type-a3cb6d41912830-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L76)

<a id="type-a3cb6d41912830-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L77)

<a id="type-a3cb6d41912830-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L79)

<a id="type-a3cb6d41912830-69a84a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileScheduler_, ArchTag, TileShape, Shape<Int<1>, Int<1>, Int<1>>>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L80)

<a id="type-a3cb6d41912830-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L83)

<a id="type-a3cb6d41912830-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L96)

<a id="type-a3cb6d41912830-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L97)

<a id="type-78e39650996ca4"></a> **`GemmUniversal`**。

<a id="type-78e39650996ca4-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L78)

<a id="type-78e39650996ca4-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L79)

<a id="type-78e39650996ca4-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L81)

<a id="type-78e39650996ca4-69a84a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileScheduler_, ArchTag, TileShape, Shape<Int<1>, Int<1>, Int<1>>>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L82)

<a id="type-78e39650996ca4-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L85)

<a id="type-78e39650996ca4-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L100)

<a id="type-78e39650996ca4-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L101)

<a id="type-a18636d66dc0ab"></a> **`GemmUniversal`**。

<a id="type-a18636d66dc0ab-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L78)

<a id="type-a18636d66dc0ab-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L79)

<a id="type-a18636d66dc0ab-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L81)

<a id="type-a18636d66dc0ab-69a84a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileScheduler_, ArchTag, TileShape, Shape<Int<1>, Int<1>, Int<1>>>::Scheduler`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L82)

<a id="type-a18636d66dc0ab-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L85)

<a id="type-a18636d66dc0ab-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L100)

<a id="type-a18636d66dc0ab-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L101)

<a id="type-0d2e619a6ac04a"></a> **`GemmUniversal`**。

<a id="type-0d2e619a6ac04a-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L76)

<a id="type-0d2e619a6ac04a-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L77)

<a id="type-0d2e619a6ac04a-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L79)

<a id="type-0d2e619a6ac04a-69a84a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileScheduler_, ArchTag, TileShape, Shape<Int<1>, Int<1>, Int<1>>>::Scheduler`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L80)

<a id="type-0d2e619a6ac04a-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L83)

<a id="type-0d2e619a6ac04a-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L94)

<a id="type-0d2e619a6ac04a-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L95)

<a id="type-ed18ddc69e4e74"></a> **`GemmUniversal`**。

<a id="type-ed18ddc69e4e74-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L76)

<a id="type-ed18ddc69e4e74-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L77)

<a id="type-ed18ddc69e4e74-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L79)

<a id="type-ed18ddc69e4e74-69a84a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileScheduler_, ArchTag, TileShape, Shape<Int<1>, Int<1>, Int<1>>>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L80)

<a id="type-ed18ddc69e4e74-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L83)

<a id="type-ed18ddc69e4e74-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L96)

<a id="type-ed18ddc69e4e74-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L97)

<a id="type-6d08ffafc11726"></a> **`GemmUniversal`**。

<a id="type-6d08ffafc11726-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L76)

<a id="type-6d08ffafc11726-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L77)

<a id="type-6d08ffafc11726-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L79)

<a id="type-6d08ffafc11726-69a84a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileScheduler_, ArchTag, TileShape, Shape<Int<1>, Int<1>, Int<1>>>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L80)

<a id="type-6d08ffafc11726-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L83)

<a id="type-6d08ffafc11726-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L96)

<a id="type-6d08ffafc11726-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L97)

<a id="type-a14e539b50e871"></a> **`GemmUniversal`**。

<a id="type-a14e539b50e871-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L78)

<a id="type-a14e539b50e871-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L79)

<a id="type-a14e539b50e871-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L81)

<a id="type-a14e539b50e871-69a84a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileScheduler_, ArchTag, TileShape, Shape<Int<1>, Int<1>, Int<1>>>::Scheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L82)

<a id="type-a14e539b50e871-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L85)

<a id="type-a14e539b50e871-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L100)

<a id="type-a14e539b50e871-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L101)

<a id="type-a600406ebaa2e8"></a> **`GemmUniversal`**。

<a id="type-a600406ebaa2e8-89f1ab"></a> 主循环路径 `MainloopArguments` 随 `CollectiveMainloop` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L76)

<a id="type-a600406ebaa2e8-661d27"></a> 主循环路径 `MainloopParams` 随 `CollectiveMainloop` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L77)

<a id="type-a600406ebaa2e8-0b5362"></a> 任务分发或静态调度 `TileSchedulerTag` 在此特化采用 `TileScheduler_`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L79)

<a id="type-a600406ebaa2e8-69a84a"></a> 任务分发或静态调度 `TileScheduler` 在此特化采用 `typename detail::TileSchedulerSelector< TileScheduler_, ArchTag, TileShape, Shape<Int<1>, Int<1>, Int<1>>>::Scheduler`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L80)

<a id="type-a600406ebaa2e8-a58621"></a> 任务分发或静态调度 `TileSchedulerArguments` 随 `TileScheduler` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L83)

<a id="type-a600406ebaa2e8-2bf9a9"></a> 回写路径 `EpilogueArguments` 随 `CollectiveEpilogue` 的关联类型 `Arguments` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L96)

<a id="type-a600406ebaa2e8-402f5c"></a> 回写路径 `EpilogueParams` 随 `CollectiveEpilogue` 的关联类型 `Params` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L97)

<a id="type-596b7048f6bb10"></a> **`MmaVoltaTensorOp`**。

<a id="type-596b7048f6bb10-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L116)

<a id="type-596b7048f6bb10-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L134)

<a id="type-596b7048f6bb10-620ece"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / ArchMmaOperator::Shape::kM, InterleavedTileShape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L195)

<a id="type-596b7048f6bb10-b6960a"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< Shape::kM / InterleavedTileShape::kM, Shape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L199)

<a id="type-1ba23b7dcdc728"></a> **`MmaVoltaTensorOp`**。

<a id="type-1ba23b7dcdc728-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L116)

<a id="type-1ba23b7dcdc728-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L134)

<a id="type-1ba23b7dcdc728-620ece"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / ArchMmaOperator::Shape::kM, InterleavedTileShape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L195)

<a id="type-1ba23b7dcdc728-b6960a"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< Shape::kM / InterleavedTileShape::kM, Shape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L199)

<a id="type-c589dabf9ed551"></a> **`MmaVoltaTensorOp`**。

<a id="type-c589dabf9ed551-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L116)

<a id="type-c589dabf9ed551-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L134)

<a id="type-c589dabf9ed551-620ece"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / ArchMmaOperator::Shape::kM, InterleavedTileShape::kN / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L195)

<a id="type-c589dabf9ed551-b6960a"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< Shape::kM / InterleavedTileShape::kM, Shape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L199)

<a id="type-f9b36d860f69a0"></a> **`MmaVoltaTensorOp::operator()`**。

<a id="type-f9b36d860f69a0-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L230)

<a id="type-f9b36d860f69a0-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L231)

<a id="type-f9b36d860f69a0-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L232)

<a id="type-07ab0ee24e4a7d"></a> **`MmaVoltaTensorOp::operator()`**。

<a id="type-07ab0ee24e4a7d-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L230)

<a id="type-07ab0ee24e4a7d-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L231)

<a id="type-07ab0ee24e4a7d-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L232)

<a id="type-270b6e93b7ebd1"></a> **`MmaVoltaTensorOp::operator()`**。

<a id="type-270b6e93b7ebd1-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L230)

<a id="type-270b6e93b7ebd1-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L231)

<a id="type-270b6e93b7ebd1-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_sm70.h#L232)

<a id="type-25bccdd626cfcc"></a> **`MmaVoltaTensorOpAccumulatorTileIterator`**。

<a id="type-25bccdd626cfcc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1168)

<a id="type-25bccdd626cfcc-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1212)

<a id="type-abe37c15cb3667"></a> **`MmaVoltaTensorOpAccumulatorTileIterator`**。

<a id="type-abe37c15cb3667-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1170)

<a id="type-abe37c15cb3667-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1214)

<a id="type-5975b6c6bc1e26"></a> **`MmaVoltaTensorOpAccumulatorTileIterator`**。

<a id="type-5975b6c6bc1e26-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1168)

<a id="type-5975b6c6bc1e26-2d3a6e"></a> 矩阵乘加路径 `QuadShapePerPatialMma` 在此特化采用 `MatrixShape<4, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1212)

<a id="type-8a30d06dc46349"></a> **`MmaVoltaTensorOpAccumulatorTileIterator::Policy`**。

<a id="type-8a30d06dc46349-517876"></a> tile 的表示 `InterleavedTile` 在此特化采用 `MatrixShape<32, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1183)

<a id="type-8a30d06dc46349-f7e9d4"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< Shape::kRow / InterleavedTile::kRow, Shape::kColumn / InterleavedTile::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1192)

<a id="type-8a30d06dc46349-d77e0a"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<InterleavedTile::kRow / InstructionShape::kM, InterleavedTile::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1197)

<a id="type-95d866123f7892"></a> **`MmaVoltaTensorOpAccumulatorTileIterator::Policy`**。

<a id="type-95d866123f7892-517876"></a> tile 的表示 `InterleavedTile` 在此特化采用 `MatrixShape<32, 32>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1185)

<a id="type-95d866123f7892-f7e9d4"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< Shape::kRow / InterleavedTile::kRow, Shape::kColumn / InterleavedTile::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1194)

<a id="type-95d866123f7892-d77e0a"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<InterleavedTile::kRow / InstructionShape::kM, InterleavedTile::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1199)

<a id="type-c86a698f00d05c"></a> **`MmaVoltaTensorOpAccumulatorTileIterator::Policy`**。

<a id="type-c86a698f00d05c-517876"></a> tile 的表示 `InterleavedTile` 在此特化采用 `MatrixShape<32, 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1183)

<a id="type-c86a698f00d05c-f7e9d4"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< Shape::kRow / InterleavedTile::kRow, Shape::kColumn / InterleavedTile::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1192)

<a id="type-c86a698f00d05c-d77e0a"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<InterleavedTile::kRow / InstructionShape::kM, InterleavedTile::kColumn / InstructionShape::kN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1197)

<a id="type-d7e20d45d99b44"></a> **`MmaVoltaTensorOpMultiplicandTileIterator`**。

<a id="type-d7e20d45d99b44-3a0429"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L112)

<a id="type-d7e20d45d99b44-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L124)

<a id="type-d7e20d45d99b44-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L133)

<a id="type-d7e20d45d99b44-26bed6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L715)

<a id="type-d7e20d45d99b44-625cc8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L937)

<a id="type-d7e20d45d99b44-7f9032"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1513)

<a id="type-d7e20d45d99b44-f8755f"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1845)

<a id="type-d7e20d45d99b44-07ed1c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2071)

<a id="type-c154d572e11496"></a> **`MmaVoltaTensorOpMultiplicandTileIterator`**。

<a id="type-c154d572e11496-3a0429"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L112)

<a id="type-c154d572e11496-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L124)

<a id="type-c154d572e11496-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L133)

<a id="type-c154d572e11496-26bed6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L717)

<a id="type-c154d572e11496-625cc8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L939)

<a id="type-c154d572e11496-7f9032"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1515)

<a id="type-c154d572e11496-f8755f"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1847)

<a id="type-c154d572e11496-07ed1c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2073)

<a id="type-e00bc852d72430"></a> **`MmaVoltaTensorOpMultiplicandTileIterator`**。

<a id="type-e00bc852d72430-3a0429"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L112)

<a id="type-e00bc852d72430-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L124)

<a id="type-e00bc852d72430-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L133)

<a id="type-e00bc852d72430-26bed6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L715)

<a id="type-e00bc852d72430-625cc8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L937)

<a id="type-e00bc852d72430-7f9032"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1513)

<a id="type-e00bc852d72430-f8755f"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1845)

<a id="type-e00bc852d72430-07ed1c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kKBlock>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2071)

<a id="type-389996456da8a1"></a> **`MmaVoltaTensorOpMultiplicandTileIteratorCanonicalInner`**。

<a id="type-389996456da8a1-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2301)

<a id="type-389996456da8a1-b0b344"></a> tile 的表示 `TileCount` 在此特化采用 `MatrixShape< Shape::kRow / kInterleavedTileRows, Shape::kColumn / kInterleavedTileColumns >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2322)

<a id="type-a12ef5c586eb93"></a> **`MmaVoltaTensorOpMultiplicandTileIteratorCanonicalInner`**。

<a id="type-a12ef5c586eb93-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2303)

<a id="type-a12ef5c586eb93-b0b344"></a> tile 的表示 `TileCount` 在此特化采用 `MatrixShape< Shape::kRow / kInterleavedTileRows, Shape::kColumn / kInterleavedTileColumns >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2324)

<a id="type-5aaf8fa3e8e928"></a> **`MmaVoltaTensorOpMultiplicandTileIteratorCanonicalInner`**。

<a id="type-5aaf8fa3e8e928-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2301)

<a id="type-5aaf8fa3e8e928-b0b344"></a> tile 的表示 `TileCount` 在此特化采用 `MatrixShape< Shape::kRow / kInterleavedTileRows, Shape::kColumn / kInterleavedTileColumns >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2322)

<a id="type-ecdadf03579258"></a> **`MmaVoltaTensorOpMultiplicandTileIteratorCanonicalOuter`**。

<a id="type-ecdadf03579258-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2652)

<a id="type-ecdadf03579258-b0b344"></a> tile 的表示 `TileCount` 在此特化采用 `MatrixShape< Shape::kRow / kInterleavedTileRows, Shape::kColumn / kInterleavedTileColumns >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2673)

<a id="type-4a2d7001b3659d"></a> **`MmaVoltaTensorOpMultiplicandTileIteratorCanonicalOuter`**。

<a id="type-4a2d7001b3659d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2654)

<a id="type-4a2d7001b3659d-b0b344"></a> tile 的表示 `TileCount` 在此特化采用 `MatrixShape< Shape::kRow / kInterleavedTileRows, Shape::kColumn / kInterleavedTileColumns >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2675)

<a id="type-a11e7ddb8001b2"></a> **`MmaVoltaTensorOpMultiplicandTileIteratorCanonicalOuter`**。

<a id="type-a11e7ddb8001b2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2652)

<a id="type-a11e7ddb8001b2-b0b344"></a> tile 的表示 `TileCount` 在此特化采用 `MatrixShape< Shape::kRow / kInterleavedTileRows, Shape::kColumn / kInterleavedTileColumns >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L2673)

<a id="type-07a6f84e94bcb2"></a> **`Policy`**。

<a id="type-07a6f84e94bcb2-35b155"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kStrided / LdsShape::kStrided, Shape::kContiguous / LdsShape::kContiguous >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L151)

<a id="type-07a6f84e94bcb2-28cb9a"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape<1, Shape::kStrided / 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1548)

<a id="type-e2ef7ef6a6e8b5"></a> **`Policy`**。

<a id="type-e2ef7ef6a6e8b5-35b155"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kStrided / LdsShape::kStrided, Shape::kContiguous / LdsShape::kContiguous >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L152)

<a id="type-e2ef7ef6a6e8b5-28cb9a"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape<1, Shape::kStrided / 32>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1550)

<a id="type-18bece50d5d8d8"></a> **`Policy`**。

<a id="type-18bece50d5d8d8-35b155"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< InstructionShape::kStrided / LdsShape::kStrided, Shape::kContiguous / LdsShape::kContiguous >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L151)

<a id="type-18bece50d5d8d8-28cb9a"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape<1, Shape::kStrided / 32>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L1548)

<a id="type-212d341ef7eb9c"></a> **`Policy::add_pointer_offset`**。

<a id="type-212d341ef7eb9c-b696f3"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / LdsShape::kContiguous, InstructionShape::kStrided / LdsShape::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L465)

<a id="type-f1688573ae25c8"></a> **`Policy::add_pointer_offset`**。

<a id="type-f1688573ae25c8-b696f3"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / LdsShape::kContiguous, InstructionShape::kStrided / LdsShape::kStrided >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L467)

<a id="type-1eda7d7a9d8b81"></a> **`Policy::add_pointer_offset`**。

<a id="type-1eda7d7a9d8b81-b696f3"></a> 迭代计数配置 `LdsIterations` 在此特化采用 `layout::PitchLinearShape< Shape::kContiguous / LdsShape::kContiguous, InstructionShape::kStrided / LdsShape::kStrided >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_sm70.h#L465)

<a id="type-3cc61b358f82f2"></a> **`RegularTileIterator`**。

<a id="type-3cc61b358f82f2-3a0429"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L89)

<a id="type-3cc61b358f82f2-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L94)

<a id="type-3cc61b358f82f2-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L96)

<a id="type-3cc61b358f82f2-26bed6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L306)

<a id="type-3cc61b358f82f2-86cf49"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L436)

<a id="type-3cc61b358f82f2-f0543e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L562)

<a id="type-3cc61b358f82f2-f52755"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L779)

<a id="type-3cc61b358f82f2-625cc8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L909)

<a id="type-3cc61b358f82f2-6a495d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Shape::kRow>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1258)

<a id="type-3cc61b358f82f2-c4c8bd"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Shape::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1370)

<a id="type-e22febb98a238c"></a> **`RegularTileIterator`**。

<a id="type-e22febb98a238c-3a0429"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L89)

<a id="type-e22febb98a238c-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L94)

<a id="type-e22febb98a238c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L96)

<a id="type-e22febb98a238c-26bed6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L306)

<a id="type-e22febb98a238c-86cf49"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L436)

<a id="type-e22febb98a238c-f0543e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L562)

<a id="type-e22febb98a238c-f52755"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L779)

<a id="type-e22febb98a238c-625cc8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L909)

<a id="type-e22febb98a238c-6a495d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Shape::kRow>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1258)

<a id="type-e22febb98a238c-c4c8bd"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Shape::kColumn>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1370)

<a id="type-daf90d137ef77a"></a> **`RowMajorVoltaTensorOpMultiplicandBCongruous`**。

<a id="type-daf90d137ef77a-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L654)

<a id="type-db2e85a0f63f00"></a> **`RowMajorVoltaTensorOpMultiplicandBCongruous`**。

<a id="type-db2e85a0f63f00-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L655)

<a id="type-76392bb271c719"></a> **`RowMajorVoltaTensorOpMultiplicandCongruous`**。

<a id="type-76392bb271c719-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L317)

<a id="type-7a991d9f06ccbd"></a> **`RowMajorVoltaTensorOpMultiplicandCongruous`**。

<a id="type-7a991d9f06ccbd-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L318)

<a id="type-a9ddf5cd3c39ee"></a> **`RowMajorVoltaTensorOpMultiplicandCrosswise`**。

<a id="type-a9ddf5cd3c39ee-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L966)

<a id="type-9beef93f998139"></a> **`RowMajorVoltaTensorOpMultiplicandCrosswise`**。

<a id="type-9beef93f998139-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L967)

<a id="type-f118821a2275fb"></a> **`VoltaTensorOpMultiplicandBCongruous`**。

<a id="type-f118821a2275fb-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L420)

<a id="type-f118821a2275fb-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L430)

<a id="type-040371e4975a5c"></a> **`VoltaTensorOpMultiplicandBCongruous`**。

<a id="type-040371e4975a5c-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L421)

<a id="type-040371e4975a5c-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L431)

<a id="type-a59633692ef3f0"></a> **`VoltaTensorOpMultiplicandCongruous`**。

<a id="type-a59633692ef3f0-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L84)

<a id="type-a59633692ef3f0-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L94)

<a id="type-89cfe1d1f8224b"></a> **`VoltaTensorOpMultiplicandCongruous`**。

<a id="type-89cfe1d1f8224b-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L85)

<a id="type-89cfe1d1f8224b-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L95)

<a id="type-209db27584128d"></a> **`VoltaTensorOpMultiplicandCrosswise`**。

<a id="type-209db27584128d-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L756)

<a id="type-d64aed0dd56def"></a> **`VoltaTensorOpMultiplicandCrosswise`**。

<a id="type-d64aed0dd56def-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L757)

[返回SM70 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-0c2d3ff60)
