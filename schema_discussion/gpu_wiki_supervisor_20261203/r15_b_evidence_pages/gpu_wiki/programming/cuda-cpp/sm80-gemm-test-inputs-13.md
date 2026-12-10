# SM80 gemm · 测试定义要求哪些输入（13）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-aebb40cf8e8fd"></a> **`SM80_Device_Herk_cf64h_cf64n_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `complex<double>`；A 的存储布局 行主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L135)

<a id="case-fe6cad8a81ba9"></a> **`SM80_Device_Herk_cf64h_cf64n_l_tensor_op_f64, 64x64x16_32x32x16`**。A 元素 `complex<double>`；A 的存储布局 行主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L135)

<a id="case-f576a36b311b3"></a> **`SM80_Device_Herk_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L53)

<a id="case-050f889b755c4"></a> **`SM80_Device_Herk_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L53)

<a id="case-a2ee8d403c15d"></a> **`SM80_Device_Herk_cf64n_cf64n_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L94)

<a id="case-d1b3df1e2ae13"></a> **`SM80_Device_Herk_cf64n_cf64n_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/herk_cf64h_cf64n_tensor_op_f64_sm80.cu#L94)

<a id="case-5d461bfc83d11"></a> **`SM80_Device_Rank2KGroupedScheduler_p128_t128_l, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L68)

<a id="case-df71ac87d5026"></a> **`SM80_Device_Rank2KGroupedScheduler_p128_t128_l, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L68)

<a id="case-b20cd638c4623"></a> **`SM80_Device_Rank2KGroupedScheduler_p128_t128_u, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L87)

<a id="case-d575bf007ad58"></a> **`SM80_Device_Rank2KGroupedScheduler_p128_t128_u, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L87)

<a id="case-d52be479accfd"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t128_l, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L125)

<a id="case-5ed8d731e4c1b"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t128_l, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L125)

<a id="case-608792740de24"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_l, 32x64x32`**。CTA tile 32×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L188)

<a id="case-4392ee1a4160b"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_l, 32x64x32`**。CTA tile 32×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L188)

<a id="case-fb99d11b6174f"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_l, 64x32x32`**。CTA tile 64×32×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L144)

<a id="case-8f01c9c31c96c"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_l, 64x32x32`**。CTA tile 64×32×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L144)

<a id="case-7ab1650d0bd34"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_l, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L106)

<a id="case-f9a00d881b8db"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_l, 64x64x32`**。CTA tile 64×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L106)

<a id="case-6b855c837ccde"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_u, 32x64x32`**。CTA tile 32×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L210)

<a id="case-29cdee706a61d"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_u, 32x64x32`**。CTA tile 32×64×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L210)

<a id="case-5b41296200979"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_u, 64x32x32`**。CTA tile 64×32×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L166)

<a id="case-6f721551761b9"></a> **`SM80_Device_Rank2KGroupedScheduler_p256_t256_u, 64x32x32`**。CTA tile 64×32×32。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/rank_2k_grouped_scheduler_sm80.cu#L166)

<a id="case-037508273247e"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x128x128_64x64x128`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L198)

<a id="case-215f8fe42b8da"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x128x128_64x64x128`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L198)

<a id="case-6c07d709032f2"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L90)

<a id="case-c2dee397b75f4"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L90)

<a id="case-fb85d8d13bf0a"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L53)

<a id="case-aaa3114d2663a"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L53)

<a id="case-bc36109d357da"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x64x128_64x32x128`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L234)

<a id="case-fe0c1d6de7759"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x64x128_64x32x128`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L234)

<a id="case-621a6238cb4fd"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L162)

<a id="case-8f4a103efdf78"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L162)

<a id="case-c841e02bae13f"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L71)

<a id="case-5dea4b0211672"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L71)

<a id="case-204e94bf60589"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x64x128_64x64x128`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L216)

<a id="case-c1c126ba25192"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x64x128_64x64x128`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L216)

<a id="case-bb7daad07bc1e"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L108)

<a id="case-ce3bdb2ef6de5"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L108)

<a id="case-a7a98dcca0069"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L144)

<a id="case-e91cc5d868456"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L144)

<a id="case-d8cef209d3a36"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L126)

<a id="case-1f3a6dcc0c56b"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L126)

<a id="case-8202ad1ccfdda"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x64x128_32x32x128`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L252)

<a id="case-85053c4229afb"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x64x128_32x32x128`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L252)

