# PORTABLE primitives · 复合类型与条件选择（11）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-d9d89277f85adda"></a> `::test_distribution`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H，条件分支 (test_constexpr) 生效时，此特化执行编译期谓词 `detail::test_ctor_assign<D, URNG>(param)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 267 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L267)

<a id="pred-8e99f2336ad315d"></a> `::test_distribution`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H，条件分支 (test_constexpr) 生效时，此特化执行编译期谓词 `detail::test_eq<D, URNG>(param)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L268)

<a id="pred-b4c25cb383b7bb8"></a> `::test_distribution`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H，条件分支 (test_constexpr) 生效时，此特化执行编译期谓词 `detail::test_get_param<D, URNG>(param)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 269 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L269)

<a id="pred-a8dad6c006ec845"></a> `::test_distribution`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H，条件分支 (test_constexpr) 生效时，此特化执行编译期谓词 `detail::test_min_max<D, URNG>(param)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 270 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L270)

<a id="pred-02e7e4eb0c6eccb"></a> `::test_distribution`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H，条件分支 (test_constexpr) 生效时，此特化执行编译期谓词 `detail::test_param<D, URNG, typename D::param_type>(param)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L273)

<a id="pred-049eda0aee3caac"></a> `::test_distribution`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H，条件分支 (test_constexpr) 生效时，此特化执行编译期谓词 `detail::test_set_param<D, URNG>(param)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L271)

<a id="pred-5c6973dac24c2ee"></a> `::test_distribution`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H，条件分支 (test_constexpr) 生效时，此特化执行编译期谓词 `detail::test_types<D, URNG>(param)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L272)

