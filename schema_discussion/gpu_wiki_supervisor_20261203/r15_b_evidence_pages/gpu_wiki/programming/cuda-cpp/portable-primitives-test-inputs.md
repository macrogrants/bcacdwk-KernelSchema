# PORTABLE primitives · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-f82cc8d1c1c13"></a> **`GenericLayout, ColumnMajor`**。 测试调用 `testbed.run`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L83)

<a id="case-7d44695b567aa"></a> **`GenericLayout, ColumnMajorTensorOpMultiplicandCongruous`**。 测试调用 `testbed.run`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L123)

<a id="case-fc9eab56fcbcb"></a> **`GenericLayout, RowMajor`**。 测试调用 `testbed.run`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L93)

<a id="case-3cbdc2e790a34"></a> **`GenericLayout, RowMajorTensorOpMultiplicandCrosswise`**。 测试调用 `testbed.run`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/layout/layout_operator.cu#L106)

<a id="case-210d7ed538e36"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined`**。形状 `layout::PitchLinearShape<64, 4>`；元素类型 `int`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L97)

<a id="case-49c3995ff56d6"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_120x4_transpose4x4`**。形状 `layout::PitchLinearShape<128, 4>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L633)

<a id="case-54dc6623f780a"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_128x4`**。形状 `layout::PitchLinearShape<128, 4>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L169)

<a id="case-832a344b78d01"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_128x64`**。形状 `layout::PitchLinearShape<128, 64>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L243)

<a id="case-edde34e05b269"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_48x29_transpose4x4`**。形状 `layout::PitchLinearShape<64, 8>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L717)

<a id="case-fe45395b331c4"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_64x29_transpose4x4`**。形状 `layout::PitchLinearShape<64, 8>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L549)

<a id="case-dcb5c3dd9bdb0"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_64x32_transpose4x4`**。形状 `layout::PitchLinearShape<64, 8>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L465)

<a id="case-3a66982f6741f"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_64x64`**。形状 `layout::PitchLinearShape<64, 64>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L317)

<a id="case-94a8f72504643"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_64x8`**。形状 `layout::PitchLinearShape<64, 8>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/threadblock/predicated_tile_iterator.cu#L391)

[返回PORTABLE primitives 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2c624260f)
