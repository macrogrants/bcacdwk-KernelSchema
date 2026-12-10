# SM80 gemm · 测试驱动与形状

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-9dd005a76b4e82"></a> **`SM80_Device_GemmGrouped_scheduler, 64x64x32_32x32x32`**。测试体实际使用的元素/中间表示为 `int32_t`, `int64_t`；固定的参数 `kThreadblockShapeM`=`64`, `kThreadblockShapeN`=`64`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/gemm_grouped_sm80.cu#L240)

<a id="test-6291d69b1051d2"></a> **`SM80_Device_GemmGrouped_scheduler, 64x64x32_32x32x32`**。测试体实际使用的元素/中间表示为 `int32_t`, `int64_t`；固定的参数 `kThreadblockShapeM`=`64`, `kThreadblockShapeN`=`64`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/gemm_grouped_sm80.cu#L240)

<a id="test-76445b4fcbc7d2"></a> **`SM80_Device_Gemm_tf32t_tf32n_f32n_tensor_op_f32, 128x128x32_64x64x64_profiling`**。参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L137)

<a id="test-87212066ba935e"></a> **`SM80_Device_Gemm_tf32t_tf32n_f32n_tensor_op_f32, 128x128x32_64x64x64_profiling`**。参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/device/sm80_gemm_tf32_tf32_f32_tensor_op_f32.cu#L137)

[返回SM80 gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-85b76dd0b)
