# PORTABLE primitives · 编译时的形状与类型条件（5）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## ctor.dh_array.pass · `::test`


<a id="gate-57f80e60ad33d308"></a> `const IntType&`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L227)

<a id="gate-75650a8548b2e000"></a> `const IntType&`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L210)

<a id="gate-068471e9336ce74d"></a> `const IntType&`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L234)


<a id="gate-e132f260efc8d6a4"></a> `const IntType&`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L234)

<a id="gate-361a548481114b28"></a> `const IntType&`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L217)

<a id="gate-70f97fff573b3357"></a> `IntType`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L223)

<a id="gate-a4a7e9fe7a9ba402"></a> `IntTypeNC`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L230)

<a id="gate-2404cb220a477f9a"></a> `const IntType&`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L217)

<a id="gate-ff773b232c25c9a5"></a> `const IntType&`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L224)

## ctor.dh_array.pass · `::test_mdspan_ctor`

<a id="gate-036c7616a0c34139"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L119)

<a id="gate-2b25e1426c24fc24"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L133)



<a id="gate-5314ce3d6a769f6b"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L119)

<a id="gate-8ea733be0701c6a7"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L133)

<a id="gate-3ac2356f9308864a"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L118)

<a id="gate-12576068ebfdd797"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L132)

<a id="gate-c4e8b7541171093c"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L129)

<a id="gate-e66b1b69bc7cecbc"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L144)

<a id="gate-a2c6210ad5960082"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L118)

<a id="gate-ed35cbd7192b4892"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L132)



<a id="gate-d6bbb5a1394affd7"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L118)

<a id="gate-49ee6928f5f9cb26"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L132)

<a id="gate-9a5ca3455de0fd95"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L117)

<a id="gate-beeb165c1b5b50c1"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L131)

<a id="gate-d57cd15e4e252008"></a> `mec` 必须等于 `cuda::std::is_constructible_v<M, typename M::extents_type>`。 [cccl@87686768 第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L128)

<a id="gate-1af4de0431871e96"></a> `mec` 必须等于 `cuda::std::is_constructible_v<M, typename M::extents_type>`。 [cccl@87686768 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L143)

## ctor.dh_array.pass · `::test_mdspan_ctor_array`

<a id="gate-78b7ee288aa54cab"></a> `check_mdspan_ctor_implicit<MDS, decltype(exts)>` 必须等于 `(N == MDS::rank_dynamic())`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_array.pass.cpp#L84)


<a id="gate-8c9f635fc4502f46"></a> `check_mdspan_ctor_implicit<MDS, decltype(exts)>` 必须等于 `(N == MDS::rank_dynamic())`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_array.pass.cpp#L84)

<a id="gate-8fb4d6b019519086"></a> `check_mdspan_ctor_implicit<MDS, decltype(exts)>` 必须等于 `(N == MDS::rank_dynamic())`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_array.pass.cpp#L83)

