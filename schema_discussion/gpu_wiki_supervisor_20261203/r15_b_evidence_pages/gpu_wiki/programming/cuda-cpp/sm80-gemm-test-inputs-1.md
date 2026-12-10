# SM80 gemm · 测试定义要求哪些输入（1）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-774efd8512006"></a> **`SM80_Device_GemmGroupedScheduler_p128_t128, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L68)

<a id="case-fedd694c4d551"></a> **`SM80_Device_GemmGroupedScheduler_p128_t128, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L68)

<a id="case-bb45fbfe04e3f"></a> **`SM80_Device_GemmGroupedScheduler_p128_t128_transpose, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L87)

<a id="case-d28c3ca9a6cc0"></a> **`SM80_Device_GemmGroupedScheduler_p128_t128_transpose, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L87)

<a id="case-35bab071002ec"></a> **`SM80_Device_GemmGroupedScheduler_p256_t128, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L125)

<a id="case-d9a98c84e1d65"></a> **`SM80_Device_GemmGroupedScheduler_p256_t128, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L125)

<a id="case-b343e3add6930"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256, 32x64x32`**。CTA tile 32×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L182)

<a id="case-dad82e3acbeb3"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256, 32x64x32`**。CTA tile 32×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L182)

<a id="case-45ad66a3156e9"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256, 64x32x32`**。CTA tile 64×32×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L144)

<a id="case-6f0b7a5fd4f9c"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256, 64x32x32`**。CTA tile 64×32×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L144)

<a id="case-750337811c0f1"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L106)

<a id="case-d66b72ce1d3e4"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L106)

<a id="case-b0b7acde7cb25"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256_transpose, 32x64x32`**。CTA tile 32×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L201)

<a id="case-e5debf6b4c437"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256_transpose, 32x64x32`**。CTA tile 32×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L201)

<a id="case-566ab765125ee"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256_transpose, 64x32x32`**。CTA tile 64×32×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L163)

<a id="case-570f1ada3ea4b"></a> **`SM80_Device_GemmGroupedScheduler_p256_t256_transpose, 64x32x32`**。CTA tile 64×32×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_scheduler_sm80.cu#L163)

<a id="case-da8640d16d56c"></a> **`SM80_Device_GemmGrouped_cf32c_cf32t_cf32n_tensorop_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L725)

<a id="case-2c910bf2f993e"></a> **`SM80_Device_GemmGrouped_cf32c_cf32t_cf32n_tensorop_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L725)

<a id="case-8eda2af6d2472"></a> **`SM80_Device_GemmGrouped_cf32c_cf32t_cf32t_tensorop_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L769)

<a id="case-44a02c74136d8"></a> **`SM80_Device_GemmGrouped_cf32c_cf32t_cf32t_tensorop_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L769)

<a id="case-c60fe9584ebeb"></a> **`SM80_Device_GemmGrouped_cf32n_cf32n_cf32n_tensorop_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L681)

<a id="case-0f6434b73d42f"></a> **`SM80_Device_GemmGrouped_cf32n_cf32n_cf32n_tensorop_f32, 64x64x16_32x32x16`**。输出元素 `complex<float>`；累加元素 `complex<float>`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L681)

<a id="case-3e5951c15812a"></a> **`SM80_Device_GemmGrouped_cf32t_cf32h_cf32n_tensorop_f32, 64x64x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L813)

<a id="case-63a6209f052de"></a> **`SM80_Device_GemmGrouped_cf32t_cf32h_cf32n_tensorop_f32, 64x64x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L813)

<a id="case-bbfe27ea6e5af"></a> **`SM80_Device_GemmGrouped_f16n_f16t_f32n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `24`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L306)

<a id="case-d7bc5b6f3a000"></a> **`SM80_Device_GemmGrouped_f16n_f16t_f32n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `24`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L306)

<a id="case-4b51ea3bbabfe"></a> **`SM80_Device_GemmGrouped_f16n_f16t_f32t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `24`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L348)

<a id="case-12050d3a4154c"></a> **`SM80_Device_GemmGrouped_f16n_f16t_f32t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `24`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L348)

<a id="case-cd4281e481419"></a> **`SM80_Device_GemmGrouped_f16t_f16n_f32n_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L389)

<a id="case-0da0f18edcd35"></a> **`SM80_Device_GemmGrouped_f16t_f16n_f32n_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L389)

<a id="case-9d8d6ee837437"></a> **`SM80_Device_GemmGrouped_f16t_f16n_f32t_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L430)

