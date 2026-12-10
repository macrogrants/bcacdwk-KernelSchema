# SM80 · 输入与测试条件（26）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5ed868dc30073"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_un_tensor_op_fast_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L96)

<a id="rule-4bd228532b4bf"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_un_tensor_op_fast_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L136)

<a id="rule-8993a3b3e9501"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_un_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L175)

<a id="rule-dc74bb700e57d"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_un_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L215)

<a id="rule-60eb30d34542d"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L255)

<a id="rule-3d986856ae72f"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L295)

<a id="rule-dd6b8525aef69"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_un_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L335)

<a id="rule-2703e788dd551"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L375)

<a id="rule-c488dc6dc1c8d"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L415)

<a id="rule-c0ba90e500247"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L455)

<a id="rule-7774f7c41efa9"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L86)

<a id="rule-64a829bf5a848"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L122)

<a id="rule-18c0821e69943"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L158)

<a id="rule-5ab1dfdd234ee"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L194)

<a id="rule-dd5683a5d0b5a"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L230)

<a id="rule-11df18b416210"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L265)

<a id="rule-eaa372799d6cf"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L301)

<a id="rule-85da0e8f5dda2"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L337)

<a id="rule-488c7e6090ee5"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L373)

<a id="rule-f6789fd317eff"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L409)

<a id="rule-cc47db35c262e"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L86)

<a id="rule-c2def52787dd6"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L122)

<a id="rule-7c73489e0591f"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L158)

<a id="rule-c5e8122c3a42a"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L194)

<a id="rule-5957561e732f6"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L230)

<a id="rule-7bce731bfa1d0"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L265)

<a id="rule-554bc8d967d9a"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L301)

<a id="rule-2c75190b6a7b4"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L337)

<a id="rule-c0af2963c5744"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L373)

<a id="rule-d3e3a39c5d30b"></a> `SM80_Device_Trmm_f64n_f64n_f64t_ls_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_ls_sm80.cu#L409)

<a id="rule-1ea078575d888"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L86)

<a id="rule-7681074f89b2c"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L122)

<a id="rule-aa573f45b89c8"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L158)

<a id="rule-db0ab144363ce"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L194)

<a id="rule-f88082577e527"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L230)

<a id="rule-8d3e6485f3fee"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L266)

<a id="rule-2eadc86dc4296"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L302)

<a id="rule-d589651def664"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L338)

<a id="rule-38ea164c6b065"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L374)

<a id="rule-aad4f99ab11ef"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L410)

<a id="rule-ff1d6247f232e"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L86)

<a id="rule-d1c8b21d9908c"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L122)

<a id="rule-f44c18d2f5577"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L158)

<a id="rule-e9e8f7adffb7b"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L194)

<a id="rule-55d60dfc7ea5d"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L230)

<a id="rule-ee5e82997a5fe"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L266)

<a id="rule-4299156c1f2c7"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L302)

<a id="rule-b48f3c5705266"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L338)

<a id="rule-67cbc63e05fd5"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L374)

<a id="rule-485fcd4307663"></a> `SM80_Device_Trmm_f64n_f64n_f64t_rs_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64n_f64t_tensor_op_f64_rs_sm80.cu#L410)

<a id="rule-0a5d156a94c88"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_un_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L86)

<a id="rule-e9063d8046f09"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_un_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L122)

<a id="rule-a0b1458e772bb"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_un_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L158)

<a id="rule-1b6ef502aaaa7"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_un_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L194)

<a id="rule-91131ebb6aded"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L230)

<a id="rule-cc11791841035"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_un_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L266)

<a id="rule-cb0fa1f97eeb8"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L302)

<a id="rule-310d8bd1f8c8e"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L338)

<a id="rule-c4f8eee531601"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L374)

<a id="rule-53556a7b80bea"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L410)

<a id="rule-a4c467689d824"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_un_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L86)

<a id="rule-791b21d549086"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_un_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L122)

<a id="rule-9e7aef283277c"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_un_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L158)

<a id="rule-c171e73cc714e"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_un_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L194)

<a id="rule-02d9a1da64ae1"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L230)

<a id="rule-56b3c9d0f5de5"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_un_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L266)

<a id="rule-f8dd89811dbcb"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L302)

<a id="rule-adb4f1f8e3ca8"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L338)

<a id="rule-86a1ebcd5f805"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L374)

<a id="rule-ad73f21b52490"></a> `SM80_Device_Trmm_f64n_f64t_f64t_rs_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64n_f64t_f64t_tensor_op_f64_rs_sm80.cu#L410)

<a id="rule-9bb79d9b7038c"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L86)

<a id="rule-d138a36611721"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L122)

<a id="rule-f969b2c10f81b"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L158)

<a id="rule-3fd8652c107ae"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L194)

<a id="rule-68c37b7b999c9"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L230)

<a id="rule-a45055605b305"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L266)

<a id="rule-3126ae46f30cc"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L302)

<a id="rule-e20e045348bc5"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L338)

<a id="rule-313441e5d41d2"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L374)

<a id="rule-408ad64a3cede"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L410)

<a id="rule-3457eba388ebb"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L86)

<a id="rule-66776b95ddac2"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L122)

<a id="rule-49797e1ed7f49"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L158)

<a id="rule-ee35c4fca8887"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L194)

<a id="rule-a78b04dcd36e4"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L230)

<a id="rule-c68cd822c32d0"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L266)

<a id="rule-950efce3a6f2e"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L302)

<a id="rule-dd5a89603da5c"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L338)

<a id="rule-9d7eea3e0e898"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L374)

<a id="rule-9153f979232ca"></a> `SM80_Device_Trmm_f64t_f64t_f64n_ls_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_ls_sm80.cu#L410)

<a id="rule-a47cb9871ca22"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L86)

<a id="rule-44bd7fb2a3a1d"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L122)

<a id="rule-b95ac1d11963d"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L158)

<a id="rule-a4730e22f47aa"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L194)

<a id="rule-2fa27a1aa9b2f"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L230)

<a id="rule-b63f81f177e3f"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L266)

<a id="rule-87e2d973e7925"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L302)

<a id="rule-3ebe7ffec3557"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L338)

<a id="rule-32fb2e049ef66"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 64x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L374)

<a id="rule-59c43406b2e5f"></a> `SM80_Device_Trmm_f64t_f64t_f64n_rs_u_nu_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64t_f64t_f64n_tensor_op_f64_rs_sm80.cu#L410)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
