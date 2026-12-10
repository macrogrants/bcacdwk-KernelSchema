# SM80 · 输入与测试条件（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f91a91b045a8c"></a> `SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L157)

<a id="rule-8a6dc44743f2d"></a> `SM80_Device_GemmUniversal_cf64h_cf64c_cf64n_tensor_op_f64 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L192)

<a id="rule-afc1d1c990183"></a> `SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L87)

<a id="rule-5a69357e854a4"></a> `SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L122)

<a id="rule-138f9ee37cae8"></a> `SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L157)

<a id="rule-097cae1c07150"></a> `SM80_Device_GemmUniversal_cf64h_cf64c_cf64n_tensor_op_f64 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L192)

<a id="rule-7d41dbfc264eb"></a> `SM80_Device_GemmUniversal_f16t_s8n_f16t_mixed_input_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_s8n_f16t_mixed_input_tensor_op_f16_sm80.cu#L91)

<a id="rule-b32020d67523f"></a> `SM80_Device_GemmUniversal_f16t_s8n_f16t_mixed_input_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_s8n_f16t_mixed_input_tensor_op_f16_sm80.cu#L91)

<a id="rule-1ebd46c976a1b"></a> `SM80_Device_GemmUniversal_f16t_s8n_f16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_s8n_f16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-64e97fec1027b"></a> `SM80_Device_GemmUniversal_f16t_s8n_f16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_s8n_f16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-1f86ac9a460b0"></a> `SM80_Device_GemmUniversal_f16t_s8n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_s8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-fe3a49731731e"></a> `SM80_Device_GemmUniversal_f16t_s8n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_s8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-ed43294bd1ab0"></a> `SM80_Device_GemmUniversal_f16t_u8n_f16t_mixed_input_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_u8n_f16t_mixed_input_tensor_op_f16_sm80.cu#L91)

<a id="rule-9706bae21164f"></a> `SM80_Device_GemmUniversal_f16t_u8n_f16t_mixed_input_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_u8n_f16t_mixed_input_tensor_op_f16_sm80.cu#L91)

<a id="rule-fe5a52cdee4c9"></a> `SM80_Device_GemmUniversal_f16t_u8n_f16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_u8n_f16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-64e4c2dac4c21"></a> `SM80_Device_GemmUniversal_f16t_u8n_f16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_u8n_f16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-c915df9ee2dc1"></a> `SM80_Device_GemmUniversal_f16t_u8n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16t_u8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-4262f8c85bd7a"></a> `SM80_Device_GemmUniversal_f16t_u8n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16t_u8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-2abc145ff4b8d"></a> `SM80_Device_GemmUniversal_s4t_s8n_s32t_mixed_input_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s4t_s8n_s32t_mixed_input_tensor_op_s32_sm80.cu#L89)

<a id="rule-b8e58f9b2ce86"></a> `SM80_Device_GemmUniversal_s4t_s8n_s32t_mixed_input_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s4t_s8n_s32t_mixed_input_tensor_op_s32_sm80.cu#L89)

<a id="rule-836200dd1ca2e"></a> `SM80_Device_GemmUniversal_s4t_s8n_s8t_mixed_input_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s4t_s8n_s8t_mixed_input_tensor_op_s32_sm80.cu#L89)

<a id="rule-831174d7ba787"></a> `SM80_Device_GemmUniversal_s4t_s8n_s8t_mixed_input_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s4t_s8n_s8t_mixed_input_tensor_op_s32_sm80.cu#L89)

<a id="rule-6eec390074c23"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L89)

<a id="rule-4b7f1758e6d8b"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L125)

<a id="rule-4835849d1a6d3"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L161)

<a id="rule-630ef966bc3a8"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L197)

<a id="rule-33e85a7ae8f8c"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L233)

<a id="rule-646b1ae723383"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L269)

<a id="rule-73964470d1ea1"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L306)

<a id="rule-ea285ae90c582"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x16x32_64x16x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L342)

<a id="rule-38a03777a9220"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x16x64_64x16x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L378)

<a id="rule-17b24f602a401"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L89)

<a id="rule-a4fc764ba3fd1"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L125)

<a id="rule-748cd8035552f"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L161)

<a id="rule-e93f9bd753929"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L197)

<a id="rule-73ec3a213314d"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L233)

<a id="rule-6473e3c6dda33"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L269)

<a id="rule-b562f636bc91f"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L306)

<a id="rule-e7681f9fbc54d"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x16x32_64x16x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L342)

<a id="rule-da27b5b829d14"></a> `SM80_Device_GemmUniversal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x16x64_64x16x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L378)

