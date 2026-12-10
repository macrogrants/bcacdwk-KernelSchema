# PORTABLE epilogue · 构建器与关联类型（8）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-942962323eb53b"></a> **`TileIteratorTensorOpMixed`**。

<a id="type-942962323eb53b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L76)

<a id="type-942962323eb53b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L79)

<a id="type-bf0e15c302f31e"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, float, 32, 8, 16, 8>`**。

<a id="type-bf0e15c302f31e-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L713)

<a id="type-bf0e15c302f31e-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L716)

<a id="type-574b653c8ff333"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, float, 32, 8, 16, 8>`**。

<a id="type-574b653c8ff333-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L713)

<a id="type-574b653c8ff333-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L716)

<a id="type-2ff6bb542cc57b"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, float, 32, 8, 8, 8>`**。

<a id="type-2ff6bb542cc57b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L908)

<a id="type-2ff6bb542cc57b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L911)

<a id="type-1de77deff24433"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, float, 32, 8, 8, 8>`**。

<a id="type-1de77deff24433-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L908)

<a id="type-1de77deff24433-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L911)

<a id="type-af39d6d9e85a87"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, int32_t, 32, OutputSizeBits, 16, 8, true>`**。

<a id="type-af39d6d9e85a87-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L323)

<a id="type-af39d6d9e85a87-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L326)

<a id="type-9fde9477c4e88b"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, int32_t, 32, OutputSizeBits, 16, 8, true>`**。

<a id="type-9fde9477c4e88b-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L323)

<a id="type-9fde9477c4e88b-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L326)

<a id="type-d401a72b37f372"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, int32_t, 32, OutputSizeBits, 16, 8, true>`**。

<a id="type-d401a72b37f372-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L329)

<a id="type-d401a72b37f372-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L332)

<a id="type-311d0c670d32e4"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, int32_t, 32, OutputSizeBits, 8, 8, true>`**。

<a id="type-311d0c670d32e4-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L524)

<a id="type-311d0c670d32e4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L527)

<a id="type-70db257d100a92"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, int32_t, 32, OutputSizeBits, 8, 8, true>`**。

<a id="type-70db257d100a92-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L524)

<a id="type-70db257d100a92-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L527)

<a id="type-04af9973d54a92"></a> **`TileIteratorTensorOpMixed<WarpShape_, OperatorShape_, int32_t, 32, OutputSizeBits, 8, 8, true>`**。

<a id="type-04af9973d54a92-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L536)

<a id="type-04af9973d54a92-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_tensor_op_mixed.h#L539)

<a id="type-df7d13e34c5c33"></a> **`TileIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>::add_pointer_offset`**。

<a id="type-df7d13e34c5c33-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L262)

<a id="type-df7d13e34c5c33-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L264)

<a id="type-df7d13e34c5c33-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L266)

<a id="type-7a87909c9130d3"></a> **`TileIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>::add_pointer_offset`**。

<a id="type-7a87909c9130d3-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L262)

<a id="type-7a87909c9130d3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L264)

<a id="type-7a87909c9130d3-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L266)

<a id="type-0e14c5c2f79647"></a> **`TileIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>::add_pointer_offset`**。

<a id="type-0e14c5c2f79647-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L262)

<a id="type-0e14c5c2f79647-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L264)

<a id="type-0e14c5c2f79647-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L266)

<a id="type-a686e1fc3aa7a8"></a> **`TileIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>::add_pointer_offset`**。

<a id="type-a686e1fc3aa7a8-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L71)

<a id="type-a686e1fc3aa7a8-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L73)

<a id="type-a686e1fc3aa7a8-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L75)

<a id="type-900d8abbedc0b4"></a> **`TileIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>::add_pointer_offset`**。

<a id="type-900d8abbedc0b4-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L71)

<a id="type-900d8abbedc0b4-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L73)

<a id="type-900d8abbedc0b4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L75)

<a id="type-5bd36231817fa4"></a> **`TileIteratorVoltaTensorOp<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>::add_pointer_offset`**。

<a id="type-5bd36231817fa4-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L71)

<a id="type-5bd36231817fa4-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L73)

<a id="type-5bd36231817fa4-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_volta_tensor_op.h#L75)

<a id="type-c4b64438e2e0bc"></a> **`TileIteratorWmmaTensorOp<WarpShape_, OperatorShape_, OperatorFragment_, layout::RowMajor>`**。

<a id="type-c4b64438e2e0bc-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_wmma_tensor_op.h#L76)

<a id="type-c4b64438e2e0bc-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/tile_iterator_wmma_tensor_op.h#L83)

<a id="type-baad495645a688"></a> **`TileIteratorWmmaTensorOp<WarpShape_, OperatorShape_, OperatorFragment_, layout::RowMajor>`**。

<a id="type-baad495645a688-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_wmma_tensor_op.h#L76)

<a id="type-baad495645a688-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/tile_iterator_wmma_tensor_op.h#L83)

<a id="type-9c04d2adbe4e54"></a> **`TileIteratorWmmaTensorOp<WarpShape_, OperatorShape_, OperatorFragment_, layout::RowMajor>`**。条件 `编译分支 !(defined(__clang__) && defined(__CUDA__))`。

<a id="type-9c04d2adbe4e54-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/warp/tile_iterator_wmma_tensor_op.h#L78)

<a id="type-9c04d2adbe4e54-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/warp/tile_iterator_wmma_tensor_op.h#L85)

<a id="type-66dcabcd335350"></a> **`TileIteratorWmmaTensorOp<WarpShape_, OperatorShape_, OperatorFragment_, layout::RowMajor>`**。条件 `编译分支 !(defined(__clang__) && defined(__CUDA__))`。

<a id="type-66dcabcd335350-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_wmma_tensor_op.h#L78)

<a id="type-66dcabcd335350-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/tile_iterator_wmma_tensor_op.h#L85)

<a id="type-a21aa3d6c39566"></a> **`VisitorCompute::Callbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-a21aa3d6c39566-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_compute.hpp#L74)

