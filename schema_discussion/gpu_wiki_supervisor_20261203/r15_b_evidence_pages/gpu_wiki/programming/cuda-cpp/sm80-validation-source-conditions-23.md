# SM80 · 输入与测试条件（23）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3d786dc2b9e10"></a> `SM80_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L167)

<a id="rule-524c8beb10303"></a> `SM80_Device_Symm_cf64n_cf64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L89)

<a id="rule-7fa8f14b5b6a2"></a> `SM80_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L128)

<a id="rule-bce1dae05223f"></a> `SM80_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64n_cf64n_cf64n_tensor_op_rs_f64_sm80.cu#L167)

<a id="rule-0f2ae72d62b61"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L95)

<a id="rule-08b264f631dea"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L134)

<a id="rule-d3319457bda23"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L173)

<a id="rule-c21ae093c7bb2"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L212)

<a id="rule-df512bf810c1c"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L251)

<a id="rule-6e80c97b083c5"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L290)

<a id="rule-73ce07eae9671"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L329)

<a id="rule-a50c0da833991"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L368)

<a id="rule-050d4a7f3c4e9"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L407)

<a id="rule-4b06fb2bf2816"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L446)

<a id="rule-280872d5ece44"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L485)

<a id="rule-0365fb34ec028"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L95)

<a id="rule-5a238f6e63cbf"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L134)

<a id="rule-c41021d639ba1"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L173)

<a id="rule-ca4ebec9c12a8"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L212)

<a id="rule-08f5a608ce174"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L251)

<a id="rule-17e105e2007e2"></a> `SM80_Device_Symm_f32n_f32n_ls_l_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L290)

<a id="rule-4933b3134e282"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L329)

<a id="rule-1fe6fef8ea2d7"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L368)

<a id="rule-ee4ad368d95c5"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L407)

<a id="rule-fd4df1fc4e27d"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L446)

<a id="rule-e37fbfeca1ab3"></a> `SM80_Device_Symm_f32n_f32n_ls_u_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L485)

<a id="rule-40c7232b27003"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L93)

<a id="rule-83ab4f73fff77"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align1 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L128)

<a id="rule-eb6c179be1b60"></a> `SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L164)

<a id="rule-c9d96276db2fa"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L201)

<a id="rule-a7a0400382023"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align4 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L236)

<a id="rule-7027e381f17c6"></a> `SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L272)

<a id="rule-5ab34c95322f6"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L93)

<a id="rule-5ba6ca7c78fcb"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align1 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L128)

<a id="rule-a0ca88821f16b"></a> `SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L164)

<a id="rule-18fde0953b136"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L201)

<a id="rule-855c294cba7b1"></a> `SM80_Device_Symm_f32n_f32n_rs_u_tensor_op_fast_f32_align1_align4 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L236)

<a id="rule-c81a0bf72fc33"></a> `SM80_Device_Symm_f32n_f32n_rs_l_tensor_op_fast_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32n_f32n_tensor_op_fast_f32_rs_sm80.cu#L272)

<a id="rule-edc00eb69c057"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L95)

<a id="rule-1ad493ac3b62d"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L134)

<a id="rule-c9603db921a18"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L173)

<a id="rule-4d439c7ed859e"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L212)

<a id="rule-49b49a2bf0357"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L251)

<a id="rule-4fd4fa6085a22"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L290)

<a id="rule-44099dc752f6f"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L329)

<a id="rule-169374d22f5da"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L368)

<a id="rule-219ecd4662e20"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L407)

<a id="rule-74e6473b15efa"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L446)

<a id="rule-61e46c3edc256"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L485)

<a id="rule-01e3c20ba520f"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L95)

<a id="rule-9818be343f938"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L134)

<a id="rule-6f4dd6833f10e"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L173)

<a id="rule-b859b7b379e9c"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L212)

<a id="rule-00339c09f8e88"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L251)

