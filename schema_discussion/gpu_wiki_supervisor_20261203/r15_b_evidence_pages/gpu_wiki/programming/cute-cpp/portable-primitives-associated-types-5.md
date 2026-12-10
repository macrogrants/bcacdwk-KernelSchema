# PORTABLE primitives · 构建器与关联类型（5）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-96bb69694249ee"></a> **`array`**。

<a id="type-96bb69694249ee-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array.hpp#L44)

<a id="type-ec3637427d84a6"></a> **`array<T, 0>`**。

<a id="type-ec3637427d84a6-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array.hpp#L201)

<a id="type-69fbcf48e2323e"></a> **`array<T, 0>`**。

<a id="type-69fbcf48e2323e-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array.hpp#L201)

<a id="type-1c88ce39803cae"></a> **`array_subbyte`**。

<a id="type-1c88ce39803cae-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L381)

<a id="type-de1b526c3168f7"></a> **`array_subbyte`**。

<a id="type-de1b526c3168f7-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L381)

<a id="type-0f045cc1f8f28f"></a> **`both_members`**。

<a id="type-0f045cc1f8f28f-194547"></a> 元素表示 `element_type` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.assoc.types/readable.traits/iter_value_t.pass.cpp#L40)

<a id="type-dd09c303ffa148"></a> **`checked_accessor`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-dd09c303ffa148-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L116)

<a id="type-829ccfa1e2acf1"></a> **`checked_accessor`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-829ccfa1e2acf1-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L119)

<a id="type-6c3d29b334e29c"></a> **`checked_accessor<const double>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-6c3d29b334e29c-2e84ec"></a> 元素表示 `element_type` 在此特化采用 `const double`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L284)

<a id="type-f4c4fa466b54a2"></a> **`checked_accessor<const double>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-f4c4fa466b54a2-2e84ec"></a> 元素表示 `element_type` 在此特化采用 `const double`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L287)

<a id="type-1788aefcdda865"></a> **`checked_accessor<const float>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-1788aefcdda865-58af30"></a> 元素表示 `element_type` 在此特化采用 `const float`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L251)

<a id="type-33ff783784cac1"></a> **`checked_accessor<const float>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-33ff783784cac1-58af30"></a> 元素表示 `element_type` 在此特化采用 `const float`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L254)

<a id="type-f92ffae775b102"></a> **`checked_accessor<const unsigned>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-f92ffae775b102-25b71c"></a> 元素表示 `element_type` 在此特化采用 `const unsigned`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L212)

<a id="type-ba5fa37865aa69"></a> **`checked_accessor<const unsigned>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-ba5fa37865aa69-25b71c"></a> 元素表示 `element_type` 在此特化采用 `const unsigned`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L215)

<a id="type-00e174722fc108"></a> **`checked_accessor<double>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-00e174722fc108-194547"></a> 元素表示 `element_type` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L152)

<a id="type-12b80849a94b27"></a> **`checked_accessor<double>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-12b80849a94b27-194547"></a> 元素表示 `element_type` 在此特化采用 `double`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L155)

<a id="type-554acf1ab16d4b"></a> **`checked_accessor<unsigned>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-554acf1ab16d4b-34a9a2"></a> 元素表示 `element_type` 在此特化采用 `unsigned`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L184)

<a id="type-f1331c9d71943c"></a> **`checked_accessor<unsigned>`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-f1331c9d71943c-34a9a2"></a> 元素表示 `element_type` 在此特化采用 `unsigned`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L187)

<a id="type-1caa3f1bf3ee06"></a> **`conjugated_accessor::namespace`**。条件 `编译分支 _CUDA_STD___LINALG_CONJUGATED_H`。

<a id="type-1caa3f1bf3ee06-a99fa2"></a> 元素表示 `__nested_element_type` 随 `_NestedAccessor` 的关联类型 `element_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/conjugated.h#L49)

<a id="type-1caa3f1bf3ee06-9f8ef4"></a> 元素表示 `element_type` 在此特化采用 `add_const_t<__nc_result_type>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/conjugated.h#L53)

<a id="type-3441dd092a3a4f"></a> **`contiguous_iterator::operator*`**。条件 `编译分支 SUPPORT_TEST_ITERATORS_H`。

<a id="type-3441dd092a3a4f-a8d6af"></a> 元素表示 `element_type` 在此特化采用 `typename cuda::std::remove_pointer<It>::type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_iterators.h#L580)

