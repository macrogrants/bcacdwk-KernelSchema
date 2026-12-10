# SM80 · 输入与测试条件（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e2cf4d2bffe19"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L111)

<a id="rule-8d6c6a6d37efc"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x64x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L131)

<a id="rule-be599939e34b9"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L151)

<a id="rule-a9a65cef27e0e"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x128x1024_32x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L171)

<a id="rule-9b27a3cc545c3"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x64x1024_64x32x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L191)

<a id="rule-9af77c9a78358"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x64x1024_32x32x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L211)

<a id="rule-4e3988a9034d2"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L231)

<a id="rule-21f78272017d5"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L251)

<a id="rule-db9ed6073b2d0"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L271)

<a id="rule-e5ba059644527"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L291)

<a id="rule-161e56df1f27d"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L311)

<a id="rule-d80567d5f19ce"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L331)

<a id="rule-32e5aae17f096"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L351)

<a id="rule-422d66ae0de7f"></a> `SM80_Device_Gemm_b1t_b1n_s32n_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L371)

<a id="rule-3d7f86ed5a6b4"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L398)

<a id="rule-08aac707bc257"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 256x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L418)

<a id="rule-58894e38b386c"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x128x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L439)

<a id="rule-ab7066c6f797d"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 256x64x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L459)

<a id="rule-be90ee63ff836"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x256x1024_64x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L479)

<a id="rule-320a31a142069"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x128x1024_32x64x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L499)

<a id="rule-c47d004d0abbc"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x64x1024_64x32x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L519)

<a id="rule-da104684b9757"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x64x1024_32x32x1024`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L539)

<a id="rule-cb292ce3a8906"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L559)

<a id="rule-84c95264ba685"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 256x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L579)

<a id="rule-7a4e81743ff99"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L599)

<a id="rule-711bc118f08c9"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 256x64x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L619)

<a id="rule-1d9a496de5a79"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x256x512_64x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L639)

<a id="rule-e1652bac7d355"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x128x512_32x64x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L659)

<a id="rule-df559f160edb2"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L679)

<a id="rule-b06d1c636b556"></a> `SM80_Device_Gemm_XOR_b1t_b1n_s32n_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm80.cu#L699)

<a id="rule-fa9c97fc0bdd1"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L68)

<a id="rule-044ee251a4d65"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L86)

<a id="rule-5081f6f60fc99"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L104)

<a id="rule-620a933c43ed8"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L122)

<a id="rule-4149494b80f46"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L140)

<a id="rule-a379adde3208d"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L158)

<a id="rule-92213bb50c8db"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L176)

<a id="rule-b55bd2c5349c4"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L194)

<a id="rule-f12f5d361d148"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L212)

<a id="rule-6a590233db118"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L230)

<a id="rule-38919f1c49d35"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L248)

<a id="rule-9f734411bc211"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L266)

<a id="rule-43b5734ebf14b"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L284)

<a id="rule-9fc6231bbbcb5"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L302)

<a id="rule-7283ae2e9cae6"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L320)

<a id="rule-f6731da264b6e"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L338)

<a id="rule-c65ff4faa2306"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L68)

<a id="rule-143c0f1425800"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L86)

<a id="rule-bbd80148696bd"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L104)

<a id="rule-22fb767472e6c"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L122)

<a id="rule-621116ef980f1"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L140)

<a id="rule-9f26b432f7ff2"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L158)

<a id="rule-7d148e1b27f4e"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L176)

<a id="rule-6dfd132b35e41"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L194)

<a id="rule-5c0756525058f"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L212)

<a id="rule-db81dc17638e2"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L230)

<a id="rule-5e00f63298b9a"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L248)

<a id="rule-0cd469c02924d"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L266)

<a id="rule-9dd39ebeb9cdf"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L284)

<a id="rule-eb99751126ba8"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L302)

<a id="rule-e7006b5d44085"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L320)

<a id="rule-1ec93c0b19f08"></a> `SM80_Device_Gemm_bf16t_bf16t_bf16t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmBasic<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_bf16t_bf16t_bf16t_tensor_op_f32_sm80.cu#L338)

<a id="rule-00d8262d21312"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L92)

<a id="rule-b229d267b118b"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L125)

<a id="rule-0965878c36d9b"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L158)

<a id="rule-42851cc565326"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L190)

<a id="rule-fb537463c5033"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L222)

<a id="rule-1c982c2d9de64"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L254)

<a id="rule-cab650decac1a"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L92)

<a id="rule-810a5627f9081"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L125)

<a id="rule-96660f5b10a82"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L158)

<a id="rule-e56b6484a3a09"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L190)

<a id="rule-1f5c58735a604"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L222)

<a id="rule-2c7ed62f1b174"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32n_cf32t_cf32t_tensor_op_tf32_f32_sm80.cu#L254)

<a id="rule-485fedb90c218"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L91)

<a id="rule-024cf2d3ef8aa"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L124)

<a id="rule-fcb6ff548774f"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L157)

<a id="rule-cf4670cfd682b"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L189)

<a id="rule-ba9bfefe82bca"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L221)

<a id="rule-0696ec4f83273"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L253)

<a id="rule-f2e2dc6019393"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L91)

<a id="rule-dcdc4323d5d10"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L124)

<a id="rule-004dc2a2f66ab"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L157)

<a id="rule-165ff6575f986"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L189)

<a id="rule-ac3d713049c7e"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L221)

<a id="rule-83428813903bc"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf32t_cf32n_cf32t_tensor_op_tf32_f32_sm80.cu#L253)

<a id="rule-40d69d2814706"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L87)

<a id="rule-9f747527ed9d0"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L121)

<a id="rule-8a8084568c676"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L156)

<a id="rule-686558a33e540"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 64x64x8_16x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L191)

<a id="rule-0cc0cc3aaf14a"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L87)

<a id="rule-e624ad07fd09f"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L121)

<a id="rule-507850a6658fe"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L156)

<a id="rule-eafa45c619aa0"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 64x64x8_16x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L191)

<a id="rule-aa94adf096f72"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L84)

<a id="rule-7c52231797cf3"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L116)

<a id="rule-c35877b4ee554"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L148)

<a id="rule-304f32bb4b387"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x8_16x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L180)

<a id="rule-0dc7f35d3ed01"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L213)

<a id="rule-3921df4907edf"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L245)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
