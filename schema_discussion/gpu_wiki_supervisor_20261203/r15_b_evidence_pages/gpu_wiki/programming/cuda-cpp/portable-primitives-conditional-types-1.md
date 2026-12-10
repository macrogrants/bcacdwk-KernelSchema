# PORTABLE primitives · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。











<a id="pred-417f9cc42024e3b"></a> `device_memory_resource`。排除以下情形（类型没有实例数据成员；实际模板参数 `cuda::device_memory_pool_ref`）。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L30)





<a id="pred-4c5ebc8c38a369a"></a> `forward_property.pass`。排除以下情形（编译期类型判定 `__has_forwarded_resource` 必须对 `with_conversion, Upstream` 成立）。 [原特化第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L75)

<a id="pred-942c09c1a31d8b5"></a> `forward_property.pass`。排除以下情形（编译期类型判定 `__has_forwarded_resource` 必须对 `with_get_conversion, Upstream` 成立）。 [原特化第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L93)


















<a id="pred-7aa0936c99e3bea"></a> `memory_pools`。排除以下情形（编译期类型判定 `copyable` 必须对 `memory_pool` 成立）。 [原特化第 571 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L571)

<a id="pred-b1dfbbcb61195c7"></a> `any_synchronous_resource`。排除以下情形（编译期类型判定 `has_property` 必须对 `cuda::mr::any_synchronous_resource<cuda::mr::host_accessible, get_data>, ::cuda::mr::device_accessible` 成立）。 [原特化第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_synchronous_resource.cu#L21)

<a id="pred-aa7d729bd6a5281"></a> `forward_property.pass`。排除以下情形（编译期类型判定 `has_property` 必须对 `derived_plain<upstream_with_stateful_property>, prop` 成立）。 [原特化第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L128)

<a id="pred-91a77bf22be6dfd"></a> `forward_property.pass`。排除以下情形（编译期类型判定 `has_property` 必须对 `derived_plain<upstream_with_valueless_property>, prop_with_value` 成立）。 [原特化第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L119)

<a id="pred-08e97200f4d9665"></a> `forward_property.pass`。排除以下情形（编译期类型判定 `has_property` 必须对 `derived_with_converstin_upstream_resource, prop_with_value` 成立）。 [原特化第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L171)

<a id="pred-3a42eb3f12f8867"></a> `narrow.pass`。排除以下情形（编译期类型判定 `is_arithmetic` 必须对 `my_float` 成立）。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/narrow/narrow.pass.cpp#L40)

<a id="pred-92692770ce526f7"></a> `stream_ref.constructor.pass`。排除以下情形（编译期类型判定 `is_constructible` 必须对 `cuda::stream_ref, int` 成立）。 [原特化第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.constructor.pass.cpp#L17)

<a id="pred-ddf02501698190d"></a> `stream_ref.constructor.pass`。排除以下情形（编译期类型判定 `is_constructible` 必须对 `cuda::stream_ref, nullptr_t` 成立）。 [原特化第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.constructor.pass.cpp#L18)

<a id="pred-2ba59934c2668a5"></a> `uninitialized_async_buffer`。排除以下情形（编译期类型判定 `is_copy_assignable` 必须对 `__uninitialized_async_buffer` 成立）。 [原特化第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L118)

<a id="pred-bb41ac5b3310243"></a> `uninitialized_async_buffer`。排除以下情形（编译期类型判定 `is_copy_assignable` 必须对 `__uninitialized_async_buffer` 成立）。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L63)

<a id="pred-146717dc1a934bc"></a> `uninitialized_buffer`。排除以下情形（编译期类型判定 `is_copy_assignable` 必须对 `uninitialized_buffer` 成立）。 [原特化第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L130)

<a id="pred-56315c623b092f4"></a> `uninitialized_buffer`。排除以下情形（编译期类型判定 `is_copy_assignable` 必须对 `uninitialized_buffer` 成立）。 [原特化第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L88)

<a id="pred-6e5a0e746568993"></a> `uninitialized_async_buffer`。排除以下情形（编译期类型判定 `is_copy_constructible` 必须对 `__uninitialized_async_buffer` 成立）。 [原特化第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L62)

<a id="pred-851ca6dc53d2316"></a> `uninitialized_buffer`。排除以下情形（编译期类型判定 `is_copy_constructible` 必须对 `uninitialized_buffer` 成立）。 [原特化第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L87)

<a id="pred-98d5d9696ca6831"></a> `uninitialized_buffer`。排除以下情形（编译期类型判定 `is_copy_constructible` 必须对 `uninitialized_buffer` 成立）。 [原特化第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L94)

<a id="pred-d1673bb97d50980"></a> `constructor`。排除以下情形（编译期类型判定 `is_nothrow_copy_constructible` 必须对 `Buffer` 成立）。 [原特化第 209 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/constructor.cu#L209)

<a id="pred-3423a306a97fa98"></a> `device_memory_resource`。排除以下情形（编译期类型判定 `is_trivial` 必须对 `cuda::device_memory_pool_ref` 成立）。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L23)

<a id="pred-61a4a1a063bf814"></a> `device_memory_resource`。排除以下情形（编译期类型判定 `is_trivially_default_constructible` 必须对 `cuda::device_memory_pool_ref` 成立）。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/device_memory_resource.cu#L24)

<a id="pred-af58867ab77f744"></a> `test_concepts`。排除以下情形（编译期类型判定 `receiver_of` 必须对 `a_receiver, no_completions` 成立）。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L40)

<a id="pred-ba34b0c50106812"></a> `test_concepts`。排除以下情形（编译期类型判定 `receiver` 必须对 `not_a_receiver` 成立）。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L32)

