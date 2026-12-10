# SM90 gemm · 测试定义要求哪些输入（10）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-3821dc3bb049e"></a> **`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x128_1x1x1_warpspecialized`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L99)

<a id="case-e74ec7808ccf8"></a> **`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x128_1x1x1_warpspecialized`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L99)

<a id="case-fa409c081098d"></a> **`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x256_1x2x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L138)

<a id="case-a404f143d78a9"></a> **`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x256_1x2x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L138)

<a id="case-07920ddb8b4dd"></a> **`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x64_2x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L177)

<a id="case-5485985e30e74"></a> **`SM90_Device_Sparse_Gemm_s8t_s8n_s32t_tensorop_s32, 128x128x64_2x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_s8_s8_s32_tensor_op_s32.cu#L177)

<a id="case-7a9645d53216b"></a> **`SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32, 128x128x64_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L60)

<a id="case-8b4c4b6c74a90"></a> **`SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32, 128x128x64_1x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L60)

<a id="case-c81d466e24903"></a> **`SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32, 128x128x64_1x1x1_warpspecialized`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L99)

<a id="case-b71d2bc4893d6"></a> **`SM90_Device_Sparse_Gemm_tf16t_tf16n_f32t_tensorop_f32, 128x128x64_1x1x1_warpspecialized`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L99)

<a id="case-9e9eb52276b93"></a> **`SM90_Device_Sparse_Gemm_tf32t_tf32n_f32t_tensorop_f32, 128x128x16_2x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L177)

<a id="case-c6be4326cca26"></a> **`SM90_Device_Sparse_Gemm_tf32t_tf32n_f32t_tensorop_f32, 128x128x16_2x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 2×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L177)

<a id="case-727b144693253"></a> **`SM90_Device_Sparse_Gemm_tf32t_tf32n_f32t_tensorop_f32, 128x128x32_1x2x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L138)

<a id="case-fa5b9db6e10f5"></a> **`SM90_Device_Sparse_Gemm_tf32t_tf32n_f32t_tensorop_f32, 128x128x32_1x2x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 形状 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0, CheckEquality::EXACT`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_sparse_gemm_tf32_tf32_f32_tensor_op_f32.cu#L138)

<a id="case-4ded86ab7f3f4"></a> **`SM90_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L54)

<a id="case-bce6646524db0"></a> **`SM90_Device_Symm_cf64n_cf64n_ls_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L54)

<a id="case-33cc5183eab1c"></a> **`SM90_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L93)

<a id="case-21be75538d850"></a> **`SM90_Device_Symm_cf64n_cf64n_rs_u_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L93)

<a id="case-d776f4b1d1b16"></a> **`SM90_Device_Symm_f64n_f64n_rs_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64_f64_tensor_op_f64_sm90.cu#L53)

<a id="case-50d826788aef8"></a> **`SM90_Device_Symm_f64n_f64n_rs_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64_f64_tensor_op_f64_sm90.cu#L53)

<a id="case-c2a9a3ccb0b03"></a> **`SM90_Device_Symm_f64t_f64t_ls_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 行主序；B 元素 `double`；B 的存储布局 行主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/symm_f64_f64_tensor_op_f64_sm90.cu#L94)

<a id="case-fb99c8826fcb7"></a> **`SM90_Device_Symm_f64t_f64t_ls_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 行主序；B 元素 `double`；B 的存储布局 行主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllSymmUniversal` 以 `Symm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/symm_f64_f64_tensor_op_f64_sm90.cu#L94)

<a id="case-10e11c97a78d2"></a> **`SM90_Device_Syr2k_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；B 元素 `complex<double>`；B 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64_cf64_tensor_op_f64_sm90.cu#L53)

<a id="case-5b2e6dbfee5da"></a> **`SM90_Device_Syr2k_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；B 元素 `complex<double>`；B 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64_cf64_tensor_op_f64_sm90.cu#L53)

<a id="case-71f24c755c5b2"></a> **`SM90_Device_Syr2k_cf64n_cf64t_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；B 元素 `complex<double>`；B 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_cf64_cf64_tensor_op_f64_sm90.cu#L101)

