# PORTABLE gemm · 测试驱动与形状（2）

先确认测试驱动的形状、布局和类型。合成参数证明本体要求怎样调用与比较；实际在卡上跑通需要同版日志。

<a id="test-bc58ae5bb6687c"></a> **`NumericConversion, fe5m2_to_fe4m3_2_elements`**。数值转换从 `float_e5m2_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L411)

<a id="test-15ab95779e75e8"></a> **`NumericConversion, fe5m2_to_fe4m3_array`**。数值转换从 `float_e5m2_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float_e4m3_t`；固定的参数 `kN`=`27`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L420)

<a id="test-0be6b1b457f168"></a> **`NumericConversion, fe5m2_to_fe4m3_rn`**。数值转换从 `float_e5m2_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e5m2_t`, `float_e4m3_t`；固定的参数 `kN`=`1`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L402)

<a id="test-fa1f60f3cd2233"></a> **`NumericConversion, int2b_t_to_fe4m3_t_array_4`**。数值转换从 `int2b_t` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`；固定的参数 `kN`=`4`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L613)

<a id="test-ccfd27de302039"></a> **`NumericConversion, int4b_t_to_fe5m2_t_array_4`**。数值转换从 `int4b_t` 到 `float_e5m2_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `int4b_t`, `float_e5m2_t`；固定的参数 `kN`=`4`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L595)

<a id="test-b0532fcfc7efe4"></a> **`NumericConversion, int_to_fe4m3_t_array_32`**。数值转换从 `int` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`；固定的参数 `kN`=`32`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L631)

<a id="test-8ee8916744fc56"></a> **`NumericConversion, int_to_fe4m3_t_array_4`**。数值转换从 `int` 到 `float_e4m3_t`，由转换测试驱动在目标元素类型上比较；测试体实际使用的元素/中间表示为 `float_e4m3_t`；固定的参数 `kN`=`4`；以 `test::core::kernel::run_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/numeric_conversion.cu#L604)

<a id="test-a02b03ed778545"></a> **`PredicateVector, Basic`**。固定的参数 `Bits`=`32`, `Words`=`(Bits + 31) / 32`；检查方式为 `EXPECT_EQ`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/predicate_vector.cu#L80)

<a id="test-9090f5144591a6"></a> **`Quaternion, add_f32`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L48)

<a id="test-e3a4e063c2a288"></a> **`Quaternion, as_rotation_matrix3x3`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L133)

<a id="test-babb8312b0ddbc"></a> **`Quaternion, as_rotation_matrix4x4`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L151)

<a id="test-6046ef4a14e8d6"></a> **`Quaternion, rotation`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L65)

<a id="test-7c51b1439b4c7b"></a> **`Quaternion, rotation_inv`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L82)

<a id="test-5f177c075ad133"></a> **`Quaternion, spinor_rotation`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L99)

<a id="test-442745bc817f33"></a> **`Quaternion, spinor_rotation_inv`**。测试体实际使用的元素/中间表示为 `float`；检查方式为 `EXPECT_TRUE`。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L116)

<a id="test-c1dae8160fe390"></a> **`Reduce_thread_device, Reduce_half_t_1`**。使用的专门测试/构造类型为 `Testbed_reduce_device`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/reduction_thread.cu#L42)

<a id="test-4bfa4204d6e071"></a> **`Reduce_thread_device, Reduce_half_t_16`**。使用的专门测试/构造类型为 `Testbed_reduce_device`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/reduction_thread.cu#L50)

<a id="test-b6b8a9eca911af"></a> **`Reduce_thread_device, Reduce_half_t_31`**。使用的专门测试/构造类型为 `Testbed_reduce_device`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/reduction_thread.cu#L58)

<a id="test-2e938ced049101"></a> **`Reduce_thread_host, Reduce_float_1`**。测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed_reduce_host`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/reduction_thread.cu#L67)

<a id="test-677fa9787a9656"></a> **`Reduce_thread_host, Reduce_float_16`**。测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed_reduce_host`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/reduction_thread.cu#L75)

<a id="test-437c8ca19cc5de"></a> **`Reduce_thread_host, Reduce_half_t_1`**。使用的专门测试/构造类型为 `Testbed_reduce_host`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/reduction_thread.cu#L84)

<a id="test-55270b3819149e"></a> **`Reduce_thread_host, Reduce_half_t_16`**。使用的专门测试/构造类型为 `Testbed_reduce_host`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/thread/reduction_thread.cu#L92)

<a id="test-fcfdbbe44b9f19"></a> **`SM50_Dgemm_thread, col_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L177)

