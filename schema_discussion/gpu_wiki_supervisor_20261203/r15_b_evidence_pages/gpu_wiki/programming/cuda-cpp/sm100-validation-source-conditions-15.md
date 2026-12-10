# SM100 · 输入与测试条件（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c71c51e3b3df5"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_tensor_op_f16 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L289)

<a id="rule-fac7de4a0d56d"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L101)

<a id="rule-038c4b7889dff"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L148)

<a id="rule-9654899f1bed9"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_tensor_op_f16 / 128x128x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L195)

<a id="rule-566b31c26a975"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_tensor_op_f16 / 256x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L242)

<a id="rule-291b3b3a78360"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f16nhwc_tensor_op_f16 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L289)

<a id="rule-e53386bde2d02"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L100)

<a id="rule-632eefc73a35f"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L146)

<a id="rule-9f5bf013c35ba"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L192)

<a id="rule-05bd39de40ba5"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 256x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L238)

<a id="rule-fbb244c519ae3"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L284)

<a id="rule-97dd7a8ee8ad8"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L100)

<a id="rule-54be2a0d85099"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L146)

<a id="rule-172de656ec2e0"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 128x128x64_1x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L192)

<a id="rule-2892717c0a4e3"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 256x64x64_2x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L238)

<a id="rule-222fe321e0b60"></a> `SM100_device_conv2d_wgrad_implicitgemm_f16nhwc_f16nhwc_f32nhwc_tensor_op_f32 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv2d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L284)

<a id="rule-0d4856fd4a289"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L100)

<a id="rule-938c868c06325"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L146)

<a id="rule-1e08acee80fed"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L284)

<a id="rule-26d7cb648fa66"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L100)

<a id="rule-ce415b8b2ba21"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L146)

<a id="rule-f4a3a5d9eb508"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16.cu#L284)

<a id="rule-0b0bc01aa2987"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L101)

<a id="rule-573b0780c5028"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L148)

<a id="rule-3899845428c04"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L195)

<a id="rule-3ef7875e257e6"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L101)

<a id="rule-55178ed592a68"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L148)

<a id="rule-85480baad644a"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L195)

<a id="rule-5cb9fd2175f84"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L101)

<a id="rule-f8f9d2d265b34"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L148)

<a id="rule-49de301920c75"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f16ndhwc_tensor_op_f16 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f16_tensorop_f16_streamk.cu#L195)

<a id="rule-bf9d50ba29567"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc_tensor_op_f32 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L98)

<a id="rule-39772bca39875"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc_tensor_op_f32 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L142)

<a id="rule-bbc45d26ada34"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc_tensor_op_f32 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L274)

<a id="rule-f3783e7491866"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc_tensor_op_f32 / 64x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L98)

<a id="rule-442d6e61257e9"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc_tensor_op_f32 / 128x64x64_1x1x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L142)

<a id="rule-ebe15edb79bc4"></a> `SM100_device_conv3d_wgrad_implicitgemm_f16ndhwc_f16ndhwc_f32ndhwc_tensor_op_f32 / 256x128x64_2x2x1`。测试驱动 `test::conv::device::TestAllConv<Conv>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/wgrad/sm100_conv3d_wgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L274)

<a id="rule-ecb00a3584b47"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16t_f32t_tensorop_1sm_preferred_cluster / 64x128x64_0x0x1`。测试要求 `test::gemm::device::TestPlanarComplexPreferredClusterSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_preferred_cluster.cu#L108)

<a id="rule-6bff6eee8acf8"></a> `SM100_Device_Gemm_Planar_cbf16n_cbf16n_f32n_tensorop_2sm_preferred_cluster / 128x128x64_0x0x1`。测试要求 `test::gemm::device::TestPlanarComplexPreferredClusterSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_preferred_cluster.cu#L162)

<a id="rule-d17487416cae0"></a> `SM100_Device_Gemm_Planar_cf16t_cf16n_f32t_tensorop_1sm_preferred_cluster / 128x128x64_0x0x1`。测试要求 `test::gemm::device::TestPlanarComplexPreferredClusterSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_preferred_cluster.cu#L108)

