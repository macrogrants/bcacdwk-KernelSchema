# SM70 · 输入与测试条件（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-38b812ebd7cb6"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L332)

<a id="rule-96735eaff6387"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L366)

<a id="rule-b34155204b124"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L400)

<a id="rule-201572fce6004"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-bf3e1f8de1618"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L115)

<a id="rule-f1a6f6e49a11d"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L146)

<a id="rule-64efc9790f1d8"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L177)

<a id="rule-82ddac687bd38"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L208)

<a id="rule-eaaf7d0d0ba4d"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L239)

<a id="rule-fa645fc0d9757"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L270)

<a id="rule-bb40f32832748"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L301)

<a id="rule-cd2cfd32fb7b1"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L332)

<a id="rule-25bd5f8f8b7e0"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L366)

<a id="rule-9cd8eb8cc6b06"></a> `SM70_Device_Gemm_f16t_f16n_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f16t_wmma_tensor_op_f32_sm70.cu#L400)

<a id="rule-94f06956787f0"></a> `SM70_Device_Gemm_f16t_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-d2de043654dd6"></a> `SM70_Device_Gemm_f16t_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L120)

<a id="rule-7ce3de8cbfad9"></a> `SM70_Device_Gemm_f16t_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L154)

<a id="rule-fa6d6f069e996"></a> `SM70_Device_Gemm_f16t_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-0c11ab737f44e"></a> `SM70_Device_Gemm_f16t_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L120)

<a id="rule-fd4a5e437d7ae"></a> `SM70_Device_Gemm_f16t_f16n_f32n_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32n_wmma_tensor_op_f32_sm70.cu#L154)

<a id="rule-d9670d2f14d2e"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L87)

<a id="rule-1d97c92a3c4e2"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L119)

<a id="rule-04e5e199bbf6d"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L151)

<a id="rule-f1a2d494b63e0"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 128x128x32_64x32x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L187)

<a id="rule-c7e55781c32cf"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 128x128x32_64x32x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L222)

<a id="rule-d71e0b94a78a0"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L87)

<a id="rule-921a1a6b1b176"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L119)

<a id="rule-2bb96523e60bd"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L151)

<a id="rule-12bc3efa51c56"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 128x128x32_64x32x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L187)

<a id="rule-1ca9cbee7ed92"></a> `SM70_Device_Gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32 / 128x128x32_64x32x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_singlestage_wmma_tensor_op_f32_sm70.cu#L222)

<a id="rule-f6a67aed9dbc0"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L83)

<a id="rule-a785d8bf8b7be"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L114)

<a id="rule-3cb86316593da"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L145)

<a id="rule-d8477a367ee58"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L176)

<a id="rule-fba6428f87bc5"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L207)

<a id="rule-22b72a4b5c0f5"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 64x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L238)

<a id="rule-4c7df1be78edc"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L269)

<a id="rule-c566e08849ad7"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L83)

<a id="rule-2309fd846a258"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L114)

<a id="rule-cd3469f9c2914"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L145)

<a id="rule-a539a9e1cc29e"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L176)

<a id="rule-906e2a5891833"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L207)

<a id="rule-5925d95428cae"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 64x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L238)

<a id="rule-05e194a4ad30f"></a> `SM70_Device_Gemm_f16t_f16n_f32t_volta_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_volta_tensor_op_f32_sm70.cu#L269)

<a id="rule-defb2c1ac677c"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-dfc2c696944e0"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L116)

<a id="rule-22ce5280191c7"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L147)

<a id="rule-f277f62fb0c72"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L178)

<a id="rule-325ccad7f4234"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L209)

<a id="rule-4d84fc1d2c628"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L240)

<a id="rule-30700ea74ccf6"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L271)

<a id="rule-b7afab4fd2178"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L306)

<a id="rule-73c6491f1bf17"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L340)

<a id="rule-430b114320b15"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L85)

<a id="rule-643c86446fd07"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L116)

<a id="rule-8eb65a5dd6ecd"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L147)

<a id="rule-d7b4f647327d0"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L178)

<a id="rule-48196197fdb7a"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L209)

<a id="rule-b33fc29d1b966"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 64x128x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L240)

<a id="rule-5e3db14ae7046"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L271)

<a id="rule-305e2f43eacc5"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L306)

<a id="rule-28b502abe7cc5"></a> `SM70_Device_Gemm_f16t_f16n_f32t_wmma_tensor_op_f32 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_wmma_tensor_op_f32_sm70.cu#L340)

<a id="rule-7c2000a73fecc"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f16_sm70.cu#L85)

<a id="rule-b55999c4b8bb9"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f16_sm70.cu#L120)

<a id="rule-22def0ed96392"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f16_sm70.cu#L154)

<a id="rule-e827a0fa9b0f0"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f16_sm70.cu#L85)

<a id="rule-b682013b770e2"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f16_sm70.cu#L120)

<a id="rule-9647f32057ff1"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f16_sm70.cu#L154)

<a id="rule-5c3b2e3cdab58"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-973f439e576e3"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f32_sm70.cu#L119)

<a id="rule-37896a726db92"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f32_sm70.cu#L153)

<a id="rule-22a78c4228477"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-0854b92fb2b03"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f32_sm70.cu#L119)

<a id="rule-6f5d63c55df5b"></a> `SM70_Device_Gemm_f16t_f16t_f16n_wmma_tensor_op_f32 / 64x64x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16n_wmma_tensor_op_f32_sm70.cu#L153)

<a id="rule-0615018e12e67"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L84)

<a id="rule-08f520fc4e085"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L115)

<a id="rule-df70f194feab4"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L147)

<a id="rule-f06a79ce3c607"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L178)

<a id="rule-e81d05aee7ab0"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L209)

<a id="rule-dc9005bccd221"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L240)

<a id="rule-ab9d4e29871f0"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L271)

<a id="rule-006587f277cc9"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L302)

<a id="rule-4b4c70caed5fa"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L334)

<a id="rule-f869f925bf4f6"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L368)

<a id="rule-caddaf04e4485"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L402)

<a id="rule-e6b9575a718c1"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L84)

<a id="rule-10ce77789e0d1"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L115)

<a id="rule-e0907c55c5a86"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L147)

<a id="rule-f236ce08cbc30"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L178)

<a id="rule-19091ee39ddc1"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x256x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L209)

<a id="rule-4fe19a865a8af"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 256x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L240)

<a id="rule-6a88f0eeedc09"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x64x32_64x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L271)

<a id="rule-be72a522a174e"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 64x128x32_32x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L302)

<a id="rule-7480e83c3bbae"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 64x64x32_32x32x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L334)

<a id="rule-a4087b9284bf8"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_32x8x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L368)

<a id="rule-59109e0523258"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f16 / 128x128x32_64x64x32_8x32x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f16_sm70.cu#L402)

<a id="rule-48b1ea00110d2"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L84)

<a id="rule-35b729fada59b"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 64x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L115)

<a id="rule-4c2a6dc2c5b09"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 128x64x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L146)

<a id="rule-8d348d9f99f1c"></a> `SM70_Device_Gemm_f16t_f16t_f16t_wmma_tensor_op_f32 / 128x128x32_64x64x32_16x16x16`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f16t_wmma_tensor_op_f32_sm70.cu#L177)

[返回SM70 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2d0674909)