<a id="test-c6e7a01f513b31"></a> **`SM50_Dgemm_thread, col_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L177)

<a id="test-20778ed675b642"></a> **`SM50_Dgemm_thread, row_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L190)

<a id="test-1c7e590692a6af"></a> **`SM50_Dgemm_thread, row_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `double`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L190)

<a id="test-16c1af6627058b"></a> **`SM50_Sgemm_thread, col_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L149)

<a id="test-2ad4bc41eae3a5"></a> **`SM50_Sgemm_thread, col_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L149)

<a id="test-0c62cd25290a9f"></a> **`SM50_Sgemm_thread, col_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L123)

<a id="test-d1a7a3ab777633"></a> **`SM50_Sgemm_thread, col_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L123)

<a id="test-2f6d34d38bf824"></a> **`SM50_Sgemm_thread, col_row_3x4x2`**。模板实例中的 M/N/K 形状为 3×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L71)

<a id="test-564a6950d24b11"></a> **`SM50_Sgemm_thread, col_row_3x4x2`**。模板实例中的 M/N/K 形状为 3×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L71)

<a id="test-12b0752434223e"></a> **`SM50_Sgemm_thread, col_row_4x4x2`**。模板实例中的 M/N/K 形状为 4×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L84)

<a id="test-dfee139f90ae9d"></a> **`SM50_Sgemm_thread, col_row_4x4x2`**。模板实例中的 M/N/K 形状为 4×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L84)

<a id="test-868615c1b30440"></a> **`SM50_Sgemm_thread, col_row_4x5x3`**。模板实例中的 M/N/K 形状为 4×5×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L110)

<a id="test-e7cc1056d9487d"></a> **`SM50_Sgemm_thread, col_row_4x5x3`**。模板实例中的 M/N/K 形状为 4×5×3（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L110)

<a id="test-a770f5b54e700b"></a> **`SM50_Sgemm_thread, row_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L136)

<a id="test-5517f7a24698aa"></a> **`SM50_Sgemm_thread, row_col`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L136)

<a id="test-4aa03fcbba20a8"></a> **`SM50_Sgemm_thread, row_col_4x4x2`**。模板实例中的 M/N/K 形状为 4×4×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L97)

<a id="test-a794876a898bfe"></a> **`SM50_Sgemm_thread, row_col_4x4x2`**。模板实例中的 M/N/K 形状为 4×4×2（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L97)

<a id="test-8fa33851b380b3"></a> **`SM50_Sgemm_thread, row_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L162)

<a id="test-504dbf5f467ce0"></a> **`SM50_Sgemm_thread, row_row`**。模板实例中的 M/N/K 形状为 8×8×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L162)

<a id="test-ec64aa3a9690e6"></a> **`SM50_Sgemm_thread_nvrtc, DISABLED_col_row_3x4x2`**。模板实例中的 M/N/K 形状为 3×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_gemm.cu#L56)

<a id="test-f29663121d3853"></a> **`SM50_Sgemm_thread_nvrtc, DISABLED_col_row_3x4x2`**。模板实例中的 M/N/K 形状为 3×4×2（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；使用的专门测试/构造类型为 `Testbed`；实例通过 run() 启动测试驱动。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_gemm.cu#L56)

<a id="test-c3eee6d7d83d91"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_crc_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L570)

<a id="test-9dde2204ca9f86"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_crc_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L570)

<a id="test-1788ecc36ff73b"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_crc_fp16_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L496)

<a id="test-4a2c2fc2233f60"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_crc_fp16_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L496)

<a id="test-a93327b2064292"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_crc_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L422)

<a id="test-acdb9abf660846"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_crc_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L422)

<a id="test-6edff280a34ff4"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_crc_i8_i32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L644)

<a id="test-a8717248870665"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_crc_i8_i32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L644)

<a id="test-7c052114f47a81"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcc_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L920)

<a id="test-58ded8c38b6de9"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcc_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L920)

<a id="test-f79195ca4eef02"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcc_fp16_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L846)

<a id="test-f1c89c127a0c7c"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcc_fp16_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L846)

<a id="test-927efa7fcad58f"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcc_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L772)

<a id="test-8682db0b41a4a5"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcc_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L772)

<a id="test-5be6f4169eaec3"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcc_i8_i32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L994)

<a id="test-3e6a770ffca896"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcc_i8_i32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L994)

<a id="test-7a9deeb34f8732"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcr_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L274)

<a id="test-ebff144bcbef5e"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcr_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L274)

<a id="test-ca049f903103c6"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcr_fp16_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L200)

<a id="test-3b5282744b422e"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcr_fp16_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L200)

<a id="test-55ccc22452a06b"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcr_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L72)

<a id="test-bdd5c6e82910f7"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcr_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L72)

<a id="test-481daf9b039242"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcr_i8_i32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L348)

<a id="test-9577e4dbb7e142"></a> **`SM50_batched_gemv, 1x256x256x64_1x64x4x8_1x4x4x8_rcr_i8_i32`**。模板实例中的 M/N/K 形状为 1×64×4, 1×4×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `int8_t`, `int32_t`；固定的参数 `kBatchTileSize`=`8`；送入驱动的问题形状为 `1, 256, 256, 64`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L348)

<a id="test-65e74b98571602"></a> **`SM50_batched_gemv, 1x64x24x4096_1x8x4x64_1x1x4x64_crc_alpha_beta_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×8×4, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 24, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L716)

