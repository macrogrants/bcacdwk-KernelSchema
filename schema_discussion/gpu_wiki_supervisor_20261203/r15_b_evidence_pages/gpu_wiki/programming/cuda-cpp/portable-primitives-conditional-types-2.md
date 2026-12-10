# PORTABLE primitives · 复合类型与条件选择（2）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-825de3949c9f0cf"></a> `event_smoke`。排除以下情形（须有可用的默认构造；实际模板参数 `cuda::event`）。 [原特化第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/event/event_smoke.cu#L28)

<a id="pred-881782fd1898b8e"></a> `event_smoke`。排除以下情形（须有可用的默认构造；实际模板参数 `cuda::timed_event`）。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/event/event_smoke.cu#L29)

<a id="pred-5bf79d3fae6d17a"></a> `uninitialized_buffer`。排除以下情形（须有可用的默认构造；实际模板参数 `uninitialized_buffer`）。 [原特化第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/containers/uninitialized_buffer.cu#L86)


<a id="pred-07ae0b154967114"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__bfloat16>(0x7fffu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L40)

<a id="pred-dda0f6cbf86aff2"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__binary16>(0x7fffu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L33)

<a id="pred-47529c98531e45a"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__binary32>(0x7fffffffu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L34)

<a id="pred-0356327e6e6b2b1"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__binary64>(0x7fffffffffffffffull)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L35)

<a id="pred-1bec9f773046d33"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__fp4_nv_e2m1>(0x7u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L50)

<a id="pred-45b4856fe296661"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__fp6_nv_e2m3>(0x1fu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L48)

<a id="pred-358f761387ecbaf"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__fp6_nv_e3m2>(0x1fu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L49)

<a id="pred-99e34fa368c4281"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__fp8_nv_e4m3>(0x7fu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L45)

<a id="pred-b5f5403fc295bfe"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__fp8_nv_e5m2>(0x7fu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L46)

<a id="pred-ac3e58d600c0952"></a> `exp_mant_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mant_mask<cuda::std::__fp_format::__fp8_nv_e8m0>(0xffu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mant_mask.pass.cpp#L47)

<a id="pred-7bebe1ebc14899f"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__bfloat16>(0x7f80u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L39)

<a id="pred-9dc45b73e366f2a"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__binary16>(0x7c00u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L33)

<a id="pred-43bdf22ae4931a2"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__binary32>(0x7f800000u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L34)

<a id="pred-ef18130448f10d3"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__binary64>(0x7ff0000000000000ull)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L35)

<a id="pred-52a600046c80ac9"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__fp4_nv_e2m1>(0x6u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L48)

<a id="pred-eb38e96340032c9"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__fp6_nv_e2m3>(0x18u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L46)

<a id="pred-ce7bbd13d70bb3e"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__fp6_nv_e3m2>(0x1cu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L47)

<a id="pred-36a4aa95a425f0e"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__fp8_nv_e4m3>(0x78u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L43)

<a id="pred-13efb4faa990596"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__fp8_nv_e5m2>(0x7cu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L44)

<a id="pred-1e9de76533b7a13"></a> `exp_mask.pass`。此特化执行编译期谓词 `test_fp_exp_mask<cuda::std::__fp_format::__fp8_nv_e8m0>(0xffu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/exp_mask.pass.cpp#L45)

<a id="pred-394d411763cb1d0"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__bfloat16>(0x007fu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L40)

<a id="pred-15f46477dc7a982"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__binary16>(0x03ffu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L33)

<a id="pred-652f3262b35c263"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__binary32>(0x007fffffu)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L34)

<a id="pred-bfb29ac30cea0d8"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__binary64>(0x000fffffffffffffull)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L35)

<a id="pred-e12405efd9efe6f"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__fp4_nv_e2m1>(0x1u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L49)

<a id="pred-82c8820f430ac19"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__fp6_nv_e2m3>(0x07u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L47)

<a id="pred-44dfa0c64b9a555"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__fp6_nv_e3m2>(0x03u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L48)

<a id="pred-f1fcac41f6b424d"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__fp8_nv_e4m3>(0x07u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L44)

<a id="pred-03d245316585f14"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__fp8_nv_e5m2>(0x03u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L45)

<a id="pred-44f9da43202d618"></a> `mant_mask.pass`。此特化执行编译期谓词 `test_fp_mant_mask<cuda::std::__fp_format::__fp8_nv_e8m0>(0x00u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/mant_mask.pass.cpp#L46)

<a id="pred-0c715d25b3a34df"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__bfloat16>(0x8000u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L39)

<a id="pred-1420c5daeea6f03"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__binary16>(0x8000u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L33)

<a id="pred-2d94fb7d601d49f"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__binary32>(0x80000000u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L34)

<a id="pred-7a52b6bca4bf04c"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__binary64>(0x8000000000000000ull)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L35)

<a id="pred-bd2592dec5f7f91"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__fp4_nv_e2m1>(0x8u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L48)

<a id="pred-2f3ce6e001bef3a"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__fp6_nv_e2m3>(0x20u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L46)

<a id="pred-cf5c76352cd1eb7"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__fp6_nv_e3m2>(0x20u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L47)

<a id="pred-67554b4496fa7ef"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__fp8_nv_e4m3>(0x80u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L43)

<a id="pred-88c0037e28a0d31"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__fp8_nv_e5m2>(0x80u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L44)

<a id="pred-18241135cf6650f"></a> `sign_mask.pass`。此特化执行编译期谓词 `test_fp_sign_mask<cuda::std::__fp_format::__fp8_nv_e8m0>(0x00u)`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/numerics/floating.point/mask/sign_mask.pass.cpp#L45)


<a id="pred-29482a16c21bda5"></a> `forward_property.pass`。编译期类型判定 `__has_forwarded_resource` 必须对 `with_const_reference, Upstream` 成立。 [原特化第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L40)

<a id="pred-fe831fd9b849c4f"></a> `forward_property.pass`。编译期类型判定 `__has_forwarded_resource` 必须对 `with_const_value, Upstream` 成立。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L58)

<a id="pred-8bc93172f17c960"></a> `forward_property.pass`。编译期类型判定 `__has_forwarded_resource` 必须对 `with_get_reference, Upstream` 成立。 [原特化第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L84)

<a id="pred-b7ba27bd219b966"></a> `forward_property.pass`。编译期类型判定 `__has_forwarded_resource` 必须对 `with_reference, Upstream` 成立。 [原特化第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L31)

<a id="pred-943f6bceb7f27f8"></a> `forward_property.pass`。编译期类型判定 `__has_forwarded_resource` 必须对 `with_value, Upstream` 成立。 [原特化第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/get_property/forward_property.pass.cpp#L49)

<a id="pred-63fd1f45290a7c5"></a> `launch_smoke`。编译期类型判定 `__is_kernel_config` 必须对 `decltype(kernel.default_config())` 成立。 [原特化第 365 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L365)

<a id="pred-af4129050ee0c4f"></a> `launch_smoke`。编译期类型判定 `__kernel_has_default_config` 必须对 `decltype(kernel)` 成立。 [原特化第 366 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/launch/launch_smoke.cu#L366)



















[返回PORTABLE primitives 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
