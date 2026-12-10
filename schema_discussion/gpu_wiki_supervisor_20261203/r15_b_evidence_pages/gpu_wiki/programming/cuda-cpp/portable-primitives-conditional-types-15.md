# PORTABLE primitives · 复合类型与条件选择（15）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-24067fd8f7b8693"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `const T` 成立）。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L32)

<a id="pred-c8ffbb44cb22b26"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `const volatile T` 成立）。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L46)

<a id="pred-6d45393d7dd8056"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_compiler_fp` 必须对 `volatile T` 成立）。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L39)

<a id="pred-723c52148c2b265"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_fp` 必须对 `T` 成立）。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L27)

<a id="pred-422f2e1fbcbfcf8"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_fp` 必须对 `const T` 成立）。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L34)

<a id="pred-880e5d4dbaed0a6"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_fp` 必须对 `const volatile T` 成立）。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L48)

<a id="pred-76e572875d4d057"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_fp` 必须对 `volatile T` 成立）。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L41)

<a id="pred-3e5e2a1425a5f81"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `T` 成立）。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L24)

<a id="pred-b7aeea61a73e888"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `const T` 成立）。 [原特化第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L31)

<a id="pred-eb1c682093ca281"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `const volatile T` 成立）。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L45)

<a id="pred-545a364ac7ea0ad"></a> `::test_std_fp`。排除以下情形（编译期类型判定 `__is_ext_nv_fp` 必须对 `volatile T` 成立）。 [原特化第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L38)

<a id="pred-11d8cdaac730f57"></a> `::test_std_fp`。编译期类型判定 `__is_fp` 必须对 `T` 成立。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L28)

<a id="pred-e83a97cd461ef99"></a> `::test_std_fp`。编译期类型判定 `__is_fp` 必须对 `const T` 成立。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L35)

<a id="pred-6e46dd613d60321"></a> `::test_std_fp`。编译期类型判定 `__is_fp` 必须对 `const volatile T` 成立。 [原特化第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L49)

<a id="pred-02f5789c35b93d4"></a> `::test_std_fp`。编译期类型判定 `__is_fp` 必须对 `volatile T` 成立。 [原特化第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L42)

<a id="pred-e4fb98912ea7afa"></a> `::test_std_fp`。编译期类型判定 `__is_std_fp` 必须对 `T` 成立。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L23)

<a id="pred-4e4614154951604"></a> `::test_std_fp`。编译期类型判定 `__is_std_fp` 必须对 `const T` 成立。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L30)

<a id="pred-04de99379eabaa0"></a> `::test_std_fp`。编译期类型判定 `__is_std_fp` 必须对 `const volatile T` 成立。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L44)

<a id="pred-e0d014f3715a0c1"></a> `::test_std_fp`。编译期类型判定 `__is_std_fp` 必须对 `volatile T` 成立。 [原特化第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/traits/classification.pass.cpp#L37)

<a id="pred-7975439ee4ff9aa"></a> `::test_type`。类型须能按字节作平凡复制；实际模板参数 `cuda::overflow_result<T>`。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L28)

<a id="pred-24a40149f8da70e"></a> `::test_type`。编译期类型判定 `is_standard_layout` 必须对 `cuda::overflow_result<T>` 成立。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L26)

<a id="pred-f8a3ab33e9d1331"></a> `::test_type`。编译期类型判定 `is_trivially_copy_assignable` 必须对 `cuda::overflow_result<T>` 成立。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L29)

<a id="pred-6b428cfa5fd3484"></a> `::test_type`。编译期类型判定 `is_trivially_default_constructible` 必须对 `cuda::overflow_result<T>` 成立。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L27)

<a id="pred-8bcdc42ebf1589f"></a> `::test_type`。编译期类型判定 `is_trivially_destructible` 必须对 `cuda::overflow_result<T>` 成立。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L32)

<a id="pred-76c89c937567204"></a> `::test_type`。编译期类型判定 `is_trivially_move_assignable` 必须对 `cuda::overflow_result<T>` 成立。 [原特化第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L31)

<a id="pred-738fc1f7871d470"></a> `::test_type`。编译期类型判定 `is_trivially_move_constructible` 必须对 `cuda::overflow_result<T>` 成立。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_result.pass.cpp#L30)

<a id="pred-732346e143a80d2"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::add_overflow(Lhs{}, Rhs{})`。 [原特化第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/add_overflow.pass.cpp#L52)

<a id="pred-cf40e9f1098f622"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::add_overflow<Result>(declval<Result&>(), Lhs{}, Rhs{})`。 [原特化第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/add_overflow.pass.cpp#L55)

<a id="pred-96a37ad2cd7a31a"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::div_overflow(Lhs{}, Rhs{})`。 [原特化第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/div_overflow.pass.cpp#L82)

<a id="pred-52dd7ac884bde0f"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::div_overflow<Result>(declval<Result&>(), Lhs{}, Rhs{})`。 [原特化第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/div_overflow.pass.cpp#L83)

<a id="pred-38e489f5a49bc82"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::ipow(B{}, E{})`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/ipow.pass.cpp#L29)

<a id="pred-ac17d578e66a5fd"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::isqrt(T{})`。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/isqrt.pass.cpp#L30)

<a id="pred-0a92c98c3c5109a"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::mul_hi(T{}, T{})`。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/mul_hi.pass.cpp#L26)

<a id="pred-cef640b000fd7ab"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::neg(T{})`。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/neg.pass.cpp#L28)

<a id="pred-5ff2e4eeeb5e7f2"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::overflow_cast<To>(From{})`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/numeric/overflow.arithmetic/overflow_cast.pass.cpp#L29)

<a id="pred-fca0fcdd95a25a5"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::sincos(declval<T>())`。 [原特化第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/sincos.pass.cpp#L56)

<a id="pred-7c39bc3b88c26b2"></a> `::test_type`。该表达式须保证不抛出异常；判定实参 `cuda::uabs(T{})`。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/cmath/uabs.pass.cpp#L28)

<a id="pred-4649dba264f7fe1"></a> `::test_types`。编译期类型判定 `test_cccl_types` 必须对 `T, U` 成立。 [原特化第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/complex.number/complex.members/constructors/from_complex.pass.cpp#L74)

<a id="pred-2de346b6bf3dfda"></a> `::test_with_custom_type_traits`。编译期类型判定 `is_constructible` 必须对 `CudaSV, HostS` 成立。 [原特化第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L93)

<a id="pred-c78cb8490e1a73e"></a> `::test_with_custom_type_traits`。该表达式须保证不抛出异常；判定实参 `CudaSV{declval<HostS>()}`。 [原特化第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L94)

<a id="pred-5b89fb722023b98"></a> `::test_with_custom_type_traits`。编译分支 __cpp_lib_string_view >= 201606L 生效时，编译期类型判定 `is_constructible` 必须对 `CudaSV, HostSV` 成立。 [原特化第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L94)

<a id="pred-618ae0098d67717"></a> `::test_with_custom_type_traits`。编译分支 __cpp_lib_string_view >= 201606L 生效时，该表达式须保证不抛出异常；判定实参 `CudaSV{HostSV{}}`。 [原特化第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L95)

<a id="pred-e96b8810bb631df"></a> `::test_with_default_type_traits`。编译期类型判定 `is_constructible` 必须对 `CudaSV, HostS` 成立。 [原特化第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L41)

<a id="pred-ab856229f6be12e"></a> `::test_with_default_type_traits`。该表达式须保证不抛出异常；判定实参 `CudaSV{declval<HostS>()}`。 [原特化第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.cons.pass.cpp#L42)

<a id="pred-c986a0704b40415"></a> `::test_with_default_type_traits`。编译分支 __cpp_lib_string_view >= 201606L 生效时，编译期类型判定 `is_constructible` 必须对 `CudaSV, HostSV` 成立。 [原特化第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L42)

<a id="pred-0b3e52da5e1a1ff"></a> `::test_with_default_type_traits`。编译分支 __cpp_lib_string_view >= 201606L 生效时，该表达式须保证不抛出异常；判定实参 `CudaSV{HostSV{}}`。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.cons.pass.cpp#L43)

<a id="pred-0368c724075928b"></a> `::transform_sender`。编译分支 __CUDAX_EXECUTION_BULK 生效时，编译期类型判定 `__same_as` 必须对 `tag_of_t<_Sndr>, bulk_t` 成立。 [原特化第 433 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/bulk.cuh#L433)

<a id="pred-6483a3f2d80147b"></a> `::transform_sender`。编译分支 __CUDAX_EXECUTION_DOMAIN 生效时，参数包中的元素按折叠运算逐项检查 `(__default_domain_like<_Domains, _OpTag, _Sndr, _Env> && ...)`。 [原特化第 177 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/domain.cuh#L177)

<a id="pred-c49f8288a97e33d"></a> `Array`。旧版生成头的源码视图 生效时，`sizeof_bits<T>::value * N` 最小为 `8`。 [原特化第 l00048 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/array__subbyte_8h_source.html#l00048)

<a id="pred-26e052f60e1bfb8"></a> `BatchedReductionTraits`。旧版生成头的源码视图 生效时，`OutputTile::kW` 可被 `SubTile::kW` 整除。 [原特化第 l00132 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00132)

<a id="pred-acaa17443612889"></a> `BatchedReductionTraits`。旧版生成头的源码视图 生效时，`ReductionSize * ThreadShape::kW` 最大为 `maxInReg`。 [原特化第 l00134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00134)

<a id="pred-1d5cb0f16d8c710"></a> `BatchedReductionTraits`。旧版生成头的源码视图 生效时，`SubTile::kW` 可被 `ThreadShape::kW` 整除。 [原特化第 l00128 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00128)

<a id="pred-cfe9c2062a21dc5"></a> `BatchedReductionTraits`。旧版生成头的源码视图 生效时，`ThreadShape::kW` 最大为 `maxOutReg`。 [原特化第 l00136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00136)

<a id="pred-88623c9eb80e90e"></a> `BatchedReductionTraits`。旧版生成头的源码视图 生效时，`kThreads` 可被 `32` 整除。 [原特化第 l00130 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/batched__reduction__traits_8h_source.html#l00130)

<a id="pred-193a32526f5ed31"></a> `ClusterLauncher::checked_addressof`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)，前项的 else 分支 生效时，（排除以下情形（编译期类型判定 `is_rvalue_reference` 必须对 `Arg` 成立））或（排除以下情形（编译期类型判定 `is_const` 必须对 `Arg` 成立））。 [原特化第 309 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/cluster_launch.hpp#L309)

<a id="pred-a940fb301fbdcf7"></a> `ClusterLauncher::checked_addressof`。编译分支 defined(CUTLASS_SM90_CLUSTER_LAUNCH_ENABLED)，前项的 else 分支 生效时，（排除以下情形（编译期类型判定 `is_rvalue_reference` 必须对 `Arg` 成立））或（排除以下情形（编译期类型判定 `is_const` 必须对 `Arg` 成立））。 [原特化第 309 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/cluster_launch.hpp#L309)

<a id="pred-9d4256aa9105883"></a> `ConstSubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 116 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/subbyte_reference.h#L116)

<a id="pred-e983acd95faf90e"></a> `ConstSubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 116 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/subbyte_reference.h#L116)

<a id="pred-3d18839b8868f23"></a> `ConstSubbyteReference`。排除以下情形（编译期类型判定 `sizeof_bits` 必须对 `Storage>::value % sizeof_bits<Element` 成立）。 [原特化第 116 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/subbyte_reference.h#L116)

<a id="pred-8e55de07b36de62"></a> `ConstSubbyteReference`。旧版生成头的源码视图 生效时，`sizeof_bits<Element>::value` 最大为 `sizeof_bits<Storage>::value`。 [原特化第 l00067 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/subbyte__reference_8h_source.html#l00067)

<a id="pred-3c165afd4e4add6"></a> `DefaultGemvCore`。旧版生成头的源码视图 生效时，`Shape::kK` 可被 `ThreadShape::kK` 整除。 [原特化第 l00129 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemv__core_8h_source.html#l00129)

<a id="pred-99e6f7a415a32b2"></a> `DefaultGemvCore`。旧版生成头的源码视图 生效时，`Shape::kM` 必须等于 `1`。 [原特化第 l00125 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemv__core_8h_source.html#l00125)

<a id="pred-38392238cc857b5"></a> `DefaultGemvCore`。旧版生成头的源码视图 生效时，`ThreadShape::kM` 必须等于 `1`。 [原特化第 l00127 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemv__core_8h_source.html#l00127)

<a id="pred-d6585bcfe43b657"></a> `DefaultGemvCore`。旧版生成头的源码视图 生效时，以下任选一项：（`ThreadShape::kK` 必须等于 `1`）；（`ThreadShape::kK` 必须等于 `2`）；（`ThreadShape::kK` 必须等于 `4`）；（`ThreadShape::kK` 必须等于 `8`）；（`ThreadShape::kK` 必须等于 `16`）；（`ThreadShape::kK` 必须等于 `32`）。 [原特化第 l00131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/default__gemv__core_8h_source.html#l00131)

<a id="pred-6a350cfe3cdc867"></a> `Detail`。旧版生成头的源码视图 生效时，`Iterations::kCount` 必须为真。 [原特化第 l00274 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00274)

<a id="pred-1782cfbe7f7d4e2"></a> `Detail`。旧版生成头的源码视图 生效时，`Iterations::kCount` 必须为真。 [原特化第 l00377 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00377)

<a id="pred-2041fd165414cac"></a> `Detail`。旧版生成头的源码视图 生效时，`Iterations::kCount` 必须为真。 [原特化第 l00558 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00558)

<a id="pred-688ca8e8bd58226"></a> `Detail`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `ThreadAccessShape::kContiguous` 整除。 [原特化第 l00655 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00655)

<a id="pred-aa903c8e766ea25"></a> `Detail`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `kElementsPerAccess` 整除。 [原特化第 l00079 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00079)

<a id="pred-94090484b1062cb"></a> `Detail`。旧版生成头的源码视图 生效时，`Shape::kContiguous` 可被 `kElementsPerAccess` 整除。 [原特化第 l00234 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/pitch__linear__thread__map_8h_source.html#l00234)

[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
