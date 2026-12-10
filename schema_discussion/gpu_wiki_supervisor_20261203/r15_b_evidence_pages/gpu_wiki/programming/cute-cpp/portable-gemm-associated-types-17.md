# PORTABLE gemm · 构建器与关联类型（17）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-cd5af8ce454647"></a> **`MmaTensorOp::operator()`**。

<a id="type-cd5af8ce454647-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op.h#L292)

<a id="type-cd5af8ce454647-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op.h#L293)

<a id="type-cd5af8ce454647-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op.h#L294)

<a id="type-323ca8709a1ce9"></a> **`MmaTensorOp::operator()`**。

<a id="type-323ca8709a1ce9-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op.h#L294)

<a id="type-323ca8709a1ce9-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op.h#L295)

<a id="type-323ca8709a1ce9-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op.h#L296)

<a id="type-1dee9bb78b23ba"></a> **`MmaTensorOp::operator()`**。

<a id="type-1dee9bb78b23ba-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op.h#L292)

<a id="type-1dee9bb78b23ba-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op.h#L293)

<a id="type-1dee9bb78b23ba-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op.h#L294)

<a id="type-72f9265f787e4e"></a> **`MmaTensorOpAccumulatorTileIterator`**。

<a id="type-72f9265f787e4e-4b0bd2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedN>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3294)

<a id="type-72f9265f787e4e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3306)

<a id="type-970724934f0451"></a> **`MmaTensorOpAccumulatorTileIterator`**。

<a id="type-970724934f0451-4b0bd2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4123)

<a id="type-970724934f0451-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4135)

<a id="type-fe8c56f1abe290"></a> **`MmaTensorOpAccumulatorTileIterator`**。

<a id="type-fe8c56f1abe290-4b0bd2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorInterleaved<InterleavedN>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4123)

<a id="type-fe8c56f1abe290-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L4135)

<a id="type-63bdaf7254ce50"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>`**。

<a id="type-63bdaf7254ce50-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2689)

<a id="type-63bdaf7254ce50-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2701)

<a id="type-463dd0d7694eb4"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>`**。

<a id="type-463dd0d7694eb4-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3518)

<a id="type-463dd0d7694eb4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3530)

<a id="type-642919146f1183"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>`**。

<a id="type-642919146f1183-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3518)

<a id="type-642919146f1183-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3530)

<a id="type-3e4f603c58347c"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-3e4f603c58347c-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2722)

<a id="type-0bc6474ddbeeee"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-0bc6474ddbeeee-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3551)

<a id="type-8f8479ed84d9ba"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::AffineRankN<2>, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-8f8479ed84d9ba-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3551)

<a id="type-7c6ecee6042c8d"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`**。

<a id="type-7c6ecee6042c8d-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2388)

<a id="type-7c6ecee6042c8d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2400)

<a id="type-766aa0c79b9ae9"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`**。

<a id="type-766aa0c79b9ae9-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3217)

<a id="type-766aa0c79b9ae9-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3229)

<a id="type-d7da362cdf03ac"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>`**。

<a id="type-d7da362cdf03ac-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3217)

<a id="type-d7da362cdf03ac-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3229)

<a id="type-ba60f0a9fa3ece"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-ba60f0a9fa3ece-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2421)

<a id="type-b8d19c8409df39"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-b8d19c8409df39-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3250)

<a id="type-dd217f2afa9456"></a> **`MmaTensorOpAccumulatorTileIterator< Shape_, Element_, cutlass::layout::RowMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-dd217f2afa9456-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3250)

<a id="type-67c98bcae5e3de"></a> **`MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>`**。

<a id="type-67c98bcae5e3de-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2990)

<a id="type-67c98bcae5e3de-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3002)

<a id="type-190be794b6774a"></a> **`MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>`**。

<a id="type-190be794b6774a-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3819)

<a id="type-190be794b6774a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3831)

<a id="type-a88e2637b0a24d"></a> **`MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>`**。

<a id="type-a88e2637b0a24d-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3819)

<a id="type-a88e2637b0a24d-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3831)

<a id="type-17685d571d450a"></a> **`MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-17685d571d450a-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3023)