<a id="type-39fb7918e05a08"></a> **`VisitorCompute::Callbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-39fb7918e05a08-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_compute.hpp#L74)

<a id="type-df1681beee4dd5"></a> **`VisitorCompute::Callbacks::Array<ElementOutput, FragmentSize> visit`**。

<a id="type-df1681beee4dd5-4987bd"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `typename remove_cvref_t<decltype(frg_input)>::Element`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_compute.hpp#L74)

<a id="type-919d6c4e475f7d"></a> **`VisitorRowReduction`**。

<a id="type-919d6c4e475f7d-700b21"></a> 共享缓冲结构 `SharedStorageShape` 在此特化采用 `decltype(select<0,1,2,3,5,8,10>(typename ThreadMap::ThreadMapShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L419)

<a id="type-bd63fa4dac953e"></a> **`VisitorRowReduction`**。

<a id="type-bd63fa4dac953e-700b21"></a> 共享缓冲结构 `SharedStorageShape` 在此特化采用 `decltype(select<0,1,2,3,5,8,10>(typename ThreadMap::ThreadMapShape{}))`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L401)

<a id="type-f02bdba5a5c485"></a> **`VisitorRowReduction`**。

<a id="type-f02bdba5a5c485-700b21"></a> 共享缓冲结构 `SharedStorageShape` 在此特化采用 `decltype(select<0,1,2,3,5,8,10>(typename ThreadMap::ThreadMapShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/fusion/visitor_store.hpp#L419)

<a id="type-af97c06e093c46"></a> **`VoltaTensorOpPolicy<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>`**。

<a id="type-af97c06e093c46-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L132)

<a id="type-af97c06e093c46-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L134)

<a id="type-af97c06e093c46-ef5652"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / InstructionShape::kM, InterleavedTileShape::kN / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L140)

<a id="type-af97c06e093c46-d294ae"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< WarpShape::kM / InterleavedTileShape::kM, WarpShape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L146)

<a id="type-af97c06e093c46-29b07a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< ElementC, TileIterations::kCount * MmaIterations::kCount * kElementsPerMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L184)

<a id="type-e0596edd7fefdd"></a> **`VoltaTensorOpPolicy<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>`**。

<a id="type-e0596edd7fefdd-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L132)

<a id="type-e0596edd7fefdd-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L134)

<a id="type-e0596edd7fefdd-ef5652"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / InstructionShape::kM, InterleavedTileShape::kN / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L140)

<a id="type-e0596edd7fefdd-d294ae"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< WarpShape::kM / InterleavedTileShape::kM, WarpShape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L146)

<a id="type-e0596edd7fefdd-29b07a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< ElementC, TileIterations::kCount * MmaIterations::kCount * kElementsPerMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L184)

<a id="type-2e769b809bebb3"></a> **`VoltaTensorOpPolicy<WarpShape_, gemm::GemmShape<32, 32, 4>, float, layout::RowMajor>`**。

<a id="type-2e769b809bebb3-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L132)

<a id="type-2e769b809bebb3-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L134)

<a id="type-2e769b809bebb3-ef5652"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / InstructionShape::kM, InterleavedTileShape::kN / InstructionShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L140)

<a id="type-2e769b809bebb3-d294ae"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< WarpShape::kM / InterleavedTileShape::kM, WarpShape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L146)

<a id="type-2e769b809bebb3-29b07a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< ElementC, TileIterations::kCount * MmaIterations::kCount * kElementsPerMma>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L184)

<a id="type-6d6d8e7497b2bd"></a> **`VoltaTensorOpPolicy<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>`**。

<a id="type-6d6d8e7497b2bd-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L69)

<a id="type-6d6d8e7497b2bd-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L71)

<a id="type-6d6d8e7497b2bd-ef5652"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / InstructionShape::kM, InterleavedTileShape::kN / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L77)

<a id="type-6d6d8e7497b2bd-d294ae"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< WarpShape::kM / InterleavedTileShape::kM, WarpShape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L83)

<a id="type-6d6d8e7497b2bd-29b07a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< ElementC, TileIterations::kCount * MmaIterations::kCount * kElementsPerMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L118)

<a id="type-9292ff32fc4245"></a> **`VoltaTensorOpPolicy<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>`**。

<a id="type-9292ff32fc4245-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L69)

<a id="type-9292ff32fc4245-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L71)

<a id="type-9292ff32fc4245-ef5652"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / InstructionShape::kM, InterleavedTileShape::kN / InstructionShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L77)

<a id="type-9292ff32fc4245-d294ae"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< WarpShape::kM / InterleavedTileShape::kM, WarpShape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L83)

<a id="type-9292ff32fc4245-29b07a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< ElementC, TileIterations::kCount * MmaIterations::kCount * kElementsPerMma>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L118)

<a id="type-a0488329644d6c"></a> **`VoltaTensorOpPolicy<WarpShape_, gemm::GemmShape<32, 32, 4>, half_t, layout::RowMajor>`**。

<a id="type-a0488329644d6c-67b56f"></a> `InterleavedTileShape` 的M/N/K 形状在该实例绑定为 32×32×4。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L69)

<a id="type-a0488329644d6c-6dd63d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 行主序。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L71)

<a id="type-a0488329644d6c-ef5652"></a> 矩阵乘加路径 `MmaIterations` 在此特化采用 `MatrixShape< InterleavedTileShape::kM / InstructionShape::kM, InterleavedTileShape::kN / InstructionShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L77)

<a id="type-a0488329644d6c-d294ae"></a> 迭代计数配置 `TileIterations` 在此特化采用 `MatrixShape< WarpShape::kM / InterleavedTileShape::kM, WarpShape::kN / InterleavedTileShape::kN >`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L83)

<a id="type-a0488329644d6c-29b07a"></a> 累加器表示 `AccumulatorTile` 在此特化采用 `Array< ElementC, TileIterations::kCount * MmaIterations::kCount * kElementsPerMma>`。 [具体特化](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/warp/volta_tensor_op_policy.h#L118)

[返回PORTABLE epilogue 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
