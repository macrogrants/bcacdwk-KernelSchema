# SM80 · 输入与测试条件（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8a8546478aea2"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L140)

<a id="rule-21a6f8c7fef1b"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L159)

<a id="rule-5d215a9b9aff7"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L177)

<a id="rule-472a6c4520ef1"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L195)

<a id="rule-8f8e0627e50d4"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L213)

<a id="rule-4c6e19fe9b671"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L231)

<a id="rule-70432374efbde"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L249)

<a id="rule-480e34d9026d8"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L267)

<a id="rule-24a8aa0a968f9"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L285)

<a id="rule-fcb808746d2ad"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L303)

<a id="rule-aeca238a4d483"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L321)

<a id="rule-a62d0a76b1ceb"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f16 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sm80.cu#L339)

<a id="rule-1f236b42e4117"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L73)

<a id="rule-a8de7e1fe0eb4"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 32x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L92)

<a id="rule-67fd61c9d3294"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 32x256x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L111)

<a id="rule-5c7f4123a3b55"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 128x32x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L130)

<a id="rule-f8f8d08fdc138"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 256x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L149)

<a id="rule-4de45bdf0976b"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 32x128x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L168)

<a id="rule-eeed4712a6e1f"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 32x256x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L187)

<a id="rule-98c47c4080ed0"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 128x32x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L206)

<a id="rule-4cb71461cac97"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 256x32x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L225)

<a id="rule-fbd10bf03a123"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 16x128x64_16x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L243)

<a id="rule-cbbb13e8d072f"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 16x256x64_16x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L262)

<a id="rule-63b7afbf46d63"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 128x16x64_32x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L281)

<a id="rule-a3d94ac7dc9d4"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 256x16x64_64x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L300)

<a id="rule-f462b98b248fb"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L73)

<a id="rule-128b72324ba05"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 32x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L92)

<a id="rule-e3932b11cafea"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 32x256x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L111)

<a id="rule-388e4cd03eb10"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 128x32x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L130)

<a id="rule-052232e9acad5"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 256x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L149)

<a id="rule-b7c174e456d4a"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 32x128x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L168)

<a id="rule-6e0021ddbadea"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 32x256x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L187)

<a id="rule-f770ef76bfec4"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 128x32x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L206)

<a id="rule-63bb9a5a988cb"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 256x32x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L225)

<a id="rule-3fd16c9c17926"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 16x128x64_16x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L243)

<a id="rule-9a172466068e6"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 16x256x64_16x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L262)

<a id="rule-c96686b4559d0"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 128x16x64_32x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L281)

<a id="rule-d54392e4bea3e"></a> `SM80_Device_Gemm_f16n_f16t_f16t_tensor_op_f32 / 256x16x64_64x16x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f32_sm80.cu#L300)

<a id="rule-01380a01d4ba2"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L70)

<a id="rule-5adc78fb85c27"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L88)

<a id="rule-1be64074c46a5"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L106)

<a id="rule-4639d12b697d4"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L162)

<a id="rule-4270ff05d555c"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L180)

<a id="rule-0494de3269d4d"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L198)

<a id="rule-e5c1f3bb6916e"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L216)

<a id="rule-a4f69c1a9f059"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L234)

<a id="rule-af7d35d2841e5"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L252)

<a id="rule-7d0695c9e7079"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L270)

<a id="rule-cf6d058ceca87"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L288)

<a id="rule-c2dd319a29df6"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L306)

<a id="rule-03625be217f9c"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L324)

<a id="rule-4e6343690387a"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L342)

<a id="rule-6ba53d8cbb3ee"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L361)

<a id="rule-7b5cb28e56f9c"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L379)

<a id="rule-ba556b43d85f7"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L70)

<a id="rule-f9ca59b890cca"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L88)

<a id="rule-b856d58e828a7"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L106)

<a id="rule-3f44b77dadd08"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L162)

<a id="rule-9f94796efb1dd"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L180)

<a id="rule-05c37b8a062e4"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L198)

<a id="rule-72f0a1bde9cc7"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L216)

<a id="rule-af65f8fc4ba57"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L234)

<a id="rule-aba163e846b74"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L252)

<a id="rule-366da87474d7f"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L270)

<a id="rule-e4abb31f1265c"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L288)

<a id="rule-25e8cb6666811"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L306)

<a id="rule-17889760cb7c0"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L324)

<a id="rule-41a5859afff79"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L342)

<a id="rule-95b7f480bcbd7"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L361)

<a id="rule-85d73f781a1bb"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L379)

<a id="rule-06d1385dfb39c"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16_sliced_k / 128x64x64_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_slicedk_sm80.cu#L84)

<a id="rule-eedd16eb4520f"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16_sliced_k / 128x64x64_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_slicedk_sm80.cu#L84)

<a id="rule-0ec2944c04feb"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L68)

<a id="rule-0f040d78fe3fa"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L86)

<a id="rule-120922114cf74"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L105)

<a id="rule-7193c31808ae0"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L123)

<a id="rule-adf2cf070799b"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L141)

<a id="rule-3ddf7c0ce819d"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L159)

<a id="rule-f615bd2a5066f"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L177)

<a id="rule-a2caf1607c504"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L195)

<a id="rule-6a4748827488f"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L213)

<a id="rule-8407aaceeb845"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L231)

<a id="rule-71779386fab87"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L249)

<a id="rule-bd2bb0cac57e8"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L267)

<a id="rule-dfdf3518fd65a"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L285)

<a id="rule-400a09d3a9450"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L303)

<a id="rule-1ad785a2bf81c"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L321)

<a id="rule-e90067c39460a"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L339)

<a id="rule-f29bb465c6ad1"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L68)

<a id="rule-a2dff56a39d09"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L86)

<a id="rule-5524acdcbae97"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L105)

<a id="rule-026cc931c6787"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L123)

<a id="rule-082256c5ef348"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L141)

<a id="rule-cb9c644f6981a"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L159)

<a id="rule-6ce24623235c1"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L177)

<a id="rule-eb286e2aad0a6"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L195)

<a id="rule-c3733efe573e9"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L213)

<a id="rule-41d370394eaa5"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L231)

<a id="rule-c10aaf5fb0e30"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L249)

<a id="rule-8d1f3ecc19800"></a> `SM80_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm80.cu#L267)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
