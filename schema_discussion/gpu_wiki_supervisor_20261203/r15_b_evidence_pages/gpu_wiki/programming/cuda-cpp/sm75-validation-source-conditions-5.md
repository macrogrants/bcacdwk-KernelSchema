# SM75 · 输入与测试条件（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-16002877340b2"></a> `SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L139)

<a id="rule-d512b5178bfc2"></a> `SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L161)

<a id="rule-c701052709d02"></a> `SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L183)

<a id="rule-e7ffba969448e"></a> `SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L205)

<a id="rule-d2102cb5f7708"></a> `SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L227)

<a id="rule-67786c7734ffa"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 128x256x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L85)

<a id="rule-d6b2fe884f161"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 256x128x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L116)

<a id="rule-35c7cc2ca1ced"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 128x128x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L147)

<a id="rule-c012fb04a29de"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 64x128x512_32x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L178)

<a id="rule-c8b9ad9e0ed92"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 128x64x512_64x32x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L209)

<a id="rule-95ca027141c22"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 64x64x512_32x32x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L240)

<a id="rule-6a9e4fc2a5d72"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 128x256x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L85)

<a id="rule-1df674c755f07"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 256x128x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L116)

<a id="rule-dc15222ca0d7b"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 128x128x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L147)

<a id="rule-2b1aec3e5f7de"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 64x128x512_32x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L178)

<a id="rule-f95caec01582b"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 128x64x512_64x32x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L209)

<a id="rule-3c724740059c1"></a> `SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32 / 64x64x512_32x32x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L240)

<a id="rule-20e9985d0b626"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 128x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L73)

<a id="rule-139aceaece52a"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 256x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L95)

<a id="rule-cfb06242be017"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L117)

<a id="rule-eaeb5e43fedc1"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L139)

<a id="rule-4b40b678d46cb"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L161)

<a id="rule-98df786bd6adf"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L182)

<a id="rule-f57be015b81e8"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L204)

<a id="rule-30ecd94ca9ac5"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L226)

<a id="rule-3730fdf8b1ddf"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 128x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L73)

<a id="rule-0a000ac7770b1"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 256x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L95)

<a id="rule-88651d65f8d1b"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L117)

<a id="rule-c6fbc241bf775"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L139)

<a id="rule-03e52ff955650"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L161)

<a id="rule-1a11f0b98f0a5"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L182)

<a id="rule-7ae56ab9cdf44"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L204)

<a id="rule-a0a929cc3e57d"></a> `SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L226)

<a id="rule-17ce5143126f8"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 128x256x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L85)

<a id="rule-b8f3d5ceba0f8"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 256x128x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L116)

<a id="rule-1721cfa37ca86"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 128x128x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L147)

<a id="rule-1d6f444633d14"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 64x128x512_32x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L178)

<a id="rule-1476971b85ffe"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 128x64x512_64x32x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L209)

<a id="rule-e2c0fd673ddcf"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 64x64x512_32x32x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L240)

<a id="rule-20d97667f1da1"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 128x256x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L85)

<a id="rule-e1243f9d76d5c"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 256x128x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L116)

<a id="rule-fef4f218b493e"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 128x128x512_64x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L147)

<a id="rule-5bce8795aa018"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 64x128x512_32x64x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L178)

<a id="rule-e3a64e76c6651"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 128x64x512_64x32x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L209)

