# SM90 gemm · 测试定义要求哪些输入（8）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-11705b77f3d96"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong, 128x128x64_2x2x1`**。A 元素 `half_t`；A 的存储布局 行主序；AlignmentA 的元素对齐 `128 / sizeof_bits<ElementA>::value`；B 元素 `half_t`；B 的存储布局 列主序；AlignmentB 的元素对齐 `128 / sizeof_bits<ElementB>::value`；C 元素 `half_t`；C 的存储布局 列主序；AlignmentC 的元素对齐 `128 / sizeof_bits<ElementC>::value`；累加元素 `float`；目标架构 SM90；cluster 形状 2×2×1；epilogue 调度 `epilogue::PtrArrayTmaWarpSpecializedPingpong`。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L60)

<a id="case-eca842b245717"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong, 128x128x64_2x2x1`**。A 元素 `half_t`；A 的存储布局 行主序；AlignmentA 的元素对齐 `128 / sizeof_bits<ElementA>::value`；B 元素 `half_t`；B 的存储布局 列主序；AlignmentB 的元素对齐 `128 / sizeof_bits<ElementB>::value`；C 元素 `half_t`；C 的存储布局 列主序；AlignmentC 的元素对齐 `128 / sizeof_bits<ElementC>::value`；累加元素 `float`；目标架构 SM90；cluster 形状 2×2×1；epilogue 调度 `epilogue::PtrArrayTmaWarpSpecializedPingpong`。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L60)

<a id="case-0d425e9bda4f4"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong, 128x128x64_2x2x1_direct_store`**。A 元素 `half_t`；A 的存储布局 行主序；AlignmentA 的元素对齐 `128 / sizeof_bits<ElementA>::value`；B 元素 `half_t`；B 的存储布局 列主序；AlignmentB 的元素对齐 `128 / sizeof_bits<ElementB>::value`；C 元素 `half_t`；C 的存储布局 列主序；AlignmentC 的元素对齐 `128 / sizeof_bits<ElementC>::value`；累加元素 `float`；目标架构 SM90；cluster 形状 2×2×1；epilogue 调度 `epilogue::PtrArrayNoSmemWarpSpecialized`。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L122)

<a id="case-14420338118ae"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_ptr_array_pingpong, 128x128x64_2x2x1_direct_store`**。A 元素 `half_t`；A 的存储布局 行主序；AlignmentA 的元素对齐 `128 / sizeof_bits<ElementA>::value`；B 元素 `half_t`；B 的存储布局 列主序；AlignmentB 的元素对齐 `128 / sizeof_bits<ElementB>::value`；C 元素 `half_t`；C 的存储布局 列主序；AlignmentC 的元素对齐 `128 / sizeof_bits<ElementC>::value`；累加元素 `float`；目标架构 SM90；cluster 形状 2×2×1；epilogue 调度 `epilogue::PtrArrayNoSmemWarpSpecialized`。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1.0, 1.0`；`TestAll` 以 `Gemm` 实例化，实参 `1.0, 0.0`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_ptr_array_pingpong.cu#L122)

<a id="case-80c5272717d9a"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_1x4x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L365)

<a id="case-d1c9d7c82b708"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_1x4x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L365)

<a id="case-fa146733bcae1"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x2x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L62)

<a id="case-fc9413365bf81"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x2x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L62)

<a id="case-b9c7ce6731249"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x4x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L517)

<a id="case-2f854c32c29b6"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_2x4x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L517)

<a id="case-f737b384cfa87"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_4x1x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L213)

<a id="case-ace1de3f3b41c"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_unspecialized, 64x128x64_4x1x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_unspecialized.cu#L213)

<a id="case-442d6c3f914d5"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_1x4x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L365)

<a id="case-a98e857dcbb55"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_1x4x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L365)

<a id="case-52d2b2999b452"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x2x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L62)

<a id="case-aa0fe1d175762"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x2x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L62)

<a id="case-33912f94cd8db"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x4x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L517)

<a id="case-4d7ba24c0fe24"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_2x4x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L517)

<a id="case-5d6f34cc8a2a6"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_4x1x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L213)

<a id="case-33e2539baaefa"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized, 64x128x64_4x1x1`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化，实参 `1, 1`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_cluster_warpspecialized.cu#L213)

<a id="case-34022791a9d7c"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast, 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序；输出元素 `float`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L248)

<a id="case-96058798740c9"></a> **`SM90_Device_Gemm_f16t_f16t_f32n_tensor_op_gmma_f32_warpspecialized_tensor_broadcast, 64x128x64_2x2x1_ActReLu_Bin0Mul_Bin1Plus_UnaryNegate`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序；输出元素 `float`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f16_f16_f16_tensor_op_f32_tensor_broadcast.cu#L248)

<a id="case-927e57766784e"></a> **`SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32, 64x128x32_1x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L61)

