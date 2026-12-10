# PORTABLE gemm · 测试驱动与形状（7）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-4414408ccc5d16"></a> **`complex, absolute_value_real_and_imag`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L130)

<a id="test-8343fef9bbb0e9"></a> **`complex, absolute_value_real_and_imag`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L131)

<a id="test-0d44f7c037cdb2"></a> **`complex, exp_f32`**。测试体实际使用的元素/中间表示为 `float`, `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L97)

<a id="test-d8e431b3ed8ede"></a> **`complex, exp_f32`**。测试体实际使用的元素/中间表示为 `float`, `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L98)

<a id="test-509416ab251e0d"></a> **`complex, f16_to_f32_conversion`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L85)

<a id="test-e116745e9b493c"></a> **`complex, f16_to_f32_conversion`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L86)

<a id="test-ee399213aa0383"></a> **`complex, f32_to_f64_conversion`**。测试体实际使用的元素/中间表示为 `float`, `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L60)

<a id="test-e6dbc206166b9a"></a> **`complex, f32_to_f64_conversion`**。测试体实际使用的元素/中间表示为 `float`, `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L61)

<a id="test-d63f8d190eb8ca"></a> **`complex, f64_to_f32_conversion`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L48)

<a id="test-bc823e5ae29d08"></a> **`complex, f64_to_f32_conversion`**。测试体实际使用的元素/中间表示为 `double`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L49)

<a id="test-2d48310e7be654"></a> **`complex, s32_to_f64_conversion`**。测试体实际使用的元素/中间表示为 `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L72)

<a id="test-adf21a7a6c2a52"></a> **`complex, s32_to_f64_conversion`**。测试体实际使用的元素/中间表示为 `double`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L73)

<a id="test-fc4bec89014bc4"></a> **`float_e4m3_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `float_e4m3_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L105)

<a id="test-a33a034348b282"></a> **`float_e4m3_t, host_conversion`**。测试体实际使用的元素/中间表示为 `float_e4m3_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L43)

<a id="test-e14c9fb3e1045c"></a> **`float_e5m2_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `float_e5m2_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L117)

<a id="test-822d26092e8505"></a> **`float_e5m2_t, host_conversion`**。测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L74)

<a id="test-1c46140ef66d39"></a> **`half_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `half_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/half.cu#L67)

<a id="test-baab8801e3c6a7"></a> **`half_t, host_conversion`**。测试体实际使用的元素/中间表示为 `half_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/half.cu#L48)

<a id="test-a08ba4fc43b066"></a> **`tfloat32_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `tfloat32_t`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L68)

<a id="test-f491d7e40ae576"></a> **`tfloat32_t, host_conversion`**。测试体实际使用的元素/中间表示为 `tfloat32_t`, `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L49)

<a id="test-49a716ec5cce7b"></a> **`tfloat32_t, host_round_half_ulp`**。测试体实际使用的元素/中间表示为 `tfloat32_t`, `uint32_t`, `float`；使用的专门测试/构造类型为 `NumericConverter`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L149)

<a id="test-d6acb0e9334816"></a> **`tfloat32_t, host_round_nearest`**。测试体实际使用的元素/中间表示为 `tfloat32_t`, `uint32_t`, `float`；使用的专门测试/构造类型为 `NumericConverter`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L81)

<a id="test-ac98aa40717202"></a> **`uint128_t, device_arithmetic`**。参与的存储布局包括 `RowMajor`；测试体实际使用的元素/中间表示为 `uint64_t`；固定的参数 `N`=`1024`；检查方式为 `ASSERT_EQ`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/uint128.cu#L91)

<a id="test-b71f6aef668fe4"></a> **`uint128_t, host_arithmetic`**。测试体实际使用的元素/中间表示为 `uint64_t`；检查方式为 `EXPECT_TRUE`, `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/uint128.cu#L51)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
