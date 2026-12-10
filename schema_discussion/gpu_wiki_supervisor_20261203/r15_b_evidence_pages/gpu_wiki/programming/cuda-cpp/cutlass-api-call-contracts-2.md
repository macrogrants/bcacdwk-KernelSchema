# cutlass · 按真实参数检查库调用（2）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-ed0985d880859"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{32, 24, 32, 32}`, `{32, 1, 2, 32}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L537)

<a id="api-a43284fc9bca7"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{4, 2, 3, 256}`, `{328, 3, 5, 256}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `{4, 1, 1, 328}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L554)

<a id="api-c82f7c70e9912"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{4, 2, 3, 256}`, `{328, 3, 5, 256}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `{4, 1, 1, 328}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L554)

<a id="api-26d0545559e7b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{4, 4, 5, 128}`, `{256, 3, 6, 128}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`, `{4, 3, 3, 256}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L545)

<a id="api-467e5bf87797a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{4, 4, 5, 128}`, `{256, 3, 6, 128}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`, `{4, 3, 3, 256}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L545)

<a id="api-1674e8539e354"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `[`, `1`, `224`, `224`, `3`, `], // input size (NHWC) [64`, `7`, `7`, `3`, `], // filter size (KRSC) [3`, `3`, `3`, `3`, `], // padding (pad_h, _, pad_w, _) [2`, `2`, `], // stride (stride_h, stride_w) [1`, `1`, `]`, ``。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L590)

<a id="api-f51aefe69d5e2"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `[`, `1`, `224`, `224`, `3`, `], // input size (NHWC) [64`, `7`, `7`, `3`, `], // filter size (KRSC) [3`, `3`, `3`, `3`, `], // padding (pad_h, _, pad_w, _) [2`, `2`, `], // stride (stride_h, stride_w) [1`, `1`, `]`, ``。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L590)

<a id="api-bd1d604c10c49"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 1024}`, `{2048, 1, 1, 1024}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L711)

<a id="api-dc51a7847f9ec"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 1024}`, `{2048, 1, 1, 1024}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L711)

<a id="api-3989e215d6299"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 1024}`, `{256, 1, 1, 1024}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L703)

<a id="api-1fbd59fc8ab0b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 1024}`, `{256, 1, 1, 1024}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L703)

<a id="api-6106a9be5c750"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 1024}`, `{512, 1, 1, 1024}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L719)

<a id="api-2e53f784ecc04"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 1024}`, `{512, 1, 1, 1024}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L719)

<a id="api-9ea2b44eb0b70"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 256}`, `{1024, 1, 1, 256}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L695)

<a id="api-308394176d6fa"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 256}`, `{1024, 1, 1, 256}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L695)

<a id="api-9ec7353c5bcf2"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 256}`, `{256, 3, 3, 256}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L687)

<a id="api-487555e841c1b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 14, 14, 256}`, `{256, 3, 3, 256}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L687)

<a id="api-da6cd05343acd"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 128}`, `{128, 3, 3, 128}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L647)

<a id="api-1014d1deeea7b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 128}`, `{128, 3, 3, 128}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L647)

<a id="api-d88f42b8ae752"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 128}`, `{512, 1, 1, 128}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L655)

<a id="api-1610fe3991dcd"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 128}`, `{512, 1, 1, 128}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L655)

<a id="api-a422a7bab43e1"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 512}`, `{1024, 1, 1, 512}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L671)

<a id="api-0573c9abc3146"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 512}`, `{1024, 1, 1, 512}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L671)

<a id="api-c14c653cf4f0b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 512}`, `{128, 1, 1, 512}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L663)

<a id="api-81cd0a0b3464d"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 512}`, `{128, 1, 1, 512}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L663)

<a id="api-e419dadd86d0a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 512}`, `{256, 1, 1, 512}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L679)

<a id="api-1801c14b0c79a"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 28, 28, 512}`, `{256, 1, 1, 512}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L679)

<a id="api-8d18c570fa89b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 256}`, `{128, 1, 1, 256}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L639)

<a id="api-1dab593941ab0"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 256}`, `{128, 1, 1, 256}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L639)

<a id="api-10c883161ad09"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 256}`, `{512, 1, 1, 256}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L631)

<a id="api-51d425e07dd48"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 256}`, `{512, 1, 1, 256}`, `{0, 0, 0, 0}`, `{2, 2}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L631)

