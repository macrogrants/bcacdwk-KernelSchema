# PORTABLE primitives · 复合类型与条件选择（6）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-aea80cb77752ece"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, BadIter, BadIter` 成立。 [原特化第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L183)

<a id="pred-f9bebed56331ebb"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, BadAlloc` 成立。 [原特化第 301 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L301)

<a id="pred-b31bb86eb817023"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, AllocAsHash, Alloc` 成立。 [原特化第 296 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L296)

<a id="pred-c9fcd740ce652e4"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, AllocAsHash, Pred, Alloc` 成立。 [原特化第 279 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L279)

<a id="pred-b775e389768686e"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, AllocAsHash, Pred` 成立。 [原特化第 270 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L270)

<a id="pred-b9ee8e32e818baf"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, BadHash, Alloc` 成立。 [原特化第 294 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L294)

<a id="pred-f91394138fac9d9"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, BadHash, Pred, Alloc` 成立。 [原特化第 277 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L277)

<a id="pred-10b6b722a6b56ef"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, BadHash, Pred` 成立。 [原特化第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L268)

<a id="pred-068430fe241676e"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, BadHash` 成立。 [原特化第 261 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L261)

<a id="pred-d328a1c5071cf79"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, Hash, AllocAsPred, Alloc` 成立。 [原特化第 281 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L281)

<a id="pred-9811cd7cf0f4806"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, InitList, size_t, Hash, Pred, BadAlloc` 成立。 [原特化第 283 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L283)

<a id="pred-e52579824349e74"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, BadAlloc` 成立。 [原特化第 243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L243)

<a id="pred-68ee361b314682d"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, AllocAsHash, Alloc` 成立。 [原特化第 253 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L253)

<a id="pred-0dd7d1153c94b9d"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, AllocAsHash, Pred, Alloc` 成立。 [原特化第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L222)

<a id="pred-e5a28354acfacda"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, AllocAsHash, Pred` 成立。 [原特化第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L210)

<a id="pred-4d7970f9be720cc"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, BadHash, Alloc` 成立。 [原特化第 251 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L251)

<a id="pred-0b5b4b2fb783c29"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, BadHash, Pred, Alloc` 成立。 [原特化第 220 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L220)

<a id="pred-6cccb195c3da882"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, BadHash, Pred` 成立。 [原特化第 208 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L208)

<a id="pred-4d694fc2915dede"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, BadHash` 成立。 [原特化第 198 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L198)

<a id="pred-5321ddd22127c7e"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, Hash, AllocAsPred, Alloc` 成立。 [原特化第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L224)

<a id="pred-75899874e9c09e6"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, Iter, Iter, size_t, Hash, Pred, BadAlloc` 成立。 [原特化第 226 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L226)

<a id="pred-7dfd4233c23fda2"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, Alloc` 成立。 [原特化第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L241)

<a id="pred-b06a3bbf46f40aa"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, size_t, Alloc` 成立。 [原特化第 232 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L232)

<a id="pred-c3d159da677d2c5"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, size_t, Hash, Alloc` 成立。 [原特化第 249 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L249)

<a id="pred-99022b4f933d8c7"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, size_t, Hash, Pred, Alloc` 成立。 [原特化第 218 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L218)

<a id="pred-46f689ccf148e09"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, size_t, Hash, Pred` 成立。 [原特化第 206 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L206)

<a id="pred-ffbd5f488a19909"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, size_t, Hash` 成立。 [原特化第 196 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L196)

