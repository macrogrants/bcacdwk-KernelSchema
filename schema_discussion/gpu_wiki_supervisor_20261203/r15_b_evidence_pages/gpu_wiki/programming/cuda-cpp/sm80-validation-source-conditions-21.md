# SM80 · 输入与测试条件（21）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-86ad503ebb958"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L300)

<a id="rule-46b24a24fa220"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L331)

<a id="rule-23ea0666b26ef"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L362)

<a id="rule-aa6dfba2ac36a"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L393)

<a id="rule-5772b9fa4b601"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L424)

<a id="rule-54f4c14de1a81"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 32x128x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L455)

<a id="rule-22d804cc46cad"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x32x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L486)

<a id="rule-70f586ef77ccb"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x32x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L517)

<a id="rule-5700ca6c0ed3b"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L548)

<a id="rule-d24d40f919f48"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x16x32_32x16x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L579)

<a id="rule-0aa85824c9876"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x16x64_32x16x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L610)

<a id="rule-066d54f2f2f86"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x16x32_64x16x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L641)

<a id="rule-5eb5ca9febe67"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L83)

<a id="rule-a4a153b1d59b8"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L114)

<a id="rule-6dc58451f5761"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L145)

<a id="rule-8aef69e4ba267"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-ad4110753f0a9"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L207)

<a id="rule-2fe491ecda932"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L238)

<a id="rule-32924ff8aa3f0"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L269)

<a id="rule-1d46ecf75c32b"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L300)

<a id="rule-089d0a6d22f6f"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L331)

<a id="rule-8126473ab2b0c"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L362)

<a id="rule-6c60df5d6d357"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L393)

<a id="rule-0b17c138be821"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L424)

<a id="rule-ae9962ea64caf"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L83)

<a id="rule-c1d4b7134db1b"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L114)

<a id="rule-f6c86f1c36994"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L145)

<a id="rule-6322a885dd313"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-7558a63fe7ae8"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L207)

<a id="rule-f52a2f08f9a13"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L238)

<a id="rule-610054bc67fdd"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L269)

<a id="rule-0909d216bda15"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L300)

<a id="rule-71941640c19a6"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L331)

<a id="rule-3e6e7f6412300"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L362)

<a id="rule-acffc75ee3243"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L393)

<a id="rule-e03f907beb3cc"></a> `SM80_Device_Sparse_Gemm_f32t_f32t_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L424)

<a id="rule-4993da5650a39"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L69)

<a id="rule-88cd0e7937045"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L88)

<a id="rule-0a22af181fe3d"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L108)

<a id="rule-e2b2fc1d7ab2d"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x64x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L127)

<a id="rule-b86cec3044318"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L146)

<a id="rule-e51a910b59831"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x128x256_32x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L165)

<a id="rule-5154a44fdffa5"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x256_64x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L184)

<a id="rule-545a1d1e96b43"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L203)

<a id="rule-1ace280e1e02c"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L223)

<a id="rule-4bfb2e61ebacd"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L242)

<a id="rule-751b2f598e279"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L261)

<a id="rule-c66f297273060"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 32x128x512_32x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L280)

<a id="rule-82e5b31e30b79"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 32x128x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L299)

<a id="rule-a639d1dd2ab95"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 32x256x256_32x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L318)

<a id="rule-d63ee6e80278f"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 16x128x512_16x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L337)

<a id="rule-b1b1be9d2fe7a"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x32x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L356)

<a id="rule-e71a58d5fac1b"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x32x512_32x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L375)

<a id="rule-60e2c9ae6692a"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x32x256_64x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L394)

<a id="rule-925999f9e2672"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x16x256_32x16x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L413)

<a id="rule-7d22e8b930f70"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x16x512_32x16x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L432)

<a id="rule-abf72cb3695ca"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x16x256_16x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L451)

<a id="rule-c2c66a933ffb4"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L69)

<a id="rule-d35778721c12b"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L88)

<a id="rule-2897aceb4a1ce"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L108)

<a id="rule-582597890f190"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x64x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L127)

<a id="rule-8b584ac379221"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x256x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L146)

<a id="rule-50daaae4c4206"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x128x256_32x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L165)

<a id="rule-d47be7c07f2fb"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x256_64x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L184)

<a id="rule-f1f461315cf25"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L203)

<a id="rule-ec96e543ff7ee"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x128x512_64x64x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L223)

<a id="rule-d40bebe189208"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x64x512_64x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L242)

<a id="rule-8c2b50d9bcd5c"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 64x64x512_32x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L261)

<a id="rule-8562b6ea98526"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 32x128x512_32x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L280)

<a id="rule-24665d5af6947"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 32x128x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L299)

<a id="rule-3958acb40156a"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 32x256x256_32x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L318)

<a id="rule-1824cbcd6dabd"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 16x128x512_16x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L337)

<a id="rule-4cb0baca5c48e"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x32x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L356)

<a id="rule-4e3f96498fe1b"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x32x512_32x32x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L375)

<a id="rule-3d0fcf523b131"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x32x256_64x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L394)

<a id="rule-1f05273aced11"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x16x256_32x16x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L413)

<a id="rule-6613c57d483c1"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 128x16x512_32x16x512`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L432)

<a id="rule-ff9f76865df63"></a> `SM80_Device_Sparse_Gemm_s4t_s4n_s32t_tensor_op_s32 / 256x16x256_16x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32t_tensor_op_s32_sparse_sm80.cu#L451)

<a id="rule-f11b0ce5c98f5"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L69)

<a id="rule-4c0fa79a1791b"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L88)

<a id="rule-d58c276b18e92"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L108)

<a id="rule-365504d1b6b38"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L127)

<a id="rule-5802422764260"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L146)

<a id="rule-2bd3b2a6baedb"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L165)

<a id="rule-490657040cec8"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L184)

<a id="rule-f71e8b82a0c80"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L203)

<a id="rule-8e0157210e7fc"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L223)

<a id="rule-075b9e7551d44"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x64x256_64x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L242)

<a id="rule-6c827981c246b"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L261)

<a id="rule-47613e7823167"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 32x128x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L280)

<a id="rule-875351ef4e576"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 32x128x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L299)

<a id="rule-f1f3c69e2a2f2"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 32x256x128_32x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L318)

<a id="rule-c025f22e37d15"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 16x128x256_16x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L337)

<a id="rule-1cc1cd7cabb9d"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x32x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L356)

<a id="rule-3208199dd6657"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x32x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L375)

<a id="rule-4ee66c4ab867a"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x32x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L394)

<a id="rule-97123483c21e8"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x16x128_32x16x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L413)

<a id="rule-0b81041c12833"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x16x256_32x16x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L432)

<a id="rule-0380ead64e0c6"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x16x128_64x16x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L451)

<a id="rule-41fb10d1b640d"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L69)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
