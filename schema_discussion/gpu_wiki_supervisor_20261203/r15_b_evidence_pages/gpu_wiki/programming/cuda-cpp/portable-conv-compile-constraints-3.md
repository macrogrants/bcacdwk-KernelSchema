# PORTABLE conv · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## numeric_conversion · `VectorizedConverter::convert_helper`

<a id="gate-cb0b08feadb64640"></a> `remainder == (total_elements` 可被 `ParentWidth` 整除。 [cutlass@147f5673 第 4313 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4313)

<a id="gate-f62d8e2f58fda4ce"></a> `sizeof...(OtherVectorArrays)` 可被 `2` 整除。 [cutlass@e8ecfad7 第 4139 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4139)

<a id="gate-5a3f416e95f5a649"></a> `sizeof...(OtherVectorArrays)` 可被 `2` 整除。 [hpc-ops@383b07ad 第 4120 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4120)

<a id="gate-ca02e8e24f26026f"></a> `sizeof...(OtherVectorArrays)` 可被 `2` 整除。 [cutlass@147f5673 第 4325 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4325)

<a id="gate-965f811294c0af65"></a> `vector_bits_res` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4158 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4158)

<a id="gate-cdc1ca3e738120c3"></a> `vector_bits_res` 可被 `8` 整除。 [hpc-ops@383b07ad 第 4139 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4139)

<a id="gate-3e68da3e50fc1538"></a> `vector_bits_res` 可被 `8` 整除。 [cutlass@147f5673 第 4344 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4344)

<a id="gate-6a124c33b0c3b92a"></a> `vector_bits_src` 可被 `8` 整除。 [cutlass@e8ecfad7 第 4159 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/numeric_conversion.h#L4159)

<a id="gate-892956a86a3250cb"></a> `vector_bits_src` 可被 `8` 整除。 [hpc-ops@383b07ad 第 4140 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/numeric_conversion.h#L4140)

<a id="gate-b6a1eff4ba7c3183"></a> `vector_bits_src` 可被 `8` 整除。 [cutlass@147f5673 第 4345 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/numeric_conversion.h#L4345)

## string.conversion.pass · `::test_with_custom_type_traits`

<a id="gate-112cacae5cddde67"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`CudaSV`、`HostS> == cuda::std::is_convertible_v<HostSV, HostS` 必须满足“可转换到后者”。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L94)

<a id="gate-f87d218e7f7d4676"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::traits_type`、`custom_type_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L88)

<a id="gate-c1814a05f1677fc7"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L87)

<a id="gate-82e1c6441143760b"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostS::traits_type`、`custom_type_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L86)

<a id="gate-760c58985c521401"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostS::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L85)

## string.conversion.pass · `::test_with_default_type_traits`

<a id="gate-dce676444202e552"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`CudaSV`、`HostS> == cuda::std::is_convertible_v<HostSV, HostS` 必须满足“可转换到后者”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L42)

<a id="gate-47ed464f99bfca86"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::traits_type`、`cuda::std::char_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L36)

<a id="gate-c36822aa305a576e"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L35)

<a id="gate-7c3f61b41a99b805"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostS::traits_type`、`std::char_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L34)

<a id="gate-ff7756811d4226a3"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostS::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.conversion.pass.cpp#L33)

## string.view.conversion.pass · `::test_with_custom_type_traits`

<a id="gate-b4bdd36e54f7165e"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`CudaSV`、`HostSV` 必须满足“可转换到后者”。 [cccl@87686768 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L94)

<a id="gate-b0c96e3f2efabb67"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::traits_type`、`custom_type_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L88)

<a id="gate-3917624627d1e08c"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L87)

<a id="gate-72816f074c9a2879"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostSV::traits_type`、`custom_type_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L86)

<a id="gate-60dd405e1d43fd5b"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L85)

## string.view.conversion.pass · `::test_with_default_type_traits`

<a id="gate-0512451f379b22be"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`CudaSV`、`HostSV` 必须满足“可转换到后者”。 [cccl@87686768 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L42)

<a id="gate-a946c3ec6bfa81ff"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::traits_type`、`cuda::std::char_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L36)

<a id="gate-52d3db180e8500ea"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename CudaSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L35)

<a id="gate-e9185f9327e23585"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostSV::traits_type`、`std::char_traits<CharT>` 必须满足“类型相同”。 [cccl@87686768 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L34)

<a id="gate-ad640bb5226ba849"></a> 当 `编译分支 __cpp_lib_string_view >= 201606L` 生效时，`typename HostSV::value_type`、`CharT` 必须满足“类型相同”。 [cccl@87686768 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.conversion.pass.cpp#L33)

[返回PORTABLE conv 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
