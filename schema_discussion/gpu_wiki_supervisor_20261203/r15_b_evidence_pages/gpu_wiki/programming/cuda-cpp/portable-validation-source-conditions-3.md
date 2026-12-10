# PORTABLE · 输入与测试条件（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-dab353c503cfc"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L211)

<a id="rule-38c43e8f2ef38"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L217)

<a id="rule-b42e3c5017d8b"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L223)

<a id="rule-fb9abe94a301a"></a> `CuTe_core / CompactRowMajor_Dynamic`。测试要求 `(compact_row_major(test) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/compact_xmajor.cpp#L229)

<a id="rule-95808b0b5b684"></a> `bfloat16_t / host_conversion`。测试要求 `7 == static_cast<int>(7_bf16)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L156)

<a id="rule-25fe1effd3b77"></a> `bfloat16_t / host_conversion`。测试要求 `7 == static_cast<int>(7_bf16)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L156)

<a id="rule-61686cb08c92d"></a> `float_e4m3_t / host_conversion`。测试要求 `7 == static_cast<int>(7_fe4m3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L71)

<a id="rule-4ebf4ad0db6c4"></a> `float_e4m3_t / host_conversion`。测试要求 `7 == static_cast<int>(7_fe4m3)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L71)

<a id="rule-b6348115df0bf"></a> `float_e5m2_t / host_conversion`。测试要求 `7 == static_cast<int>(7_fe5m2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L102)

<a id="rule-95d81d9f67ac3"></a> `float_e5m2_t / host_conversion`。测试要求 `7 == static_cast<int>(7_fe5m2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L102)

<a id="rule-baafa67069f8b"></a> `half_t / host_conversion`。测试要求 `7 == static_cast<int>(7_hf)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/half.cu#L64)

<a id="rule-cca07dbc8db50"></a> `half_t / host_conversion`。测试要求 `7 == static_cast<int>(7_hf)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/half.cu#L64)

<a id="rule-a8339f66d1a8f"></a> `tfloat32_t / host_conversion`。测试要求 `7 == static_cast<int>(7_tf32)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L65)

<a id="rule-99b2d2b2dd900"></a> `tfloat32_t / host_conversion`。测试要求 `7 == static_cast<int>(7_tf32)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L65)

<a id="rule-216ce0cd7b2db"></a> `Matrix / product_4x4`。测试要求 `A.row(i).dot(B.column(j)) + c == D.at(i, j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/matrix.cu#L199)

<a id="rule-03fccc223ea50"></a> `Matrix / product_4x4`。测试要求 `A.row(i).dot(B.column(j)) + c == D.at(i, j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/matrix.cu#L199)

<a id="rule-1bc27216efaef"></a> `float_e4m3_t / host_conversion`。测试要求 `FP8() == 0.0_fe4m3` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L67)

<a id="rule-854f5ef71058c"></a> `float_e4m3_t / host_conversion`。测试要求 `FP8() == 0.0_fe4m3` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L67)

<a id="rule-91b2efa18af97"></a> `float_e5m2_t / host_conversion`。测试要求 `FP8() == 0.0_fe5m2` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L98)

<a id="rule-074d581044c2e"></a> `float_e5m2_t / host_conversion`。测试要求 `FP8() == 0.0_fe5m2` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L98)

<a id="rule-b7bff3ecb25ca"></a> `float_e4m3_t / host_conversion`。测试要求 `FP8(7) == 7_fe4m3` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L70)

<a id="rule-f15cf4c781a30"></a> `float_e4m3_t / host_conversion`。测试要求 `FP8(7) == 7_fe4m3` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L70)

<a id="rule-24c904da53154"></a> `float_e5m2_t / host_conversion`。测试要求 `FP8(7) == 7_fe5m2` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L101)

<a id="rule-257e3e2fce30c"></a> `float_e5m2_t / host_conversion`。测试要求 `FP8(7) == 7_fe5m2` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L101)

<a id="rule-d9f976946016d"></a> `Reduction_TensorReduce / nhwc_maximum_c_f32x4`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( -std::numeric_limits<float>::max() )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L343)

<a id="rule-4ab1b11191b14"></a> `Reduction_TensorReduce / nhwc_maximum_c_f32x4`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( -std::numeric_limits<float>::max() )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L343)

<a id="rule-da90ee4af0726"></a> `Reduction_TensorReduce / nhwc_ANY_c_s32`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( ElementCompute(0) )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L395)

<a id="rule-e99cf92edc64c"></a> `Reduction_TensorReduce / nhwc_ANY_c_f32`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( ElementCompute(0) )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L447)

<a id="rule-a2d38139f72cf"></a> `Reduction_TensorReduce / nhwc_ANY_c_s32`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( ElementCompute(0) )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L395)

<a id="rule-252d247d422d8"></a> `Reduction_TensorReduce / nhwc_ANY_c_f32`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( ElementCompute(0) )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L447)

<a id="rule-b8cd334a1868f"></a> `Reduction_TensorReduce / nhwc_ALL_c_s32`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( ElementCompute(1) )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L421)

<a id="rule-8d080013876f9"></a> `Reduction_TensorReduce / nhwc_ALL_c_f32`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( ElementCompute(1) )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L473)

<a id="rule-9da496d8a68be"></a> `Reduction_TensorReduce / nhwc_ALL_c_s32`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( ElementCompute(1) )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L421)

<a id="rule-ec3b02cb27f1e"></a> `Reduction_TensorReduce / nhwc_ALL_c_f32`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( ElementCompute(1) )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L473)

<a id="rule-f23c9416dbfc7"></a> `Reduction_TensorReduce / nhwc_minimum_c_f32x4`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( std::numeric_limits<float>::max() )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L369)

<a id="rule-6d18d81501f6e"></a> `Reduction_TensorReduce / nhwc_minimum_c_f32x4`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>( std::numeric_limits<float>::max() )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L369)

<a id="rule-90f46117dcb5a"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x1`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L187)

