# PORTABLE primitives · 复合类型与条件选择（10）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-3c707d8de5e9400"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `long4_16a` 成立。 [原特化第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L104)

<a id="pred-80ba9e6dc921381"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `long4_32a` 成立。 [原特化第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L105)

<a id="pred-6e0a7deccd9e404"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `longlong4_16a` 成立。 [原特化第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L142)

<a id="pred-f318d64adb8d467"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `longlong4_32a` 成立。 [原特化第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L143)

<a id="pred-fb7250f4884729a"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `ulong4_16a` 成立。 [原特化第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L123)

<a id="pred-6422b6e897d6efc"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `ulong4_32a` 成立。 [原特化第 124 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L124)

<a id="pred-a7b98c26b1ba1df"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `ulonglong4_16a` 成立。 [原特化第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L161)

<a id="pred-ad068ae0fe1322c"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0) 生效时，编译期类型判定 `is_vector_type` 必须对 `ulonglong4_32a` 成立。 [原特化第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L162)

<a id="pred-a04ad90b4693ab9"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0)，前项的 else 分支 生效时，编译期类型判定 `is_vector_type` 必须对 `double4` 成立。 [原特化第 193 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L193)

<a id="pred-c360a332e04f5cb"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0)，前项的 else 分支 生效时，编译期类型判定 `is_vector_type` 必须对 `long4` 成立。 [原特化第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L107)

<a id="pred-f75cfa079de3360"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0)，前项的 else 分支 生效时，编译期类型判定 `is_vector_type` 必须对 `longlong4` 成立。 [原特化第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L145)

<a id="pred-630d50e8aa9bba7"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0)，前项的 else 分支 生效时，编译期类型判定 `is_vector_type` 必须对 `ulong4` 成立。 [原特化第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L126)

<a id="pred-e0cfa863880acd4"></a> `::test`。编译分支 _CCCL_CTK_AT_LEAST(13, 0)，前项的 else 分支 生效时，编译期类型判定 `is_vector_type` 必须对 `ulonglong4` 成立。 [原特化第 164 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L164)

<a id="pred-5ea82bba7da2850"></a> `::test`。编译分支 _CCCL_HAS_NVBF16() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_bfloat162` 成立。 [原特化第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L210)

<a id="pred-b0a2727c9c11405"></a> `::test`。编译分支 _CCCL_HAS_NVFP16() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__half2` 成立。 [原特化第 201 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L201)

<a id="pred-35a8127f4997049"></a> `::test`。编译分支 _CCCL_HAS_NVFP4() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp4x2_e2m1` 成立。 [原特化第 249 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L249)

<a id="pred-68e4be64b1e456a"></a> `::test`。编译分支 _CCCL_HAS_NVFP4() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp4x4_e2m1` 成立。 [原特化第 250 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L250)

<a id="pred-be22e3786504f9a"></a> `::test`。编译分支 _CCCL_HAS_NVFP6() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp6x2_e2m3` 成立。 [原特化第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L240)

<a id="pred-7f6537217987f3f"></a> `::test`。编译分支 _CCCL_HAS_NVFP6() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp6x2_e3m2` 成立。 [原特化第 242 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L242)

<a id="pred-036bf890c963441"></a> `::test`。编译分支 _CCCL_HAS_NVFP6() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp6x4_e2m3` 成立。 [原特化第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L241)

<a id="pred-4d3fd5a5a0e1426"></a> `::test`。编译分支 _CCCL_HAS_NVFP6() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp6x4_e3m2` 成立。 [原特化第 243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L243)

<a id="pred-2d4c423ad0cb151"></a> `::test`。编译分支 _CCCL_HAS_NVFP8() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp8x2_e4m3` 成立。 [原特化第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L222)

<a id="pred-b522eec80b71c0c"></a> `::test`。编译分支 _CCCL_HAS_NVFP8() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp8x2_e5m2` 成立。 [原特化第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L224)

<a id="pred-ee25943207f0823"></a> `::test`。编译分支 _CCCL_HAS_NVFP8() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp8x4_e4m3` 成立。 [原特化第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L223)

<a id="pred-3de56a32f797f76"></a> `::test`。编译分支 _CCCL_HAS_NVFP8() 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp8x4_e5m2` 成立。 [原特化第 225 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L225)

