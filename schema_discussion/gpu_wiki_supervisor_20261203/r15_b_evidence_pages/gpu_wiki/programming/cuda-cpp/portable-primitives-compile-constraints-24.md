# PORTABLE primitives · 编译时的形状与类型条件（24）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## types.pass · `::test_mdspan_types`

<a id="gate-10c6bf83f6fa6767"></a> `typename MDS::extents_type`、`E` 必须满足“类型相同”。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L70)

<a id="gate-be69efb6b88387db"></a> `typename MDS::extents_type`、`E` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L73)

<a id="gate-1659197b9b360aa6"></a> `typename MDS::extents_type`、`E` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L73)

<a id="gate-1e7c1fecde3c26a6"></a> `typename MDS::index_type`、`typename E::index_type` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L76)


<a id="gate-196786a724373ccd"></a> `typename MDS::index_type`、`typename E::index_type` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L76)

<a id="gate-f214bdedffcb5ea1"></a> `typename MDS::index_type`、`typename E::index_type` 必须满足“类型相同”。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L79)

<a id="gate-f6bac63b63231ffe"></a> `typename MDS::index_type`、`typename E::index_type` 必须满足“类型相同”。 [cccl@87686768 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L79)

<a id="gate-088417900e30b922"></a> `typename MDS::layout_type`、`L` 必须满足“类型相同”。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L71)


<a id="gate-135783b7e4ade2f5"></a> `typename MDS::layout_type`、`L` 必须满足“类型相同”。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L71)

<a id="gate-85deee4ddb5a6f19"></a> `typename MDS::layout_type`、`L` 必须满足“类型相同”。 [cccl@87686768 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L74)

<a id="gate-7afe70a15bc5ed7e"></a> `typename MDS::layout_type`、`L` 必须满足“类型相同”。 [cccl@87686768 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L74)

<a id="gate-acb3be0016b203c2"></a> `typename MDS::mapping_type`、`typename L::template mapping<E>` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L73)


<a id="gate-5ea933b9bb2f49aa"></a> `typename MDS::mapping_type`、`typename L::template mapping<E>` 必须满足“类型相同”。 [cccl@87686768 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L73)

<a id="gate-4febabfc8ea36ad4"></a> `typename MDS::mapping_type`、`typename L::template mapping<E>` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L76)

<a id="gate-2088e2a565f8e10b"></a> `typename MDS::mapping_type`、`typename L::template mapping<E>` 必须满足“类型相同”。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L76)

<a id="gate-062c05c570a2814e"></a> `typename MDS::rank_type`、`typename E::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L78)


<a id="gate-6c0a897f0c62d546"></a> `typename MDS::rank_type`、`typename E::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L78)

