# SM61 · 类型如何绑定到实现

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-95a2c7f09a1f63"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<128, 64, 4>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L162)

<a id="body-7bde49ac8b6d57"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<128, 64, 4>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L162)

<a id="body-5b35d8aed57c7a"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 4, 4>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L95)

<a id="body-1dd5e2470ad9c6"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 4, 4>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L95)

<a id="body-ce0e0a06179086"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 8, 4>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L117)

<a id="body-b198c47aabbba3"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<16, 8, 4>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L117)

<a id="body-161bca97dbac20"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 16>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L139)

<a id="body-cb9c11498ea358"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<32, 16, 16>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L139)

<a id="body-a080e3b9a18e5a"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 64, 8>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L184)

<a id="body-8c19525ac739d1"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<64, 64, 8>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L184)

<a id="body-498b9fb2164bfe"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L51)

<a id="body-3385e83b472d1d"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/gemm_sm61.cu#L73)

<a id="body-13ac8c1f3fffa7"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L51)

<a id="body-8e44ba1e3888be"></a> `Mma` 通过 `MmaSimt` 选择阶段中的矩阵乘加组成，模板实参按此版声明的顺序为 `cutlass::gemm::GemmShape<8, 4, 8>`, `int8_t`, `cutlass::layout::ColumnMajorInterleaved<4>`, `int8_t`, `cutlass::layout::RowMajorInterleaved<4>`, `int`, `cutlass::layout::ColumnMajor`, `Policy`。 [具体调用点](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/gemm_sm61.cu#L73)

[返回SM61 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
