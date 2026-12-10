# SM60 · 配置与计算方式

以函数、类型或宏的固定定义为依据，检查哪一项输入或配置会改变本次选择。

<a id="contract-7640e7677714745"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L193)

<a id="contract-fc2b7364047d9be"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L290)

<a id="contract-2262199dea59c8f"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L388)

<a id="contract-82b5d8547a16d69"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L193)

<a id="contract-92de3ecdad52fa2"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L290)

<a id="contract-fed581c955fcbb5"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L388)

<a id="contract-feab7a93d8b9d50"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L178)

<a id="contract-8cb3cb801edb9eb"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L279)

<a id="contract-7991a481661b5ff"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L380)

<a id="contract-e9e00455e03bb6b"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L481)

<a id="contract-5b8fa0438017e4d"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L178)

<a id="contract-2c53e6af36dabd0"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L279)

<a id="contract-cd969a4b9946269"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L380)

<a id="contract-5ebff328f6d20c4"></a> 配置 `kEpilogueElementsPerAccess` 在本体取 `128 / cutlass::sizeof_bits<ElementOutput>::value`。 该项给单次向量操作的元素数，换算字节应再乘元素位宽/8。 [源中定义](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L481)

[返回SM60 专题](launch-and-data-movement.md#types) · [GPU Wiki 目录](../../README.md)
