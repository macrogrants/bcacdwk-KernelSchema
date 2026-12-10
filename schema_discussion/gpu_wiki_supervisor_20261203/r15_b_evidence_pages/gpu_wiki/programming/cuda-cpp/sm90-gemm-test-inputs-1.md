# SM90 gemm · 测试定义要求哪些输入（1）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-e4e9c7125c1e6"></a> **`SM90_Device_Gemm_bf16n_bf16n_bf16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L171)

<a id="case-7b31eb4516318"></a> **`SM90_Device_Gemm_bf16n_bf16n_bf16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L171)

<a id="case-87859e58b0a07"></a> **`SM90_Device_Gemm_bf16n_bf16t_bf16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L134)

<a id="case-38b243c82bedb"></a> **`SM90_Device_Gemm_bf16n_bf16t_bf16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L134)

<a id="case-5b5fcf0c2417b"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L98)

<a id="case-d05af6872d322"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L98)

<a id="case-f485a891bbf44"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L135)

<a id="case-356f6ec16c7a8"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L135)

<a id="case-3209f3f43fe00"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L135)

<a id="case-8bb2b024b4534"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L135)

<a id="case-a857a30df710e"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L135)

<a id="case-ea502103ab065"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L135)

<a id="case-c89fd2df7b6a4"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L61)

<a id="case-ecbe329918da6"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32.cu#L61)

<a id="case-943b615f952e4"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L98)

<a id="case-63922758ce8c1"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L98)

<a id="case-f55cdfaecd1da"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L98)

<a id="case-d8360f929ed65"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L98)

<a id="case-6153238eb2ca3"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L98)

<a id="case-302abb60b0a46"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L98)

<a id="case-eb39d35a78318"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L61)

<a id="case-0a352d5662575"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized.cu#L61)

<a id="case-e9ebd534e20b0"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L61)

<a id="case-b3165b287dd7e"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L61)

<a id="case-1c9e83eee4e67"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L61)

<a id="case-06036a4096fc3"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L61)

<a id="case-61dc032d680b8"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L97)

<a id="case-e1034e21ff829"></a> **`SM90_Device_Gemm_bf16t_bf16n_bf16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L97)

<a id="case-e6f1d68ff34fb"></a> **`SM90_Device_Gemm_bf16t_bf16t_bf16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L60)

<a id="case-7aa2c1e6c4203"></a> **`SM90_Device_Gemm_bf16t_bf16t_bf16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_bf16_bf16_bf16_tensor_op_f32.cu#L60)

<a id="case-755c895a770fd"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 32x32x16_16x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L56)

<a id="case-7a5e764cfc786"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 32x32x16_16x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L56)

<a id="case-dc12e069640b6"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 32x32x8_16x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L88)

<a id="case-58a96ce8140da"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 32x32x8_16x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L88)

<a id="case-5232fad61053c"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 64x64x16_16x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L120)

<a id="case-745952458cb2b"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 64x64x16_16x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L120)

<a id="case-beea707c71d08"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 64x64x16_32x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L184)

<a id="case-3f04f81a794ce"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 64x64x16_32x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L184)

<a id="case-ab64f955e4c3c"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 64x64x8_16x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L152)

<a id="case-223f6c0d0f283"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 64x64x8_16x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L152)

<a id="case-4c8eeaf58867f"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 64x64x8_32x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L217)

<a id="case-c5ebd4d75548e"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64, 64x64x8_32x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_sm90.cu#L217)

<a id="case-61b03a5bbdbda"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L56)

<a id="case-301f94c8f46e0"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L56)

<a id="case-174a0b1a0fde5"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian, 32x32x8_16x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L90)

<a id="case-c15aa3ec36124"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian, 32x32x8_16x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L90)

<a id="case-cb0bf5a3add4a"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian, 64x64x16_16x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L125)

<a id="case-fdf7d30d15e69"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian, 64x64x16_16x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L125)

<a id="case-535674374e2dd"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian, 64x64x8_16x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L160)

