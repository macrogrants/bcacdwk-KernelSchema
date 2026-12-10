# SM80 · 输入与测试条件（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-bad92dfa6c5af"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L84)

<a id="rule-1ba40d25e4d6d"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L116)

<a id="rule-a3f27e4724102"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L148)

<a id="rule-a835c8fb236f0"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x8_16x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L180)

<a id="rule-4952dd2cb57b1"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L213)

<a id="rule-81293fd8d0bbb"></a> `SM80_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L245)

<a id="rule-b406275512dd8"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L87)

<a id="rule-f3441d87b8880"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 64x64x8_32x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L120)

<a id="rule-9dbbfb80e21e8"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L155)

<a id="rule-df204e2f77d7a"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 64x64x16_32x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L188)

<a id="rule-1855d8d6efb46"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L87)

<a id="rule-ccc6a265cda7c"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 64x64x8_32x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L120)

<a id="rule-4721a0b81d546"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L155)

<a id="rule-33c4e4a0e12ef"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 64x64x16_32x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L188)

<a id="rule-be036a5155c5b"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L84)

<a id="rule-a97601334d78e"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L114)

<a id="rule-22b624f93025b"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x128x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L144)

<a id="rule-9d2caa86c3cca"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 128x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L175)

<a id="rule-5d5d2735cc1ce"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L207)

<a id="rule-2b2ceb9d1c0e1"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L237)

<a id="rule-3467f9509eb0c"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x128x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L267)

<a id="rule-a6f886e348100"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 128x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L297)

<a id="rule-60b9d82830d6e"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L84)

<a id="rule-39e4baa364777"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L114)

<a id="rule-9134636c92e7a"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x128x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L144)

<a id="rule-46500328f12a1"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 128x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L175)

<a id="rule-92eac1da0902a"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L207)

<a id="rule-4f532647f9568"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L237)

<a id="rule-7b8cc94429512"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x128x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L267)

<a id="rule-6f03a53f910f4"></a> `SM80_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 128x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm80.cu#L297)

<a id="rule-fd5c0a569cb9b"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 32x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L78)

<a id="rule-5e5edd74bcb25"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 64x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L107)

<a id="rule-ff75542b385d8"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L138)

<a id="rule-dcf012768a4a8"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 64x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L169)

<a id="rule-1f95bc071ccf4"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 128x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L198)

<a id="rule-6684de26c0e35"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 128x128x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L228)

<a id="rule-3ad3948c8c5cc"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 128x256x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L259)

<a id="rule-60777fe60062a"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 32x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L78)

<a id="rule-6a28a93c9cbf1"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 64x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L107)

<a id="rule-649f5f8900015"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L138)

<a id="rule-bd8728664b5db"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 64x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L169)

<a id="rule-9ad35cce1e39b"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 128x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L198)

<a id="rule-f577a7eba3a98"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 128x128x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L228)

<a id="rule-f8733bd0f028f"></a> `SM80_Device_Gemm_cf32n_cf32t_cf32t_simt_cf32 / 128x256x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_nt_sm80.cu#L259)

<a id="rule-db133d174ed79"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 32x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L80)

<a id="rule-39e2e305b3ae6"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 64x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L111)

<a id="rule-f4a91fdff87c1"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L140)

<a id="rule-33da58879d742"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 64x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L171)

<a id="rule-c9c7d8032b50f"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 128x64x8_64x32x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L202)

<a id="rule-9b7f900e7656a"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 128x128x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L231)

<a id="rule-ae943a568afac"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 128x256x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L262)

<a id="rule-bb0c28fc164bb"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 32x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L80)

<a id="rule-130181659992e"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 64x64x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L111)

<a id="rule-6ab7dd08e4d9b"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 128x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L140)

<a id="rule-6d1cfb2e5ca34"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 64x128x8_32x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L171)

<a id="rule-da215c739c1cb"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 128x64x8_64x32x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L202)

<a id="rule-8504cbc5e9d61"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 128x128x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L231)

<a id="rule-f23ee87469b51"></a> `SM80_Device_Gemm_cf32t_cf32n_cf32t_simt_cf32 / 128x256x8_64x64x1`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_cgemm_tn_sm80.cu#L262)

<a id="rule-db33d20155488"></a> `SM80_Device_GemmUniversal_DirectStore_f16n_f16t_f32n_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80.cu#L106)

<a id="rule-97056b8c402a5"></a> `SM80_Device_GemmUniversal_DirectStore_f16n_f16t_f32n_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80.cu#L106)

<a id="rule-9216d5faab113"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x128x64_64x64x64_sk`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L125)

