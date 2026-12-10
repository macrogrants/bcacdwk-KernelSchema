# SM90 gemm · 测试定义要求哪些输入（3）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-f131505a625f8"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x128_2x4x1_fp8_fast_accum`**。A 元素 `float_e4m3_t`；A 的存储布局 行主序；B 元素 `float_e4m3_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`；cluster 的 M/N/K 2×4×1；epilogue 调度 `epilogue::TmaWarpSpecializedCooperative`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAllBiasElementwise` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L506)

<a id="case-e8a22598bb707"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x128_2x4x1_fp8_fast_accum`**。A 元素 `float_e4m3_t`；A 的存储布局 行主序；B 元素 `float_e4m3_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`；cluster 的 M/N/K 2×4×1；epilogue 调度 `epilogue::TmaWarpSpecializedCooperative`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAllBiasElementwise` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L506)

<a id="case-63444d5c0e169"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x128_4x1x1`**。A 元素 `float_e4m3_t`；A 的存储布局 行主序；B 元素 `float_e4m3_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`；cluster 的 M/N/K 4×1×1；epilogue 调度 `epilogue::TmaWarpSpecializedCooperative`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAllBiasElementwise` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L406)

<a id="case-f2055e7f7de6a"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x128_4x1x1`**。A 元素 `float_e4m3_t`；A 的存储布局 行主序；B 元素 `float_e4m3_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；累加元素 `float`；cluster 的 M/N/K 4×1×1；epilogue 调度 `epilogue::TmaWarpSpecializedCooperative`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAllBiasElementwise` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cooperative_stream_k.cu#L406)

<a id="case-b4ab7573cab7c"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 128x112x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L590)

<a id="case-3c20b05a1a8f7"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 128x112x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L590)

<a id="case-419bf79cf35cc"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 128x56x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L554)

<a id="case-5a80a44f69ba0"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 128x56x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L554)

<a id="case-7342706e35fe6"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 64x128x128_tma_epilogue`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L445)

<a id="case-4fb6cb3ce0c96"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 64x128x128_tma_epilogue`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L445)

<a id="case-4d71f30882d45"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 64x128x128_tma_epilogue`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L445)

<a id="case-366acd461f14a"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 64x128x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L517)

<a id="case-e6d47d0fc029e"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 64x128x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L517)

<a id="case-22f21eba16396"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32, 64x128x128_tma_epilogue_fp8_fast_accum`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L517)

<a id="case-2377b0269d0cb"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32_cooperative_epilogue, 128x128x128_1x2x1_ScaledLinCombPerRowBiasEltActAmaxAux`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×2×1；epilogue 调度 `epilogue::TmaWarpSpecializedCooperative`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L133)

<a id="case-b68020e8082a4"></a> **`SM90_Device_Gemm_e4m3t_e4m3n_f32t_tensor_op_gmma_f32_cooperative_epilogue, 128x128x128_1x2x1_ScaledLinCombPerRowBiasEltActAmaxAux`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×2×1；epilogue 调度 `epilogue::TmaWarpSpecializedCooperative`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_f32_cluster_warpspecialized_cooperative_evt.cu#L133)

<a id="case-7861c93bfb040"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_bf16n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L234)

<a id="case-5a58b99c283ab"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_bf16n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L234)

<a id="case-005418ebb0ccf"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L152)

<a id="case-fbf297db5c398"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L152)

<a id="case-bd23fe52a8d9b"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32, 64x128x128_aux_tensor_f16_bias_f16`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1008)

<a id="case-5c4733eb7a31a"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32, 64x128x128_aux_tensor_f16_bias_f16`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1008)

<a id="case-40f992db75020"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32, 64x128x128_aux_tensor_f16_bias_f16_relu`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1108)

<a id="case-93c3f67beb845"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32, 64x128x128_aux_tensor_f16_bias_f16_relu`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1108)

<a id="case-cae02f1bacb2f"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32, 64x128x128_aux_tensor_f16_relu`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1060)

<a id="case-c45c570f82cc2"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e4m3n_tensor_op_gmma_f32, 64x128x128_aux_tensor_f16_relu`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L1060)

<a id="case-06d6028ccba8e"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e5m2n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L461)

<a id="case-cc248454d2a3e"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_e5m2n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L461)

<a id="case-996f46b598b4c"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_f32n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L190)

<a id="case-5a3095a53fae9"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_f32n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L190)