<a id="api-559d3f1af194b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 256}`, `{64, 1, 1, 256}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L623)

<a id="api-fd01ad8e3fed1"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 256}`, `{64, 1, 1, 256}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L623)

<a id="api-2475a65876648"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 64}`, `{256, 1, 1, 64}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L599)

<a id="api-1f4858657113b"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 64}`, `{256, 1, 1, 64}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L599)

<a id="api-ba353aaa642db"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 64}`, `{64, 1, 1, 64}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L607)

<a id="api-5e5bcf81b5d13"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 64}`, `{64, 1, 1, 64}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L607)

<a id="api-fe7e4dfb9c1dd"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 64}`, `{64, 3, 3, 64}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L615)

<a id="api-608df9e895abe"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 56, 56, 64}`, `{64, 3, 3, 64}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L615)

<a id="api-9634b4f33b28d"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 7, 7, 2048}`, `{512, 1, 1, 2048}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L743)

<a id="api-39dd678ed76e2"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 7, 7, 2048}`, `{512, 1, 1, 2048}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L743)

<a id="api-d8b76f318c5cf"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 7, 7, 512}`, `{2048, 1, 1, 512}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L735)

<a id="api-5a1214541b786"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 7, 7, 512}`, `{2048, 1, 1, 512}`, `{0, 0, 0, 0}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L735)

<a id="api-a646d85b4ecab"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 7, 7, 512}`, `{512, 3, 3, 512}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L727)

<a id="api-70d139841a284"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_resnet50_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{batch_size, 7, 7, 512}`, `{512, 3, 3, 512}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L727)

<a id="api-a58dcec14fd29"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_rigorous_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 124, 224, 96}`, `{24, 7, 7, 96}`, `{1, 229, 129, 32}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L569)

<a id="api-152cbad2e5dd6"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_rigorous_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 124, 224, 96}`, `{24, 7, 7, 96}`, `{1, 229, 129, 32}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L569)

<a id="api-8f7c570c34e12"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_rigorous_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 233, 35, 48}`, `{24, 7, 5, 48}`, `{1, 233, 35, 24}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L575)

<a id="api-fd3cddf55ef26"></a> **`Conv2dProblemSize`**（`TestbedConv2dProblemSizes::initialize_conv2d_rigorous_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 233, 35, 48}`, `{24, 7, 5, 48}`, `{1, 233, 35, 24}`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L575)

<a id="api-aaf4a1c34a0db"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 14, 14, 1392}`, `{1536, 3, 3, 232}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `3`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L858)

<a id="api-9708b5c9b1a27"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 14, 14, 1392}`, `{1536, 3, 3, 232}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `3`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L858)

<a id="api-8057fe8592b4a"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 56, 56, 696}`, `{768, 3, 3, 232}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `3`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L848)

<a id="api-11544e6695f8d"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 56, 56, 696}`, `{768, 3, 3, 232}`, `{1, 1, 1, 1}`, `{2, 2}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `3`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L848)

<a id="api-6183a691ec1d6"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k * 2 * groups}`, `{conv_k, 3, 3, threadblock_k * 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `groups`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L820)

<a id="api-637de7cba8713"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k * 2 * groups}`, `{conv_k, 3, 3, threadblock_k * 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `groups`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L820)

<a id="api-cd891af313c88"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k * 2}`, `{threadblock_n / 2, 3, 3, threadblock_k / 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L910)

<a id="api-8d00301871bef"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k * 2}`, `{threadblock_n / 2, 3, 3, threadblock_k / 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L910)

<a id="api-040fca82e2033"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k * 4}`, `{threadblock_n, 3, 3, threadblock_k * 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L874)

<a id="api-c1947bb748917"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k * 4}`, `{threadblock_n, 3, 3, threadblock_k * 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L874)

<a id="api-b0a71cd54f0ba"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k * 8}`, `{threadblock_n / 2, 3, 3, threadblock_k * 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L898)

<a id="api-cd4cd7df606c4"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k * 8}`, `{threadblock_n / 2, 3, 3, threadblock_k * 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L898)

<a id="api-04e4e143810ad"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k}`, `{threadblock_n * 2, 3, 3, threadblock_k / 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L835)

<a id="api-6bccfef41b2ac"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k}`, `{threadblock_n * 2, 3, 3, threadblock_k / 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L835)

