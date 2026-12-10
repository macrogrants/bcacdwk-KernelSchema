# SM50 gemm · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-6a51966641c86"></a> **`SM50_Device_GemmSplitKParallel_f32n_f32n_f32n_simt_f32, 128x128x8`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_simt_sm50.cu#L76)

<a id="case-dc999591f0832"></a> **`SM50_Device_GemmSplitKParallel_f32n_f32n_f32n_simt_f32, 128x128x8`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_simt_sm50.cu#L76)

<a id="case-d8dbf916f5db0"></a> **`SM50_Device_GemmSplitKParallel_f32n_f32t_f32t_simt_f32, 128x128x8`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_simt_sm50.cu#L53)

<a id="case-9d482e5f2bd37"></a> **`SM50_Device_GemmSplitKParallel_f32n_f32t_f32t_simt_f32, 128x128x8`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_simt_sm50.cu#L53)

<a id="case-b6cc8e4f7f0e5"></a> **`SM50_Device_GemmSplitKParallel_f64n_f64n_f64t_simt_f64, 64x128x8`**。元素类型 `double`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_simt_sm50.cu#L101)

<a id="case-f3ec76ea7f170"></a> **`SM50_Device_GemmSplitKParallel_f64n_f64n_f64t_simt_f64, 64x128x8`**。元素类型 `double`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_simt_sm50.cu#L101)

<a id="case-87a6fa35544c6"></a> **`SM50_Device_GemmSplitKParallel_f64t_f64t_f64n_simt_f64, 64x64x8`**。元素类型 `double`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_simt_sm50.cu#L123)

<a id="case-06817d9af3de4"></a> **`SM50_Device_GemmSplitKParallel_f64t_f64t_f64n_simt_f64, 64x64x8`**。元素类型 `double`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_simt_sm50.cu#L123)

<a id="case-03d32dc0647d9"></a> **`SM50_Device_Gemm_f32n_f32n_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L54)

<a id="case-7740304d9e988"></a> **`SM50_Device_Gemm_f32n_f32n_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L54)

<a id="case-7507b1f8466c1"></a> **`SM50_Device_Gemm_f32n_f32t_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L74)

<a id="case-863768835b4b5"></a> **`SM50_Device_Gemm_f32n_f32t_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L74)

<a id="case-0ddf8740f8647"></a> **`SM50_Device_Gemm_f32t_f32n_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L95)

<a id="case-7379c998e64f4"></a> **`SM50_Device_Gemm_f32t_f32n_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L95)

<a id="case-7a94c3fddc9d9"></a> **`SM50_Device_Gemm_f32t_f32t_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L116)

<a id="case-2672e0cd02dc2"></a> **`SM50_Device_Gemm_f32t_f32t_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f32_f32_f32_simt.cu#L116)

<a id="case-f30499e99fce7"></a> **`SM50_Device_Gemm_f64n_f64n_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L54)

<a id="case-03f3d6815e5e6"></a> **`SM50_Device_Gemm_f64n_f64n_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L54)

<a id="case-66aa29ec59585"></a> **`SM50_Device_Gemm_f64n_f64t_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L73)

<a id="case-df0be52322c0b"></a> **`SM50_Device_Gemm_f64n_f64t_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L73)

<a id="case-0b0f5c06cbd8d"></a> **`SM50_Device_Gemm_f64t_f64n_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L94)

<a id="case-ad8d3261637bd"></a> **`SM50_Device_Gemm_f64t_f64n_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L94)

<a id="case-acc86daa78b37"></a> **`SM50_Device_Gemm_f64t_f64t_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L115)

<a id="case-0505b8ba86d6c"></a> **`SM50_Device_Gemm_f64t_f64t_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm50_gemm_f64_f64_f64_simt.cu#L115)

<a id="case-024c1aff9116a"></a> **`SM50_Device_Gemm_fe4m3t_fe4m3n_fe4m3t_simt_f32, 32x64x8_32x64x1`**。A 元素 `float_e4m3_t`；B 元素 `float_e4m3_t`；C 元素 `float_e4m3_t`；累加元素 `float`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_f8gemm_tn_sm50.cu#L54)

<a id="case-3d854eef8e4ec"></a> **`SM50_Device_Gemm_fe4m3t_fe4m3n_fe4m3t_simt_f32, 32x64x8_32x64x1`**。A 元素 `float_e4m3_t`；B 元素 `float_e4m3_t`；C 元素 `float_e4m3_t`；累加元素 `float`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_f8gemm_tn_sm50.cu#L54)

[返回SM50 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-bcc353000)