<a id="gate-4f52fbad5d5d2f1a"></a> `typename MDS::rank_type`、`typename E::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L81)

<a id="gate-7e3462cdeddd5083"></a> `typename MDS::rank_type`、`typename E::rank_type` 必须满足“类型相同”。 [cccl@87686768 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L81)

<a id="gate-f53a21de3b1e819d"></a> `typename MDS::reference`、`typename A::reference` 必须满足“类型相同”。 [cccl@87686768 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L80)


<a id="gate-b8d9ac080b22caca"></a> `typename MDS::reference`、`typename A::reference` 必须满足“类型相同”。 [cccl@87686768 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L80)

<a id="gate-c9f0de2cf4b5b844"></a> `typename MDS::reference`、`typename A::reference` 必须满足“类型相同”。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L83)

<a id="gate-0ef23823b3e1a7cb"></a> `typename MDS::reference`、`typename A::reference` 必须满足“类型相同”。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L83)

<a id="gate-d6e198f41e9dd47c"></a> `typename MDS::size_type`、`typename E::size_type` 必须满足“类型相同”。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L77)


<a id="gate-6cafa8080776a5a6"></a> `typename MDS::size_type`、`typename E::size_type` 必须满足“类型相同”。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L77)

<a id="gate-76a67af5915b9c71"></a> `typename MDS::size_type`、`typename E::size_type` 必须满足“类型相同”。 [cccl@87686768 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L80)

<a id="gate-3f6d3cc9db7e079f"></a> `typename MDS::size_type`、`typename E::size_type` 必须满足“类型相同”。 [cccl@87686768 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L80)

<a id="gate-75b1a98e6ddad98e"></a> `typename MDS::value_type`、`cuda::std::remove_cv_t<T>` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/types.pass.cpp#L75)


<a id="gate-70c1ceb909476f40"></a> `typename MDS::value_type`、`cuda::std::remove_cv_t<T>` 必须满足“类型相同”。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/types.pass.cpp#L75)

<a id="gate-4162f9f2a3846e4c"></a> `typename MDS::value_type`、`cuda::std::remove_cv_t<T>` 必须满足“类型相同”。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/types.pass.cpp#L78)

<a id="gate-1346bd1c31028598"></a> `typename MDS::value_type`、`cuda::std::remove_cv_t<T>` 必须满足“类型相同”。 [cccl@87686768 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/types.pass.cpp#L78)

## types.pass · `::test_types`

<a id="gate-ef757d3c0898c8a6"></a> `T`、`typename cuda::complex<T>::value_type` 必须满足“类型相同”。 [cccl@87686768 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex/types.pass.cpp#L21)

## uabs.pass · `::test_type`

<a id="gate-cfb85ff796ae5812"></a> `decltype(cuda::uabs(T{}))`、`U` 必须满足“类型相同”。 [cccl@87686768 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/uabs.pass.cpp#L27)

## unary.minus.pass · `::test_fp_unary_minus`

<a id="gate-e77c2bdf8b1733d9"></a> 当 `条件分支 (cuda::std::__fp_is_signed_v<Fmt>)` 生效时，`decltype(-T{})`、`T` 必须满足“类型相同”。 [cccl@87686768 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/arithmetic_operators/unary.minus.pass.cpp#L30)

## unary.plus.pass · `::test_fp_unary_plus`

<a id="gate-ca5458e33a93a8b9"></a> `decltype(+T{})`、`T` 必须满足“类型相同”。 [cccl@87686768 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/arithmetic_operators/unary.plus.pass.cpp#L20)

## underscore · `::dice`

<a id="gate-365799c5cd224b54"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@e8ecfad7 第 169 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/underscore.hpp#L169)

## underscore · `::lift_dice`

<a id="gate-da44ca4461df0f4b"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/underscore.hpp#L149)

## underscore · `::lift_slice`

<a id="gate-460fb555a52da173"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@e8ecfad7 第 106 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/underscore.hpp#L106)

## underscore · `::slice`

<a id="gate-3d5d72e91d4c1318"></a> 当 `条件分支 (is_tuple<A>::value)` 生效时，`tuple_size<A>::value` 必须等于 `tuple_size<B>::value`。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/underscore.hpp#L126)

## uniformity.pass · `::test_small_n`

<a id="gate-cb7c993166166e51"></a> `N` 最大为 `5`。 [cccl@87686768 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/shuffle_iterator/uniformity.pass.cpp#L75)

## uninitialized_async_buffer · `my_property`

<a id="gate-9fbaff70ac821519"></a> `decltype(buf.begin())`、`TestType*` 必须满足“类型相同”。 [cccl@87686768 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L154)

<a id="gate-2179a1346ab1a599"></a> `decltype(buf.data())`、`TestType*` 必须满足“类型相同”。 [cccl@87686768 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L156)

<a id="gate-ba843cce8474faae"></a> `decltype(buf.end())`、`TestType*` 必须满足“类型相同”。 [cccl@87686768 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L155)

<a id="gate-f892935231986c98"></a> `decltype(cuda::std::as_const(buf).begin())`、`TestType const*` 必须满足“类型相同”。 [cccl@87686768 第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L165)

<a id="gate-63b21fd61efe24ae"></a> `decltype(cuda::std::as_const(buf).data())`、`TestType const*` 必须满足“类型相同”。 [cccl@87686768 第 167 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L167)

<a id="gate-1676967ac05616e9"></a> `decltype(cuda::std::as_const(buf).end())`、`TestType const*` 必须满足“类型相同”。 [cccl@87686768 第 166 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/uninitialized_async_buffer.cu#L166)

## uninitialized_buffer · `my_property`

<a id="gate-377e3c2f09a3f1d6"></a> `decltype(buf.begin())`、`TestType*` 必须满足“类型相同”。 [cccl@87686768 第 164 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L164)

<a id="gate-5832cd24c33f7df3"></a> `decltype(buf.data())`、`TestType*` 必须满足“类型相同”。 [cccl@87686768 第 166 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L166)

<a id="gate-f01742d6fe020145"></a> `decltype(buf.end())`、`TestType*` 必须满足“类型相同”。 [cccl@87686768 第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L165)

<a id="gate-14d07127764666f3"></a> `decltype(cuda::std::as_const(buf).begin())`、`TestType const*` 必须满足“类型相同”。 [cccl@87686768 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L174)

<a id="gate-62bbdadcc36a5630"></a> `decltype(cuda::std::as_const(buf).data())`、`TestType const*` 必须满足“类型相同”。 [cccl@87686768 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L176)

<a id="gate-c7ff132a3b80c657"></a> `decltype(cuda::std::as_const(buf).end())`、`TestType const*` 必须满足“类型相同”。 [cccl@87686768 第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L175)

## unique_by_key · `device_unique_by_key_policy`

<a id="gate-cd2b2a088b4d129e"></a> `cub::detail::choose_offset_t<OffsetT>`、`OffsetT` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/unique_by_key.cu#L35)

## unique_ptr_test_helper · `StoresIncomplete`

<a id="gate-a7262087b229d554"></a> 当 `编译分支 TEST_SUPPORT_UNIQUE_PTR_TEST_HELPER_H` 生效时，以下任选一项：（`IncompleteT`、`IncompleteType` 必须满足“类型相同”）；（`IncompleteT`、`IncompleteType[]` 必须满足“类型相同”）。 [cccl@87686768 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/unique_ptr_test_helper.h#L96)

## unittest · `unittest`

<a id="gate-d4f49b982f069677"></a> 当 `编译分支 _CCCL_DOXYGEN_INVOKED` 生效时，`decltype(t1)`、`::std::tuple<double, double, double>` 必须满足“类型相同”。 [cccl@87686768 第 634 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unittest.cuh#L634)

<a id="gate-8b1653d075ef7915"></a> 当 `编译分支 _CCCL_DOXYGEN_INVOKED，编译分支 STF_HAS_UNITTEST_WITH_ARGS` 生效时，`decltype(x)`、`T` 必须满足“类型相同”。 [cccl@87686768 第 535 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unittest.cuh#L535)

## utility · `::check_sends_stopped`

<a id="gate-164468a918a92251"></a> `cudax_async::sends_stopped<Sndr>` 必须等于 `SendsStopped`。 [cccl@87686768 第 263 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/common/utility.cuh#L263)

## utility · `__nil`

<a id="gate-e0292fbf8b5ab1fd"></a> 当 `编译分支 __CUDAX_EXECUTION_UTILITY` 生效时，`__is_nothrow` 必须为真。 [cccl@87686768 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/utility.cuh#L103)

<a id="gate-a5b61b1634d981e3"></a> 当 `编译分支 __CUDAX_EXECUTION_UTILITY` 生效时，`__is_nothrow` 必须为真。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/utility.cuh#L117)

## utils · `::Vec<uint32_t, 2> convertKCacheWordToF16`

<a id="gate-59a1db9a39050fa2"></a> 以下任选一项：（`InputElem`、`half` 必须满足“类型相同”）；（`InputElem`、`__nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 729 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L729)