<a id="case-49814029ff681"></a> **`SM90_Device_Syr2k_cf64n_cf64t_u_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；B 元素 `complex<double>`；B 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_cf64_cf64_tensor_op_f64_sm90.cu#L101)

<a id="case-43e34f9da0da2"></a> **`SM90_Device_Syr2k_f64n_f64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64_f64_tensor_op_f64_sm90.cu#L53)

<a id="case-5132734238685"></a> **`SM90_Device_Syr2k_f64n_f64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 列主序；B 元素 `double`；B 的存储布局 列主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64_f64_tensor_op_f64_sm90.cu#L53)

<a id="case-ffa367416c7ae"></a> **`SM90_Device_Syr2k_f64t_f64n_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 行主序；B 元素 `double`；B 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syr2k_f64_f64_tensor_op_f64_sm90.cu#L93)

<a id="case-99ad087f9af53"></a> **`SM90_Device_Syr2k_f64t_f64n_l_tensor_op_f64, 128x128x16_32x64x16`**。A 元素 `double`；A 的存储布局 行主序；B 元素 `double`；B 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRank2KUniversal` 以 `Rank2K` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syr2k_f64_f64_tensor_op_f64_sm90.cu#L93)

<a id="case-33d55fca6861c"></a> **`SM90_Device_Syrk_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64_cf64_tensor_op_f64_sm90.cu#L53)

<a id="case-1bade67179770"></a> **`SM90_Device_Syrk_cf64n_cf64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 列主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64_cf64_tensor_op_f64_sm90.cu#L53)

<a id="case-f7987384f8f26"></a> **`SM90_Device_Syrk_cf64n_cf64t_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_cf64_cf64_tensor_op_f64_sm90.cu#L94)

<a id="case-8c2d69b65208e"></a> **`SM90_Device_Syrk_cf64n_cf64t_l_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。A 元素 `complex<double>`；A 的存储布局 列主序；C 元素 `complex<double>`；C 的存储布局 行主序；累加元素 `complex<double>`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_cf64_cf64_tensor_op_f64_sm90.cu#L94)

<a id="case-d4631ae7b05a2"></a> **`SM90_Device_Syrk_f64n_f64t_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64_f64_tensor_op_f64_sm90.cu#L53)

<a id="case-1acc9431f8382"></a> **`SM90_Device_Syrk_f64n_f64t_l_tensor_op_f64, 128x64x16_64x32x16`**。A 元素 `double`；A 的存储布局 列主序；C 元素 `double`；C 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64_f64_tensor_op_f64_sm90.cu#L53)

<a id="case-0fd668d64fda8"></a> **`SM90_Device_Syrk_f64t_f64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/syrk_f64_f64_tensor_op_f64_sm90.cu#L90)

<a id="case-07d0939e4467f"></a> **`SM90_Device_Syrk_f64t_f64n_l_tensor_op_f64, 32x32x16_16x16x16`**。A 元素 `double`；A 的存储布局 行主序；C 元素 `double`；C 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllRankKUniversal` 以 `RankK` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/syrk_f64_f64_tensor_op_f64_sm90.cu#L90)

<a id="case-a4f7404705655"></a> **`SM90_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L95)

<a id="case-e8ac20a1a7f3d"></a> **`SM90_Device_Trmm_cf64h_cf64n_cf64t_ls_u_nu_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L95)

<a id="case-4e5e33f737f31"></a> **`SM90_Device_Trmm_cf64n_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L54)

<a id="case-17a5867cb08f6"></a> **`SM90_Device_Trmm_cf64n_cf64n_cf64t_ls_u_nu_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。输出元素 `complex<double>`；累加元素 `complex<double>`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_cf64_cf64_cf64_tensor_op_f64_sm90.cu#L54)

<a id="case-8df2d35921677"></a> **`SM90_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64_f64_f64_tensor_op_f64_sm90.cu#L54)

<a id="case-cc3d9e20c4a99"></a> **`SM90_Device_Trmm_f64n_f64n_f64t_rs_l_nu_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64_f64_f64_tensor_op_f64_sm90.cu#L54)

<a id="case-35a3ec3539612"></a> **`SM90_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/trmm_f64_f64_f64_tensor_op_f64_sm90.cu#L90)

<a id="case-82eb4aa7cdf3e"></a> **`SM90_Device_Trmm_f64t_f64t_f64n_rs_l_nu_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllTrmmUniversal` 以 `Trmm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/trmm_f64_f64_f64_tensor_op_f64_sm90.cu#L90)

