# SM80 · 输入与测试条件（22）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f04718082be5f"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L88)

<a id="rule-ddd112e9cd28a"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x128x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L108)

<a id="rule-4886e4fc94aab"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x64x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L127)

<a id="rule-b80a100409599"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x256x128_64x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L146)

<a id="rule-a314097a7c18c"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x128x128_32x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L165)

<a id="rule-fc62142d62ded"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x64x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L184)

<a id="rule-f2cf4c75ce909"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L203)

<a id="rule-881408f7dbf67"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x128x256_64x64x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L223)

<a id="rule-a4872daae8957"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x64x256_64x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L242)

<a id="rule-d1b53ff3d8aea"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 64x64x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L261)

<a id="rule-cb70180cff77f"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 32x128x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L280)

<a id="rule-e9a2463952677"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 32x128x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L299)

<a id="rule-a4f9055231590"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 32x256x128_32x64x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L318)

<a id="rule-a5749cb1776bd"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 16x128x256_16x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L337)

<a id="rule-b371cc8592a4e"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x32x128_32x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L356)

<a id="rule-2ff1cee73fbbe"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x32x256_32x32x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L375)

<a id="rule-5373665db488e"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x32x128_64x32x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L394)

<a id="rule-91d89320170da"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x16x128_32x16x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L413)

<a id="rule-a60b74001b2d1"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 128x16x256_32x16x256`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L432)

<a id="rule-f5d61f2023c89"></a> `SM80_Device_Sparse_Gemm_s8t_s8n_s32t_tensor_op_s32 / 256x16x128_64x16x128`。测试驱动 `test::gemm::device::TestAllSparseGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s8t_s8n_s32t_tensor_op_s32_sparse_sm80.cu#L451)

<a id="rule-e0c559a853f16"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_ls_sm80.cu#L90)

<a id="rule-a494a9f46c2a7"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_ls_sm80.cu#L130)

<a id="rule-3975550650922"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_ls_sm80.cu#L170)

<a id="rule-fc112559c867f"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_ls_sm80.cu#L90)

<a id="rule-145927cacf0cc"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_ls_sm80.cu#L130)

<a id="rule-6c7af644afd1c"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_ls_sm80.cu#L170)

<a id="rule-dc6f8ca7f43a7"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_rs_sm80.cu#L90)

<a id="rule-70be8ec244668"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_rs_sm80.cu#L130)

<a id="rule-aecf72cc47527"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_rs_sm80.cu#L170)

<a id="rule-31a4865f58d28"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_rs_sm80.cu#L90)

<a id="rule-1d57ecc097581"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_rs_sm80.cu#L130)

<a id="rule-f3b5353750f01"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_f32_rs_sm80.cu#L170)

<a id="rule-f563b895aed6a"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_ls_sm80.cu#L90)

<a id="rule-97f01919f5fa2"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_ls_sm80.cu#L130)

<a id="rule-ded0cd0e37c65"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_ls_sm80.cu#L170)

<a id="rule-dd9e49fbdc6cf"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_ls_sm80.cu#L90)

<a id="rule-38f61165b09ac"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_ls_sm80.cu#L130)

<a id="rule-237266c9ca098"></a> `SM80_Device_Hemm_cf32h_cf32n_ls_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_ls_sm80.cu#L170)

<a id="rule-791ebe84c3ab8"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_rs_sm80.cu#L90)

<a id="rule-770a055019c2c"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_rs_sm80.cu#L130)

<a id="rule-825f0682ecb89"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_rs_sm80.cu#L170)

<a id="rule-389844a62c1b3"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_rs_sm80.cu#L90)

<a id="rule-2554755a0015a"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_rs_sm80.cu#L130)

<a id="rule-03309f8103a78"></a> `SM80_Device_Hemm_cf32h_cf32n_rs_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf32h_cf32n_tensor_op_fast_f32_rs_sm80.cu#L170)

<a id="rule-3320f2f041c55"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L90)

<a id="rule-e7b9ad0465ca8"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_u_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L130)

<a id="rule-4546156f518c4"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_u_tensor_op_f64_gaussian / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L170)

<a id="rule-2e45ad8335ab3"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L90)

<a id="rule-1dec9f13c6d3d"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_u_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L130)

<a id="rule-c9118fa39071b"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_u_tensor_op_f64_gaussian / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L170)

<a id="rule-ca380845e51cf"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L90)

<a id="rule-b612255b731b7"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L130)

<a id="rule-f4c6090e63137"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L170)

<a id="rule-428f4f9c72a97"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L90)

