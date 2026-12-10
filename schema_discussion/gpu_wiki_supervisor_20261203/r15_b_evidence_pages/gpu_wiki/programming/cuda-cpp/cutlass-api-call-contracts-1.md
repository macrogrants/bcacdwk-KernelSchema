# cutlass · 按真实参数检查库调用（1）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-3beb7a3b7cb42"></a> **`CUTLASS_ASSERT`**（`PredicateVector::computeStorageOffset`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `idx < kPredicates`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/predicate_vector.h#L156)

<a id="api-af4aff82926ab"></a> **`CUTLASS_ASSERT`**（`PredicateVector::computeStorageOffset`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `idx < kPredicates`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/predicate_vector.h#L157)

<a id="api-b80ad3d4cb3b3"></a> **`CUTLASS_ASSERT`**（`PredicateVector::computeStorageOffset`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `idx < kPredicates`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/predicate_vector.h#L155)

<a id="api-df2b6d80134f5"></a> **`CUTLASS_ASSERT`**（`PredicateVector::computeStorageOffset`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `idx < kPredicates`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/predicate_vector.h#L155)

<a id="api-10d8cd91bcbdf"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/predicate_vector.h#L189)

<a id="api-8a90cde0c351e"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/predicate_vector.h#L195)

<a id="api-8d55db8f23335"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/predicate_vector.h#L190)

<a id="api-9b07fed427094"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/predicate_vector.h#L196)

<a id="api-28f987067126f"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/predicate_vector.h#L188)

<a id="api-fdf7d1401008b"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/predicate_vector.h#L194)

<a id="api-788d0c1273e5b"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/predicate_vector.h#L188)

<a id="api-bb37ebae9bf7b"></a> **`CUTLASS_ASSERT`**（`PredicateVector::storage`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `word < kWordCount`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/predicate_vector.h#L194)

<a id="api-ba7ce90604562"></a> **`CUTLASS_ASSERT`**（`PredicatedTileAccessIteratorParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `desc.advance_rank == 0 &#124;&#124; desc.advance_rank == 1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_params.h#L243)

<a id="api-21fb2db2811cc"></a> **`CUTLASS_ASSERT`**（`PredicatedTileAccessIteratorParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `desc.advance_rank == 0 &#124;&#124; desc.advance_rank == 1`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_params.h#L243)

<a id="api-80fbbbf03444f"></a> **`CUTLASS_ASSERT`**（`PredicatedTileAccessIteratorParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `desc.element_size_bits > 0`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/transform/threadblock/predicated_tile_access_iterator_params.h#L242)

<a id="api-e78619ee5a629"></a> **`CUTLASS_ASSERT`**（`PredicatedTileAccessIteratorParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `desc.element_size_bits > 0`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/transform/threadblock/predicated_tile_access_iterator_params.h#L242)

<a id="api-7fd804a9c5a5c"></a> **`CUTLASS_ASSERT`**（`PredicatedTileIteratorDirect2dConvParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `threadblock_output_shape.column() != 0`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_params.h#L301)

<a id="api-90bf161112056"></a> **`CUTLASS_ASSERT`**（`PredicatedTileIteratorDirect2dConvParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `threadblock_output_shape.column() != 0`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_params.h#L301)

