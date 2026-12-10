# SM70 · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-1a6c8bde4cefc"></a> `SM70_Epilogue_threadblock_epilogue / f16_wmma_tensor_op_64x64_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L121)

<a id="rule-93a6dcc0cacb1"></a> `SM70_Epilogue_threadblock_epilogue / f16_wmma_tensor_op_64x128_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L187)

<a id="rule-581fabb45a6ca"></a> `SM70_Epilogue_threadblock_epilogue / f32_wmma_tensor_op_64x64_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L258)

<a id="rule-86af6c8068cd4"></a> `SM70_Epilogue_threadblock_epilogue / f16_wmma_tensor_op_64x64_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L121)

<a id="rule-2461efd6aeffa"></a> `SM70_Epilogue_threadblock_epilogue / f16_wmma_tensor_op_64x128_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L187)

<a id="rule-7e60018ca4d8d"></a> `SM70_Epilogue_threadblock_epilogue / f32_wmma_tensor_op_64x64_64x64x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/epilogue/threadblock/epilogue_wmma_tensor_op_sm70.cu#L258)

<a id="rule-2d3b94df4076c"></a> `SM70_Device_Conv2d_Dgrad_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dDgrad>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_dgrad_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L82)

<a id="rule-2c63f0a1e0eb3"></a> `SM70_Device_Conv2d_Dgrad_Optimized_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_unity_stride / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dDgrad>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_dgrad_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L122)

<a id="rule-28f142923949c"></a> `SM70_Device_Conv2d_Dgrad_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dDgrad>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_dgrad_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L82)

<a id="rule-1a9eab74090e8"></a> `SM70_Device_Conv2d_Dgrad_Optimized_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_unity_stride / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dDgrad>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_dgrad_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L122)

<a id="rule-216eb36f174fa"></a> `SM70_Device_Conv2d_Fprop_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dFprop>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L82)

<a id="rule-b7f61a4c2e19c"></a> `SM70_Device_Conv2d_Fprop_Optimized_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dFprop>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L123)

<a id="rule-4d907ef57d7fa"></a> `SM70_Device_Conv2d_Fprop_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dFprop>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L82)

<a id="rule-4d672c92348b7"></a> `SM70_Device_Conv2d_Fprop_Optimized_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dFprop>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L123)

<a id="rule-cff14ddb55384"></a> `SM70_Device_Conv2d_Wgrad_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dWgrad>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_wgrad_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L79)

<a id="rule-9eb99df417ee0"></a> `SM70_Device_Conv2d_Wgrad_Analytic_ImplicitGemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128_32x2_64x64x32`。测试驱动 `test::conv::device::TestAllConv2d<Conv2dWgrad>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_wgrad_implicit_gemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32_sm70.cu#L79)

<a id="rule-c91141290a036"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L85)

<a id="rule-6e6963e895928"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L120)

<a id="rule-5811b5c4326ee"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L154)

<a id="rule-db394d6ace471"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L85)

<a id="rule-2eec7a1cfbf4b"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L120)

<a id="rule-178c523afcbca"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L154)

<a id="rule-6880506b9464e"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-5e30e450f22a4"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L118)

<a id="rule-24fa826c71673"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L152)

<a id="rule-00816e2e8fa49"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-831b9b1fc75ef"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L118)

<a id="rule-6d06330f7cf05"></a> `SM70_Device_Gemm_f16n_f16n_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L152)

<a id="rule-805f5b1a8a14b"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L83)

<a id="rule-4e7f4527c46f7"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L114)

<a id="rule-e7716b65d4034"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L145)

<a id="rule-73810575990db"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L176)

<a id="rule-03f00638e8e46"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L207)

<a id="rule-525876182e925"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 64x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L238)

<a id="rule-eb92716dd466b"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L269)

<a id="rule-0ebaeebc60c7d"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L83)

<a id="rule-70adc609450ea"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L114)

<a id="rule-bb204d439cd66"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L145)

<a id="rule-0fedfb0c64057"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L176)

<a id="rule-47fbb8ec73029"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L207)

<a id="rule-a7cca3624f8ce"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 64x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L238)

