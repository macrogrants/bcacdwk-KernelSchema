# PORTABLE primitives · 复合类型与条件选择（12）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-0f47e5ed4057e9b"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `volatile T` 成立）。 [原特化第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L71)

<a id="pred-4fca64d50deca70"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `T` 成立）。 [原特化第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L55)

<a id="pred-ac44a40d38284d0"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `const T` 成立）。 [原特化第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L62)

<a id="pred-a91ce4322b12d85"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `const volatile T` 成立）。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L76)

<a id="pred-feaae343d2fd79a"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `volatile T` 成立）。 [原特化第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L69)

<a id="pred-ae0b3b35a3e5062"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_ext_fp` 必须对 `T` 成立。 [原特化第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L59)

<a id="pred-1cdf16f77537016"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_ext_fp` 必须对 `const T` 成立。 [原特化第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L66)

<a id="pred-74d24817c93e288"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_ext_fp` 必须对 `const volatile T` 成立。 [原特化第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L80)

<a id="pred-cce9bef775a23dc"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_ext_fp` 必须对 `volatile T` 成立。 [原特化第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L73)

<a id="pred-524098aabc73698"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_ext_nv_fp` 必须对 `T` 成立。 [原特化第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L56)

<a id="pred-478c9fa9072be2f"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_ext_nv_fp` 必须对 `const T` 成立。 [原特化第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L63)

<a id="pred-12d361bfc25d8d9"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_ext_nv_fp` 必须对 `const volatile T` 成立。 [原特化第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L77)

<a id="pred-4271d56d4150d2d"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_ext_nv_fp` 必须对 `volatile T` 成立。 [原特化第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L70)

<a id="pred-582cac1a7febdc2"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_fp` 必须对 `T` 成立。 [原特化第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L60)

<a id="pred-48eb346e26c1795"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_fp` 必须对 `const T` 成立。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L67)

