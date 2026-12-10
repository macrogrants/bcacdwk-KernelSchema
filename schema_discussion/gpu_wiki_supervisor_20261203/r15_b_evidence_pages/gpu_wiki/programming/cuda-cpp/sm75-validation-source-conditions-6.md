# SM75 · 输入与测试条件（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8c860f9881810"></a> `SM75_Device_GemmUniversal_f16n_f16t_f32n_tensor_op_f32 / 64x64x32_32x32x32_updated_batch_count`。测试要求 `test::gemm::device::TestGemmUniversal<Gemm>( {128, 128, 2}, cutlass::gemm::GemmUniversalMode::kGemm, 15)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75.cu#L106)

<a id="rule-9fdf5312d437f"></a> `SM75_Device_GemmUniversal_f16n_f16t_f32t_tensor_op_f32 / 64x64x32_32x32x32_updated_batch_count`。测试要求 `test::gemm::device::TestGemmUniversal<Gemm>( {128, 128, 2}, cutlass::gemm::GemmUniversalMode::kGemm, 15)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16n_f16t_f32t_tensor_op_f32_sm75.cu#L105)

<a id="rule-ec2a5a0011490"></a> `SM75_Device_GemmUniversal_f16n_f16t_f32t_tensor_op_f32 / 64x64x32_32x32x32_updated_batch_count`。测试要求 `test::gemm::device::TestGemmUniversal<Gemm>( {128, 128, 2}, cutlass::gemm::GemmUniversalMode::kGemm, 15)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16n_f16t_f32t_tensor_op_f32_sm75.cu#L105)

<a id="rule-a03ef2e9a28b6"></a> `SM75_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 64x128x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm75.cu#L85)

<a id="rule-797764787fafa"></a> `SM75_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 128x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm75.cu#L121)

<a id="rule-60f80b7fbfdb0"></a> `SM75_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm75.cu#L157)

<a id="rule-b07e6137bdafc"></a> `SM75_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 128x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm75.cu#L193)

<a id="rule-d37c6d857d92b"></a> `SM75_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 64x128x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm75.cu#L85)

<a id="rule-f82780d028cde"></a> `SM75_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 128x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm75.cu#L121)

<a id="rule-363cd5edb1b79"></a> `SM75_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm75.cu#L157)

<a id="rule-df59480077129"></a> `SM75_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 128x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm75.cu#L193)

<a id="rule-d62e05a3c1013"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 32x64x64_16x32x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L83)

<a id="rule-152e3fab9d036"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 64x64x64_32x32x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L117)

<a id="rule-575a80ab9c533"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x64x64_64x32x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L151)

<a id="rule-916f0d9f15df6"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 64x128x64_32x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L185)

<a id="rule-fd446988e4ea4"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x128x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L219)

<a id="rule-c784ee0e1e336"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 256x128x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L253)

<a id="rule-5deb748fd717e"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x256x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L287)

<a id="rule-6a90854bb4519"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 32x64x64_16x32x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L83)

<a id="rule-962204a09a001"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 64x64x64_32x32x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L117)

<a id="rule-3244faa77496c"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x64x64_64x32x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L151)

<a id="rule-23076192df1f8"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 64x128x64_32x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L185)

<a id="rule-5bd2026a97d15"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x128x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L219)

<a id="rule-4efe411956792"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 256x128x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L253)

<a id="rule-baada65643f8e"></a> `SM75_Device_Gemm_s8n_s8t_s8n_tensor_op_s32 / 128x256x64_64x64x64`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8n_s8t_s8n_tensor_op_s32_sm75.cu#L287)

<a id="rule-0de5b1a482dcc"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_sm75.cu#L157)

<a id="rule-7616ab9d28742"></a> 测试要求 `passed` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_fprop_with_broadcast_sm75.cu#L157)

<a id="rule-663b42899b079"></a> `SM75_Device_GemmPlanarComplex_f16c_f16h_f32n_tensor_op_f32_1688 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L218)

<a id="rule-99a00674e8c3e"></a> `SM75_Device_GemmPlanarComplex_f16c_f16h_f32n_tensor_op_f32_1688 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L218)

<a id="rule-2ad450eaa3f10"></a> `SM75_Device_GemmPlanarComplex_f16h_f16c_f32n_tensor_op_f32_1688 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L132)

<a id="rule-e221fb979889e"></a> `SM75_Device_GemmPlanarComplex_f16h_f16c_f32n_tensor_op_f32_1688 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L132)

<a id="rule-add8b90696c62"></a> `SM75_Device_GemmPlanarComplex_f16n_f16t_f32n_tensor_op_f32_1688 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L175)

<a id="rule-eb44218ae6655"></a> `SM75_Device_GemmPlanarComplex_f16n_f16t_f32n_tensor_op_f32_1688 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L175)

<a id="rule-d8c1be6189026"></a> `SM75_Device_GemmPlanarComplex_f16t_f16n_f32n_tensor_op_f32_1688 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L89)

<a id="rule-231ed3a953918"></a> `SM75_Device_GemmPlanarComplex_f16t_f16n_f32n_tensor_op_f32_1688 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmPlanarComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L89)

[返回SM75 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-14216d3a2)
