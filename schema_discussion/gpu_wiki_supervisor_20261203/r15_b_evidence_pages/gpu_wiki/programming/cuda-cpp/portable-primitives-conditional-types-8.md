# PORTABLE primitives · 复合类型与条件选择（8）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-4a7a5dc0a7cccbb"></a> `::operator()`。编译期类型判定 `__is_scheduler` 必须对 `_Sch` 成立。 [原特化第 262 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/continues_on.cuh#L262)

<a id="pred-10ed36aab0414ff"></a> `::operator()`。编译期类型判定 `__is_scheduler` 必须对 `_Sch` 成立。 [原特化第 272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/continues_on.cuh#L272)

<a id="pred-b47e8982c3bc1a5"></a> `::pipelined_kloop_gemm`。编译分支 FLASHINFER_MAMBA_KERNEL_CHECKPOINTING_SSU_COMMON_CUH_ 生效时，参数包中的元素按折叠运算逐项检查 `(std::is_same_v<FragY0, FragY> && ...)`。 [原特化第 1419 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/kernel_checkpointing_ssu_common.cuh#L1419)

<a id="pred-0a9ab6d3952de86"></a> `::pool_static_asserts`。排除以下情形（类型没有实例数据成员；实际模板参数 `PoolType`）。 [原特化第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L42)

<a id="pred-4764198e44f91a0"></a> `::pool_static_asserts`。排除以下情形（编译期类型判定 `is_copy_assignable` 必须对 `PoolType` 成立）。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L39)

<a id="pred-912b9b889686498"></a> `::pool_static_asserts`。排除以下情形（编译期类型判定 `is_copy_constructible` 必须对 `PoolType` 成立）。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L37)

<a id="pred-df38090d8b1d8e7"></a> `::pool_static_asserts`。排除以下情形（编译期类型判定 `is_move_assignable` 必须对 `PoolType` 成立）。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L40)

<a id="pred-0ade19fea4f06b3"></a> `::pool_static_asserts`。排除以下情形（编译期类型判定 `is_move_constructible` 必须对 `PoolType` 成立）。 [原特化第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L38)

<a id="pred-c49ab05eb97193d"></a> `::pool_static_asserts`。排除以下情形（编译期类型判定 `is_trivial` 必须对 `PoolType` 成立）。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L35)

<a id="pred-71dc6b66b6e4691"></a> `::pool_static_asserts`。排除以下情形（编译期类型判定 `is_trivially_default_constructible` 必须对 `PoolType` 成立）。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L36)

<a id="pred-c8f23c0e859e82f"></a> `::pool_static_asserts`。排除以下情形（编译期类型判定 `is_trivially_destructible` 必须对 `PoolType` 成立）。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L41)

<a id="pred-62044209df6a3f1"></a> `::rank_as`。编译分支 _CUDA___HIERARCHY_NATIVE_HIERARCHY_LEVEL_BASE_H，编译分支 _CCCL_HAS_CTK()，编译分支 _CCCL_CUDA_COMPILATION() 生效时，编译期类型判定 `__is_natively_reachable_hierarchy_level` 必须对 `_Level, _InLevel` 成立。 [原特化第 164 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/native_hierarchy_level_base.h#L164)

<a id="pred-891d6618f1bbe82"></a> `::reducescatter_kernel`。此特化执行编译期谓词 `is_valid_mode<args.use_local_tp, use_inter_tp>(mode)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2281 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2281)

<a id="pred-307cb887c55b281"></a> `::reducescatter_kernel`。此特化执行编译期谓词 `is_valid_op<args.use_local_tp, args.use_local_dp, use_inter_tp, use_inter_dp>(op)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2279 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2279)

<a id="pred-14342f472b41e79"></a> `::reducescatter_kernel`。调用判定 `is_valid_block_y` 的结果须为真；判定实参 `block_size_y, local_tp_size, local_dp_size, mode`。 [原特化第 2282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2282)

<a id="pred-bdbebdfca12d46a"></a> `::reducescatter_multicast_multi`。此特化执行编译期谓词 `args.use_multicast && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2012 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2012)

<a id="pred-fa472f93662882f"></a> `::reducescatter_multicast_single`。此特化执行编译期谓词 `args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1871 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1871)

<a id="pred-4613dcc89459f9c"></a> `::reducescatter_unicast_multi`。此特化执行编译期谓词 `!args.use_multicast && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 2151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L2151)

<a id="pred-ebbc94744d55685"></a> `::reducescatter_unicast_single`。此特化执行编译期谓词 `!args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1946 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1946)

<a id="pred-097de829ff9b8b5"></a> `::reorder_tensor`。（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<0>(LayoutDst{})`）与此项恰有一项成立：（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<1>(LayoutDst{})`）。 [原特化第 480 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L480)