<a id="case-ad9c4bae9ba8e"></a> **`SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32, 64x128x32_1x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L61)

<a id="case-ed0aa7d61fb06"></a> **`SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast, 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；输出元素 `float`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L59)

<a id="case-a2437dca62458"></a> **`SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast, 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；输出元素 `float`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L59)

<a id="case-8d4ea7f9a7356"></a> **`SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast, 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；输出元素 `float`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L106)

<a id="case-14aaae672ba91"></a> **`SM90_Device_Gemm_f32t_f32n_f32n_tensor_op_gmma_f32_tensor_broadcast, 64x128x32_1x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish_PerColBias`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；输出元素 `float`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32_tensor_broadcast.cu#L106)

<a id="case-bd2889dac3567"></a> **`SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32, 128x128x32_1x1x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L131)

<a id="case-da6fa425ec872"></a> **`SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32, 128x128x32_1x1x1_cooperative`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L131)

<a id="case-9cbfd09619f7c"></a> **`SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32, 128x128x32_1x1x1_cooperative_narrow_wgmma`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L166)

<a id="case-9229db5e65668"></a> **`SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32, 128x128x32_1x1x1_cooperative_narrow_wgmma`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L166)

<a id="case-e30450b2942c0"></a> **`SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32, 64x128x32_1x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L96)

<a id="case-03bad067a9d3e"></a> **`SM90_Device_Gemm_f32t_f32t_f32n_tensor_op_gmma_f32, 64x128x32_1x1x1_pingpong`**。A 的存储布局 行主序；B 的存储布局 行主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f32_f32_f32_tensor_op_f32.cu#L96)

<a id="case-88373f247f1c4"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 128x128x16_32x64x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L188)

<a id="case-eb5dd341a9275"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 128x128x16_32x64x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L188)

<a id="case-e9a4c864b3e75"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 128x64x16_64x32x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L120)

<a id="case-ee2784f19f6cc"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 128x64x16_64x32x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L120)

<a id="case-d822ff1733894"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 32x32x16_16x16x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L52)

<a id="case-4667596f4f575"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 32x32x16_16x16x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L52)

<a id="case-8ecb08f7343c0"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 64x128x16_32x64x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L154)

<a id="case-b9949a8708f5f"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 64x128x16_32x64x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L154)

<a id="case-f1e4d8d41728b"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 64x64x16_32x32x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L86)