<a id="case-78602f2dcd162"></a> **`SM80_Device_GemmGrouped_f16t_f16n_f32t_tensor_op_f32, 128x64x32_64x32x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L430)

<a id="case-edf6ee2c0ddb0"></a> **`SM80_Device_GemmGrouped_f32t_f32t_f32n_simt_f32, 128x128x8_64x32x1`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L513)

<a id="case-8c8b7006ff648"></a> **`SM80_Device_GemmGrouped_f32t_f32t_f32n_simt_f32, 128x128x8_64x32x1`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L513)

<a id="case-462432273ce51"></a> **`SM80_Device_GemmGrouped_f32t_f32t_f32n_simt_f32, 128x64x8_64x32x1`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L597)

<a id="case-673ccaea926ee"></a> **`SM80_Device_GemmGrouped_f32t_f32t_f32n_simt_f32, 128x64x8_64x32x1`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L597)

<a id="case-eb645a259f16d"></a> **`SM80_Device_GemmGrouped_f32t_f32t_f32t_simt_f32, 128x128x8_64x32x1`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L555)

<a id="case-2193a2cfd9fca"></a> **`SM80_Device_GemmGrouped_f32t_f32t_f32t_simt_f32, 128x128x8_64x32x1`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L555)

<a id="case-97912b66c2053"></a> **`SM80_Device_GemmGrouped_f32t_f32t_f32t_simt_f32, 128x64x8_64x32x1`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L639)

<a id="case-5b6c9432a1f1a"></a> **`SM80_Device_GemmGrouped_f32t_f32t_f32t_simt_f32, 128x64x8_64x32x1`**。输出元素 `float`；累加元素 `float`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L639)

<a id="case-ccc5a4f09842c"></a> **`SM80_Device_GemmGrouped_f64t_f64t_f64n_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L471)

<a id="case-005f6b88e24dc"></a> **`SM80_Device_GemmGrouped_f64t_f64t_f64n_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `testbed.run`，实参 `27`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L471)

<a id="case-d5700c193f94d"></a> **`SM80_Device_GemmPlanarComplex_f16c_f16h_f16n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L385)

<a id="case-44ee26e82c2b9"></a> **`SM80_Device_GemmPlanarComplex_f16c_f16h_f16n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L385)

<a id="case-aefe04d2726ed"></a> **`SM80_Device_GemmPlanarComplex_f16c_f16h_f32n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L342)

<a id="case-5c3b7fd5a7d78"></a> **`SM80_Device_GemmPlanarComplex_f16c_f16h_f32n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L342)

<a id="case-bb3effe1db1f3"></a> **`SM80_Device_GemmPlanarComplex_f16h_f16c_f16n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L212)

<a id="case-e57ed6f75eca5"></a> **`SM80_Device_GemmPlanarComplex_f16h_f16c_f16n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L212)

<a id="case-9dd1680eb9873"></a> **`SM80_Device_GemmPlanarComplex_f16h_f16c_f32n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L169)

<a id="case-0274b11e77250"></a> **`SM80_Device_GemmPlanarComplex_f16h_f16c_f32n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L169)

<a id="case-987b8e5bd7fea"></a> **`SM80_Device_GemmPlanarComplex_f16n_f16t_f16n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L299)

<a id="case-de9d28a2e066f"></a> **`SM80_Device_GemmPlanarComplex_f16n_f16t_f16n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L299)

<a id="case-a89deb0c6197d"></a> **`SM80_Device_GemmPlanarComplex_f16n_f16t_f32n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L255)

<a id="case-ddac4a109f648"></a> **`SM80_Device_GemmPlanarComplex_f16n_f16t_f32n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L255)

<a id="case-a6fe9669b60f8"></a> **`SM80_Device_GemmPlanarComplex_f16t_f16n_f16n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L126)

<a id="case-099385127e0cd"></a> **`SM80_Device_GemmPlanarComplex_f16t_f16n_f16n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L126)

<a id="case-87bb0e3a8c94c"></a> **`SM80_Device_GemmPlanarComplex_f16t_f16n_f32n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L83)

<a id="case-f857c4e060c89"></a> **`SM80_Device_GemmPlanarComplex_f16t_f16n_f32n_tensor_op_f32_16816, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm80.cu#L83)

<a id="case-971db87491077"></a> **`SM80_Device_GemmUniversal_DirectStore_f16n_f16t_f32n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80.cu#L64)

<a id="case-88a97ff6b18a2"></a> **`SM80_Device_GemmUniversal_DirectStore_f16n_f16t_f32n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16n_direct_store_tensor_op_f32_sm80.cu#L64)

<a id="case-60e4617aca03a"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L95)

<a id="case-4ceb28f205317"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 128x128x32_64x64x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L95)

<a id="case-bc06e3a5f3ce6"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-18edced945de1"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-dd4c53be9dcda"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 128x64x32_64x32x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L168)

<a id="case-02108bce811e5"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 128x64x32_64x32x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L168)

<a id="case-b1c7174f56ddf"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 16x128x32_16x64x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L240)

<a id="case-dcff77efa309e"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 16x128x32_16x64x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L240)

<a id="case-56f94b83a59c2"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 64x128x32_32x64x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L131)

<a id="case-8dca7b81d8da3"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 64x128x32_32x64x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L131)

<a id="case-4a202b42922ae"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 64x64x32_32x32x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L204)

<a id="case-e9f9575ddae59"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32, 64x64x32_32x32x32`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L204)