<a id="type-34d25d4a8a7779"></a> **`MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-34d25d4a8a7779-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3852)

<a id="type-95812b8bd6fcfc"></a> **`MmaTensorOpAccumulatorTileIterator<Shape_, Element_, cutlass::layout::ColumnMajor, InstructionShape_, OpDelta_>::Policy`**。

<a id="type-95812b8bd6fcfc-b3511b"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kRow + InstructionShape::kM - 1) / InstructionShape::kM, (Shape::kColumn + InstructionShape::kN - 1) / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L3852)

<a id="type-29d92faecbb63a"></a> **`MmaTensorOpComputeBWithF16`**。

<a id="type-29d92faecbb63a-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L102)

<a id="type-29d92faecbb63a-fc96dd"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape<(Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L191)

<a id="type-5e321d8e0d7efd"></a> **`MmaTensorOpComputeBWithF16::operator()`**。

<a id="type-5e321d8e0d7efd-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L212)

<a id="type-5e321d8e0d7efd-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L213)

<a id="type-5e321d8e0d7efd-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h#L214)

<a id="type-8224738ff583ed"></a> **`MmaTensorOpDequantizer`**。

<a id="type-8224738ff583ed-592f7a"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L96)

<a id="type-8224738ff583ed-328d9b"></a> 每线程片段类型 `FragmentDequantizedOperand` 在此特化采用 `Array<ElementScale, MmaOperator::FragmentB::kElements>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L99)