<a id="pred-538dabef4222219"></a> `::reorder_tensor`。（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<0>(LayoutDst{})`）与此项恰有一项成立：（调用判定 `has_major_mode` 的结果须为真；判定实参 `stride<1>(LayoutDst{})`）。 [原特化第 421 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L421)

<a id="pred-cc3073d259c746c"></a> `::resource_static_asserts`。排除以下情形（类型没有实例数据成员；实际模板参数 `Resource`）。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L36)

<a id="pred-29aa8341e4d73db"></a> `::resource_static_asserts`。排除以下情形（编译期类型判定 `is_trivial` 必须对 `Resource` 成立）。 [原特化第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L31)

<a id="pred-78b725ae4cf8a97"></a> `::resource_static_asserts`。排除以下情形（编译期类型判定 `is_trivial` 必须对 `Resource` 成立）。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L29)

<a id="pred-5ff4b397c798902"></a> `::resource_static_asserts`。排除以下情形（编译期类型判定 `is_trivially_default_constructible` 必须对 `Resource` 成立）。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L32)

<a id="pred-1568e20dbe00633"></a> `::resource_static_asserts`。排除以下情形（编译期类型判定 `is_trivially_default_constructible` 必须对 `Resource` 成立）。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L30)

<a id="pred-9803920728405fa"></a> `::resource_static_asserts`。编译期类型判定 `is_trivially_copy_assignable` 必须对 `Resource` 成立。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L35)

<a id="pred-a8a3ba4436f5e2b"></a> `::resource_static_asserts`。编译期类型判定 `is_trivially_copy_assignable` 必须对 `Resource` 成立。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L33)

<a id="pred-f31a41e9ca6fe86"></a> `::resource_static_asserts`。编译期类型判定 `is_trivially_destructible` 必须对 `Resource` 成立。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L37)

<a id="pred-92b9e133b62546e"></a> `::resource_static_asserts`。编译期类型判定 `is_trivially_destructible` 必须对 `Resource` 成立。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L35)

<a id="pred-1a651da0414e008"></a> `::resource_static_asserts`。编译期类型判定 `is_trivially_move_assignable` 必须对 `Resource` 成立。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L36)

<a id="pred-250728a4bba2616"></a> `::resource_static_asserts`。编译期类型判定 `is_trivially_move_assignable` 必须对 `Resource` 成立。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L34)

<a id="pred-097fba9235a1574"></a> `::resource_static_asserts`。编译期类型判定 `is_trivially_move_constructible` 必须对 `Resource` 成立。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L34)

<a id="pred-7fb99fef3edf4f5"></a> `::resource_static_asserts`。编译期类型判定 `is_trivially_move_constructible` 必须对 `Resource` 成立。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L32)

<a id="pred-d3155e10d5969c5"></a> `::resource_static_asserts`。须可平凡复制构造；实际模板参数 `Resource`。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L33)

<a id="pred-eef6cad049a0709"></a> `::resource_static_asserts`。须可平凡复制构造；实际模板参数 `Resource`。 [原特化第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L31)

<a id="pred-017186c4118c9fc"></a> `::resource_static_asserts`。条件分支 (cuda::std::is_same_v<Resource, cuda::mr::legacy_pinned_memory_resource>) 生效时，须有可用的默认构造；实际模板参数 `Resource`。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L40)

<a id="pred-c2f84ca6de44875"></a> `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint64_t, uint32_t> cvt_warp_fp16_to_fp4`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000) 生效时，（`NVFP4_4OVER6_CONFIG`、`std::false_type` 必须满足“类型相同”）或（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立）。 [原特化第 437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L437)

<a id="pred-74a1779c32b2b68"></a> `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint64_t, uint32_t> cvt_warp_fp16_to_fp4`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000) 生效时，（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（`SF_VEC_SIZE` 取值等于 `16`）。 [原特化第 442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L442)

<a id="pred-740855c5e7d7fec"></a> `::std::conditional_t<CVT_ELTS_PER_THREAD == 16, uint64_t, uint32_t> cvt_warp_fp16_to_fp4`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 1000) 生效时，（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（排除以下情形（`UE8M0_SF` 必须为真））。 [原特化第 440 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization_utils.cuh#L440)

<a id="pred-c9cb322c090c390"></a> `::store`。编译分支 SRC_UTILS_UTILS_CUH_ 生效时，参数包中的元素按折叠运算逐项检查 `(std::is_same_v<Args, T> && ...)`。 [原特化第 234 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L234)

<a id="pred-98e2f565380f35c"></a> `::stream_ref_as_scheduler`。编译期类型判定 `__is_scheduler` 必须对 `decltype(sch)` 成立。 [原特化第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_stream_context.cu#L105)

<a id="pred-6055f8091789258"></a> `::test`。排除以下情形（编译期类型判定 `is_constructible` 必须对 `mds_t, float*, array<IntType, 2>` 成立）。 [原特化第 219 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L219)

<a id="pred-0dd2c6c83b1c19f"></a> `::test`。排除以下情形（编译期类型判定 `is_constructible` 必须对 `mds_t, float*, span<IntType, 2>` 成立）。 [原特化第 219 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L219)

<a id="pred-22d4971675ef5bc"></a> `::test`。排除以下情形（编译期类型判定 `is_constructible` 必须对 `mds_uchar_t, float*, array<IntType, 2>` 成立）。 [原特化第 226 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L226)

<a id="pred-0977760d16c44d5"></a> `::test`。排除以下情形（编译期类型判定 `is_constructible` 必须对 `mds_uchar_t, float*, span<IntType, 2>` 成立）。 [原特化第 226 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L226)

<a id="pred-eb6373b80c6bd22"></a> `::test`。排除以下情形（编译期类型判定 `is_nothrow_constructible` 必须对 `unsigned char, const IntType&` 成立）。 [原特化第 225 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L225)

<a id="pred-3e0f6d0dec41965"></a> `::test`。排除以下情形（编译期类型判定 `is_nothrow_constructible` 必须对 `unsigned char, const IntType&` 成立）。 [原特化第 225 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L225)

<a id="pred-1e1159987b73923"></a> `::test`。排除以下情形（编译期类型判定 `is_vector_type` 必须对 `int` 成立）。 [原特化第 259 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L259)

<a id="pred-0fb36681ebb8a96"></a> `::test`。排除以下情形（编译期类型判定 `is_vector_type` 必须对 `void` 成立）。 [原特化第 260 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L260)

<a id="pred-9717283c0bbaf9e"></a> `::test`。排除以下情形（须有可用的默认构造；实际模板参数 `aligned_t`）。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/aligned_size_t.pass.cpp#L25)

<a id="pred-14e3978610585aa"></a> `::test`。此特化执行编译期谓词 `cuda::std::is_same_v<decltype(res), test_resource&&>`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_memory_resource/get_memory_resource.pass.cpp#L143)

<a id="pred-708a90c574ce541"></a> `::test`。此特化执行编译期谓词 `cuda::std::is_same_v<decltype(res), test_resource&&>`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_memory_resource/get_memory_resource.pass.cpp#L87)

<a id="pred-79b13b2556bb9c9"></a> `::test`。类型须能按字节作平凡复制；实际模板参数 `HQR`。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L30)

<a id="pred-206037e5f64e6de"></a> `::test`。编译期类型判定 `__is_cuda_std_array` 必须对 `decltype(cuda::__all_arch_ids())` 成立。 [原特化第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/all_arch_ids.pass.cpp#L19)

<a id="pred-78dc4309bc751e1"></a> `::test`。编译期类型判定 `__queryable_with` 必须对 `cuda::stream_ref, cuda::get_stream_t` 成立。 [原特化第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.query.cpp#L18)

<a id="pred-305b9c911f7430b"></a> `::test`。编译期类型判定 `expected_type` 必须对 `VType, BaseType, Index` 成立。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_tuple_element.pass.cpp#L24)

<a id="pred-a7ed6c66b1d89a7"></a> `::test`。编译期类型判定 `expected_type` 必须对 `const VType, const BaseType, Index` 成立。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/tuple/vector_types_tuple_element.pass.cpp#L25)

<a id="pred-5250f61255d6c75"></a> `::test`。编译期类型判定 `has_absorbing_element` 必须对 `MyAdd, MyInt` 成立。 [原特化第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/operator_properties.custom.pass.cpp#L59)

<a id="pred-aac7e6adc4936c0"></a> `::test`。编译期类型判定 `has_identity_element` 必须对 `MyAdd, MyInt` 成立。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/operator_properties.custom.pass.cpp#L58)

<a id="pred-80011ad9ec92e8d"></a> `::test`。编译期类型判定 `is_associative` 必须对 `MyAdd, MyInt` 成立。 [原特化第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/operator_properties.custom.pass.cpp#L56)

<a id="pred-9c5a271e9647893"></a> `::test`。编译期类型判定 `is_commutative` 必须对 `MyAdd, MyInt` 成立。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/operator_properties.custom.pass.cpp#L57)

<a id="pred-f975dd5fc440e0d"></a> `::test`。编译期类型判定 `is_nothrow_constructible` 必须对 `cuda::compute_capability, cuda::arch_id` 成立。 [原特化第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L101)

<a id="pred-8f907c99c8775e2"></a> `::test`。编译期类型判定 `is_nothrow_constructible` 必须对 `cuda::compute_capability, int, int` 成立。 [原特化第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L94)

<a id="pred-72ea21465b6c561"></a> `::test`。编译期类型判定 `is_nothrow_constructible` 必须对 `cuda::compute_capability, int` 成立。 [原特化第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L85)

<a id="pred-5a55d2b64c9f09d"></a> `::test`。编译期类型判定 `is_nothrow_copy_assignable` 必须对 `cuda::compute_capability` 成立。 [原特化第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L122)

<a id="pred-ac17b645f554d37"></a> `::test`。编译期类型判定 `is_nothrow_default_constructible` 必须对 `cuda::compute_capability` 成立。 [原特化第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L78)

<a id="pred-370f7a52f165187"></a> `::test`。编译期类型判定 `is_scoped_enum` 必须对 `cuda::arch_id` 成立。 [原特化第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L90)

<a id="pred-76afeffec18e306"></a> `::test`。编译期类型判定 `is_trivially_default_constructible` 必须对 `HQR` 成立。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy_query_result.pass.cpp#L29)

<a id="pred-b28fb77d2616b76"></a> `::test`。编译期类型判定 `is_vector_type` 必须对 `char1` 成立。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L36)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
