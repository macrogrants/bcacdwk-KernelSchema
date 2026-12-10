# PORTABLE · 输入与测试条件（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d93d08c3f6632"></a> `bfloat16_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L167)

<a id="rule-ed79ba0148fe3"></a> `float_e4m3_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L112)

<a id="rule-ec26e3f082ecf"></a> `float_e5m2_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L124)

<a id="rule-4016536d9a4dd"></a> `float_e4m3_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L112)

<a id="rule-8816075110262"></a> `float_e5m2_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L124)

<a id="rule-80c270dfbc4c5"></a> `half_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/half.cu#L75)

<a id="rule-a2e86af867a07"></a> `half_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/half.cu#L75)

<a id="rule-ddcb31f83d571"></a> `tfloat32_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L76)

<a id="rule-a13b5423ca218"></a> `tfloat32_t / host_arithmetic`。测试要求 `static_cast<int>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L76)

<a id="rule-591d933f304df"></a> `bfloat16_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/bfloat16.cu#L147)

<a id="rule-89932a09bee31"></a> `bfloat16_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/bfloat16.cu#L147)

<a id="rule-50164fc88a308"></a> `float_e4m3_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L56)

<a id="rule-ecf639a0f0d5a"></a> `float_e5m2_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L87)

<a id="rule-7175d2259df00"></a> `float_e4m3_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L56)

<a id="rule-657065e8ac913"></a> `float_e5m2_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L87)

<a id="rule-68499da246bce"></a> `half_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/half.cu#L55)

<a id="rule-92a1fab9f40d0"></a> `half_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/half.cu#L55)

<a id="rule-921939bc35d68"></a> `tfloat32_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/tfloat32.cu#L56)

<a id="rule-a4e13e9ebb8e0"></a> `tfloat32_t / host_conversion`。测试要求 `static_cast<int>(x) == i` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/tfloat32.cu#L56)

<a id="rule-9db255bb525f1"></a> `uint128_t / host_arithmetic`。测试要求 `static_cast<uint64_t>(x * static_cast<uint64_t>(y)) == (i * j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/uint128.cu#L61)

<a id="rule-e447082cc3ad7"></a> `uint128_t / host_arithmetic`。测试要求 `static_cast<uint64_t>(x * static_cast<uint64_t>(y)) == (i * j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L61)

<a id="rule-d363b1258d039"></a> `uint128_t / host_arithmetic`。测试要求 `static_cast<uint64_t>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/uint128.cu#L60)

<a id="rule-1408aa575cd49"></a> `uint128_t / host_arithmetic`。测试要求 `static_cast<uint64_t>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/uint128.cu#L60)

<a id="rule-0de7b216b5c7c"></a> `uint128_t / host_arithmetic`。测试要求 `static_cast<uint64_t>(x + y) == (i + j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L60)

<a id="rule-2bfc4a2e2d603"></a> `uint128_t / host_arithmetic`。测试要求 `static_cast<uint64_t>(x / static_cast<uint64_t>(y)) == (i / j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/unit/core/uint128.cu#L64)

<a id="rule-422f4bb213e1f"></a> `uint128_t / host_arithmetic`。测试要求 `static_cast<uint64_t>(x / static_cast<uint64_t>(y)) == (i / j)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/uint128.cu#L64)

<a id="rule-f7885a70040c2"></a> `float_e4m3_t / host_conversion`。测试要求 `static_cast<unsigned>(z) == u` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/float8.cu#L62)

<a id="rule-e09d80fc3e69d"></a> `float_e4m3_t / host_conversion`。测试要求 `static_cast<unsigned>(z) == u` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/float8.cu#L62)

<a id="rule-53610aff5bf40"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/kernel/filter_format_transformer.cu#L170)

<a id="rule-73d220e3b6a9a"></a> 测试要求 `status == cutlass::Status::kSuccess` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/transform/kernel/filter_format_transformer.cu#L170)

<a id="rule-c16e0eb15d825"></a> `TensorReduce / norm_nhwc_f32`。测试要求 `std::abs(host_norm - device_norm) < 0.001 && std::abs(computed_norm - host_norm) < 0.001` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L103)

