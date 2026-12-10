# PORTABLE thrust · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-ff7d0632eacd762"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `custom_int, ptrdiff_t` 成立。 [原特化第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L42)

<a id="pred-21c0a6fcc4b43f1"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `double, ptrdiff_t` 成立。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L33)

<a id="pred-9d9016be99eaa1b"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `float, ptrdiff_t` 成立。 [原特化第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L32)

<a id="pred-a5724bd4f9ad96f"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `int16_t, int` 成立。 [原特化第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L22)

<a id="pred-a1b1706068d5d3b"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `int32_t, ptrdiff_t` 成立。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L24)

<a id="pred-99d941a357b822e"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `int64_t, ptrdiff_t` 成立。 [原特化第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L26)

<a id="pred-6ef3bde9b848579"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `int8_t, int` 成立。 [原特化第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L20)

<a id="pred-8e7938377cfba66"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `uint16_t, int` 成立。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L23)

<a id="pred-e6bee00bcdc6387"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `uint32_t, ptrdiff_t` 成立。 [原特化第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L25)

<a id="pred-9bc5d3841282d6c"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `uint64_t, ptrdiff_t` 成立。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L27)

<a id="pred-e7f068a40936cb6"></a> `counting_iterator`。编译期类型判定 `diff_type_is` 必须对 `uint8_t, int` 成立。 [原特化第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L21)

<a id="pred-74ac929d20d09f7"></a> `device_ptr`。编译期类型判定 `indirectly_writable` 必须对 `thrust::device_ptr<uint8_t>, uint8_t` 成立。 [原特化第 13 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L13)

<a id="pred-a8e6debc7f383b5"></a> `universal_memory`。编译期类型判定 `is_contiguous_iterator` 必须对 `thrust::universal_allocator<int>::pointer` 成立。 [原特化第 15 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L15)

<a id="pred-87e9cba4734595e"></a> `counting_iterator`。编译期类型判定 `is_numeric` 必须对 `custom_int` 成立。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L40)

<a id="pred-1a1e4b5609e2e36"></a> `counting_iterator`。编译分支 _CCCL_HAS_INT128() 生效时，编译期类型判定 `diff_type_is` 必须对 `__int128_t, ptrdiff_t` 成立。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L29)

<a id="pred-103b9d8c8b34171"></a> `counting_iterator`。编译分支 _CCCL_HAS_INT128() 生效时，编译期类型判定 `diff_type_is` 必须对 `__uint128_t, ptrdiff_t` 成立。 [原特化第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/counting_iterator.cu#L30)

<a id="pred-04d0f6567a8e83d"></a> `device_ptr`。编译分支 __cpp_lib_concepts 生效时，编译期类型判定 `indirectly_writable` 必须对 `thrust::device_ptr<uint8_t>, uint8_t` 成立。 [原特化第 11 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L11)

<a id="pred-a82494d5bc0e10e"></a> `::TestAddressStabilityLambda`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(l)` 成立）。 [原特化第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L106)

<a id="pred-f333c27885bf565"></a> `::TestAddressStabilityLambda`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(l)` 成立）。 [原特化第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L115)

<a id="pred-3b4bd163f870810"></a> `::TestAddressStabilityLambda`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(l)` 成立）。 [原特化第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L96)

<a id="pred-e1bc8dd7da6b0a0"></a> `::TestAddressStabilityLambda`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(pr_device_l)` 成立。 [原特化第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L108)

<a id="pred-963a0b0b881f1ac"></a> `::TestAddressStabilityLambda`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(pr_l)` 成立。 [原特化第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L118)

<a id="pred-1a83c2ab8043742"></a> `::TestAddressStabilityLambda`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(pr_l)` 成立。 [原特化第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L99)

<a id="pred-2343bfc2192ff97"></a> `::TestAddressStabilityLibcuxx`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `plus<>` 成立）。 [原特化第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L20)

<a id="pred-d15d862fca57ff3"></a> `::TestAddressStabilityLibcuxx`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `plus<>` 成立）。 [原特化第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L24)

<a id="pred-3e011f39473f49a"></a> `::TestAddressStabilityLibcuxx`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `plus<addable>` 成立）。 [原特化第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L23)

<a id="pred-67712ec396a0e1b"></a> `::TestAddressStabilityLibcuxx`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(proclaim_copyable_arguments(plus<>{}))` 成立。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L29)

<a id="pred-2f99ad82d22a6f6"></a> `::TestAddressStabilityLibcuxx`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(proclaim_copyable_arguments(plus<addable>{}))` 成立。 [原特化第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L27)

<a id="pred-0df2ddb175c9fd7"></a> `::TestAddressStabilityLibcuxx`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `plus<int>` 成立。 [原特化第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L19)

<a id="pred-8857e25122b0c1b"></a> `::TestAddressStabilityThrust`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `plus<>` 成立）。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L40)

