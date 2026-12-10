# SM80 · 输入与测试条件（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f5f0cfc65b7b7"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L84)

<a id="rule-3d5fd8d57b4cf"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L115)

<a id="rule-8447d0370e1ff"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L146)

<a id="rule-46c103008ae26"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L177)

<a id="rule-1aab7d16b756b"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L208)

<a id="rule-cc0ef6e60d61b"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L239)

<a id="rule-52354fc0c055f"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L270)

<a id="rule-0501989247ceb"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L301)

<a id="rule-8383b7e1cd2a0"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L334)

<a id="rule-8543ba6a36ddb"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L365)

<a id="rule-e17e145ace7cc"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L396)

<a id="rule-f7d6275f1d0ca"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 256x64x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L427)

<a id="rule-419efff79f439"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L458)

<a id="rule-18767647fbf73"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L489)

<a id="rule-5a400a9b919ee"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L520)

<a id="rule-aba98ed86ca8b"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L551)

<a id="rule-e1c69ae6e2c57"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L84)

<a id="rule-566fd8f1ba332"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L115)

<a id="rule-5113784b79c99"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L146)

<a id="rule-5b138fc5b8974"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L177)

<a id="rule-33b62a2f3b29b"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L208)

<a id="rule-7001950e7c1c5"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L239)

<a id="rule-ff956a6f6d2d8"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L270)

<a id="rule-f8457992c2f3f"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L301)

<a id="rule-5b91855cce3e5"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L334)

<a id="rule-d4d49bd6a9181"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L365)

<a id="rule-e3f6ad194e66a"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x256x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L396)

<a id="rule-ff8f49c7d7818"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 256x64x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L427)

<a id="rule-18e087598e58b"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L458)

<a id="rule-d87e00be573d6"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L489)

<a id="rule-5f50da879f579"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L520)

<a id="rule-bc8f48645ce13"></a> `SM80_Device_Gemm_tf32t_tf32t_f32t_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_tf32t_tf32t_f32t_tensor_op_f32_sm80.cu#L551)

<a id="rule-6da94773cc88e"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 32x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L78)

<a id="rule-093d16c7c6c95"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 64x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L107)

<a id="rule-879faebf391d6"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L136)

<a id="rule-45f0fa45bafa9"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 64x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L202)

<a id="rule-36d6dcc8754f9"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L231)

<a id="rule-83c64bcdeb633"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x128x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L261)

<a id="rule-5173965bf2a7f"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x256x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L290)

<a id="rule-b78350a7bb9e1"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 32x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L78)

<a id="rule-3f66e64a12bf5"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 64x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L107)

<a id="rule-8d90c5178e526"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L136)

<a id="rule-a7ce02c2e5fa6"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 64x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L202)

<a id="rule-ef5171781374c"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L231)

<a id="rule-430a7dd5d1d7d"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x128x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L261)

<a id="rule-c8d097cc85254"></a> `SM80_Device_Gemm_f32n_f32t_f32t_simt_f32 / 128x256x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L290)

<a id="rule-a5d443cf756ad"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 32x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L79)

<a id="rule-8bae2cced9722"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 64x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L108)

<a id="rule-d06b2c9e75da5"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L137)

<a id="rule-ad8a2aa40abbd"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 64x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L202)

<a id="rule-ad590200cbd05"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 128x64x8_64x32x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L231)

<a id="rule-136be8b0c5d05"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 128x128x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L260)

<a id="rule-07cdf32153ac9"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 128x256x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L289)

<a id="rule-4de492f506270"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 32x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L79)

<a id="rule-9db3c75a602da"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 64x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L108)

<a id="rule-1e5c170ad5e7a"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L137)

<a id="rule-54d99b0765306"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 64x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L202)

<a id="rule-9c9ef1d0591fd"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 128x64x8_64x32x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L231)

<a id="rule-10a32bdb67c7d"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 128x128x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L260)

<a id="rule-2b15346c75965"></a> `SM80_Device_Gemm_f32t_f32n_f32t_simt_f32 / 128x256x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L289)

<a id="rule-e86b2bcb5e141"></a> `SM80_Device_Gemm_f64an_f64at_f64at_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>(stride_factor_A, stride_factor_B, stride_factor_C)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L253)

<a id="rule-cd2fcca24278d"></a> `SM80_Device_Gemm_f64an_f64at_f64at_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>(stride_factor_A, stride_factor_B, stride_factor_C)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L253)

<a id="rule-35339e106d405"></a> `SM80_Device_Gemm_f64at_f64an_f64at_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>(stride_factor_A, stride_factor_B, stride_factor_C)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L254)

<a id="rule-4c413ca8415e8"></a> `SM80_Device_Gemm_f64at_f64an_f64at_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>(stride_factor_A, stride_factor_B, stride_factor_C)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L254)

<a id="rule-9828d8986daea"></a> `SM80_Device_Gemm_f32an_f32at_f32at_simt_f32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>(stride_factor_A, stride_factor_B, stride_factor_C )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L172)

<a id="rule-4cda94fd0a6ac"></a> `SM80_Device_Gemm_f32an_f32at_f32at_simt_f32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>(stride_factor_A, stride_factor_B, stride_factor_C )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L172)

<a id="rule-9ba5ac2624a99"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L70)

<a id="rule-28a50ab5333c9"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L90)

<a id="rule-630b426ef0e6a"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L111)

<a id="rule-39fec04150a78"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x64x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L131)

<a id="rule-aaa50f4d6ea5e"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L151)

<a id="rule-bb71579a16d70"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x128x1024_32x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L171)

<a id="rule-e23f8aa401be3"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x64x1024_64x32x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L191)

<a id="rule-876fc46459725"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x64x1024_32x32x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L211)

<a id="rule-d26419e92fa12"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L231)

<a id="rule-26f89349d8106"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L251)

<a id="rule-e6fa82762eec0"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L271)

<a id="rule-98969f551bf35"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L291)

<a id="rule-8f7a841135b3c"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L311)

<a id="rule-e51461446bb21"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L331)

<a id="rule-248b9d82dff4c"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L351)

<a id="rule-a5909cbda539e"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L371)

<a id="rule-5bf27b7a88e02"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L398)

<a id="rule-59ac472070927"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 256x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L418)

<a id="rule-fb3a372d1ac01"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L439)

<a id="rule-c7ab80cf9bb9e"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 256x64x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L459)

<a id="rule-23b6de8bc1390"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L479)

<a id="rule-dc8cf1af2dd99"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x128x1024_32x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L499)

<a id="rule-ad617c1f0f0c7"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x64x1024_64x32x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L519)

<a id="rule-c68b5c5d19641"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x64x1024_32x32x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L539)

<a id="rule-68b81bdbcf57f"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L559)

<a id="rule-f47308006e834"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 256x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L579)

<a id="rule-4a22de6242530"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L599)

<a id="rule-c644dfdb9c618"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L619)

<a id="rule-f1993ebe6fc7d"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L639)

<a id="rule-cd8d86a79fdad"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L659)

<a id="rule-68cb2932b9f56"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L679)

<a id="rule-ed7d2f1bcc692"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L699)

<a id="rule-bd5c1c7ad8995"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L70)

<a id="rule-6e749fbe2b7f4"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L90)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
