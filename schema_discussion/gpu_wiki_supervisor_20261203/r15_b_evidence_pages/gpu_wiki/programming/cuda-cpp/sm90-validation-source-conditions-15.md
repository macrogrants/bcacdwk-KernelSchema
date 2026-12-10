# SM90 · 输入与测试条件（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-07180b0fc6149"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 128x64x16_64x32x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L184)

<a id="rule-10cc824fe692a"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 128x128x16_32x64x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L218)

<a id="rule-7a723ccff587d"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 32x32x16_16x16x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L81)

<a id="rule-0da962b2d9a2b"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 64x64x16_32x32x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L116)

<a id="rule-62cce43e257f2"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 64x128x16_32x64x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L150)

<a id="rule-64b2e13495279"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 128x64x16_64x32x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L184)

<a id="rule-b06930bff5a60"></a> `SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64 / 128x128x16_32x64x16_16x8x4`。测试驱动 `test::gemm::device::TestAllGemm<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L218)

<a id="rule-1e08baf2444b1"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L86)

<a id="rule-a608d72e36d8a"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L120)

<a id="rule-740f71410d841"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L155)

<a id="rule-adbbe47fffaa5"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 64x64x8_16x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L190)

<a id="rule-12b9779f56037"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L86)

<a id="rule-ec4ba991afb37"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L120)

<a id="rule-aa10097a46011"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L155)

<a id="rule-32bd20338e8fc"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian / 64x64x8_16x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L190)

<a id="rule-87019d8db459d"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L83)

<a id="rule-92a3c7e94be6d"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L115)

<a id="rule-97879278f7350"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L147)

<a id="rule-fcc6de8e292bc"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x8_16x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L179)

<a id="rule-fb3fdc812a540"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L212)

<a id="rule-37aecf3e5f7a1"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L244)

<a id="rule-3c6364571eabf"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L83)

<a id="rule-145ade9cad634"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L115)

<a id="rule-2938251ae6ac3"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x16_16x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L147)

<a id="rule-653156ac4868e"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x8_16x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L179)

<a id="rule-1f147ede61b4f"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L212)

<a id="rule-09a608447ddde"></a> `SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64 / 64x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L244)

<a id="rule-68d2acb471699"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L86)

<a id="rule-17f82acc6f93f"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 64x64x8_32x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L119)

<a id="rule-285d208c6b7e1"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L154)

<a id="rule-a8c9eb9bb01d8"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 64x64x16_32x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L187)

<a id="rule-a9f36af2cd166"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L86)

<a id="rule-b58b1c9058514"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 64x64x8_32x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L119)

<a id="rule-bd856096ef004"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L154)

<a id="rule-3fcddb3ac13af"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian / 64x64x16_32x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L187)

<a id="rule-4c4ccc65d4d4d"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L83)

<a id="rule-85e52c9946b38"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L113)

<a id="rule-0a9bd20d7cbca"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x128x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L143)

<a id="rule-176eacf4be159"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 128x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L174)

<a id="rule-5d91135fa7451"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L206)

<a id="rule-f2d13da6a9a26"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L236)

<a id="rule-384e174524d75"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x128x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L266)

<a id="rule-998392e0e903f"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 128x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L296)

<a id="rule-95706831bb8d8"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 32x32x8_16x16x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L83)

<a id="rule-7dea5deabc27e"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L113)

<a id="rule-4e8acb8fdfd21"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x128x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L143)

<a id="rule-12cd3add0150d"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 128x64x8_32x32x8`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L174)

<a id="rule-d77325004a236"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L206)

<a id="rule-d6cc065d3ea98"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L236)

<a id="rule-168f27084380c"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 64x128x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L266)

<a id="rule-09be6ff8dd66a"></a> `SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64 / 128x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllGemmComplex<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L296)

<a id="rule-42db49e4a11f9"></a> `SM90_Device_Her2k_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64_cf64_tensor_op_f64_sm90.cu#L95)

<a id="rule-c983336bffd10"></a> `SM90_Device_Her2k_cf64c_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/her2k_cf64_cf64_tensor_op_f64_sm90.cu#L143)

<a id="rule-3387ea758ccd4"></a> `SM90_Device_Her2k_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64_cf64_tensor_op_f64_sm90.cu#L95)

<a id="rule-d69ca92730a97"></a> `SM90_Device_Her2k_cf64c_cf64n_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KHermitianUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/her2k_cf64_cf64_tensor_op_f64_sm90.cu#L143)

<a id="rule-a7a122eaa605a"></a> `SM90_Device_Syr2k_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64_cf64_tensor_op_f64_sm90.cu#L96)

<a id="rule-bf8604c47566b"></a> `SM90_Device_Syr2k_cf64n_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64_cf64_tensor_op_f64_sm90.cu#L144)

<a id="rule-629aac8ab09d3"></a> `SM90_Device_Syr2k_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64_cf64_tensor_op_f64_sm90.cu#L96)

<a id="rule-1410cd93ac068"></a> `SM90_Device_Syr2k_cf64n_cf64t_u_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64_cf64_tensor_op_f64_sm90.cu#L144)

<a id="rule-9636d182c0e54"></a> `SM90_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64_f64_tensor_op_f64_sm90.cu#L87)

<a id="rule-aa7997c23a3e7"></a> `SM90_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64_f64_tensor_op_f64_sm90.cu#L127)

