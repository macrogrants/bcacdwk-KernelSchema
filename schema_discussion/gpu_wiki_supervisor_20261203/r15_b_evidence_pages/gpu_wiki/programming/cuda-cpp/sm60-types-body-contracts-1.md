# SM60 · 类型如何绑定到实现（1）

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-8e066237b6b843"></a> `DilationShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L176)

<a id="body-a1c45461724566"></a> `DilationShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L378)

<a id="body-71b81d9c89d513"></a> `DilationShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L176)

<a id="body-03456f64a4cf5f"></a> `DilationShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `1`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L378)

<a id="body-031f47fe270ced"></a> `DilationShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `2`, `2`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L277)

<a id="body-fe7f23f29fa240"></a> `DilationShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `2`, `2`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L479)

<a id="body-d3a98fb08e7500"></a> `DilationShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `2`, `2`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L277)

<a id="body-ad5c1bc9dbf2c2"></a> `DilationShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `2`, `2`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L479)

<a id="body-d6d9871f97177e"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L196)

<a id="body-fa8d80e9a76294"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L293)

<a id="body-883dbc01fa5be9"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L391)

<a id="body-88c78b274bd3cc"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L196)

<a id="body-986e931e740375"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L293)

<a id="body-6b2a0495774690"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L391)

<a id="body-83e69aa78333ca"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L181)

<a id="body-0688d0e1cf5cdf"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L282)

<a id="body-fe2afb33e80654"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L383)

<a id="body-d65ff0b872c90c"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L484)

<a id="body-af6ca82fb0c45f"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L181)

<a id="body-21c37d03780fd8"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L282)

<a id="body-317c414caea866"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L383)

<a id="body-f31eb4c8d4fd24"></a> `EpilogueOp` 通过 `LinearCombination` 控制回写和归约，模板实参按此版声明的顺序为 `ElementOutput`, `kEpilogueElementsPerAccess`, `ElementAccumulator`, `ElementComputeEpilogue`, `cutlass::epilogue::thread::ScaleType::Default`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L484)

<a id="body-59b84dc7fdd957"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `3`, `3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L166)

<a id="body-cf38eb3e83f673"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `3`, `3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L166)

<a id="body-2c3ed438c1609c"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `3`, `3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L149)

<a id="body-3abbd4f0904f3a"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `3`, `3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L250)

<a id="body-5c92394ac52709"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `3`, `3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L149)

<a id="body-b94bafacdb68fa"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `3`, `3`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L250)

<a id="body-b513772d5d71ea"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `5`, `37`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L361)

<a id="body-b73be369972cb1"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `5`, `37`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L361)

<a id="body-6893f87eb1a357"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `5`, `5`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L263)

<a id="body-1d593e44d3d8f1"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `5`, `5`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L263)

<a id="body-1807020a6830fb"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `5`, `5`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L351)

<a id="body-758e0c5968e181"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `5`, `5`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L452)

<a id="body-4c15207bd8dda1"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `5`, `5`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L351)

<a id="body-8fdb5645c0407b"></a> `FilterShape` 通过 `MatrixShape` 构造层级的形状，模板实参按此版声明的顺序为 `5`, `5`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L452)

<a id="body-ccf7e05a38121e"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 8, 8>`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm60.cu#L76)

<a id="body-0f6a6cae44bf0c"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 8, 8>`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm60.cu#L76)

<a id="body-4a92183e3797db"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm60.cu#L100)

<a id="body-23978e42b27c04"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 8>`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm60.cu#L100)

<a id="body-1c986b4e71310c"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm60.cu#L126)

<a id="body-1b3105d5d0587b"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 32, 8>`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm60.cu#L126)

<a id="body-c3c20b1ada8c81"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm60.cu#L52)

<a id="body-b03ff870d04e91"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `cutlass::half_t`, `cutlass::layout::RowMajor`, `cutlass::half_t`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm60.cu#L52)

<a id="body-82dba9a9fc1c20"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L157)

<a id="body-871015b39b966e"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L254)

<a id="body-1ab8239486bd45"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L352)

<a id="body-a65f630adde4cf"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L157)

<a id="body-060d9192337e32"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L254)