<a id="pred-38d474775e158f0"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter, size_t` 成立。 [原特化第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L190)

<a id="pred-ed5714d3c77ff9e"></a> `::UnorderedContainerDeductionGuidesSfinaeAway`。编译分支 TEST_SUPPORT_DEDUCTION_GUIDES_SFINAE_CHECKS_H 生效时，编译期类型判定 `SFINAEs_away` 必须对 `Container, OutputIter, OutputIter` 成立。 [原特化第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/deduction_guides_sfinae_checks.h#L184)

<a id="pred-894b7ffb92cca0a"></a> `::__attr_from_param_type`。条件分支 (::cuda::std::is_same_v<_ParamEnum, ::CUFileSizeTConfigParameter_t>)，前项的 else 分支，条件分支 (::cuda::std::is_same_v<_ParamEnum, ::CUFileBoolConfigParameter_t>)，前项的 else 分支 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `_ParamEnum`。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cufile/driver_attributes.cuh#L44)

<a id="pred-1ef14d9c4d52880"></a> `::__buf_`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `is_copy_constructible` 必须对 `decay_t<_Resource>` 成立。 [原特化第 278 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L278)

<a id="pred-17b0b3374b543b5"></a> `::__buf_`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `is_copy_constructible` 必须对 `decay_t<_Resource>` 成立。 [原特化第 322 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L322)

<a id="pred-cea7e0ec8bf3ebb"></a> `::__buf_`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK()，编译分支 _CCCL_DOXYGEN_INVOKED 生效时，编译期类型判定 `is_copy_constructible` 必须对 `decay_t<_Resource>` 成立。 [原特化第 346 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L346)

<a id="pred-b434ff220bd82fd"></a> `::__copy_cross`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `contiguous_iterator` 必须对 `_Iter` 成立。 [原特化第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L165)

<a id="pred-f1071e6058ea41b"></a> `::__hierarchy_level_desc_base`。编译分支 _CUDA___HIERARCHY_LEVEL_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `__is_cuda_std_extents` 必须对 `_Exts` 成立。 [原特化第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/level_dimensions.h#L130)

<a id="pred-7d3d6c5d2b4f69d"></a> `::__hierarchy_level_desc_base`。编译分支 _CUDA___HIERARCHY_LEVEL_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `__is_hierarchy_level` 必须对 `_Level` 成立。 [原特化第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/level_dimensions.h#L129)

<a id="pred-875d6214cdd0499"></a> `::__just_from_t<_JustFromTag, _SetTag>::operator()`。编译分支 __CUDAX_EXECUTION_JUST_FROM 生效时，编译期类型判定 `__valid_completion_signatures` 必须对 `__completions` 成立。 [原特化第 178 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/just_from.cuh#L178)

<a id="pred-c2d0cfb63a93bc4"></a> `::__memsetAsync`。编译分支 _CUDA___DRIVER_DRIVER_API_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC)，条件分支 (sizeof(_Tp) == 1)，前项的 else 分支，条件分支 (sizeof(_Tp) == 2)，前项的 else 分支，条件分支 (sizeof(_Tp) == 4)，前项的 else 分支 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `_Tp`。 [原特化第 368 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__driver/driver_api.h#L368)

<a id="pred-4b4e46af2e0b827"></a> `::__pointer_attribute_value_type_t_impl`。编译分支 _CUDA___DRIVER_DRIVER_API_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC)，条件分支 (_Attr == ::CU_POINTER_ATTRIBUTE_CONTEXT)，前项的 else 分支，条件分支 (_Attr == ::CU_POINTER_ATTRIBUTE_MEMORY_TYPE)，前项的 else 分支，条件分支 (_Attr == ::CU_POINTER_ATTRIBUTE_DEVICE_POINTER || _Attr == ::CU_POINTER_ATTRIBUTE_HOST_POINTER)，前项的 else 分支，条件分支 (_Attr == ::CU_POINTER_ATTRIBUTE_IS_MANAGED || _Attr == ::CU_POINTER_ATTRIBUTE_MAPPED)，前项的 else 分支，条件分支 (_Attr == ::CU_POINTER_ATTRIBUTE_DEVICE_ORDINAL)，前项的 else 分支，条件分支 (_Attr == ::CU_POINTER_ATTRIBUTE_MEMPOOL_HANDLE)，前项的 else 分支 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `decltype(_Attr)`。 [原特化第 524 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__driver/driver_api.h#L524)

<a id="pred-73e39ff04776c46"></a> `::__process_config_args`。编译分支 _CUDA___LAUNCH_CONFIGURATION_H，编译分支 _CCCL_HAS_CTK() && !_CCCL_COMPILER(NVRTC)，条件分支 (::cuda::std::is_base_of_v<__detail::launch_option, Arg>) 生效时，参数包中的元素按折叠运算逐项检查 `(::cuda::std::is_base_of_v<__detail::launch_option, Rest> && ...)`。 [原特化第 739 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__launch/configuration.h#L739)

<a id="pred-469833c110932ec"></a> `::add`。编译分支 __CUDAX_GRAPH_GRAPH_BUILDER_REF 生效时，编译期类型判定 `_IsSame` 必须对 `decltype(__node.__add_to_graph(__graph_, __deps)), graph_node_ref` 成立。 [原特化第 235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__graph/graph_builder_ref.cuh#L235)

<a id="pred-3d7e40bfaaa2e3a"></a> `::allgather_kernel`。此特化执行编译期谓词 `is_valid_mode<args.use_local_tp, use_inter_tp>(mode)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1847)

