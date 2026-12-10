# PORTABLE primitives · 复合类型与条件选择（5）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-90de2e32414d850"></a> `test_range`。编译分支 LIBCXX_TEST_SUPPORT_TEST_RANGE_H 生效时，编译期类型判定 `borrowed_range` 必须对 `BorrowedRange` 成立。 [原特化第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_range.h#L150)

<a id="pred-5001570656953e7"></a> `test_range`。编译分支 LIBCXX_TEST_SUPPORT_TEST_RANGE_H 生效时，编译期类型判定 `borrowed_range` 必须对 `BorrowedView` 成立。 [原特化第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_range.h#L154)

<a id="pred-2151c9b2fba08e3"></a> `test_range`。编译分支 LIBCXX_TEST_SUPPORT_TEST_RANGE_H 生效时，编译期类型判定 `view` 必须对 `BorrowedView` 成立。 [原特化第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_range.h#L153)

<a id="pred-cc22eb0afd4110d"></a> `test_range`。编译分支 LIBCXX_TEST_SUPPORT_TEST_RANGE_H 生效时，编译期类型判定 `view` 必须对 `NonBorrowedView` 成立。 [原特化第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_range.h#L157)

<a id="pred-e900355986f56a0"></a> `operator_hijacker`。编译分支 SUPPORT_OPERATOR_HIJACKER_H 生效时，（（（（类型须能按字节作平凡复制；实际模板参数 `operator_hijacker`）且（编译期类型判定 `is_copy_constructible` 必须对 `operator_hijacker` 成立））且（编译期类型判定 `is_move_constructible` 必须对 `operator_hijacker` 成立））且（编译期类型判定 `is_copy_assignable` 必须对 `operator_hijacker` 成立））且（编译期类型判定 `is_move_assignable` 必须对 `operator_hijacker` 成立）。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/operator_hijacker.h#L41)

<a id="pred-f09964d82c402ba"></a> `variant_test_helpers`。编译分支 TEST_HAS_EXCEPTIONS() 生效时，编译期类型判定 `is_swappable` 必须对 `MakeEmptyT` 成立。 [原特化第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/variant_test_helpers.h#L107)

<a id="pred-8fe5b2c22a910eb"></a> `buddy_allocator`。编译分支 UNITTESTED_FILE 生效时，编译期类型判定 `is_move_assignable` 必须对 `buddy_allocator` 成立。 [原特化第 333 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/allocators/buddy_allocator.cuh#L333)

<a id="pred-dc4adf1a2fe1fe3"></a> `buddy_allocator`。编译分支 UNITTESTED_FILE 生效时，编译期类型判定 `is_move_constructible` 必须对 `buddy_allocator` 成立。 [原特化第 332 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/allocators/buddy_allocator.cuh#L332)

<a id="pred-936bf812999f952"></a> `async_resources_handle`。编译分支 UNITTESTED_FILE 生效时，须有可用的默认构造；实际模板参数 `async_resources_handle`。 [原特化第 559 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/async_resources_handle.cuh#L559)

<a id="pred-d516bee113dcb41"></a> `memory_pools`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，须有可用的默认构造；实际模板参数 `cuda::managed_memory_pool`。 [原特化第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L54)

<a id="pred-bcfd9d14ae23dc0"></a> `memory_pools`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，须有可用的默认构造；实际模板参数 `cuda::pinned_memory_pool`。 [原特化第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L55)

<a id="pred-f486779d13c6d06"></a> `exp_mask.pass`。编译分支 _CCCL_HAS_INT128() 生效时，此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__binary128>(__uint128_t(0x7fff000000000000ull) << 64)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L37)

<a id="pred-a5b1480068678be"></a> `exp_mask.pass`。编译分支 _CCCL_HAS_INT128() 生效时，此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__fp80_x86>(__uint128_t(0x7fffull) << 64)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L41)

<a id="pred-4deab2c28e8cb1e"></a> `mant_mask.pass`。编译分支 _CCCL_HAS_INT128() 生效时，此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__fp80_x86>(0xffffffffffffffffull)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L42)

<a id="pred-3cfd034690e0ae8"></a> `sign_mask.pass`。编译分支 _CCCL_HAS_INT128() 生效时，此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__binary128>(__uint128_t(0x8000000000000000ull) << 64)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L37)

<a id="pred-34d3f8db98a8cf7"></a> `sign_mask.pass`。编译分支 _CCCL_HAS_INT128() 生效时，此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__fp80_x86>(__uint128_t(0x8000ull) << 64)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L41)

<a id="pred-7b46ae7b4b857fb"></a> `buffer`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK() 生效时，类型须能按字节作平凡复制；实际模板参数 `_Tp`。 [原特化第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L113)

<a id="pred-11457c94615ee84"></a> `buffer`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `__contains_execution_space_property` 必须对 `_Properties...` 成立。 [原特化第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L116)

<a id="pred-114138251899b22"></a> `buffer`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `is_copy_constructible` 必须对 `decay_t<_Resource>` 成立。 [原特化第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L224)

<a id="pred-f51c25f2ca44be8"></a> `buffer`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `is_copy_constructible` 必须对 `decay_t<_Resource>` 成立。 [原特化第 301 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L301)

<a id="pred-5660943c25f1830"></a> `configuration`。编译分支 _CUDA___LAUNCH_CONFIGURATION_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC) 生效时，排除以下情形（编译期类型判定 `is_const` 必须对 `typename __base_type::value_type` 成立）。 [原特化第 251 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L251)

<a id="pred-6afbdbfd2037d76"></a> `configuration`。编译分支 _CUDA___LAUNCH_CONFIGURATION_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC) 生效时，排除以下情形（编译期类型判定 `is_reference` 必须对 `typename __base_type::value_type` 成立）。 [原特化第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L252)

