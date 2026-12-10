# SM70 · 输入与测试条件（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-eb53b9efe4fdb"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L208)

<a id="rule-d7ee8ce427bd3"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L239)

<a id="rule-b1e1d81ac5602"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L270)

<a id="rule-658035a67ef6e"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L301)

<a id="rule-a065d8afed927"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L333)

<a id="rule-362bc4fb77953"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L367)

<a id="rule-5d32c9a5de622"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L401)

<a id="rule-37539cd6910f4"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-aec465514e777"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L115)

<a id="rule-81f153dbcd010"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L146)

<a id="rule-0bd2bc577542a"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L177)

<a id="rule-8561fd98f8327"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L208)

<a id="rule-17b139d8be762"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L239)

<a id="rule-657243835e08e"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L270)

<a id="rule-39b5a95040585"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L301)

<a id="rule-4c7b332f3d0c8"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L333)

<a id="rule-b9126a929c58b"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L367)

<a id="rule-2513c04f6939d"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L401)

<a id="rule-46f7ec546a1e1"></a> `SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-5944825808e6b"></a> `SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L118)

<a id="rule-0bf7ba358c280"></a> `SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L152)

<a id="rule-35b5cc00da60f"></a> `SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-879d4c9b0cca0"></a> `SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L118)

<a id="rule-13ae2c077ef27"></a> `SM70_Device_Gemm_f16t_f16t_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_wmma_tensor_op_f32_sm70.cu#L152)

<a id="rule-a0da397658c8d"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L83)

<a id="rule-9f54614ba0c91"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L114)

<a id="rule-1906e0e2a82a1"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L145)

<a id="rule-7c7036aa9c9f3"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L176)

<a id="rule-135fb88a0c08b"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L207)

<a id="rule-d2af1120d6300"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L238)

<a id="rule-00bf2e2a3df56"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L83)

<a id="rule-9ced0687872be"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L114)

<a id="rule-cbdb9c07da8ff"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L145)

<a id="rule-e376de97fac18"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L176)

<a id="rule-082fdb12fe2a6"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L207)

<a id="rule-96896d7cfae92"></a> `SM70_Device_Gemm_f16t_f16t_f32t_volta_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_volta_tensor_op_f32_sm70.cu#L238)

<a id="rule-389654058c16f"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-d9280b6134000"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L116)

<a id="rule-73a50851cd234"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L147)

<a id="rule-88db2204af6aa"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L178)

<a id="rule-2ae88dec596a4"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L209)

<a id="rule-2a6fe323e9858"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L240)

<a id="rule-4eca67b38b91e"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L271)

<a id="rule-6026956adc3f7"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L306)

<a id="rule-fca05afa1f75e"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L340)

<a id="rule-b6517cd9648fa"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-f265540c86542"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L116)

<a id="rule-2b902a24ecb28"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L147)

<a id="rule-e9c86ad112f0c"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L178)

<a id="rule-2506b8b788200"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L209)

<a id="rule-3d87c25c0b80f"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L240)

<a id="rule-35bc96983151f"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L271)

<a id="rule-edbcb6e087107"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L306)

<a id="rule-f4ee41bbca4fe"></a> `SM70_Device_Gemm_f16t_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L340)

<a id="rule-e0e34509d6916"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_with_broadcast_sm70.cu#L114)

<a id="rule-57e9991546716"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_sm70.cu#L114)

<a id="rule-cdf4dd714d42f"></a> `::operator()`。测试失败的条件是该谓词不成立：`is_static<TileShape>::value`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L193)

<a id="rule-248764970310c"></a> `::operator()`。测试失败的条件是该谓词不成立：`is_static<TileShape>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm.hpp#L196)

<a id="rule-5406f88b59d56"></a> `::operator()`。测试失败的条件是该谓词不成立：`is_static<TileShape>::value`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L203)

<a id="rule-dd7d73b978501"></a> `::operator()`。测试失败的条件是该谓词不成立：`is_static<TileShape>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm.hpp#L196)

<a id="rule-db29ccdc566bf"></a> `::operator()`。测试失败的条件是该谓词不成立：`is_static<TileShape>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/kernel/sm70_gemm.hpp#L196)

<a id="rule-e969743ab6574"></a> `::operator()`。测试失败的条件是该谓词不成立：`is_static<TileShape>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm.hpp#L196)

<a id="rule-db47076b37947"></a> `::operator()`。测试失败的条件是该谓词不成立：`is_static<TileShape>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L203)

