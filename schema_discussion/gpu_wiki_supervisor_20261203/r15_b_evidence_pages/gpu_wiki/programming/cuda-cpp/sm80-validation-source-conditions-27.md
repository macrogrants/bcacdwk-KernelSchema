# SM80 · 输入与测试条件（27）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d11bd4ca6bf33"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L86)

<a id="rule-8418eaa055382"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L122)

<a id="rule-85a72da440944"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L158)

<a id="rule-4edfd7207bac4"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L194)

<a id="rule-e5a3524b78abc"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L230)

<a id="rule-d32e31e89cca1"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L266)

<a id="rule-42665d3de6397"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L302)

<a id="rule-2b3ef37dfc829"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L338)

<a id="rule-2ddca7ab27a1f"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L374)

<a id="rule-fa020beda922e"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L410)

<a id="rule-7ad0e5248691f"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L96)

<a id="rule-7128a6f9e3557"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L136)

<a id="rule-b3908c645bc87"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L176)

<a id="rule-8749527d497eb"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L216)

<a id="rule-92d2fc07a0b48"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L256)

<a id="rule-f49d5109deb2d"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L296)

<a id="rule-dc691b94cccb9"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L336)

<a id="rule-5add12a453d4e"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L376)

<a id="rule-063791d5d67a0"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L416)

<a id="rule-c16a95c141346"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L456)

<a id="rule-412fe8a42fcbe"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L496)

<a id="rule-9e9fd0485b152"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L96)

<a id="rule-18bc593fab24b"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L136)

<a id="rule-f204144f2ee37"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L176)

<a id="rule-ca29ac7e59b3f"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L216)

<a id="rule-b46ce8ee7480c"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L256)

<a id="rule-a4ff664fe8d50"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L296)

<a id="rule-fd3736e98bf37"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L336)

<a id="rule-e1abc78999d0b"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L376)

<a id="rule-5d7320181862e"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L416)

<a id="rule-a84c68d6104fe"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L456)

<a id="rule-5be71989817c5"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_ls_sm80.cu#L496)

<a id="rule-031fad238764a"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L89)

<a id="rule-25896a69200fe"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align1 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L120)

<a id="rule-ee46d0e3d4911"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_l_nu_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L152)

<a id="rule-0aaf6e89340ab"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L185)

<a id="rule-3500847816f61"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align4 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L216)

<a id="rule-6ea2f13633430"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_l_nu_tensor_op_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L248)

<a id="rule-19fa9de864543"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L89)

<a id="rule-f79d03386e356"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align1 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L120)

<a id="rule-1e248f2e81228"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_l_nu_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L152)

<a id="rule-ef9543595d06d"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L185)

<a id="rule-04f116c53329e"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_u_nu_tensor_op_f32_align1_align4 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L216)

<a id="rule-41e6e7735c6b8"></a> `SM80_Device_Trmm_tf32n_tf32t_f32t_rs_l_nu_tensor_op_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32n_tf32t_f32t_tensor_op_f32_rs_sm80.cu#L248)

<a id="rule-4f3a38ec55a05"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L85)

<a id="rule-425aebf6d1c45"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L125)

<a id="rule-fbca101e20166"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L165)

<a id="rule-815295942d029"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L205)

<a id="rule-8d73624a0500d"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L245)

<a id="rule-dc0506d4976dc"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L285)

<a id="rule-1a1f6c9fb177b"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L325)

<a id="rule-28c20635ba224"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L365)

<a id="rule-0104c10e630d5"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L405)

<a id="rule-30bfa2d1030ac"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L445)

<a id="rule-2a338007c9970"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L85)

<a id="rule-c8285b86c9dca"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L125)

<a id="rule-5909e2aa34efe"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L165)

<a id="rule-7842540986502"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L205)

<a id="rule-531c67907481e"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L245)

<a id="rule-4d21dd4b1c050"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L285)

<a id="rule-c96e14dbf4d14"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L325)

<a id="rule-c6d2ffbfc4f25"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L365)

<a id="rule-079050b2af1c5"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L405)

<a id="rule-18a3c7664afe9"></a> `SM80_Device_Trmm_tf32t_tf32n_f32n_ls_u_nu_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32n_tensor_op_f32_ls_sm80.cu#L445)

<a id="rule-07e9fea4b32a0"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L96)

<a id="rule-a9896b7596bf4"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L136)

<a id="rule-583472e093712"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L175)

<a id="rule-38adcaa4ebc9f"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L215)

<a id="rule-31be1bf30b0e7"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L255)

<a id="rule-b628351b9a8ca"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L295)

<a id="rule-0f8bda815508a"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_un_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L335)

<a id="rule-303c8a030ea0f"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L377)

<a id="rule-6abb296b63380"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L418)

<a id="rule-c399d4dcbf4af"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L458)

<a id="rule-b30db024b8bb0"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L96)

<a id="rule-34f9c079da7d2"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L136)

<a id="rule-105a1e49c0b5a"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L175)

<a id="rule-0f1baa6eb1254"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_un_tensor_op_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L215)

<a id="rule-850087d65c790"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_l_nu_tensor_op_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L255)

<a id="rule-7d2b0371c35b5"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L295)

<a id="rule-d89db2ecf8863"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_un_tensor_op_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L335)

<a id="rule-826a4a6362951"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L377)

<a id="rule-74a7c6fe32e7a"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L418)

<a id="rule-59f62d31cadb0"></a> `SM80_Device_Trmm_tf32t_tf32n_f32t_ls_u_nu_tensor_op_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_tf32t_tf32n_f32t_tensor_op_f32_ls_sm80.cu#L458)

<a id="rule-657d16590f1eb"></a> `SM80_Device_Gemm_tf32t_tf32n_f32n_tensor_op_f32 / 128x128x32_64x64x64_profiling`。测试要求 `test::gemm::device::TestGemmPerf3x<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L152)

<a id="rule-4cc2a813d8478"></a> `SM80_Device_Gemm_tf32t_tf32n_f32n_tensor_op_f32 / 128x128x32_64x64x64_profiling`。测试要求 `test::gemm::device::TestGemmPerf3x<Gemm>()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L152)

<a id="rule-834b09919ed67"></a> `SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 64x128x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L90)

<a id="rule-1201b4f76c522"></a> `SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 128x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L130)

<a id="rule-f09ecb6b5833a"></a> `SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L170)

<a id="rule-9fb922a4d9a10"></a> `SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 128x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L210)

<a id="rule-32f0bb95ab654"></a> `SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 64x128x128_32x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L90)

<a id="rule-0b4357b5bc392"></a> `SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 128x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L130)

<a id="rule-116b8e3b801be"></a> `SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 256x128x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L170)

<a id="rule-b4ac276b5dc68"></a> `SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32 / 128x256x128_64x64x128`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L210)

<a id="rule-b5cb52ae0c81a"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x256x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L69)

<a id="rule-15d48b7a621a5"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x128x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L89)

<a id="rule-0e37c8f013ad2"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 128x128x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L109)

<a id="rule-01379c46c9451"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 256x64x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L129)

<a id="rule-53bd41eeeed94"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x256x256_64x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L149)

<a id="rule-49628120709e5"></a> `SM80_Device_Gemm_s4t_s4n_s4n_tensor_op_s32 / 64x128x256_32x64x256`。测试要求 `testbed.run_all()` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s4n_tensor_op_s32_sm80.cu#L169)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
