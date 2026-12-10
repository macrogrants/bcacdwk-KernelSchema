# SM75 · 输入与测试条件（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-ce8f32bdbd035"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L176)

<a id="rule-916d082054b07"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L207)

<a id="rule-3250d4f8d4437"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L238)

<a id="rule-7015b32a0222f"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L83)

<a id="rule-292ab16885178"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L114)

<a id="rule-1fb3cbf6e2e06"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L145)

<a id="rule-953a4ddbad67c"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L176)

<a id="rule-25ff03dfcd283"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L207)

<a id="rule-2708683ab2111"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f16 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f16_sm75.cu#L238)

<a id="rule-adabab0066437"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x32x32_16x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L83)

<a id="rule-50b1949d1bc9a"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_16x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L114)

<a id="rule-949c0c78348d3"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x32_16x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L145)

<a id="rule-d6a9f98a80bef"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L176)

<a id="rule-45cd88d90ae47"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L207)

<a id="rule-5148c59fb6eb4"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x256x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L238)

<a id="rule-6f0e8f0e49f03"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L269)

<a id="rule-694bd14900bd0"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x32_64x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L300)

<a id="rule-bbbf6c82fba0d"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x32_16x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L331)

<a id="rule-d42ef99a46d83"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L362)

<a id="rule-c1a5ac32b03ae"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 256x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L393)

<a id="rule-fdfb8a97c855f"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x32x32_16x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L83)

<a id="rule-c0678a59efc93"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_16x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L114)

<a id="rule-76b726ad69562"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x32_16x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L145)

<a id="rule-b43be9a37f9d6"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x64x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L176)

<a id="rule-d910e399e0554"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x128x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L207)

<a id="rule-a79f1ec4b61d3"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 32x256x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L238)

<a id="rule-f0f0f85a59dfc"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L269)

<a id="rule-b2676166bbb87"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x32_64x16x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L300)

<a id="rule-fedf3809ea4d0"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 64x32x32_16x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L331)

<a id="rule-371daf4ab0977"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 128x32x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L362)

<a id="rule-484a3c3f5469e"></a> `SM75_Device_Gemm_f16t_f16n_f16t_tensor_op_f32 / 256x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_tensor_op_f32_sm75.cu#L393)

<a id="rule-11e8d2ed3da39"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L83)

<a id="rule-c7a0e9b1ece37"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L114)

<a id="rule-46c7331cb4dc9"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L145)

<a id="rule-ec51aa2e281c0"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L176)

<a id="rule-af4e9fe2c7ac3"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L207)

<a id="rule-d25db6ddc8149"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L238)

<a id="rule-62560397dfba9"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L83)

<a id="rule-e458dae859dcb"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L114)

<a id="rule-15b86910f6f33"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L145)

<a id="rule-ba424f71229b1"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L176)

<a id="rule-cef66f1b5caae"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L207)

<a id="rule-f17e1986a6cbc"></a> `SM75_Device_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sm75.cu#L238)

<a id="rule-0af2da320451f"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L83)

<a id="rule-c10abf3129ae7"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L114)

<a id="rule-1a5e6dbcf3bf7"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L145)

<a id="rule-419b59d9e0a06"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L176)

<a id="rule-3223ee49e60be"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L207)

<a id="rule-a469b88d36382"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L238)

<a id="rule-d116d34603f80"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L83)

<a id="rule-8917c96389920"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L114)

<a id="rule-43e1d59735f3c"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L145)

<a id="rule-de20e2045ae3b"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L176)

<a id="rule-6adb314e2622a"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L207)

<a id="rule-2d02e14ed4c70"></a> `SM75_Device_Gemm_f16t_f16t_f32n_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32n_tensor_op_f32_sm75.cu#L238)

<a id="rule-8b054d1fa3d4a"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L83)

<a id="rule-49b69fb925263"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L114)

<a id="rule-5d7aa056a1b15"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L145)

<a id="rule-164f5d1254c64"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L176)

<a id="rule-c8d2cab337648"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L207)

<a id="rule-db0fbdc139ff3"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L238)

<a id="rule-a08beab4e5462"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L83)

<a id="rule-db6630275e1f5"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L114)

<a id="rule-6d46a959e2e98"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L145)

<a id="rule-962cc92e9c4a1"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L176)

<a id="rule-beec6667de778"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L207)

<a id="rule-538861375a1b7"></a> `SM75_Device_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm75.cu#L238)

<a id="rule-c9085960457a2"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L83)

<a id="rule-329a49098b6b6"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L115)

<a id="rule-48ec75ca7ca6d"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L147)

<a id="rule-73121f8d10be2"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L179)

<a id="rule-2a33964df121c"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L211)

<a id="rule-bf7432cd8787d"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L243)

<a id="rule-e95712cf18b2c"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L83)

<a id="rule-5191131e00337"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L115)

<a id="rule-d1cd9abb6193a"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L147)

<a id="rule-fa22f07728fcd"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L179)

<a id="rule-f30753613c66a"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L211)

<a id="rule-4d27fc6050313"></a> `SM75_Device_Gemm_s4t_s4n_s32n_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm75.cu#L243)

<a id="rule-8b15efc140fe4"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 128x256x128_64x64x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L84)

<a id="rule-de5c57c7f81f1"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 256x128x128_64x64x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L116)

<a id="rule-0bb1a27b45dfd"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 128x128x128_64x64x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L148)

<a id="rule-d77530e8a151d"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 64x128x128_32x64x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L180)

<a id="rule-21e9b36782fb5"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 128x64x128_64x32x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L212)

<a id="rule-f70f327e6883c"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 64x64x128_32x32x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L244)

<a id="rule-0fef42f6d5394"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 128x256x128_64x64x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L84)

<a id="rule-ac8314bc4c1dc"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 256x128x128_64x64x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L116)

<a id="rule-34345abced023"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 128x128x128_64x64x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L148)

<a id="rule-09274465ffb5b"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 64x128x128_32x64x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L180)

<a id="rule-ee38f42e778bf"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 128x64x128_64x32x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L212)

<a id="rule-444963cb75e20"></a> `SM75_Device_Gemm_s4t_s4n_s32n_wmma_tensor_op_s32 / 64x64x128_32x32x128_8x8x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_wmma_tensor_op_s32_sm75.cu#L244)

<a id="rule-71d5901af1e81"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L83)

<a id="rule-42be5bb24b5d9"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L115)

<a id="rule-ba76e7196095e"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L147)

<a id="rule-95e6a013a98d1"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L179)

<a id="rule-72055b21625b1"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L211)

<a id="rule-a22295593de4a"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L243)

<a id="rule-b2e00df5f5f30"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L83)

<a id="rule-f5c3d5ad44826"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L115)

<a id="rule-4400bd01327bd"></a> `SM75_Device_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sm75.cu#L147)

[返回SM75 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-14216d3a2)
