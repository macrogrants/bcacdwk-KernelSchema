# PORTABLE primitives · 编译时的形状与类型条件（6）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## ctor.dh_map_acc.pass · `::mixin_accessor`

<a id="gate-3c2b235aa1fbb245"></a> `cuda::std::is_default_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须不同于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_map_acc.pass.cpp#L84)

<a id="gate-dde5e9dbc4030d72"></a> `cuda::std::is_default_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须不同于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_map_acc.pass.cpp#L102)



<a id="gate-15dab441396941fe"></a> `cuda::std::is_default_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须不同于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_map_acc.pass.cpp#L84)

<a id="gate-2874e3e04ad6e5c3"></a> `cuda::std::is_default_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须不同于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_map_acc.pass.cpp#L102)

## ctor.dh_span.pass · `::mixin_accessor`

<a id="gate-2f66410794b662a5"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L189)

<a id="gate-b5b2c9ca1d7b09c0"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L204)



<a id="gate-b51ac6bbbb811c76"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L189)

<a id="gate-682a4872a38efbe4"></a> `cuda::std::is_default_constructible<checked_accessor<T>>::value` 必须等于 `cuda::std::is_same<T, const double>::value`。 [cccl@87686768 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L204)

## ctor.dh_span.pass · `::test`

<a id="gate-445ac3c770458e0f"></a> `const IntType&`、`unsigned` 必须不满足“可转换到后者”。 [cccl@87686768 第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L228)


<a id="gate-a8941221032306af"></a> `const IntType&`、`unsigned` 必须不满足“可转换到后者”。 [cccl@87686768 第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L228)

<a id="gate-8dc05a8907090f08"></a> `const IntType&`、`unsigned` 必须不满足“可转换到后者”。 [cccl@87686768 第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L211)

<a id="gate-6c75a7aa11d6032f"></a> `const IntTypeNC&`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L241)


<a id="gate-9a139e0f8a3eae21"></a> `const IntTypeNC&`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L241)

<a id="gate-cec1a1fffc75c701"></a> `const IntTypeNC&`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L224)

<a id="gate-10ac523ea28818f1"></a> `const IntType&`、`unsigned` 必须不满足“可转换到后者”。 [cccl@87686768 第 218 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L218)

<a id="gate-efe94fe09e4c56f7"></a> `const IntTypeNC&`、`int` 必须不满足“可转换到后者”。 [cccl@87686768 第 231 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L231)

<a id="gate-b2e4166080155baa"></a> `IntType`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L233)


<a id="gate-ef968b4b34c94e1d"></a> `IntType`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L233)

<a id="gate-fcf3f3453449ca77"></a> `IntType`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 216 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L216)

<a id="gate-93b1f20e7e616778"></a> `IntTypeNC`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L240)


<a id="gate-6dbdc4004a18992c"></a> `IntTypeNC`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L240)

<a id="gate-184d26f5b690d03b"></a> `IntTypeNC`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L223)

<a id="gate-2efcedb4a11d2952"></a> `const IntType&`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L227)


<a id="gate-7fa825630d8ef40c"></a> `const IntType&`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L227)

<a id="gate-032263dca2f921df"></a> `const IntType&`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L210)

<a id="gate-648926336191b7dc"></a> `const IntType&`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L234)


<a id="gate-6eec9acc78d79a68"></a> `const IntType&`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L234)

<a id="gate-8ad9f0854ffb6a00"></a> `const IntType&`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L217)

<a id="gate-65218f0c96d1a84f"></a> `IntType`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L223)

<a id="gate-6b1250b02c6d719e"></a> `IntTypeNC`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L230)

<a id="gate-ac1bbb661c4239c1"></a> `const IntType&`、`int` 必须满足“可转换到后者”。 [cccl@87686768 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L217)

<a id="gate-c37b45b9516a0f94"></a> `const IntType&`、`unsigned char` 必须满足“可转换到后者”。 [cccl@87686768 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L224)

## ctor.dh_span.pass · `::test_mdspan_ctor`

<a id="gate-1441df246758b0a3"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L118)

<a id="gate-979d0daa7cf829c1"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L134)



<a id="gate-4c7c88ef8c0741ad"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L118)

