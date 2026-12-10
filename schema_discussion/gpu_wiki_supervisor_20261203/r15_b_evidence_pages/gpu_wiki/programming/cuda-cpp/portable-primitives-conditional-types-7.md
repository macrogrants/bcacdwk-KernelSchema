# PORTABLE primitives · 复合类型与条件选择（7）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-c6d2ee5eab64908"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1213 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/layout.hpp#L1213)

<a id="pred-7983252f64e3f20"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1203 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1203)

<a id="pred-9ebd3f5da57056d"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1213 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L1213)

<a id="pred-920013da8fc692c"></a> `::conj_tester`。条件分支 (is_cuComplex) 生效时，（排除以下情形（编译期类型判定 `is_arithmetic` 必须对 `T` 成立））且（（编译期类型判定 `has_unqualified_conj` 必须对 `T` 成立）或（编译期类型判定 `has_cutlass_conj` 必须对 `T` 成立））。 [原特化第 385 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/complex.cu#L385)

<a id="pred-89ffeef0aba0f4f"></a> `::doActivationKernel`。（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（`IsNVFP4` 必须为真）。 [原特化第 2174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2174)

<a id="pred-57549e36f325a3d"></a> `::expandInputRowsKernel`。（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（`BlockScalingType` 取值等于 `TmaWarpSpecializedGroupedGemmInput::FpXBlockScalingType::NVFP4`）。 [原特化第 1466 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L1466)

<a id="pred-ed855ae9c4d607d"></a> `::extents_as`。编译分支 _CUDA___HIERARCHY_NATIVE_HIERARCHY_LEVEL_BASE_H，编译分支 _CCCL_HAS_CTK()，编译分支 _CCCL_CUDA_COMPILATION() 生效时，编译期类型判定 `__is_natively_reachable_hierarchy_level` 必须对 `_Level, _InLevel` 成立。 [原特化第 124 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/native_hierarchy_level_base.h#L124)

<a id="pred-fc7a1a4be9897df"></a> `::forward`。排除以下情形（编译期类型判定 `is_lvalue_reference` 必须对 `T` 成立）。 [原特化第 190 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/util/type_traits.hpp#L190)

<a id="pred-80b96086d14ac8d"></a> `::forward`。排除以下情形（编译期类型判定 `is_lvalue_reference` 必须对 `T` 成立）。 [原特化第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/type_traits.hpp#L190)

<a id="pred-f2bb5ea56435261"></a> `::fused_allreduce_allgather_kernel`。此特化执行编译期谓词 `is_valid_mode<args.use_local_tp, use_inter_tp>(mode)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 3426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3426)

<a id="pred-75d853c6b2b389b"></a> `::fused_allreduce_allgather_kernel`。此特化执行编译期谓词 `is_valid_op<args.use_local_tp, args.use_local_dp, use_inter_tp, use_inter_dp>(op)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 3424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3424)

<a id="pred-6add8536c48dc0c"></a> `::fused_allreduce_allgather_kernel`。调用判定 `is_valid_block_y` 的结果须为真；判定实参 `block_size_y, local_tp_size, local_dp_size, mode`。 [原特化第 3427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3427)

<a id="pred-39b757e21c95668"></a> `::fused_allreduce_allgather_kernel`。条件分支 (is_opt_waits_mode(mode))，前项的 else 分支，条件分支 (is_opt_bytes1_mode(mode))，前项的 else 分支 生效时，此特化执行编译期谓词 `is_opt_bytes2_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 3446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3446)

<a id="pred-28466d2b15c678b"></a> `::fused_allreduce_allgather_opt_bytes1_multi`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2855)

<a id="pred-abaafd9ed7dd54e"></a> `::fused_allreduce_allgather_opt_bytes1_multicast_single`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2610)

<a id="pred-e6acd18cbe78d40"></a> `::fused_allreduce_allgather_opt_bytes1_unicast_single`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && !args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2743 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2743)

<a id="pred-9a86bc3a8605a21"></a> `::fused_allreduce_allgather_opt_bytes2`。此特化执行编译期谓词 `is_opt_bytes2_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 3101 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3101)

<a id="pred-21fccf6f250076f"></a> `::fused_allreduce_allgather_opt_waits_multi`。此特化执行编译期谓词 `is_opt_waits_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2381 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2381)

<a id="pred-0584ae4356ad999"></a> `::fused_allreduce_allgather_opt_waits_single`。此特化执行编译期谓词 `is_opt_waits_mode(mode) && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2305 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2305)

<a id="pred-857ad9fd611b967"></a> `::fused_reducescatter_allreduce_kernel`。此特化执行编译期谓词 `is_valid_mode<args.use_local_tp, use_inter_tp>(mode)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 4697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4697)

<a id="pred-739a4308580e7a5"></a> `::fused_reducescatter_allreduce_kernel`。此特化执行编译期谓词 `is_valid_op<args.use_local_tp, args.use_local_dp, use_inter_tp, use_inter_dp>(op)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 4695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4695)