<a id="rule-0f43dca4730b9"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x1_f16x1`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L213)

<a id="rule-d5a5e7b8666fa"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x2`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L239)

<a id="rule-81f22dbe3e475"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x2_f16x2`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L265)

<a id="rule-fa0cf3f343634"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x4`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L291)

<a id="rule-b0f3bc2beede7"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x4_f16x4`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L317)

<a id="rule-9ee7b459a7f55"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x1`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L187)

<a id="rule-4a900daceb82c"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x1_f16x1`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L213)

<a id="rule-274df4c66f540"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x2`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L239)

<a id="rule-5397dd2bdb407"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x2_f16x2`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L265)

<a id="rule-4d3afa064564c"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x4`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L291)

<a id="rule-1766297edc04b"></a> `Reduction_TensorReduce / nhwc_reduce_c_f32x4_f16x4`。测试驱动 `TestAllReduction_NHWC_reduce_c<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L317)

<a id="rule-cc7b8a37b1cc7"></a> `Reduction_TensorReduce / nhwc_maximum_w_cf32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>( -std::numeric_limits<float>::max() )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L314)

<a id="rule-9b9ce810e1eeb"></a> `Reduction_TensorReduce / nhwc_maximum_w_cf32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>( -std::numeric_limits<float>::max() )` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L314)

<a id="rule-e0963893bbf22"></a> `Reduction_TensorReduce / nhwc_AND_w_s32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(0xffffffff)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L390)

<a id="rule-d32683508d3a8"></a> `Reduction_TensorReduce / nhwc_AND_w_s32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(0xffffffff)` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L390)

<a id="rule-9f0cc4b0ad9fb"></a> `Reduction_TensorReduce / nhwc_ANY_w_s32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(ElementCompute(0))` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L442)

<a id="rule-e01cfe44cf395"></a> `Reduction_TensorReduce / nhwc_ANY_w_f32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(ElementCompute(0))` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L494)

<a id="rule-9b5f263baa746"></a> `Reduction_TensorReduce / nhwc_ANY_w_s32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(ElementCompute(0))` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L442)

<a id="rule-8e0dcb288bbdf"></a> `Reduction_TensorReduce / nhwc_ANY_w_f32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(ElementCompute(0))` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L494)

<a id="rule-634e09ef21613"></a> `Reduction_TensorReduce / nhwc_ALL_w_s32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(ElementCompute(1))` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L468)

<a id="rule-96d46cd19c185"></a> `Reduction_TensorReduce / nhwc_ALL_w_f32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(ElementCompute(1))` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L520)

<a id="rule-fdb22b3889fc7"></a> `Reduction_TensorReduce / nhwc_ALL_w_s32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(ElementCompute(1))` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L468)

<a id="rule-15505b9c72ac9"></a> `Reduction_TensorReduce / nhwc_ALL_w_f32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(ElementCompute(1))` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L520)

<a id="rule-1d245f54b82a4"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x8_f16x8`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L194)

<a id="rule-483b082a49b73"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x2_f16x2`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L218)

<a id="rule-42d469c4e38c4"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x1_f16x1`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L242)

<a id="rule-7d37a453da6b2"></a> `Reduction_TensorReduce / nhwc_reduce_w_s32x4`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L264)

<a id="rule-f7318d6325522"></a> `Reduction_TensorReduce / nhwc_reduce_w_cf32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L288)

<a id="rule-1c21c45a07e08"></a> `Reduction_TensorReduce / nhwc_XOR_w_u32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L364)

<a id="rule-b76b22eb216bf"></a> `Reduction_TensorReduce / nhwc_OR_w_u32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L416)

<a id="rule-07ad910c9df4a"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x8_f16x8`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L194)

<a id="rule-9a2c54cd77ecd"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x2_f16x2`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L218)

<a id="rule-35a39466e14fd"></a> `Reduction_TensorReduce / nhwc_reduce_w_f32x1_f16x1`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L242)

<a id="rule-b44ac91d09e80"></a> `Reduction_TensorReduce / nhwc_reduce_w_s32x4`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L264)

<a id="rule-009d859408796"></a> `Reduction_TensorReduce / nhwc_reduce_w_cf32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L288)