<a id="pred-729c23cfcf2b012"></a> `test_concepts`。排除以下情形（编译期类型判定 `sender_in` 必须对 `non_constexpr_complsigs, ex::env<>` 成立）。 [原特化第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L78)

<a id="pred-8f32e346bfd2015"></a> `test_concepts`。排除以下情形（编译期类型判定 `sender_in` 必须对 `non_constexpr_complsigs` 成立）。 [原特化第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L77)

<a id="pred-0cf1cbbcf5f4551"></a> `test_concepts`。排除以下情形（编译期类型判定 `sender_in` 必须对 `read_env_t, ex::env<>` 成立）。 [原特化第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L84)

<a id="pred-cd983042189923f"></a> `test_concepts`。排除以下情形（编译期类型判定 `sender_in` 必须对 `read_env_t` 成立）。 [原特化第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L83)

<a id="pred-fc2ed0504285b00"></a> `test_concepts`。排除以下情形（编译期类型判定 `sender` 必须对 `not_a_sender` 成立）。 [原特化第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_concepts.cu#L70)

<a id="pred-213c7a2b2f7b794"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 1059 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L1059)

<a id="pred-f7f74ee3e6128c6"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 686 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L686)

<a id="pred-a00d2a73a97d853"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 1059 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/subbyte_reference.h#L1059)

<a id="pred-43c95bef0f8fb57"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 686 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/subbyte_reference.h#L686)

<a id="pred-768b740c76b9816"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 1062 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L1062)

<a id="pred-8c22239e04b6ba2"></a> `subbyte_reference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `StorageVec>::value % sizeof_bits<Element` 成立）。 [原特化第 689 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L689)

<a id="pred-d1ef8bec617be99"></a> `constructor`。排除以下情形（调用判定 `decltype` 的结果须为真；判定实参 `buf)::properties_list::has_property(cuda::mr::host_accessible{}`）。 [原特化第 504 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/constructor.cu#L504)

<a id="pred-ba134c93e377634"></a> `constructor`。排除以下情形（调用判定 `decltype` 的结果须为真；判定实参 `buf)::properties_list::has_property(cuda::mr::host_accessible{}`）。 [原特化第 514 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/buffer/constructor.cu#L514)

<a id="pred-546c758cbc3e60b"></a> `uninitialized_async_buffer`。排除以下情形（须有可用的默认构造；实际模板参数 `__uninitialized_async_buffer`）。 [原特化第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L61)

<a id="pred-d3838681998ad52"></a> `memory_pools`。排除以下情形（须有可用的默认构造；实际模板参数 `cuda::device_memory_pool`）。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L57)

<a id="pred-7a6fd5c8379e955"></a> `event_smoke`。排除以下情形（须有可用的默认构造；实际模板参数 `cuda::event_ref`）。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/event/event_smoke.cu#L27)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