<a id="api-2c6460a1a656a"></a> **`CUTLASS_ASSERT`**（`PredicatedTileIteratorDirect2dConvParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `threadblock_output_shape.row() != 0`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/threadblock/predicated_tile_iterator_params.h#L295)

<a id="api-c4bc45cf73bc6"></a> **`CUTLASS_ASSERT`**（`PredicatedTileIteratorDirect2dConvParams::initialize`）。在该构建启用断言时检查谓词，失败时阻止相应路径继续。实参 `threadblock_output_shape.row() != 0`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/threadblock/predicated_tile_iterator_params.h#L295)

<a id="api-76c2738186a0a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 1, 1, minimum_channel_size}`, `{8, 1, 1, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L239)

<a id="api-f2935f3040a74"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 1, 1, minimum_channel_size}`, `{8, 1, 1, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L239)

<a id="api-1b8e6093bea23"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 1, 1, minimum_channel_size}`, `{8, 1, 1, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L170)

<a id="api-c0ed797fc7731"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 1, 1, minimum_channel_size}`, `{8, 1, 1, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L170)

<a id="api-89e936793db71"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 1, 8, minimum_channel_size}`, `{8, 1, 3, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L247)

<a id="api-509774a68b957"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 1, 8, minimum_channel_size}`, `{8, 1, 3, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L247)

<a id="api-fc0a015cd1d89"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 1, 8, minimum_channel_size}`, `{8, 1, 3, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L178)

<a id="api-2533f1fd4ff9c"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 1, 8, minimum_channel_size}`, `{8, 1, 3, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L178)

<a id="api-081c74c0896cf"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 11, 7, minimum_channel_size}`, `{8, 1, 1, minimum_channel_size}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L307)

<a id="api-80d2d1a053679"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 11, 7, minimum_channel_size}`, `{8, 1, 1, minimum_channel_size}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L307)

<a id="api-a329f79277b34"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 11, 7, minimum_channel_size}`, `{8, 3, 3, minimum_channel_size}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L315)

<a id="api-c15fa664e6cad"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 11, 7, minimum_channel_size}`, `{8, 3, 3, minimum_channel_size}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L315)

<a id="api-5a91954539d6f"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 13, 11, minimum_channel_size}`, `{8, 1, 1, minimum_channel_size}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L323)

<a id="api-7a32a77b88182"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 13, 11, minimum_channel_size}`, `{8, 1, 1, minimum_channel_size}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L323)

<a id="api-7fe476d337238"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 13, 16, 288}`, `{160, 5, 5, 288}`, `{2, 2, 2, 2}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L436)

<a id="api-090db80793198"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 13, 16, 288}`, `{160, 5, 5, 288}`, `{2, 2, 2, 2}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L436)

<a id="api-9bc7e916e737e"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 13, 17, 8}`, `{24, 3, 3, 8}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L347)

<a id="api-7c9c5d15bf5ea"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 13, 17, 8}`, `{24, 3, 3, 8}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L347)

<a id="api-b3e8c70594d07"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 15, 19, 160}`, `{224, 1, 1, 160}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L374)

<a id="api-57b50b049c963"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 15, 19, 160}`, `{224, 1, 1, 160}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L374)

<a id="api-a2f5e3d52cee5"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 15, 19, 32 + minimum_channel_size}`, `{96, 3, 3, 32 + minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L417)

<a id="api-86cb9b80fc5a2"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 15, 19, 32 + minimum_channel_size}`, `{96, 3, 3, 32 + minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L417)

<a id="api-ae2ff26977a41"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 16, 16, 160}`, `{224, 2, 3, 160}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L390)

<a id="api-cef668ee34ec3"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 16, 16, 160}`, `{224, 2, 3, 160}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L390)

<a id="api-ff55598f4eec3"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 16, 24, 64 + minimum_channel_size}`, `{96, 3, 3, 64 + minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L425)

<a id="api-d9d2d74e40875"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 16, 24, 64 + minimum_channel_size}`, `{96, 3, 3, 64 + minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L425)

<a id="api-48d5b5b0066bd"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 17, 19, minimum_channel_size}`, `{16, 2, 2, minimum_channel_size}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L331)

<a id="api-d6daba9097872"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 17, 19, minimum_channel_size}`, `{16, 2, 2, minimum_channel_size}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L331)

<a id="api-2973c85ac8da6"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 19, 37, 160}`, `{224, 3, 3, 160}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L382)

<a id="api-f82fd9b326f46"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 19, 37, 160}`, `{224, 3, 3, 160}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L382)

<a id="api-e1fb6dd9720c0"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 20, 24, 8}`, `{40, 3, 3, 8}`, `{3, 3, 3, 3}`, `{3, 3}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L363)

<a id="api-727f3bdc85805"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 20, 24, 8}`, `{40, 3, 3, 8}`, `{3, 3, 3, 3}`, `{3, 3}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L363)

<a id="api-569487947ab1c"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 224, 224, 8}`, `{64, 7, 7, 8}`, `{3, 3, 3, 3}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L460)

<a id="api-2383d0f63dfec"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 224, 224, 8}`, `{64, 7, 7, 8}`, `{3, 3, 3, 3}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L460)

<a id="api-8e546adf15dda"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 23, 21, 128}`, `{224, 3, 3, 128}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L398)

<a id="api-16b139baa3051"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 23, 21, 128}`, `{224, 3, 3, 128}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L398)

<a id="api-573e46ec208cd"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 23, 21, 8}`, `{24, 3, 3, 8}`, `{1, 1, 1, 1}`, `{3, 3}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L355)

<a id="api-d5686ecafca89"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 23, 21, 8}`, `{24, 3, 3, 8}`, `{1, 1, 1, 1}`, `{3, 3}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L355)

<a id="api-bdd6f2baa85d5"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 23, 5, minimum_channel_size}`, `{16, 3, 3, minimum_channel_size}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L339)

<a id="api-5dcb1753bb3d9"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 23, 5, minimum_channel_size}`, `{16, 3, 3, minimum_channel_size}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L339)

<a id="api-91ae94c05e5c8"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 23, 256}`, `{512, 3, 3, 256}`, `{0, 0, 0, 0}`, `{3, 3}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L471)

<a id="api-4810a5aa24d73"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 23, 256}`, `{512, 3, 3, 256}`, `{0, 0, 0, 0}`, `{3, 3}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L471)

<a id="api-e19cc11395ae7"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 27, 256}`, `{512, 3, 3, 256}`, `{1, 1, 1, 1}`, `{1, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L502)

<a id="api-85dddb090867a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 27, 256}`, `{512, 3, 3, 256}`, `{1, 1, 1, 1}`, `{1, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L502)

<a id="api-dbbb1c5463380"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 27, 256}`, `{512, 3, 3, 256}`, `{1, 1, 1, 1}`, `{2, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L510)

<a id="api-ec2b0bcf3d5dc"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 27, 256}`, `{512, 3, 3, 256}`, `{1, 1, 1, 1}`, `{2, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L510)

<a id="api-552cca76ccb88"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 31, 256}`, `{512, 3, 3, 256}`, `{5, 5, 7, 7}`, `{3, 4}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L482)

<a id="api-a94edad0f7d3c"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 31, 256}`, `{512, 3, 3, 256}`, `{5, 5, 7, 7}`, `{3, 4}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L482)

<a id="api-cc3db8adbe0f9"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 35, 256}`, `{512, 7, 5, 256}`, `{11, 11, 7, 7}`, `{3, 5}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L490)

<a id="api-ccc1cc67f5db1"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 27, 35, 256}`, `{512, 7, 5, 256}`, `{11, 11, 7, 7}`, `{3, 5}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L490)

<a id="api-c28a82e6f90e6"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 29, 37, 160}`, `{224, 5, 5, 160}`, `{2, 2, 2, 2}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L406)

<a id="api-e738d5291e078"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 29, 37, 160}`, `{224, 5, 5, 160}`, `{2, 2, 2, 2}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L406)

<a id="api-eb925c249a956"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 32, 32, 16}`, `{32, 3, 3, 16}`, `{1, 1, 1, 1}`, `{6, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L529)

<a id="api-f91f0067712b1"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 32, 32, 16}`, `{32, 3, 3, 16}`, `{1, 1, 1, 1}`, `{6, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L529)

<a id="api-84d75595e6a9c"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 55, 51, 256}`, `{512, 1, 1, 256}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L444)

<a id="api-0af2916f9a974"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 55, 51, 256}`, `{512, 1, 1, 256}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L444)

<a id="api-7f66d7d568f34"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 7, 8, minimum_channel_size}`, `{8, 3, 3, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L255)

<a id="api-9c21518413d1a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 7, 8, minimum_channel_size}`, `{8, 3, 3, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L255)

<a id="api-4c015e588b380"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 7, 8, minimum_channel_size}`, `{8, 3, 3, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L186)

<a id="api-7cdbd3fa94cf0"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 7, 8, minimum_channel_size}`, `{8, 3, 3, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L186)

<a id="api-0f2302d53c088"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 7, 9, minimum_channel_size}`, `{8, 4, 4, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L263)

<a id="api-3a37513ddd5b6"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 7, 9, minimum_channel_size}`, `{8, 4, 4, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L263)

<a id="api-ca465a680486a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 7, 9, minimum_channel_size}`, `{8, 4, 4, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L194)

<a id="api-8f027b5f60cf0"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 7, 9, minimum_channel_size}`, `{8, 4, 4, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L194)

<a id="api-0c4b5d4272ac3"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 71, 80, 32}`, `{64, 5, 5, 32}`, `{2, 2, 2, 2}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L452)

<a id="api-3c29e728fb3ca"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 71, 80, 32}`, `{64, 5, 5, 32}`, `{2, 2, 2, 2}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L452)

<a id="api-c42fba3d5039a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{2, 7, 9, minimum_channel_size}`, `{8, 5, 5, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L271)

<a id="api-b35248d1e0c18"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{2, 7, 9, minimum_channel_size}`, `{8, 5, 5, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L271)

<a id="api-38ba6290a859f"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{2, 7, 9, minimum_channel_size}`, `{8, 5, 5, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L202)

<a id="api-3ebcb39744873"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{2, 7, 9, minimum_channel_size}`, `{8, 5, 5, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L202)

<a id="api-04d8042a2ce17"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 28, 28, 256}`, `{256, 2, 2, 256}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L521)

<a id="api-ff36995b24b1f"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 28, 28, 256}`, `{256, 2, 2, 256}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L521)

<a id="api-2c968810d8b4f"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 6, 5, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L279)

<a id="api-07626256c9652"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 6, 5, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L279)

<a id="api-455eb1f26509e"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 6, 5, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L210)

<a id="api-ebdd7459f8782"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 6, 5, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L210)

<a id="api-ff495b2794dc3"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 6, 6, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L287)

<a id="api-cc6e4b80025dc"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 6, 6, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L287)

<a id="api-f515ac831c78b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 6, 6, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L218)

<a id="api-ffb0501baad90"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 6, 6, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L218)

<a id="api-7f722013dca67"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 7, 7, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L295)

<a id="api-98e33ad97655a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 7, 7, minimum_channel_size}`, `{1, 0, 1, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L295)

<a id="api-904958b9b8722"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 7, 7, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L226)

<a id="api-de6cfbe79b772"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{3, 7, 9, minimum_channel_size}`, `{8, 7, 7, minimum_channel_size}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L226)

<a id="api-d849e9cebaef5"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{32, 24, 32, 32}`, `{32, 1, 2, 32}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L537)

[返回cutlass 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
