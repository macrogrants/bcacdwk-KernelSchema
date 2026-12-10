# SM89 · 输入与测试条件（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b960a65b85d04"></a> `SM89_Device_Gemm_fe5m2t_fe4m3n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sm89.cu#L125)

<a id="rule-3cf046afa1bd4"></a> `SM89_Device_Gemm_fe5m2t_fe5m2n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sm89.cu#L149)

<a id="rule-5de33c1b88bb0"></a> `SM89_Device_Gemm_fe4m3t_fe4m3n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sm89.cu#L77)

<a id="rule-cd95a6b0f6a93"></a> `SM89_Device_Gemm_fe4m3t_fe5m2n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sm89.cu#L101)

<a id="rule-c2307a5844868"></a> `SM89_Device_Gemm_fe5m2t_fe4m3n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sm89.cu#L125)

<a id="rule-d765009975366"></a> `SM89_Device_Gemm_fe5m2t_fe5m2n_f32t_tensor_op_f32 / 128x256x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sm89.cu#L149)

<a id="rule-9aa8b5ea86926"></a> `SM89_Device_Sparse_Gemm_fe4m3t_fe4m3n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89.cu#L77)

<a id="rule-27ab309aefcdc"></a> `SM89_Device_Sparse_Gemm_fe4m3t_fe5m2n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89.cu#L101)

<a id="rule-40176e7fab5d0"></a> `SM89_Device_Sparse_Gemm_fe5m2t_fe4m3n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89.cu#L125)

<a id="rule-7217dc6c3e05f"></a> `SM89_Device_Sparse_Gemm_fe5m2t_fe5m2n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89.cu#L149)

<a id="rule-53577610de187"></a> `SM89_Device_Sparse_Gemm_fe4m3t_fe4m3n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89.cu#L77)

<a id="rule-d9bd16fa997db"></a> `SM89_Device_Sparse_Gemm_fe4m3t_fe5m2n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89.cu#L101)

<a id="rule-2b5bccfe63c71"></a> `SM89_Device_Sparse_Gemm_fe5m2t_fe4m3n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89.cu#L125)

<a id="rule-b813bd371cdc2"></a> `SM89_Device_Sparse_Gemm_fe5m2t_fe5m2n_f32t_tensor_op_f32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f8t_f8n_f32t_tensor_op_f32_sparse_sm89.cu#L149)

[返回SM89 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-e089fb2dc)
