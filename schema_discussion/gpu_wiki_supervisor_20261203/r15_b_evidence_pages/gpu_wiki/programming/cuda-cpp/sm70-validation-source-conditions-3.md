# SM70 · 输入与测试条件（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-af18075b5c3e0"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L271)

<a id="rule-d554f8da11998"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L306)

<a id="rule-873f3c8d05e7d"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L340)

<a id="rule-52dca963aee15"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-e324f870716c3"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L116)

<a id="rule-f69c05977d3c0"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L147)

<a id="rule-3f1607e7ea435"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L178)

<a id="rule-65477e76cdf9b"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L209)

<a id="rule-40d12a3ba5b7c"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L240)

<a id="rule-52d49fcdade92"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L271)

<a id="rule-e88052058bac2"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L306)

<a id="rule-70aa80710d83d"></a> `SM70_Device_Gemm_f16n_f16t_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_wmma_tensor_op_f32_sm70.cu#L340)

<a id="rule-1c5d8e8256c0a"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L86)

<a id="rule-49a0688beaf07"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L118)

<a id="rule-43c141c9e7a68"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L150)

<a id="rule-4bd5265e064a3"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L183)

<a id="rule-0e548a140c99b"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 64x64x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L215)

<a id="rule-8467763b0c0ac"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x128x64_64x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L247)

<a id="rule-f56ff350964af"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x128x32_64x32x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L283)

<a id="rule-4d6b69d04af49"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x128x32_64x32x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L318)

<a id="rule-c9ad2d09b2c73"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L86)

<a id="rule-07f3224e58710"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L118)

<a id="rule-2f8ab972e3ead"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L150)

<a id="rule-fea0496b071f5"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L183)

<a id="rule-bcf6925460d99"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 64x64x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L215)

<a id="rule-df4a082599e93"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x128x64_64x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L247)

<a id="rule-1e82db71a6960"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x128x32_64x32x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L283)

<a id="rule-8adf00b6056d1"></a> `SM70_Device_Gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16 / 128x128x32_64x32x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_singlestage_wmma_tensor_op_f16_sm70.cu#L318)

<a id="rule-f2d6722a8679d"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L85)

<a id="rule-d23eda1cf0696"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L120)

<a id="rule-b99b8dc3f9f8c"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L154)

<a id="rule-9a5d3f41e9f84"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L85)

<a id="rule-71af05dda9e5d"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L120)

<a id="rule-6d5caaa083b3e"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f16_sm70.cu#L154)

<a id="rule-559f4e6f48d54"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f32 / 128x128x32_64x64x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-8749aa3d5eb05"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x16_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L119)

<a id="rule-a83216f5168f8"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x16_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L153)

<a id="rule-441587fb2d7cd"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f32 / 128x128x32_64x64x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-1a8b8f250faac"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x16_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L119)

<a id="rule-bb2780d2b0b18"></a> `SM70_Device_Gemm_f16t_f16n_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x16_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16n_wmma_tensor_op_f32_sm70.cu#L153)

<a id="rule-9fd546bbb5fd5"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L86)

<a id="rule-c3ea9ec81f0e3"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L118)

<a id="rule-ebe851878c64b"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L150)

<a id="rule-46e6db56192d8"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L183)

<a id="rule-2d424044272d3"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 64x64x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L215)

<a id="rule-f9722584447bf"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x128x64_64x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L247)

<a id="rule-4c28312e6f8c0"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x128x32_64x32x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L283)

<a id="rule-034fb225b7193"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x128x32_64x32x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L318)

<a id="rule-814053b533d64"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L86)

<a id="rule-ed6fc5027c407"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L118)

<a id="rule-e676419a4142d"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L150)

<a id="rule-182397527f34b"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L183)

<a id="rule-62ef2f4e4016f"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 64x64x64_32x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L215)

<a id="rule-f0f8533044140"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x128x64_64x32x64_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L247)

<a id="rule-cfc88e15d20d2"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x128x32_64x32x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L283)

<a id="rule-f0b49c4ff4324"></a> `SM70_Device_Gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16 / 128x128x32_64x32x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_singlestage_wmma_tensor_op_f16_sm70.cu#L318)

<a id="rule-592b00638fed0"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L83)

<a id="rule-3211f8af777f9"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L114)

<a id="rule-d2190ba67954c"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L145)

<a id="rule-4c2d33904b03e"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L176)

<a id="rule-c8503d8459036"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L207)

<a id="rule-65397167cdef6"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 64x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L238)

<a id="rule-c4b9782e91639"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L269)

<a id="rule-43da82f8dcb28"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L83)

<a id="rule-5023df1a02b9e"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L114)

<a id="rule-e3443fc9f1f54"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L145)

<a id="rule-0fc1607c52551"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L176)

<a id="rule-f41f05d313cf3"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L207)

<a id="rule-2fa09f22a96b8"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 64x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L238)

<a id="rule-f0be35eae515e"></a> `SM70_Device_Gemm_f16t_f16n_f16t_volta_tensor_op_f16 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_volta_tensor_op_f16_sm70.cu#L269)

<a id="rule-2c11e304fca69"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L84)

<a id="rule-96180836172c1"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L115)

<a id="rule-5574b1ca643a7"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L147)

<a id="rule-a616f2b61a5e8"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L178)

<a id="rule-6ae98f87c9769"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L209)

<a id="rule-6d6c57e1a4ce1"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L240)

<a id="rule-d1eb1c2b77a11"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L271)

<a id="rule-5f18a896492ba"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L302)

<a id="rule-1e6f7edc2c481"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L334)

<a id="rule-c2033efb27f6c"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L368)

<a id="rule-4e29b67179735"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L402)

<a id="rule-99857e19e08f6"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L84)

<a id="rule-936b4ab26b7eb"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L115)

<a id="rule-9dea393e71538"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L147)

<a id="rule-60f7c4134ccb0"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L178)

<a id="rule-1492255e85a53"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L209)

<a id="rule-43107a1c2c1b4"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L240)

<a id="rule-f8d02abbe56ca"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L271)

<a id="rule-17bdd0238dde1"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L302)

<a id="rule-792a3f34e4313"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L334)

<a id="rule-b96f5310d2034"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L368)

<a id="rule-b629baf3a2c02"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f16_sm70.cu#L402)

<a id="rule-8caa10e60a7af"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-933d4c86a86e3"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L115)

<a id="rule-3eb1e50c23014"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L146)

<a id="rule-24ddb97022ac8"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L177)

<a id="rule-a195a286f46bf"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L208)

<a id="rule-508d0c41c8323"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L239)

<a id="rule-539ca8ae76ebe"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L270)

<a id="rule-6e0752d61dd09"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L301)

[返回SM70 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2d0674909)
