# SM80 gemm · 测试定义要求哪些输入（21）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-1d9ddd79872b8"></a> **`SM80_Device_Syr2k_tf32n_f32n_l_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_tf32n_f32n_tensor_op_f32_sm80.cu#L54)

<a id="case-ad69af908d9ea"></a> **`SM80_Device_Syr2k_tf32n_f32n_l_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_tf32n_f32n_tensor_op_f32_sm80.cu#L54)

<a id="case-cea6a23e48662"></a> **`SM80_Device_Syr2k_tf32n_f32n_u_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_tf32n_f32n_tensor_op_f32_sm80.cu#L94)

<a id="case-a7639bb035f81"></a> **`SM80_Device_Syr2k_tf32n_f32n_u_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `tfloat32_t`；A 的存储布局 列主序；B 元素 `tfloat32_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_tf32n_f32n_tensor_op_f32_sm80.cu#L94)

<a id="case-155bb14c9a46f"></a> **`SM80_Device_Syr2k_tf32t_f32n_l_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_tf32t_f32n_tensor_op_f32_sm80.cu#L54)

<a id="case-acdad7e9a5009"></a> **`SM80_Device_Syr2k_tf32t_f32n_l_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_tf32t_f32n_tensor_op_f32_sm80.cu#L54)

<a id="case-1ec7a9b6cd23a"></a> **`SM80_Device_Syr2k_tf32t_f32n_u_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_tf32t_f32n_tensor_op_f32_sm80.cu#L94)

<a id="case-5769829d45b64"></a> **`SM80_Device_Syr2k_tf32t_f32n_u_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `tfloat32_t`；A 的存储布局 行主序；B 元素 `tfloat32_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_tf32t_f32n_tensor_op_f32_sm80.cu#L94)

<a id="case-fa9c9cfdad888"></a> **`SM80_Device_Syrk_cf32n_cf32n_l_tensor_op_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 列主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_f32_sm80.cu#L55)

<a id="case-28a8fc65c1fa9"></a> **`SM80_Device_Syrk_cf32n_cf32n_l_tensor_op_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 列主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_f32_sm80.cu#L55)

<a id="case-0bbc0ac36996d"></a> **`SM80_Device_Syrk_cf32n_cf32n_l_tensor_op_fast_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 列主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L55)

<a id="case-54d51ce1c5db9"></a> **`SM80_Device_Syrk_cf32n_cf32n_l_tensor_op_fast_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 列主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L55)

<a id="case-04702ce6252d3"></a> **`SM80_Device_Syrk_cf32n_cf32n_u_tensor_op_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 列主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_f32_sm80.cu#L96)

<a id="case-7370d78efecc2"></a> **`SM80_Device_Syrk_cf32n_cf32n_u_tensor_op_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 列主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_f32_sm80.cu#L96)

<a id="case-729e0d1322601"></a> **`SM80_Device_Syrk_cf32n_cf32n_u_tensor_op_fast_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 列主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L96)

<a id="case-a2cdd1662ce4a"></a> **`SM80_Device_Syrk_cf32n_cf32n_u_tensor_op_fast_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 列主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32n_tensor_op_fast_f32_sm80.cu#L96)

<a id="case-8a24e7f9ffec6"></a> **`SM80_Device_Syrk_cf32n_cf32t_l_tensor_op_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 行主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_f32_sm80.cu#L55)

<a id="case-56241f33c10c0"></a> **`SM80_Device_Syrk_cf32n_cf32t_l_tensor_op_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 行主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_f32_sm80.cu#L55)

<a id="case-9501318d00f42"></a> **`SM80_Device_Syrk_cf32n_cf32t_l_tensor_op_fast_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 行主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L55)

<a id="case-9f1964ae1db32"></a> **`SM80_Device_Syrk_cf32n_cf32t_l_tensor_op_fast_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 行主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L55)

<a id="case-ba60720c7b139"></a> **`SM80_Device_Syrk_cf32n_cf32t_u_tensor_op_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 行主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_f32_sm80.cu#L96)

<a id="case-43177314aab60"></a> **`SM80_Device_Syrk_cf32n_cf32t_u_tensor_op_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 行主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_f32_sm80.cu#L96)

<a id="case-104891dfe67c3"></a> **`SM80_Device_Syrk_cf32n_cf32t_u_tensor_op_fast_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 行主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L96)

<a id="case-ec0f1f95ad1a9"></a> **`SM80_Device_Syrk_cf32n_cf32t_u_tensor_op_fast_f32, 32x32x16_16x16x16`**。A 元素 `complex<float>`；A 的存储布局 列主序；C 元素 `complex<float>`；C 的存储布局 行主序；累加元素 `complex<float>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf32n_cf32t_tensor_op_fast_f32_sm80.cu#L96)

<a id="case-05aa9cc5d2501"></a> **`SM80_Device_Syrk_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64n_tensor_op_f64_sm80.cu#L54)

<a id="case-fb95ee29221da"></a> **`SM80_Device_Syrk_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64n_tensor_op_f64_sm80.cu#L54)

<a id="case-92c389a42f015"></a> **`SM80_Device_Syrk_cf64n_cf64n_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64n_tensor_op_f64_sm80.cu#L95)

<a id="case-ee5069c684bde"></a> **`SM80_Device_Syrk_cf64n_cf64n_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64n_tensor_op_f64_sm80.cu#L95)

<a id="case-4d2844fb549fe"></a> **`SM80_Device_Syrk_cf64n_cf64t_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_sm80.cu#L54)

