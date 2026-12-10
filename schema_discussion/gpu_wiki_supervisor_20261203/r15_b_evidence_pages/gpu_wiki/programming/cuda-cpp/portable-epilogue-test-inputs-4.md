# PORTABLE epilogue · 测试定义要求哪些输入（4）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-e5cee8cf04604"></a> **`ThreadMap, f32_tensor_op_256x128_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 8, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L380)

<a id="case-dc63e182b9f55"></a> **`ThreadMap, f32_tensor_op_256x128_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 8, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L380)

<a id="case-e632a198cd718"></a> **`ThreadMap, f32_tensor_op_64x128_128x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 8, 1, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L413)

<a id="case-c78dc083d6ec8"></a> **`ThreadMap, f32_tensor_op_64x128_128x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 8, 1, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L413)

<a id="case-60f2574f3c879"></a> **`ThreadMap, f32_tensor_op_64x64_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<64, 8, 1, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L358)

<a id="case-0d6712abd57b6"></a> **`ThreadMap, f32_tensor_op_64x64_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<64, 8, 1, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L358)

<a id="case-6f379f1ebd09e"></a> **`ThreadMap, f32_volta_tensor_op_128x128_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 2, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L470)

<a id="case-0ee1964e1fafa"></a> **`ThreadMap, f32_volta_tensor_op_128x128_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 2, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L470)

<a id="case-88df18a3c0af3"></a> **`ThreadMap, f32_volta_tensor_op_128x256_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<256, 2, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L481)

<a id="case-3f27a3e5c16ee"></a> **`ThreadMap, f32_volta_tensor_op_128x256_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<256, 2, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L481)

<a id="case-c3caef60afb0f"></a> **`ThreadMap, f32_volta_tensor_op_128x64_64x32x8`**。形状 `epilogue::threadblock::OutputTileShape<64, 2, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L459)

<a id="case-4a9eac4f0b351"></a> **`ThreadMap, f32_volta_tensor_op_128x64_64x32x8`**。形状 `epilogue::threadblock::OutputTileShape<64, 2, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L459)

<a id="case-c0634e334ef0e"></a> **`ThreadMap, f32_volta_tensor_op_128x64_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<64, 2, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L448)

<a id="case-a2f81ba9781dd"></a> **`ThreadMap, f32_volta_tensor_op_128x64_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<64, 2, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L448)

<a id="case-2cccb9b663856"></a> **`ThreadMap, f32_volta_tensor_op_256x128_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 2, 4, 4, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L492)

<a id="case-961f954affeb6"></a> **`ThreadMap, f32_volta_tensor_op_256x128_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 2, 4, 4, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L492)

<a id="case-7adec75f0197b"></a> **`ThreadMap, f32_volta_tensor_op_64x128_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 2, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L437)

<a id="case-152501853645e"></a> **`ThreadMap, f32_volta_tensor_op_64x128_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<128, 2, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L437)

<a id="case-ee42d6db37904"></a> **`ThreadMap, f32_volta_tensor_op_64x64_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<64, 2, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L426)

<a id="case-8b54f114068e8"></a> **`ThreadMap, f32_volta_tensor_op_64x64_64x64x8`**。形状 `epilogue::threadblock::OutputTileShape<64, 2, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L426)

<a id="case-b6204b0670cf1"></a> **`ThreadMap, simt_128x128_32x64x1`**。形状 `epilogue::threadblock::OutputTileShape<128, 1, 4, 4, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L538)

<a id="case-6d55ce59691ea"></a> **`ThreadMap, simt_128x128_32x64x1`**。形状 `epilogue::threadblock::OutputTileShape<128, 1, 4, 4, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L538)

<a id="case-b3ad11d7cd282"></a> **`ThreadMap, simt_32x128_32x64x1`**。形状 `epilogue::threadblock::OutputTileShape<128, 1, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L516)

<a id="case-9866c284da13a"></a> **`ThreadMap, simt_32x128_32x64x1`**。形状 `epilogue::threadblock::OutputTileShape<128, 1, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L516)

<a id="case-9bfd820e4699c"></a> **`ThreadMap, simt_32x64_32x64x1`**。形状 `epilogue::threadblock::OutputTileShape<64, 1, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L505)

<a id="case-240b86be736ea"></a> **`ThreadMap, simt_32x64_32x64x1`**。形状 `epilogue::threadblock::OutputTileShape<64, 1, 4, 1, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L505)

<a id="case-f84de08415446"></a> **`ThreadMap, simt_64x128_32x64x1`**。形状 `epilogue::threadblock::OutputTileShape<128, 1, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L527)

<a id="case-6c270f0942737"></a> **`ThreadMap, simt_64x128_32x64x1`**。形状 `epilogue::threadblock::OutputTileShape<128, 1, 4, 2, 1>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/output_tile_threadmap.cu#L527)

[返回PORTABLE epilogue 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2c624260f)
