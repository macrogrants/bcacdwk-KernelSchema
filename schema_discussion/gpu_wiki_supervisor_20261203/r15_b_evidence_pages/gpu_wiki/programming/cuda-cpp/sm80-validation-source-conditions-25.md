# SM80 · 输入与测试条件（25）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-32d83bf52ab44"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_un_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L259)

<a id="rule-d93440b2ad953"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_un_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L300)

<a id="rule-1a6cd0c0ba84f"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_nu_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L91)

<a id="rule-2b3585c4b4cfc"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_nu_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L134)

<a id="rule-0e84cc0f392dd"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_nu_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L175)

<a id="rule-cf823453ebc04"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_un_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L216)

<a id="rule-dee1b7c579271"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_un_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L259)

<a id="rule-15038c5f2a845"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_un_tensor_op_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_f32_sm80.cu#L300)

<a id="rule-664b05bfc2cb6"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_nu_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L91)

<a id="rule-1dd5701cfe55b"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_nu_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L134)

<a id="rule-6d29a44d8bd32"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_nu_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L175)

<a id="rule-b5758fff7cc16"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_un_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L216)

<a id="rule-4c19500e5b739"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_un_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L259)

<a id="rule-5fde20c58a285"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_un_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L300)

<a id="rule-a6cf3062d6d03"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_nu_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L91)

<a id="rule-8a301e2870c9b"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_nu_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L134)

<a id="rule-e173b1f1b93f7"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_nu_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L175)

<a id="rule-d079e55e38db4"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_l_un_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L216)

<a id="rule-50cb195f07816"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_ls_u_un_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L259)

<a id="rule-c55e725f75cd1"></a> `SM80_Device_Trmm_cf32n_cf32t_cf32t_rs_u_un_tensor_op_fast_f32 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf32n_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L300)

<a id="rule-3737e900af5e8"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L91)

<a id="rule-5711be8184858"></a> `SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L132)

<a id="rule-c429f43b922dc"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L91)

<a id="rule-94b2a9d61f0d0"></a> `SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L132)

<a id="rule-d49d95ff0bc63"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L91)

<a id="rule-9e7297ebe3400"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L132)

<a id="rule-84cbacbca6d68"></a> `SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L173)

<a id="rule-4a44ddca7dfda"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_l_un_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L214)

<a id="rule-fbc5ead32b6c2"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_u_un_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L255)

<a id="rule-9bb125b1c9fbf"></a> `SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_un_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L296)

<a id="rule-26e9ef3ab2ff3"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_l_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L91)

<a id="rule-6751c6f5635e1"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_u_nu_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L132)

<a id="rule-bede64a141da7"></a> `SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L173)

<a id="rule-20815adb855a8"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_l_un_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L214)

<a id="rule-4199ee69c217f"></a> `SM80_Device_Trmm_cf64n_cf64n_cf64t_ls_u_un_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L255)

<a id="rule-46a9385a0bf4a"></a> `SM80_Device_Trmm_cf64h_cf64n_cf64t_ls_u_un_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64n_cf64n_cf64t_tensor_op_f64_sm80.cu#L296)

<a id="rule-de27c675ef275"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L96)

<a id="rule-855bf90563ada"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L136)

<a id="rule-9f55f66842f02"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L176)

<a id="rule-89fc2609b1a5d"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L216)

<a id="rule-93780e9ca8062"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L256)

<a id="rule-4a03433f0c285"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L296)

<a id="rule-5de332fb41273"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L336)

<a id="rule-66db9fead2b96"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L376)

<a id="rule-d5e4451ad7120"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L416)

<a id="rule-ead783a4ec3d3"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L456)

<a id="rule-ce60bb2e469e4"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L496)

<a id="rule-723eda48bb29d"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L96)

<a id="rule-8bc28884b5fa0"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L136)

<a id="rule-36bedfcffe1f2"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L176)

<a id="rule-545f086684e41"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L216)

<a id="rule-235568bc78b4d"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L256)

<a id="rule-78eaa62b62a6b"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L296)

<a id="rule-dcacd18f9d0d2"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L336)

<a id="rule-2556462737a40"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L376)

<a id="rule-45c17304a745f"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L416)

