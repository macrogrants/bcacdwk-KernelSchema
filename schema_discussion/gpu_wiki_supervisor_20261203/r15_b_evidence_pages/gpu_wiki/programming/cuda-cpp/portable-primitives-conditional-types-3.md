# PORTABLE primitives · 复合类型与条件选择（3）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。


<a id="pred-198b3c279bcca9f"></a> `memory_pools`。编译期类型判定 `copyable` 必须对 `decltype(ref)` 成立。 [原特化第 572 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L572)

<a id="pred-d54f5b1439dae4a"></a> `uninitialized_async_buffer`。编译期类型判定 `has_property` 必须对 `cuda::__uninitialized_async_buffer<int, cuda::mr::device_accessible, my_property>, my_property` 成立。 [原特化第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L182)

<a id="pred-7f8d62308b3954f"></a> `uninitialized_async_buffer`。编译期类型判定 `has_property` 必须对 `cuda::__uninitialized_async_buffer<int, cuda::mr::device_accessible>, cuda::mr::device_accessible` 成立。 [原特化第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L179)

<a id="pred-ce91a9a242426a7"></a> `uninitialized_buffer`。编译期类型判定 `has_property` 必须对 `cuda::experimental::uninitialized_buffer<int, cuda::mr::device_accessible, my_property>, my_property` 成立。 [原特化第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L189)

<a id="pred-5ca4407161f8c0a"></a> `uninitialized_buffer`。编译期类型判定 `has_property` 必须对 `cuda::experimental::uninitialized_buffer<int, cuda::mr::device_accessible>, cuda::mr::device_accessible` 成立。 [原特化第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L186)

<a id="pred-125fe9f37ecb56b"></a> `any_synchronous_resource`。编译期类型判定 `has_property` 必须对 `cuda::mr::any_synchronous_resource<cuda::mr::host_accessible, get_data>, ::cuda::mr::host_accessible` 成立。 [原特化第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_synchronous_resource.cu#L18)

<a id="pred-106bf8ad6f73efd"></a> `any_synchronous_resource`。编译期类型判定 `has_property` 必须对 `cuda::mr::any_synchronous_resource<cuda::mr::host_accessible, get_data>, get_data` 成立。 [原特化第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_synchronous_resource.cu#L20)

<a id="pred-2bb717e945e707a"></a> `forward_property.pass`。编译期类型判定 `has_property` 必须对 `derived_plain<upstream_with_both_properties>, prop_with_value` 成立。 [原特化第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L140)

<a id="pred-1d254649a1dba45"></a> `forward_property.pass`。编译期类型判定 `has_property` 必须对 `derived_plain<upstream_with_both_properties>, prop` 成立。 [原特化第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L139)

<a id="pred-b83395deb1ca818"></a> `forward_property.pass`。编译期类型判定 `has_property` 必须对 `derived_plain<upstream_with_stateful_property>, prop_with_value` 成立。 [原特化第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L129)

<a id="pred-5a75066165738cd"></a> `forward_property.pass`。编译期类型判定 `has_property` 必须对 `derived_plain<upstream_with_valueless_property>, prop` 成立。 [原特化第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L118)

<a id="pred-45515758c3e4be0"></a> `stream_ref.constructor.pass`。编译期类型判定 `has_value_type` 必须对 `cuda::stream_ref` 成立。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.constructor.pass.cpp#L25)

<a id="pred-7d7f53f673e3bc2"></a> `device_memory_resource`。编译期类型判定 `is_copy_assignable` 必须对 `cuda::device_memory_pool_ref` 成立。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L27)

<a id="pred-5a674eab18b930b"></a> `device_memory_resource`。编译期类型判定 `is_copy_constructible` 必须对 `cuda::device_memory_pool_ref` 成立。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L25)

<a id="pred-0ab847e6da5f6e5"></a> `device_memory_resource`。编译期类型判定 `is_move_assignable` 必须对 `cuda::device_memory_pool_ref` 成立。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L28)

<a id="pred-8b90db28a473679"></a> `device_memory_resource`。编译期类型判定 `is_move_constructible` 必须对 `cuda::device_memory_pool_ref` 成立。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L26)

<a id="pred-96ec3ddd57a0b39"></a> `constructor`。编译期类型判定 `is_nothrow_move_constructible` 必须对 `Buffer` 成立。 [原特化第 243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/constructor.cu#L243)

<a id="pred-5bd15ba0777fb79"></a> `device_memory_resource`。编译期类型判定 `is_trivially_destructible` 必须对 `cuda::device_memory_pool_ref` 成立。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L29)

<a id="pred-f50e1dede8782f7"></a> `test_concepts`。编译期类型判定 `receiver_of` 必须对 `a_receiver, yes_completions` 成立。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L36)

<a id="pred-6a7baeaf31227aa"></a> `test_concepts`。编译期类型判定 `receiver` 必须对 `a_receiver` 成立。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L33)