<a id="pred-9c5df8c04089a21"></a> `::TestAddressStabilityThrust`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `plus<>` 成立）。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L44)

<a id="pred-a3f3ca0527d6011"></a> `::TestAddressStabilityThrust`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `plus<addable>` 成立）。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L43)

<a id="pred-548d9c4ad4be2fd"></a> `::TestAddressStabilityThrust`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(proclaim_copyable_arguments(plus<>{}))` 成立。 [原特化第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L49)

<a id="pred-90a0184778bd556"></a> `::TestAddressStabilityThrust`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(proclaim_copyable_arguments(plus<addable>{}))` 成立。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L47)

<a id="pred-d0aece2ab45f495"></a> `::TestAddressStabilityThrust`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `plus<int>` 成立。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L39)

<a id="pred-108760502b4cb5a"></a> `::TestAddressStabilityUserDefinedFunctionObject`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `my_plus<const int&>` 成立）。 [原特化第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L75)

<a id="pred-5a5669bc032bfee"></a> `::TestAddressStabilityUserDefinedFunctionObject`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `my_plus<int&>` 成立）。 [原特化第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L74)

<a id="pred-704e6974fc842be"></a> `::TestAddressStabilityUserDefinedFunctionObject`。排除以下情形（编译期类型判定 `proclaims_copyable_arguments` 必须对 `my_plus<int>` 成立）。 [原特化第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L68)

<a id="pred-1a23b60f1ef5da0"></a> `::TestAddressStabilityUserDefinedFunctionObject`。此特化执行编译期谓词 `!proclaims_copyable_arguments<my_plus<const int&&>>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L77)

<a id="pred-1231546111d0563"></a> `::TestAddressStabilityUserDefinedFunctionObject`。此特化执行编译期谓词 `!proclaims_copyable_arguments<my_plus<int&&>>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L76)

<a id="pred-df66fc745fef4e8"></a> `::TestAddressStabilityUserDefinedFunctionObject`。此特化执行编译期谓词 `proclaims_copyable_arguments<decltype(proclaim_copyable_arguments(my_plus<const int&&>{}))>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L83)

<a id="pred-b47888f8a9321e4"></a> `::TestAddressStabilityUserDefinedFunctionObject`。此特化执行编译期谓词 `proclaims_copyable_arguments<decltype(proclaim_copyable_arguments(my_plus<int&&>{}))>::value`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L82)

<a id="pred-ab7a93ac3ba70c6"></a> `::TestAddressStabilityUserDefinedFunctionObject`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(proclaim_copyable_arguments(my_plus<const int&>{}))` 成立。 [原特化第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L81)

<a id="pred-3164dc9f1da3cbd"></a> `::TestAddressStabilityUserDefinedFunctionObject`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(proclaim_copyable_arguments(my_plus<int&>{}))` 成立。 [原特化第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L80)

<a id="pred-a012a11e53579a1"></a> `::TestAddressStabilityUserDefinedFunctionObject`。编译期类型判定 `proclaims_copyable_arguments` 必须对 `decltype(proclaim_copyable_arguments(my_plus<int>{}))` 成立。 [原特化第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/address_stability.cu#L71)

<a id="pred-e42700073068f84"></a> `::TestDevicePointerCompare`。排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 164 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L164)

<a id="pred-e6508f8263f4967"></a> `::TestDevicePointerCompare`。排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L202)

<a id="pred-15cf5e03552f8e6"></a> `::TestDevicePointerCompare`。排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 227 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L227)

<a id="pred-31caaa5cafb4ce3"></a> `::TestDevicePointerCompare`。排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L165)

<a id="pred-d04226634ab5eae"></a> `::TestDevicePointerCompare`。排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L203)

<a id="pred-07e115e0564cb2d"></a> `::TestDevicePointerCompare`。排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L228)

<a id="pred-a9f55d76c97787c"></a> `::TestDevicePointerCompare`。编译期类型判定 `is_pointer_system_convertible` 必须对 `device_ptr, other_ptr` 成立。 [原特化第 163 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L163)

<a id="pred-275a39e17ac1ded"></a> `::TestDevicePointerCompare`。编译期类型判定 `is_pointer_system_convertible` 必须对 `device_ptr, other_ptr` 成立。 [原特化第 201 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L201)

<a id="pred-f691cad3101790c"></a> `::TestDevicePointerCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 214 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L214)