<a id="rule-49a0ea7116f48"></a> `SM100_Device_Gemm_Planar_cf16n_cf16t_f32n_tensorop_2sm_preferred_cluster / 256x128x64_0x0x1`。测试要求 `test::gemm::device::TestPlanarComplexPreferredClusterSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_preferred_cluster.cu#L162)

<a id="rule-62343409ec480"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16t_f32t_tensorop_1sm / 128x128x64_1x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32.cu#L107)

<a id="rule-39b7820968500"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16n_f32n_tensorop_1sm / 512x256x64_4x4x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32.cu#L160)

<a id="rule-99f3ad5cda13e"></a> `SM100_Device_Gemm_Planar_cbf16n_cbf16n_f32n_tensorop_2sm / 128x64x64_2x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_2sm.cu#L107)

<a id="rule-e9d7fb6bfe5b2"></a> `SM100_Device_Gemm_Planar_cbf16n_cbf16t_f32t_tensorop_2sm / 256x256x64_4x4x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_2sm.cu#L160)

<a id="rule-e623164ab4005"></a> `SM100_Device_Gemm_Planar_cbf16c_cbf16n_f32n_tensorop_1sm / 128x64x64_1x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_conjugate_layout.cu#L107)

<a id="rule-20a2bb1376ff7"></a> `SM100_Device_Gemm_Planar_cbf16n_cbf16c_f32n_tensorop_1sm / 128x128x64_1x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_conjugate_layout.cu#L156)

<a id="rule-380dfebf92230"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16c_f32t_tensorop_2sm / 128x64x64_2x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_conjugate_layout.cu#L208)

<a id="rule-cb22ceca3fe36"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16t_f32n_tensorop_ptr_array_1sm / 128x64x64_1x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L114)

<a id="rule-d83061f8edf60"></a> `SM100_Device_Gemm_Planar_cbf16n_cbf16n_f32n_tensorop_ptr_array_1sm / 256x512x64_4x4x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L169)

<a id="rule-fd3fb040c0eb0"></a> `SM100_Device_Gemm_Planar_cbf16t_cbf16n_f32n_tensorop_ptr_array_2sm / 128x128x64_2x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L224)

<a id="rule-26b4fcec81763"></a> `SM100_Device_Gemm_Planar_cbf16n_cbf16t_f32n_tensorop_ptr_array_2sm / 512x256x64_4x4x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cbf16_cbf16_cbf16_tensor_op_cf32_ptr_array.cu#L279)

<a id="rule-b8763d25906ae"></a> `SM100_Device_Gemm_Planar_cf16n_cf16n_f32n_tensorop_1sm / 64x64x64_1x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32.cu#L107)

<a id="rule-14c27137c0bfe"></a> `SM100_Device_Gemm_Planar_cf16n_cf16t_f32t_tensorop_1sm / 512x512x64_4x4x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32.cu#L160)

<a id="rule-266808475bb9d"></a> `SM100_Device_Gemm_Planar_cf16t_cf16t_f32t_tensorop_2sm / 256x64x64_2x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_2sm.cu#L107)

<a id="rule-32d1232e399c0"></a> `SM100_Device_Gemm_Planar_cf16t_cf16n_f32n_tensorop_2sm / 256x512x64_4x4x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_2sm.cu#L160)

<a id="rule-8a5243f54baf9"></a> `SM100_Device_Gemm_Planar_cf16n_cf16c_f32n_tensorop_1sm / 128x128x64_1x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_conjugate_layout.cu#L107)

<a id="rule-9a8485cd83f1a"></a> `SM100_Device_Gemm_Planar_cf16c_cf16t_f32n_tensorop_1sm / 64x64x64_1x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_conjugate_layout.cu#L156)

<a id="rule-f2c807dc1b809"></a> `SM100_Device_Gemm_Planar_cf16c_cf16c_f32t_tensorop_2sm / 256x64x64_2x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_conjugate_layout.cu#L209)

<a id="rule-5767194d4f88e"></a> `SM100_Device_Gemm_Planar_cf16t_cf16n_f32n_tensorop_ptr_array_1sm / 128x128x64_1x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L114)

