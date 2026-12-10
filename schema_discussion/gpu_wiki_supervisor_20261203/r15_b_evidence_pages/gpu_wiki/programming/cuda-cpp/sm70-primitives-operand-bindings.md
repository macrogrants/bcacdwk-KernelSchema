# SM70 primitives · 操作数、布局与 tile 的绑定

从报错或反汇编对应的模板名查本实例。寄存器类型表示源接口，布局描述逻辑映射，静态配置与运行时实际选择各有不同的证据。

<a id="binding-d1a67b8611b352a0"></a> `ColumnMajorVoltaTensorOpMultiplicandBCongruous`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，550 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L550)

<a id="binding-8ae7a41e3cb0ad4c"></a> `ColumnMajorVoltaTensorOpMultiplicandCongruous`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，213 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L213)

<a id="binding-ed4257f8c1591820"></a> `ColumnMajorVoltaTensorOpMultiplicandCrosswise`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，869 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L869)

<a id="binding-77d4232b069ad741"></a> `RowMajorVoltaTensorOpMultiplicandBCongruous`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，652 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L652)

<a id="binding-97a47cb7705c8e13"></a> `RowMajorVoltaTensorOpMultiplicandCongruous`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，315 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L315)

<a id="binding-7376307e23df0114"></a> `RowMajorVoltaTensorOpMultiplicandCrosswise`。张量坐标类型采用 `MatrixCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，964 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L964)

<a id="binding-90cb1b4d0330ccf7"></a> `VoltaTensorOpMultiplicandBCongruous`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，418 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L418)

<a id="binding-40aa77061388ef84"></a> `VoltaTensorOpMultiplicandCongruous`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，82 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L82)

<a id="binding-9d67bff7bd869846"></a> `VoltaTensorOpMultiplicandCrosswise`。张量坐标类型采用 `PitchLinearCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [tensor_op_multiplicand_sm70.h，754 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/tensor_op_multiplicand_sm70.h#L754)

<a id="binding-75dfa87449023744"></a> `::add_pointer_offset`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_tensor_op_sm70.h，1049 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L1049)

<a id="binding-f344a25cb3f071fb"></a> `RegularTileIterator`。张量坐标类型采用 `typename Layout::TensorCoord`。输入、累加或回写的元素绑定只限定所选实例，宿主参考应按相同的转换位置验数。 [regular_tile_iterator_tensor_op_sm70.h，97 行起](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/regular_tile_iterator_tensor_op_sm70.h#L97-L1379)

[返回SM70 primitives 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-types-guide.md#category-94e9adf3e)