<a id="rule-a3e78fe4d756b"></a> `SM70_Device_Gemm_f16n_f16n_f16t_volta_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_volta_tensor_op_f32_sm70.cu#L269)

<a id="rule-0d8c756446f8c"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L84)

<a id="rule-21635dc2c0fa2"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L115)

<a id="rule-267acb3247978"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L147)

<a id="rule-e74cb76e91af4"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L178)

<a id="rule-958786c51138f"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L209)

<a id="rule-38ec4b920c903"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L240)

<a id="rule-f880963f8b62d"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L271)

<a id="rule-7f19d7dae1ee8"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L302)

<a id="rule-dbf9c78d53f6e"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L334)

<a id="rule-f4bad42f1aefc"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L368)

<a id="rule-c0c16b29b1953"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L402)

<a id="rule-8ef01a8a6db30"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L84)

<a id="rule-54a7e1e1ff439"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L115)

<a id="rule-39881d36e6576"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L147)

<a id="rule-fe208cec07939"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L178)

<a id="rule-633c25a96f28e"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L209)

<a id="rule-1330ff1a0f33c"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L240)

<a id="rule-80f2615e6abcc"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L271)

<a id="rule-e7f3242effd9f"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L302)

<a id="rule-6b44f1e3cbe6a"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L334)

<a id="rule-6952fd73ab108"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L368)

<a id="rule-800c0fbc6be0b"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L402)

<a id="rule-7f1322da85211"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-505bd49008ca5"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L115)

<a id="rule-4b149fdd86fff"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L146)

<a id="rule-3fc1607376529"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L177)

<a id="rule-aebd99bd49eb7"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L208)

<a id="rule-d668e854d330b"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L239)

<a id="rule-bd292b4da3b3a"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L270)

<a id="rule-c0f39949e9681"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L301)

<a id="rule-117c194c7ec2a"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L333)

<a id="rule-75d7e0583581c"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L367)

<a id="rule-8cfdf951ae296"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L401)

<a id="rule-33bc9fe633ae7"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-becae25c9d629"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L115)

<a id="rule-0146b5a7580c2"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L146)

<a id="rule-afbfb94d0c439"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L177)

<a id="rule-1c7778158a289"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L208)

<a id="rule-e290282e889d4"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L239)

<a id="rule-d52ab3832f752"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L270)

<a id="rule-854ea8fcd72b3"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L301)

<a id="rule-e51ba20a345c2"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L333)

<a id="rule-49e9d81feea5d"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L367)

<a id="rule-5140b035ae2d1"></a> `SM70_Device_Gemm_f16n_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L401)

<a id="rule-7d835e1e6833a"></a> `SM70_Device_Gemm_f16n_f16n_f32n_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L86)

<a id="rule-2df227f7eb325"></a> `SM70_Device_Gemm_f16n_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L121)

<a id="rule-352100dbd0724"></a> `SM70_Device_Gemm_f16n_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L155)

<a id="rule-f6c5fa76fdd09"></a> `SM70_Device_Gemm_f16n_f16n_f32n_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L86)

<a id="rule-9b4cb345b9e87"></a> `SM70_Device_Gemm_f16n_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L121)

<a id="rule-f2d4c50cde251"></a> `SM70_Device_Gemm_f16n_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L155)

<a id="rule-1a387e9724e68"></a> `SM70_Device_Gemm_f16n_f16n_f32t_volta_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70.cu#L83)

<a id="rule-1eafce652db8c"></a> `SM70_Device_Gemm_f16n_f16n_f32t_volta_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70.cu#L114)

<a id="rule-5dbc2d32dcfae"></a> `SM70_Device_Gemm_f16n_f16n_f32t_volta_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70.cu#L145)

<a id="rule-ae7b540b8156f"></a> `SM70_Device_Gemm_f16n_f16n_f32t_volta_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70.cu#L176)

<a id="rule-916be3da5f94f"></a> `SM70_Device_Gemm_f16n_f16n_f32t_volta_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70.cu#L207)

<a id="rule-fe2340cdb4b2a"></a> `SM70_Device_Gemm_f16n_f16n_f32t_volta_tensor_op_f32 / 64x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70.cu#L238)

<a id="rule-dabeda379abfb"></a> `SM70_Device_Gemm_f16n_f16n_f32t_volta_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70.cu#L269)

<a id="rule-ce2c476c9feaa"></a> `SM70_Device_Gemm_f16n_f16n_f32t_volta_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_volta_tensor_op_f32_sm70.cu#L83)

[返回SM70 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2d0674909)
