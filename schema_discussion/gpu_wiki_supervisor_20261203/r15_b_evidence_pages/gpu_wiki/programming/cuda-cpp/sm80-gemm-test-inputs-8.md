# SM80 gemm · 测试定义要求哪些输入（8）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-1e03b16521854"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L179)

<a id="case-e366b9e2211fc"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32, 64x64x64_32x32x64`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f16t_f16t_f32t_tensor_op_f32_sm80.cu#L179)

<a id="case-00e26cda1bcaa"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32_3x, 128x128x32_64x64x32`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f16_f16_f32_tensor_op_f32.cu#L116)

<a id="case-821222beb935d"></a> **`SM80_Device_Gemm_f16t_f16t_f32t_tensor_op_f32_3x, 128x128x32_64x64x32`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f16_f16_f32_tensor_op_f32.cu#L116)

<a id="case-be2a08b73002f"></a> **`SM80_Device_Gemm_f32an_f32at_f32at_simt_f32, 128x128x8_32x64x1`**。元素类型 `float`；A 的存储布局 `layout::AffineRank2ColumnMajor`；B 的存储布局 `layout::AffineRank2RowMajor`；C 的存储布局 `layout::AffineRankN<2>`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化，实参 `stride_factor_A, stride_factor_B, stride_factor_C`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L139)

<a id="case-9287e23264ffb"></a> **`SM80_Device_Gemm_f32an_f32at_f32at_simt_f32, 128x128x8_32x64x1`**。元素类型 `float`；A 的存储布局 `layout::AffineRank2ColumnMajor`；B 的存储布局 `layout::AffineRank2RowMajor`；C 的存储布局 `layout::AffineRankN<2>`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化，实参 `stride_factor_A, stride_factor_B, stride_factor_C`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L139)

<a id="case-c6047670ec087"></a> **`SM80_Device_Gemm_f32at_f32an_f32t_simt_f32, 128x128x8_32x64x1`**。元素类型 `float`；A 的存储布局 `layout::AffineRank2RowMajor`；B 的存储布局 `layout::AffineRank2ColumnMajor`；C 的存储布局 行主序。 测试调用 `TestAllGemm` 以 `Gemm` 实例化，实参 `stride_factor_A, stride_factor_B, stride_factor_C`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L140)

<a id="case-78d51ab24f1e6"></a> **`SM80_Device_Gemm_f32at_f32an_f32t_simt_f32, 128x128x8_32x64x1`**。元素类型 `float`；A 的存储布局 `layout::AffineRank2RowMajor`；B 的存储布局 `layout::AffineRank2ColumnMajor`；C 的存储布局 行主序。 测试调用 `TestAllGemm` 以 `Gemm` 实例化，实参 `stride_factor_A, stride_factor_B, stride_factor_C`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L140)

<a id="case-d2236c044de04"></a> **`SM80_Device_Gemm_f32n_f32n_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L54)

<a id="case-b8ca95b899c57"></a> **`SM80_Device_Gemm_f32n_f32n_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L54)

<a id="case-45c24cef16e29"></a> **`SM80_Device_Gemm_f32n_f32n_f32t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sm80.cu#L55)

<a id="case-a3dde62f4643e"></a> **`SM80_Device_Gemm_f32n_f32n_f32t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_f32_sm80.cu#L55)

<a id="case-fe8cee82d114d"></a> **`SM80_Device_Gemm_f32n_f32t_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L74)

<a id="case-87a78bd8f4ef8"></a> **`SM80_Device_Gemm_f32n_f32t_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L74)

<a id="case-431b2983ded4a"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 128x128x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L110)

<a id="case-c59bc72819b69"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 128x128x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L110)

<a id="case-86e5ca50105c4"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 128x128x8_64x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L235)

<a id="case-8a0b4e06f8176"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 128x128x8_64x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L235)

<a id="case-27b729d405f92"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 128x256x8_64x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L264)

<a id="case-c86f40e3daf58"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 128x256x8_64x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L264)

<a id="case-1e1100120db73"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 128x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L205)

<a id="case-6f990dd035eeb"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 128x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L205)

<a id="case-13173b4114ba9"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 32x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L52)

<a id="case-0101567c14f75"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 32x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L52)

<a id="case-0da5e620cf260"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 64x128x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L176)

<a id="case-06d797971a109"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 64x128x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L176)

<a id="case-08998b48170d8"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 64x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L81)

