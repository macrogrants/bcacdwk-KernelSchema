# SM80 primitives · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-3cdf194dfe65161f"></a> `ColumnMajorTensorOpMultiplicand64bCrosswise`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，444 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L444)

<a id="binding-2001a3123bb06b56"></a> `ColumnMajorTensorOpMultiplicandCongruous128b`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，711 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L711)

<a id="binding-b0b7cc1228ba42aa"></a> `ColumnMajorTensorOpMultiplicandCongruous64b`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，166 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L166)

<a id="binding-a1967ace8cbfb7d7"></a> `ColumnMajorTensorOpMultiplicandCrosswise128x4`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，987 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L987)

<a id="binding-d743849a7317b838"></a> `RowMajorTensorOpMultiplicand64bCrosswise`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，527 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L527)

<a id="binding-629cf467bb719987"></a> `RowMajorTensorOpMultiplicandCongruous128b`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，801 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L801)

<a id="binding-98a46c3ded85ed36"></a> `RowMajorTensorOpMultiplicandCongruous64b`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，256 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L256)

<a id="binding-0a8741ebd806f8c3"></a> `RowMajorTensorOpMultiplicandCrosswise128x4`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，1070 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L1070)

<a id="binding-4555ab27be2af969"></a> `TensorOpMultiplicand64bCrosswise`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，345 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L345)

<a id="binding-b9f5f3bf4859e437"></a> `TensorOpMultiplicandCongruous128b`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，609 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L609)

<a id="binding-357c15a9fa292b7e"></a> `TensorOpMultiplicandCongruous64b`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，64 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L64)

<a id="binding-77aa28b9198da343"></a> `TensorOpMultiplicandCrosswise128x4`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm80.h，890 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm80.h#L890)

<a id="binding-e65e8e57100d93bf"></a> `RegularTileAccessIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，261 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L261-L1462)

<a id="binding-5e081653fcd7b7a7"></a> `RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicand64bCrosswise, AdvanceRank, ThreadMap_, Alignment>`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，450 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L450)

<a id="binding-f34faf0985640558"></a> `RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous128b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，825 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L825)

<a id="binding-b1c5c646caac030d"></a> `RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCongruous64b, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，86 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L86)

<a id="binding-489ad7ab9061d6cd"></a> `RegularTileAccessIterator< Shape_, Element_, layout::TensorOpMultiplicandCrosswise128x4, AdvanceRank, ThreadMap_, Alignment>::set_iteration_index`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_access_iterator_tensor_op_sm80.h，1190 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_access_iterator_tensor_op_sm80.h#L1190)

[返回SM80 primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-dee710a99)