<a id="type-68bd32206fd76c"></a> **`conv_test_accessor_c`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-68bd32206fd76c-d72eeb"></a> 元素表示 `element_type` 在此特化采用 `const T`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L355)

<a id="type-26ddeedf998430"></a> **`conv_test_accessor_c`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-26ddeedf998430-d72eeb"></a> 元素表示 `element_type` 在此特化采用 `const T`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L358)

<a id="type-d7482270f8f2ee"></a> **`conv_test_accessor_nc`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-d7482270f8f2ee-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L323)

<a id="type-0604f6bcbe06fc"></a> **`conv_test_accessor_nc`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-0604f6bcbe06fc-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L326)

<a id="type-eaee4bb2196ed8"></a> **`convertible_accessor_but_not_handle`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-eaee4bb2196ed8-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/containers/views/mdspan/mdspan/CustomTestAccessors.h#L394)

<a id="type-f460b3425f4b94"></a> **`convertible_accessor_but_not_handle`**。条件 `编译分支 TEST_STD_CONTAINERS_VIEWS_MDSPAN_MDSPAN_CUSTOM_TEST_ACCESSORS_H`。

<a id="type-f460b3425f4b94-9f526a"></a> 元素表示 `element_type` 在此特化采用 `ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/CustomTestAccessors.h#L397)

<a id="type-4c110918297e61"></a> **`cute`**。

<a id="type-4c110918297e61-afda80"></a> 坐标步长 `Stride` 在此特化采用 `tuple<Strides...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L51)

<a id="type-4c110918297e61-bffe55"></a> tile 的表示 `Tile` 在此特化采用 `tuple<Layouts...>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/layout.hpp#L60)

<a id="type-bcc839b9566ac8"></a> **`cutlass`**。

<a id="type-bcc839b9566ac8-341ba7"></a> 最终 kernel 类型 `GetUnderlyingKernel_t` 在此特化采用 `typename GetUnderlyingKernel<T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/device_kernel.h#L67)

<a id="type-5c70d90063e7ea"></a> **`data_impl_base`**。

<a id="type-5c70d90063e7ea-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/data_interface.cuh#L371)

<a id="type-de2951bdfb7092"></a> **`default_accessor`**。条件 `编译分支 _CUDA_STD___MDSPAN_DEFAULT_ACCESSOR_H`。

<a id="type-de2951bdfb7092-f6c4f5"></a> 元素表示 `element_type` 在此特化采用 `_ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__mdspan/default_accessor.h#L49)

<a id="type-a8c7c00f9bb3ad"></a> **`different_value_element_members`**。

<a id="type-a8c7c00f9bb3ad-411365"></a> 元素表示 `element_type` 在此特化采用 `long`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.assoc.types/readable.traits/iter_value_t.pass.cpp#L59)

<a id="type-81037b3b30e193"></a> **`element_type_indirection`**。条件 `编译分支 LIBCUDACXX_TEST_SUPPORT_READ_WRITE_H`。

<a id="type-81037b3b30e193-411365"></a> 元素表示 `element_type` 在此特化采用 `long`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/read_write.h#L20)

<a id="type-cccd0730f959c3"></a> **`frozen_logical_data`**。

<a id="type-cccd0730f959c3-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/frozen_logical_data.cuh#L256)

<a id="type-10ba5f0d9b352d"></a> **`iter_adaptor`**。

<a id="type-10ba5f0d9b352d-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_base.hpp#L138)

<a id="type-5c5b77eafde096"></a> **`iter_e`**。

<a id="type-5c5b77eafde096-348f10"></a> 元素表示 `iter_element` 在此特化采用 `detail::iter_e<T>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_base.hpp#L69)

<a id="type-5c5b77eafde096-4b6e05"></a> 元素表示 `iter_element_t` 在此特化采用 `typename iter_element<T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_base.hpp#L71)

<a id="type-1d4c4c9472330a"></a> **`iterator_traits`**。

<a id="type-1d4c4c9472330a-411cad"></a> 元素表示 `element_type` 在此特化采用 `iter_element_t<Iterator>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_base.hpp#L90)

<a id="type-03dc5aa15c5663"></a> **`logical_data`**。

<a id="type-03dc5aa15c5663-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/logical_data.cuh#L2292)

<a id="type-1508c727299647"></a> **`mdspan`**。条件 `编译分支 _CUDA_STD___MDSPAN_MDSPAN_H`。

<a id="type-1508c727299647-f6c4f5"></a> 元素表示 `element_type` 在此特化采用 `_ElementType`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__mdspan/mdspan.h#L131)