<a id="pred-4d5468292c9ccbf"></a> `::test`。编译分支 _CCCL_HAS_NVFP8()，编译分支 _CCCL_CTK_AT_LEAST(12, 8) 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp8x2_e8m0` 成立。 [原特化第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L230)

<a id="pred-4793b6db0aacbfd"></a> `::test`。编译分支 _CCCL_HAS_NVFP8()，编译分支 _CCCL_CTK_AT_LEAST(12, 8) 生效时，编译期类型判定 `is_extended_fp_vector_type` 必须对 `__nv_fp8x4_e8m0` 成立。 [原特化第 231 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/type_traits/vector_type.compile.pass.cpp#L231)

<a id="pred-fa20035a07a0128"></a> `::test_arg_of_v`。`__fmt_determine_arg_t<Context, signed long>()` 取值等于 `((sizeof(signed long) == sizeof(signed int)) ? __fmt_arg_t::__int : __fmt_arg_t::__long_long)`。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L58)

<a id="pred-414e28272f244b6"></a> `::test_arg_of_v`。`__fmt_determine_arg_t<Context, unsigned long>()` 取值等于 `((sizeof(unsigned long) == sizeof(unsigned int)) ? __fmt_arg_t::__unsigned : __fmt_arg_t::__unsigned_long_long)`。 [原特化第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/text/format/format.arguments/format.arg/determine_arg_t.compile.pass.cpp#L66)

<a id="pred-f4d7e9f8edad354"></a> `::test_assignment_from_complex`。编译期类型判定 `is_assignable` 必须对 `cuda::complex<T>&, const cuda::complex<U>&` 成立。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/assignment_operators/from_complex.pass.cpp#L25)

<a id="pred-818a804f49b3c7f"></a> `::test_assignment_from_complex`。该表达式须保证不抛出异常；判定实参 `declval<cuda::complex<T>&>() = declval<const cuda::complex<U>&>()`。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/assignment_operators/from_complex.pass.cpp#L28)

<a id="pred-f4f2384cdb2cbb7"></a> `::test_assignment_from_value`。编译期类型判定 `is_assignable` 必须对 `cuda::complex<T>&, const T&` 成立。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/assignment_operators/from_value.pass.cpp#L25)

<a id="pred-146a37c1c05de77"></a> `::test_assignment_from_value`。该表达式须保证不抛出异常；判定实参 `declval<cuda::complex<T>&>() = declval<const T&>()`。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/assignment_operators/from_value.pass.cpp#L28)

<a id="pred-5cf0ca1343aba89"></a> `::test_associative_commutative_floating_point`。编译期类型判定 `is_commutative_and_associative` 必须对 `cuda::maximum, T` 成立。 [原特化第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/operator_properties.pass.cpp#L90)

<a id="pred-b7ebd0e7f5a7729"></a> `::test_associative_commutative_floating_point`。编译期类型判定 `is_commutative_and_associative` 必须对 `cuda::minimum, T` 成立。 [原特化第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/operator_properties.pass.cpp#L89)

<a id="pred-f8ea757ac09fd69"></a> `::test_associative_commutative_integral`。编译期类型判定 `is_commutative_and_associative` 必须对 `cuda::maximum, T` 成立。 [原特化第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/operator_properties.pass.cpp#L56)

<a id="pred-1ee26b70e920e0e"></a> `::test_associative_commutative_integral`。编译期类型判定 `is_commutative_and_associative` 必须对 `cuda::minimum, T` 成立。 [原特化第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/functional/operator_properties.pass.cpp#L55)

<a id="pred-2fbe52c53ffab4b"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `declval<lane_mask&>() &#124;= lane_mask{}`。 [原特化第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L99)

<a id="pred-0d2ab9abdf86c7f"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `declval<lane_mask&>() &= lane_mask{}`。 [原特化第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L82)

<a id="pred-fdecb066ff4de42"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `declval<lane_mask&>() ^= lane_mask{}`。 [原特化第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L116)

<a id="pred-30b7d78d9dfbc73"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `lane_mask{} & lane_mask{}`。 [原特化第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L74)

<a id="pred-ca129170d3a5684"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `lane_mask{} &#124; lane_mask{}`。 [原特化第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L91)

<a id="pred-45db4e52885b057"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `lane_mask{} << 1`。 [原特化第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L125)

<a id="pred-f6d3d937a0aa48b"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `lane_mask{} >> 1`。 [原特化第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L142)

<a id="pred-2aec05b8da4b607"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `lane_mask{} ^ lane_mask{}`。 [原特化第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L108)

<a id="pred-53b0a6e82442b42"></a> `::test_bitwise_operators`。该表达式须保证不抛出异常；判定实参 `~lane_mask{}`。 [原特化第 159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L159)

<a id="pred-1707a6fbb21536f"></a> `::test_constructor_from_complex`。编译期类型判定 `is_constructible` 必须对 `cuda::complex<T>, const C&` 成立。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_complex.pass.cpp#L45)