<a id="gate-2358a6765bb1d42d"></a> `CacheElem 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 731 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L731)

## utils · `::Vec<uint32_t, 2> convertVCacheWordToF16`

<a id="gate-db2c3395aa35c68e"></a> 以下任选一项：（`InputElem`、`half` 必须满足“类型相同”）；（`InputElem`、`__nv_bfloat16` 必须满足“类型相同”）。 [flashinfer@0cb2bc9b 第 824 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L824)

<a id="gate-770dd602d6bb4a51"></a> `CacheElem 的字节数` 必须等于 `1`。 [flashinfer@0cb2bc9b 第 826 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L826)

## utils · `::__load_chunk`

<a id="gate-12ffe69bc4ef3297"></a> 当 `编译分支 _CUDAX___CUCO___HASH_FUNCTIONS_UTILS_CUH` 生效时，以下任选一项：（`_Tp 的字节数` 必须等于 `4`）；（`_Tp 的字节数` 必须等于 `8`）。 [cccl@87686768 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hash_functions/utils.cuh#L47)

## utils · `::applyF16ScalingFactor`

<a id="gate-d5ef5ad938907367"></a> 当 `条件分支 (mha::is_same_v<InputElem, half>)，前项的 else 分支` 生效时，`InputElem`、`__nv_bfloat16` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 874 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L874)

## utils · `::assertIsPowerOf2`

<a id="gate-d99020beda8c3b6d"></a> `(x & (x - 1))` 必须等于 `0`。 [flashinfer@0cb2bc9b 第 281 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L281)

## utils · `::hasBankConflict`

<a id="gate-9ef7307188bfd7fe"></a> 同时满足：（`T 的字节数` 可被 `4` 整除）；（`T 的字节数` 最大为 `16`）；（`alignof(T)` 必须等于 `T 的字节数`）。 [flashinfer@0cb2bc9b 第 286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L286)

## utils · `::load`

<a id="gate-68ff8f843fc243e1"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，以下任选一项：（`kBytes` 必须等于 `1`）；（`kBytes` 必须等于 `2`）；（`kBytes` 必须等于 `4`）；（`kBytes` 必须等于 `8`）；（`kBytes` 必须等于 `16`）。 [hpc-ops@383b07ad 第 177 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L177)

## utils · `::multi_store`

<a id="gate-4f9306798279116e"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，以下任选一项：（`kBytes` 必须等于 `8`）；（`kBytes` 必须等于 `16`）。 [hpc-ops@383b07ad 第 267 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L267)

## utils · `::retile_fragment`

<a id="gate-620b6977fc459761"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，`R` 最小为 `3`。 [hpc-ops@383b07ad 第 437 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L437)

## utils · `::smem_trans_and_interleave0189_mn_mn`

<a id="gate-20879f802dc34a97"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，以下任选一项：（同时满足：（`kM` 必须等于 `16`）；（`kN` 必须等于 `32`））；（同时满足：（`kM` 必须等于 `32`）；（`kN` 必须等于 `16`））。 [hpc-ops@383b07ad 第 474 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L474)

<a id="gate-16d98fb74c29f813"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，`STensor::rank` 必须等于 `2`。 [hpc-ops@383b07ad 第 470 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L470)

<a id="gate-c7022fa481669244"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，`T 的字节数` 必须等于 `1`。 [hpc-ops@383b07ad 第 469 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L469)

## utils · `::store`

<a id="gate-e241f6935f40fc31"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，以下任选一项：（`kBytes` 必须等于 `1`）；（`kBytes` 必须等于 `2`）；（`kBytes` 必须等于 `4`）；（`kBytes` 必须等于 `8`）；（`kBytes` 必须等于 `16`）。 [hpc-ops@383b07ad 第 206 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L206)

## utils · `::to`

<a id="gate-1ac92b57b52f263c"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __nv_bfloat16>)，前项的 else 分支，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __half2>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat16> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat162> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __half2> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __nv_fp8x4_e4m3>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_fp8x4_e4m3> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_fp8_e4m3> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat162> && std::is_same_v<U, __nv_fp8x4_e4m3>)` 生效时，`N` 可被 `2` 整除。 [hpc-ops@383b07ad 第 147 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L147)