<a id="pred-6802e40476bc1c7"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_fp` 必须对 `const volatile T` 成立。 [原特化第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L81)

<a id="pred-5a9c46d6f079213"></a> `::test_ext_nv_fp`。编译期类型判定 `__is_fp` 必须对 `volatile T` 成立。 [原特化第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L74)

<a id="pred-bf1e2909adcb674"></a> `::test_fp_constructor`。编译期类型判定 `is_nothrow_constructible` 必须对 `T, Fp` 成立。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/constructors/floating_point.pass.cpp#L25)

<a id="pred-742dbecc3819cb2"></a> `::test_fp_denorm_min`。排除以下情形（编译期类型判定 `__fp_has_denorm` 必须对 `Fmt` 成立）。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/denorm_min.pass.cpp#L33)

<a id="pred-2a9d900bf554abc"></a> `::test_fp_denorm_min`。此特化执行编译期谓词 `((void) cuda::std::__fp_denorm_min<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/denorm_min.pass.cpp#L27)

<a id="pred-38c9c2ae662ba93"></a> `::test_fp_denorm_min`。此特化执行编译期谓词 `((void) cuda::std::__fp_denorm_min<T>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/denorm_min.pass.cpp#L41)

<a id="pred-8c3b5c0fe482b97"></a> `::test_fp_exlicit_bit_mask`。编译期类型判定 `__fp_has_implicit_bit` 必须对 `Fmt` 成立。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/explicit_bit_mask.pass.cpp#L30)

<a id="pred-6ce67b6cc4385c3"></a> `::test_fp_get_exp`。该表达式须保证不抛出异常；判定实参 `__fp_get_exp(declval<T>())`。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/decompose/get_exp.pass.cpp#L23)

<a id="pred-7ed45c3eae94582"></a> `::test_fp_inf`。排除以下情形（编译期类型判定 `__fp_has_inf` 必须对 `Fmt` 成立）。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/inf.pass.cpp#L33)

<a id="pred-3a168cc7929247b"></a> `::test_fp_inf`。此特化执行编译期谓词 `((void) cuda::std::__fp_inf<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/inf.pass.cpp#L27)

<a id="pred-99f8a8b590bd697"></a> `::test_fp_inf`。编译分支 !_CCCL_COMPILER(NVRTC, <, 12, 3) 生效时，此特化执行编译期谓词 `((void) cuda::std::__fp_inf<T>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/inf.pass.cpp#L44)

<a id="pred-cf0db53ce4e5230"></a> `::test_fp_lowest`。此特化执行编译期谓词 `((void) cuda::std::__fp_lowest<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/lowest.pass.cpp#L26)

<a id="pred-f809683c6a330ab"></a> `::test_fp_lowest`。此特化执行编译期谓词 `((void) cuda::std::__fp_lowest<T>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/lowest.pass.cpp#L34)

<a id="pred-bbb274e77bc44e1"></a> `::test_fp_max`。此特化执行编译期谓词 `((void) cuda::std::__fp_max<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/max.pass.cpp#L27)

<a id="pred-2a343ce0de123a6"></a> `::test_fp_max`。此特化执行编译期谓词 `((void) cuda::std::__fp_max<T>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/max.pass.cpp#L35)

<a id="pred-436040ffdf32275"></a> `::test_fp_min`。此特化执行编译期谓词 `((void) cuda::std::__fp_min<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/min.pass.cpp#L26)

<a id="pred-c44ac9726e32576"></a> `::test_fp_min`。此特化执行编译期谓词 `((void) cuda::std::__fp_min<T>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/min.pass.cpp#L34)

<a id="pred-da59eb8868aa1c6"></a> `::test_fp_nan`。排除以下情形（编译期类型判定 `__fp_has_nan` 必须对 `Fmt` 成立）。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/nan.pass.cpp#L34)

<a id="pred-2910caf537bba66"></a> `::test_fp_nan`。此特化执行编译期谓词 `((void) cuda::std::__fp_nan<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/nan.pass.cpp#L28)

<a id="pred-8726b4a116ae9c7"></a> `::test_fp_nan`。编译分支 !_CCCL_COMPILER(NVRTC, <, 12, 3) 生效时，此特化执行编译期谓词 `((void) cuda::std::__fp_nan<T>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/nan.pass.cpp#L58)

<a id="pred-dbc87c65305ebbc"></a> `::test_fp_nans`。排除以下情形（编译期类型判定 `__fp_has_nans` 必须对 `Fmt` 成立）。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/nans.pass.cpp#L34)

<a id="pred-bef1cf2b139a844"></a> `::test_fp_nans`。此特化执行编译期谓词 `((void) cuda::std::__fp_nans<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/nans.pass.cpp#L28)

<a id="pred-fbb2397f47bc7c7"></a> `::test_fp_neg`。该表达式须保证不抛出异常；判定实参 `__fp_neg(T{})`。 [原特化第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/arithmetic/neg.pass.cpp#L22)

<a id="pred-db2f892ecbe8a99"></a> `::test_fp_no_sat_overflow_handler`。编译期类型判定 `__fp_is_overflow_handler` 必须对 `Handler` 成立。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/no_sat.pass.cpp#L28)

<a id="pred-cfbdc2602d5711a"></a> `::test_fp_no_sat_overflow_handler`。该表达式须保证不抛出异常；判定实参 `Handler::__handle_overflow<T>()`。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/no_sat.pass.cpp#L33)

<a id="pred-a147768a6a3d01e"></a> `::test_fp_no_sat_overflow_handler`。该表达式须保证不抛出异常；判定实参 `Handler::__handle_underflow<T>()`。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/no_sat.pass.cpp#L34)

<a id="pred-13879070531c90a"></a> `::test_fp_one`。此特化执行编译期谓词 `((void) cuda::std::__fp_one<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/one.pass.cpp#L26)

<a id="pred-2c3cef8f60bbb75"></a> `::test_fp_one`。此特化执行编译期谓词 `((void) cuda::std::__fp_one<T>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/one.pass.cpp#L34)

<a id="pred-69d1615042abcc0"></a> `::test_fp_sat_finite_overflow_handler`。编译期类型判定 `__fp_is_overflow_handler` 必须对 `Handler` 成立。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/sat_finite.pass.cpp#L28)

<a id="pred-d7c5ac11c3d8f9f"></a> `::test_fp_sat_finite_overflow_handler`。该表达式须保证不抛出异常；判定实参 `Handler::__handle_overflow<T>()`。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/sat_finite.pass.cpp#L33)

<a id="pred-efe3839c48bf9f3"></a> `::test_fp_sat_finite_overflow_handler`。该表达式须保证不抛出异常；判定实参 `Handler::__handle_underflow<T>()`。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/overflow_handler/sat_finite.pass.cpp#L34)

<a id="pred-70f8aae91e6bbcf"></a> `::test_fp_set_exp`。该表达式须保证不抛出异常；判定实参 `__fp_set_exp(declval<T>(), 0)`。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/decompose/set_exp.pass.cpp#L32)

<a id="pred-c30c179872ba2ae"></a> `::test_fp_unary_minus`。条件分支 (cuda::std::__fp_is_signed_v<Fmt>) 生效时，该表达式须保证不抛出异常；判定实参 `-T{}`。 [原特化第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/arithmetic_operators/unary.minus.pass.cpp#L31)

<a id="pred-4392522ca79e8c4"></a> `::test_fp_unary_minus`。条件分支 (cuda::std::__fp_is_signed_v<Fmt>)，前项的 else 分支 生效时，排除以下情形（编译期类型判定 `has_unary_minus` 必须对 `T` 成立）。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/arithmetic_operators/unary.minus.pass.cpp#L37)

<a id="pred-a5e897522fca040"></a> `::test_fp_unary_plus`。该表达式须保证不抛出异常；判定实参 `+T{}`。 [原特化第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/arithmetic_operators/unary.plus.pass.cpp#L21)

<a id="pred-686783d8ade4e23"></a> `::test_fp_zero`。此特化执行编译期谓词 `((void) cuda::std::__fp_zero<Fmt>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/zero.pass.cpp#L26)

<a id="pred-f591cdf9a7238bf"></a> `::test_fp_zero`。此特化执行编译期谓词 `((void) cuda::std::__fp_zero<T>(), true)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/constants/zero.pass.cpp#L39)

<a id="pred-0f9202fd7c20fcf"></a> `::test_get_param`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H 生效时，该表达式须保证不抛出异常；判定实参 `d1.param()`。 [原特化第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L64)

<a id="pred-a5b23241453307c"></a> `::test_int_constructor`。编译期类型判定 `is_nothrow_constructible` 必须对 `T, Int` 成立。 [原特化第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/constructors/integral.pass.cpp#L22)

<a id="pred-fcd9dc46da0faee"></a> `::test_is_floating_point`。要求浮点类型；实际模板参数 `T`。 [原特化第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L19)

<a id="pred-3ab03d5a0827bac"></a> `::test_is_floating_point`。要求浮点类型；实际模板参数 `T`。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L23)

<a id="pred-3ea759af69db0f3"></a> `::test_is_floating_point`。要求浮点类型；实际模板参数 `const T`。 [原特化第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L20)

<a id="pred-774325ed0ccf29e"></a> `::test_is_floating_point`。要求浮点类型；实际模板参数 `const T`。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L24)

<a id="pred-f5da0babd027213"></a> `::test_is_floating_point`。要求浮点类型；实际模板参数 `const volatile T`。 [原特化第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L22)

<a id="pred-5125fa18f7c649e"></a> `::test_is_floating_point`。要求浮点类型；实际模板参数 `const volatile T`。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L26)

<a id="pred-73ac256549c6f79"></a> `::test_is_floating_point`。要求浮点类型；实际模板参数 `volatile T`。 [原特化第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L21)

<a id="pred-326e24e24b8b91e"></a> `::test_is_floating_point`。要求浮点类型；实际模板参数 `volatile T`。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L25)

<a id="pred-86e34c953625545"></a> `::test_is_not_floating_point`。排除以下情形（要求浮点类型；实际模板参数 `T`）。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L32)

<a id="pred-5111604dfa7cfec"></a> `::test_is_not_floating_point`。排除以下情形（要求浮点类型；实际模板参数 `T`）。 [原特化第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L36)

<a id="pred-c40d00117ff2576"></a> `::test_is_not_floating_point`。排除以下情形（要求浮点类型；实际模板参数 `const T`）。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L33)

<a id="pred-d3d2bfe3f8c1185"></a> `::test_is_not_floating_point`。排除以下情形（要求浮点类型；实际模板参数 `const T`）。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L37)

<a id="pred-2e18870afb1b7b4"></a> `::test_is_not_floating_point`。排除以下情形（要求浮点类型；实际模板参数 `const volatile T`）。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L35)

<a id="pred-9e98ec053fc1f1f"></a> `::test_is_not_floating_point`。排除以下情形（要求浮点类型；实际模板参数 `const volatile T`）。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L39)

<a id="pred-9b4b8c64cc3fe26"></a> `::test_is_not_floating_point`。排除以下情形（要求浮点类型；实际模板参数 `volatile T`）。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L34)

<a id="pred-bfaf1929d6f73e9"></a> `::test_is_not_floating_point`。排除以下情形（要求浮点类型；实际模板参数 `volatile T`）。 [原特化第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/meta/meta.unary/meta.unary.cat/is_floating_point.pass.cpp#L38)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