<a id="case-c9f2d04bac37a"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_s8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-102a06cbed9ee"></a> **`SM80_Device_GemmUniversal_bf16t_s8n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `bfloat16_t`；B 元素 `int8_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_s8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-0c58b4feb5f9c"></a> **`SM80_Device_GemmUniversal_bf16t_u8n_bf16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `bfloat16_t`；B 元素 `uint8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_u8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-53cb0bd08fecc"></a> **`SM80_Device_GemmUniversal_bf16t_u8n_bf16t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `bfloat16_t`；B 元素 `uint8_t`；输出元素 `bfloat16_t`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_u8n_bf16t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-f3758699c2fad"></a> **`SM80_Device_GemmUniversal_bf16t_u8n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `bfloat16_t`；B 元素 `uint8_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_bf16t_u8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-8ca626d827262"></a> **`SM80_Device_GemmUniversal_bf16t_u8n_f32t_mixed_input_tensor_op_f32, 128x128x64_64x64x64`**。A 元素 `bfloat16_t`；B 元素 `uint8_t`；输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_bf16t_u8n_f32t_mixed_input_tensor_op_f32_sm80.cu#L59)

<a id="case-5c273dc3f102b"></a> **`SM80_Device_GemmUniversal_cf32h_cf32c_cf32n_tensor_op_f32, 64x64x16_32x32x16`**。元素类型 `complex<float>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L161)

<a id="case-f7f91418a93b8"></a> **`SM80_Device_GemmUniversal_cf32h_cf32c_cf32n_tensor_op_f32, 64x64x16_32x32x16`**。元素类型 `complex<float>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L161)

<a id="case-2e2092eb0693f"></a> **`SM80_Device_GemmUniversal_cf32h_cf32t_cf32n_tensor_op_f32, 64x64x16_32x32x16`**。元素类型 `complex<float>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L127)

<a id="case-9130c2ed97a4a"></a> **`SM80_Device_GemmUniversal_cf32h_cf32t_cf32n_tensor_op_f32, 64x64x16_32x32x16`**。元素类型 `complex<float>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L127)

<a id="case-e14d54bd505ab"></a> **`SM80_Device_GemmUniversal_cf32n_cf32h_cf32n_tensor_op_f32, 64x64x16_32x32x16`**。元素类型 `complex<float>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L92)

<a id="case-43a7ec9e9cb98"></a> **`SM80_Device_GemmUniversal_cf32n_cf32h_cf32n_tensor_op_f32, 64x64x16_32x32x16`**。元素类型 `complex<float>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L92)

<a id="case-22fa3a86f3861"></a> **`SM80_Device_GemmUniversal_cf32n_cf32t_cf32n_tensor_op_f32, 64x64x16_32x32x16`**。元素类型 `complex<float>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L57)

<a id="case-395016d762e7c"></a> **`SM80_Device_GemmUniversal_cf32n_cf32t_cf32n_tensor_op_f32, 64x64x16_32x32x16`**。元素类型 `complex<float>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf32n_cf32n_cf32n_tensor_op_f32_sm80.cu#L57)

<a id="case-b51a4f471d0c0"></a> **`SM80_Device_GemmUniversal_cf64h_cf64c_cf64n_tensor_op_f64, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L162)

<a id="case-1d63507816e74"></a> **`SM80_Device_GemmUniversal_cf64h_cf64c_cf64n_tensor_op_f64, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L162)

<a id="case-b582bea676020"></a> **`SM80_Device_GemmUniversal_cf64h_cf64c_cf64n_tensor_op_f64_gaussian, 64x64x32_32x16x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L162)

<a id="case-0f13fb4be25d9"></a> **`SM80_Device_GemmUniversal_cf64h_cf64c_cf64n_tensor_op_f64_gaussian, 64x64x32_32x16x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L162)

<a id="case-0e2178f92bb7b"></a> **`SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L127)

<a id="case-d5da4d7fcdb9a"></a> **`SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L127)

<a id="case-d62036a1f5a24"></a> **`SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64_gaussian, 64x32x32_32x16x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L127)

<a id="case-71d0d0c53d9c0"></a> **`SM80_Device_GemmUniversal_cf64h_cf64t_cf64n_tensor_op_f64_gaussian, 64x32x32_32x16x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L127)

<a id="case-44ba0aa5cf3e4"></a> **`SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L92)

<a id="case-6a6e9fe6d3cac"></a> **`SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L92)

<a id="case-a4e607d2e3395"></a> **`SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64_gaussian, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L92)

<a id="case-a38443943dde9"></a> **`SM80_Device_GemmUniversal_cf64n_cf64h_cf64n_tensor_op_f64_gaussian, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm80.cu#L92)

<a id="case-540d5a21ed257"></a> **`SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L57)

<a id="case-af3b4e48f756e"></a> **`SM80_Device_GemmUniversal_cf64n_cf64t_cf64n_tensor_op_f64, 64x64x32_32x32x32`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_cf64n_cf64t_cf64t_tensor_op_f64_sm80.cu#L57)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