<a id="case-b1114d1ec92fb"></a> **`SM80_Device_Syrk_cf64n_cf64t_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_sm80.cu#L54)

<a id="case-ffc2897237bbd"></a> **`SM80_Device_Syrk_cf64n_cf64t_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L54)

<a id="case-bc580d1775dd1"></a> **`SM80_Device_Syrk_cf64n_cf64t_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_gaussian_sm80.cu#L54)

<a id="case-b035deac2c8fe"></a> **`SM80_Device_Syrk_cf64n_cf64t_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_sm80.cu#L95)

<a id="case-cacc6ba3dd8a3"></a> **`SM80_Device_Syrk_cf64n_cf64t_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64n_cf64t_tensor_op_f64_sm80.cu#L95)

<a id="case-12ddc742de290"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 128x128x16_64x64x16`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L295)

<a id="case-32169201e6cfd"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 128x128x16_64x64x16`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L295)

<a id="case-fb62e3627af03"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L194)

<a id="case-46165c0b5af06"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L194)

<a id="case-0027aa52832f9"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L54)

<a id="case-f60c05d31556f"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L54)

<a id="case-1b14bdd9f5bf1"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 128x64x32_64x32x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L260)

<a id="case-2bfee40f09b64"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 128x64x32_64x32x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L260)

<a id="case-0d2db92b5e045"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L89)

<a id="case-13cd2a1601697"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L89)

<a id="case-8e47bf20bd0c6"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L159)

<a id="case-8a6124761631e"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L159)

<a id="case-d83dcfd9baa39"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 64x128x16_32x64x16`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L330)

<a id="case-d68f8ef726ec2"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 64x128x16_32x64x16`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L330)

<a id="case-048fd2f3f9119"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 64x128x32_32x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L227)

<a id="case-f77d1fc0ee25f"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 64x128x32_32x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L227)

<a id="case-9619c4769b41e"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L124)

<a id="case-3ee6fa195a18f"></a> **`SM80_Device_Syrk_f32n_f32t_l_tensor_op_fast_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L124)

<a id="case-08044fdb1a58f"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L506)

<a id="case-f0c557119ea2c"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L506)

<a id="case-6d3ad5f1725db"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L366)

<a id="case-fb405319015a4"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L366)

<a id="case-82db2a45c4a63"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L401)

<a id="case-da8ffb5a63077"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L401)

<a id="case-e060ab0241ce8"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L471)

<a id="case-b6ca72f4a9082"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L471)

<a id="case-8e80bbcc1fcd6"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L436)

<a id="case-594093725bb43"></a> **`SM80_Device_Syrk_f32n_f32t_u_tensor_op_fast_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 列主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32n_f32t_tensor_op_fast_f32_sm80.cu#L436)

<a id="case-b0b2efe213507"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 128x128x16_64x64x16`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L295)

<a id="case-15262df0359b7"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 128x128x16_64x64x16`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L295)

<a id="case-8513712b765b3"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L194)

<a id="case-e9ebab0a734bd"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L194)

<a id="case-156f5bbec072b"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L54)

<a id="case-5f803f136b0e1"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L54)

<a id="case-733d11b85634f"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 128x64x32_64x32x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L260)

<a id="case-c19a0b3eb421b"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 128x64x32_64x32x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L260)

<a id="case-e85ce3dbf0391"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L89)

<a id="case-7f7096d5c643f"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L89)

<a id="case-785a88656e8df"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L159)

<a id="case-172d55c7850d6"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L159)

<a id="case-8e6dd821b9155"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 64x128x16_32x64x16`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L330)

<a id="case-0eb7821994d5d"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 64x128x16_32x64x16`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L330)

<a id="case-2213266cf466d"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 64x128x32_32x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L227)

<a id="case-2d6d0f5aa5f92"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 64x128x32_32x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L227)

<a id="case-00928fbaf2082"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L124)

<a id="case-75cdf8312e683"></a> **`SM80_Device_Syrk_f32t_f32t_l_tensor_op_fast_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L124)

<a id="case-ad2b75c9d1058"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L506)

<a id="case-55d477eacdbdd"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 128x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L506)

<a id="case-c5d6d0cc43f6e"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L366)

<a id="case-78b851e02e191"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 128x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L366)

<a id="case-8ca2330f435b9"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L401)

<a id="case-fb26e09f01954"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 256x128x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L401)

<a id="case-741a6c80e9c37"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L471)

<a id="case-e77af679000d4"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 256x64x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L471)

<a id="case-9942eadd7818e"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L436)

<a id="case-1b10b4b857683"></a> **`SM80_Device_Syrk_f32t_f32t_u_tensor_op_fast_f32, 64x256x32_64x64x32`**。A 元素 `float`；A 的存储布局 行主序；C 元素 `float`；C 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f32t_f32t_tensor_op_fast_f32_sm80.cu#L436)

<a id="case-096d39ecc0e0b"></a> **`SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L164)

<a id="case-166018e488dda"></a> **`SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L164)

<a id="case-1ac4fc29b5d73"></a> **`SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L127)

<a id="case-b26733893df2c"></a> **`SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L127)

<a id="case-255ce4b99df97"></a> **`SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L54)

<a id="case-c9e17fac9a27a"></a> **`SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L54)

<a id="case-b20756fff174d"></a> **`SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L90)

<a id="case-a4c3ecd3c0615"></a> **`SM80_Device_Syrk_f64n_f64t_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L90)

<a id="case-a4c47df73d7bf"></a> **`SM80_Device_Syrk_f64n_f64t_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L201)

<a id="case-924b849f4fb41"></a> **`SM80_Device_Syrk_f64n_f64t_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64n_f64t_tensor_op_f64_sm80.cu#L201)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
