# PORTABLE gemm · 测试定义要求哪些输入（1）

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-fcce05e1f3a50"></a> **`GenericLayout, ColumnMajor`**。 测试调用 `testbed.run`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L83)

<a id="case-6b335a75bcde8"></a> **`GenericLayout, ColumnMajorTensorOpMultiplicandCongruous`**。 测试调用 `testbed.run`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L123)

<a id="case-7ccdf40abbc3b"></a> **`GenericLayout, RowMajor`**。 测试调用 `testbed.run`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L93)

<a id="case-572e24a88cee6"></a> **`GenericLayout, RowMajorTensorOpMultiplicandCrosswise`**。 测试调用 `testbed.run`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/layout/layout_operator.cu#L106)

<a id="case-a13b3fa1fd14c"></a> **`Reduction_ReduceSplitK, f32_f32_f16_2_4x64`**。累加元素 `float`；输出元素 `half_t`；形状 `MatrixShape<4, 64>`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L319)

<a id="case-d0600d9acfd91"></a> **`Reduction_ReduceSplitK, f32_f32_f16_8_4x64`**。累加元素 `float`；输出元素 `half_t`；形状 `MatrixShape<4, 64>`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L355)

<a id="case-73fa3575aaae5"></a> **`Reduction_ReduceSplitK, f32_f32_f32_1_1x32`**。累加元素 `float`；输出元素 `float`；形状 `MatrixShape<1, 32>`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L247)

<a id="case-66639288ddfde"></a> **`Reduction_ReduceSplitK, f32_f32_f32_2_4x64`**。累加元素 `float`；输出元素 `float`；形状 `MatrixShape<4, 64>`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/kernel/reduce_splitk.cu#L283)

<a id="case-49b5b03ba2fab"></a> **`Reduction_TensorReduce, nhwc_ALL_c_f32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L453)

<a id="case-bb3737831c1ed"></a> **`Reduction_TensorReduce, nhwc_ALL_c_s32`**。输出元素 `int`；计算元素 `int`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L401)

<a id="case-c4ccadf2b938a"></a> **`Reduction_TensorReduce, nhwc_ALL_w_f32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L500)

<a id="case-ab5e281328e57"></a> **`Reduction_TensorReduce, nhwc_ALL_w_s32`**。输出元素 `int`；计算元素 `int`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L448)

<a id="case-d875309bb4d54"></a> **`Reduction_TensorReduce, nhwc_AND_w_s32`**。输出元素 `unsigned`；计算元素 `unsigned`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化，实参 `0xffffffff`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L370)

<a id="case-992b9f69a13a1"></a> **`Reduction_TensorReduce, nhwc_ANY_c_f32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L427)

<a id="case-896f733e45caf"></a> **`Reduction_TensorReduce, nhwc_ANY_c_s32`**。输出元素 `int`；计算元素 `int`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L375)

<a id="case-e1b1fc6ada54e"></a> **`Reduction_TensorReduce, nhwc_ANY_w_f32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L474)

<a id="case-0e68f609c50e7"></a> **`Reduction_TensorReduce, nhwc_ANY_w_s32`**。输出元素 `int`；计算元素 `int`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L422)

<a id="case-1c8652065f672"></a> **`Reduction_TensorReduce, nhwc_OR_w_u32`**。输出元素 `int`；计算元素 `int`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L396)

<a id="case-688da21ccfbdc"></a> **`Reduction_TensorReduce, nhwc_XOR_w_u32`**。输出元素 `int`；计算元素 `int`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L344)

<a id="case-920ffad0cf9ca"></a> **`Reduction_TensorReduce, nhwc_maximum_c_f32x4`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L323)

<a id="case-2d0f6855376eb"></a> **`Reduction_TensorReduce, nhwc_maximum_w_cf32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L294)

<a id="case-76cb1218b3b97"></a> **`Reduction_TensorReduce, nhwc_minimum_c_f32x4`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L349)

<a id="case-1671d7c033b9d"></a> **`Reduction_TensorReduce, nhwc_minimum_w_cf32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L318)

<a id="case-1919eed8820e1"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x1`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L167)

<a id="case-2ddc61ad5b3a6"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x1_f16x1`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L193)

<a id="case-c4be88b19d8d0"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x2`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L219)

<a id="case-3f0913b71bbff"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x2_f16x2`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L245)

<a id="case-50fb41140767c"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x4`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L271)

<a id="case-353170b2bcc97"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x4_f16x4`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L297)

<a id="case-8067c5bf0e0d5"></a> **`Reduction_TensorReduce, nhwc_reduce_w_cf32`**。输出元素 `complex<float>`；计算元素 `complex<float>`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L268)

<a id="case-449bb0ee491ce"></a> **`Reduction_TensorReduce, nhwc_reduce_w_f32x1_f16x1`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L222)