<a id="test-2d8edccf77d0aa"></a> **`SM50_batched_gemv, 1x64x24x4096_1x8x4x64_1x1x4x64_crc_alpha_beta_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×8×4, 1×1×4（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 24, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L716)

<a id="test-31bd6675e5a3d8"></a> **`SM50_batched_gemv, 1x64x24x4096_1x8x4x64_1x1x4x64_rcc_alpha_beta_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×8×4, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 24, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L1066)

<a id="test-1671fe468dd35f"></a> **`SM50_batched_gemv, 1x64x24x4096_1x8x4x64_1x1x4x64_rcc_alpha_beta_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×8×4, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 24, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L1066)

<a id="test-be490431a0efd8"></a> **`SM50_batched_gemv, 1x64x24x4096_1x8x4x64_1x1x4x64_rcr_alpha_beta_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×8×4, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 24, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L144)

<a id="test-cbb0cb587efa24"></a> **`SM50_batched_gemv, 1x64x24x4096_1x8x4x64_1x1x4x64_rcr_alpha_beta_fp16_fp16`**。模板实例中的 M/N/K 形状为 1×8×4, 1×1×4（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 24, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L144)

<a id="test-fcd59fef9c4a5e"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_crc_alpha_beta_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L698)

<a id="test-d731b64205ce08"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_crc_alpha_beta_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L698)

<a id="test-2a5aa8356d90a4"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_crc_alpha_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L680)

<a id="test-210e49d55f718f"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_crc_alpha_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `ColumnMajor`, `RowMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L680)

<a id="test-86f6e3579320d4"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcc_alpha_beta_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L1048)

<a id="test-7e62773450ea69"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcc_alpha_beta_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L1048)

<a id="test-033b87cd801c28"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcc_alpha_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L1030)

<a id="test-abce762ada6b31"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcc_alpha_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L1030)

<a id="test-82608479944f57"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcr_alpha_beta_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L126)

<a id="test-c1177231b1b10f"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcr_alpha_beta_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/kernel/batched_gemv.cu#L126)

<a id="test-ebb0f15aaac8c0"></a> **`SM50_batched_gemv, 1x64x27x4096_1x8x1x64_1x1x1x64_rcr_alpha_fp32_fp32`**。模板实例中的 M/N/K 形状为 1×8×1, 1×1×1（按源码出现顺序）；参与的存储布局包括 `RowMajor`, `ColumnMajor`；测试体实际使用的元素/中间表示为 `float`；固定的参数 `kBatchTileSize`=`64`；送入驱动的问题形状为 `1, 64, 27, 4096`；以 `test::gemm::kernel::batched_gemv_kernel_test` 驱动比较。 [原测试体](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/kernel/batched_gemv.cu#L108)

[返回PORTABLE gemm 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-cf090e65c)