<a id="pred-aeeb4e963167699"></a> `::allgather_kernel`。此特化执行编译期谓词 `is_valid_op<args.use_local_tp, args.use_local_dp, use_inter_tp, use_inter_dp>(op)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1845 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1845)

<a id="pred-31212b477deb377"></a> `::allgather_kernel`。调用判定 `is_valid_block_y` 的结果须为真；判定实参 `block_size_y, local_tp_size, local_dp_size, mode`。 [原特化第 1848 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1848)

<a id="pred-09cede48292770a"></a> `::allgather_multicast_multi`。此特化执行编译期谓词 `args.use_multicast && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1590)

<a id="pred-e810f1a4b9c166d"></a> `::allgather_multicast_single`。此特化执行编译期谓词 `args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1461)

<a id="pred-1ebf631b8a928de"></a> `::allgather_unicast_multi`。此特化执行编译期谓词 `!args.use_multicast && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1717)

<a id="pred-41c439334f3b110"></a> `::allgather_unicast_single`。此特化执行编译期谓词 `!args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1524 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1524)

<a id="pred-74e11c4ef4a8bef"></a> `::allreduce_kernel`。此特化执行编译期谓词 `is_valid_mode<args.use_local_tp, use_inter_tp>(mode)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1422)

<a id="pred-dad1e9cb9df9eb7"></a> `::allreduce_kernel`。此特化执行编译期谓词 `is_valid_op<args.use_local_tp, args.use_local_dp, use_inter_tp, use_inter_dp>(op)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1420)

<a id="pred-420230e9d265897"></a> `::allreduce_kernel`。调用判定 `is_valid_block_y` 的结果须为真；判定实参 `block_size_y, local_tp_size, local_dp_size, mode`。 [原特化第 1423 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1423)

<a id="pred-b22a34aacd3c040"></a> `::allreduce_kernel`。条件分支 (is_opt_waits_mode(mode))，前项的 else 分支，条件分支 (is_opt_bytes1_mode(mode))，前项的 else 分支 生效时，此特化执行编译期谓词 `is_opt_bytes2_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1446)

<a id="pred-8ee9d50afe21a90"></a> `::allreduce_opt_bytes1_multicast_multi`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && args.use_multicast && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 683 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L683)

<a id="pred-a110907775a36b6"></a> `::allreduce_opt_bytes1_multicast_single`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 494 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L494)

<a id="pred-beac20f6c149a71"></a> `::allreduce_opt_bytes1_unicast_multi`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && !args.use_multicast && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L825)