<a id="pred-a9083d0989cfc8e"></a> `::test_constructor_from_complex`。该表达式须保证不抛出异常；判定实参 `cuda::complex<T>{declval<const C&>()}`。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_complex.pass.cpp#L48)

<a id="pred-6b41c57fc6d4508"></a> `::test_constructor_from_values`。编译期类型判定 `is_constructible` 必须对 `cuda::complex<T>, const T&, const T&` 成立。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_values.pass.cpp#L26)

<a id="pred-34288e83962ecd7"></a> `::test_constructor_from_values`。编译期类型判定 `is_constructible` 必须对 `cuda::complex<T>, const T&` 成立。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_values.pass.cpp#L25)

<a id="pred-990fc854a46a3d5"></a> `::test_constructor_from_values`。该表达式须保证不抛出异常；判定实参 `cuda::complex<T>{declval<const T&>(), declval<const T&>()}`。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_values.pass.cpp#L30)

<a id="pred-3b07c5ca9770eb0"></a> `::test_constructor_from_values`。该表达式须保证不抛出异常；判定实参 `cuda::complex<T>{declval<const T&>()}`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_values.pass.cpp#L29)

<a id="pred-215f79961cd224b"></a> `::test_constructors`。编译期类型判定 `is_nothrow_constructible` 必须对 `uint32_t` 成立。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L33)

<a id="pred-6cd66bed36f7a29"></a> `::test_constructors`。编译期类型判定 `is_nothrow_default_constructible` 必须对 `lane_mask` 成立。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L24)

<a id="pred-29403226adfe8bf"></a> `::test_constructors`。编译期类型判定 `is_trivially_copy_assignable` 必须对 `lane_mask` 成立。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L30)

<a id="pred-9934f57cb53d79d"></a> `::test_constructors`。须可平凡复制构造；实际模板参数 `lane_mask`。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L27)

<a id="pred-e2c2e0ffcc4adc1"></a> `::test_conversion_operators`。编译期类型判定 `is_constructible` 必须对 `uint32_t, lane_mask` 成立。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L57)

<a id="pred-3ff1dba796b0c39"></a> `::test_conversion_operators`。该表达式须保证不抛出异常；判定实参 `lane_mask{}.operator uint32_t()`。 [原特化第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/warp/lane_mask.pass.cpp#L59)

<a id="pred-796bc49dcf67758"></a> `::test_copy`。该表达式须保证不抛出异常；判定实参 `Engine(e1)`。 [原特化第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L49)

<a id="pred-a2b66540d581960"></a> `::test_copy`。该表达式须保证不抛出异常；判定实参 `e2 = e1`。 [原特化第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L50)

<a id="pred-edc1fe2ceab30cf"></a> `::test_copy`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H 生效时，该表达式须保证不抛出异常；判定实参 `D(d1)`。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L43)

<a id="pred-0ba9a2e0093983d"></a> `::test_ctor`。该表达式须保证不抛出异常；判定实参 `Engine()`。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L33)

<a id="pred-2ce9329b0770db2"></a> `::test_ctor`。该表达式须保证不抛出异常；判定实参 `Engine(42)`。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L34)

<a id="pred-188e3d3208f9f94"></a> `::test_current`。该表达式须保证不抛出异常；判定实参 `cuda::device::current_arch_id()`。 [原特化第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id.pass.cpp#L20)

<a id="pred-264dc1b08816ff7"></a> `::test_current`。该表达式须保证不抛出异常；判定实参 `cuda::device::current_compute_capability()`。 [原特化第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/compute_capability.pass.cpp#L21)

<a id="pred-57f739382b2b6ae"></a> `::test_default_constructor`。编译期类型判定 `is_trivially_default_constructible` 必须对 `T` 成立。 [原特化第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/constructors/default.pass.cpp#L21)

<a id="pred-de8aa613b434ac3"></a> `::test_default_constructor`。该表达式须保证不抛出异常；判定实参 `C{}`。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/default.pass.cpp#L33)

<a id="pred-82d943416cc4959"></a> `::test_default_constructor`。该表达式须保证不抛出异常；判定实参 `T{}`。 [原特化第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/constructors/default.pass.cpp#L22)

<a id="pred-c0690add7f6e88c"></a> `::test_default_constructor`。须有可用的默认构造；实际模板参数 `C`。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/default.pass.cpp#L26)

<a id="pred-6ef39b7b3444277"></a> `::test_discard`。该表达式须保证不抛出异常；判定实参 `e.discard(10)`。 [原特化第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L104)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
