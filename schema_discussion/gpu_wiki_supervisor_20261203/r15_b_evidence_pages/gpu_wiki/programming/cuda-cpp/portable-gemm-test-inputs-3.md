# PORTABLE gemm · 测试定义要求哪些输入（3）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-9f69337a56bf0"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined`**。形状 `layout::PitchLinearShape<64, 4>`；元素类型 `int`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L97)

<a id="case-78194802aa3f6"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_120x4_transpose4x4`**。形状 `layout::PitchLinearShape<128, 4>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L633)

<a id="case-0fe939b5b9fa1"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_128x4`**。形状 `layout::PitchLinearShape<128, 4>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L169)

<a id="case-47eba647c32b1"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_128x64`**。形状 `layout::PitchLinearShape<128, 64>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L243)

<a id="case-5b47ff3b5bb68"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_48x29_transpose4x4`**。形状 `layout::PitchLinearShape<64, 8>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L717)

<a id="case-3e9a311e13b35"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_64x29_transpose4x4`**。形状 `layout::PitchLinearShape<64, 8>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L549)

<a id="case-2489bb3e363bc"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_64x32_transpose4x4`**。形状 `layout::PitchLinearShape<64, 8>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L465)

<a id="case-e2127b582ff48"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_64x64`**。形状 `layout::PitchLinearShape<64, 64>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L317)

<a id="case-92ae3ab55d448"></a> **`Transform_threadblock_PredicatedTileIterator, PitchLinear_Stripmined_2dtile_64x8`**。形状 `layout::PitchLinearShape<64, 8>`；元素类型 `int8_t`。 使用的检查操作为 EXPECT_EQ。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/threadblock/predicated_tile_iterator.cu#L391)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2c624260f)
