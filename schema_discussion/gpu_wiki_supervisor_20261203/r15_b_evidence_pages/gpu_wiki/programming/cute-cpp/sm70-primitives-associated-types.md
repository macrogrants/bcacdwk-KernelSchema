# SM70 primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e2c5e56b6208ae"></a> **`::add_pointer_offset`**。

<a id="type-e2c5e56b6208ae-56bf41"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCrosswise<sizeof_bits<Element_>::value, Shape::kContiguous>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1040)

<a id="type-e2c5e56b6208ae-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1048)

<a id="type-4600e41aa0db2e"></a> **`ColumnMajorVoltaTensorOpMultiplicandBCongruous`**。

<a id="type-4600e41aa0db2e-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L553)

<a id="type-45b4a1df2f9995"></a> **`ColumnMajorVoltaTensorOpMultiplicandCongruous`**。

<a id="type-45b4a1df2f9995-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L216)

<a id="type-c1706f4e6a09b5"></a> **`ColumnMajorVoltaTensorOpMultiplicandCrosswise`**。

<a id="type-c1706f4e6a09b5-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L872)

<a id="type-e24e93aed38f37"></a> **`RegularTileIterator`**。

<a id="type-e24e93aed38f37-3a0429"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L89)

<a id="type-e24e93aed38f37-994071"></a> 坐标步长 `StrideIndex` 随 `Layout::Stride` 的关联类型 `Index` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L94)

<a id="type-e24e93aed38f37-fc698b"></a> 张量引用将元素 `Element` 与实际布局 `Layout` 绑定；对同一基址改变布局会改变下标所选的存储位置。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L96)

<a id="type-e24e93aed38f37-26bed6"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L306)

<a id="type-e24e93aed38f37-86cf49"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L436)

<a id="type-e24e93aed38f37-f0543e"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::VoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L562)

<a id="type-e24e93aed38f37-f52755"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L779)

<a id="type-e24e93aed38f37-625cc8"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandBCongruous<sizeof_bits<Element_>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L909)

<a id="type-e24e93aed38f37-6a495d"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::ColumnMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Shape::kRow>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1258)

<a id="type-e24e93aed38f37-c4c8bd"></a> 坐标到存储偏移的映射 `Layout` 在此特化采用 `layout::RowMajorVoltaTensorOpMultiplicandCrosswise< sizeof_bits<Element_>::value, Shape::kColumn>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1370)

<a id="type-d3784d93ce47f2"></a> **`RowMajorVoltaTensorOpMultiplicandBCongruous`**。

<a id="type-d3784d93ce47f2-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L655)

<a id="type-4c8fa19c517c74"></a> **`RowMajorVoltaTensorOpMultiplicandCongruous`**。

<a id="type-4c8fa19c517c74-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L318)

<a id="type-8428c6e3928815"></a> **`RowMajorVoltaTensorOpMultiplicandCrosswise`**。

<a id="type-8428c6e3928815-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L967)

<a id="type-72577ba4dc264c"></a> **`VoltaTensorOpMultiplicandBCongruous`**。

<a id="type-72577ba4dc264c-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L421)

<a id="type-72577ba4dc264c-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L431)

<a id="type-b12742286383b3"></a> **`VoltaTensorOpMultiplicandCongruous`**。

<a id="type-b12742286383b3-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L85)

<a id="type-b12742286383b3-c0adf7"></a> tile 几何 `TileShape` 在此特化采用 `PitchLinearShape<8, 4>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L95)

<a id="type-109a8a15660bb4"></a> **`VoltaTensorOpMultiplicandCrosswise`**。

<a id="type-109a8a15660bb4-8815ae"></a> 坐标步长 `Stride` 在此特化采用 `Coord<kStrideRank, Index, LongIndex>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L757)

[返回SM70 primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-0c2d3ff60)