<a id="type-8224738ff583ed-9f3aed"></a> 每线程片段类型 `FragmentScale` 在此特化采用 `Array<ElementScale, kColsPerMmaPerThread * MmaOperator::MmaIterations::kColumn>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L104)

<a id="type-8224738ff583ed-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L113)

<a id="type-8224738ff583ed-70530a"></a> 张量引用将元素 `ElementScale` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L116)

<a id="type-8224738ff583ed-38b819"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `half_t`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h#L280)

<a id="type-4b70b635374c5e"></a> **`MmaTensorOpFastF32`**。

<a id="type-4b70b635374c5e-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L230)

<a id="type-4b70b635374c5e-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L329)

<a id="type-9a519d3c74d900"></a> **`MmaTensorOpFastF32`**。

<a id="type-9a519d3c74d900-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L230)

<a id="type-9a519d3c74d900-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L329)

<a id="type-a0b3feeadd9646"></a> **`MmaTensorOpFastF32`**。

<a id="type-a0b3feeadd9646-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L230)

<a id="type-a0b3feeadd9646-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fast_f32.h#L329)

<a id="type-1eb846cf36138f"></a> **`MmaTensorOpFragmentIterator`**。

<a id="type-1eb846cf36138f-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L120)

<a id="type-1eb846cf36138f-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L339)

<a id="type-6857fca6b7e665"></a> **`MmaTensorOpFragmentIterator`**。

<a id="type-6857fca6b7e665-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L120)

<a id="type-6857fca6b7e665-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L339)

<a id="type-3e0d121c027973"></a> **`MmaTensorOpFragmentIterator`**。

<a id="type-3e0d121c027973-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L120)

<a id="type-3e0d121c027973-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L339)

<a id="type-2545eaad51e0d2"></a> **`MmaTensorOpFragmentIterator`**。

<a id="type-2545eaad51e0d2-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L120)

<a id="type-2545eaad51e0d2-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_fragment_iterator.h#L339)

<a id="type-a89353498e6549"></a> **`MmaTensorOpMultiplicandTileAccessIterator::else`**。

<a id="type-a89353498e6549-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L118)

<a id="type-a91be918ddee1c"></a> **`MmaTensorOpMultiplicandTileAccessIterator::else`**。

<a id="type-a91be918ddee1c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L118)

<a id="type-659c517711edea"></a> **`MmaTensorOpMultiplicandTileAccessIterator::else`**。

<a id="type-659c517711edea-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L118)

<a id="type-bf23fc88294dde"></a> **`MmaTensorOpMultiplicandTileAccessIterator::else`**。

<a id="type-bf23fc88294dde-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_access_iterator.h#L118)

<a id="type-763b1b9c328045"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-763b1b9c328045-3a6d34"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, 64>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L125)

<a id="type-763b1b9c328045-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L141)

<a id="type-763b1b9c328045-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L150)

<a id="type-763b1b9c328045-440cd0"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, int(128 / sizeof(Element_))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L886)

<a id="type-763b1b9c328045-6cb107"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, int(128 / sizeof(Element_))>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1118)

<a id="type-763b1b9c328045-150c8f"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1910)

<a id="type-763b1b9c328045-5c6b8a"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2148)

<a id="type-272c5a132e9736"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-272c5a132e9736-3a6d34"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L125)

<a id="type-272c5a132e9736-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L141)

<a id="type-272c5a132e9736-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L150)

<a id="type-272c5a132e9736-a383e4"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1701)

<a id="type-272c5a132e9736-d6db11"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1938)

<a id="type-272c5a132e9736-150c8f"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2739)

<a id="type-272c5a132e9736-5c6b8a"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2977)

<a id="type-ee7b7c0bfb36bb"></a> **`MmaTensorOpMultiplicandTileIterator`**。

<a id="type-ee7b7c0bfb36bb-3a6d34"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, 64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L125)

<a id="type-ee7b7c0bfb36bb-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L141)

<a id="type-ee7b7c0bfb36bb-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L150)

<a id="type-ee7b7c0bfb36bb-a383e4"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1701)

<a id="type-ee7b7c0bfb36bb-d6db11"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L1938)

<a id="type-ee7b7c0bfb36bb-150c8f"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2739)

<a id="type-ee7b7c0bfb36bb-5c6b8a"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, kCrosswise>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator.h#L2977)

<a id="type-9bf624643547bd"></a> **`MmaTensorOpPolicy`**。

<a id="type-9bf624643547bd-fa00d2"></a> MMA 几何 `MmaShape` 随 `Operator` 的关联类型 `Shape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_policy.h#L58)

<a id="type-0a7f1c3e22ce34"></a> **`MmaTensorOpPolicy`**。

<a id="type-0a7f1c3e22ce34-fa00d2"></a> MMA 几何 `MmaShape` 随 `Operator` 的关联类型 `Shape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_policy.h#L58)

<a id="type-25395c810fa128"></a> **`MmaTensorOpPolicy`**。

<a id="type-25395c810fa128-fa00d2"></a> MMA 几何 `MmaShape` 随 `Operator` 的关联类型 `Shape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_policy.h#L58)

<a id="type-36905286f1c930"></a> **`MmaTensorOpPureFragmentIterator`**。

<a id="type-36905286f1c930-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L101)

<a id="type-36905286f1c930-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L279)

<a id="type-1d627dfac159f5"></a> **`MmaTensorOpPureFragmentIterator`**。

<a id="type-1d627dfac159f5-39b767"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L101)

<a id="type-1d627dfac159f5-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/fixed_impl/gemm/warp/mma_tensor_op_fragment_iterator_without_output_op.h#L279)

<a id="type-091ddd0854b72f"></a> **`MmaTensorOpWmma`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-091ddd0854b72f-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L119)

<a id="type-091ddd0854b72f-a62db5"></a> 迭代计数配置 `WmmaIterations` 在此特化采用 `MatrixShape< Shape::kM / Policy::Operator::Shape::kM, Shape::kN / Policy::Operator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L176)

<a id="type-6aff0727b55436"></a> **`MmaTensorOpWmma`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-6aff0727b55436-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L119)

<a id="type-6aff0727b55436-a62db5"></a> 迭代计数配置 `WmmaIterations` 在此特化采用 `MatrixShape< Shape::kM / Policy::Operator::Shape::kM, Shape::kN / Policy::Operator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L176)