<a id="case-cde48d5261bc8"></a> **`Reduction_TensorReduce, nhwc_reduce_w_f32x2_f16x2`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L198)

<a id="case-8ddf4c73bcc0a"></a> **`Reduction_TensorReduce, nhwc_reduce_w_f32x8_f16x8`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L174)

<a id="case-59d0e3f2ea18b"></a> **`Reduction_TensorReduce, nhwc_reduce_w_s32x4`**。元素类型 `int`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L246)

<a id="case-d1d99eb0c5314"></a> **`SM50_Device_Gemv_f16n_f16_f16_simt_f32, ColumnMajorA`**。输出元素 `half_t`；A 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L498)

<a id="case-b4f3339966491"></a> **`SM50_Device_Gemv_f16n_f16_f16_simt_f32, ColumnMajorA`**。输出元素 `half_t`；A 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L498)

<a id="case-7964008adbed1"></a> **`SM50_Device_Gemv_f16n_f16_f16_simt_f32, RowMajorA`**。输出元素 `half_t`；A 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L405)

<a id="case-f69dddaece3f0"></a> **`SM50_Device_Gemv_f16n_f16_f16_simt_f32, RowMajorA`**。输出元素 `half_t`；A 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L405)

<a id="case-ac665c09485bd"></a> **`SM50_Device_Gemv_f32n_f32_f32_simt_f32, ColumnMajorA`**。输出元素 `float`；A 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L528)

<a id="case-af1466b23873d"></a> **`SM50_Device_Gemv_f32n_f32_f32_simt_f32, ColumnMajorA`**。输出元素 `float`；A 的存储布局 列主序；累加元素 `float`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L528)

<a id="case-b75bb0df896aa"></a> **`SM50_Device_Gemv_f32n_f32_f32_simt_f32, RowMajorA`**。输出元素 `float`；A 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L436)

<a id="case-9826cf066dd44"></a> **`SM50_Device_Gemv_f32n_f32_f32_simt_f32, RowMajorA`**。输出元素 `float`；A 的存储布局 行主序；累加元素 `float`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L436)

<a id="case-875b7d05d23eb"></a> **`SM50_Device_Gemv_f64n_f64_f64_simt_f64, ColumnMajorA`**。输出元素 `double`；A 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L558)

<a id="case-531f45c068a6d"></a> **`SM50_Device_Gemv_f64n_f64_f64_simt_f64, ColumnMajorA`**。输出元素 `double`；A 的存储布局 列主序；累加元素 `double`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L558)

<a id="case-d92b7ef7dd0f0"></a> **`SM50_Device_Gemv_f64n_f64_f64_simt_f64, RowMajorA`**。输出元素 `double`；A 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemv.cu#L467)

<a id="case-0e315f18ff6ad"></a> **`SM50_Device_Gemv_f64n_f64_f64_simt_f64, RowMajorA`**。输出元素 `double`；A 的存储布局 行主序；累加元素 `double`。 测试调用 `TestAllGemv` 以 `Gemv` 实例化。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemv.cu#L467)

<a id="case-0de6430a3d82e"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_crc_fp16_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L338)

<a id="case-7bcb64c777688"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_crc_fp16_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L338)

<a id="case-05e2eaebe6cbd"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_crc_fp32_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L290)

<a id="case-8b17da11e6a87"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_crc_fp32_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L290)

<a id="case-128c54265207f"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_crc_i8_i32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L370)

<a id="case-842a0324283f8"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_crc_i8_i32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L370)

<a id="case-90e2c77821819"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcc_fp16_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L600)

<a id="case-ff1fc259767dc"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcc_fp16_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L600)

<a id="case-3c820f915856c"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcc_fp32_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L552)

<a id="case-60ad7b4de780a"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcc_fp32_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L552)

<a id="case-ab08df3464a9b"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcc_i8_i32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L632)

<a id="case-8fd157af9e9f5"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcc_i8_i32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L632)

<a id="case-8d784fccee016"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcr_fp16_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L469)

<a id="case-1a7250845b5d6"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcr_fp16_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L469)

<a id="case-d6c8c269e2c62"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcr_fp32_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L421)

<a id="case-aef786910265b"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcr_fp32_fp32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L421)

<a id="case-f62fb0b61c2db"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcr_i8_i32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L501)