<a id="case-85cb119144767"></a> **`SM90_Device_Gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian, 64x64x8_16x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64n_cf64t_cf64t_tensor_op_f64_gaussian_sm90.cu#L160)

<a id="case-096267b09e139"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 128x64x16_32x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L269)

<a id="case-87e617a7429cd"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 128x64x16_32x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L269)

<a id="case-6f4c2f8fa1951"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 128x64x8_32x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L146)

<a id="case-b1692f84e5f6e"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 128x64x8_32x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L146)

<a id="case-7cb0bd1aedd1a"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 32x32x16_16x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L179)

<a id="case-309622e96345d"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 32x32x16_16x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L179)

<a id="case-9653e2029a031"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 32x32x8_16x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L56)

<a id="case-13fb71fa94600"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 32x32x8_16x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L56)

<a id="case-e63fe7777c647"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 64x128x16_32x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L239)

<a id="case-cc3331da9398f"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 64x128x16_32x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L239)

<a id="case-ae14d62ec0b3e"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 64x128x8_32x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L116)

<a id="case-411640c069f84"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 64x128x8_32x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L116)

<a id="case-4b93107eff88a"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 64x64x16_32x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L209)

<a id="case-a8eda7183b3b2"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 64x64x16_32x32x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L209)

<a id="case-c3dc805039efb"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 64x64x8_32x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L86)

<a id="case-ec3aa76cf4a67"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64, 64x64x8_32x32x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_sm90.cu#L86)

<a id="case-e604988da2c30"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L124)

<a id="case-ebc6ad4b2ad1e"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian, 32x32x16_16x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L124)

<a id="case-0af21d0d94072"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian, 32x32x8_16x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L56)

<a id="case-c2915a7c510a4"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian, 32x32x8_16x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L56)

<a id="case-bbe4d837a9ec1"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian, 64x64x16_32x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L157)

<a id="case-fccb0c2bd133a"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian, 64x64x16_32x16x16`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L157)

<a id="case-fed8789ef30d7"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian, 64x64x8_32x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L89)

<a id="case-f54fe8c6008aa"></a> **`SM90_Device_Gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian, 64x64x8_32x16x8`**。元素类型 `complex<double>`。 测试调用 `TestAllGemmComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_cf64t_cf64n_cf64t_tensor_op_f64_gaussian_sm90.cu#L89)

<a id="case-98040d992662d"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L61)

<a id="case-0cf52d22204a9"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L61)

<a id="case-5c8ca28f744dd"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_1x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L321)

<a id="case-66a55884fbcb8"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_1x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L321)

<a id="case-9add52327a55b"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_2x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L278)

<a id="case-95c19b2e9c432"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_2x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L278)

<a id="case-be4807d96db63"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_2x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L408)

<a id="case-df789f39314bf"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_2x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L408)

<a id="case-f5c877e704bdd"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_4x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L365)

<a id="case-87077ad3c053e"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_4x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L365)

<a id="case-ffdd1d7adab7c"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_bias_bf16_relu`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L148)

<a id="case-90c4ef84c8d7e"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_bias_bf16_relu`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L148)

<a id="case-6a1dd8d5e816f"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_relu`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L104)

<a id="case-c8b191bbd4f72"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_relu`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L104)

<a id="case-dca1daf4e022c"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_tma_epilogue`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L451)

<a id="case-7fcf9dbb3c051"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128_tma_epilogue`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L451)

<a id="case-46e8a4fd1503f"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32_epilogue, 64x128x128_4x1x1_ScaledLinCombPerRowBiasEltActAmaxAux`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L133)

<a id="case-588694aa6aca5"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16n_tensor_op_gmma_f32_epilogue, 64x128x128_4x1x1_ScaledLinCombPerRowBiasEltActAmaxAux`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L133)

<a id="case-c8ac6709efaac"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16t_tensor_op_gmma_f32, 64x128x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L487)

<a id="case-36d7919cef41b"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16t_tensor_op_gmma_f32, 64x128x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L487)

<a id="case-2ceb879eebc96"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16t_tensor_op_gmma_f32_epilogue, 64x128x128_ScaledLinCombPerRowBiasEltAct`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×1×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L69)

<a id="case-540d11f33960a"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_bf16t_tensor_op_gmma_f32_epilogue, 64x128x128_ScaledLinCombPerRowBiasEltAct`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×1×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32_evt.cu#L69)

<a id="case-73b668f12717e"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L66)

<a id="case-86201017645ad"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L66)

<a id="case-679f08215fedb"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32, 64x128x128_1x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L240)

<a id="case-31dcbc64884ea"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_e4m3n_tensor_op_gmma_f32, 64x128x128_1x4x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L240)

[返回SM90 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-00fc76ec7)
