# PORTABLE reduce · 测试定义要求哪些输入

测试名称只用于找到原件，参数从测试体的类型或初始化恢复。遇到失败先对同一个实例的输入、布局、阶段数和驱动。以下是测试定义，运行状态须由同版本测试日志另证。

<a id="case-68b5a52cb79e4"></a> **`Reduction_ReduceSplitK, f32_f32_f16_2_4x64`**。累加元素 `float`；输出元素 `half_t`；形状 `MatrixShape<4, 64>`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L319)

<a id="case-886355ce48e23"></a> **`Reduction_ReduceSplitK, f32_f32_f16_8_4x64`**。累加元素 `float`；输出元素 `half_t`；形状 `MatrixShape<4, 64>`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L355)

<a id="case-c75ab90ae9b33"></a> **`Reduction_ReduceSplitK, f32_f32_f32_1_1x32`**。累加元素 `float`；输出元素 `float`；形状 `MatrixShape<1, 32>`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L247)

<a id="case-b7ac3f51ecb21"></a> **`Reduction_ReduceSplitK, f32_f32_f32_2_4x64`**。累加元素 `float`；输出元素 `float`；形状 `MatrixShape<4, 64>`。 测试调用 `testbed.run_all`。 驱动的布尔结果必须为真。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/kernel/reduce_splitk.cu#L283)

<a id="case-24a5484563481"></a> **`Reduction_TensorReduce, nhwc_ALL_c_f32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L453)

<a id="case-1f749b81fbd4a"></a> **`Reduction_TensorReduce, nhwc_ALL_c_s32`**。输出元素 `int`；计算元素 `int`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L401)

<a id="case-bc0fd649ff8ed"></a> **`Reduction_TensorReduce, nhwc_ALL_w_f32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L500)

<a id="case-3f5a28a0da64d"></a> **`Reduction_TensorReduce, nhwc_ALL_w_s32`**。输出元素 `int`；计算元素 `int`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L448)

<a id="case-de4d7123a54be"></a> **`Reduction_TensorReduce, nhwc_AND_w_s32`**。输出元素 `unsigned`；计算元素 `unsigned`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化，实参 `0xffffffff`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L370)

<a id="case-2ccdcf6641ce4"></a> **`Reduction_TensorReduce, nhwc_ANY_c_f32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L427)

<a id="case-3faf73aca16f1"></a> **`Reduction_TensorReduce, nhwc_ANY_c_s32`**。输出元素 `int`；计算元素 `int`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L375)

<a id="case-648f4e884ea81"></a> **`Reduction_TensorReduce, nhwc_ANY_w_f32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L474)

<a id="case-f33ef1fd2bd0e"></a> **`Reduction_TensorReduce, nhwc_ANY_w_s32`**。输出元素 `int`；计算元素 `int`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L422)

<a id="case-6e9908c745d27"></a> **`Reduction_TensorReduce, nhwc_OR_w_u32`**。输出元素 `int`；计算元素 `int`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L396)

<a id="case-216f2e5a94259"></a> **`Reduction_TensorReduce, nhwc_XOR_w_u32`**。输出元素 `int`；计算元素 `int`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L344)

<a id="case-60535ee7539b9"></a> **`Reduction_TensorReduce, nhwc_maximum_c_f32x4`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L323)

<a id="case-08d3c1b17e78c"></a> **`Reduction_TensorReduce, nhwc_maximum_w_cf32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L294)

<a id="case-2b02f53ae8e45"></a> **`Reduction_TensorReduce, nhwc_minimum_c_f32x4`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L349)

<a id="case-02243284cf5ae"></a> **`Reduction_TensorReduce, nhwc_minimum_w_cf32`**。输出元素 `float`；计算元素 `float`。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L318)

<a id="case-d066e7460d2d8"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x1`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L167)

<a id="case-aafcbdcfb4d73"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x1_f16x1`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L193)

<a id="case-5427aff4f56eb"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x2`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L219)

<a id="case-2453cafb9042a"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x2_f16x2`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L245)

<a id="case-da438a6632478"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x4`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L271)

<a id="case-ac10a0b695b1d"></a> **`Reduction_TensorReduce, nhwc_reduce_c_f32x4_f16x4`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_c` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L297)

<a id="case-714899f7f339b"></a> **`Reduction_TensorReduce, nhwc_reduce_w_cf32`**。输出元素 `complex<float>`；计算元素 `complex<float>`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L268)

<a id="case-9dac9d121fe66"></a> **`Reduction_TensorReduce, nhwc_reduce_w_f32x1_f16x1`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L222)

<a id="case-9ff6f82d0e9c3"></a> **`Reduction_TensorReduce, nhwc_reduce_w_f32x2_f16x2`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L198)

<a id="case-439b513efb9ea"></a> **`Reduction_TensorReduce, nhwc_reduce_w_f32x8_f16x8`**。输出元素 `float`；计算元素 `float`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L174)

<a id="case-94428dbd798f7"></a> **`Reduction_TensorReduce, nhwc_reduce_w_s32x4`**。元素类型 `int`。 测试调用 `TestAllReduction_NHWC_reduce_w` 以 `TensorReduction` 实例化。 使用的检查操作为 EXPECT_TRUE。 [输入及测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L246)

[返回PORTABLE reduce 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-2c624260f)
