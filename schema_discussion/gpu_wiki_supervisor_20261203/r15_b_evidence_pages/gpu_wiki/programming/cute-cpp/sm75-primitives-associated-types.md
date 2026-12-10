# SM75 primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-ef51acd54bab0c"></a> **`ColumnMajorTensorOpMultiplicandCongruous`**。

<a id="type-ef51acd54bab0c-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L459)

<a id="type-92b4747abd9b3e"></a> **`ColumnMajorTensorOpMultiplicandCrosswise`**。

<a id="type-92b4747abd9b3e-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L774)

<a id="type-b77ff66b82bfb4"></a> **`RowMajorTensorOpMultiplicandCongruous`**。

<a id="type-b77ff66b82bfb4-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L566)

<a id="type-cee9e06e397828"></a> **`RowMajorTensorOpMultiplicandCrosswise`**。

<a id="type-cee9e06e397828-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L875)

<a id="type-f1dbea1d61aae1"></a> **`TensorOpMultiplicand`**。

<a id="type-f1dbea1d61aae1-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L71)

<a id="type-f1dbea1d61aae1-7a57eb"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<kTileShapeContiguous, kTileShapeStride>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L109)

<a id="type-fc890303a01ff0"></a> **`TensorOpMultiplicandColumnMajorInterleaved`**。

<a id="type-fc890303a01ff0-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L976)

<a id="type-213d26b210891b"></a> **`TensorOpMultiplicandCongruous`**。

<a id="type-213d26b210891b-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L244)

<a id="type-f36c2016725b71"></a> **`TensorOpMultiplicandCongruous<32, Crosswise>`**。

<a id="type-f36c2016725b71-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L347)

<a id="type-f36c2016725b71-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L357)

<a id="type-48d2217dc28ce3"></a> **`TensorOpMultiplicandCrosswise`**。

<a id="type-48d2217dc28ce3-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L672)

<a id="type-d593713414f6d2"></a> **`TensorOpMultiplicandRowMajorInterleaved`**。

<a id="type-d593713414f6d2-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm75.h#L1081)

[返回SM75 primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-a39db17c2)