<a id="rule-80353b649779c"></a> `SM80_Device_Symm_f32t_f32t_ls_l_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L290)

<a id="rule-720c8dcb1d7e3"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L329)

<a id="rule-de50a41a1e258"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L368)

<a id="rule-16ded905b9e50"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L407)

<a id="rule-607a82c5d16a8"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L446)

<a id="rule-36e6aba86b325"></a> `SM80_Device_Symm_f32t_f32t_ls_u_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L485)

<a id="rule-f9c75d40db82c"></a> `SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L89)

<a id="rule-316a3efa9ffc4"></a> `SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L130)

<a id="rule-2901998c26068"></a> `SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L171)

<a id="rule-e096b5dce2f74"></a> `SM80_Device_Symm_f64n_f64n_ls_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L212)

<a id="rule-e42c5ed68a21a"></a> `SM80_Device_Symm_f64n_f64n_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L253)

<a id="rule-5744cb7519e25"></a> `SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L89)

<a id="rule-0fe74fd89deb6"></a> `SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L130)

<a id="rule-36b9217b249ce"></a> `SM80_Device_Symm_f64n_f64n_ls_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L171)

<a id="rule-4e8e728919ae9"></a> `SM80_Device_Symm_f64n_f64n_ls_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L212)

<a id="rule-5353b8638ffd3"></a> `SM80_Device_Symm_f64n_f64n_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_ls_sm80.cu#L253)

<a id="rule-1a5d4e23843db"></a> `SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L89)

<a id="rule-6ef655a19fd2c"></a> `SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L130)

<a id="rule-cef5fcb3e292d"></a> `SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L171)

<a id="rule-25e1870f3fe86"></a> `SM80_Device_Symm_f64n_f64n_rs_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L212)

<a id="rule-bafd874f973f2"></a> `SM80_Device_Symm_f64n_f64n_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L253)

<a id="rule-72b6b3b3d38c4"></a> `SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L89)

<a id="rule-453fcb78781e7"></a> `SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L130)

<a id="rule-b5c47bb9e8868"></a> `SM80_Device_Symm_f64n_f64n_rs_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L171)

<a id="rule-32dc96fdac407"></a> `SM80_Device_Symm_f64n_f64n_rs_u_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L212)

<a id="rule-e3c7f32eed534"></a> `SM80_Device_Symm_f64n_f64n_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64n_tensor_op_f64_rs_sm80.cu#L253)

<a id="rule-6022d76830123"></a> `SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L89)

<a id="rule-5a69d1a8f7b9b"></a> `SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L130)

<a id="rule-8d8fe3cdc5b99"></a> `SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L171)

<a id="rule-4f301df6ea6cd"></a> `SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L212)

<a id="rule-76e9b36dc93d4"></a> `SM80_Device_Symm_f64n_f64t_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L253)

<a id="rule-784f58a6997cf"></a> `SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L89)

<a id="rule-942a6e397f59d"></a> `SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L130)

<a id="rule-11242ab46aa1c"></a> `SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L171)

<a id="rule-859604c7fc061"></a> `SM80_Device_Symm_f64n_f64t_ls_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L212)

<a id="rule-a60c4f012896f"></a> `SM80_Device_Symm_f64n_f64t_ls_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_ls_sm80.cu#L253)

<a id="rule-5540901469e96"></a> `SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L89)

<a id="rule-58ac208dabbed"></a> `SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L130)

<a id="rule-306536113b446"></a> `SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L171)

<a id="rule-ca61619af771a"></a> `SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L212)

<a id="rule-f972deefabc9e"></a> `SM80_Device_Symm_f64n_f64t_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L253)

<a id="rule-d9d3108c3f820"></a> `SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L89)

<a id="rule-c5a89652c35e4"></a> `SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L130)

<a id="rule-81ede3f459f59"></a> `SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L171)

<a id="rule-1ed20a6536db7"></a> `SM80_Device_Symm_f64n_f64t_rs_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L212)

<a id="rule-e5ba305930703"></a> `SM80_Device_Symm_f64n_f64t_rs_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64n_f64t_tensor_op_f64_rs_sm80.cu#L253)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