<a id="rule-79bf655ae8e6c"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L456)

<a id="rule-ef9ece22447a9"></a> `SM80_Device_Trmm_f32n_f32t_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_ls_sm80.cu#L496)

<a id="rule-6d9fa278e44f2"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_u_nu_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L89)

<a id="rule-c2dfb6f831ef7"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_u_nu_tensor_op_fast_f32_align1_align1 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L120)

<a id="rule-c22d37ef7968f"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_l_nu_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L152)

<a id="rule-2cd0f91676ff3"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_u_nu_tensor_op_fast_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L185)

<a id="rule-658fe4b2d9073"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_u_nu_tensor_op_fast_f32_align1_align4 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L216)

<a id="rule-730a6d502b0c7"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_l_nu_tensor_op_fast_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L248)

<a id="rule-5554b7b9fb8e0"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_u_nu_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L89)

<a id="rule-7b250eddce83d"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_u_nu_tensor_op_fast_f32_align1_align1 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L120)

<a id="rule-33ed016aceb6e"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_l_nu_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L152)

<a id="rule-6d37361248459"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_u_nu_tensor_op_fast_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L185)

<a id="rule-ec04060975591"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_u_nu_tensor_op_fast_f32_align1_align4 / 128x64x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L216)

<a id="rule-ab4c69fd4fca8"></a> `SM80_Device_Trmm_f32n_f32t_f32t_rs_l_nu_tensor_op_fast_f32_align1_align4 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32n_f32t_f32t_tensor_op_fast_f32_rs_sm80.cu#L248)

<a id="rule-ccf9bcdeaa1b2"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L85)

<a id="rule-b7c00e913f7ce"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L126)

<a id="rule-bdd123159cb80"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L168)

<a id="rule-d9a5ac0d1e0a7"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L208)

<a id="rule-e8ba1b3f6e0ae"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L248)

<a id="rule-54605c6ad355b"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L288)

<a id="rule-a4c892cfffd8d"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L328)

<a id="rule-1898ea87c8ef8"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L368)

<a id="rule-d0cb2056041f3"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L408)

<a id="rule-8595f38754546"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L448)

<a id="rule-88b2f40b6affd"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align1 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L85)

<a id="rule-530556fde3b03"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align4 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L126)

<a id="rule-5cc92e5e8ab49"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L168)

<a id="rule-d9b78046f2e25"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L208)

<a id="rule-c1c04939cb6fe"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L248)

<a id="rule-7e072c8598f78"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L288)

<a id="rule-a81e1bb0286c4"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L328)

<a id="rule-25e74d39feeb4"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L368)

<a id="rule-0430b0d71c982"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L408)

<a id="rule-0436e67dfc0de"></a> `SM80_Device_Trmm_f32t_f32n_f32n_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f32t_f32n_f32n_tensor_op_fast_f32_ls_sm80.cu#L448)

<a id="rule-68caae43f3683"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_un_tensor_op_fast_f32_align1_align1 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L96)

<a id="rule-fb92fb50dc231"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_un_tensor_op_fast_f32_align1_align4 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L136)

<a id="rule-4860221c44533"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_un_tensor_op_fast_f32_align1_align4 / 256x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L175)

<a id="rule-a1c649be27598"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_un_tensor_op_fast_f32_align1_align4 / 128x256x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L215)

<a id="rule-451bad01f1537"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_l_nu_tensor_op_fast_f32_align1_align4 / 256x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L255)

<a id="rule-1fa4b657546b4"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L295)

<a id="rule-1d9e5c6376696"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_un_tensor_op_fast_f32_align1_align4 / 128x128x16_64x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L335)

<a id="rule-4abda55f75994"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x128x16_128x64x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L375)

<a id="rule-79c40ef1633e8"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 128x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L415)

<a id="rule-d62468169713e"></a> `SM80_Device_Trmm_f32t_f32n_f32t_ls_u_nu_tensor_op_fast_f32_align1_align4 / 256x256x16_64x128x16`。测试驱动 `test::gemm::device::TestAllTrmmUniversal<Trmm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f32t_f32n_f32t_tensor_op_fast_f32_ls_sm80.cu#L455)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