<a id="pred-50c6e51d6e55688"></a> `::fused_reducescatter_allreduce_kernel`。调用判定 `is_valid_block_y` 的结果须为真；判定实参 `block_size_y, local_tp_size, local_dp_size, mode`。 [原特化第 4698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4698)

<a id="pred-3f6e36bc4e163b1"></a> `::fused_reducescatter_allreduce_kernel`。条件分支 (is_opt_waits_mode(mode))，前项的 else 分支，条件分支 (is_opt_bytes1_mode(mode))，前项的 else 分支 生效时，此特化执行编译期谓词 `is_opt_bytes2_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 4717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4717)

<a id="pred-ff304d1145c222e"></a> `::fused_reducescatter_allreduce_opt_bytes1_multi`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 4069 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4069)

<a id="pred-870cbf8af125da5"></a> `::fused_reducescatter_allreduce_opt_bytes1_multicast_single`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 3821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3821)

<a id="pred-c3ff7d3160d6d55"></a> `::fused_reducescatter_allreduce_opt_bytes1_unicast_single`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && !args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 3953 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3953)

<a id="pred-cf4fba613ce808b"></a> `::fused_reducescatter_allreduce_opt_bytes2`。此特化执行编译期谓词 `is_opt_bytes2_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 4350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L4350)

<a id="pred-2a356556a9f7ad1"></a> `::fused_reducescatter_allreduce_opt_waits_multi`。此特化执行编译期谓词 `is_opt_waits_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 3527 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3527)

<a id="pred-8679f22170ca754"></a> `::fused_reducescatter_allreduce_opt_waits_single`。此特化执行编译期谓词 `is_opt_waits_mode(mode) && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 3457 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L3457)

<a id="pred-87e44acf069dc50"></a> `::grid_dims`。编译分支 _CUDA___HIERARCHY_LEVEL_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，此特化执行编译期谓词 `__detail::__dimensions_handler<_Dims>::__is_type_supported`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/level_dimensions.h#L183)