<a id="rule-3fc2667026958"></a> `SM80_Device_Gemm_f16n_f16t_f32n_tensor_op_f32 / 128x128x64_64x64x64_sk`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L144)

<a id="rule-b730e8a176fa8"></a> `SM80_Device_Gemm_f16n_f16t_f32t_tensor_op_f32 / 128x128x64_64x64x64_sk`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L125)

<a id="rule-ab8dec7005a86"></a> `SM80_Device_Gemm_f16n_f16t_f32n_tensor_op_f32 / 128x128x64_64x64x64_sk`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sm80.cu#L144)

<a id="rule-1eeb82f16bdaf"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-53edb357c3ca9"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L127)

<a id="rule-81395ddee784f"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L163)

<a id="rule-ab768bc00b418"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L200)

<a id="rule-ababdfe7be896"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L236)

<a id="rule-b0d5c94372e99"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 16x128x32_16x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L272)

<a id="rule-6d3758c1255f5"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-a6f038c6aa755"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 128x128x32_64x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L127)

<a id="rule-1c1136fa3a4aa"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 64x128x32_32x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L163)

<a id="rule-68861af7b04c4"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 128x64x32_64x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L200)

<a id="rule-41d7b3c9766e2"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L236)

<a id="rule-b7ae9d869e1a9"></a> `SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32 / 16x128x32_16x64x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L272)

<a id="rule-66b21a107dd8a"></a> `SM80_Device_GemmUniversal_bf16t_s8n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-e7c4e66a57ba8"></a> `SM80_Device_GemmUniversal_bf16t_s8n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-e11ccce101709"></a> `SM80_Device_GemmUniversal_bf16t_u8n_bf16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_u8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-fb26be4b765a3"></a> `SM80_Device_GemmUniversal_bf16t_u8n_bf16t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_u8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-fd249681b15e6"></a> `SM80_Device_GemmUniversal_bf16t_u8n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_u8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-8943ff546cef3"></a> `SM80_Device_GemmUniversal_bf16t_u8n_f32t_mixed_input_tensor_op_f32 / 128x128x64_64x64x64`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_u8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L91)

<a id="rule-bb222faa47b9e"></a> `SM80_Device_GemmUniversal_cf32n_cf32t_cf32n_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L87)

<a id="rule-4ae94727e51bd"></a> `SM80_Device_GemmUniversal_cf32n_cf32h_cf32n_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L122)

<a id="rule-aac127106588f"></a> `SM80_Device_GemmUniversal_cf32h_cf32t_cf32n_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L157)

<a id="rule-530999c1af059"></a> `SM80_Device_GemmUniversal_cf32h_cf32c_cf32n_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L191)

<a id="rule-dc03d94d12283"></a> `SM80_Device_GemmUniversal_cf32n_cf32t_cf32n_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L87)

<a id="rule-acf487c04fdf7"></a> `SM80_Device_GemmUniversal_cf32n_cf32h_cf32n_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L122)

<a id="rule-e0c0bb67be0fd"></a> `SM80_Device_GemmUniversal_cf32h_cf32t_cf32n_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L157)

<a id="rule-b20a2b2e414d0"></a> `SM80_Device_GemmUniversal_cf32h_cf32c_cf32n_tensor_op_f32 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L191)

<a id="rule-a3a98681afa6d"></a> `SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64_gaussian / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L87)

<a id="rule-75884dbeeaf46"></a> `SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64_gaussian / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L122)

<a id="rule-41c396b9b24b0"></a> `SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64_gaussian / 64x32x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L157)

<a id="rule-e5aca0e4e40c2"></a> `SM80_Device_GemmUniversal_cf64h_cf64c_cf64n_tensor_op_f64_gaussian / 64x64x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L192)

<a id="rule-a15edbd235ac5"></a> `SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64_gaussian / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L87)

<a id="rule-5ce3bff9985c5"></a> `SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64_gaussian / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L122)

<a id="rule-f945252ef26a2"></a> `SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64_gaussian / 64x32x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L157)

<a id="rule-f9b5b1946c4a6"></a> `SM80_Device_GemmUniversal_cf64h_cf64c_cf64n_tensor_op_f64_gaussian / 64x64x32_32x16x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L192)

<a id="rule-ae9ec0479ba3e"></a> `SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L87)

<a id="rule-1c96a3bab6cc7"></a> `SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64 / 64x64x32_32x32x32`。测试驱动 `test::gemm::device::TestAllGemmUniversal<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L122)

[返回SM80 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-4df04178c)
