# PORTABLE mma · 复合类型与条件选择（2）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-ba9f6e7c33c36a4"></a> `MmaSimtTileIterator`。旧版生成头的源码视图 生效时，同时满足：（`ThreadShape::kRow` 可被 `Policy::LaneMmaShape::kM` 整除）；（`ThreadShape::kColumn` 可被 `Policy::LaneMmaShape::kN` 整除）。 [原特化第 l00756 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__simt__tile__iterator_8h_source.html#l00756)

<a id="pred-ab997f076a86b69"></a> `MmaSingleStage`。旧版生成头的源码视图 生效时，`Base::kStages` 必须等于 `1`。 [原特化第 l00109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__singlestage_8h_source.html#l00109)

<a id="pred-81527803d5440a8"></a> `MmaTensorOp`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `Policy::Operator::Shape::kM` 整除）；（`Shape::kN` 可被 `Policy::Operator::Shape::kN` 整除）。 [原特化第 l00150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op_8h_source.html#l00150)

<a id="pred-dba62359c9431ed"></a> `MmaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，`kOperand` 必须等于 `Operand::kA`。 [原特化第 l00471 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00471)

<a id="pred-c0e099869037035"></a> `MmaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，`kOperand` 必须等于 `Operand::kA`。 [原特化第 l01588 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l01588)

<a id="pred-fc08fe96372c1b8"></a> `MmaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，`kOperand` 必须等于 `Operand::kB`。 [原特化第 l00702 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00702)

<a id="pred-7cceb0b7449151f"></a> `MmaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，`kOperand` 必须等于 `Operand::kB`。 [原特化第 l01358 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l01358)

<a id="pred-4bd10539b9742ee"></a> `MmaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [原特化第 l00112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00112)

<a id="pred-ef50b91fd1db635"></a> `MmaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [原特化第 l00935 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00935)

<a id="pred-79d7b6e671e4e40"></a> `MmaTensorOpWmma`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `Policy::Operator::Shape::kM` 整除）；（`Shape::kN` 可被 `Policy::Operator::Shape::kN` 整除）。 [原特化第 l00149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__wmma_8h_source.html#l00149)

<a id="pred-c7bcee80feda472"></a> `MmaTensorOpWmmaAccumulatorTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [原特化第 l00661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__wmma_8h_source.html#l00661)

<a id="pred-6d041eb0ba9bddb"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。旧版生成头的源码视图 生效时，`kOpDelta` 必须等于 `1`。 [原特化第 l00169 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__wmma_8h_source.html#l00169)

<a id="pred-5e8713f2a11f2df"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。旧版生成头的源码视图 生效时，`kOpDelta` 必须等于 `1`。 [原特化第 l00414 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__wmma_8h_source.html#l00414)

<a id="pred-cb1f84d900662d5"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。旧版生成头的源码视图 生效时，`kOperand` 必须等于 `Operand::kA`。 [原特化第 l00159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__wmma_8h_source.html#l00159)

<a id="pred-657c058324e650b"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。旧版生成头的源码视图 生效时，`kOperand` 必须等于 `Operand::kB`。 [原特化第 l00404 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__wmma_8h_source.html#l00404)

<a id="pred-c34f8ec736f55f3"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [原特化第 l00163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__wmma_8h_source.html#l00163)

<a id="pred-253b4bf618639cc"></a> `MmaTensorOpWmmaMultiplicandTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`cutlass::layout::RowMajor`、`Layout` 必须满足“类型相同”）；（`cutlass::layout::ColumnMajor`、`Layout` 必须满足“类型相同”）。 [原特化第 l00408 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__wmma_8h_source.html#l00408)

<a id="pred-0ea26a41be01d65"></a> `Policy`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [原特化第 l00148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00148)

<a id="pred-ebade23749c2124"></a> `Policy`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [原特化第 l00976 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00976)

<a id="pred-5d1bfbab613d5a7"></a> `Policy`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [原特化第 l00156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00156)

<a id="pred-c15009cb38d8dc9"></a> `Policy`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `kLdsmOpOuter` 整除。 [原特化第 l00984 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00984)

<a id="pred-ec3d6be4b61c68e"></a> `Policy`。旧版生成头的源码视图 生效时，`Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [原特化第 l00159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00159)

<a id="pred-f3233f06ae6ab89"></a> `Policy`。旧版生成头的源码视图 生效时，`Shape::kStrided` 可被 `kLdsmOpInner` 整除。 [原特化第 l00988 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00988)

<a id="pred-4d2b292a1c72541"></a> `Policy`。旧版生成头的源码视图 生效时，`TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [原特化第 l01860 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l01860)

<a id="pred-bc2d7b9ef2fe8d9"></a> `Policy`。旧版生成头的源码视图 生效时，`TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [原特化第 l02158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l02158)

<a id="pred-38ea51ba56ec73d"></a> `Policy`。旧版生成头的源码视图 生效时，`TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [原特化第 l02460 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l02460)

<a id="pred-ec880f5190c6b60"></a> `Policy`。旧版生成头的源码视图 生效时，`kOpDelta` 必须等于 `1`。 [原特化第 l00182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l00182)

<a id="pred-e619bc2fdd1e543"></a> `Policy`。旧版生成头的源码视图 生效时，`kOpDelta` 必须等于 `1`。 [原特化第 l01014 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l01014)

<a id="pred-33ee5d897781eb0"></a> `Policy`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [原特化第 l01855 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l01855)

<a id="pred-f1cbf98cbe951e8"></a> `Policy`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [原特化第 l02153 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l02153)

<a id="pred-50d52d91a4ef922"></a> `Policy`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kRow` 可被 `InstructionShape::kM` 整除）；（`Shape::kColumn` 可被 `InstructionShape::kN` 整除）。 [原特化第 l02455 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator_8h_source.html#l02455)

[返回PORTABLE mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