<a id="type-343e6216f3b024"></a> **`mismatch_value_iter_ref_t`**。条件 `编译分支 TEST_STD_VER < 2020`。

<a id="type-343e6216f3b024-47a3ba"></a> 元素表示 `element_type` 在此特化采用 `short`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.concepts/iterator.concept.random.access/contiguous_iterator.compile.pass.cpp#L98)

<a id="type-160c1172801998"></a> **`mx_float4_t`**。

<a id="type-160c1172801998-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float_subbyte.h#L499)

<a id="type-718d3eb433fb6c"></a> **`mx_float6_t`**。

<a id="type-718d3eb433fb6c-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float_subbyte.h#L487)

<a id="type-59293cd049af79"></a> **`mx_float8_t`**。

<a id="type-59293cd049af79-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float8.h#L1325)

<a id="type-3ca720e1da8efc"></a> **`mx_float8_t`**。

<a id="type-3ca720e1da8efc-9217c4"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/float8.h#L1311)

<a id="type-3c8c35ce5d6704"></a> **`no_operator_arrow`**。

<a id="type-3c8c35ce5d6704-ab591c"></a> 元素表示 `element_type` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.concepts/iterator.concept.random.access/contiguous_iterator.compile.pass.cpp#L366)

<a id="type-b3c891ed885b35"></a> **`nv_float4_t`**。

<a id="type-b3c891ed885b35-d0445b"></a> 缩放表示 `ScaleFactorType` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/float_subbyte.h#L511)

<a id="type-8f9adeb9eae852"></a> **`packed_scale_t`**。

<a id="type-8f9adeb9eae852-efe85a"></a> 流水级 `Stage` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L287)

<a id="type-32e66be432c85d"></a> **`packed_scale_t`**。

<a id="type-32e66be432c85d-efe85a"></a> 流水级 `Stage` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/tools/util/include/cutlass/util/mixed_dtype_utils.hpp#L228)

<a id="type-916a699e6c4079"></a> **`pointer_traits`**。条件 `编译分支 __CUDAX__CONTAINERS_HETEROGENEOUS_ITERATOR_CUH，编译分支 _CCCL_HAS_CTK()`。

<a id="type-916a699e6c4079-cfff03"></a> 元素表示 `element_type` 在此特化采用 `_Tp`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__container/heterogeneous_iterator.h#L423)

<a id="type-28e99cb828da5d"></a> **`pointer_traits<C<char>::pointer>`**。

<a id="type-28e99cb828da5d-f60a97"></a> 元素表示 `element_type` 在此特化采用 `char`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/utilities/memory/allocator.traits/allocator.traits.types/difference_type.pass.cpp#L67)

<a id="type-77e8c3d3e63791"></a> **`pointer_traits<__bounded_iter<_Iterator>>`**。条件 `编译分支 _CUDA_STD___ITERATOR_BOUNDED_ITER_H`。

<a id="type-77e8c3d3e63791-0676b5"></a> 元素表示 `element_type` 在此特化采用 `typename pointer_traits<_Iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__iterator/bounded_iter.h#L240)

<a id="type-cfdb3f644a2a19"></a> **`pointer_traits<counted_iterator<_Iter>, enable_if_t<contiguous_iterator<_Iter>>>`**。条件 `编译分支 _CUDA_STD___ITERATOR_COUNTED_ITERATOR_H，编译分支 _CCCL_HAS_CONCEPTS()，编译分支 _CCCL_HAS_CONCEPTS()，前项的 else 分支`。

<a id="type-cfdb3f644a2a19-7ff03b"></a> 元素表示 `element_type` 在此特化采用 `typename pointer_traits<_Iter>::element_type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__iterator/counted_iterator.h#L451)

<a id="type-4a06738212a501"></a> **`pointer_traits<to_address_wrong_return_type>`**。

<a id="type-4a06738212a501-bf7108"></a> 元素表示 `element_type` 在此特化采用 void（此别名无该类型的值）。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.concepts/iterator.concept.random.access/contiguous_iterator.compile.pass.cpp#L286)

<a id="type-4359b89b7ef152"></a> **`reciprocal_approximate<cutlass::float_ue8m0_t>::plus<nvcuda::wmma::fragment<Use, m, n, k, T, Layout>>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-4359b89b7ef152-e90d7a"></a> 元素或操作数表示 `ElementType` 随 `Fragment` 的关联类型 `element_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/functional.h#L1122)