<a id="rule-4300ab9c0ac3a"></a> `SM80_Device_GemmUniversal_s8t_bf16n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_bf16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-d00b3a1ff2f71"></a> `SM80_Device_GemmUniversal_s8t_bf16n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_bf16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-6e0bfbf065eb1"></a> `SM80_Device_GemmUniversal_s8t_f16n_f16t_mixed_input_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_f16n_f16t_mixed_input_tensor_op_f16_sm80.cu#L91)

<a id="rule-0f2508d2605ea"></a> `SM80_Device_GemmUniversal_s8t_f16n_f16t_mixed_input_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_f16n_f16t_mixed_input_tensor_op_f16_sm80.cu#L91)

<a id="rule-bb2e706d66f9e"></a> `SM80_Device_GemmUniversal_s8t_f16n_f16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_f16n_f16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-03f3daf9856aa"></a> `SM80_Device_GemmUniversal_s8t_f16n_f16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_f16n_f16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-2c08d9c3a7e85"></a> `SM80_Device_GemmUniversal_s8t_f16n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_f16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-353ee8314063c"></a> `SM80_Device_GemmUniversal_s8t_f16n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_f16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-7e0d567dba2c5"></a> `SM80_Device_GemmUniversal_s8t_s4n_s32t_mixed_input_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_s4n_s32t_mixed_input_tensor_op_s32_sm80.cu#L89)

<a id="rule-61854a4379dc3"></a> `SM80_Device_GemmUniversal_s8t_s4n_s32t_mixed_input_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_s4n_s32t_mixed_input_tensor_op_s32_sm80.cu#L89)

<a id="rule-3c63f316098e3"></a> `SM80_Device_GemmUniversal_s8t_s4n_s8t_mixed_input_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_s8t_s4n_s8t_mixed_input_tensor_op_s32_sm80.cu#L89)

<a id="rule-3e4807ce843d3"></a> `SM80_Device_GemmUniversal_s8t_s4n_s8t_mixed_input_tensor_op_s32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_s8t_s4n_s8t_mixed_input_tensor_op_s32_sm80.cu#L89)

<a id="rule-d396cbab88f28"></a> `SM80_Device_GemmUniversal_u8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-9bc418cb30af1"></a> `SM80_Device_GemmUniversal_u8t_bf16n_bf16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_bf16n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-20be6877d1b1d"></a> `SM80_Device_GemmUniversal_u8t_bf16n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_bf16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-0d890cb4fb616"></a> `SM80_Device_GemmUniversal_u8t_bf16n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_bf16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-c62b6c6979a03"></a> `SM80_Device_GemmUniversal_u8t_f16n_f16t_mixed_input_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_f16n_f16t_mixed_input_tensor_op_f16_sm80.cu#L91)

<a id="rule-8f62309b0d27c"></a> `SM80_Device_GemmUniversal_u8t_f16n_f16t_mixed_input_tensor_op_f16 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_f16n_f16t_mixed_input_tensor_op_f16_sm80.cu#L91)

<a id="rule-133da285bf45d"></a> `SM80_Device_GemmUniversal_u8t_f16n_f16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_f16n_f16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-5b67c554becbf"></a> `SM80_Device_GemmUniversal_u8t_f16n_f16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_f16n_f16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-eeed2eb52edbd"></a> `SM80_Device_GemmUniversal_u8t_f16n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_u8t_f16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-fb2c88899c91e"></a> `SM80_Device_GemmUniversal_u8t_f16n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_u8t_f16n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-b0e93e6485ea6"></a> `SM80_Device_Her2k_cf32n_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf32h_cf32n_tensor_op_f32_sm80.cu#L96)

<a id="rule-ce754fd54e12f"></a> `SM80_Device_Her2k_cf32h_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf32h_cf32n_tensor_op_f32_sm80.cu#L144)

<a id="rule-d73ebde206c39"></a> `SM80_Device_Her2k_cf32n_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf32h_cf32n_tensor_op_f32_sm80.cu#L96)

<a id="rule-570743e6de884"></a> `SM80_Device_Her2k_cf32h_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf32h_cf32n_tensor_op_f32_sm80.cu#L144)

<a id="rule-8c48e72e43ded"></a> `SM80_Device_Her2k_cf32n_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L96)

<a id="rule-c53bc5b6a32dd"></a> `SM80_Device_Her2k_cf32h_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L144)

<a id="rule-18e201b50d30c"></a> `SM80_Device_Her2k_cf32n_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L96)