<a id="api-4d3f842004093"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k}`, `{threadblock_n, 3, 3, threadblock_k / 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_problems.h#L886)

<a id="api-13c9b6294eb0b"></a> **`Conv2dProblemSize`**（`TestbedGroupConv2dProblemSizes::initialize_group_conv2d_default_sizes`）。将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation。实参 `{1, 8, 8, threadblock_k}`, `{threadblock_n, 3, 3, threadblock_k / 2}`, `{1, 1, 1, 1}`, `{1, 1}`, `{1, 1}`, `cutlass::conv::Mode::kCrossCorrelation`, `1`, `2`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_problems.h#L886)

<a id="api-1ad0ccdc5e3b3"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `GemmShape<16, 8, 4>`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L499)

<a id="api-aaf1dbfad0bd5"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `GemmShape<16, 8, 4>`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L499)

<a id="api-ecb8718a57344"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `GemmShape<16, 8, 4>`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddGaussianComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L567)

<a id="api-5d20133638da3"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `GemmShape<16, 8, 4>`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddGaussianComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L567)

<a id="api-9c35ac29c3d1f"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L102)

<a id="api-99c5ce1341910"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L102)

<a id="api-cb4da99f253d8"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddGaussianComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L172)

<a id="api-0c834c000530d"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<RealElementA>`, `LayoutA`, `complex<RealElementB>`, `LayoutB`, `complex<RealElementC>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddGaussianComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L172)

<a id="api-0d9c029e94d30"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplexFastF32`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L431)

<a id="api-2188638f50d99"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplexFastF32`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L431)

<a id="api-30c7b73737c5c"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L236)

<a id="api-2492202af33a8"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddComplex`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L236)

<a id="api-d3f60b16f7998"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddFastBF16`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L300)

<a id="api-a973a13e8a774"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddFastBF16`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L300)

<a id="api-0b534d09f6dcd"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddFastF16`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L364)

<a id="api-156ba895a7270"></a> **`DefaultMmaComplexTensorOp`**。为复数矩阵乘选择默认的 TensorOp 组成及中间表示。模板选择 `WarpShape_`, `InstructionShape_`, `complex<float>`, `LayoutA`, `complex<float>`, `LayoutB`, `complex<float>`, `LayoutC`, `TransformA`, `TransformB`, `arch::OpMultiplyAddFastF16`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L364)

<a id="api-020345b88981f"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L501)

<a id="api-6af5975285cee"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L514)

<a id="api-569bc9c8d0597"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L569)

<a id="api-9053708eda8cc"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L582)

<a id="api-41a20b2638db0"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L501)

<a id="api-ea376fe36fe37"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L514)

<a id="api-1eaf6ada611c3"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L569)

<a id="api-d328759fd3af7"></a> **`GemmShape`**。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `16`, `8`, `4`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/warp/default_mma_complex_tensor_op.h#L582)

<a id="api-254c565fb7462"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/core_io.h#L249)

<a id="api-3f7bcade2e3e6"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/core_io.h#L251)

<a id="api-9deeb8ccc9579"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/core_io.h#L252)

<a id="api-79b161ffa4876"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/core_io.h#L253)

<a id="api-4781fe952e922"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/core_io.h#L249)

<a id="api-a03450b0d33be"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/core_io.h#L251)

<a id="api-72be951a139fa"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/core_io.h#L252)

<a id="api-d7e3c5ece51a1"></a> **`GemmShape`**（`::operator<<`）。以 M、N、K 顺序给出矩阵乘逻辑 tile。模板选择 `M`, `N`, `K`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/core_io.h#L253)

<a id="api-d88dc383b4da2"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L286)

<a id="api-2ffdfec2fca22"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L287)

<a id="api-40981ad736b56"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L288)

<a id="api-c7982377ebf7a"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L286)

<a id="api-65e3ad35b0837"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L287)

<a id="api-02b1d36f27554"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_0, _0>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L288)

<a id="api-64ac5700d630c"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L284)

<a id="api-96442f8eb0d6e"></a> **`Layout`**（`AllGather1D_TilingCD_RotatingA`）。构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride。模板选择 `cute::Shape<TP_, TP_>`, `cute::Stride<_1, _1>`。 [实际使用处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/schedules/dist_gemm_1d_schedules.hpp#L285)

[返回cutlass 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
