# PORTABLE · 类型如何绑定到实现（9）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-fc54a4cedf5d15"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/46_depthwise_simt_conv2dfprop/depthwise_simt_conv2dfprop.cu#L100)

<a id="body-7f61c4ad675e60"></a> `ThreadMap` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::layout::PitchLinearShape<EXAMPLE_MATRIX_ROW, EXAMPLE_MATRIX_COL>`, `32`, `cutlass::layout::PitchLinearShape<8, 4>`, `8`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/02_dump_reg_shmem/dump_reg_shmem.cu#L152)

<a id="body-5ac0d51e38cd77"></a> `ThreadMap` 通过 `PitchLinearWarpRakedThreadMap` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `cutlass::layout::PitchLinearShape<EXAMPLE_MATRIX_ROW, EXAMPLE_MATRIX_COL>`, `32`, `cutlass::layout::PitchLinearShape<8, 4>`, `8`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/02_dump_reg_shmem/dump_reg_shmem.cu#L152)

<a id="body-a3fff86c66d414"></a> `TiledCopy` 通过 `make_tiled_copy` 由 atom 和线程/值布局构造搬运映射。参与该映射的实参包括 `Shape`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L333)

<a id="body-21c85743a7a62a"></a> `TiledCopy` 通过 `make_tiled_copy` 由 atom 和线程/值布局构造搬运映射。参与该映射的实参包括 `Shape`, `_1`；它们改变时须重新检查分区与底层空间。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemv/hgemv_cute.cu#L369)

<a id="body-2e796100d86eb4"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L74)

<a id="body-d03bf17b715069"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L133)

<a id="body-a7828735027dff"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L192)

<a id="body-68258e15cda266"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L251)

<a id="body-a57b5286805ceb"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L310)

<a id="body-b3de629dfb9a48"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L369)

<a id="body-b6f49c806918fb"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L428)

<a id="body-ca06fa68a53804"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L488)

<a id="body-71076dfead13ae"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L548)

<a id="body-f9fcb46cdcd22d"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L609)

<a id="body-ea8e48ba7c4c54"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L668)

<a id="body-b8818466373c88"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L727)

<a id="body-9367c17fd61918"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L786)

<a id="body-6bacb149423d25"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L845)

<a id="body-cfb76a853ae8f7"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L904)

<a id="body-95089125656fec"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L963)

<a id="body-975b5c4cc077ec"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1022)

<a id="body-a5ef59b56e4a1e"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L74)

<a id="body-3c960ba0750953"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L133)

<a id="body-4225ffda9eea03"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L192)

<a id="body-da6641d908393d"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L251)

<a id="body-11cf0a4db3a024"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L310)

<a id="body-1b17235035e738"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L369)

<a id="body-7268b2069d98c9"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L428)

<a id="body-fb117b533720f3"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L488)

<a id="body-d5b2d72b9ae52c"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L548)

<a id="body-ff73b22ec05718"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L609)

<a id="body-60d133d2b8ebe3"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L668)

<a id="body-4bd146e8edcfcd"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L727)

<a id="body-2ef60048bd7661"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L786)

<a id="body-542f132ecceee9"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L845)

<a id="body-730eba6e2a0b87"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L904)

<a id="body-87642afecc1b1c"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L963)

<a id="body-7e04a8763d1e37"></a> `WarpMmaTensorOp` 通过 `DefaultMmaTensorOp` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `WarpShape`, `InstructionShape`, `Element`, `LayoutA`, `Element`, `LayoutB`, `ElementAccumulator`, `cutlass::layout::RowMajor`, `cutlass::arch::OpMultiplyAddSaturate`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_tensor_op.cu#L1022)

<a id="body-a71b6d9ed57cde"></a> `_Hierarchy` 在编译时由 `_Config` 的 `hierarchy_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/launch.h#L90)

<a id="body-42b9110587843b"></a> `__cuda_error_t` 在编译时由 `` 的 `cudaError_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__exception/cuda_error.h#L38)

<a id="body-0ccfc9920d2df3"></a> `block_exchange_storage_t` 在编译时由 `block_exchange_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L198)

<a id="body-1788891f0f544b"></a> `block_load_storage_t` 在编译时由 `block_load_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L195)

<a id="body-832e786ac93b04"></a> `block_radix_sort_storage_t` 在编译时由 `block_radix_sort_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L207)

<a id="body-1cf03ee93b4f0d"></a> `block_reduce_storage_t` 在编译时由 `block_reduce_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L201)

<a id="body-a8749742b56a89"></a> `block_scan_storage_t` 在编译时由 `block_scan_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L204)