<a id="case-110ca6a0ba93b"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f16_n`**。A 元素 `bfloat16_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L72)

<a id="case-95ebfe14552be"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f16_n`**。A 元素 `bfloat16_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L72)

<a id="case-cda6830d94c8d"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f16_t`**。A 元素 `half_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L49)

<a id="case-63b6fa8c62594"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f16_t`**。A 元素 `half_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f16.cu#L49)

<a id="case-a4849b8ea1347"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f32_n`**。A 元素 `tfloat32_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L72)

<a id="case-39e1829d9db1d"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f32_n`**。A 元素 `tfloat32_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L72)

<a id="case-d88bcdf782d8d"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f32_t`**。A 元素 `float`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L49)

<a id="case-a19064b968ea5"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f32_t`**。A 元素 `float`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f32.cu#L49)

<a id="case-3efcef9adbfce"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f8_n`**。A 元素 `float_e5m2_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L72)

<a id="case-532176516d04a"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f8_n`**。A 元素 `float_e5m2_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L72)

<a id="case-6dae0006c8ff9"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f8_t`**。A 元素 `float_e4m3_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L49)

<a id="case-66859f997d461"></a> **`SM90_Structured_Sparse_Gemm_Compressor_Device, f8_t`**。A 元素 `float_e4m3_t`。 测试调用 `testbed.run_auto`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_f8.cu#L49)

<a id="case-2e565a9fe70d1"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L245)

<a id="case-12a98b1b6d921"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L245)

<a id="case-1c1a501037838"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L290)

<a id="case-4405cfd7638d0"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L290)

<a id="case-0c9df3e85b564"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L335)

<a id="case-330074a81ae1a"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L335)

<a id="case-37993005634bb"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L380)

<a id="case-93aa9880cd546"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L380)

<a id="case-abe1a0392e4d6"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L60)

<a id="case-4e7052b5d6810"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L60)

<a id="case-3c6544fcc155d"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L105)

<a id="case-c8985c3dd4425"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L105)

<a id="case-99d09e17ffb41"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L150)

<a id="case-95db8917dbe83"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L150)

<a id="case-74b4296783168"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L195)

<a id="case-bc9137e85de2c"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L195)

<a id="case-9d96cacebdad7"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 128x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L244)

<a id="case-bc860caadecca"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 128x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L244)

<a id="case-5c8a6ecffb25b"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 128x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L289)

<a id="case-c113c5c180f6c"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 128x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L289)

<a id="case-48e4c0cb93ad6"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 128x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L334)

<a id="case-e88ff0dd6171b"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 128x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L334)

<a id="case-88623a0731c31"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 128x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L379)

<a id="case-37a47528d6397"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 128x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L379)

<a id="case-884c610770eb0"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 64x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L105)

<a id="case-46c4221d63ed6"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 64x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L105)

<a id="case-24cff3b404db9"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 64x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L60)

<a id="case-0b040e73ecb88"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 64x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L60)

<a id="case-a66816dcea5a4"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 64x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L150)

<a id="case-3efd5d1676152"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 64x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L150)

<a id="case-1d954f7acad24"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 64x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L195)

<a id="case-f230b02965a5d"></a> **`SM90_device_conv1d_dgrad_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f32, 64x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `float`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/dgrad/sm90_conv1d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f32.cu#L195)

<a id="case-2fa030aafb9f5"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L242)

<a id="case-90f7e384a5798"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L242)

<a id="case-92cc1a9b2fdd7"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L287)

<a id="case-242244e851544"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_1x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L287)

<a id="case-4745527c54b41"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L332)

<a id="case-ee8790c0ae273"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_2x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L332)

<a id="case-0f817e98f69de"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L377)

<a id="case-435212e7e50df"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 128x64x64_2x2x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L377)

<a id="case-259c76969939a"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L57)

<a id="case-5671851929c0d"></a> **`SM90_device_conv1d_fprop_implicitgemm_f16nwc_f16nwc_f32nwc_tensor_op_f16, 64x64x64_1x1x1`**。激活元素 `half_t`；滤波器元素 `half_t`；输出元素 `float`；累加元素 `half_t`；计算元素 `float`。 测试调用 `TestAllConv` 以 `Conv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/fprop/sm90_conv1d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L57)

[返回SM90 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-00fc76ec7)