<a id="case-a0b250173d841"></a> **`SM80_Device_Gemm_f32n_f32t_f32t_simt_f32, 64x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_nt_sm80.cu#L81)

<a id="case-9e8aa84144970"></a> **`SM80_Device_Gemm_f32t_f32n_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L95)

<a id="case-1d8365fa72a2b"></a> **`SM80_Device_Gemm_f32t_f32n_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L95)

<a id="case-5d4de886f5e02"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 128x128x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L111)

<a id="case-be6cc27490a75"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 128x128x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L111)

<a id="case-ac97fe8f2f7f8"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 128x128x8_64x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L234)

<a id="case-a66db87800dc4"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 128x128x8_64x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L234)

<a id="case-f8146e5ee25c6"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 128x256x8_64x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L263)

<a id="case-bfcdb954661ea"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 128x256x8_64x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L263)

<a id="case-b6a0b94c9c339"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 128x64x8_64x32x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L205)

<a id="case-9451d1c83d775"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 128x64x8_64x32x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L205)

<a id="case-26b733d7c4a76"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 32x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L53)

<a id="case-af7912f8cb922"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 32x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L53)

<a id="case-dfe5d467c8221"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 64x128x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L176)

<a id="case-888c569d83750"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 64x128x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L176)

<a id="case-9aad90c1f596a"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 64x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L82)

<a id="case-6a1db06dd8777"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_simt_f32, 64x64x8_32x64x1`**。元素类型 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/simt_sgemm_tn_sm80.cu#L82)

<a id="case-291540e13e956"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_tensor_op_bf16_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_bf16_f32_sm80.cu#L56)

<a id="case-bd4e17c880358"></a> **`SM80_Device_Gemm_f32t_f32n_f32t_tensor_op_bf16_f32, 128x128x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f32n_f32n_f32t_tensor_op_bf16_f32_sm80.cu#L56)

<a id="case-cc415f83e2519"></a> **`SM80_Device_Gemm_f32t_f32t_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L116)

<a id="case-329318ea5ec5a"></a> **`SM80_Device_Gemm_f32t_f32t_f32n_simt_f32, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f32_f32_f32_simt.cu#L116)

<a id="case-7ce27c8072908"></a> **`SM80_Device_Gemm_f64an_f64at_f64at_tensor_op_f64, 128x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`；A 的存储布局 `layout::AffineRank2ColumnMajor`；B 的存储布局 `layout::AffineRank2RowMajor`；C 的存储布局 `layout::AffineRankN<2>`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化，实参 `stride_factor_A, stride_factor_B, stride_factor_C`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L217)

<a id="case-a4cc8491e5a2a"></a> **`SM80_Device_Gemm_f64an_f64at_f64at_tensor_op_f64, 128x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`；A 的存储布局 `layout::AffineRank2ColumnMajor`；B 的存储布局 `layout::AffineRank2RowMajor`；C 的存储布局 `layout::AffineRankN<2>`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化，实参 `stride_factor_A, stride_factor_B, stride_factor_C`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L217)

<a id="case-dd9ec461be7e9"></a> **`SM80_Device_Gemm_f64at_f64an_f64at_tensor_op_f64, 128x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`；A 的存储布局 `layout::AffineRank2RowMajor`；B 的存储布局 `layout::AffineRank2ColumnMajor`；C 的存储布局 `layout::AffineRankN<2>`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化，实参 `stride_factor_A, stride_factor_B, stride_factor_C`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L218)

<a id="case-73269f1053cb2"></a> **`SM80_Device_Gemm_f64at_f64an_f64at_tensor_op_f64, 128x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`；A 的存储布局 `layout::AffineRank2RowMajor`；B 的存储布局 `layout::AffineRank2ColumnMajor`；C 的存储布局 `layout::AffineRankN<2>`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化，实参 `stride_factor_A, stride_factor_B, stride_factor_C`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L218)

<a id="case-08df5adfb1874"></a> **`SM80_Device_Gemm_f64n_f64n_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L54)

<a id="case-be4c5d5ea2db4"></a> **`SM80_Device_Gemm_f64n_f64n_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L54)

<a id="case-7b7b36cb49b08"></a> **`SM80_Device_Gemm_f64n_f64t_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L73)

<a id="case-6b7c8cc7c4d35"></a> **`SM80_Device_Gemm_f64n_f64t_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L73)

<a id="case-eb8ddab9383f6"></a> **`SM80_Device_Gemm_f64n_f64t_f64n_tensor_op_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L56)

