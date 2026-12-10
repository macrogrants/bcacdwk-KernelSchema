# SM80 primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-ce1baac72e4b0e"></a> **`ColumnMajorTensorOpMultiplicand64bCrosswise`**。

<a id="type-ce1baac72e4b0e-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L447)

<a id="type-89c519bc3a2ee9"></a> **`ColumnMajorTensorOpMultiplicandCongruous128b`**。

<a id="type-89c519bc3a2ee9-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L714)

<a id="type-dd7b22ba169a8f"></a> **`ColumnMajorTensorOpMultiplicandCongruous64b`**。

<a id="type-dd7b22ba169a8f-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L169)

<a id="type-e5ccb476c46893"></a> **`ColumnMajorTensorOpMultiplicandCrosswise128x4`**。

<a id="type-e5ccb476c46893-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L990)

<a id="type-0d53d46b8e1305"></a> **`RegularTileAccessIterator`**。

<a id="type-0d53d46b8e1305-656dd4"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L253)

<a id="type-0d53d46b8e1305-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L260)

<a id="type-0d53d46b8e1305-f292fb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L346)

<a id="type-0d53d46b8e1305-8241d2"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L628)

<a id="type-0d53d46b8e1305-eff779"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L721)

<a id="type-0d53d46b8e1305-f834eb"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L992)

<a id="type-0d53d46b8e1305-b2775b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1085)

<a id="type-0d53d46b8e1305-5f8c79"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1361)

<a id="type-0d53d46b8e1305-f1c9c3"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorTensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1454)

<a id="type-f26ca89069205c"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicand64bCrosswise, AdvanceRank, ThreadMap_, Alignment>`**。

<a id="type-f26ca89069205c-5ef92b"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicand64bCrosswise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L441)

<a id="type-f26ca89069205c-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L447)

<a id="type-f26ca89069205c-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L449)

<a id="type-5894a08c59f66a"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous128b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-5894a08c59f66a-8929f9"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous128b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L816)

<a id="type-5894a08c59f66a-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L822)

<a id="type-5894a08c59f66a-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L824)

<a id="type-a8fbc414dc4fc5"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous64b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-a8fbc414dc4fc5-1d5403"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCongruous64b`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L77)

<a id="type-a8fbc414dc4fc5-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L83)

<a id="type-a8fbc414dc4fc5-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L85)

<a id="type-c522c787f70c97"></a> **`RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCrosswise128x4, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`**。

<a id="type-c522c787f70c97-10572c"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::TensorOpMultiplicandCrosswise128x4`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1181)

<a id="type-c522c787f70c97-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1187)

<a id="type-c522c787f70c97-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1189)

<a id="type-ae16bc129e354c"></a> **`RowMajorTensorOpMultiplicand64bCrosswise`**。

<a id="type-ae16bc129e354c-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L530)

<a id="type-61e4995917bdbe"></a> **`RowMajorTensorOpMultiplicandCongruous128b`**。

<a id="type-61e4995917bdbe-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L804)

<a id="type-8af66846e84962"></a> **`RowMajorTensorOpMultiplicandCongruous64b`**。

<a id="type-8af66846e84962-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L259)

<a id="type-f1d943f712388b"></a> **`RowMajorTensorOpMultiplicandCrosswise128x4`**。

<a id="type-f1d943f712388b-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L1073)

<a id="type-abd034388d161c"></a> **`TensorOpMultiplicand64bCrosswise`**。

<a id="type-abd034388d161c-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L348)

<a id="type-3d8ec2f9219826"></a> **`TensorOpMultiplicandCongruous128b`**。

<a id="type-3d8ec2f9219826-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L612)

<a id="type-c761378c2a08f1"></a> **`TensorOpMultiplicandCongruous64b`**。

<a id="type-c761378c2a08f1-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L67)

<a id="type-7b81dcef42581e"></a> **`TensorOpMultiplicandCrosswise128x4`**。

<a id="type-7b81dcef42581e-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L893)

[返回SM80 primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-84a9f99af)