<a id="pred-ac5ac60aa63bd02"></a> `::allreduce_opt_bytes1_unicast_single`。此特化执行编译期谓词 `is_opt_bytes1_mode(mode) && !args.use_multicast && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L589)

<a id="pred-e5aa3e38f71f10c"></a> `::allreduce_opt_bytes2_multicast`。此特化执行编译期谓词 `is_opt_bytes2_mode(mode) && args.use_multicast && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 963 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L963)

<a id="pred-193f060ef4499c1"></a> `::allreduce_opt_bytes2_unicast`。此特化执行编译期谓词 `is_opt_bytes2_mode(mode) && !args.use_multicast && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 1193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L1193)

<a id="pred-eec3f9d6827dc68"></a> `::allreduce_opt_waits_multi`。此特化执行编译期谓词 `is_opt_waits_mode(mode) && args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 393 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L393)

<a id="pred-d136bf7640ab1e3"></a> `::allreduce_opt_waits_single`。此特化执行编译期谓词 `is_opt_waits_mode(mode) && !args.use_inter`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/mixed_comm.cuh#L328)

<a id="pred-a2c4a211ae4233e"></a> `::async_contract_fulfillment memcpy_async_tx`。编译分支 _CCCL_CUDA_COMPILATION()，编译分支 __cccl_ptx_isa >= 800，编译分支 !_CCCL_COMPILER(GCC) || _CCCL_COMPILER(GCC, >, 4, 8) 生效时，类型须能按字节作平凡复制；实际模板参数 `_Tp`。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async_tx.h#L58)

<a id="pred-706d7faed2ce257"></a> `::bit_reverse`。编译分支 _CUDA___BIT_BIT_REVERSE_H 生效时，编译期类型判定 `__cccl_is_cv_unsigned_integer` 必须对 `_Tp` 成立。 [原特化第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bit_reverse.h#L182)

<a id="pred-b7577850f8843d5"></a> `::bit_width`。要求无符号整数；实际模板参数 `T`。 [原特化第 148 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/numeric/math.hpp#L148)

<a id="pred-7da498df04d4b8b"></a> `::bit_width`。要求无符号整数；实际模板参数 `T`。 [原特化第 148 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/numeric/math.hpp#L148)

<a id="pred-edc1d8f40009bfc"></a> `::block_dims`。编译分支 _CUDA___HIERARCHY_LEVEL_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，此特化执行编译期谓词 `__detail::__dimensions_handler<_Dims>::__is_type_supported`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/level_dimensions.h#L233)

<a id="pred-9a950e6eb23cbe4"></a> `::buffer`。编译分支 _CUDA___CONTAINER_BUFFER_H，编译分支 _CCCL_HAS_CTK() 生效时，编译期类型判定 `is_copy_constructible` 必须对 `decay_t<_Resource>` 成立。 [原特化第 252 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/buffer.h#L252)

<a id="pred-366248f5748fd89"></a> `::cccl_device_binary_transform_build_ex`。类型须能按字节作平凡复制；实际模板参数 `decltype(policy_sel)`。 [原特化第 531 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/transform.cu#L531)

<a id="pred-17588fdc56e57ec"></a> `::cccl_device_unary_transform_build_ex`。类型须能按字节作平凡复制；实际模板参数 `decltype(policy_sel)`。 [原特化第 330 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/transform.cu#L330)

<a id="pred-f077da3f1786c3b"></a> `::cluster_dims`。编译分支 _CUDA___HIERARCHY_LEVEL_DIMENSIONS_H，编译分支 _CCCL_HAS_CTK() 生效时，此特化执行编译期谓词 `__detail::__dimensions_handler<_Dims>::__is_type_supported`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 208 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/level_dimensions.h#L208)

<a id="pred-f33dab7c7ec7a77"></a> `::complement`。条件分支 (is_constant<0, Stride>::value)，前项的 else 分支 生效时，排除以下情形（模板的类型与编译期常量须通过匹配测试；实际模板参数 `0, decltype(new_shape)`）。 [原特化第 1203 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cute/layout.hpp#L1203)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