<a id="gate-9072a7aab14f83b6"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __nv_bfloat16>)，前项的 else 分支，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __half2>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat16> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat162> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __half2> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __nv_fp8x4_e4m3>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_fp8x4_e4m3> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_fp8_e4m3> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat162> && std::is_same_v<U, __nv_fp8x4_e4m3>)，前项的 else 分支，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __nv_bfloat162>)` 生效时，`N` 可被 `2` 整除。 [hpc-ops@383b07ad 第 157 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L157)

<a id="gate-6b9bef253862c3b4"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __nv_bfloat16>)，前项的 else 分支，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __half2>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat16> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __nv_bfloat162> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, __half2> && std::is_same_v<U, float>)，前项的 else 分支，条件分支 (std::is_same_v<T, float> && std::is_same_v<U, __nv_fp8x4_e4m3>)` 生效时，`N` 可被 `4` 整除。 [hpc-ops@383b07ad 第 118 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L118)

## utils · `Array2D::at`

<a id="gate-07526c8fa36cf760"></a> 当 `编译分支 1，条件分支 (swizzle)` 生效时，以下任选一项：（`rowBytes` 可被 `cacheLineSize` 整除）；（`cacheLineSize` 可被 `rowBytes` 整除）。 [flashinfer@0cb2bc9b 第 349 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L349)

## utils · `CircIdx`

