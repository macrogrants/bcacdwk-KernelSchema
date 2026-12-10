# SM80 · 输入与测试条件（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-09868e5073cb5"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x128_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L82)

<a id="rule-8c6e919d782dc"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 256x128_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L122)

<a id="rule-e69839b67ba87"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x256_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L162)

<a id="rule-9f087ac40851b"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 256x64_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L202)

<a id="rule-0dd2832fadea3"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x256_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L242)

<a id="rule-8ee1d06ff5d21"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x64_64x4_64x32x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L282)

<a id="rule-464d913e2d560"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x128_64x4_32x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L322)

<a id="rule-e369e3e972252"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x64_64x6_32x32x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L362)

<a id="rule-7957042295866"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x128_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L402)

<a id="rule-3e6daa742f5de"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 256x128_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L442)

<a id="rule-1fd580d8fc135"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x256_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L482)

<a id="rule-f4e3c16a59b8c"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 256x64_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L522)

<a id="rule-6781dddcd7d2e"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x256_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L562)

<a id="rule-59d20bf57e342"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x64_64x4_64x32x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L602)

<a id="rule-e6332ceeba30a"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x128_64x4_32x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L642)

<a id="rule-ac3bb3ca7528f"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x64_64x6_32x32x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L682)

<a id="rule-b96116664563c"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x128_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L82)

<a id="rule-93f495f8cc1f1"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 256x128_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L122)

<a id="rule-1f0c5eb1cf7d3"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x256_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L162)

<a id="rule-e9865724086bf"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 256x64_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L202)

<a id="rule-87aefa29a77cc"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x256_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L242)

<a id="rule-63cd5ceb16314"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x64_64x4_64x32x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L282)

<a id="rule-46210bbe4d8cd"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x128_64x4_32x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L322)

<a id="rule-4e2a7e728f17a"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x64_64x6_32x32x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L362)

<a id="rule-ba630cf016dd3"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x128_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L402)

<a id="rule-92e0cc9826d6f"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 256x128_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L442)

<a id="rule-1458f27c2328a"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x256_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L482)

<a id="rule-79e21aa50880a"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 256x64_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L522)

<a id="rule-857dc2afe9362"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x256_64x3_64x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L562)

<a id="rule-e47008def187e"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 128x64_64x4_64x32x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L602)

<a id="rule-87084250ad41e"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x128_64x4_32x64x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L642)

<a id="rule-36469bb10174a"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32 / 64x64_64x6_32x32x64`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 32>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s8ncxhwx_s8cxrskx_s8ncxhwx_tensor_op_s32_sm80.cu#L682)

<a id="rule-c18c8767b5f96"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 128x128_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L83)

<a id="rule-7570d479af573"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 256x128_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L123)

<a id="rule-dad451447cf0b"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 128x256_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L163)

<a id="rule-1ee079789e3c3"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 256x64_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L203)

<a id="rule-427f7d0dd7fb1"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 64x256_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L243)

<a id="rule-1a30914a1e49a"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 64x128_128x4_32x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L283)

<a id="rule-14a0ee8b6080d"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 128x128_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L323)

<a id="rule-4b0de57231a52"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 256x128_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L363)

<a id="rule-532ff0a378246"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 128x256_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L403)

<a id="rule-ba9ccf0c9d977"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 256x64_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L443)

<a id="rule-258c4cdfcb7b5"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 64x256_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L483)

<a id="rule-3f4c598fda227"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 64x128_128x4_32x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L523)

<a id="rule-23b426c6460a1"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 128x128_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L83)

<a id="rule-c9565e80d873f"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 256x128_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L123)

<a id="rule-6f003309a6448"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 128x256_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L163)

<a id="rule-9901a9a375993"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 256x64_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L203)

<a id="rule-e2312f623a9f2"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 64x256_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L243)

<a id="rule-eac3f2b3a0f69"></a> `SM80_Device_Conv2d_Fprop_Analytic_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 64x128_128x4_32x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L283)

<a id="rule-6e9f4f6797dbb"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 128x128_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L323)

<a id="rule-b6db7ca00c6cf"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 256x128_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L363)

<a id="rule-7dd6ec15cc395"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 128x256_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L403)

<a id="rule-0a84a6dc3b22e"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 256x64_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L443)

<a id="rule-a0991d2643033"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 64x256_128x3_64x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L483)