<a id="gate-bd2020cb468c7e02"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L134)

<a id="gate-43049486429e76b8"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L117)

<a id="gate-e35ffc869c79e05b"></a> `ac` 必须等于 `cuda::std::is_default_constructible<A>::value`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L133)

<a id="gate-908d07a0965f075b"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L128)

<a id="gate-d6ed0253e6b79d7b"></a> `ac` 必须等于 `cuda::std::is_default_constructible_v<A>`。 [cccl@87686768 第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L145)

<a id="gate-58cd8a50abea8126"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L117)

<a id="gate-48936972dce8975a"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L133)



<a id="gate-5d16caa3efb1ff26"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L117)

<a id="gate-12eef0dfe9ee3367"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L133)

<a id="gate-8b942025fe9bff12"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L116)

<a id="gate-1bde0c702be9f084"></a> `mec` 必须等于 `cuda::std::is_constructible<M, typename M::extents_type>::value`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L132)

<a id="gate-55a6c4e62c6eeb40"></a> `mec` 必须等于 `cuda::std::is_constructible_v<M, typename M::extents_type>`。 [cccl@87686768 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L127)

<a id="gate-8317fced349f7377"></a> `mec` 必须等于 `cuda::std::is_constructible_v<M, typename M::extents_type>`。 [cccl@87686768 第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L144)

## ctor.dh_span.pass · `::test_mdspan_ctor_span`

<a id="gate-c9126fc2bac5453f"></a> `check_mdspan_ctor_implicit<MDS, decltype(exts)>` 必须等于 `(N == MDS::rank_dynamic())`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.dh_span.pass.cpp#L83)


<a id="gate-4e3485189aeb9aac"></a> `check_mdspan_ctor_implicit<MDS, decltype(exts)>` 必须等于 `(N == MDS::rank_dynamic())`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.dh_span.pass.cpp#L83)

<a id="gate-c1ea320dc1cdeb54"></a> `check_mdspan_ctor_implicit<MDS, decltype(exts)>` 必须等于 `(N == MDS::rank_dynamic())`。 [cccl@87686768 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.dh_span.pass.cpp#L82)

<a id="gate-90e5336a07d2f6a8"></a> `check_mdspan_ctor_implicit<MDS, decltype(exts)>` 必须等于 `(N == MDS::rank_dynamic())`。 [cccl@87686768 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.dh_span.pass.cpp#L92)

## ctor.move.pass · `::mixin_accessor`

<a id="gate-9212b193b0cf13f7"></a> `cuda::std::is_trivially_move_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须等于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.move.pass.cpp#L88)

<a id="gate-9e8d66ed44897baf"></a> `cuda::std::is_trivially_move_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须等于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.move.pass.cpp#L108)



<a id="gate-fa268b5585e2b89d"></a> `cuda::std::is_trivially_move_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须等于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.move.pass.cpp#L88)

<a id="gate-43c3e1749c1bc158"></a> `cuda::std::is_trivially_move_constructible<typename checked_accessor<T>::data_handle_type>::value` 必须等于 `cuda::std::is_same<T, double>::value`。 [cccl@87686768 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.move.pass.cpp#L108)

## ctor.move.pass · `::test`

<a id="gate-3d3986c9f03809e1"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L58)

<a id="gate-95db1769ebafb800"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L76)

<a id="gate-4aab29434c377242"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L90)

<a id="gate-e0dd83e8417d23ef"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__empty_non_final`。 [cccl@87686768 第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L139)

<a id="gate-31afcf83e370020c"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L69)

<a id="gate-a6f25415a32e2098"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L83)

<a id="gate-620c458d37f19ff5"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L97)

<a id="gate-895e151fcdf1bf1b"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L104)

<a id="gate-a0f1e1163dfb6889"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L111)

<a id="gate-0d08013b0bc0f5a3"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__store_inline`。 [cccl@87686768 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L132)

<a id="gate-47515256aabf59bc"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L118)

<a id="gate-1c49373ca682eae4"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L125)

<a id="gate-f76a3bd20f8975af"></a> `__compressed_box_choose<T>()` 必须等于 `__compressed_box_specialization::__with_engaged`。 [cccl@87686768 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L146)

<a id="gate-7d4ba748080fe320"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L119)

<a id="gate-f484314511a4a1ea"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L126)

<a id="gate-c2d29ebf6e1e0a8b"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__available`。 [cccl@87686768 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L147)