<a id="rule-3285c35d50ed9"></a> `SM90_Device_Syr2k_f64n_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64_f64_tensor_op_f64_sm90.cu#L87)

<a id="rule-3ac18f96e152d"></a> `SM90_Device_Syr2k_f64t_f64n_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllRank2KUniversal<Rank2K>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64_f64_tensor_op_f64_sm90.cu#L127)

<a id="rule-6dd9363dd0863"></a> `SM90_Device_Herk_cf64h_cf64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf64_cf64_tensor_op_f64_sm90.cu#L88)

<a id="rule-b9e0c314134a5"></a> `SM90_Device_Herk_cf64h_cf64n_l_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf64_cf64_tensor_op_f64_sm90.cu#L88)

<a id="rule-e41037b2528a2"></a> `SM90_Device_Syrk_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64_cf64_tensor_op_f64_sm90.cu#L89)

<a id="rule-56fd2daba4f88"></a> `SM90_Device_Syrk_cf64n_cf64t_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64_cf64_tensor_op_f64_sm90.cu#L130)

<a id="rule-2cb31862c1a76"></a> `SM90_Device_Syrk_cf64n_cf64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64_cf64_tensor_op_f64_sm90.cu#L89)

<a id="rule-b5356b3b2c9b3"></a> `SM90_Device_Syrk_cf64n_cf64t_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64_cf64_tensor_op_f64_sm90.cu#L130)

<a id="rule-a5b8c7304a6b1"></a> `SM90_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64_f64_tensor_op_f64_sm90.cu#L84)

<a id="rule-33f665438d561"></a> `SM90_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64_f64_tensor_op_f64_sm90.cu#L120)

<a id="rule-1d176dfb9696b"></a> `SM90_Device_Syrk_f64n_f64t_l_tensor_op_f64 / 128x64x16_64x32x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64_f64_tensor_op_f64_sm90.cu#L84)

<a id="rule-84634b2e2370f"></a> `SM90_Device_Syrk_f64t_f64n_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllRankKUniversal<RankK>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64_f64_tensor_op_f64_sm90.cu#L120)

<a id="rule-1cf74337df755"></a> `SM90_Device_Hemm_cf64h_cf64n_ls_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L89)

<a id="rule-d74f7f494e864"></a> `SM90_Device_Hemm_cf64h_cf64n_rs_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/hemm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L129)

<a id="rule-268bd20cda6de"></a> `SM90_Device_Hemm_cf64h_cf64n_ls_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L89)

<a id="rule-b0de617d77718"></a> `SM90_Device_Hemm_cf64h_cf64n_rs_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Hemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/hemm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L129)

<a id="rule-4f5d1ab48ff84"></a> `SM90_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L88)

<a id="rule-f5395bae170fb"></a> `SM90_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L127)

<a id="rule-21676f12ac448"></a> `SM90_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64_gaussian / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L88)

<a id="rule-426e35b02e18b"></a> `SM90_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64 / 64x64x16_32x32x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L127)

<a id="rule-678b22ecc8cc4"></a> `SM90_Device_Symm_f64n_f64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64_f64_tensor_op_f64_sm90.cu#L88)

<a id="rule-86cd8a4430fe4"></a> `SM90_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64_f64_tensor_op_f64_sm90.cu#L129)

<a id="rule-3f7d785399abe"></a> `SM90_Device_Symm_f64n_f64n_rs_l_tensor_op_f64 / 32x32x16_16x16x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64_f64_tensor_op_f64_sm90.cu#L88)

<a id="rule-2b91a116420b0"></a> `SM90_Device_Symm_f64t_f64t_ls_l_tensor_op_f64 / 128x128x16_32x64x16`。测试驱动 `test::gemm::device::TestAllSymmUniversal<Symm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64_f64_tensor_op_f64_sm90.cu#L129)

<a id="rule-86af15691fbc1"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L97)

<a id="rule-9660f8ce3c8ea"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Plus_Bin1Plus_UnaryNegate`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L146)

<a id="rule-35fe2db5b323e"></a> `SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L195)

<a id="rule-0086cb506035b"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 128x128x64_ActReLu_Bin0NoOp_Bin1Plus_UnaryNegate`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L243)

<a id="rule-718edbc6ff0a6"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast / 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L292)

<a id="rule-54fda2daa9d98"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActIdentity_Bin0Plus_Bin1NoOp_UnaryIdentity`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L97)

<a id="rule-e6de206a900fb"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Plus_Bin1Plus_UnaryNegate`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L146)

<a id="rule-550a18dabf103"></a> `SM90_Device_Gemm_f16n_f16t_f16t_tensor_op_gmma_f32_tensor_broadcast / 64x128x64_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L195)

<a id="rule-4af070383007b"></a> `SM90_Device_Gemm_f16t_f16t_f16n_tensor_op_gmma_f32_tensor_broadcast / 128x128x64_ActReLu_Bin0NoOp_Bin1Plus_UnaryNegate`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L243)

<a id="rule-e24f5bb5eb733"></a> `SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast / 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L292)

<a id="rule-aea12172a2272"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L103)

<a id="rule-64701b6e1f082"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L151)

<a id="rule-f3da8906a3570"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L103)

<a id="rule-4c0b22e2616d0"></a> `SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast / 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L151)

<a id="rule-f32bdc986c685"></a> `SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast / 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`。测试驱动 `test::gemm::device::TestAllTensorBroadcast<Gemm>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L103)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