<a id="pred-0b1e313320f1326"></a> `::TestDevicePointerCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 215 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L215)

<a id="pred-8ab5f5d6c41e749"></a> `::TestDevicePointerCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `is_pointer_system_convertible` 必须对 `device_ptr, other_ptr` 成立）。 [原特化第 213 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_ptr.cu#L213)

<a id="pred-0d9b6119b094178"></a> `::TestDeviceReferenceCompare`。排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `T1, pair<T1, T2>` 成立）。 [原特化第 399 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L399)

<a id="pred-0658afed59bbeed"></a> `::TestDeviceReferenceCompare`。排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `device_ref, other_ref` 成立）。 [原特化第 400 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L400)

<a id="pred-443d105965d76dc"></a> `::TestDeviceReferenceCompare`。排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `device_ref, other_ref` 成立）。 [原特化第 401 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L401)

<a id="pred-8e30943f94d5f4f"></a> `::TestDeviceReferenceCompare`。编译期类型判定 `is_pointer_system_convertible` 必须对 `typename device_ref::pointer, typename other_ref::pointer` 成立。 [原特化第 397 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L397)

<a id="pred-7171cf5b1795047"></a> `::TestDeviceReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `device_ref, other_ref` 成立）。 [原特化第 376 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L376)

<a id="pred-1e60312b8f8ce25"></a> `::TestDeviceReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `device_ref, other_ref` 成立）。 [原特化第 387 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L387)

<a id="pred-231b5cdbaadbee2"></a> `::TestDeviceReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `device_ref, other_ref` 成立）。 [原特化第 377 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L377)

<a id="pred-aa27ad4c811436d"></a> `::TestDeviceReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `device_ref, other_ref` 成立）。 [原特化第 388 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L388)

<a id="pred-4eb3bf7a025751b"></a> `::TestDeviceReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `is_pointer_system_convertible` 必须对 `typename device_ref::pointer, typename other_ref::pointer` 成立）。 [原特化第 374 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L374)

<a id="pred-ce4bb0a76eed298"></a> `::TestDeviceReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `is_pointer_system_convertible` 必须对 `typename device_ref::pointer, typename other_ref::pointer` 成立）。 [原特化第 385 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L385)

<a id="pred-5b70d2d49ac45c6"></a> `::TestTaggedReferenceCompare`。排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `tagged_ref, other_ref` 成立）。 [原特化第 553 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L553)

<a id="pred-6ab198a116854dd"></a> `::TestTaggedReferenceCompare`。排除以下情形（编译期类型判定 `__is_cpp17_less_than_comparable` 必须对 `tagged_ref, other_ref` 成立）。 [原特化第 554 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L554)

<a id="pred-fd65c1f8e963275"></a> `::TestTaggedReferenceCompare`。编译期类型判定 `is_pointer_system_convertible` 必须对 `typename tagged_ref::pointer, typename other_ref::pointer` 成立。 [原特化第 551 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L551)

<a id="pred-b518f9962b46d35"></a> `::TestTaggedReferenceCompare`。编译分支 THRUST_DEVICE_SYSTEM == THRUST_DEVICE_SYSTEM_CUDA 生效时，排除以下情形（编译期类型判定 `__is_cpp17_equality_comparable` 必须对 `tagged_ref, other_ref` 成立）。 [原特化第 530 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/device_reference.cu#L530)

[返回PORTABLE thrust 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