<a id="rule-abda6ca78c5d7"></a> `SM100_Device_Gemm_Planar_cf16n_cf16t_f32n_tensorop_ptr_array_1sm / 128x128x64_2x2x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L169)

<a id="rule-c9743505a8992"></a> `SM100_Device_Gemm_Planar_cf16t_cf16t_f32n_tensorop_ptr_array_2sm / 128x64x64_2x1x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L224)

<a id="rule-cc4296441376a"></a> `SM100_Device_Gemm_Planar_cf16n_cf16n_f32n_tensorop_ptr_array_2sm / 512x512x64_4x4x1`。测试要求 `test::gemm::device::TestPlanarComplexSmall<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_gemm_planar_cf16_cf16_cf16_tensor_op_cf32_ptr_array.cu#L279)

<a id="rule-a38d8154e4fad"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f16_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L67)

<a id="rule-27921392148d9"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f16_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L89)

<a id="rule-d3b0f931b897a"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f16_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L67)

<a id="rule-b369047bc8c6a"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f16_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f16.cu#L89)

<a id="rule-e2601154eea99"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f32_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L67)

<a id="rule-8ad4c201b5b83"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f32_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L89)

<a id="rule-85e6f71b2ba27"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f32_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L67)

<a id="rule-ae5d103ecc286"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f32_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f32.cu#L89)

<a id="rule-6cb36282338f5"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / omma_f4_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L67)

<a id="rule-9d5823b710745"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / omma_f4_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L67)

<a id="rule-3d7531e6de56a"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L67)

<a id="rule-3ffed987ba6b7"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L89)

<a id="rule-bfadb032e1865"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L67)

<a id="rule-56c4f45397e68"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L89)

<a id="rule-c1bfff51bf60c"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L67)

<a id="rule-1314c25f145c0"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L89)

<a id="rule-852a40b6e3d3c"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L67)

<a id="rule-35b3b2932263d"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L89)

<a id="rule-c0b6564dc107f"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L67)

<a id="rule-064fefa53356a"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L89)

<a id="rule-7d038d249a72a"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_t`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L67)

<a id="rule-f20ab62dddbeb"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_n`。测试要求 `testbed.run_auto()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L89)

<a id="rule-51652c837f039"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / omma_f4_runtimedtype_t`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L89)

<a id="rule-cfcdbdc8f084f"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / omma_f4_runtimedtype_t`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_omma.cu#L89)

<a id="rule-6c797222ec499"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_runtimedtype_t`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L112)

<a id="rule-5104eaa74e90a"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_runtimedtype_n`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L135)

<a id="rule-2c1234b78a771"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_runtimedtype_t`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L112)

<a id="rule-05cccf0e0a770"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f4_runtimedtype_n`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f4_qmma.cu#L135)

<a id="rule-aad8c573e7567"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_runtimedtype_t`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L112)

<a id="rule-f4294d7649acd"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_runtimedtype_n`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L135)

<a id="rule-d6dd64ca54c0e"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_runtimedtype_t`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L112)

<a id="rule-5d958a57107ba"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f6_runtimedtype_n`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f6.cu#L135)

<a id="rule-083ec21d0ee2e"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_runtimedtype_t`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L111)

<a id="rule-e32af656645eb"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_runtimedtype_n`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L133)

<a id="rule-86634d412cee7"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_runtimedtype_t`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L111)

<a id="rule-684160045b187"></a> `SM100_Structured_Sparse_Gemm_Compressor_Device / f8_runtimedtype_n`。测试要求 `testbed.run_auto_small()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/transform/device/sm100_sparse_gemm_compressor_f8.cu#L133)

<a id="rule-1e32c307f03a1"></a> `cutlass3x_sm100_tensorop_gemm_f16_f16_f32_void_f16_128x256x64_1x1x1_0_tnt_align8_1sm / stage_check`。测试要求 `Stages == 4` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm100_tensorop_gemm/extra_tests/sm100_gemm_f16_f16_f32_void_f16_stage.cu#L220)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