<a id="gate-884dfef958971bf7"></a> `check_mdspan_ctor_implicit<MDS, decltype(exts)>` 必须等于 `(N == MDS::rank_dynamic())`。 [cccl@87686768 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_array.pass.cpp#L93)

## ctor.dh_extents.pass · `::mixin_accessor`

<a id="gate-4894a76dd085f6d4"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_extents.pass.cpp#L119)

<a id="gate-a26c759b596fe751"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_extents.pass.cpp#L134)



<a id="gate-a7b22951c3b22430"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_extents.pass.cpp#L119)

<a id="gate-a249f6f1020053ae"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_extents.pass.cpp#L134)

## ctor.dh_extents.pass · `::test_mdspan_types`

<a id="gate-2cc082e437c0d9fe"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_extents.pass.cpp#L43)

<a id="gate-04cc3a8bbed14b51"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_extents.pass.cpp#L64)



<a id="gate-5c4a680a42a53fc8"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_extents.pass.cpp#L43)

<a id="gate-642920117d6e4ebe"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_extents.pass.cpp#L64)

<a id="gate-addabd7d62483279"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_extents.pass.cpp#L42)

<a id="gate-3684f198f64e8eb5"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_extents.pass.cpp#L63)

<a id="gate-4d7b8bf58ca04d57"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_extents.pass.cpp#L43)

<a id="gate-e9e456a384942821"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_extents.pass.cpp#L65)

<a id="gate-0c91900af6897fa2"></a> `mec` 必须等于 `cuda::std::is_constructible<M, const typename M::extents_type&>::value`。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_extents.pass.cpp#L42)

<a id="gate-9c90dfe283237fa1"></a> `mec` 必须等于 `cuda::std::is_constructible<M, const typename M::extents_type&>::value`。 [cccl@87686768 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_extents.pass.cpp#L63)



<a id="gate-291d58e3a9d82e15"></a> `mec` 必须等于 `cuda::std::is_constructible<M, const typename M::extents_type&>::value`。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_extents.pass.cpp#L42)

<a id="gate-ca5f4080bfc11b47"></a> `mec` 必须等于 `cuda::std::is_constructible<M, const typename M::extents_type&>::value`。 [cccl@87686768 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_extents.pass.cpp#L63)

<a id="gate-e9a0de9d180ae4a5"></a> `mec` 必须等于 `cuda::std::is_constructible<M, const typename M::extents_type&>::value`。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_extents.pass.cpp#L41)

<a id="gate-27b57965e1cb932f"></a> `mec` 必须等于 `cuda::std::is_constructible<M, const typename M::extents_type&>::value`。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_extents.pass.cpp#L62)

<a id="gate-7a65afddd6c244bc"></a> `mec` 必须等于 `cuda::std::is_constructible_v<M, const typename M::extents_type&>`。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_extents.pass.cpp#L42)

<a id="gate-b6127adf415713fc"></a> `mec` 必须等于 `cuda::std::is_constructible_v<M, const typename M::extents_type&>`。 [cccl@87686768 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_extents.pass.cpp#L64)

## ctor.dh_integers.pass · `::mixin_accessor`

<a id="gate-c0dea66da79ca337"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 160 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_integers.pass.cpp#L160)

<a id="gate-d7028ea4c76d2652"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_integers.pass.cpp#L175)



<a id="gate-37366232b04059d3"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 160 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_integers.pass.cpp#L160)

<a id="gate-eb5173a5aea976e7"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 175 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_integers.pass.cpp#L175)

## ctor.dh_integers.pass · `::test_mdspan_types`

<a id="gate-1a5d4c6d325549ef"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_integers.pass.cpp#L72)

<a id="gate-c106f735d038c21f"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_integers.pass.cpp#L97)



<a id="gate-62817cb012e23fa5"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_integers.pass.cpp#L72)

<a id="gate-56d80b6d88176ffd"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_integers.pass.cpp#L97)

<a id="gate-d1d23ef8324d6238"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_integers.pass.cpp#L71)

<a id="gate-cf2ae5e1c6750648"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_integers.pass.cpp#L96)

<a id="gate-08b1fb3fe70fdebb"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_integers.pass.cpp#L81)

<a id="gate-23d50ee3af32d474"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_integers.pass.cpp#L106)

<a id="gate-4efe22d6ccfe698c"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_integers.pass.cpp#L71)

<a id="gate-c9b14c4d0fbdfdcd"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_integers.pass.cpp#L96)



<a id="gate-d1ed845989e75e29"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_integers.pass.cpp#L71)

<a id="gate-fbed08145dd777ce"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_integers.pass.cpp#L96)

<a id="gate-f4b196c67b579bf1"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_integers.pass.cpp#L70)

<a id="gate-bec457e12c8c1583"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_integers.pass.cpp#L95)

<a id="gate-b24bd0057559779f"></a> `mec` 必须等于 `cuda::std::is_constructible_v<M, typename M::extents_type>`。 [cccl@87686768 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_integers.pass.cpp#L80)

<a id="gate-611939d1f8348c7f"></a> `mec` 必须等于 `cuda::std::is_constructible_v<M, typename M::extents_type>`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_integers.pass.cpp#L105)

## ctor.dh_map.pass · `::mixin_accessor`

<a id="gate-ce4ad58f5d119e56"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_map.pass.cpp#L94)

<a id="gate-2af11c24b1fb4f4d"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_map.pass.cpp#L109)



<a id="gate-a33e3caf454ea175"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_map.pass.cpp#L94)

<a id="gate-fde14ee6f61c47f7"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_map.pass.cpp#L109)

## ctor.dh_map.pass · `::test_mdspan_types`

<a id="gate-29eaabb0673cbd5e"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_map.pass.cpp#L40)

<a id="gate-25418432b03dca8f"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_map.pass.cpp#L60)



<a id="gate-e3fea6b72a2e6055"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_map.pass.cpp#L40)

<a id="gate-58571a1449193c33"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_map.pass.cpp#L60)

<a id="gate-a6c66a8316de269a"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_map.pass.cpp#L39)

<a id="gate-caf08b9a461d43b7"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_map.pass.cpp#L59)

<a id="gate-dc10a33b19bb5a6f"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_map.pass.cpp#L41)

<a id="gate-10bb93acb6cae9c2"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_map.pass.cpp#L62)

## ctor.dh_map_acc.pass · `::mixin_accessor`

<a id="gate-be18a9af983914be"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_map_acc.pass.cpp#L81)

<a id="gate-6676c6430483424e"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_map_acc.pass.cpp#L99)



<a id="gate-4bd1ae76c61c7ba1"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_map_acc.pass.cpp#L81)

<a id="gate-24fdaaafc2a54793"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_map_acc.pass.cpp#L99)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