<a id="body-22b6ae31f28f67"></a> `block_store_storage_t` 在编译时由 `block_store_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L210)

<a id="body-ebe117a88d97d8"></a> `device_memory_resource` 在编译时由 `thrust::system::__THRUST_DEVICE_SYSTEM_NAMESPACE` 的 `memory_resource` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/mr/device_memory_resource.h#L28)

<a id="body-87f09ddf133a29"></a> `device_system_tag` 在编译时由 `thrust::system::__THRUST_DEVICE_SYSTEM_NAMESPACE` 的 `tag` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/detail/device_system_tag.h#L28)

<a id="body-44f8438b4862e0"></a> `extents` 在编译时由 `Mapping` 的 `extents_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/layout_stride/no_unique_address.pass.cpp#L20)

<a id="body-6170220f092a86"></a> `memory_location` 在编译时由 `` 的 `cudaMemLocation` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__runtime/types.h#L34)

<a id="body-a29d574fa3d9bc"></a> `memory_resource` 在编译时由 `memory_pool` 的 `reference_type` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L357)

<a id="body-88810a36f51314"></a> `mma_atom_shape` 在编译时由 `mma_traits` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L26)

<a id="body-b247459c61fdd7"></a> `mma_atom_shape` 在编译时由 `mma_traits` 的 `Shape_MNK` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cutlass/hgemm_mma_stage_tn_cute.cu#L258)

<a id="body-c7020ec3f85e99"></a> `sample_t` 在编译时由 `std` 的 `int32_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_histogram.cpp#L345)

<a id="body-fb14efb727aadc"></a> `scalar_t` 在编译时由 `at` 的 `BFloat16` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L23)

<a id="body-aac26d2f74b5ef"></a> `scalar_t` 在编译时由 `at` 的 `Half` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/fused_dense_lib/fused_dense.cpp#L18)

<a id="body-ef9b96bf99c015"></a> `scalar_t` 在编译时由 `cutlass` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L48)

<a id="body-8c7c1fb1254323"></a> `scalar_t` 在编译时由 `cutlass` 的 `bfloat16_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L48)

<a id="body-066c3b5730f34c"></a> `scalar_t` 在编译时由 `cutlass` 的 `half_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L45)

<a id="body-d7cf2336bb4ea1"></a> `scalar_t` 在编译时由 `cutlass` 的 `half_t` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm_kernel_utils.h#L45)

<a id="body-f83187ed0a39c8"></a> `warp_exchange_storage_t` 在编译时由 `warp_exchange_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L112)

<a id="body-6ca32f53efc36a"></a> `warp_load_storage_t` 在编译时由 `warp_load_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L109)

<a id="body-12751f80177558"></a> `warp_merge_sort_storage_t` 在编译时由 `warp_merge_sort_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L118)

<a id="body-a5ae35242d797a"></a> `warp_reduce_storage_t` 在编译时由 `warp_reduce_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L115)

<a id="body-84f5421ee9a1b5"></a> `warp_scan_storage_t` 在编译时由 `warp_scan_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L121)

<a id="body-7f05d061e98adb"></a> `warp_store_storage_t` 在编译时由 `warp_store_t` 的 `TempStorage` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_nvrtc.cu#L124)

<a id="body-657f369ec736ef"></a> 在 `run_flash_mla_combine_kernel` 实例中显式绑定 `cutlass::bfloat16_t`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L210)

<a id="body-bef0e7cf3a80c2"></a> 在 `run_flash_mla_combine_kernel` 实例中显式绑定 `cutlass::half_t`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L213)

<a id="body-75be199afc8fb3"></a> 在 `run_flash_splitkv_mla_kernel` 实例中显式绑定 `cutlass::bfloat16_t`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L176)