<a id="case-8eb9b61815ddd"></a> **`SM90_Device_Gemm_f64n_f64t_f64t_tensor_op_f64, 64x64x16_32x32x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64n_f64t_f64t_tensor_op_f64_sm90.cu#L86)

<a id="case-cd6619faa22fc"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 128x128x16_32x64x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L189)

<a id="case-5200ddb5164d2"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 128x128x16_32x64x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L189)

<a id="case-d1ba69ff9f7be"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 128x64x16_64x32x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L155)

<a id="case-637177f405c94"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 128x64x16_64x32x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L155)

<a id="case-3fd515da07da7"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 32x32x16_16x16x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L52)

<a id="case-d1673baff97fa"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 32x32x16_16x16x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L52)

<a id="case-40d741709b70f"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 64x128x16_32x64x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L121)

<a id="case-215712bf5a813"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 64x128x16_32x64x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L121)

<a id="case-999754ea5ce11"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 64x64x16_32x32x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L87)

<a id="case-a91a7944a158a"></a> **`SM90_Device_Gemm_f64t_f64n_f64t_tensor_op_f64, 64x64x16_32x32x16_16x8x4`**。输出元素 `double`；累加元素 `double`；计算元素 `double`。 测试调用 `TestAllGemm` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_f64t_f64n_f64t_tensor_op_f64_sm90.cu#L87)

<a id="case-a63ca9541e469"></a> **`SM90_Device_Gemm_f8t_f8n_f8t_tensor_op_gmma_f32_persistent_epilogue, 64x128x128_1x1x1_ScaledLinCombPerRowBiasEltAct`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×1×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L69)

<a id="case-18b784fa074bc"></a> **`SM90_Device_Gemm_f8t_f8n_f8t_tensor_op_gmma_f32_persistent_epilogue, 64x128x128_1x1x1_ScaledLinCombPerRowBiasEltAct`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×1×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L69)

<a id="case-184e4778ff68d"></a> **`SM90_Device_Gemm_f8t_f8n_f8t_tensor_op_gmma_f32_persistent_epilogue, 64x128x128_1x1x1_ScaledLinCombPerRowBiasEltActAmaxAux`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×1×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L133)

<a id="case-83ffba9557e61"></a> **`SM90_Device_Gemm_f8t_f8n_f8t_tensor_op_gmma_f32_persistent_epilogue, 64x128x128_1x1x1_ScaledLinCombPerRowBiasEltActAmaxAux`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×1×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L133)

<a id="case-cb140acf3a8f6"></a> **`SM90_Device_Gemm_f8t_f8n_f8t_tensor_op_gmma_f32_persistent_epilogue, 64x128x128_1x1x1_ScaledLinCombPerRowBiasEltFilter`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×1×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L203)

<a id="case-9fb405bf3228f"></a> **`SM90_Device_Gemm_f8t_f8n_f8t_tensor_op_gmma_f32_persistent_epilogue, 64x128x128_1x1x1_ScaledLinCombPerRowBiasEltFilter`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 行主序；cluster 的 M/N/K 1×1×1；epilogue 调度 `epilogue::TmaWarpSpecialized`。 测试调用 `TestAllEVT` 以 `Gemm, HostReference` 实例化，实参 `true`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_f8_f8_f8_tensor_op_fp32_evt.cu#L203)

<a id="case-f61e9990330b6"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L61)

<a id="case-ab27315b07fb8"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L61)

<a id="case-ee8d9c8369ba8"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_cooperative, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L61)

<a id="case-6ee710889a8b1"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_cooperative, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L61)

<a id="case-c503aa4f96cf0"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_pingpong, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L61)

<a id="case-c97e682492a13"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align16_tensor_op_gmma_s32_warpspecialized_pingpong, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L61)

<a id="case-4ea5ad4899a36"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L96)

<a id="case-404575f701d80"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L96)

<a id="case-e46c30b764cf2"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L131)

<a id="case-118e9c8561ed6"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L131)

<a id="case-236dc3518892c"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized_cooperative, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L131)

<a id="case-0ec6538e6470a"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized_cooperative, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L131)

<a id="case-cefdce303f54e"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized_pingpong, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L131)

<a id="case-208f622385fea"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align4_tensor_op_gmma_s32_warpspecialized_pingpong, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L131)

<a id="case-547fada317398"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L61)

<a id="case-759b9c2f5a3db"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32.cu#L61)

<a id="case-6d61688a6adc6"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L96)

<a id="case-6add189bdbae4"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized.cu#L96)

<a id="case-e01d6be7e7200"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized_cooperative, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L96)

<a id="case-25f5a290ae84d"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized_cooperative, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_cooperative.cu#L96)

<a id="case-5f867cf262ab1"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized_pingpong, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L96)

<a id="case-8e1810081d747"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_align8_tensor_op_gmma_s32_warpspecialized_pingpong, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_alignx_tensor_op_s32_warpspecialized_pingpong.cu#L96)

<a id="case-eadec6f8545bf"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L132)

<a id="case-4d2cf7047deff"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L132)

<a id="case-39ba23618da36"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 128x128x128_1x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L167)

<a id="case-bf9411173bc32"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 128x128x128_1x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L167)

<a id="case-489c2e51e61de"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 128x128x128_2x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L202)

<a id="case-37658c8732230"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 128x128x128_2x1x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L202)

<a id="case-a823830600b31"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 128x128x128_2x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L237)

<a id="case-8166e21d17d76"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 128x128x128_2x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L237)

<a id="case-78ad755acf8b5"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L60)

<a id="case-72f408017c1da"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L60)

<a id="case-d0c397ffe01e5"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 64x128x128_1x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L97)

<a id="case-d56e36323c0ef"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32, 64x128x128_1x2x1`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L97)

<a id="case-7f5c0f708f243"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_cooperative_epilogue, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L344)

<a id="case-3ba3067261780"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_cooperative_epilogue, 128x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L344)

<a id="case-db44a705a34e8"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_pingpong_epilogue, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L272)

<a id="case-c07c9b36a0fa0"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_pingpong_epilogue, 64x128x128`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序。 测试调用 `TestAll` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32.cu#L272)

<a id="case-1ca4c5de1e716"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast, 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；输出元素 `int32_t`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L59)

<a id="case-adb8ac30fb3e6"></a> **`SM90_Device_Gemm_s8t_s8n_s8n_tensor_op_gmma_s32_tensor_broadcast, 128x128x128_2x2x1_ActReLU_Bin0Mul_Bin1Plus_UnaryHardSwish`**。A 的存储布局 行主序；B 的存储布局 列主序；C 的存储布局 列主序；输出元素 `int32_t`；累加元素 `ElementOutput`；计算元素 `ElementOutput`；偏置元素 `ElementOutput`。 测试调用 `TestAllTensorBroadcast` 以 `Gemm` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm90_gemm_s8_s8_s8_tensor_op_s32_tensor_broadcast.cu#L59)

[返回SM90 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-00fc76ec7)
