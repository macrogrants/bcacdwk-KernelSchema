# SM60 · 输入与测试条件

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-88bc0140947d3"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L126)

<a id="rule-92e8be37a536d"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L198)

<a id="rule-b51fdd8befe9e"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_64x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L270)

<a id="rule-3f3c8196c4f43"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L342)

<a id="rule-0c7e66f2e3157"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L414)

<a id="rule-a6a08752a5e1f"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L486)

<a id="rule-3b04b4b060e4c"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_32x64_32x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L126)

<a id="rule-285039c63d310"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_64x64_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L198)

<a id="rule-2ee13786dbfd3"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_64x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L270)

<a id="rule-8caac04af8fa6"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_128x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L342)

<a id="rule-15bde68cfff37"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_128x256_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L414)

<a id="rule-d16c5b28583a2"></a> `SM60_Epilogue_threadblock_epilogue / simt_f16_256x128_64x64x8`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_simt_sm60.cu#L486)

<a id="rule-dfed53505d9e9"></a> `SM60_Device_Conv2d_Fprop_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 128x128_8x2_64x64x8`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dFprop>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L86)

<a id="rule-80f501e4b343a"></a> `SM60_Device_Conv2d_Fprop_Optimized_ImplicitGemm_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 128x128_8x2_64x64x8`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dFprop>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L132)

<a id="rule-28cc70a94ed4f"></a> `SM60_Device_Conv2d_Fprop_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 128x128_8x2_64x64x8`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dFprop>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L86)

<a id="rule-fc9d15e041831"></a> `SM60_Device_Conv2d_Fprop_Optimized_ImplicitGemm_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 128x128_8x2_64x64x8`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dFprop>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L132)

<a id="rule-81f8c5c7bcd6a"></a> `SM60_Device_Depthwise_Fprop_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 128x128_8x2_64x64x8`。测试要求 `test::conv::device::TestSpecificConv2d<DepthwiseFprop>( DepthwiseFpropProblemSizes())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L172)

<a id="rule-12438059c7437"></a> `SM60_Device_Depthwise_Fprop_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x64_8x2_32x32x8`。测试要求 `test::conv::device::TestSpecificConv2d<DepthwiseFprop>( DepthwiseFpropProblemSizes())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L218)

<a id="rule-71bb17bbd0ad1"></a> `SM60_Device_Depthwise_Fprop_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 128x128_8x2_64x64x8`。测试要求 `test::conv::device::TestSpecificConv2d<DepthwiseFprop>( DepthwiseFpropProblemSizes())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L172)

<a id="rule-e906a52035288"></a> `SM60_Device_Depthwise_Fprop_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x64_8x2_32x32x8`。测试要求 `test::conv::device::TestSpecificConv2d<DepthwiseFprop>( DepthwiseFpropProblemSizes())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L218)

<a id="rule-ce43d48a721ad"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_Optimized_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x32_4_8x32_3x3`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter3x3())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L230)

<a id="rule-25eb3b435fc9f"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_Optimized_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x64_3_16x64_5x5`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter5x5())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L327)

<a id="rule-c3715a5753621"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_Optimized_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x32_3_16x32_5x37`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter5x37())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L425)

<a id="rule-af659007c3f0d"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_Optimized_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x32_4_8x32_3x3`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter3x3())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L230)

<a id="rule-2ff781f74cabf"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_Optimized_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x64_3_16x64_5x5`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter5x5())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L327)

<a id="rule-a3f9cfedb5252"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_Optimized_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x32_3_16x32_5x37`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter5x37())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L425)

<a id="rule-6ccfcd22712d2"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_FixedStrideDilation_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x32_4_8x32_Filter3x3_Stride1x1_Dilation1x1`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter3x3_stride1x1_dilation1x1())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L217)

<a id="rule-5d7a0837da03b"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_FixedStrideDilation_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x32_4_8x32_Filter3x3_Stride2x2_Dilation2x2`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter3x3_stride2x2_dilation2x2())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L318)

<a id="rule-31eaf1b6b7bd7"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_FixedStrideDilation_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x64_3_16x64_Filter5x5_Stride1x1_Dilation1x1`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter5x5_stride1x1_dilation1x1())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L419)

<a id="rule-89ea28f6c2f8b"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_FixedStrideDilation_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x64_3_16x64_Filter5x5_Stride2x2_Dilation2x2`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter5x5_stride2x2_dilation2x2())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L520)

<a id="rule-f1a55048f3d35"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_FixedStrideDilation_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x32_4_8x32_Filter3x3_Stride1x1_Dilation1x1`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter3x3_stride1x1_dilation1x1())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L217)

<a id="rule-5a1ebd6bfe4ae"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_FixedStrideDilation_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x32_4_8x32_Filter3x3_Stride2x2_Dilation2x2`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter3x3_stride2x2_dilation2x2())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L318)

<a id="rule-7141f43907f71"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_FixedStrideDilation_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x64_3_16x64_Filter5x5_Stride1x1_Dilation1x1`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter5x5_stride1x1_dilation1x1())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L419)

<a id="rule-a75b68b8b2b24"></a> `SM60_Device_Depthwise_conv2d_Fprop_Direct_Conv_FixedStrideDilation_f16nhwc_f16nhwc_f16nhwc_simt_f16 / 64x64_3_16x64_Filter5x5_Stride2x2_Dilation2x2`。测试要求 `test::conv::device::TestSpecificDepthwiseDirectConv2d<Direct2dConv>( DepthwiseFpropProblemSizes_filter5x5_stride2x2_dilation2x2())` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/depthwise_conv2d_fprop_direct_conv_fixed_stride_dilation_f16nhwc_f16nhwc_f16nhwc_simt_f16_sm60.cu#L520)

[返回SM60 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-e7eab413f)
