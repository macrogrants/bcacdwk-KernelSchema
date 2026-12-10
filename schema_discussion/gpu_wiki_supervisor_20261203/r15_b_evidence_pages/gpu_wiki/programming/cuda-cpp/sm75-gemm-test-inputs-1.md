# SM75 gemm · 测试定义要求哪些输入（1）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-b4530192a35c4"></a> **`SM70_Device_GemmWithBroadcast_GELU_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。 测试调用 `TestAllGemmWithBroadcast` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_broadcast_f16n_f16n_f16n_tensorop_f32_sm75.cu#L139)

<a id="case-5a1b053027d4f"></a> **`SM70_Device_GemmWithBroadcast_GELU_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。 测试调用 `TestAllGemmWithBroadcast` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_broadcast_f16n_f16n_f16n_tensorop_f32_sm75.cu#L139)

<a id="case-9c8153c66478a"></a> **`SM70_Device_GemmWithBroadcast_RELU_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationBiasRelu< half_t, float, float, half_t, 8, true >`。 测试调用 `TestAllGemmWithBroadcast` 以 `Gemm, GemmWithBiasReluReferenceOp<Gemm>` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_broadcast_f16n_f16n_f16n_tensorop_f32_sm75.cu#L211)

<a id="case-4458d7fdf1dcf"></a> **`SM70_Device_GemmWithBroadcast_RELU_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationBiasRelu< half_t, float, float, half_t, 8, true >`。 测试调用 `TestAllGemmWithBroadcast` 以 `Gemm, GemmWithBiasReluReferenceOp<Gemm>` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_broadcast_f16n_f16n_f16n_tensorop_f32_sm75.cu#L211)

<a id="case-7c6448cebdc76"></a> **`SM70_Device_GemmWithReduction_dReLU_bGrad_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L167)

<a id="case-25eecb448c491"></a> **`SM70_Device_GemmWithReduction_dReLU_bGrad_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L167)

<a id="case-a0d1d5c75c6bf"></a> **`SM70_Device_GemmWithReduction_dReLU_bGrad_f16n_f16n_f16n_tensor_op_f32, 256x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L213)

<a id="case-e25aaf6ed4d7e"></a> **`SM70_Device_GemmWithReduction_dReLU_bGrad_f16n_f16n_f16n_tensor_op_f32, 256x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L213)

<a id="case-1aecbf9d0761e"></a> **`SM70_Device_GemmWithReduction_dReLU_conditional_bits_bGrad_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDReluConditionalBits< float, float, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L340)

<a id="case-3c74d3c555201"></a> **`SM70_Device_GemmWithReduction_dReLU_conditional_bits_bGrad_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDReluConditionalBits< float, float, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L340)

<a id="case-4f11444dab96d"></a> **`SM75_Device_GemmPlanarComplex_f16c_f16h_f32n_tensor_op_f32_1688, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L214)

<a id="case-ccacfa70fcc40"></a> **`SM75_Device_GemmPlanarComplex_f16c_f16h_f32n_tensor_op_f32_1688, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L214)

<a id="case-f7f0fb0b2c5ce"></a> **`SM75_Device_GemmPlanarComplex_f16h_f16c_f32n_tensor_op_f32_1688, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L128)

<a id="case-24b1d1a6e9739"></a> **`SM75_Device_GemmPlanarComplex_f16h_f16c_f32n_tensor_op_f32_1688, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L128)

<a id="case-02bccea011ae2"></a> **`SM75_Device_GemmPlanarComplex_f16n_f16t_f32n_tensor_op_f32_1688, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L171)

<a id="case-6a18120fcb7fe"></a> **`SM75_Device_GemmPlanarComplex_f16n_f16t_f32n_tensor_op_f32_1688, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L171)

<a id="case-c64f38f541182"></a> **`SM75_Device_GemmPlanarComplex_f16t_f16n_f32n_tensor_op_f32_1688, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L85)

<a id="case-5cbfc75d48f77"></a> **`SM75_Device_GemmPlanarComplex_f16t_f16n_f32n_tensor_op_f32_1688, 64x64x32_32x32x32`**。 测试调用 `TestAllGemmPlanarComplex` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_planar_complex_f16_f16_f32_tensor_op_sm75.cu#L85)

<a id="case-96eb3d90d53ff"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f16n_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L171)

<a id="case-3f094410bbaea"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f16n_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L171)

<a id="case-acd87083683c8"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f16n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L125)

<a id="case-000659680ac3d"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f16n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L125)

<a id="case-6adccfe24359b"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f16t_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L148)

<a id="case-99080c451b2c2"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f16t_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L148)

<a id="case-5b3cfaf5cb207"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f16t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L102)

<a id="case-aeb99e564bf4f"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f16t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L102)

<a id="case-0a74417de9db3"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f32n_tensor_op_f32, 64x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L79)

<a id="case-17b1bfd1cf1b3"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f32n_tensor_op_f32, 64x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L79)

<a id="case-76727a70aac52"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f32t_tensor_op_f32, 64x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L56)