<a id="rule-494e549e67a69"></a> `SM80_Device_Conv2d_Fprop_Optimized_ImplicitGemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32 / 64x128_128x4_32x64x128`。测试驱动 `(test::conv::device::TestAllInterleavedConv2d<Conv2dFprop, 64>())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_implicit_gemm_s4ncxhwx_s4cxrskx_s4ncxhwx_tensor_op_s32_sm80.cu#L523)

<a id="rule-42b60f258bb29"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L93)

<a id="rule-ee5973ef8259c"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L128)

<a id="rule-e5d94beec04bf"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_l_tensor_op_f64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L163)

<a id="rule-4561859b77254"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_l_tensor_op_f64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L198)

<a id="rule-cce5cefb05c8b"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L233)

<a id="rule-f97e693110437"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_u_tensor_op_f64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L268)

<a id="rule-9a3d4dfcabe9f"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_u_tensor_op_f64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L303)

<a id="rule-88217c40d7d74"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L93)

<a id="rule-f6a6ed7605a3a"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L128)

<a id="rule-e271bf058f8fc"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_l_tensor_op_f64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L163)

<a id="rule-eb25e6fa46f5e"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_l_tensor_op_f64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L198)

<a id="rule-5e9861a089380"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L233)

<a id="rule-59465bd542dd7"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_u_tensor_op_f64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L268)

<a id="rule-6fe42c6b5b74d"></a> `SM80_Device_Her2KGrouped_cf64h_cf64n_u_tensor_op_f64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64h_cf64n_tensor_op_f64_grouped_sm80.cu#L303)

<a id="rule-364cee0bc4fe5"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L93)

<a id="rule-d35621c426941"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L128)

<a id="rule-ff27c9229cdc5"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_l_tensor_op_f64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L163)

<a id="rule-3599925d6c27d"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_l_tensor_op_f64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L198)

<a id="rule-cae2e8798c9c6"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L233)

<a id="rule-0c92e0ad3a303"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_u_tensor_op_f64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L268)

<a id="rule-e696a1561418b"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_u_tensor_op_f64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L303)

<a id="rule-90b9b3a122973"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L93)

<a id="rule-7f9d14b58e49a"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L128)

<a id="rule-351ceffeab1cd"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_l_tensor_op_f64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L163)

<a id="rule-a5216535d29bd"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_l_tensor_op_f64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L198)

<a id="rule-31fce951fd075"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L233)

<a id="rule-1d1e5437d3852"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_u_tensor_op_f64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L268)

<a id="rule-beaa2956a371e"></a> `SM80_Device_Her2KGrouped_cf64n_cf64n_u_tensor_op_f64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L303)

<a id="rule-a6c5cc8fe3d03"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_l_tensor_op_cf64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L91)

<a id="rule-50f17a9e82227"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_l_tensor_op_cf64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L126)

<a id="rule-e317ea3d577fb"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_l_tensor_op_cf64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L161)

<a id="rule-c068017ef78a6"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_l_tensor_op_cf64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L196)

<a id="rule-75f528be4405b"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_u_tensor_op_cf64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L231)

<a id="rule-843018f3a424b"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_u_tensor_op_cf64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L266)

<a id="rule-68770f59f158a"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_u_tensor_op_cf64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L301)

<a id="rule-4bf250abeb22f"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_l_tensor_op_cf64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L91)

<a id="rule-211464da176c4"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_l_tensor_op_cf64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L126)

<a id="rule-b18c57136b661"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_l_tensor_op_cf64 / 64x32x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L161)

<a id="rule-d1174e6d6bd0d"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_l_tensor_op_cf64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L196)

<a id="rule-3f0f096fc16a4"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_u_tensor_op_cf64 / 32x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L231)

<a id="rule-dff1d3e695c2c"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_u_tensor_op_cf64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L266)

<a id="rule-ab5a69293e9af"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64n_u_tensor_op_cf64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_grouped_sm80.cu#L301)

<a id="rule-b5f0ed1a39089"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64t_tensor_op_f64_grouped_sm80.cu#L91)

<a id="rule-9f67e97f7463b"></a> `SM80_Device_Syr2kGrouped_cf64n_cf64t_l_tensor_op_f64 / 64x64x16_32x32x16`。测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64t_tensor_op_f64_grouped_sm80.cu#L126)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