<a id="case-af26ce138e7ad"></a> **`SM90_Device_Gemm_e4m3t_e5m2n_f32n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L190)

<a id="case-04359d1b2188c"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L191)

<a id="case-68d76a1c4c789"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_bf16n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_bf16_tensor_op_fp32.cu#L191)

<a id="case-97a29b793acea"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_e4m3n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L109)

<a id="case-f278347def452"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_e4m3n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L109)

<a id="case-db752812ac7db"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_e5m2n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L418)

<a id="case-216cbebe817bd"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_e5m2n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32.cu#L418)

<a id="case-8390871770bdf"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_f32n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L147)

<a id="case-2e96415ecc8da"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_f32n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L147)

<a id="case-f456ab7237771"></a> **`SM90_Device_Gemm_e5m2t_e4m3n_f32n_tensor_op_gmma_f32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllBiasElementwise` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f32_tensor_op_fp32.cu#L147)

<a id="case-36faa78ab3df2"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L328)

<a id="case-49f72d036aefc"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L328)

<a id="case-22c6252fef473"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L473)

<a id="case-b1dd075aeee78"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L473)

<a id="case-5237685ac19c4"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L473)

<a id="case-bed36f1731435"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L473)

<a id="case-0d8cb9b5a9256"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L473)

<a id="case-29b6e03d786b9"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align2_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L473)

<a id="case-03fc898cf4f0b"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L291)

<a id="case-6902e01d13a63"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32.cu#L291)

<a id="case-05526072a62a2"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L436)

<a id="case-26d55d322d568"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L436)

<a id="case-1bb9d17bc73a6"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L436)

<a id="case-165d5f6be18b9"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L436)

<a id="case-bb94dc931f469"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L436)

<a id="case-c8107c928c58e"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align4_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L436)

<a id="case-2b0ac88b0543a"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L399)

<a id="case-f850f9848d8e6"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized.cu#L399)

<a id="case-140a9daf32b7c"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L399)

<a id="case-93359b034c8fb"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_cooperative, 128x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_cooperative.cu#L399)

<a id="case-19395e5a5c095"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L399)

<a id="case-4d46610199034"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_align8_tensor_op_gmma_f32_warpspecialized_pingpong, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_alignx_tensor_op_f32_warpspecialized_pingpong.cu#L399)

<a id="case-b8573ba844992"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f16, 128x128x32`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L847)

<a id="case-35a31b44d38e6"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f16, 128x128x32`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L847)

<a id="case-b1ae6d41de285"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f16, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L812)

<a id="case-7903920ac55ee"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f16, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L812)

<a id="case-8854897168c1a"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f16, 64x64x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L882)

<a id="case-cc46144a3ee08"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f16, 64x64x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L882)

<a id="case-aa13b456d04a1"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f32, 128x128x32`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L417)

<a id="case-bd47fe5438c99"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f32, 128x128x32`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L417)

<a id="case-6372bc09aba3d"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L382)

<a id="case-51197b917e095"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f32, 64x128x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L382)

<a id="case-31e148821dd13"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f32, 64x64x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L452)

<a id="case-f2fc5a493f4fd"></a> **`SM90_Device_Gemm_f16n_f16n_f16n_tensor_op_gmma_f32, 64x64x64`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op.cu#L452)

<a id="case-780e2a85fb16e"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 1×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L579)

<a id="case-b067e4713c548"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 1×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L579)

<a id="case-d4af749d506dd"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 4×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L419)

<a id="case-c142c693743c7"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative, 128x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 4×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L419)

<a id="case-84c3e361efce7"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative, 256x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L260)

<a id="case-85c3eb846448b"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative, 256x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L260)

<a id="case-bec6234ad4d25"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative, 256x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L739)

<a id="case-e66bffd0276bc"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative, 256x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized_cooperative.cu#L739)

<a id="case-e67790d71c21b"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 1×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L606)

<a id="case-0ad64da139775"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 1×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L606)

<a id="case-28b4999491b05"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 4×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L438)

<a id="case-7377d21f314bb"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 128x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 4×1×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L438)

<a id="case-b4e1aa8e94fd2"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L271)

<a id="case-28c80ebb1d10f"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 1×2×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L271)

<a id="case-5067f3f23f0eb"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L774)

<a id="case-738e1e4dc5c01"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_cooperative_stream_k, 256x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序；cluster 的 M/N/K 2×4×1。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cooperative_stream_k.cu#L774)

<a id="case-7a989b4fc3398"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L476)

<a id="case-407cc0de924d6"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L476)

<a id="case-0056001cc200b"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L173)

<a id="case-a5335bfe7f7fd"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x2x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L173)

<a id="case-8ffc7df34be0d"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L628)

<a id="case-36278f996dabe"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L628)

<a id="case-fe6a9bb54a74a"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L324)

<a id="case-0be52a1aa6083"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_4x1x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L324)

<a id="case-a545ac82794b1"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L476)

<a id="case-ccd391a25cb46"></a> **`SM90_Device_Gemm_f16n_f16n_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_1x4x1`**。A 的存储布局 列主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L476)

[返回SM90 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-00fc76ec7)