<a id="case-20cd5dc7b257c"></a> **`SM75_Device_GemmSplitKParallel_f16n_f16t_f32t_tensor_op_f32, 64x64x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L56)

<a id="case-17514a08aa7b4"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f16n_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L311)

<a id="case-04ca6ec558e16"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f16n_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L311)

<a id="case-aaaf521a49736"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f16n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L265)

<a id="case-57bff81a9380a"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f16n_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L265)

<a id="case-b7540f0d84a17"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f16t_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L288)

<a id="case-6409d131aefff"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f16t_tensor_op_f16, 64x128x32_32x64x32`**。输出元素 `half_t`；累加元素 `half_t`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L288)

<a id="case-3d7edbb20099d"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f16t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L242)

<a id="case-4a57fa3242ef5"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f16t_tensor_op_f32, 128x128x32_64x64x32`**。输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L242)

<a id="case-b650bf06b132b"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f32n_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L219)

<a id="case-abe34b04f18d6"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f32n_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L219)

<a id="case-d0a84bc4cc637"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f32t_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L196)

<a id="case-1c55e0d1c8caf"></a> **`SM75_Device_GemmSplitKParallel_f16t_f16n_f32t_tensor_op_f32, 128x256x32_64x64x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmSplitK` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_tensor_op_sm75.cu#L196)

<a id="case-cac84de82c77e"></a> **`SM75_Device_GemmSplitKSerial_f16n_f16n_f16t_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `half_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm, false` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_splitk_serial_tensor_op_sm75.cu#L55)

<a id="case-27565f3673859"></a> **`SM75_Device_GemmSplitKSerial_f16n_f16n_f16t_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `half_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm, false` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_splitk_serial_tensor_op_sm75.cu#L55)

<a id="case-a4623bafd9720"></a> **`SM75_Device_GemmSplitKSerial_f16n_f16n_f16t_tensor_op_f32, 128x256x32_64x64x32`**。A 元素 `half_t`；B 元素 `half_t`；输出元素 `half_t`；累加元素 `float`。 测试调用 `TestAllGemm` 以 `Gemm, true` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/gemm/device/gemm_splitk_serial_tensor_op_sm75.cu#L55)

<a id="case-1cdc693093dee"></a> **`SM75_Device_GemmUniversal_f16n_f16t_f32n_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75.cu#L58)

<a id="case-8fbda9fc54752"></a> **`SM75_Device_GemmUniversal_f16n_f16t_f32n_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75.cu#L58)

<a id="case-01b6b7e2373c1"></a> **`SM75_Device_GemmUniversal_f16n_f16t_f32n_tensor_op_f32, 64x64x32_32x32x32_updated_batch_count`**。输出元素 `float`；累加元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75.cu#L83)

<a id="case-256c33590590b"></a> **`SM75_Device_GemmUniversal_f16n_f16t_f32n_tensor_op_f32, 64x64x32_32x32x32_updated_batch_count`**。输出元素 `float`；累加元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16n_f16t_f32n_tensor_op_f32_sm75.cu#L83)

<a id="case-669e72f5f0917"></a> **`SM75_Device_GemmUniversal_f16n_f16t_f32t_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16n_f16t_f32t_tensor_op_f32_sm75.cu#L58)

<a id="case-270ef796c3d3a"></a> **`SM75_Device_GemmUniversal_f16n_f16t_f32t_tensor_op_f32, 64x64x32_32x32x32`**。输出元素 `float`；累加元素 `float`。 测试调用 `TestAllGemmUniversal` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16n_f16t_f32t_tensor_op_f32_sm75.cu#L58)

<a id="case-676ef115636a2"></a> **`SM75_Device_GemmUniversal_f16n_f16t_f32t_tensor_op_f32, 64x64x32_32x32x32_updated_batch_count`**。输出元素 `float`；累加元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_universal_f16n_f16t_f32t_tensor_op_f32_sm75.cu#L82)

<a id="case-7c3911bc55908"></a> **`SM75_Device_GemmUniversal_f16n_f16t_f32t_tensor_op_f32, 64x64x32_32x32x32_updated_batch_count`**。输出元素 `float`；累加元素 `float`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_universal_f16n_f16t_f32t_tensor_op_f32_sm75.cu#L82)

<a id="case-31c6324ecabd4"></a> **`SM75_Device_GemmWithBroadcast_GELU_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。 测试调用 `TestAllGemmWithBroadcast` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_broadcast_f16n_f16n_f16n_tensorop_f32_sm75.cu#L103)

<a id="case-c6d2b417a5075"></a> **`SM75_Device_GemmWithBroadcast_GELU_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。 测试调用 `TestAllGemmWithBroadcast` 以 `Gemm` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_broadcast_f16n_f16n_f16n_tensorop_f32_sm75.cu#L103)

<a id="case-d4b7ecf15754f"></a> **`SM75_Device_GemmWithBroadcast_RELU_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationBiasRelu< half_t, float, float, half_t, 8, true >`。 测试调用 `TestAllGemmWithBroadcast` 以 `Gemm, GemmWithBiasReluReferenceOp<Gemm>` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_broadcast_f16n_f16n_f16n_tensorop_f32_sm75.cu#L176)