<a id="gate-9492ba5eda9f9d78"></a> `nbBuffers` 最小为 `1`。 [flashinfer@0cb2bc9b 第 143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.h#L143)

## utils · `PermuteOrder`

<a id="gate-2478c62fe6a9f290"></a> `PermuteOrder 的字节数` 必须等于 `2`。 [flashinfer@0cb2bc9b 第 893 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L893)

## utils · `alignas`

<a id="gate-72fcbf5a42cf069b"></a> 当 `条件分支 (nbMat == 1)，前项的 else 分支，条件分支 (nbMat == 2)，前项的 else 分支` 生效时，以下任选一项：（`nbMat` 必须等于 `1`）；（`nbMat` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 551 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L551)

<a id="gate-003011f146aba0f9"></a> 当 `编译分支 __CUDA_ARCH__ >= 1000，条件分支 (nbMat == 1)，前项的 else 分支，条件分支 (nbMat == 2)，前项的 else 分支` 生效时，以下任选一项：（`nbMat` 必须等于 `1`）；（`nbMat` 必须等于 `2`）。 [flashinfer@0cb2bc9b 第 573 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L573)

<a id="gate-3922b30747302a90"></a> 当 `条件分支 (nbMat == 4)，前项的 else 分支，条件分支 (nbMat == 2)，前项的 else 分支，条件分支 (nbMat == 1)，前项的 else 分支` 生效时，以下任选一项：（`nbMat` 必须等于 `1`）；（`nbMat` 必须等于 `2`）；（`nbMat` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L526)

<a id="gate-cfbebd4acc947318"></a> 当 `编译分支 __CUDA_ARCH__ >= 1000，条件分支 (nbMat == 4)，前项的 else 分支，条件分支 (nbMat == 2)，前项的 else 分支，条件分支 (nbMat == 1)，前项的 else 分支` 生效时，以下任选一项：（`nbMat` 必须等于 `1`）；（`nbMat` 必须等于 `2`）；（`nbMat` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 603 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L603)

<a id="gate-cccc25fc5346da10"></a> 当 `编译分支 __CUDA_ARCH__ >= 900，条件分支 (nbMat == 4)，前项的 else 分支，条件分支 (nbMat == 2)，前项的 else 分支，条件分支 (nbMat == 1)，前项的 else 分支` 生效时，以下任选一项：（`nbMat` 必须等于 `1`）；（`nbMat` 必须等于 `2`）；（`nbMat` 必须等于 `4`）。 [flashinfer@0cb2bc9b 第 660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/utils.cuh#L660)

## utils · `traits_vec_t<T, N, Dim>`

<a id="gate-5682b8aafaf8c383"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，`N` 必须等于 `Dim`。 [hpc-ops@383b07ad 第 47 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L47)

## utils · `traits_vec_t<T, N, First, Rest...>`

<a id="gate-25fe2166cb887bc5"></a> 当 `编译分支 SRC_UTILS_UTILS_CUH_` 生效时，`N` 可被 `First` 整除。 [hpc-ops@383b07ad 第 53 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/utils/utils.cuh#L53)

## variant · `__variant::__emplace`

<a id="gate-c2ec503172954001"></a> 当 `编译分支 __CUDAX_EXECUTION_VARIANT` 生效时，`__new_index` 必须不同于 `__npos`。 [cccl@87686768 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/variant.cuh#L183)

## variant · `__variant::__emplace_at`

<a id="gate-4dc64eb882dadb12"></a> 当 `编译分支 __CUDAX_EXECUTION_VARIANT` 生效时，`_Ny` 必须小于 `sizeof...(_Ts)`。 [cccl@87686768 第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/variant.cuh#L195)

## variant · `__variant::__emplace_from`

<a id="gate-c32e907edb44d69e"></a> 当 `编译分支 __CUDAX_EXECUTION_VARIANT` 生效时，`__new_index` 必须不同于 `__npos`。 [cccl@87686768 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/variant.cuh#L210)

## vec_dtypes · `::vec2_dtype_t<T> get_vec2_element`

<a id="gate-e1083ae3b55b04b9"></a> 当 `编译分支 VEC_DTYPES_CUH_` 生效时，`VEC_SIZE` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 2188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L2188)

## vec_dtypes · `vec_cast<half, __nv_fp4x2_e2m1>::cast`

<a id="gate-10efff2a15f9dc8c"></a> 当 `编译分支 VEC_DTYPES_CUH_，编译分支 defined(FLASHINFER_ENABLE_FP4_E2M1) && CUDA_VERSION >= 12080` 生效时，`vec_size` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L427)

## vec_dtypes · `vec_cast<half, __nv_fp8_e4m3>::cast`

<a id="gate-76adb8fe91e105d8"></a> 当 `编译分支 VEC_DTYPES_CUH_，编译分支 FLASHINFER_HARDWARE_FP8_CONVERSION_ENABLED，前项的 else 分支，条件分支 (vec_size == 1)，前项的 else 分支，条件分支 (vec_size == 2)，前项的 else 分支` 生效时，`vec_size` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 374 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L374)

## vec_dtypes · `vec_cast<half, __nv_fp8_e5m2>::cast`

<a id="gate-0214a972836d93c4"></a> 当 `编译分支 VEC_DTYPES_CUH_，编译分支 FLASHINFER_HARDWARE_FP8_CONVERSION_ENABLED，前项的 else 分支，条件分支 (vec_size == 1)，前项的 else 分支，条件分支 (vec_size == 2)，前项的 else 分支` 生效时，`vec_size` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L407)

## vec_dtypes · `vec_cast<nv_bfloat16, __nv_fp4x2_e2m1>::cast`

<a id="gate-52ae8fcaf35af243"></a> 当 `编译分支 VEC_DTYPES_CUH_，编译分支 defined(FLASHINFER_ENABLE_FP4_E2M1) && CUDA_VERSION >= 12080` 生效时，`vec_size` 可被 `2` 整除。 [flashinfer@0cb2bc9b 第 479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L479)

## vec_dtypes · `vec_cast<nv_bfloat16, __nv_fp8_e4m3>::cast`

<a id="gate-f7dd70f41e1d42f1"></a> 当 `编译分支 VEC_DTYPES_CUH_，条件分支 (vec_size == 1)，前项的 else 分支，条件分支 (vec_size == 2)，前项的 else 分支` 生效时，`vec_size` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 271 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L271)