<a id="pred-32d2cf77c416df4"></a> `inheritance.pass`。编译期类型判定 `resource` 必须对 `async_resource_derived_first<cuda::mr::host_accessible>` 成立。 [原特化第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/inheritance.pass.cpp#L89)

<a id="pred-a2559b5fcb7e862"></a> `shared_resource`。编译期类型判定 `resource` 必须对 `cuda::mr::shared_resource<TestResource>` 成立。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/shared_resource.cu#L23)

<a id="pred-ddad97c761ba78a"></a> `test_let_value`。编译期类型判定 `sender_in` 必须对 `Sndr, ex::env<>` 成立。 [原特化第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_let_value.cu#L54)

<a id="pred-5d3241d2f4802d2"></a> `test_concepts`。编译期类型判定 `sender_in` 必须对 `a_sender, ex::env<>` 成立。 [原特化第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L74)

<a id="pred-0163476a3833dda"></a> `test_concepts`。编译期类型判定 `sender_in` 必须对 `a_sender` 成立。 [原特化第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L73)

<a id="pred-ab3268f431902fa"></a> `test_then`。编译期类型判定 `sender_in` 必须对 `decltype(snd), ex::env<>` 成立。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_then.cu#L41)

<a id="pred-0152a13d8ed064a"></a> `test_concepts`。编译期类型判定 `sender_in` 必须对 `read_env_t, ex::prop<ex::get_scheduler_t, dummy_scheduler<>>` 成立。 [原特化第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L85)

<a id="pred-9c5f48d7790e7d5"></a> `test_let_value`。编译期类型判定 `sender` 必须对 `Sndr` 成立。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_let_value.cu#L43)

<a id="pred-501ad95492e5bd9"></a> `test_concepts`。编译期类型判定 `sender` 必须对 `a_sender` 成立。 [原特化第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L71)

<a id="pred-1c850bb273cbed6"></a> `test_then`。编译期类型判定 `sender` 必须对 `decltype(snd)` 成立。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_then.cu#L34)

<a id="pred-ff6d3a28c7a4a0f"></a> `test_concepts`。编译期类型判定 `sender` 必须对 `non_constexpr_complsigs` 成立。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L76)

<a id="pred-6f4fefc4c2c5880"></a> `test_concepts`。编译期类型判定 `sender` 必须对 `read_env_t` 成立。 [原特化第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L82)

<a id="pred-e18e70bde85cf2b"></a> `managed_memory_resource`。编译期类型判定 `synchronous_resource` 必须对 `derived_managed_resource` 成立。 [原特化第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/managed_memory_resource.cu#L179)

<a id="pred-b00adce75d0aa87"></a> `pinned_memory_resource`。编译期类型判定 `synchronous_resource` 必须对 `derived_pinned_resource` 成立。 [原特化第 200 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/pinned_memory_resource.cu#L200)

<a id="pred-44faaec3e79fe86"></a> `three_way_partition`。要求有符号类型；实际模板参数 `OffsetT`。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/three_way_partition.cu#L45)

<a id="pred-9d267e37e28df54"></a> `segmented_sort`。要求有符号类型；实际模板参数 `OffsetT`。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/segmented_sort.cu#L46)

<a id="pred-14ec0b6c2d20ca7"></a> `access`。该表达式须保证不抛出异常；判定实参 `declval<const Buffer&>().memory_resource()`。 [原特化第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/access.cu#L85)

<a id="pred-5adcc85a59dacee"></a> `constructor`。调用判定 `decltype` 的结果须为真；判定实参 `buf)::properties_list::has_property(cuda::mr::device_accessible{}`。 [原特化第 503 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/constructor.cu#L503)

<a id="pred-3c19045ffb5f04a"></a> `constructor`。调用判定 `decltype` 的结果须为真；判定实参 `buf)::properties_list::has_property(cuda::mr::device_accessible{}`。 [原特化第 513 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/constructor.cu#L513)

<a id="pred-4eda1a67f123c5f"></a> `__CUDA_ARCH_LIST__`。调用判定 `test_cuda_arch_list` 的结果须为真；判定实参 `ArchList<__CUDA_ARCH_LIST__>{}, ArchList<750, 800, 890, 900>{}`。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvrtcc/test/predefined_macros/__CUDA_ARCH_LIST__.cu#L24)

<a id="pred-7bd831667745197"></a> `stream_ref.constructor.pass`。须有可用的默认构造；实际模板参数 `cuda::stream_ref`。 [原特化第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.constructor.pass.cpp#L16)

<a id="pred-b05583fac32fe1a"></a> `quantization`。（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（`SF_VEC_SIZE` 取值等于 `CVT_FP4_SF_VEC_SIZE`）。 [原特化第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L254)

<a id="pred-ade1701a44668f6"></a> `quantization`。（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（`quantization_type` 取值等于 `BlockScaleQuantizationType::FP16_TO_FP4`）。 [原特化第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L249)

<a id="pred-ee556ee24b91c28"></a> `quantization`。（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（`quantization_type` 取值等于 `BlockScaleQuantizationType::FP16_TO_FP4`）。 [原特化第 427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L427)

<a id="pred-0da14f183e41e76"></a> `quantization`。（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（排除以下情形（`UE8M0_SF` 必须为真））。 [原特化第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L252)

<a id="pred-1147b737ccd8f10"></a> `quantization`。（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（排除以下情形（`UE8M0_SF` 必须为真））。 [原特化第 430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L430)

<a id="pred-6e7e62a73f89143"></a> `quantization`。（排除以下情形（编译期类型判定 `IsNVFP44Over6Config` 必须对 `NVFP4_4OVER6_CONFIG` 成立））或（排除以下情形（`UE8M0_SF` 必须为真））。 [原特化第 638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L638)

<a id="pred-88dd3a2702696e3"></a> `group_memcpy_async`。编译分支 !TEST_COMPILER(NVRTC) && !TEST_COMPILER(CLANG) 生效时，须可平凡复制构造；实际模板参数 `storage<int32_t>`。 [原特化第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/group_memcpy_async.h#L74)

<a id="pred-f37b28c453bd290"></a> `group_memcpy_async`。编译分支 !TEST_COMPILER(NVRTC) && !TEST_COMPILER(CLANG) 生效时，须可平凡复制构造；实际模板参数 `storage<int8_t>`。 [原特化第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/group_memcpy_async.h#L72)

<a id="pred-9e96543c6c5d5c5"></a> `group_memcpy_async`。编译分支 !TEST_COMPILER(NVRTC) && !TEST_COMPILER(CLANG) 生效时，须可平凡复制构造；实际模板参数 `storage<uint16_t>`。 [原特化第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/group_memcpy_async.h#L73)

<a id="pred-5d022da059d30af"></a> `group_memcpy_async`。编译分支 !TEST_COMPILER(NVRTC) && !TEST_COMPILER(CLANG) 生效时，须可平凡复制构造；实际模板参数 `storage<uint64_t>`。 [原特化第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memcpy_async/group_memcpy_async.h#L75)

<a id="pred-7fc49cd18c5b04d"></a> `hierarchy_smoke`。编译分支 !_CCCL_COMPILER(GCC, <, 9) 生效时，排除以下情形（编译期类型判定 `__has_bottom_unit_or_level` 必须对 `cuda::thread_level, decltype(fragment)` 成立）。 [原特化第 272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L272)

<a id="pred-e6f63df29022679"></a> `hierarchy_smoke`。编译分支 !_CCCL_COMPILER(GCC, <, 9) 生效时，此特化执行编译期谓词 `!fragment.has_level(cuda::block)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L271)

<a id="pred-07cc441b4d7283d"></a> `hierarchy_smoke`。编译分支 !_CCCL_COMPILER(GCC, <, 9) 生效时，此特化执行编译期谓词 `fragment.has_level(cuda::cluster)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L273)

<a id="pred-5a511326328bcff"></a> `hierarchy_smoke`。编译分支 !_CCCL_COMPILER(GCC, <, 9) 生效时，此特化执行编译期谓词 `fragment.has_level(cuda::grid)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 274 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L274)

<a id="pred-4e2b74f152be8a8"></a> `hierarchy_smoke`。编译分支 !_CCCL_COMPILER(GCC, <, 9) 生效时，此特化执行编译期谓词 `replaced.has_level(cuda::block)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 278 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L278)

<a id="pred-f927af164036c39"></a> `hierarchy_smoke`。编译分支 !_CCCL_COMPILER(GCC, <, 9) 生效时，编译期类型判定 `__has_bottom_unit_or_level` 必须对 `cuda::block_level, decltype(fragment)` 成立。 [原特化第 275 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L275)

<a id="pred-bc5195ce8dfb81f"></a> `hierarchy_smoke`。编译分支 !_CCCL_COMPILER(GCC, <, 9) 生效时，编译期类型判定 `__has_bottom_unit_or_level` 必须对 `cuda::thread_level, decltype(replaced)` 成立。 [原特化第 279 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L279)

<a id="pred-41d414dd62db180"></a> `launch_smoke`。编译分支 !_CCCL_CUDA_COMPILER(CLANG) 生效时，编译期类型判定 `__is_kernel_config` 必须对 `decltype(kernel.default_config())` 成立。 [原特化第 314 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L314)

<a id="pred-8e8c1d0fc276bbd"></a> `launch_smoke`。编译分支 !_CCCL_CUDA_COMPILER(CLANG) 生效时，编译期类型判定 `__kernel_has_default_config` 必须对 `decltype(kernel)` 成立。 [原特化第 315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/launch_smoke.cu#L315)

<a id="pred-fb62aa9d15784e4"></a> `properties`。编译分支 !_CCCL_CUDA_COMPILER(CLANG) 生效时，编译期类型判定 `contiguous_range` 必须对 `Buffer` 成立。 [原特化第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/properties.cu#L55)









[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