<a id="case-5c4e50110c965"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L180)

<a id="case-631120ab158d6"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f16t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f16t_tensor_op_f32_sparse_sm80.cu#L180)

<a id="case-8077944fe0429"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x128x128_64x64x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L199)

<a id="case-dac480a695988"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x128x128_64x64x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L199)

<a id="case-67270fe665952"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L90)

<a id="case-e3391f2942368"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L90)

<a id="case-8ceced5415c61"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L53)

<a id="case-c3617cc8cdef7"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L53)

<a id="case-de897b836e346"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x64x128_64x32x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L235)

<a id="case-c3cf4ec97169f"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x64x128_64x32x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L235)

<a id="case-b2c29c4ab02ac"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L163)

<a id="case-2fc740737722a"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 128x64x64_64x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L163)

<a id="case-cc0029d7d308c"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L72)

<a id="case-270960d8f1d25"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 256x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L72)

<a id="case-05e5173b51794"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 256x64x128_64x64x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L217)

<a id="case-c8175885a9b75"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 256x64x128_64x64x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L217)

<a id="case-f9c31cd5c1d9a"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L108)

<a id="case-e437012e73e7a"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 256x64x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L108)

<a id="case-1a538cffa476c"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L144)

<a id="case-3da572dcb64c6"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 64x128x64_32x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L144)

<a id="case-a7e8501d59a5f"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L126)

<a id="case-ce66d786330de"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 64x256x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L126)

<a id="case-5cd2d872f71d5"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 64x64x128_32x32x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L253)

<a id="case-8f9d1965194a3"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 64x64x128_32x32x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L253)

<a id="case-589ad2c0e209d"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L181)

<a id="case-0c17a1bc18291"></a> **`SM80_Device_Sparse_Gemm_f16n_f16n_f32t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16n_f32t_tensor_op_f32_sparse_sm80.cu#L181)

<a id="case-51dd31962fda3"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x128x128_64x64x128`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L198)

<a id="case-34ff9b08171a0"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x128x128_64x64x128`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L198)

<a id="case-0ffd2fbc7194d"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L89)

<a id="case-10a7d59dd1b1a"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L89)

<a id="case-b24312826438b"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L53)

<a id="case-26d231d2edf5d"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L53)

<a id="case-7338b17dd137a"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x64x128_64x32x128`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L234)

<a id="case-d39f2c1371cb1"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x64x128_64x32x128`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L234)

<a id="case-84bdada971fa9"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x64x64_64x32x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L162)

<a id="case-b9a67326e6d4d"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 128x64x64_64x32x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L162)

<a id="case-5a80785dce96e"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L71)

<a id="case-5bf578fdeeeab"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x128x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L71)

<a id="case-ac35caf40c092"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x64x128_64x64x128`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L216)

<a id="case-c6d5f82893ce3"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x64x128_64x64x128`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L216)

<a id="case-7d7f01b7926d9"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x64x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L107)

<a id="case-bf2f000dae87d"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 256x64x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L107)

<a id="case-68cf7a921d914"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x128x64_32x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L143)

<a id="case-17f10cf7d9e98"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x128x64_32x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L143)

<a id="case-69e49ebaa3664"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L125)

<a id="case-1a41381fffb7d"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x256x64_64x64x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L125)

<a id="case-629b7b3f07536"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x64x128_32x32x128`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L252)

<a id="case-ab5a60401593c"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x64x128_32x32x128`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L252)

<a id="case-76df96eb79303"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x64x64_32x32x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L180)

<a id="case-b463d3f9618ba"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f16t_tensor_op_f16, 64x64x64_32x32x64`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f16t_tensor_op_f16_sparse_sm80.cu#L180)

<a id="case-4824bfb2eebc8"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32, 128x128x128_64x64x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L197)

<a id="case-e9428879d4834"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32, 128x128x128_64x64x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L197)

<a id="case-0954309d4165a"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L89)

<a id="case-661cb71e89a01"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32, 128x128x64_64x64x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L89)

<a id="case-1704c4a0766c6"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32, 128x16x128_32x16x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L359)

<a id="case-07913b370206c"></a> **`SM80_Device_Sparse_Gemm_f16n_f16t_f32t_tensor_op_f32, 128x16x128_32x16x128`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllSparseGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16n_f16t_f32t_tensor_op_f32_sparse_sm80.cu#L359)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
