# PORTABLE conv · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-fba12efcf370f21"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, o, o, o, o, o, o, checked_accessor<const double>>(checked_accessor<double>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 372 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L372)

<a id="pred-46e4e6d6ed7fb26"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, o, o, o, o, o, o, checked_accessor<const double>>(checked_accessor<double>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 372 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L372)


<a id="pred-8569efa3231f921"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, o, o, t, t, t, t, conv_test_accessor_c<int, o, o, t, t>>(conv_test_accessor_nc<int, o, o>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 349 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L349)

<a id="pred-87bb6aa1826449d"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, o, o, t, t, t, t, conv_test_accessor_c<int, o, o, t, t>>(conv_test_accessor_nc<int, o, o>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 374 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L374)

<a id="pred-638e091dbecf75b"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, o, o, t, t, t, t, conv_test_accessor_c<int, o, o, t, t>>(conv_test_accessor_nc<int, o, o>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 374 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L374)


<a id="pred-e47bcd2c70e74d4"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, t, o, t, t, t, t, conv_test_accessor_c<int, o, t, o, o>>(conv_test_accessor_nc<int, o, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 351 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L351)

<a id="pred-62523260cc653be"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, t, o, t, t, t, t, conv_test_accessor_c<int, o, t, o, o>>(conv_test_accessor_nc<int, o, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 376 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L376)

<a id="pred-992df1cbbb8da37"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, t, o, t, t, t, t, conv_test_accessor_c<int, o, t, o, o>>(conv_test_accessor_nc<int, o, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 376 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L376)


<a id="pred-3d421ad02cdeba2"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, t, t, t, t, t, t, checked_accessor<const float>>(checked_accessor<float>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 373 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L373)

<a id="pred-6541bdfe2ff2013"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, t, t, t, t, t, t, checked_accessor<const float>>(checked_accessor<float>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 373 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L373)


<a id="pred-8f798b5810b20d1"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, t, t, t, t, t, t, conv_test_accessor_c<int, o, o, t, t>>(conv_test_accessor_nc<int, o, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 353 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L353)

<a id="pred-e3d7320632b8e83"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, t, t, t, t, t, t, conv_test_accessor_c<int, o, o, t, t>>(conv_test_accessor_nc<int, o, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 378 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L378)

<a id="pred-119ac5c8d56fa9d"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<o, o, t, t, t, t, t, t, conv_test_accessor_c<int, o, o, t, t>>(conv_test_accessor_nc<int, o, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 378 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L378)


<a id="pred-966fecc724443e9"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, o, t, o, t, t, t, t, checked_accessor<const int>>(checked_accessor<int>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 351 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L351)

<a id="pred-47dfe24c190f654"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, o, t, o, t, t, t, t, checked_accessor<const int>>(checked_accessor<int>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 351 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L351)


<a id="pred-dfd7ea436e6180d"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, o, t, o, t, t, t, t, conv_test_accessor_c<int, t, t, t, t>>(conv_test_accessor_nc<int, t, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 339 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L339)

<a id="pred-34907ab9d720d28"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, o, t, o, t, t, t, t, conv_test_accessor_c<int, t, t, t, t>>(conv_test_accessor_nc<int, t, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 362 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L362)

<a id="pred-4f3fe58adab2ca5"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, o, t, o, t, t, t, t, conv_test_accessor_c<int, t, t, t, t>>(conv_test_accessor_nc<int, t, t>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 362 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L362)