<a id="rule-784228e4ec292"></a> `TensorReduce / norm_nhwc_f16`。测试要求 `std::abs(host_norm - device_norm) < 0.001 && std::abs(computed_norm - host_norm) < 0.001` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L143)

<a id="rule-84bda2ebdc4f9"></a> `TensorReduce / norm_nhwc_f32`。测试要求 `std::abs(host_norm - device_norm) < 0.001 && std::abs(computed_norm - host_norm) < 0.001` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L103)

<a id="rule-62a3f76fece40"></a> `TensorReduce / norm_nhwc_f16`。测试要求 `std::abs(host_norm - device_norm) < 0.001 && std::abs(computed_norm - host_norm) < 0.001` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L143)

<a id="rule-3f55d40187052"></a> `TensorReduce / norm_rowmajor_f32`。测试要求 `std::abs(host_norm - device_norm) < 0.001` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L65)

<a id="rule-eb2b3d66414b8"></a> `TensorReduce / norm_rowmajor_f32`。测试要求 `std::abs(host_norm - device_norm) < 0.001` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L65)

<a id="rule-14c5ad4ba16b8"></a> `TensorReduce / norm_diff_nhwc_f32`。测试要求 `std::abs(host_norm - device_norm) < 0.001f` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L191)

<a id="rule-a5d0787167c8e"></a> `TensorReduce / norm_diff_nhwc_f16`。测试要求 `std::abs(host_norm - device_norm) < 0.001f` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/util/tensor_reduce.cu#L238)

<a id="rule-8dc7fe677a3ff"></a> `TensorReduce / norm_diff_nhwc_f32`。测试要求 `std::abs(host_norm - device_norm) < 0.001f` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L191)

<a id="rule-84a210cd2975e"></a> `TensorReduce / norm_diff_nhwc_f16`。测试要求 `std::abs(host_norm - device_norm) < 0.001f` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/util/tensor_reduce.cu#L238)

<a id="rule-de8a949c0ba3f"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_2d_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L80)

<a id="rule-582d43af99eaf"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_2d_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L80)

<a id="rule-ba8e47dcac0c0"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_2d_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L80)

<a id="rule-294089ee96b99"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_3d_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L86)

<a id="rule-19c10b325ea73"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_3d_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L86)

<a id="rule-db4d45a803980"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_3d_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L86)

<a id="rule-efee8d4cafeb6"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_3h_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/tuple.cpp#L92)

<a id="rule-567b6479546d1"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_3h_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/tuple.cpp#L92)

<a id="rule-378593e4976bc"></a> `CuTe_core / Tuple`。测试要求 `std::is_empty<tuple_3h_s_type>::value` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/cute/core/tuple.cpp#L92)

<a id="rule-35980905ac89e"></a> `SM90_nvrtc_kernel / Contraction`。测试要求 `test::nvrtc::thread::TestbedKernel::compile( "nvrtc::thread::ContractionKernel<" "cutlass::bfloat16_t, cutlass::bfloat16_t, cutlass::bfloat16_t," "cute::Shape<cute::Shape<cute::_8, cute::_8>, cute::Shape<cute::_16, cute::_8>, cute::Shape<cute::_8, cute::_8>>," "cute::Shape<cute::_1, cute::_2, cute::_1>," "true, true," "10, 10, 10, 10>::Kernel", { std::begin(nvrtc_opts), std::end(nvrtc_opts) } )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/nvrtc/thread/nvrtc_contraction.cu#L59)

<a id="rule-993d428d3d939"></a> `SM90_nvrtc_kernel / Contraction`。测试要求 `test::nvrtc::thread::TestbedKernel::compile( "nvrtc::thread::ContractionKernel<" "cutlass::bfloat16_t, cutlass::bfloat16_t, cutlass::bfloat16_t," "cute::Shape<cute::Shape<cute::_8, cute::_8>, cute::Shape<cute::_16, cute::_8>, cute::Shape<cute::_8, cute::_8>>," "cute::Shape<cute::_1, cute::_2, cute::_1>," "true, true," "10, 10, 10, 10>::Kernel", { std::begin(nvrtc_opts), std::end(nvrtc_opts) } )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/nvrtc/thread/nvrtc_contraction.cu#L59)