<a id="case-afe4a7fe2c898"></a> **`SM80_Device_Gemm_f64n_f64t_f64n_tensor_op_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L56)

<a id="case-1239e401e52ed"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 128x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L184)

<a id="case-8d2571c1327c5"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 128x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L184)

<a id="case-cdfe70aed12ca"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 128x64x16_64x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L118)

<a id="case-2e03da125aa7f"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 128x64x16_64x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L118)

<a id="case-5692a26a27d65"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L52)

<a id="case-5f9438f1a3fe9"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L52)

<a id="case-96c946bdb8c74"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 64x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L151)

<a id="case-cfc0c8ec36efc"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 64x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L151)

<a id="case-1d37baa790265"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L85)

<a id="case-cfe3e9808f780"></a> **`SM80_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm80.cu#L85)

<a id="case-c228a9ead37b3"></a> **`SM80_Device_Gemm_f64t_f64n_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L94)

<a id="case-8cc6133131d9b"></a> **`SM80_Device_Gemm_f64t_f64n_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L94)

<a id="case-3d085b55c7ecd"></a> **`SM80_Device_Gemm_f64t_f64n_f64n_tensor_op_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L77)

<a id="case-fb27c3171e707"></a> **`SM80_Device_Gemm_f64t_f64n_f64n_tensor_op_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_tensor_op_f64.cu#L77)

<a id="case-cc62b6f11a517"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 128x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L185)

<a id="case-13f3c17de1dd6"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 128x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L185)

<a id="case-5b9d2485dfc0f"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 128x64x16_64x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L152)

<a id="case-7de8f26620783"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 128x64x16_64x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L152)

<a id="case-d362748e4251d"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L53)

<a id="case-5d4f9f2e6c95f"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 32x32x16_16x16x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L53)

<a id="case-c5301cdc96bc1"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 64x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L119)

<a id="case-15dfb476042d4"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 64x128x16_32x64x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L119)

<a id="case-36e2b846bda52"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L86)

<a id="case-c80e347660321"></a> **`SM80_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 64x64x16_32x32x16`**。输出元素 `double`；累加元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm80.cu#L86)

<a id="case-8fbe4298df9c9"></a> **`SM80_Device_Gemm_f64t_f64t_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L115)

<a id="case-b6b9ad4b4b27c"></a> **`SM80_Device_Gemm_f64t_f64t_f64n_simt_f64, 128x128x64_64x64x64`**。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_f64_f64_f64_simt.cu#L115)

<a id="case-3c1640f160b04"></a> **`SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32, 128x128x128_64x64x128`**。输出元素 `int4b_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L95)

<a id="case-7cc6eebf11e00"></a> **`SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32, 128x128x128_64x64x128`**。输出元素 `int4b_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L95)

<a id="case-ec7fd7fc62adc"></a> **`SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32, 128x256x128_64x64x128`**。输出元素 `int4b_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L175)

<a id="case-d8dc75473e283"></a> **`SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32, 128x256x128_64x64x128`**。输出元素 `int4b_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L175)

<a id="case-aa9c721b6bf5d"></a> **`SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32, 256x128x128_64x64x128`**。输出元素 `int4b_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L135)

<a id="case-0dd8c782c0b2e"></a> **`SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32, 256x128x128_64x64x128`**。输出元素 `int4b_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L135)

<a id="case-7bc397b1bfd46"></a> **`SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32, 64x128x128_32x64x128`**。输出元素 `int4b_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L55)

<a id="case-915a2d2e2f16c"></a> **`SM80_Device_Gemm_s4n_s4t_s4n_tensor_op_s32, 64x128x128_32x64x128`**。输出元素 `int4b_t`；累加元素 `int32_t`；计算元素 `float`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4n_s4t_s4n_tensor_op_s32_sm80.cu#L55)

<a id="case-165db48d84d6d"></a> **`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x128x128_64x64x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L244)

<a id="case-5bd0c69a42433"></a> **`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x128x128_64x64x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L244)

<a id="case-76ad862994252"></a> **`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x128x256_64x64x256`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L91)

<a id="case-a5477ad0e7cae"></a> **`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x128x256_64x64x256`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L91)

<a id="case-e18892e34d264"></a> **`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x256x128_64x64x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L206)

<a id="case-60d1d24c78ad8"></a> **`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x256x128_64x64x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L206)

<a id="case-a72ad14c0e4ec"></a> **`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x256x256_64x64x256`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L53)

<a id="case-6b4aef75694d0"></a> **`SM80_Device_Gemm_s4t_s4n_s32n_tensor_op_s32, 128x256x256_64x64x256`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_s4t_s4n_s32n_tensor_op_s32_sm80.cu#L53)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-9bfcbc220)