<a id="type-705388623c9037"></a> **`MmaTensorOpWmma`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-705388623c9037-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L119)

<a id="type-705388623c9037-a62db5"></a> 迭代计数配置 `WmmaIterations` 在此特化采用 `MatrixShape< Shape::kM / Policy::Operator::Shape::kM, Shape::kN / Policy::Operator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_wmma.h#L176)

<a id="type-65e1719768f7da"></a> **`MmaTensorOpWmmaAccumulatorTileIterator`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-65e1719768f7da-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L637)

<a id="type-65e1719768f7da-051df3"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< Shape::kRow / WmmaShape::kRow, Shape::kColumn / WmmaShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L661)

<a id="type-664723e8bc10e3"></a> **`MmaTensorOpWmmaAccumulatorTileIterator`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-664723e8bc10e3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L637)

<a id="type-664723e8bc10e3-051df3"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< Shape::kRow / WmmaShape::kRow, Shape::kColumn / WmmaShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L661)

<a id="type-e693cd483cbfac"></a> **`MmaTensorOpWmmaAccumulatorTileIterator`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-e693cd483cbfac-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L637)

<a id="type-e693cd483cbfac-051df3"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< Shape::kRow / WmmaShape::kRow, Shape::kColumn / WmmaShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L661)

<a id="type-fea095a28238ad"></a> **`MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kA, Element_, Layout_, OpDelta_, 32, Policy_>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-fea095a28238ad-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L131)

<a id="type-fea095a28238ad-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L140)

<a id="type-fea095a28238ad-3dd3c1"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< Shape::kRow / WmmaShape::kRow, 1 >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L155)

<a id="type-c92c3d38d5190a"></a> **`MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kA, Element_, Layout_, OpDelta_, 32, Policy_>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-c92c3d38d5190a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L131)

<a id="type-c92c3d38d5190a-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L140)

<a id="type-c92c3d38d5190a-3dd3c1"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< Shape::kRow / WmmaShape::kRow, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L155)

<a id="type-ad5d13675dfd82"></a> **`MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kA, Element_, Layout_, OpDelta_, 32, Policy_>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-ad5d13675dfd82-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L131)

<a id="type-ad5d13675dfd82-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L140)

<a id="type-ad5d13675dfd82-3dd3c1"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< Shape::kRow / WmmaShape::kRow, 1 >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L155)

<a id="type-2680fef6c7275b"></a> **`MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kB, Element_, Layout_, OpDelta_, 32, Policy_>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-2680fef6c7275b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L379)

<a id="type-2680fef6c7275b-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L388)

<a id="type-2680fef6c7275b-85f0f3"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< 1, Shape::kColumn / WmmaShape::kColumn >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L403)

<a id="type-8b0217a10ca8b7"></a> **`MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kB, Element_, Layout_, OpDelta_, 32, Policy_>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-8b0217a10ca8b7-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L379)

<a id="type-8b0217a10ca8b7-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L388)

<a id="type-8b0217a10ca8b7-85f0f3"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< 1, Shape::kColumn / WmmaShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L403)

<a id="type-b0d9dcf720413c"></a> **`MmaTensorOpWmmaMultiplicandTileIterator< Shape_, Operand::kB, Element_, Layout_, OpDelta_, 32, Policy_>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-b0d9dcf720413c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L379)

<a id="type-b0d9dcf720413c-09ea04"></a> 坐标步长 `StrideIndex` 随 `TensorRef::Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L388)