<a id="case-c6f77b55dcbde"></a> **`SM75_Device_GemmWithBroadcast_RELU_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationBiasRelu< half_t, float, float, half_t, 8, true >`。 测试调用 `TestAllGemmWithBroadcast` 以 `Gemm, GemmWithBiasReluReferenceOp<Gemm>` 实例化。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_broadcast_f16n_f16n_f16n_tensorop_f32_sm75.cu#L176)

<a id="case-55f83c19c2fc8"></a> **`SM75_Device_GemmWithReduction_dReLU_bGrad_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L75)

<a id="case-0ec5807301641"></a> **`SM75_Device_GemmWithReduction_dReLU_bGrad_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L75)

<a id="case-c342c28b0fb38"></a> **`SM75_Device_GemmWithReduction_dReLU_bGrad_f16n_f16n_f16n_tensor_op_f32, 256x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L121)

<a id="case-648c8019c74e6"></a> **`SM75_Device_GemmWithReduction_dReLU_bGrad_f16n_f16n_f16n_tensor_op_f32, 256x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDRelu< float, float, half_t, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L121)

<a id="case-8da7762407df5"></a> **`SM75_Device_GemmWithReduction_dReLU_conditional_bits_bGrad_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDReluConditionalBits< float, float, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L298)

<a id="case-843f820a458f0"></a> **`SM75_Device_GemmWithReduction_dReLU_conditional_bits_bGrad_f16n_f16n_f16n_tensor_op_f32, 128x128x32_64x64x8`**。epilogue 的输出运算 `epilogue::thread::LinearCombinationDReluConditionalBits< float, float, half_t, 8 >`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_with_reduction_f16n_f16n_f16n_tensorop_f32_sm75.cu#L298)

<a id="case-03257251323ee"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L98)

<a id="case-e2dac91fe2d10"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L98)

<a id="case-6ff468e042c54"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L54)

<a id="case-0b965c2c1d024"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L54)

<a id="case-cbe0f6849e02e"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x64x512_64x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L186)

<a id="case-90257782ba5c5"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 128x64x512_64x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L186)

<a id="case-6190a00e2e807"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 256x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L76)

<a id="case-b6066c4cb9533"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 256x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L76)

<a id="case-de3ce534aef4e"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 256x64x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L142)

<a id="case-4f8ff5788b2d1"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 256x64x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L142)

<a id="case-e106671a25bf6"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 64x128x512_32x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L164)

<a id="case-cb87d4b6e9ce4"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 64x128x512_32x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L164)

<a id="case-2f41e5d7a5b4b"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 64x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L120)

<a id="case-8a1d964195057"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 64x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L120)

<a id="case-c5b67f0568e7b"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 64x64x512_32x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L208)

<a id="case-c651340fbbd4b"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_tensor_op_s32, 64x64x512_32x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_tensor_op_s32_sm75.cu#L208)

<a id="case-aac0fcdb45b88"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 128x128x512_64x64x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L119)

<a id="case-4d2777b73da88"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 128x128x512_64x64x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L119)

<a id="case-d0d6c675b6122"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 128x256x512_64x64x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L56)

<a id="case-7b9d57601adef"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 128x256x512_64x64x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L56)

<a id="case-70b62a1907ab7"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 128x64x512_64x32x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L181)

<a id="case-ed9fce9488199"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 128x64x512_64x32x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L181)

<a id="case-a62d1fa611bb1"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 256x128x512_64x64x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L88)

<a id="case-1d81b48d60246"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 256x128x512_64x64x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L88)

<a id="case-8114dcddf8e18"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 64x128x512_32x64x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L150)

<a id="case-b276bf6ad07a8"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 64x128x512_32x64x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L150)

<a id="case-82f8f544a97ae"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 64x64x512_32x32x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L212)

<a id="case-1a9d3783b2a05"></a> **`SM75_Device_Gemm_b1t_b1n_s32n_wmma_tensor_op_s32, 64x64x512_32x32x512_8x8x128`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32n_wmma_tensor_op_s32_sm75.cu#L212)

<a id="case-3b16a0dbc8a27"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 128x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L98)

<a id="case-c8111b472688d"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 128x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L98)

<a id="case-07febfc5f49f3"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 128x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L54)

<a id="case-a20b7abdf972a"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 128x256x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L54)

<a id="case-f54d5b4dd4238"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 128x64x512_64x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L185)

<a id="case-ccf7259a50d90"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 128x64x512_64x32x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L185)

<a id="case-c8bff5b227c09"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 256x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L76)

<a id="case-4b3bd9a7fd39c"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 256x128x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L76)

<a id="case-a453b10f90264"></a> **`SM75_Device_Gemm_b1t_b1n_s32t_tensor_op_s32, 256x64x512_64x64x512`**。输出元素 `int32_t`；累加元素 `int32_t`；计算元素 `int32_t`。 测试调用 `TestAllGemmBasic` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_b1t_b1n_s32t_tensor_op_s32_sm75.cu#L142)

[返回SM75 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-78eaabd46)