<a id="body-cc8c97ccfe97f5"></a> 在 `run_flash_splitkv_mla_kernel` 实例中显式绑定 `cutlass::half_t`。选择到其他模板参数会得到不同实例，实际构建与运行须分别核。 [具体调用点](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/api/dense_decode.h#L181)

<a id="body-738432a2b3fd75"></a> `AccumLambdaIteratorSm70`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `cutlass::platform::is_same<Element, float>::value`, `cutlass::MatrixShape<2, 2>`, `cutlass::MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L133)

<a id="body-33e8189285fbf7"></a> `AccumLambdaIteratorSm70`。`EleShapePerPatial` 通过 `conditional` 构造层级的形状，模板实参按此版声明的顺序为 `cutlass::platform::is_same<Element, float>::value`, `cutlass::MatrixShape<2, 2>`, `cutlass::MatrixShape<1, 4>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/gemm/mma_accum_lambda_iterator.h#L133)

<a id="body-812023c70999f1"></a> `AccumulatorSharedStorage`。`AccumulatorSharedStorage0` 通过 `AccumulatorSharedStorage` 持有累加值，模板实参按此版声明的顺序为 `Shape0`, `SmemAccumulatorIterator0::Element`, `SmemAccumulatorIterator0::TensorLayout`, `SmemAccumulatorIterator0::Padding`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base_smem_accumulator.h#L145)

<a id="body-eebf54e4e2e084"></a> `AccumulatorSharedStorage`。`AccumulatorSharedStorage0` 通过 `AccumulatorSharedStorage` 持有累加值，模板实参按此版声明的顺序为 `Shape0`, `SmemAccumulatorIterator0::Element`, `SmemAccumulatorIterator0::TensorLayout`, `SmemAccumulatorIterator0::Padding`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base_smem_accumulator.h#L145)

<a id="body-1e7879569dd906"></a> `AccumulatorSharedStorage`。`ShapeAccum` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Padding::kRow`, `Shape::kN + Padding::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base_smem_accumulator.h#L114)

<a id="body-93ac8166532895"></a> `AccumulatorSharedStorage`。`ShapeAccum` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `Shape::kM + Padding::kRow`, `Shape::kN + Padding::kColumn`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/b2b_mma_base_smem_accumulator.h#L114)

<a id="body-a20310066b42ec"></a> `AdjacentDifferencePolicy`。策略类型 `AdjacentDifferencePolicy` 在此特化采用 `AgentAdjacentDifferencePolicy<128, Nominal8BItemsToItems<ValueT>(7), BLOCK_LOAD_WARP_TRANSPOSE, MayAlias ? LOAD_CA : LOAD_LDG, BLOCK_STORE_WARP_TRANSPOSE>`。 [具体调用点](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_adjacent_difference.cuh#L31)

<a id="body-1db378a966511e"></a> `AmpereUnpredicatedFprop`。`CollectiveMainloop` 通过 `CollectiveMma` 控制乘加主循环，模板实参按此版声明的顺序为 `cutlass::gemm::MainloopSm80CpAsyncUnpredicated<PIPE::value>`, `Shape<TileM,TileN,TileK>`, `ElementFlt`, `Underscore`, `ElementAct`, `Underscore`, `TiledMma`, `GmemTiledCopyFlt`, `SmemLayoutAtomFlt`, `SmemCopyAtomFlt`, `cute::identity`, `GmemTiledCopyAct`, `SmemLayoutAtomAct`, `SmemCopyAtomAct`, `cute::identity`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L186)

<a id="body-def4f82280b7fd"></a> `AmpereUnpredicatedFprop`。`CollectiveMainloop` 通过 `CollectiveMma` 控制乘加主循环，模板实参按此版声明的顺序为 `cutlass::gemm::MainloopSm80CpAsyncUnpredicated<PIPE::value>`, `Shape<TileM,TileN,TileK>`, `ElementFlt`, `Underscore`, `ElementAct`, `Underscore`, `TiledMma`, `GmemTiledCopyFlt`, `SmemLayoutAtomFlt`, `SmemCopyAtomFlt`, `cute::identity`, `GmemTiledCopyAct`, `SmemLayoutAtomAct`, `SmemCopyAtomAct`, `cute::identity`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/59_ampere_gather_scatter_conv/ampere_conv_kernel.h#L186)

<a id="body-4be5c3e59097a9"></a> `B2bFusedGroupedGemmRun`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `B2bGemm::ElementA`, `B2bGemm::LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L146)

<a id="body-181f87fa509758"></a> `B2bFusedGroupedGemmRun`。`HostTensorA` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `B2bGemm::ElementA`, `B2bGemm::LayoutA`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L146)

<a id="body-179c43955934e9"></a> `B2bFusedGroupedGemmRun`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `B2bGemm::ElementB`, `B2bGemm::LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L147)

<a id="body-5d169a77683d0a"></a> `B2bFusedGroupedGemmRun`。`HostTensorB` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `B2bGemm::ElementB`, `B2bGemm::LayoutB`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L147)

<a id="body-1e88fab04c3277"></a> `B2bFusedGroupedGemmRun`。`HostTensorBias` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementCompute`, `B2bGemm::LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L151)

<a id="body-3fe258e880695f"></a> `B2bFusedGroupedGemmRun`。`HostTensorBias` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementCompute`, `B2bGemm::LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L151)

<a id="body-03b54006d21549"></a> `B2bFusedGroupedGemmRun`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `B2bGemm::ElementC`, `B2bGemm::LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L148)

<a id="body-732b452e40e7bd"></a> `B2bFusedGroupedGemmRun`。`HostTensorC` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `B2bGemm::ElementC`, `B2bGemm::LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L148)

<a id="body-0934e47bd9f56a"></a> `B2bFusedGroupedGemmRun`。`HostTensorZ` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `B2bGemm::LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L150)

<a id="body-08faf9b9ae70db"></a> `B2bFusedGroupedGemmRun`。`HostTensorZ` 通过 `HostTensor` 将元素、存储和布局组合成 tensor，模板实参按此版声明的顺序为 `ElementAccumulator`, `B2bGemm::LayoutC`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/b2b_grouped_gemm_run.h#L150)

[返回PORTABLE 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