<a id="type-b0d9dcf720413c-85f0f3"></a> 迭代计数配置 `Iterations` 在此特化采用 `MatrixShape< 1, Shape::kColumn / WmmaShape::kColumn >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_tensor_op_tile_iterator_wmma.h#L403)

<a id="type-fad05fb334aa35"></a> **`MmaWgradFusionBase`**。

<a id="type-fad05fb334aa35-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L124)

<a id="type-fad05fb334aa35-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L136)

<a id="type-fad05fb334aa35-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L139)

<a id="type-c4cd2a415f4c8e"></a> **`MmaWgradFusionBase`**。

<a id="type-c4cd2a415f4c8e-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L124)

<a id="type-c4cd2a415f4c8e-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L136)

<a id="type-c4cd2a415f4c8e-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L139)

<a id="type-52305e5e89948c"></a> **`MmaWgradFusionBase`**。

<a id="type-52305e5e89948c-4b2bdb"></a> `WarpCount` 的M/N/K 形状在该实例绑定为 `gemm::GemmShape<Shape::kM / WarpGemm::kM, Shape::kN / WarpGemm::kN, Shape::kK / WarpGemm::kK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L124)

<a id="type-52305e5e89948c-326b3e"></a> 张量引用将元素 `Operator::ElementA` 与实际布局 `Operator::LayoutA` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L136)

<a id="type-52305e5e89948c-f2deab"></a> 张量引用将元素 `Operator::ElementB` 与实际布局 `Operator::LayoutB` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L139)

<a id="type-799cf0d07bb0de"></a> **`MmaWgradFusionBase::ImplicitGemmWgradFusionMultistage::copy_tiles_and_advance`**。

<a id="type-799cf0d07bb0de-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L348)

<a id="type-799cf0d07bb0de-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L349)

<a id="type-799cf0d07bb0de-29daf2"></a> 每线程片段类型 `WarpLoadedFragmentScaleBias` 随 `IteratorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L350)

<a id="type-799cf0d07bb0de-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L352)

<a id="type-799cf0d07bb0de-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L353)

<a id="type-4401082852d49e"></a> **`MmaWgradFusionBase::ImplicitGemmWgradFusionMultistage::copy_tiles_and_advance`**。

<a id="type-4401082852d49e-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L348)

<a id="type-4401082852d49e-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L349)

<a id="type-4401082852d49e-29daf2"></a> 每线程片段类型 `WarpLoadedFragmentScaleBias` 随 `IteratorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L350)

<a id="type-4401082852d49e-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L352)

<a id="type-4401082852d49e-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L353)

<a id="type-7c95a6e6ab8d51"></a> **`MmaWgradFusionBase::ImplicitGemmWgradFusionMultistage::copy_tiles_and_advance`**。

<a id="type-7c95a6e6ab8d51-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L348)

<a id="type-7c95a6e6ab8d51-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L349)

<a id="type-7c95a6e6ab8d51-29daf2"></a> 每线程片段类型 `WarpLoadedFragmentScaleBias` 随 `IteratorScaleBias` 的关联类型 `Fragment` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L350)

<a id="type-7c95a6e6ab8d51-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L352)

<a id="type-7c95a6e6ab8d51-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/implicit_gemm_wgrad_fusion_multistage.h#L353)

<a id="type-b248ace5fe45a5"></a> **`MmaWithReductionMultistage::copy_tiles_and_advance`**。

<a id="type-b248ace5fe45a5-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L162)

<a id="type-b248ace5fe45a5-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L163)

<a id="type-b248ace5fe45a5-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L164)

<a id="type-b248ace5fe45a5-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L165)

<a id="type-c973cf24e717e4"></a> **`MmaWithReductionMultistage::copy_tiles_and_advance`**。

<a id="type-c973cf24e717e4-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L162)

<a id="type-c973cf24e717e4-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L163)

<a id="type-c973cf24e717e4-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L164)

<a id="type-c973cf24e717e4-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L165)

<a id="type-6575e27e2da10e"></a> **`MmaWithReductionMultistage::copy_tiles_and_advance`**。

<a id="type-6575e27e2da10e-798172"></a> 每线程片段类型 `WarpLoadedFragmentA` 随 `Operator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L162)

<a id="type-6575e27e2da10e-a04847"></a> 每线程片段类型 `WarpLoadedFragmentB` 随 `Operator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L163)