<a id="rule-a3c789de2a66e"></a> `Reduction_TensorReduce / nhwc_XOR_w_u32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L364)

<a id="rule-3a0874bb43a33"></a> `Reduction_TensorReduce / nhwc_OR_w_u32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>()` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L416)

<a id="rule-d72a55ad98817"></a> `Reduction_TensorReduce / nhwc_minimum_w_cf32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(std::numeric_limits<float>::max())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L338)

<a id="rule-718c777c3c218"></a> `Reduction_TensorReduce / nhwc_minimum_w_cf32`。测试驱动 `TestAllReduction_NHWC_reduce_w<TensorReduction>(std::numeric_limits<float>::max())` 必须返回 true。它检查该实例规定的问题集；实际运行记录另行判断。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L338)

<a id="rule-970b334ea46cd"></a> `complex / exp_f32`。测试要求 `std::abs(g_r - e_r) < tolerance && std::abs(g_i - e_i) < tolerance` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L125)

<a id="rule-218441f097775"></a> `complex / exp_f32`。测试要求 `std::abs(g_r - e_r) < tolerance && std::abs(g_i - e_i) < tolerance` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/core/complex.cu#L124)

<a id="rule-452da0a07df62"></a> `complex / exp_f32`。测试要求 `std::abs(g_r - e_r) < tolerance && std::abs(g_i - e_i) < tolerance` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/complex.cu#L125)

<a id="rule-48798e3a5eb62"></a> `Quaternion / add_f32`。测试要求 `q2.x() == 1 && q2.y() == 1 && q2.z() == 1 && q2.w() == 3` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L55)

<a id="rule-92e5361b1230a"></a> `Quaternion / rotation`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L73)

<a id="rule-bb65f443a5dae"></a> `Quaternion / rotation_inv`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(-v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L90)

<a id="rule-7139b008f2b2d"></a> `Quaternion / spinor_rotation`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L107)

<a id="rule-3a61117ac3573"></a> `Quaternion / spinor_rotation_inv`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(-v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L124)

<a id="rule-cccab1025b71f"></a> `Quaternion / as_rotation_matrix3x3`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L141)

<a id="rule-84848b48e9808"></a> `Quaternion / as_rotation_matrix4x4`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon && std::abs(v.at(3)) > (1 - epsilon)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/quaternion.cu#L159)

<a id="rule-9db98490f970d"></a> `Quaternion / add_f32`。测试要求 `q2.x() == 1 && q2.y() == 1 && q2.z() == 1 && q2.w() == 3` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L55)

<a id="rule-0050e1cbfd56e"></a> `Quaternion / rotation`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L73)

<a id="rule-a3a65cd8f26c2"></a> `Quaternion / rotation_inv`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(-v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L90)

<a id="rule-f5fcbfbe6d61f"></a> `Quaternion / spinor_rotation`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L107)

<a id="rule-88459f99d70ad"></a> `Quaternion / spinor_rotation_inv`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(-v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L124)

<a id="rule-f90b142e8e815"></a> `Quaternion / as_rotation_matrix3x3`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L141)

<a id="rule-1eebd0cb8d960"></a> `Quaternion / as_rotation_matrix4x4`。测试要求 `std::abs(v.at(0)) < epsilon && std::abs(v.at(1)) > (1 - epsilon) && std::abs(v.at(2)) < epsilon && std::abs(v.at(3)) > (1 - epsilon)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/quaternion.cu#L159)

<a id="rule-1fc01779502c6"></a> `CuTe_core / Logical_divide`。测试要求 `bool( shape(result) == make_shape (_64{}, make_shape ( _2{}, 4)))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L240)

<a id="rule-64675daa7a867"></a> `CuTe_core / Logical_divide`。测试要求 `bool( shape(result) == make_shape (_64{}, make_shape ( _2{}, 4)))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L238)

<a id="rule-eb7b73eaf7e7c"></a> `CuTe_core / Logical_divide`。测试要求 `bool( shape(result) == make_shape (_64{}, make_shape ( _2{}, 4)))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/logical_divide.cpp#L240)

<a id="rule-d2b96ee67ca8a"></a> 测试要求 `bool(complement(complement(result,cosize(layout)),cotarget) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/complement.cpp#L74)

<a id="rule-1afcf87a5c44a"></a> 测试要求 `bool(complement(complement(result,cosize(layout)),cotarget) == result)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/complement.cpp#L74)

<a id="rule-59839609d0398"></a> `CuTe_core / Logical_divide`。测试要求 `bool(stride(result) == make_stride( _1{}, make_stride(_64{},_128{})))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/logical_divide.cpp#L241)

<a id="rule-0f250e947acef"></a> `CuTe_core / Logical_divide`。测试要求 `bool(stride(result) == make_stride( _1{}, make_stride(_64{},_128{})))` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/logical_divide.cpp#L239)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