## vec_dtypes · `vec_cast<nv_bfloat16, __nv_fp8_e5m2>::cast`

<a id="gate-4791e44cbafba235"></a> 当 `编译分支 VEC_DTYPES_CUH_，条件分支 (vec_size == 1)，前项的 else 分支，条件分支 (vec_size == 2)，前项的 else 分支` 生效时，`vec_size` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L291)

## vec_dtypes · `vec_t<__nv_fp4_e2m1, vec_size>`

<a id="gate-2a4252d56351d743"></a> 当 `编译分支 VEC_DTYPES_CUH_，编译分支 defined(FLASHINFER_ENABLE_FP4_E2M1) && CUDA_VERSION >= 12080` 生效时，`vec_size` 可被 `32` 整除。 [flashinfer@0cb2bc9b 第 1300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L1300)

## vec_dtypes · `vec_t<__nv_fp8_e4m3, vec_size>`

<a id="gate-0e7355140bc7e6ae"></a> 当 `编译分支 VEC_DTYPES_CUH_` 生效时，`vec_size` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 820 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L820)

## vec_dtypes · `vec_t<__nv_fp8_e5m2, vec_size>`

<a id="gate-437f45374fa71fe2"></a> 当 `编译分支 VEC_DTYPES_CUH_` 生效时，`vec_size` 可被 `16` 整除。 [flashinfer@0cb2bc9b 第 1093 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L1093)

## vec_dtypes · `vec_t<float, vec_size>`

<a id="gate-a8461e9696c8b9f2"></a> 当 `编译分支 VEC_DTYPES_CUH_` 生效时，`vec_size` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 2090 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L2090)

## vec_dtypes · `vec_t<half, vec_size>`

<a id="gate-4c4eb42c56de869e"></a> 当 `编译分支 VEC_DTYPES_CUH_` 生效时，`vec_size` 可被 `8` 整除。 [flashinfer@0cb2bc9b 第 1493 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L1493)

## vec_dtypes · `vec_t<nv_bfloat16, vec_size>`

<a id="gate-7317f393a6a0f95c"></a> 当 `编译分支 VEC_DTYPES_CUH_` 生效时，`vec_size` 可被 `8` 整除。 [flashinfer@0cb2bc9b 第 1697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/vec_dtypes.cuh#L1697)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