<a id="rule-ed337e9a61873"></a> `SM90_nvrtc_kernel / Contraction`。测试要求 `test::nvrtc::thread::TestbedKernel::compile( "nvrtc::thread::ContractionKernel<" "cutlass::bfloat16_t, cutlass::bfloat16_t, cutlass::bfloat16_t," "cute::Shape<cute::Shape<cute::_8, cute::_8>, cute::Shape<cute::_16, cute::_8>, cute::Shape<cute::_8, cute::_8>>," "cute::Shape<cute::_1, cute::_2, cute::_1>," "true, true," "10, 10, 10, 10>::Kernel", { nvrtc_opts, nvrtc_opts + 5 } )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/nvrtc/thread/nvrtc_contraction.cu#L56)

<a id="rule-cad7168d9353c"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a , a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L117)

<a id="rule-0dc8124c23f30"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a , a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L161)

<a id="rule-85d953baf1f4a"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a , a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L117)

<a id="rule-d4a31b7a4d483"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a , a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L161)

<a id="rule-41f9351885364"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, Int<128>{})` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L194)

<a id="rule-a0b0df5dbbca4"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, Int<128>{})` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L194)

<a id="rule-687f54e051682"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, Tile<Layout<_8,_2>, _32>{})` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L195)

<a id="rule-1c92b608df0ef"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, Tile<Layout<_8,_2>, _32>{})` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L195)

<a id="rule-4d80af13b8225"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, a)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L108)

<a id="rule-88625d272edd2"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, a)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L152)

<a id="rule-107a1ab2cafac"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, a)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L108)

<a id="rule-47a7a2a32b75e"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, a)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L152)

<a id="rule-bf9c6cdd1a7d1"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, c)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L112)

<a id="rule-0e650f407eea1"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, c)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L156)

<a id="rule-8c14d8bf6d13d"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, c)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L112)

<a id="rule-71c0a1831de81"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a, c)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L156)

<a id="rule-4a5d937af81a3"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L116)

<a id="rule-2bf1c0e8f612e"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L160)

<a id="rule-7472a353156e7"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L116)

<a id="rule-85693f9e64869"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L160)

<a id="rule-aa5647d8c1d78"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, a )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L118)

<a id="rule-f1a6e47bdacc4"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, a )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L162)

<a id="rule-7df9ef7fbd468"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, a )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L118)

<a id="rule-d8dd8b63f36ea"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, a )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L162)

<a id="rule-6b8610886adbe"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, c )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L120)

<a id="rule-8fc756348390e"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, c )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L164)

<a id="rule-c5602b8fb970a"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, c )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L120)

<a id="rule-5d8594ce55e49"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a0, c )` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L164)

<a id="rule-44fe8379a3354"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a1, a1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L125)

<a id="rule-bd959388eb884"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a1, a1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L169)

<a id="rule-47a4dde8f4210"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a1, a1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L125)

<a id="rule-155bb9a6b8394"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a1, a1)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L169)

<a id="rule-e50a5dd6fdf69"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a2, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L136)

<a id="rule-92f86fc0a1dba"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a2, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L180)

<a id="rule-b041ebd78a3f6"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a2, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L136)

<a id="rule-095a1b59064d9"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a2, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L180)

<a id="rule-4361f65dbadb4"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a2, a2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L132)

<a id="rule-48ae2f581c6e2"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a2, a2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L176)

<a id="rule-ff4d80765eccd"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a2, a2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L132)

<a id="rule-2cdd24612ba54"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a2, a2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L176)

<a id="rule-0febc746aba46"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a3, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L143)

<a id="rule-5552ed3932440"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a3, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L187)

<a id="rule-84b996fc69970"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a3, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L143)

<a id="rule-82d5d3d3102f0"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a3, a0)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L187)

<a id="rule-6bd41de76b17e"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a3, a2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L145)

<a id="rule-665b9163b7867"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a3, a2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/int_tuple.cpp#L189)

<a id="rule-0a691423fceba"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a3, a2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L145)

<a id="rule-0a0c0ab041494"></a> `CuTe_core / Divides`。测试要求 `test_evenly_divides(a3, a2)` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cute/core/int_tuple.cpp#L189)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