<a id="pred-b726f457d4a05c2"></a> `::test_distribution`。编译分支 LIBCUDACXX_TEST_SUPPORT_RANDOM_UTILITIES_TEST_DISTRIBUTION_H，条件分支 (test_constexpr) 生效时，编译期类型判定 `test_eval_constexpr` 必须对 `D, URNG` 成立。 [原特化第 266 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_distribution.h#L266)

<a id="pred-3986027c2fc09fa"></a> `::test_engine`。编译分支 TEST_STD_VER >= 2020 生效时，编译期类型判定 `test_copy` 必须对 `Engine` 成立。 [原特化第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L187)

<a id="pred-2db3c76f785306a"></a> `::test_engine`。编译分支 TEST_STD_VER >= 2020 生效时，编译期类型判定 `test_ctor` 必须对 `Engine` 成立。 [原特化第 185 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L185)

<a id="pred-a14da32ed9d975a"></a> `::test_engine`。编译分支 TEST_STD_VER >= 2020 生效时，编译期类型判定 `test_discard` 必须对 `Engine, value_10000` 成立。 [原特化第 189 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L189)

<a id="pred-46f5726446f7e73"></a> `::test_engine`。编译分支 TEST_STD_VER >= 2020 生效时，编译期类型判定 `test_equality` 必须对 `Engine` 成立。 [原特化第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L190)

<a id="pred-caa2731daef317d"></a> `::test_engine`。编译分支 TEST_STD_VER >= 2020 生效时，编译期类型判定 `test_min_max` 必须对 `Engine` 成立。 [原特化第 191 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L191)

<a id="pred-7d0910515d9cc1c"></a> `::test_engine`。编译分支 TEST_STD_VER >= 2020 生效时，编译期类型判定 `test_operator` 必须对 `Engine` 成立。 [原特化第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L188)

<a id="pred-81dcdd21ce81eb4"></a> `::test_engine`。编译分支 TEST_STD_VER >= 2020 生效时，编译期类型判定 `test_seed` 必须对 `Engine` 成立。 [原特化第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/test_engine.h#L186)

<a id="pred-7cbf86c9fe414bb"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `T` 成立）。 [原特化第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L123)

<a id="pred-5bb16d7a3a268f4"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `const T` 成立）。 [原特化第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L130)

<a id="pred-770a6c30068c3f3"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `const volatile T` 成立）。 [原特化第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L144)

<a id="pred-fa0ec245a2b37fd"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `volatile T` 成立）。 [原特化第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L137)

<a id="pred-aae546edbc4a846"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `T` 成立）。 [原特化第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L122)

<a id="pred-3e09b1f85f14c37"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `const T` 成立）。 [原特化第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L129)

<a id="pred-076ba7db721b567"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `const volatile T` 成立）。 [原特化第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L143)

<a id="pred-1e5e848f1bc42d4"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `volatile T` 成立）。 [原特化第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L136)

<a id="pred-f74f77c3be76e79"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `T` 成立）。 [原特化第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L121)

<a id="pred-9fab53a715d13d6"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `const T` 成立）。 [原特化第 128 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L128)

<a id="pred-3583ae2508c949e"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `const volatile T` 成立）。 [原特化第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L142)

<a id="pred-a6bb6bd68d622db"></a> `::test_ext_cccl_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `volatile T` 成立）。 [原特化第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L135)

<a id="pred-388193f6fd6e688"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_ext_cccl_fp` 必须对 `T` 成立。 [原特化第 124 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L124)

<a id="pred-fc523b7a9ef515e"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_ext_cccl_fp` 必须对 `const T` 成立。 [原特化第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L131)

<a id="pred-2f79a2c7fa543b2"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_ext_cccl_fp` 必须对 `const volatile T` 成立。 [原特化第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L145)

<a id="pred-8540086ea761d07"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_ext_cccl_fp` 必须对 `volatile T` 成立。 [原特化第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L138)

<a id="pred-6216c3ccb6f2ea8"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_ext_fp` 必须对 `T` 成立。 [原特化第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L125)

<a id="pred-302695ce5a73925"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_ext_fp` 必须对 `const T` 成立。 [原特化第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L132)

<a id="pred-fd371ed5071fbaa"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_ext_fp` 必须对 `const volatile T` 成立。 [原特化第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L146)

<a id="pred-3091cfa0f9fe82d"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_ext_fp` 必须对 `volatile T` 成立。 [原特化第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L139)

<a id="pred-e257116512ad569"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_fp` 必须对 `T` 成立。 [原特化第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L126)

<a id="pred-aa396b0d29754a8"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_fp` 必须对 `const T` 成立。 [原特化第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L133)

<a id="pred-c1637f049eb5a06"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_fp` 必须对 `const volatile T` 成立。 [原特化第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L147)

<a id="pred-07f53e1fe8788b0"></a> `::test_ext_cccl_fp`。编译期类型判定 `__is_fp` 必须对 `volatile T` 成立。 [原特化第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L140)

<a id="pred-773e89c3dd67d6b"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `T` 成立）。 [原特化第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L90)

<a id="pred-10212044fe82d98"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `const T` 成立）。 [原特化第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L97)

<a id="pred-6bed3da7b92b6f2"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `const volatile T` 成立）。 [原特化第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L111)

<a id="pred-e0f2eb9177bdcd3"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `volatile T` 成立）。 [原特化第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L104)

<a id="pred-efddff49d1b285e"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `T` 成立）。 [原特化第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L88)

<a id="pred-731a117bfdc07d5"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `const T` 成立）。 [原特化第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L95)

<a id="pred-bdbda8274f8596e"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `const volatile T` 成立）。 [原特化第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L109)

<a id="pred-21c1548f67492e8"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `volatile T` 成立）。 [原特化第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L102)

<a id="pred-318ad440ac62cd3"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `T` 成立）。 [原特化第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L87)

<a id="pred-a3d43eac9b8eedc"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `const T` 成立）。 [原特化第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L94)

<a id="pred-951fafd2664c2ca"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `const volatile T` 成立）。 [原特化第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L108)

<a id="pred-5da7b26c6a1c23e"></a> `::test_ext_compiler_fp`。排除以下情形（编译期类型判定 `__is_std_fp` 必须对 `volatile T` 成立）。 [原特化第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L101)

<a id="pred-473dff95fa052e5"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_ext_compiler_fp` 必须对 `T` 成立。 [原特化第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L89)

<a id="pred-b02f61ba2f39dc8"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_ext_compiler_fp` 必须对 `const T` 成立。 [原特化第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L96)

<a id="pred-0f39ac1c6c3f110"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_ext_compiler_fp` 必须对 `const volatile T` 成立。 [原特化第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L110)

<a id="pred-0f01c673609890c"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_ext_compiler_fp` 必须对 `volatile T` 成立。 [原特化第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L103)

<a id="pred-22df55496e8db9b"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_ext_fp` 必须对 `T` 成立。 [原特化第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L91)

<a id="pred-e45f60790f6534e"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_ext_fp` 必须对 `const T` 成立。 [原特化第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L98)

<a id="pred-1155e1b37099bd8"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_ext_fp` 必须对 `const volatile T` 成立。 [原特化第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L112)

<a id="pred-a20525c2f51f514"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_ext_fp` 必须对 `volatile T` 成立。 [原特化第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L105)

<a id="pred-4243987b7f6e322"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_fp` 必须对 `T` 成立。 [原特化第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L92)

<a id="pred-1bf11d36a4de615"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_fp` 必须对 `const T` 成立。 [原特化第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L99)

<a id="pred-460b5db51f01845"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_fp` 必须对 `const volatile T` 成立。 [原特化第 113 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L113)

<a id="pred-225957942ec0332"></a> `::test_ext_compiler_fp`。编译期类型判定 `__is_fp` 必须对 `volatile T` 成立。 [原特化第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L106)

<a id="pred-dc9a2de6f42c244"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `T` 成立）。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L58)

<a id="pred-8e8c6e5a34420b7"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `const T` 成立）。 [原特化第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L65)

<a id="pred-b2299be88ac3ae8"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `const volatile T` 成立）。 [原特化第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L79)

<a id="pred-16f7915705cfd79"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_ext_cccl_fp` 必须对 `volatile T` 成立）。 [原特化第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L72)

<a id="pred-f9fe9d9c5b88125"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `T` 成立）。 [原特化第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L57)

<a id="pred-727bd4b8a7a4e0f"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `const T` 成立）。 [原特化第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L64)

<a id="pred-ca574a8e29b8526"></a> `::test_ext_nv_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `const volatile T` 成立）。 [原特化第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L78)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