<a id="pred-d93d47ee84edda0"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, o, t, t, t, t, t, t, conv_test_accessor_c<int, t, t, o, o>>(conv_test_accessor_nc<int, t, o>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 341 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/restrict_mdspan/conversion.pass.cpp#L341)

<a id="pred-b01be6ab4e3b30b"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, o, t, t, t, t, t, t, conv_test_accessor_c<int, t, t, o, o>>(conv_test_accessor_nc<int, t, o>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 364 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L364)

<a id="pred-9bb25f5502fcff3"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, o, t, t, t, t, t, t, conv_test_accessor_c<int, t, t, o, o>>(conv_test_accessor_nc<int, t, o>())`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 364 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L364)


<a id="pred-8e7c235eedf0477"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, o, o, o, o, checked_accessor<const unsigned>>(checked_accessor<unsigned>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 352 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L352)

<a id="pred-db1ef258f1d7a5c"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, o, o, o, o, checked_accessor<const unsigned>>(checked_accessor<unsigned>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 352 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L352)


<a id="pred-13a9f7442679ebb"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, t, t, t, t, checked_accessor<double>>(checked_accessor<double>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 354 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L354)

<a id="pred-41875f9b991e2b8"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, t, t, t, t, checked_accessor<double>>(checked_accessor<double>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 354 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L354)


<a id="pred-281a46a585910ac"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, t, t, t, t, checked_accessor<float>>(checked_accessor<float>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 353 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L353)

<a id="pred-947935cce5224c8"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, t, t, t, t, checked_accessor<float>>(checked_accessor<float>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 353 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L353)


<a id="pred-bdaa4896e48923b"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, t, t, t, t, checked_accessor<int>>(checked_accessor<int>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 350 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L350)

<a id="pred-859fe3bd9f63c8b"></a> `::main`。编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, t, t, t, t, checked_accessor<int>>(checked_accessor<int>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 350 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L350)


<a id="pred-9ee84794ac0a2d7"></a> `::main`。编译分支 TEST_STD_VER >= 2020，编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, t, t, t, t, checked_accessor<MinimalElementType>>(checked_accessor<MinimalElementType>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 356 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_mdspan/conversion.pass.cpp#L356)

<a id="pred-9c3ff57292f029b"></a> `::main`。编译分支 TEST_STD_VER >= 2020，编译分支 TEST_STD_VER >= 2020 生效时，此特化执行编译期谓词 `test<t, t, t, t, t, t, t, t, checked_accessor<MinimalElementType>>(checked_accessor<MinimalElementType>(1024))`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 356 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/managed_mdspan/conversion.pass.cpp#L356)


<a id="pred-3d0b4e5d1d4e329"></a> `::test_int_conversion_operator`。编译期类型判定 `is_nothrow_constructible` 必须对 `T, Int` 成立。 [原特化第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/cccl_fp/conversion_operators/integral.pass.cpp#L22)

<a id="pred-7e18b3ff2df267e"></a> `::test_managed_conversions`。编译期类型判定 `is_host_device_managed_accessor` 必须对 `HostOrDeviceAccessorConst` 成立。 [原特化第 362 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L362)

<a id="pred-6c86187e2c0ebd3"></a> `::test_managed_conversions`。编译期类型判定 `is_host_device_managed_accessor` 必须对 `HostOrDeviceAccessor` 成立。 [原特化第 361 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.conversion.pass.cpp#L361)

<a id="pred-0ddf1042e5c8cbe"></a> `::test_with_custom_type_traits`。编译分支 __cpp_lib_string_view >= 201606L 生效时，排除以下情形（该表达式须保证不抛出异常；判定实参 `HostS{CudaSV{}}`）。 [原特化第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L95)

<a id="pred-94e276caa75ee03"></a> `::test_with_custom_type_traits`。编译分支 __cpp_lib_string_view >= 201606L 生效时，该表达式须保证不抛出异常；判定实参 `CudaSV{}.operator HostSV()`。 [原特化第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L95)

<a id="pred-e1eb65cfb3d35e6"></a> `::test_with_default_type_traits`。编译分支 __cpp_lib_string_view >= 201606L 生效时，排除以下情形（该表达式须保证不抛出异常；判定实参 `HostS{CudaSV{}}`）。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L43)

<a id="pred-c9711e703d754b1"></a> `::test_with_default_type_traits`。编译分支 __cpp_lib_string_view >= 201606L 生效时，该表达式须保证不抛出异常；判定实参 `CudaSV{}.operator HostSV()`。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L43)

<a id="pred-1deaa3a0dfe6096"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。排除以下情形（（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Cooperative` 必须满足“类型相同”）或（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Pingpong` 必须满足“类型相同”））。 [原特化第 81 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/conv/dispatch_policy.hpp#L81)

<a id="pred-c6b5ee8904e7518"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。排除以下情形（（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Cooperative` 必须满足“类型相同”）或（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Pingpong` 必须满足“类型相同”））。 [原特化第 81 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/conv/dispatch_policy.hpp#L81)

<a id="pred-85c3a96ec00ab26"></a> `MainloopSm90TmaGmmaWarpSpecializedImplicitGemm`。排除以下情形（（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Cooperative` 必须满足“类型相同”）或（`KernelSchedule`、`KernelImplicitTmaWarpSpecializedSm90Pingpong` 必须满足“类型相同”））。 [原特化第 81 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/dispatch_policy.hpp#L81)

<a id="pred-12b8f2632f35aab"></a> `NumericArrayConverter`。旧版生成头的源码视图 生效时，`N` 可被 `4` 整除。 [原特化第 l00563 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00563)

<a id="pred-106ba1ddeec944c"></a> `NumericArrayConverter`。旧版生成头的源码视图 生效时，`N` 可被 `8` 整除。 [原特化第 l00640 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/docs/numeric__conversion_8h_source.html#l00640)

<a id="pred-9fb612eb67ba1ba"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e2m1_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5182 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L5182)

<a id="pred-bb4e21096c0c024"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e2m1_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5163 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L5163)

<a id="pred-4de261899e5a924"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::float_e2m1_t, N, Round>::PackedResultType packed_convert`。（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 5163 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/numeric_conversion.h#L5163)

<a id="pred-a10abfd4b26c44d"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 6348 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6348)

<a id="pred-2abbf086253817b"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 7298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7298)

<a id="pred-6bf9213b95654b3"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 7279 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7279)

<a id="pred-69478fb85064b4d"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 7279 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/numeric_conversion.h#L7279)

<a id="pred-e32a34b5f9dc9de"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 6604 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6604)

<a id="pred-6a62a01d048d62f"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 7554 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7554)

<a id="pred-76917677fab34bb"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 7535 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7535)

<a id="pred-319d2a311101e5d"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::int4b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_2` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_2` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”））。 [原特化第 7535 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/include/cutlass/numeric_conversion.h#L7535)

<a id="pred-9ed277dc0a29b95"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 6482 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L6482)

<a id="pred-badef1eac469aa7"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 7432 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L7432)

<a id="pred-3388da2d9d4f932"></a> `NumericArrayConverter<cutlass::bfloat16_t, cutlass::uint2b_t, N, Round>::PackedResultType packed_convert`。编译分支 defined(__CUDA_ARCH__) && (__CUDA_ARCH__ >= 800) 生效时，（（（`PackedSrcType`、`source_type_packed_4` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_4` 必须满足“类型相同”））或（（`PackedSrcType`、`source_type_packed_8` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_8` 必须满足“类型相同”）））或（（`PackedSrcType`、`source_type_packed_16` 必须满足“类型相同”）且（`PackedResultType`、`result_type_packed_16` 必须满足“类型相同”））。 [原特化第 7413 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L7413)

[返回PORTABLE conv 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
