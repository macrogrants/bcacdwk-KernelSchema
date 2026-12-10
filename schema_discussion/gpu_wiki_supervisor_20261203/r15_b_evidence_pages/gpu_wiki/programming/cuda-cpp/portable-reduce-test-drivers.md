# PORTABLE reduce · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-99b8073c53b7ad"></a> **`TensorReduce, norm_diff_nhwc_f16`**。参与的存储布局包括 `TensorNHWC`；测试体实际使用的元素/中间表示为 `double`, `float`；固定的参数 `kN`=`59`, `kH`=`24`, `kW`=`57`, `kC`=`78`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L197)

<a id="test-5ed6aef40d7bbf"></a> **`TensorReduce, norm_diff_nhwc_f32`**。参与的存储布局包括 `TensorNHWC`；测试体实际使用的元素/中间表示为 `float`, `double`；固定的参数 `kN`=`59`, `kH`=`24`, `kW`=`57`, `kC`=`78`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L149)

<a id="test-3e94057379e29c"></a> **`TensorReduce, norm_nhwc_f16`**。参与的存储布局包括 `TensorNHWC`；测试体实际使用的元素/中间表示为 `double`, `float`；固定的参数 `kN`=`69`, `kH`=`68`, `kW`=`67`, `kC`=`66`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L109)

<a id="test-49edd9d4cb65f4"></a> **`TensorReduce, norm_nhwc_f32`**。参与的存储布局包括 `TensorNHWC`；测试体实际使用的元素/中间表示为 `float`, `double`；固定的参数 `kN`=`19`, `kH`=`18`, `kW`=`17`, `kC`=`16`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L68)

<a id="test-64a52a56265175"></a> **`TensorReduce, norm_rowmajor_f32`**。参与的存储布局包括 `RowMajor`；测试体实际使用的元素/中间表示为 `float`, `double`；固定的参数 `kM`=`129`, `kN`=`91`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L44)

[返回PORTABLE reduce 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