<a id="rule-6408fc8a1ffb2"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L130)

<a id="rule-8cac1c8130450"></a> `SM80_Device_Hemm_cf64h_cf64n_ls_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L170)

<a id="rule-0ed39d6a9eb2d"></a> `SM80_Device_Hemm_cf64h_cf64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L90)

<a id="rule-67b3c144d325a"></a> `SM80_Device_Hemm_cf64h_cf64n_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L130)

<a id="rule-bb58d1cc59a08"></a> `SM80_Device_Hemm_cf64h_cf64n_rs_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L170)

<a id="rule-2671cd72dd80b"></a> `SM80_Device_Hemm_cf64h_cf64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L90)

<a id="rule-7685491d54379"></a> `SM80_Device_Hemm_cf64h_cf64n_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L130)

<a id="rule-bf4be0407ec73"></a> `SM80_Device_Hemm_cf64h_cf64n_rs_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64h_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L170)

<a id="rule-634533509600f"></a> `SM80_Device_Symm_cf32n_cf32n_ls_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L89)

<a id="rule-0763374032368"></a> `SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L128)

<a id="rule-5b2ba47bf158a"></a> `SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L167)

<a id="rule-10b2c828f00c6"></a> `SM80_Device_Symm_cf32n_cf32n_ls_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L89)

<a id="rule-2dd97768dcea3"></a> `SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L128)

<a id="rule-f9dce813cacc4"></a> `SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_ls_sm80.cu#L167)

<a id="rule-77d8bf1ed03a0"></a> `SM80_Device_Symm_cf32n_cf32n_rs_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L89)

<a id="rule-4ff90ed803212"></a> `SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L128)

<a id="rule-97f3dad35ff68"></a> `SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L167)

<a id="rule-c07c1836e4b7c"></a> `SM80_Device_Symm_cf32n_cf32n_rs_l_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L89)

<a id="rule-6ffeb9f2e1d73"></a> `SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L128)

<a id="rule-aaf96efa48bf9"></a> `SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_f32_rs_sm80.cu#L167)

<a id="rule-18a2ae6e035b6"></a> `SM80_Device_Symm_cf32n_cf32n_ls_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L89)

<a id="rule-ea0298dfa82ec"></a> `SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L128)

<a id="rule-11525fe5d850b"></a> `SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L167)

<a id="rule-c58e4b6b455d3"></a> `SM80_Device_Symm_cf32n_cf32n_ls_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L89)

<a id="rule-9c783e1074ad8"></a> `SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L128)

<a id="rule-d4846ea5ff84f"></a> `SM80_Device_Symm_cf32n_cf32n_ls_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_ls_sm80.cu#L167)

<a id="rule-9e5cf6d08b2c0"></a> `SM80_Device_Symm_cf32n_cf32n_rs_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L89)

<a id="rule-984c932d5a71f"></a> `SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L128)

<a id="rule-68f41220b5f8c"></a> `SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L167)

<a id="rule-db1eeec50a805"></a> `SM80_Device_Symm_cf32n_cf32n_rs_l_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L89)

<a id="rule-f74f796656f43"></a> `SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L128)

<a id="rule-f25f74666a558"></a> `SM80_Device_Symm_cf32n_cf32n_rs_u_tensor_op_fast_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf32n_cf32n_tensor_op_fast_f32_rs_sm80.cu#L167)

<a id="rule-3bc7714297b04"></a> `SM80_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L89)

<a id="rule-29cc8d59a8c8b"></a> `SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L128)

<a id="rule-e6de8e9f4d7a0"></a> `SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64_gaussian / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L167)

<a id="rule-7a09bec23962e"></a> `SM80_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L89)

<a id="rule-0ea03c4ef4761"></a> `SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L128)

<a id="rule-dc10b07b1dc2a"></a> `SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64_gaussian / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_gaussian_sm80.cu#L167)

<a id="rule-ef38c4f6e4bf2"></a> `SM80_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L89)

<a id="rule-c2726a42230e2"></a> `SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L128)

<a id="rule-a7780fccc83b6"></a> `SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L167)

<a id="rule-f5440da703d80"></a> `SM80_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L89)

<a id="rule-245e9d14154e8"></a> `SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L128)

<a id="rule-20593cd54c9f5"></a> `SM80_Device_Symm_cf64n_cf64n_ls_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_ls_f64_sm80.cu#L167)

<a id="rule-1ef24dfe36747"></a> `SM80_Device_Symm_cf64n_cf64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L89)

<a id="rule-b99bceb1d04ac"></a> `SM80_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L128)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