<a id="gate-2cf086cf240064fb"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L59)

<a id="gate-a59f3fdac2484762"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L70)

<a id="gate-3424ef9ef73dddc4"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L77)

<a id="gate-c93a207ced15a8a0"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L84)

<a id="gate-00fc65dc94d5d208"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L91)

<a id="gate-2f04adbf1c7b0004"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L98)

<a id="gate-daa44d88ab5a5db5"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L105)

<a id="gate-c56a5320a1d4aa5f"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L112)

<a id="gate-dc111690c99ebfa8"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L133)

<a id="gate-0cd17c1990a7427c"></a> `__compressed_box_move_construct_available<T>` 必须等于 `__smf_availability::__trivial`。 [cccl@87686768 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L140)

<a id="gate-41616149810a4666"></a> `cuda::std::is_nothrow_move_constructible_v<box<T, int, int>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L45)

<a id="gate-bbf67ed9ac1491f8"></a> `cuda::std::is_nothrow_move_constructible_v<box<T, int>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L39)

<a id="gate-d58d4aa2fab4b9d2"></a> `cuda::std::is_nothrow_move_constructible_v<box<T>>` 必须等于 `is_nothrow`。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/compressed_movable_box/ctor.move.pass.cpp#L33)

## ctor.move.pass · `::test_mdspan_types`

<a id="gate-de831d299e9ffc9f"></a> `cuda::std::is_trivially_move_constructible<MDS>::value` 必须等于 `(cuda::std::is_trivially_move_constructible<H>::value && cuda::std::is_trivially_move_constructible<M>::value && cuda::std::is_trivially_move_constructible<A>::value)`。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/ctor.move.pass.cpp#L35)


<a id="gate-66966bce0c13196f"></a> `cuda::std::is_trivially_move_constructible<MDS>::value` 必须等于 `(cuda::std::is_trivially_move_constructible<H>::value && cuda::std::is_trivially_move_constructible<M>::value && cuda::std::is_trivially_move_constructible<A>::value)`。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/ctor.move.pass.cpp#L35)

<a id="gate-11d0710dee9d1d1f"></a> `cuda::std::is_trivially_move_constructible<MDS>::value` 必须等于 `(cuda::std::is_trivially_move_constructible<H>::value && cuda::std::is_trivially_move_constructible<M>::value && cuda::std::is_trivially_move_constructible<A>::value)`。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/ctor.move.pass.cpp#L34)

<a id="gate-99b388f192433a5f"></a> `cuda::std::is_trivially_move_constructible_v<MDS>` 必须等于 `(cuda::std::is_trivially_move_constructible_v<H> && cuda::std::is_trivially_move_constructible_v<M> && cuda::std::is_trivially_move_constructible_v<A>)`。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/shared_mem_mdspan/ctor.move.pass.cpp#L36)

## cudaUtils · `::stas`

<a id="gate-3f530ca45b20b5ec"></a> 当 `编译分支 (defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800))` 生效时，`T 的字节数` 可被 `4` 整除。 [flashinfer@0cb2bc9b 第 1092 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L1092)

## cuda_kernel_scope · `cuda_kernel_scope::operator->*`

<a id="gate-36a02be8f1dd4afa"></a> 当 `条件分支 (chained)，前项的 else 分支` 生效时，`chained` 必须为假。 [cccl@87686768 第 453 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L453)

## cuda_safe_call · `cuda_exception::cuda_exception`

<a id="gate-a8dacd267bc6d36f"></a> 当 `条件分支 (::std::is_same_v<T, cublasStatus_t>)，前项的 else 分支，条件分支 (::std::is_same_v<T, cudaOccError>)，前项的 else 分支，条件分支 (::std::is_same_v<T, CUresult>)，前项的 else 分支` 生效时，`T`、`cudaError_t` 必须满足“类型相同”。 [cccl@87686768 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/cuda_safe_call.cuh#L183)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