<a id="case-a3d53c1c99130"></a> **`SM50_batched_gemv_threadblock, 16x1x17x64_rcr_i8_i32_1N_4K`**。形状 `gemm::GemmShape<1, 32, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L501)

<a id="case-daf7598a8a702"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_crc_fp16_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L306)

<a id="case-b9dea4ed6199e"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_crc_fp16_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L306)

<a id="case-87f8e6db43843"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_crc_fp16_fp32_2N_8K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L322)

<a id="case-9c86b54b0a8ea"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_crc_fp16_fp32_2N_8K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L322)

<a id="case-d1b0d9e222379"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_crc_fp32_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L259)

<a id="case-9713921a0eb8b"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_crc_fp32_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L259)

<a id="case-2c8bc1e4fc188"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_crc_i8_i32_2N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L354)

<a id="case-153238ada1b08"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_crc_i8_i32_2N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L354)

<a id="case-1d89d1733f9e1"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcc_fp16_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L568)

<a id="case-af19982599850"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcc_fp16_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L568)

<a id="case-380a38d4a4cf6"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcc_fp16_fp32_2N_8K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L584)

<a id="case-741b7ba810db8"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcc_fp16_fp32_2N_8K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L584)

<a id="case-85016e911d6e0"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcc_fp32_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L521)

<a id="case-32a01f5a7540b"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcc_fp32_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L521)

<a id="case-a91781fbac12e"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcc_i8_i32_2N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L616)

<a id="case-d74578e217d7d"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcc_i8_i32_2N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L616)

<a id="case-65488bf5218b3"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcr_fp16_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L437)

<a id="case-70509544dc0b8"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcr_fp16_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L437)

<a id="case-4e7253552d9c3"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcr_fp16_fp32_2N_8K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L453)

<a id="case-fddf8faca70f1"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcr_fp16_fp32_2N_8K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L453)

<a id="case-b3480712eebb1"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcr_fp32_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L390)

<a id="case-0e3d345a73666"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcr_fp32_fp32_2N_2K`**。形状 `gemm::GemmShape<1, 64, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L390)

<a id="case-ea8af8809dd1e"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcr_i8_i32_2N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L485)

<a id="case-4671cdcb1dd39"></a> **`SM50_batched_gemv_threadblock, 4x1x64x64_rcr_i8_i32_2N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L485)

<a id="case-c457970b81cf1"></a> **`SM50_batched_gemv_threadblock, 5x1x128x128_crc_fp32_fp32_4N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L275)

<a id="case-93c47fd312d73"></a> **`SM50_batched_gemv_threadblock, 5x1x128x128_crc_fp32_fp32_4N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L275)

<a id="case-4a74ecfdca5cf"></a> **`SM50_batched_gemv_threadblock, 5x1x128x128_rcc_fp32_fp32_4N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L537)

<a id="case-21dafe39b92e1"></a> **`SM50_batched_gemv_threadblock, 5x1x128x128_rcc_fp32_fp32_4N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L537)

<a id="case-8fa75d7e03053"></a> **`SM50_batched_gemv_threadblock, 5x1x128x128_rcr_fp32_fp32_4N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/batched_gemv.cu#L406)

<a id="case-b77fc5d6bace1"></a> **`SM50_batched_gemv_threadblock, 5x1x128x128_rcr_fp32_fp32_4N_4K`**。形状 `gemm::GemmShape<1, 128, THREAD_K>`。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/batched_gemv.cu#L406)

<a id="case-fb4e5400bf28e"></a> **`SM75_gemm_threadblock_congruous_sliced, tensor_op_64x64x256_tb64x64x64_warp64x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×64；warp tile 64×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L121)

<a id="case-bcb26b4f340e8"></a> **`SM75_gemm_threadblock_congruous_sliced, tensor_op_64x64x256_tb64x64x64_warp64x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×64；warp tile 64×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L121)

<a id="case-a8a4fb68ed81e"></a> **`SM75_gemm_threadblock_crosswise_sliced, tensor_op_64x64x256_tb64x64x64_warp64x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×64；warp tile 64×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L153)

<a id="case-99688686b1ade"></a> **`SM75_gemm_threadblock_crosswise_sliced, tensor_op_64x64x256_tb64x64x64_warp64x32x32_16x8x8`**。A 元素 `half_t`；A 的存储布局 行主序；B 元素 `half_t`；B 的存储布局 列主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 64×64×64；warp tile 64×32×32；单条指令形状 16×8×8。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_pipelined_slicedk.cu#L153)

<a id="case-51486bf01aa9b"></a> **`SM80_gemm_threadblock_congruous, tensor_op_128x16x64_32x16x64_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×16×64；warp tile 32×16×64；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/threadblock/mma_multistage.cu#L76)

<a id="case-657a94c7e73dc"></a> **`SM80_gemm_threadblock_congruous, tensor_op_128x16x64_32x16x64_16x8x16_3stage`**。A 元素 `half_t`；A 的存储布局 列主序；B 元素 `half_t`；B 的存储布局 行主序；C 元素 `float`；C 的存储布局 列主序；CTA tile 128×16×64；warp tile 32×16×64；单条指令形状 16×8×16。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/threadblock/mma_multistage.cu#L76)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2c624260f)