<a id="body-573205102a8081"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L352)

<a id="body-06796dec420cfb"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L140)

<a id="body-979d36488f0fc5"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L241)

<a id="body-c2b9cdd6b7e150"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L342)

<a id="body-465b6557eba3f9"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L443)

<a id="body-4be9f1d5786dc9"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L140)

<a id="body-126c55b96d6a0d"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L241)

<a id="body-793a1e0c6245b8"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L342)

<a id="body-032e61b661bd7d"></a> `SmArch` 在编译时由 `cutlass::arch` 的 `Sm60` 决定，当前声明没有再固定布局或元素数。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L443)

<a id="body-2079de6b8542ce"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L179)

<a id="body-f90697624c74e4"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L276)

<a id="body-ca6b8b6674656f"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L374)

<a id="body-d49431a7e02968"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L179)

<a id="body-3858d8dc04bf1d"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L276)

<a id="body-4060af5cdc799d"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L374)

<a id="body-34755e32d7c6d6"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L162)

<a id="body-6e54413d6e837c"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L263)

<a id="body-351e1b55640e03"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L364)

<a id="body-3ea450e19a4380"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L465)

<a id="body-3b1e844b7201b0"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L162)

<a id="body-055ceef240be93"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L263)

<a id="body-6de1eecfb296ad"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L364)

<a id="body-fb65b481ae1e01"></a> `SwizzleThreadBlock` 通过 `DepthwiseDirect2dConvIdentityThreadblockSwizzle` 选择 CTA/warp 内的参与者映射，模板实参按此版声明的顺序为 `1`, `ThreadBlockOutputShape::kN`, `ThreadBlockOutputShape::kH`, `ThreadBlockOutputShape::kW`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L465)

<a id="body-b56cd14eda3d7c"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L163)

<a id="body-c9f01aaacfeb9d"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L260)

<a id="body-531eff0b54cccf"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L358)

<a id="body-f066622b55f65c"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L163)

<a id="body-da9e48dbea07b4"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L260)

<a id="body-bf2186f2c88777"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L358)

<a id="body-d5aafc2b1294f5"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L146)

<a id="body-8172ab76a880af"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L247)

<a id="body-848987522c98bb"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L348)

<a id="body-4852a0aa9ca8f7"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L449)

<a id="body-5f67a465b26bdf"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L146)

<a id="body-9f3bb6ad922f46"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L247)

<a id="body-ba5e84d33b3bc5"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L348)

<a id="body-ce63b6a0fa684d"></a> `ThreadBlockOutputShape` 通过 `TensorNHWCShape` 构造层级的形状，模板实参按此版声明的顺序为 `1`, `8`, `8`, `groups_per_cta`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L449)

<a id="body-52421a8e4c357a"></a> `Mma`。`ArchMmaOperator` 通过 `conditional` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `use_optimized`, `detail::Mma_HFMA2<Shape, LayoutA, LayoutB, LayoutC, use_outer_prod>`, `MmaGeneric <Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L1065)

<a id="body-45aca4ca2ae521"></a> `Mma`。`ArchMmaOperator` 通过 `conditional` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `use_optimized`, `detail::Mma_HFMA2<Shape, LayoutA, LayoutB, LayoutC, use_outer_prod>`, `MmaGeneric <Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/thread/mma_sm60.h#L1048)

<a id="body-7368349648c800"></a> `Mma`。`ArchMmaOperator` 通过 `conditional` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `use_optimized`, `detail::Mma_HFMA2<Shape, LayoutA, LayoutB, LayoutC, use_outer_prod>`, `MmaGeneric <Shape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC, Operator>`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/thread/mma_sm60.h#L1048)

<a id="body-efcfc220c35eb3"></a> `Mma`。`TransposeMma` 通过 `Mma` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `GemmShapeTranspose<Shape>`, `half_t`, `layout::LayoutTranspose<LayoutB>::type`, `half_t`, `layout::LayoutTranspose<LayoutA>::type`, `half_t`, `layout::ColumnMajor`, `arch::OpMultiplyAdd`, `bool`。 [具体调用点](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/thread/mma_sm60.h#L1142)

[返回SM60 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