<a id="type-f537b547dc7330"></a> **`reciprocal_approximate<cutlass::float_ue8m0_t>::plus<nvcuda::wmma::fragment<Use, m, n, k, T, Layout>>`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_ENABLED)`。

<a id="type-f537b547dc7330-e90d7a"></a> 元素或操作数表示 `ElementType` 随 `Fragment` 的关联类型 `element_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/functional.h#L1077)

<a id="type-61ec413b5ed506"></a> **`scaled_accessor::namespace`**。条件 `编译分支 _CUDA_STD___LINALG_SCALED_H`。

<a id="type-61ec413b5ed506-fd1e4d"></a> 元素表示 `element_type` 在此特化采用 `add_const_t< decltype(::cuda::std::declval<_ScalingFactor>() * ::cuda::std::declval<typename _NestedAccessor::element_type>())>`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__linalg/scaled.h#L48)

<a id="type-7d42fefc25ef15"></a> **`should_filter_tma_warp_specialized_gemm_problem_shape`**。条件 `编译分支 FAST_BUILD`。

<a id="type-7d42fefc25ef15-c08095"></a> `SupportedCtaShape` 的形状在该实例绑定为 `Shape<_128, _128, decltype(get<2>(TileShape{}))>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/cutlass_heuristic.h#L31)

<a id="type-7d42fefc25ef15-de9553"></a> `SupportedCgaShape` 的形状在该实例绑定为 `Shape<_1, _1, _1>`。 [具体特化](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/cutlass_heuristic.h#L33)

<a id="type-c7f684afff1bc4"></a> **`simple_contiguous_iterator`**。

<a id="type-c7f684afff1bc4-ab591c"></a> 元素表示 `element_type` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.concepts/iterator.concept.random.access/contiguous_iterator.compile.pass.cpp#L34)

<a id="type-a9c4e1c636324a"></a> **`sparse_ptr`**。

<a id="type-a9c4e1c636324a-183300"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<Iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_sparse.hpp#L104)

<a id="type-6e01973a0e7a50"></a> **`subbyte_iterator`**。

<a id="type-6e01973a0e7a50-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L217)

<a id="type-572d625f9fc950"></a> **`subbyte_iterator`**。

<a id="type-572d625f9fc950-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L217)

<a id="type-98232beda6da01"></a> **`subbyte_reference`**。

<a id="type-98232beda6da01-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cute/container/array_subbyte.hpp#L67)

<a id="type-66714fccbadefa"></a> **`subbyte_reference`**。

<a id="type-66714fccbadefa-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/container/array_subbyte.hpp#L67)

<a id="type-225dbf0df41ee0"></a> **`swizzle_ptr`**。

<a id="type-225dbf0df41ee0-0545e7"></a> 元素表示 `element_type` 在此特化采用 `typename iterator_traits<iterator>::element_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer_swizzle.hpp#L73)

<a id="type-061c8b3e90a5e9"></a> **`three_way_contiguous_iterator::operator*`**。条件 `编译分支 SUPPORT_TEST_ITERATORS_H，编译分支 _LIBCUDACXX_HAS_SPACESHIP_OPERATOR()`。

<a id="type-061c8b3e90a5e9-a8d6af"></a> 元素表示 `element_type` 在此特化采用 `typename cuda::std::remove_pointer<It>::type`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_iterators.h#L724)

<a id="type-a7c87f6011ce29"></a> **`tmem_ptr`**。

<a id="type-a7c87f6011ce29-78a89f"></a> 元素表示 `element_type` 在此特化采用 `T`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/pointer.hpp#L280)

<a id="type-96a585028ef855"></a> **`to_address_wrong_return_type`**。

<a id="type-96a585028ef855-ab591c"></a> 元素表示 `element_type` 在此特化采用 `int`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.concepts/iterator.concept.random.access/contiguous_iterator.compile.pass.cpp#L225)

<a id="type-49b694742c5c39"></a> **`tuple_element`**。

<a id="type-49b694742c5c39-9c59bc"></a> 元素表示 `tuple_element_t` 在此特化采用 `typename tuple_element<I,T>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/type_traits.hpp#L259)

<a id="type-67a22554068904"></a> **`wrong_iter_reference_t`**。

<a id="type-67a22554068904-47a3ba"></a> 元素表示 `element_type` 在此特化采用 `short`。 [具体特化](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/iterators/iterator.requirements/iterator.concepts/iterator.concept.random.access/contiguous_iterator.compile.pass.cpp#L162)

[返回PORTABLE primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-49de9f7ec)