<a id="type-6575e27e2da10e-3a0af0"></a> 每线程片段类型 `WarpTransformedFragmentA` 随 `Operator` 的关联类型 `TransformedFragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L164)

<a id="type-6575e27e2da10e-e84ea5"></a> 每线程片段类型 `WarpTransformedFragmentB` 随 `Operator` 的关联类型 `TransformedFragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/mma_with_reduction_multistage.h#L165)

<a id="type-4e527a444fb4cc"></a> **`MmaWithReductionTensorOp`**。

<a id="type-4e527a444fb4cc-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L121)

<a id="type-4e527a444fb4cc-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L201)

<a id="type-4e527a444fb4cc-8e1885"></a> 每线程片段类型 `FragmentReduction` 在此特化采用 `Array<ElementC, kReduceKForA ? (Shape::kM / 8) : (Shape::kN / 8)>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L206)

<a id="type-86336560283e65"></a> **`MmaWithReductionTensorOp`**。

<a id="type-86336560283e65-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L121)

<a id="type-86336560283e65-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L201)

<a id="type-86336560283e65-8e1885"></a> 每线程片段类型 `FragmentReduction` 在此特化采用 `Array<ElementC, kReduceKForA ? (Shape::kM / 8) : (Shape::kN / 8)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L206)

<a id="type-3dbd079a5f175f"></a> **`MmaWithReductionTensorOp`**。

<a id="type-3dbd079a5f175f-13677c"></a> 矩阵乘加路径 `ArchMmaOperator` 随 `Policy` 的关联类型 `Operator` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L121)

<a id="type-3dbd079a5f175f-c15de6"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< (Shape::kM + ArchMmaOperator::Shape::kM - 1) / ArchMmaOperator::Shape::kM, (Shape::kN + ArchMmaOperator::Shape::kN - 1) / ArchMmaOperator::Shape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L201)

<a id="type-3dbd079a5f175f-8e1885"></a> 每线程片段类型 `FragmentReduction` 在此特化采用 `Array<ElementC, kReduceKForA ? (Shape::kM / 8) : (Shape::kN / 8)>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L206)

<a id="type-6da316690a855b"></a> **`MmaWithReductionTensorOp::operator()`**。

<a id="type-6da316690a855b-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L233)

<a id="type-6da316690a855b-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L234)

<a id="type-6da316690a855b-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L235)

<a id="type-78450bf401e765"></a> **`MmaWithReductionTensorOp::operator()`**。

<a id="type-78450bf401e765-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L233)

<a id="type-78450bf401e765-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L234)

<a id="type-78450bf401e765-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L235)

<a id="type-582b1c87aeab8f"></a> **`MmaWithReductionTensorOp::operator()`**。

<a id="type-582b1c87aeab8f-060380"></a> 矩阵乘加路径 `MmaOperandA` 随 `ArchMmaOperator` 的关联类型 `FragmentA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L233)

<a id="type-582b1c87aeab8f-fba87e"></a> 矩阵乘加路径 `MmaOperandB` 随 `ArchMmaOperator` 的关联类型 `FragmentB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L234)

<a id="type-582b1c87aeab8f-ebdbac"></a> 矩阵乘加路径 `MmaOperandC` 随 `ArchMmaOperator` 的关联类型 `FragmentC` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/mma_with_reduction_tensor_op.h#L235)

<a id="type-1bc604451e3bbe"></a> **`MoEProblemShape`**。

<a id="type-1bc604451e3bbe-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/group_array_problem_shape.hpp#L84)

<a id="type-b956c4e8b756da"></a> **`MoEProblemShape`**。

<a id="type-b956c4e8b756da-41b2e4"></a> 问题形状类型 `UnderlyingProblemShape` 在此特化采用 `ProblemShape_`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/group_array_problem_shape.hpp#L87)

[返回PORTABLE gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