<a id="pred-bb9894b8984feb0"></a> `::hierarchy_add_level`。编译分支 _CUDA___HIERARCHY_HIERARCHY_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK()，条件分支 (__detail::__can_rhs_stack_on_lhs<__top_level, __level_type_of<__added_level>>)，前项的 else 分支 生效时，编译期类型判定 `__can_rhs_stack_on_lhs` 必须对 `__level_type_of<__added_level>, __bottom_level` 成立。 [原特化第 523 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/hierarchy_dimensions.h#L523)

<a id="pred-f75ff6c5a663c0e"></a> `::index_as`。编译分支 _CUDA___HIERARCHY_NATIVE_HIERARCHY_LEVEL_BASE_H，编译分支 _CCCL_HAS_CTK()，编译分支 _CCCL_CUDA_COMPILATION() 生效时，编译期类型判定 `__is_natively_reachable_hierarchy_level` 必须对 `_Level, _InLevel` 成立。 [原特化第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/native_hierarchy_level_base.h#L144)

<a id="pred-61cb668dc7d529d"></a> `::launch`。编译分支 _CUDAX__LAUNCH_LAUNCH，前项的 else 分支 生效时，编译期类型判定 `is_invocable` 必须对 `_Kernel, decay_t<transformed_device_argument_t<_Args>>...` 成立。 [原特化第 218 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__launch/launch.cuh#L218)

<a id="pred-95ff6c9ed57487a"></a> `::log_2`。要求无符号整数；实际模板参数 `T`。 [原特化第 323 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/numeric/math.hpp#L323)

<a id="pred-c28a4e93daf5688"></a> `::log_2`。要求无符号整数；实际模板参数 `T`。 [原特化第 323 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/math.hpp#L323)

<a id="pred-aaebd54b5d9f966"></a> `::main`。调用判定 `constexpr_test` 的结果须为真。 [原特化第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/ptr_in_range.pass.cpp#L84)

<a id="pred-10a3f5f03c7ab4a"></a> `::main`。调用判定 `test_constexpr` 的结果须为真。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/access_property_constexpr.pass.cpp#L48)

<a id="pred-b235888731656cd"></a> `::main`。调用判定 `test_constexpr` 的结果须为真。 [原特化第 212 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_get.pass.cpp#L212)

<a id="pred-0a0da9c2f32695c"></a> `::main`。调用判定 `test_constexpr` 的结果须为真。 [原特化第 354 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_structured_bindings.pass.cpp#L354)

<a id="pred-2a3825d89276b49"></a> `::main`。调用判定 `test_interleave_values` 的结果须为真。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_constexpr.pass.cpp#L58)

<a id="pred-9d5d0c5e78b4576"></a> `::main`。调用判定 `test_public_methods` 的结果须为真。 [原特化第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_constexpr.pass.cpp#L59)

<a id="pred-89d3e7e0e79905f"></a> `::main`。调用判定 `test_stateful` 的结果须为真。 [原特化第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L189)

<a id="pred-4a51504c899b555"></a> `::main`。编译分支 _CCCL_HAS_CONSTEXPR_BIT_CAST() 生效时，调用判定 `test_constexpr` 的结果须为真；判定实参 `1.0f`。 [原特化第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/decompose/get_exp.pass.cpp#L149)

<a id="pred-4cdc66c525ac45d"></a> `::main`。编译分支 _CCCL_HAS_CONSTEXPR_BIT_CAST() 生效时，调用判定 `test_constexpr` 的结果须为真；判定实参 `1.0f`。 [原特化第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/decompose/set_exp.pass.cpp#L188)

<a id="pred-13e2f9101540a1b"></a> `::main`。编译分支 defined(TEST_WORKAROUND_C1XX_BROKEN_ZA_CTOR_CHECK) 生效时，此特化执行编译期谓词 `!decltype(test(0))::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test.workarounds/c1xx_broken_za_ctor_check.pass.cpp#L37)

<a id="pred-cf16770015972fe"></a> `::main`。编译分支 defined(TEST_WORKAROUND_C1XX_BROKEN_ZA_CTOR_CHECK)，前项的 else 分支 生效时，此特化执行编译期谓词 `decltype(test(0))::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test.workarounds/c1xx_broken_za_ctor_check.pass.cpp#L39)

<a id="pred-c7549edbe2172cc"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 560 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/stride.hpp#L560)

<a id="pred-289ba9e60e9c776"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 575 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/stride.hpp#L575)

<a id="pred-c5a3aea9ac5dace"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 560 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L560)

<a id="pred-a216227ee87d86f"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Coord, Shape`。 [原特化第 575 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L575)

<a id="pred-e8a85c2e791018d"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Order, Coord`。 [原特化第 561 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/stride.hpp#L561)

<a id="pred-a2a576498da9e61"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Order, Coord`。 [原特化第 561 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L561)

<a id="pred-b8b3f7314cb5f1e"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Order, Shape`。 [原特化第 562 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/stride.hpp#L562)

<a id="pred-29407568e90c169"></a> `::make_coord_iterator`。两个层级形状的 mode 必须相容；实际模板参数 `Order, Shape`。 [原特化第 562 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/stride.hpp#L562)

<a id="pred-afdd14efe5c3ab1"></a> `::make_shared_resource`。编译分支 _CUDA___MEMORY_RESOURCE_SHARED_RESOURCE_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `synchronous_resource` 必须对 `_Resource` 成立。 [原特化第 287 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_resource/shared_resource.h#L287)

<a id="pred-8d53b3d50a3d6d7"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 400 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_impl.hpp#L400)

<a id="pred-6e0ba6586c8a79f"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 412 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_impl.hpp#L412)

<a id="pred-f5fde8f62e630ba"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 400 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L400)

<a id="pred-d03e5df90f97bb8"></a> `::make_tensor`。参数包中的元素按折叠运算逐项检查 `(not has_dereference<Args>::value && ...)`。 [原特化第 412 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L412)

<a id="pred-17d589df777ad1a"></a> `::make_tensor`。编译期类型判定 `has_dereference` 必须对 `Iterator` 成立。 [原特化第 411 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/tensor_impl.hpp#L411)

<a id="pred-fe6a169bd0bc45b"></a> `::make_tensor`。编译期类型判定 `has_dereference` 必须对 `Iterator` 成立。 [原特化第 411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/tensor_impl.hpp#L411)

<a id="pred-450c919d49a7835"></a> `::make_tensor`。迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`。 [原特化第 142 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/pointer_flagged.hpp#L142)

<a id="pred-6ae841ce24eac3f"></a> `::make_tensor`。迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`。 [原特化第 142 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/pointer_flagged.hpp#L142)

<a id="pred-2843bb0d63467fe"></a> `::make_tensor`。迭代器须采用所需的稀疏指针表示；实际模板参数 `Iterator`。 [原特化第 160 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_flagged.hpp#L160)

<a id="pred-cb35672a7970cfc"></a> `::operator""_c`。参数包中的元素按折叠运算逐项检查 `(('0' <= digits && digits <= '9') && ...)`。 [原特化第 521 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/numeric/integral_constant.hpp#L521)

<a id="pred-c2734c1f35e9a46"></a> `::operator""_c`。参数包中的元素按折叠运算逐项检查 `(('0' <= digits && digits <= '9') && ...)`。 [原特化第 521 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/integral_constant.hpp#L521)





[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