<a id="rule-658c88ecf70ae"></a> `SM80_Device_Her2k_cf32h_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf32h_cf32n_tensor_op_fast_f32_sm80.cu#L144)

<a id="rule-540af89a4c99c"></a> `SM80_Device_Her2k_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_sm80.cu#L96)

<a id="rule-609afa4a9e3b7"></a> `SM80_Device_Her2k_cf64h_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_sm80.cu#L144)

<a id="rule-b1a79a182f5d0"></a> `SM80_Device_Her2k_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_sm80.cu#L96)

<a id="rule-74be5e71d41f5"></a> `SM80_Device_Her2k_cf64h_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64n_tensor_op_f64_sm80.cu#L144)

<a id="rule-b616744b07595"></a> `SM80_Device_Her2k_cf64n_cf64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L97)

<a id="rule-aee90e54d0d67"></a> `SM80_Device_Her2k_cf64c_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L146)

<a id="rule-09fdc4b339bea"></a> `SM80_Device_Her2k_cf64h_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L195)

<a id="rule-7af8e9d8254da"></a> `SM80_Device_Her2k_cf64n_cf64t_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L97)

<a id="rule-7d9fb2e00ae9e"></a> `SM80_Device_Her2k_cf64c_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L146)

<a id="rule-b3f8232a098c0"></a> `SM80_Device_Her2k_cf64h_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64n_cf64t_tensor_op_f64_sm80.cu#L195)

<a id="rule-829e8e281f1ca"></a> `SM80_Device_Syr2k_cf32n_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf32n_cf32n_tensor_op_f32_sm80.cu#L97)

<a id="rule-2d9fc7d644f91"></a> `SM80_Device_Syr2k_cf32n_cf32n_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf32n_cf32n_tensor_op_f32_sm80.cu#L145)

<a id="rule-6c71fa08f642a"></a> `SM80_Device_Syr2k_cf32n_cf32n_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf32n_cf32n_tensor_op_f32_sm80.cu#L97)

<a id="rule-c00e9ce81beab"></a> `SM80_Device_Syr2k_cf32n_cf32n_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf32n_cf32n_tensor_op_f32_sm80.cu#L145)

<a id="rule-8309f0246fc8f"></a> `SM80_Device_Syr2k_cf32n_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L97)

<a id="rule-789baefca115e"></a> `SM80_Device_Syr2k_cf32n_cf32n_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L145)

<a id="rule-4e4cac8ecadd5"></a> `SM80_Device_Syr2k_cf32n_cf32n_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L97)

<a id="rule-031027d811b94"></a> `SM80_Device_Syr2k_cf32n_cf32n_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L145)

<a id="rule-c1cb2acec8ca8"></a> `SM80_Device_Syr2k_cf32n_cf32t_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf32n_cf32t_tensor_op_f32_sm80.cu#L98)

<a id="rule-40c17e716066c"></a> `SM80_Device_Syr2k_cf32n_cf32t_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf32n_cf32t_tensor_op_f32_sm80.cu#L146)

<a id="rule-ace52c0d49a31"></a> `SM80_Device_Syr2k_cf32n_cf32t_l_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf32n_cf32t_tensor_op_f32_sm80.cu#L98)

<a id="rule-14e9a276362d5"></a> `SM80_Device_Syr2k_cf32n_cf32t_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf32n_cf32t_tensor_op_f32_sm80.cu#L146)

<a id="rule-00e2f6c3ba288"></a> `SM80_Device_Syr2k_cf32n_cf32t_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L98)

<a id="rule-50692e7f6f0f1"></a> `SM80_Device_Syr2k_cf32n_cf32t_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L146)

<a id="rule-e1afbed0ed295"></a> `SM80_Device_Syr2k_cf32n_cf32t_l_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L98)

<a id="rule-4b9d0148c8d54"></a> `SM80_Device_Syr2k_cf32n_cf32t_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L146)

<a id="rule-5cc5ba66525ec"></a> `SM80_Device_Syr2k_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_sm80.cu#L98)

<a id="rule-85339e0b5329f"></a> `SM80_Device_Syr2k_cf64n_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_sm80.cu#L146)

<a id="rule-2e8d1b6ab39cd"></a> `SM80_Device_Syr2k_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_sm80.cu#L98)

<a id="rule-26ab3a1ba0153"></a> `SM80_Device_Syr2k_cf64n_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64n_cf64n_tensor_op_f64_sm80.cu#L146)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
