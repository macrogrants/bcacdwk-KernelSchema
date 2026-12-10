# SM70 mma · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-ff9803b64b58b5b"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00105 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm70_8h_source.html#l00105)

<a id="pred-dbcf77631ba6239"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00260 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm70_8h_source.html#l00260)

<a id="pred-357d9afdb72dd88"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00415 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm70_8h_source.html#l00415)

<a id="pred-1b3676e4717fc5b"></a> `DefaultMmaCore`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `WarpShape::kM` 整除）；（`Shape::kN` 可被 `WarpShape::kN` 整除）。 [原特化第 l00570 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__mma__core__sm70_8h_source.html#l00570)

<a id="pred-b9bc7ade57e309f"></a> `MmaVoltaTensorOp`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `InterleavedTileShape::kM` 整除）；（`Shape::kN` 可被 `InterleavedTileShape::kN` 整除）。 [原特化第 l00112 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__sm70_8h_source.html#l00112)

<a id="pred-232f798910aee15"></a> `MmaVoltaTensorOp`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kM` 可被 `Policy::Operator::Shape::kM` 整除）；（`Shape::kN` 可被 `Policy::Operator::Shape::kN` 整除）。 [原特化第 l00165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__sm70_8h_source.html#l00165)

<a id="pred-6f095abf6512107"></a> `MmaVoltaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [原特化第 l00920 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l00920)

<a id="pred-14f4928a4b29b17"></a> `MmaVoltaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [原特化第 l01494 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l01494)

<a id="pred-7e4fcccfa758229"></a> `MmaVoltaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [原特化第 l01820 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l01820)

<a id="pred-9eefa41945afb6e"></a> `MmaVoltaTensorOpMultiplicandTileIterator`。旧版生成头的源码视图 生效时，以下任选一项：（`kOperand` 必须等于 `Operand::kA`）；（`kOperand` 必须等于 `Operand::kB`）。 [原特化第 l02049 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l02049)

<a id="pred-fb8fa31b0beb924"></a> `Policy`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [原特化第 l00131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l00131)

<a id="pred-dfafd9cb54a7ad2"></a> `Policy`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `InstructionShape::kContiguous` 整除。 [原特化第 l00443 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l00443)

<a id="pred-edcbe71d3fb5e62"></a> `Policy`。旧版生成头的源码视图 生效时，`TensorCoord`、`MatrixCoord` 必须满足“类型相同”。 [原特化第 l01180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l01180)

<a id="pred-54cc0f5a0624a05"></a> `Policy`。旧版生成头的源码视图 生效时，`kOpDelta` 必须等于 `1`。 [原特化第 l00152 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l00152)

<a id="pred-3334063473e7eba"></a> `Policy`。旧版生成头的源码视图 生效时，`kOpDelta` 必须等于 `1`。 [原特化第 l00463 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l00463)

<a id="pred-4a432c2066c3304"></a> `Policy`。旧版生成头的源码视图 生效时，`kOpDelta` 必须等于 `1`。 [原特化第 l01548 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l01548)

<a id="pred-7cc9a89c0974012"></a> `Policy`。旧版生成头的源码视图 生效时，同时满足：（`Shape::kRow` 可被 `InterleavedTile::kRow` 整除）；（`Shape::kColumn` 可被 `InterleavedTile::kColumn` 整除）。 [原特化第 l01177 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/mma__tensor__op__tile__iterator__sm70_8h_source.html#l01177)

<a id="pred-d56f45ac41a7b9b"></a> `Wmma`。旧版生成头的源码视图 生效时，以下任选一项：（`cutlass::half_t`、`ElementC` 必须满足“类型相同”）；（`float`、`ElementC` 必须满足“类型相同”）。 [原特化第 l00080 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm70_8h_source.html#l00080)

<a id="pred-fd1dba20358b523"></a> `Wmma`。旧版生成头的源码视图 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [原特化第 l00119 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/wmma__sm70_8h_source.html#l00119)

[返回SM70 mma 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-3dadc0e84)