<a id="rule-1dcd24bb865ba"></a> `SM75_Device_Gemm_b1t_b1n_s32t_wmma_tensor_op_s32 / 64x64x512_32x32x512_8x8x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_wmma_tensor_op_s32_sm75.cu#L240)

<a id="rule-32d999d94e024"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L83)

<a id="rule-5a6c758afb99a"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L115)

<a id="rule-d0dad9379a6a1"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32_align8 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L147)

<a id="rule-5198d25fdba25"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L179)

<a id="rule-ff4770c9c2e3e"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L211)

<a id="rule-d70d395d241c4"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L243)

<a id="rule-0026c0fc2adea"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L275)

<a id="rule-d98936823c0c3"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L307)

<a id="rule-010d8143f3972"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L339)

<a id="rule-b19db1fbe39fc"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L83)

<a id="rule-0816092b4acd6"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L115)

<a id="rule-c8130f58f296e"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32_align8 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L147)

<a id="rule-e10f24d712c57"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L179)

<a id="rule-3d1c4e354a395"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L211)

<a id="rule-b9d64398e270f"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L243)

<a id="rule-3b2dcec8582ff"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L275)

<a id="rule-ced518af8c51b"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L307)

<a id="rule-4f636c36b6a45"></a> `SM75_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm75.cu#L339)

<a id="rule-b6fb0a1ff36db"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L83)

<a id="rule-5a58e23a99fae"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L115)

<a id="rule-2ccc725592ca4"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32_align8 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L147)

<a id="rule-c7b76ccafc591"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L179)

<a id="rule-06d6b6f4d53fd"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L211)

<a id="rule-5f807a7c58817"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L243)

<a id="rule-ff112a91f0d56"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L275)

<a id="rule-69fef0c23bd80"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L307)

<a id="rule-e3ac6e94ad07f"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L339)

<a id="rule-b601743dee62d"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x64x128_16x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L371)

<a id="rule-97c26d546325b"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x128_16x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L403)

<a id="rule-d9d4845aa5053"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L435)

<a id="rule-af6c61ae47e20"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x256x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L467)

<a id="rule-05c0f5088cb1b"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x32x128_16x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L499)

<a id="rule-e0ac149628290"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x32x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L531)

<a id="rule-84e1e1b31dbc7"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x32x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L563)

<a id="rule-00bacc137e115"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L83)

<a id="rule-8e10e89f1bbb4"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L115)

<a id="rule-94d16c492d9ad"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32_align8 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L147)

<a id="rule-8b9d86453d035"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L179)

<a id="rule-b7a14c9de8c0f"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L211)

<a id="rule-f6b41ba5b1aa7"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L243)

<a id="rule-c1b16437d9197"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L275)

<a id="rule-8be747acd1617"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L307)

<a id="rule-1a0fd241b2f58"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L339)

<a id="rule-f3499fae21d55"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x64x128_16x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L371)

<a id="rule-f6922ed270ff9"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x128_16x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L403)

<a id="rule-6df278ad3b3d2"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x128x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L435)

<a id="rule-adab856853ebe"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 32x256x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L467)

<a id="rule-3570e028026c2"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 64x32x128_16x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L499)

<a id="rule-ee57dbcfc94f9"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 128x32x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L531)

<a id="rule-fee348e8ff971"></a> `SM75_Device_Gemm_s4t_s4n_s4t_tensor_op_s32 / 256x32x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4t_tensor_op_s32_sm75.cu#L563)

<a id="rule-92afcc38a6f5c"></a> `SM75_Device_GemmUniversal_f16n_f16t_f32n_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75.cu#L79)

<a id="rule-5595bce58b400"></a> `SM75_Device_GemmUniversal_f16n_f16t_f32n_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75.cu#L79)

<a id="rule-3f92deccff1a8"></a> `SM75_Device_GemmUniversal_f16n_f16t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16n_f16t_f32t_tensor_op_f32_sm75.cu#L79)

<a id="rule-8362e7bf0cfec"></a> `SM75_Device_GemmUniversal_f16n_f16t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16n_f16t_f32t_tensor_op_f32_sm75.cu#L79)

<a id="rule-c6ef42bda7fe1"></a> `SM75_Device_GemmUniversal_f16n_f16t_f32n_tensor_op_f32 / 64x64x32_32x32x32_updated_batch_count`。测试要求 `test::gemm::device::TestGemmUniversal<Gemm>( {128, 128, 2}, cutlass::gemm::GemmUniversalMode::kGemm, 15)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75.cu#L106)

[返回SM75 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-14216d3a2)