<a id="rule-27367955e86a1"></a> `::operator()`。测试失败的条件是该谓词不成立：`is_static<TileShape>::value`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/sm70_gemm_array.hpp#L203)

<a id="rule-80ae4ee335010"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<1>(tRS_rAcc) % size<3>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L356)

<a id="rule-5a44f09fc3a47"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<1>(tRS_rAcc) % size<3>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L356)

<a id="rule-36783bc68556b"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<1>(tRS_rAcc) % size<3>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L356)

<a id="rule-fe8ccb47727a4"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<1>(tRS_rAcc) % size<3>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L285)

<a id="rule-b951f90a5b7f5"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<1>(tRS_rAcc) % size<3>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L285)

<a id="rule-5bf1b878685e9"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<2>(tRS_rAcc) % size<4>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L357)

<a id="rule-62fe555a7844b"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<2>(tRS_rAcc) % size<4>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L357)

<a id="rule-47fc8e2a2e370"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<2>(tRS_rAcc) % size<4>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L357)

<a id="rule-a320d486e0ce5"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<2>(tRS_rAcc) % size<4>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L286)

<a id="rule-bd261e888d309"></a> `::operator()`。测试失败的条件是该谓词不成立：`size<2>(tRS_rAcc) % size<4>(tSR_gC) == 0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/sm70_epilogue_vectorized_array.hpp#L286)

<a id="rule-a9dc27fc03fe9"></a> `Epilogue::CUTE_STATIC_ASSERT`。测试失败的条件是该谓词不成立：`typename TiledCopyS2R::TiledNumThr{} == size<0>(typename TiledMma::AtomLayoutC_TV{}`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L237)

<a id="rule-20ec402a0f65d"></a> `Epilogue::operator()`。测试失败的条件是该谓词不成立：`size<1>(tCaC) % size<3>(tDgC) == 0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L235)

<a id="rule-8cb2bdfdf010d"></a> `Epilogue::operator()`。测试失败的条件是该谓词不成立：`size<2>(tCaC) % size<4>(tDgC) == 0`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/epilogue/collective/sm70_epilogue_vectorized.hpp#L236)

<a id="rule-801102c7d5283"></a> `SM70_Device_GemmPlanarComplex_f16n_f16n_f16n_tensor_op_f32_884 / 128x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L218)

<a id="rule-fbcf2bf982ebb"></a> `SM70_Device_GemmPlanarComplex_f16n_f16n_f16n_tensor_op_f32_884 / 128x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L218)

<a id="rule-4c11185256254"></a> `SM70_Device_GemmPlanarComplex_f16n_f16n_f16n_tensor_op_f32_884 / 64x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L261)

<a id="rule-ef1e9f60ac6df"></a> `SM70_Device_GemmPlanarComplex_f16n_f16n_f16n_tensor_op_f32_884 / 64x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L261)

<a id="rule-38634fad7f5fc"></a> `SM70_Device_GemmPlanarComplex_f16t_f16t_f16n_tensor_op_f32_884 / 128x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L305)

<a id="rule-ef6f1c6478fc6"></a> `SM70_Device_GemmPlanarComplex_f16t_f16t_f16n_tensor_op_f32_884 / 128x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L305)

<a id="rule-23f3071a235e7"></a> `SM70_Device_GemmPlanarComplex_f16t_f16t_f16n_tensor_op_f32_884 / 64x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L348)

<a id="rule-2a465fc0c0dbe"></a> `SM70_Device_GemmPlanarComplex_f16t_f16t_f16n_tensor_op_f32_884 / 64x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L348)

<a id="rule-78ae5cc6fb9f3"></a> `SM70_Device_GemmPlanarComplex_f16n_f16n_f32n_tensor_op_f32_884 / 128x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L175)

<a id="rule-f76b2861b699b"></a> `SM70_Device_GemmPlanarComplex_f16n_f16n_f32n_tensor_op_f32_884 / 128x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L175)

<a id="rule-bd38facfc099e"></a> `SM70_Device_GemmPlanarComplex_f16n_f16t_f32n_tensor_op_f32_884 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L131)

<a id="rule-b07b09e3529fc"></a> `SM70_Device_GemmPlanarComplex_f16n_f16t_f32n_tensor_op_f32_884 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L131)

<a id="rule-a05ecd29aaf38"></a> `SM70_Device_GemmPlanarComplex_f16t_f16n_f32n_tensor_op_f32_884 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L87)

<a id="rule-f26a18d4f0762"></a> `SM70_Device_GemmPlanarComplex_f16t_f16n_f32n_tensor_op_f32_884 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm70.cu#L87)

[返回SM70 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2d0674909)
