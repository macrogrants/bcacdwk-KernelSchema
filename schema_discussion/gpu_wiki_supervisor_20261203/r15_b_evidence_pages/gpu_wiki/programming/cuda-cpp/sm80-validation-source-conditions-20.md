# SM80 · 输入与测试条件（20）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c539b38e6af1c"></a> `SM80_Device_Sparse_Gemm_f16t_f16n_f32t_tensor_op_f32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L266)

<a id="rule-b543770ed5004"></a> `SM80_Device_Sparse_Gemm_f16t_f16n_f32t_tensor_op_f32 / 32x128x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L284)

<a id="rule-78d0c428daee4"></a> `SM80_Device_Sparse_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x32x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L302)

<a id="rule-21dc82b1c1843"></a> `SM80_Device_Sparse_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x32x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L320)

<a id="rule-8863e01fb29de"></a> `SM80_Device_Sparse_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x32x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L338)

<a id="rule-44c55e78ac986"></a> `SM80_Device_Sparse_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x16x64_32x16x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L356)

<a id="rule-793e7c07240f0"></a> `SM80_Device_Sparse_Gemm_f16t_f16n_f32t_tensor_op_f32 / 128x16x128_32x16x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L374)

<a id="rule-e5480eec9b42c"></a> `SM80_Device_Sparse_Gemm_f16t_f16n_f32t_tensor_op_f32 / 256x16x64_64x16x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L392)

<a id="rule-3982f4a335862"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L68)

<a id="rule-58c3d9810f744"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L86)

<a id="rule-c51427beb5302"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L104)

<a id="rule-6776a229bff97"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L122)

<a id="rule-dc2b53558f4f5"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L140)

<a id="rule-96e7ea765f4e5"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L158)

<a id="rule-a127d6a300ba5"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-2ccd324da4372"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L194)

<a id="rule-050064a7a98c6"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L68)

<a id="rule-b46247a2e1855"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 256x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L86)

<a id="rule-b3f588640a0a7"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L104)

<a id="rule-00f7173e91c58"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L122)

<a id="rule-edbfb7e0f95ca"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L140)

<a id="rule-30624c75c337c"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x128x64_32x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L158)

<a id="rule-49bbf3a652248"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-aaf2dcab9b335"></a> `SM80_Device_Sparse_Gemm_f16t_f16t_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L194)

<a id="rule-826e875a67388"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L83)

<a id="rule-237200df2bd73"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L114)

<a id="rule-d9feaa158b2a9"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L145)

<a id="rule-8c9b775994090"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-52767c8fba174"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L207)

<a id="rule-0506b70f560ca"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L238)

<a id="rule-125cd365cf16d"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L269)

<a id="rule-4ca6f1aeb7023"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L300)

<a id="rule-8d79fbc273bd7"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L331)

<a id="rule-3cfa9dd4b62bd"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L362)

<a id="rule-17e313d2956db"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L393)

<a id="rule-3b3ca9de802e8"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L424)

<a id="rule-8a1a01c7a0437"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L83)

<a id="rule-9e0ea98453388"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L114)

<a id="rule-86b207089e224"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L145)

<a id="rule-99b749350c4d2"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-182b62ac9c691"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L207)

<a id="rule-838a9527db4d4"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L238)

<a id="rule-23e56b1de2d6b"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L269)

<a id="rule-2177cc26d29c1"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L300)

<a id="rule-0ddf39805c3a8"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L331)

<a id="rule-d672ee3298f6c"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L362)

<a id="rule-5a10156d2940b"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L393)

<a id="rule-6575a93dcb1e8"></a> `SM80_Device_Sparse_Gemm_f32n_f32n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L424)

<a id="rule-0ec5085b8c92e"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L83)

<a id="rule-58c6dc65924d6"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L114)

<a id="rule-5a106d6d8c6b7"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L145)

<a id="rule-cf7dce255feb1"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-c9d32bccfbf5f"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L207)

<a id="rule-08e44ea94861f"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L238)

<a id="rule-3e7ca5c8b94c7"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L269)

<a id="rule-ff24dd61b7107"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L300)

<a id="rule-7990403f81b6a"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L331)

<a id="rule-7fa1f24e49111"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L362)

<a id="rule-ecf6bff12cd64"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L393)

<a id="rule-eea226a6cc93f"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L424)

<a id="rule-6299265ae1688"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 32x128x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L455)

<a id="rule-24f977584f150"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L83)

<a id="rule-51985833425bb"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L114)

<a id="rule-40dec2870e45b"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L145)

<a id="rule-20933fa5468c4"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-9c2e4c0ffb125"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L207)

<a id="rule-381df172b41c4"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L238)

<a id="rule-9e4f7ba9de990"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L269)

<a id="rule-623f9dd866511"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L300)

<a id="rule-05cc00b6c6d9f"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L331)

<a id="rule-0744dc2d377d7"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L362)

<a id="rule-7f58b0bccf11d"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L393)

<a id="rule-432a835732e05"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L424)

<a id="rule-ded3dfe3a0f0e"></a> `SM80_Device_Sparse_Gemm_f32n_f32t_f32t_tensor_op_f32 / 32x128x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32t_f32t_tensor_op_f32_sparse_sm80.cu#L455)

<a id="rule-c082e261a3bc1"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L83)

<a id="rule-ad94d250e5891"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L114)

<a id="rule-1666d1fc35e21"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L145)

<a id="rule-3c5c37c872228"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-aa9f88281b276"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L207)

<a id="rule-19855de897594"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L238)

<a id="rule-76de498598b1c"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L269)

<a id="rule-72c3563b52818"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L300)

<a id="rule-da78b878aae27"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L331)

<a id="rule-22150602f3a01"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x64x64_64x64x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L362)

<a id="rule-c70d31eb35e57"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x64x64_64x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L393)

<a id="rule-6eae7e793d381"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 64x64x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L424)

<a id="rule-685f7063caef6"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 32x128x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L455)

<a id="rule-b63e82fb289ea"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x32x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L486)

<a id="rule-4fb5ed7d092a7"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x32x64_32x32x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L517)

<a id="rule-aaa26e4d7023e"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x32x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L548)

<a id="rule-af50d5981deb1"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x16x32_32x16x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L579)

<a id="rule-30fc41dc4548c"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x16x64_32x16x64`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L610)

<a id="rule-7d73928300278"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x16x32_64x16x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L641)

<a id="rule-bb1d093318ab1"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L83)

<a id="rule-a4488212c1fe9"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L114)

<a id="rule-19196cd9a8730"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L145)

<a id="rule-e261fb6ba5340"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 256x64x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L176)

<a id="rule-4422be9a7aa5f"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 64x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L207)

<a id="rule-a09c0491c3243"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L238)

<a id="rule-616b235dcd883"></a> `SM80_Device_Sparse_Gemm_f32t_f32n_f32t_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32t_f32n_f32t_tensor_op_f32_sparse_sm80.cu#L269)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