<a id="pred-6354ca323bea413"></a> `device_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_DEVICE_MEMORY_POOL_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `resource_with` 必须对 `device_memory_pool, ::cuda::mr::device_accessible` 成立。 [原特化第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/device_memory_pool.h#L157)

<a id="pred-3f15d282a5cb2ae"></a> `device_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_DEVICE_MEMORY_POOL_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `synchronous_resource_with` 必须对 `device_memory_pool_ref, ::cuda::mr::device_accessible` 成立。 [原特化第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/device_memory_pool.h#L155)

<a id="pred-c8343f9d5c68d24"></a> `legacy_managed_memory_resource`。编译分支 _CUDA___MEMORY_RESOURCE_LEGACY_MANAGED_MEMORY_RESOURCE_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `synchronous_resource_with` 必须对 `legacy_managed_memory_resource, ::cuda::mr::device_accessible` 成立。 [原特化第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_resource/legacy_managed_memory_resource.h#L139)

<a id="pred-dd7ec921daebc93"></a> `legacy_managed_memory_resource`。编译分支 _CUDA___MEMORY_RESOURCE_LEGACY_MANAGED_MEMORY_RESOURCE_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `synchronous_resource_with` 必须对 `legacy_managed_memory_resource, ::cuda::mr::host_accessible` 成立。 [原特化第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_resource/legacy_managed_memory_resource.h#L140)

<a id="pred-55a9b3660f4c2f7"></a> `legacy_pinned_memory_resource`。编译分支 _CUDA___MEMORY_RESOURCE_LEGACY_PINNED_MEMORY_RESOURCE_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `synchronous_resource_with` 必须对 `legacy_pinned_memory_resource, ::cuda::mr::device_accessible` 成立。 [原特化第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_resource/legacy_pinned_memory_resource.h#L131)

<a id="pred-0c1a84d0d2a6529"></a> `legacy_pinned_memory_resource`。编译分支 _CUDA___MEMORY_RESOURCE_LEGACY_PINNED_MEMORY_RESOURCE_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `synchronous_resource_with` 必须对 `legacy_pinned_memory_resource, ::cuda::mr::host_accessible` 成立。 [原特化第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_resource/legacy_pinned_memory_resource.h#L132)

<a id="pred-592ba75b9a0a745"></a> `managed_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_MANAGED_MEMORY_POOL_H，编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `resource_with` 必须对 `managed_memory_pool, ::cuda::mr::device_accessible` 成立。 [原特化第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/managed_memory_pool.h#L152)

<a id="pred-f277098aad0d2a7"></a> `managed_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_MANAGED_MEMORY_POOL_H，编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `resource_with` 必须对 `managed_memory_pool, ::cuda::mr::host_accessible` 成立。 [原特化第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/managed_memory_pool.h#L153)

<a id="pred-bc62a4690744a69"></a> `managed_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_MANAGED_MEMORY_POOL_H，编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `resource_with` 必须对 `managed_memory_pool_ref, ::cuda::mr::device_accessible` 成立。 [原特化第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/managed_memory_pool.h#L149)

<a id="pred-9157162707a135b"></a> `managed_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_MANAGED_MEMORY_POOL_H，编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `resource_with` 必须对 `managed_memory_pool_ref, ::cuda::mr::host_accessible` 成立。 [原特化第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/managed_memory_pool.h#L150)

<a id="pred-6014a0dacef708f"></a> `pinned_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_PINNED_MEMORY_POOL_H，编译分支 _CCCL_HAS_CTK()，编译分支 _CCCL_CTK_AT_LEAST(12, 9) 生效时，编译期类型判定 `resource_with` 必须对 `pinned_memory_pool, ::cuda::mr::device_accessible` 成立。 [原特化第 179 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/pinned_memory_pool.h#L179)

<a id="pred-fdacaf2ad1dcce0"></a> `pinned_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_PINNED_MEMORY_POOL_H，编译分支 _CCCL_HAS_CTK()，编译分支 _CCCL_CTK_AT_LEAST(12, 9) 生效时，编译期类型判定 `resource_with` 必须对 `pinned_memory_pool, ::cuda::mr::host_accessible` 成立。 [原特化第 180 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/pinned_memory_pool.h#L180)

<a id="pred-ede84cc299b7232"></a> `pinned_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_PINNED_MEMORY_POOL_H，编译分支 _CCCL_HAS_CTK()，编译分支 _CCCL_CTK_AT_LEAST(12, 9) 生效时，编译期类型判定 `resource_with` 必须对 `pinned_memory_pool_ref, ::cuda::mr::device_accessible` 成立。 [原特化第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/pinned_memory_pool.h#L176)

<a id="pred-28aa90e01d04090"></a> `pinned_memory_pool`。编译分支 _CUDA___MEMORY_RESOURCE_PINNED_MEMORY_POOL_H，编译分支 _CCCL_HAS_CTK()，编译分支 _CCCL_CTK_AT_LEAST(12, 9) 生效时，编译期类型判定 `resource_with` 必须对 `pinned_memory_pool_ref, ::cuda::mr::host_accessible` 成立。 [原特化第 177 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_pool/pinned_memory_pool.h#L177)

<a id="pred-4131d20fb229d59"></a> `shared_resource`。编译分支 _CUDA___MEMORY_RESOURCE_SHARED_RESOURCE_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `synchronous_resource` 必须对 `_Resource` 成立。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory_resource/shared_resource.h#L57)

<a id="pred-7b0b2bcf71330cf"></a> `any_resource`。编译分支 __CUDA_ARCH__ 生效时，编译期类型判定 `has_property` 必须对 `host_device_resource, cuda::mr::device_accessible` 成立。 [原特化第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_resource.cu#L228)

<a id="pred-964af5a5f0eaab6"></a> `any_resource`。编译分支 __CUDA_ARCH__ 生效时，编译期类型判定 `has_property` 必须对 `host_device_resource, cuda::mr::host_accessible` 成立。 [原特化第 229 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_resource.cu#L229)

<a id="pred-fff3ef938433448"></a> `any_resource`。编译分支 __CUDA_ARCH__ 生效时，编译期类型判定 `synchronous_resource_with` 必须对 `TestResource, ::cuda::mr::host_accessible` 成立。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/any_resource/any_resource.cu#L23)

<a id="pred-da9aa0f15e14bbd"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, Alloc` 成立。 [原特化第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L130)

<a id="pred-4a0cadcbb6b87c6"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, Comp, Alloc` 成立。 [原特化第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L120)

<a id="pred-cd1d82056b759fa"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, Comp` 成立。 [原特化第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L114)

<a id="pred-71213f417c836ca"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter` 成立。 [原特化第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L108)

<a id="pred-1a84e92b82ed0ab"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, AllocAsComp, Alloc` 成立。 [原特化第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L139)

<a id="pred-7445ab8b7042d88"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, Comp, BadAlloc` 成立。 [原特化第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L141)

<a id="pred-1fe682095e2a519"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, AllocAsComp, Alloc` 成立。 [原特化第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L123)

<a id="pred-b09eef7eab249f6"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, Comp, BadAlloc` 成立。 [原特化第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L125)

<a id="pred-38e51249675c20c"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, Alloc` 成立。 [原特化第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L131)

<a id="pred-d7d0895dbae806a"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, Comp, Alloc` 成立。 [原特化第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L121)

<a id="pred-faf94b41c796a43"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, Comp` 成立。 [原特化第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L115)

<a id="pred-744869c175f6410"></a> `::AssociativeContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter` 成立。 [原特化第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L109)

<a id="pred-52cc5d1e3520703"></a> `::SequenceContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Alloc` 成立。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L76)

<a id="pred-43d9cd9cb99cf5c"></a> `::SequenceContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, BadAlloc` 成立。 [原特化第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L71)

<a id="pred-d3bc906e40d7e17"></a> `::SequenceContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, Alloc` 成立。 [原特化第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L69)

<a id="pred-b1ad1e06dbc1229"></a> `::SequenceContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter` 成立。 [原特化第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L64)

<a id="pred-b87e3df09aa4e1f"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(c * Int<0>{})`。 [原特化第 46 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L46)

<a id="pred-f5c026c41efa32b"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(c * Int<0>{})`。 [原特化第 57 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L57)

<a id="pred-0c2efde65987990"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `2*c_value, decltype(c * Int<2>{})`。 [原特化第 47 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L47)

<a id="pred-c17d919daeca825"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `2*c_value, decltype(c * Int<2>{})`。 [原特化第 58 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L58)

<a id="pred-0327ef251e0a1fb"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `c_value, c_type`。 [原特化第 45 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L45)

<a id="pred-ecc557d21d48790"></a> `CuTe_core / MakeIntegerSequence`。模板的类型与编译期常量须通过匹配测试；实际模板参数 `c_value, c_type`。 [原特化第 56 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cute/core/constants.cpp#L56)

<a id="pred-aeacbc8758e38e8"></a> `SM90_ClusterLaunch / Kernel_3`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED) 生效时，排除以下情形（`decltype(&p1)`、`OverloadedOperatorAmpersand*` 必须满足“类型相同”）。 [原特化第 342 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L342)

<a id="pred-cfe661c13a2c91a"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, Alloc` 成立。 [原特化第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L240)

<a id="pred-6fd2240755f7f90"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, size_t, Alloc` 成立。 [原特化第 231 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L231)

<a id="pred-776cf1fe03168d6"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, size_t, Hash, Alloc` 成立。 [原特化第 248 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L248)

<a id="pred-024021f8c0d87e5"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, size_t, Hash, Pred, Alloc` 成立。 [原特化第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L217)

<a id="pred-8eb6841ce2376a6"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, size_t, Hash, Pred` 成立。 [原特化第 205 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L205)

<a id="pred-e05c8bc7ea30517"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, size_t, Hash` 成立。 [原特化第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L195)

<a id="pred-c6bec237d558bd6"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter, size_t` 成立。 [原特化第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L189)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
